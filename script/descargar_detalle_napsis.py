#!/usr/bin/env python3
"""
=================================================================
  DESCARGADOR DE DETALLE DE NOTAS — NAPSIS
  Liceo María Luisa Bombal
=================================================================
  Descarga el informe "Notas por asignatura" (detalle de notas
  parciales por evaluación) desde NAPSIS para uno o más años.

  Estructura de salida:
    Recursos/
      NAPSIS/
        {año}/
          Notas/
            01A_Detalle.xlsx … 12A_Detalle.xlsx

  Los archivos de años anteriores ya existentes se omiten.
  Los del año en curso siempre se re-descargan.

  USO:
    python descargar_detalle_napsis.py              # menú interactivo
    python descargar_detalle_napsis.py --año 2026   # solo ese año
    python descargar_detalle_napsis.py --todos      # 2021 a 2026
    python descargar_detalle_napsis.py --headless   # sin ventana
    Ctrl+C para interrumpir y ver resumen parcial.
=================================================================
"""

import argparse
import asyncio
import re
import sys
from datetime import datetime
from pathlib import Path
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError

sys.path.insert(0, str(Path(__file__).parent))
from descargar_actas_napsis import login   # login compartido (incluye Selector de roles)

# ================================================================
# ▶ CONFIGURACIÓN
# ================================================================

BASE_DIR = Path(__file__).parent.parent          # → Recursos/
# Usuario/contraseña de NAPSIS: no van aquí (el repo es público). Los usa
# `login()`, importado de descargar_actas_napsis.py, que los lee de
# ~/.config/napsis/credentials.json.

AÑO_ACTUAL  = datetime.now().year
ANIOS_TODOS = list(range(2021, AÑO_ACTUAL + 1))

CURSOS = {
    "basica": {1: ["A"], 2: ["A"], 3: ["A"], 4: ["A"],
               5: ["A"], 6: ["A"], 7: ["A"], 8: ["A"]},
    "media":  {1: ["A"], 2: ["A"], 3: ["A"], 4: ["A"]},
}

TIPO_VALUE = {"basica": "110", "media": "310"}

# Nombre ordinal que NAPSIS usa en su propio encabezado ("Curso: Tercer Año
# A (110)"), para verificar que el Excel exportado corresponde al curso
# recién pedido y no a uno anterior (ver _verificar_curso_descargado()).
_ORDINAL_GRADO = {1: "Primer", 2: "Segundo", 3: "Tercer", 4: "Cuarto",
                  5: "Quinto", 6: "Sexto", 7: "Séptimo", 8: "Octavo"}

CHECKBOXES = {
    "fMostrarEstadisticas":   True,
    "fAjustarnAsignatura":    True,
    "fMostrarAsigVertical":   True,
    "fMostrarCuantitiva":     True,
    "fMostrarParcial":        False,
    "fMostrarAluVigentes":    True,   # solo alumnos vigentes: excluye retirados
    "fMostrarRunAlumno":      False,
    "fMostrarProfAsig":       False,
    "fMostrarPorcCalifPond":  False,
    "fMostrarNotasGrupo":     False,
}

NAPSIS_LOGIN_URL = "https://login.napsis.com"
NAPSIS_BASE      = "https://snd.napsis.cl/semlb"
NAPSIS_HOME      = f"{NAPSIS_BASE}/"
NAPSIS_CURSO_URL = f"{NAPSIS_BASE}/informes/notas/curso/index.phtml"

# ================================================================
# SELECCIÓN INTERACTIVA DE AÑO
# ================================================================

def seleccionar_anios_interactivo() -> list[int]:
    print()
    print("=" * 50)
    print("  ¿Qué año(s) deseas descargar?")
    print("=" * 50)
    for i, a in enumerate(ANIOS_TODOS, 1):
        print(f"  [{i}] {a}")
    print(f"  [T] Todos ({ANIOS_TODOS[0]}–{ANIOS_TODOS[-1]})")
    print()

    while True:
        opcion = input("  Selección: ").strip().upper()
        if opcion == "T":
            return ANIOS_TODOS
        try:
            idx = int(opcion) - 1
            if 0 <= idx < len(ANIOS_TODOS):
                return [ANIOS_TODOS[idx]]
        except ValueError:
            pass
        print("  Opción no válida. Ingresa un número o T.")

# ================================================================
# HELPERS
# ================================================================

def nombre_archivo(nivel: str, grado: int, letra: str) -> str:
    num = grado if nivel == "basica" else grado + 8
    return f"{num:02d}{letra}_Detalle.xlsx"

def etiqueta_curso(nivel: str, grado: int, letra: str) -> str:
    return f"{grado}° {'Básico' if nivel == 'basica' else 'Medio'} {letra}"

# ================================================================
# SELECCIÓN DE AÑO EN NAPSIS
# ================================================================

async def seleccionar_anio(page, anio: int) -> bool:
    selects = page.locator("select")
    n = await selects.count()
    for i in range(n):
        sel = selects.nth(i)
        options = await sel.evaluate(
            "el => Array.from(el.options).map(o => o.text.trim())")
        year_opts = [o for o in options if o.strip().isdigit() and len(o.strip()) == 4]
        if len(year_opts) >= 2:
            target = str(anio)
            if target not in year_opts:
                print(f"  ⚠ El año {anio} no está disponible "
                      f"(disponibles: {', '.join(year_opts)})")
                return False
            current = await sel.evaluate("el => el.value")
            if current == target:
                return True
            await sel.select_option(value=target)
            await page.wait_for_load_state("networkidle", timeout=15000)
            return True
    print("  ⚠ No se encontró el selector de año en la página")
    return False

# ================================================================
# NAVEGACIÓN AL FORMULARIO
# ================================================================

async def frame_modulo(page, selector: str, timeout_s: int = 30):
    """Retorna el frame del módulo NAPSIS que contiene `selector`.

    Desde el 20-nov-2026 el menú de NAPSIS carga los módulos dentro de un
    <iframe name="snd-modulo">, y cada envío de formulario (elegir curso,
    Continuar) RECREA ese iframe: el objeto Frame anterior queda "detached".
    Por eso se vuelve a ubicar el iframe por nombre en cada paso. Si no hay
    iframe (versión antigua), se usa el frame principal.
    """
    for _ in range(timeout_s):
        frame = page.frame(name="snd-modulo") or page.main_frame
        try:
            await frame.wait_for_selector(selector, state="attached", timeout=1000)
            return frame
        except Exception:
            # Timeout o frame desacoplado mientras se recreaba: reintentar
            continue
    raise PlaywrightTimeoutError(f"No apareció '{selector}' en el módulo NAPSIS")


async def ir_a_notas_asignatura(page):
    """Abre 'Notas por asignatura' y retorna el frame donde vive el formulario."""
    try:
        await page.goto(NAPSIS_CURSO_URL, wait_until="domcontentloaded", timeout=20000)
    except Exception as e:
        if "interrupted by another navigation" not in str(e):
            raise
        await page.wait_for_load_state("domcontentloaded", timeout=15000)

    link = page.locator('a:has-text("Notas por asignatura")')
    if await link.count() == 0:
        raise Exception("No se encontró el enlace 'Notas por asignatura' en el menú")
    await link.first.click()
    await page.wait_for_load_state("domcontentloaded", timeout=20000)

    # Los <select> fTipoEns/fGrado/fCurso existen pero están ocultos tras un
    # buscador único (#hd-egc-search-input); se espera solo a que estén en el DOM.
    return await frame_modulo(page, "select[name='fTipoEns']")


async def seleccionar_curso(page, frame, nivel: str, grado: int, letra: str):
    """Elige Enseñanza/Grado/Curso y retorna el frame (recreado) del formulario.

    NAPSIS (nov-2026) reemplazó los 3 <select> encadenados por un buscador
    único. La lista de combinaciones viene embebida en `_arbolEnsGradoCurso`
    (mismo orden que los ítems que pinta el buscador). Se ubica el índice del
    curso buscado y se hace clic en ese ítem, lo que envía el formulario.
    Si el buscador no existe (p. ej. años antiguos), se usa el flujo antiguo.
    """
    buscador = frame.locator("#hd-egc-search-input")
    if await buscador.count() and await buscador.is_visible():
        idx = await frame.evaluate(
            """([ce, ng, lc]) => (window._arbolEnsGradoCurso || [])
                 .findIndex(c => c.ce === ce && c.ng === ng && c.lc === lc)""",
            [TIPO_VALUE[nivel], str(grado), letra])
        if idx < 0:
            raise Exception(f"El curso {grado}{letra} no aparece en el buscador de NAPSIS")
        await buscador.click()
        item = frame.locator("#hd-egc-search-results .hd-egc-result-item").nth(idx)
        await item.wait_for(state="visible", timeout=10000)
        await item.click()
        return await frame_modulo(page, "select[name='fAsignatura']")

    # Flujo antiguo: selects encadenados con recarga en cada paso
    await frame.select_option("select[name='fTipoEns']", value=TIPO_VALUE[nivel])
    frame = await frame_modulo(page, "select[name='fGrado']")
    await frame.select_option("select[name='fGrado']", label=str(grado))
    frame = await frame_modulo(page, "select[name='fCurso']")
    await frame.select_option("select[name='fCurso']", label=letra)
    return await frame_modulo(page, "select[name='fAsignatura']")

# ================================================================
# DESCARGA DE UN CURSO
# ================================================================

def _leer_header_curso(path: Path) -> str:
    """Primera línea de datos del Excel/HTML de NAPSIS ('Profesor Jefe: ... |
    Curso: ... | Año Escolar: ...'). Intenta como .xls real (xlrd) y, si
    falla, como el HTML disfrazado de .xlsx de años anteriores."""
    try:
        import xlrd
        wb = xlrd.open_workbook(str(path))
        return str(wb.sheet_by_index(0).cell_value(1, 0))
    except Exception:
        pass
    try:
        texto = path.read_bytes().decode("utf-8", "ignore")
    except Exception:
        return ""
    m = re.search(r"Curso:.{0,40}", texto)
    return m.group(0) if m else texto[:300]


def _verificar_curso_descargado(path: Path, nivel: str, grado: int, letra: str) -> bool:
    """NAPSIS a veces exporta el Excel del curso ANTERIOR en vez del recién
    pedido (hallazgo 2026-11-26, reaparece de forma intermitente incluso
    compartiendo sesión — ver prompt.md 2026-11-29). Se detecta comparando
    el 'Curso: ...' del propio archivo descargado contra el curso pedido,
    en vez de confiar en que la descarga sin error implica que es correcto.
    """
    esperado = f"Curso: {_ORDINAL_GRADO[grado]} Año {letra} ({TIPO_VALUE[nivel]})"
    return esperado in _leer_header_curso(path)


async def cerrar_popups(page) -> None:
    """Cierra ventanas emergentes abiertas por el export a Excel.

    El formulario frmExcel usa target="winExcel": la primera vez abre una
    ventana nueva y la descarga se detecta; si esa ventana queda abierta, las
    siguientes descargas ocurren dentro de ella y page.expect_download() nunca
    se dispara (timeout). Cerrarla tras cada curso evita el problema.
    """
    for otra in list(page.context.pages):
        if otra is not page:
            try:
                await otra.close()
            except Exception:
                pass


async def descargar_curso(page,nivel: str, grado: int, letra: str,
                          download_dir: Path, anio: int) -> bool:
    archivo  = nombre_archivo(nivel, grado, letra)
    destino  = download_dir / archivo
    etiqueta = etiqueta_curso(nivel, grado, letra)

    if destino.exists() and anio < AÑO_ACTUAL:
        print(f"  → {etiqueta:22s}  {archivo}  (ya existe, se omite)")
        return True

    print(f"  → {etiqueta:22s}  {archivo}", end="  ", flush=True)

    try:
        await cerrar_popups(page)
        frame = await ir_a_notas_asignatura(page)

        frame = await seleccionar_curso(page, frame, nivel, grado, letra)

        # Margen tras cambiar de curso: al hacerlo a mano no se ve este
        # desfase porque entre clickear el curso y clickear "Continuar" pasa
        # más tiempo que lo que tarda el script. Se espera explícitamente a
        # que se asiente el cambio de curso en el servidor antes de seguir,
        # en vez de encadenar los pasos apenas el frame queda disponible en
        # el DOM (que no implica que el curso ya haya quedado fijado).
        try:
            await frame.wait_for_load_state("networkidle", timeout=10000)
        except PlaywrightTimeoutError:
            pass
        await page.wait_for_timeout(1500)

        # Asignatura = TODAS. Desde nov-2026 el <select> está oculto tras un
        # buscador y ya no recarga la página: su "change" solo copia el valor
        # al hidden fAsignatura del formulario form_all. Se setea por JS
        # (select + hidden) para no depender del widget visual.
        ok_asig = await frame.evaluate("""() => {
            const sel = document.querySelector("select[name='fAsignatura']");
            if (!sel || !Array.from(sel.options).some(o => o.value === 'TODAS')) return false;
            sel.value = 'TODAS';
            sel.dispatchEvent(new Event('change', {bubbles: true}));
            const hid = document.querySelector("form[name='form_all'] input[name='fAsignatura']");
            if (hid) hid.value = 'TODAS';
            return true;
        }""")
        if not ok_asig:
            raise Exception("No se encontró la opción 'TODAS' en Asignatura")
        if not await frame.locator("form[name='form_all']").count():
            # Versión antigua: el select recargaba la página al cambiar
            await frame.wait_for_load_state("domcontentloaded", timeout=15000)

        # Nivel de detalle: Notas Parciales (obligatorio)
        nivel_sel = frame.locator("select[name='fNivel']")
        await nivel_sel.wait_for(state="visible", timeout=15000)
        ops = await nivel_sel.evaluate(
            "el => Array.from(el.options).map(o => ({v: o.value, t: o.text.trim()}))")
        match = next((o for o in ops if "parcial" in o["t"].lower()), None)
        if match is None:
            raise Exception("No se encontró 'Notas Parciales' en Nivel de detalle")
        await nivel_sel.select_option(value=match["v"])

        for cb_id, debe_marcar in CHECKBOXES.items():
            cb = frame.locator(f"#{cb_id}")
            if await cb.count() == 0 or await cb.is_disabled():
                continue
            if debe_marcar and not await cb.is_checked():
                await cb.check()
            elif not debe_marcar and await cb.is_checked():
                await cb.uncheck()

        await frame.locator(
            'button[name="op"][value="Continuar"], input[name="op"][value="Continuar"]'
        ).first.click()
        # El informe se carga en un iframe nuevo: esperar el botón Excel ahí.
        frame = await frame_modulo(page, "#not-btn-excel", timeout_s=60)
        # #not-btn-excel ya está en el DOM desde el primer instante (es parte del
        # shell estático de la página), así que esperar solo por él + networkidle
        # NO garantiza que la matriz terminó de generarse: mientras se arma vía
        # AJAX la página muestra "Generando matriz...", y exportar antes de que
        # ese texto desaparezca descarga el contenido de la matriz ANTERIOR (o un
        # estado inicial) en vez del curso recién seleccionado. Este fue el bug
        # que causó que los 12 cursos descargaran el mismo Detalle (2026-11-26,
        # ver prompt.md) — confirmado curso por curso con Playwright antes de
        # aplicar este fix.
        for _ in range(45):
            still_loading = await frame.evaluate(
                "() => document.body.innerText.includes('Generando matriz')")
            if not still_loading:
                break
            await page.wait_for_timeout(1000)
        await frame.wait_for_load_state("networkidle", timeout=60000)
        await frame.wait_for_timeout(500)

        # Botón Excel: el nuevo diseño muestra #not-btn-excel, que dispara el
        # enlace original (oculto) de la barra de título.
        excel_btn = frame.locator("#not-btn-excel")
        if not (await excel_btn.count() and await excel_btn.is_visible()):
            excel_btn = frame.locator(
                'a[href*="excel"], a img[src*="excel"], a img[src*="xls"], '
                'a[title*="Excel"], a[title*="xls"], img[alt*="Excel"], img[alt*="xls"]'
            ).first
            tag = await excel_btn.evaluate("el => el.tagName")
            if tag.lower() == "img":
                excel_btn = excel_btn.locator("xpath=..")

        async with page.expect_download(timeout=60000) as dl_info:
            await excel_btn.click()
        dl = await dl_info.value
        ext_real = Path(dl.suggested_filename).suffix or '.xlsx'
        destino_real = destino.with_suffix(ext_real)
        await dl.save_as(destino_real)
        await cerrar_popups(page)

        if not _verificar_curso_descargado(destino_real, nivel, grado, letra):
            destino_real.unlink(missing_ok=True)
            print("✗ Verificación falló (venía de otro curso)")
            return False

        print("✓")
        return True

    except PlaywrightTimeoutError as e:
        try:
            await page.screenshot(path=download_dir / f"error_{nivel}_{grado}{letra}.png")
        except Exception:
            pass
        print(f"✗ Timeout ({str(e).splitlines()[0]})")
        return False
    except Exception as e:
        try:
            await page.screenshot(path=download_dir / f"error_{nivel}_{grado}{letra}.png")
        except Exception:
            pass
        print(f"✗ {e}")
        return False

# ================================================================
# DESCARGA DE UN CURSO EN SESIÓN PROPIA (login nuevo) — solo como respaldo
# ================================================================

async def descargar_curso_sesion_nueva(p, headless: bool, anio: int,
                                        nivel: str, grado: int, letra: str,
                                        download_dir: Path) -> bool:
    """Descarga un curso con un browser/login NAPSIS completamente nuevo.

    Ya NO es la vía normal (ver `descargar_anio`): se usa solo como último
    respaldo si un curso falla dos veces seguidas dentro de la sesión
    compartida, por si esa sesión quedó en mal estado.
    """
    archivo = nombre_archivo(nivel, grado, letra)
    if (download_dir / archivo).exists() and anio < AÑO_ACTUAL:
        etiqueta = etiqueta_curso(nivel, grado, letra)
        print(f"  → {etiqueta:22s}  {archivo}  (ya existe, se omite)")
        return True

    browser = await p.chromium.launch(headless=headless)
    try:
        context = await browser.new_context(accept_downloads=True)
        page = await context.new_page()
        await login(page)
        await page.goto(NAPSIS_HOME, wait_until="domcontentloaded", timeout=20000)
        await page.wait_for_timeout(800)
        ok = await seleccionar_anio(page, anio)
        if not ok:
            return False
        return await descargar_curso(page, nivel, grado, letra, download_dir, anio)
    finally:
        await browser.close()

# ================================================================
# DESCARGA DE UN AÑO COMPLETO
# ================================================================

async def descargar_anio(p, headless: bool, anio: int) -> tuple[list, list]:
    print(f"\n{'═'*55}")
    print(f"  AÑO {anio}")
    print(f"{'═'*55}")

    download_dir = BASE_DIR / "NAPSIS" / str(anio) / "Notas"
    download_dir.mkdir(parents=True, exist_ok=True)

    exitosos, fallidos = [], []

    # Una sola sesión/login para los 12 cursos del año (antes: un login por
    # curso). Confirmado (2026-11-29, ver prompt.md) con Playwright y
    # comparando el contenido de los Excel: navegando de nuevo a "Notas por
    # asignatura" y reenviando el formulario (lo que ya hace `descargar_curso`
    # en cada llamada) por cada curso, la matriz exportada SÍ corresponde al
    # curso recién seleccionado — el hallazgo de 2026-11-26 de que el Excel
    # repetía el primer curso era específico de otra vía (botón liviano
    # "Actualizar Matriz" dentro de la misma vista, sin volver a navegar).
    browser = await p.chromium.launch(headless=headless)
    try:
        context = await browser.new_context(accept_downloads=True)
        page = await context.new_page()
        await login(page)
        await page.goto(NAPSIS_HOME, wait_until="domcontentloaded", timeout=20000)
        await page.wait_for_timeout(800)
        if not await seleccionar_anio(page, anio):
            print(f"  Se omite el año {anio}.")
            return [], []

        for nivel in ["basica", "media"]:
            titulo = "Enseñanza Básica" if nivel == "basica" else "Enseñanza Media"
            print(f"\n  {titulo}")
            print(f"  {'─'*47}")
            for grado, letras in CURSOS[nivel].items():
                for letra in letras:
                    archivo = nombre_archivo(nivel, grado, letra)
                    if (download_dir / archivo).exists() and anio < AÑO_ACTUAL:
                        etiqueta = etiqueta_curso(nivel, grado, letra)
                        print(f"  → {etiqueta:22s}  {archivo}  (ya existe, se omite)")
                        exitosos.append(etiqueta)
                        continue

                    resultado = await descargar_curso(page, nivel, grado, letra, download_dir, anio)
                    if not resultado:
                        # Primer reintento: misma sesión (puede ser un timeout puntual).
                        print("    ↻ reintentando (misma sesión)...")
                        await asyncio.sleep(2)
                        resultado = await descargar_curso(page, nivel, grado, letra, download_dir, anio)
                    if not resultado:
                        # Último respaldo: sesión nueva, por si esta quedó en mal estado.
                        print("    ↻ reintentando (sesión nueva)...")
                        resultado = await descargar_curso_sesion_nueva(
                            p, headless, anio, nivel, grado, letra, download_dir)
                    clave = etiqueta_curso(nivel, grado, letra)
                    (exitosos if resultado else fallidos).append(clave)
                    await asyncio.sleep(0.5)
    finally:
        await browser.close()

    return exitosos, fallidos

# ================================================================
# MAIN
# ================================================================

async def main(anios: list[int], headless: bool) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print()
    print("=" * 55)
    print("  DETALLE DE NOTAS — NAPSIS")
    print("  Liceo María Luisa Bombal")
    print("=" * 55)
    print("  (Ctrl+C para interrumpir y ver resumen parcial)")
    print("  Nota: los 12 cursos se descargan con una sola sesión NAPSIS; si")
    print("  alguno falla dos veces seguidas, se reintenta con sesión nueva.")

    resumen = {}

    async with async_playwright() as p:
        try:
            for anio in anios:
                exitosos, fallidos = await descargar_anio(p, headless, anio)
                resumen[anio] = (exitosos, fallidos)
        except KeyboardInterrupt:
            print("\n\n  ⚠ Interrumpido por el usuario (Ctrl+C)")

        # Resumen
        print(f"\n{'═'*55}")
        print("  RESUMEN FINAL")
        print(f"{'═'*55}")
        total_ok = total_err = 0
        for anio, (ok_list, err_list) in resumen.items():
            n_ok, n_err = len(ok_list), len(err_list)
            total_ok  += n_ok
            total_err += n_err
            estado = "✓" if n_err == 0 else "⚠"
            print(f"  {estado} {anio}:  {n_ok} descargados"
                  + (f"  · {n_err} fallidos" if n_err else ""))
            for f in err_list:
                print(f"       · {f}")
        print(f"\n  Total: {total_ok} ✓  |  {total_err} ✗")
        print(f"  Archivos en:  {BASE_DIR / 'NAPSIS'}")
        print(f"{'═'*55}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Descarga el detalle de notas por asignatura desde NAPSIS")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--año",   type=int,
                       help="Descargar solo este año (ej: --año 2026)")
    group.add_argument("--todos", action="store_true",
                       help=f"Descargar todos los años ({ANIOS_TODOS[0]}–{ANIOS_TODOS[-1]})")
    parser.add_argument("--headless", action="store_true",
                        help="Ejecutar sin ventana de navegador")
    args = parser.parse_args()

    if args.todos:
        anios = ANIOS_TODOS
    elif args.año:
        anios = [args.año]
    else:
        anios = seleccionar_anios_interactivo()

    asyncio.run(main(anios, headless=args.headless))
