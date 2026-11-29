#!/usr/bin/env python3
"""
=================================================================
  DESCARGADOR DE ACTAS - NAPSIS
  Liceo María Luisa Bombal
=================================================================
  Descarga los archivos TXT de la sección "Actas de calificaciones"
  de NAPSIS (Paso 2: Generación de archivos para envío electrónico).

  Para archivo 4 (notas por asignatura) y 5 siempre se pide "Generar" (no
  se reutiliza un reporte ya existente, aunque sea de hoy: la fecha del
  diálogo de NAPSIS no indica la hora, así que no garantiza que esté al
  día). Como NAPSIS entrega esa regeneración por correo en vez de descarga
  directa, el script espera el correo de confirmación (ver gmail_napsis.py
  — requiere credenciales OAuth propias, ver su docstring) y luego vuelve a
  pedirlo en NAPSIS con "Descargar".

  Estructura de salida:
    Recursos/
      NAPSIS/
        {año}/
          Actas/
            a8833_1.TXT
            a8833_4_1.txt  …

  USO:
    python descargar_actas_napsis.py              # menú interactivo
    python descargar_actas_napsis.py --año 2025   # solo ese año
    python descargar_actas_napsis.py --todos      # 2021 a 2026
    python descargar_actas_napsis.py --headless   # sin ventana
    python descargar_actas_napsis.py --debug      # diagnóstico detallado
    Ctrl+C para interrumpir y ver resumen parcial.
=================================================================
"""

import argparse
import asyncio
import json
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError

import gmail_napsis

# ================================================================
# ▶ CONFIGURACIÓN
# ================================================================

BASE_DIR = Path(__file__).parent.parent          # → Recursos/

# Usuario/contraseña de NAPSIS NO van en el código (el repo es público en
# GitHub): se leen de un archivo fuera del repo, igual que las credenciales
# de Gmail. Crear ~/.config/napsis/credentials.json con:
#   {"usuario": "...", "password": "..."}
_NAPSIS_CRED_FILE = Path.home() / ".config" / "napsis" / "credentials.json"


def _cargar_credenciales_napsis() -> tuple[str, str]:
    if not _NAPSIS_CRED_FILE.exists():
        raise RuntimeError(
            f"Falta {_NAPSIS_CRED_FILE} — créalo con "
            '{"usuario": "...", "password": "..."}')
    datos = json.loads(_NAPSIS_CRED_FILE.read_text(encoding="utf-8"))
    return datos["usuario"], datos["password"]


NAPSIS_USUARIO, NAPSIS_PASSWORD = _cargar_credenciales_napsis()

AÑO_ACTUAL  = datetime.now().year
ANIOS_TODOS = list(range(AÑO_ACTUAL, 2020, -1))  # de más reciente a más antiguo

NAPSIS_LOGIN_URL = "https://login.napsis.com"
NAPSIS_BASE      = "https://snd.napsis.cl/semlb"
NAPSIS_HOME      = f"{NAPSIS_BASE}/"
NAPSIS_ACTAS_URL = f"{NAPSIS_BASE}/rech/actfin/index.phtml"

# ================================================================
# JS que encuentra el botón "Generar" del Paso 2 y los radio buttons
# asociados a él (misma tabla/form).  Devuelve info o {error: ...}.
# ================================================================
JS_INFO_PASO2 = """
(idx) => {
    // Botón "Generar" exacto (no "Generar acta" ni "Generar actas de todos los cursos")
    const allSubmits = Array.from(document.querySelectorAll('input[type="submit"]'));
    const btn = allSubmits.find(b => b.value && b.value.trim() === 'Generar');
    if (!btn) return { error: 'Botón Generar no encontrado' };

    // Subir por el DOM hasta encontrar el contenedor que tenga ≥ 8 radios
    let container = btn.parentElement;
    let radios = [];
    while (container && container !== document.body) {
        radios = Array.from(container.querySelectorAll('input[type="radio"]'));
        if (radios.length >= 8) break;
        container = container.parentElement;
    }
    if (radios.length === 0) return { error: 'Radios del Paso 2 no encontrados' };

    // Marcar "Considerar Alumnos Extranjeros" (Válidos en SIGE, Run >= 100.000.000)
    // si no está ya marcado. Se repite en cada llamada porque la página se
    // recarga antes de cada descarga y el checkbox vuelve a su estado inicial.
    const checkboxes = Array.from(container.querySelectorAll('input[type="checkbox"]'));
    const extranjerosCb = checkboxes.find(cb => {
        const lbl = cb.id ? document.querySelector('label[for="' + cb.id + '"]') : null;
        const text = lbl ? lbl.innerText : (cb.closest('label') ? cb.closest('label').innerText
                     : (cb.parentElement ? cb.parentElement.innerText : ''));
        return text && text.includes('Alumnos Extranjeros');
    });
    if (extranjerosCb && !extranjerosCb.checked) {
        extranjerosCb.checked = true;
        extranjerosCb.dispatchEvent(new Event('change', { bubbles: true }));
        extranjerosCb.dispatchEvent(new Event('click',  { bubbles: true }));
    }

    if (idx === null) {
        // Solo devolver info
        return {
            radioCount: radios.length,
            labels: radios.map(r => {
                const lbl = r.id ? document.querySelector('label[for="' + r.id + '"]') : null;
                return lbl ? lbl.innerText.trim() : (r.value || '?');
            })
        };
    }

    if (idx >= radios.length) return { error: 'Índice fuera de rango' };

    // Seleccionar el radio y simular evento change
    radios.forEach(r => r.checked = false);
    radios[idx].checked = true;
    radios[idx].dispatchEvent(new Event('change', { bubbles: true }));
    radios[idx].dispatchEvent(new Event('click',  { bubbles: true }));

    // Click en el botón Generar
    btn.click();

    return {
        radioCount: radios.length,
        radioValue: radios[idx].value,
        clicked: true
    };
}
"""

# ================================================================
# JS que detecta el diálogo "Confirmar acción" que NAPSIS muestra (desde
# nov-2026) cuando el archivo ya fue generado antes:
#   "Ya existe un reporte generado el DD-MM-YYYY, ¿Desea generar el informe
#    nuevamente?"   [Descargar] [Generar]
# Afecta a los archivos pesados (4 y 5). Si no se responde, NAPSIS no
# descarga nada y el script reportaba "Sin descarga".
# Recibe 'auto' | 'Descargar' | 'Generar':
#   auto → si el reporte existente es de HOY, "Descargar" (ya está fresco);
#          si es de otro día, "Generar" (para traer notas actualizadas).
# Devuelve {found:false} o {found:true, fecha, clicked}.
# ================================================================
JS_DIALOGO_REPORTE = """
(modo) => {
    const visible = el => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
    const nodos = Array.from(document.querySelectorAll('body *')).filter(el =>
        visible(el) && el.children.length < 6 &&
        (el.innerText || '').includes('Ya existe un reporte generado'));
    if (!nodos.length) return { found: false };

    // Subir hasta el contenedor del diálogo que contenga ambos botones
    const esBoton = el => ['BUTTON', 'A', 'INPUT'].includes(el.tagName) || el.getAttribute('role') === 'button';
    const textoDe = el => ((el.tagName === 'INPUT' ? el.value : el.innerText) || '').trim();
    // El último match en orden de documento es el nodo más profundo (el texto del diálogo)
    let cont = nodos[nodos.length - 1], botones = [];
    while (cont && cont !== document.body) {
        botones = Array.from(cont.querySelectorAll('button, a, input[type="button"], input[type="submit"], [role="button"]'))
            .filter(b => visible(b) && esBoton(b));
        const t = botones.map(textoDe);
        if (t.includes('Descargar') && t.includes('Generar')) break;
        cont = cont.parentElement;
    }
    const txt = nodos[nodos.length - 1].innerText;
    const m = txt.match(/generado el (\\d{2})-(\\d{2})-(\\d{4})/);
    const fecha = m ? `${m[1]}-${m[2]}-${m[3]}` : null;

    let accion = modo;
    if (modo === 'auto') {
        const h = new Date();
        const hoy = `${String(h.getDate()).padStart(2,'0')}-${String(h.getMonth()+1).padStart(2,'0')}-${h.getFullYear()}`;
        accion = (fecha === hoy) ? 'Descargar' : 'Generar';
    }
    const btn = botones.find(b => textoDe(b) === accion);
    if (!btn) return { found: true, fecha, clicked: null, error: 'Botón ' + accion + ' no encontrado' };
    btn.click();
    return { found: true, fecha, clicked: accion };
}
"""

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

NAPSIS_SISTEMA_SND = "3"   # opción "Portal Napsis/SND" del Selector de roles


async def seleccionar_rol_napsis(page) -> None:
    """Responde el "Selector de roles" que NAPSIS muestra tras la contraseña (nov-2026).

    Campos: País/Área (ya vienen marcados), Sistema (Portal Comunidad | Portal
    Napsis/SND), Institución y Perfil. Al elegir Portal Napsis/SND, Institución
    (Liceo María Luisa Bombal) y Perfil se autoseleccionan porque son opción única.
    Si la pantalla no aparece (login directo), no hace nada.
    """
    try:
        await page.wait_for_selector("#id_system", state="visible", timeout=15000)
    except PlaywrightTimeoutError:
        return
    await page.select_option("#id_system", NAPSIS_SISTEMA_SND)
    await page.wait_for_function(
        "() => ['id_institution', 'id_profile'].every(id => "
        "{ const s = document.getElementById(id); return s && s.value; })",
        timeout=20000,
    )
    await page.locator("#send_action:visible").first.click()


async def login(page) -> None:
    """Inicia sesión en NAPSIS y deja la página en /semlb/. Usada por ambos scripts de descarga."""
    print("\n  Iniciando sesión...")
    # NAPSIS migró el login a login.napsis.com (antes: cuentas.napsis.cl derivado
    # desde el destino protegido). Ir directo al destino protegido ya no redirige
    # al login: ahora devuelve 404 en www.napsis.cl. Por eso se entra directo al
    # login. La pantalla carga datos de plataforma de forma asíncrona; si se
    # presiona "Siguiente" antes, el sitio vuelve a pedir usuario.
    await page.goto(NAPSIS_LOGIN_URL, wait_until="domcontentloaded", timeout=20000)
    await page.wait_for_selector("#username, input[name='username']", timeout=20000)
    await page.wait_for_function(
        "() => sessionStorage.getItem('infoPlatform') !== null",
        timeout=20000,
    )

    await page.locator("#username, input[name='username']").first.fill(NAPSIS_USUARIO)
    await page.locator("#btnUser, button:has-text('Siguiente')").first.click()

    await page.wait_for_selector("#password, input[type='password']", timeout=20000)
    await page.locator("#password, input[type='password']").first.fill(NAPSIS_PASSWORD)
    await page.locator(
        "#btnPass, button:has-text('Siguiente'), "
        "input[value='Ingresar'], button:has-text('Ingresar')"
    ).first.click()

    await seleccionar_rol_napsis(page)

    try:
        await page.wait_for_url("**/semlb/**", timeout=25000)
    except PlaywrightTimeoutError:
        pass
    await page.wait_for_load_state("domcontentloaded", timeout=20000)
    if "login.napsis" in page.url:
        raise RuntimeError("No se pudo iniciar sesión: NAPSIS volvió al login.")
    print("  ✓ Sesión iniciada")


async def ir_a_actas(page) -> bool:
    """Navega a la página de Actas por primera vez. Devuelve False si falla."""
    try:
        await page.goto(NAPSIS_ACTAS_URL, wait_until="domcontentloaded", timeout=15000)
        await page.wait_for_load_state("networkidle", timeout=10000)
    except PlaywrightTimeoutError:
        pass
    if "login" in page.url:
        print("  ✗ Redirigió al login — sesión inválida.")
        return False
    return True


async def recargar_actas(page) -> bool:
    """Recarga la página de actas actual (preserva el año seleccionado)."""
    try:
        await page.reload(wait_until="domcontentloaded", timeout=15000)
        await page.wait_for_load_state("networkidle", timeout=10000)
    except PlaywrightTimeoutError:
        pass
    if "login" in page.url:
        print("  ✗ Sesión expirada.")
        return False
    return True


async def descargar_archivos(page, destino: Path, debug: bool = False) -> list:
    """
    Descarga los archivos del Paso 2. Se asume que ya estamos en la página
    de actas con el año correcto. Para cada archivo se recarga la página
    (preserva el año) en lugar de navegar a una URL fija.
    """
    destino.mkdir(parents=True, exist_ok=True)
    descargados = []

    # ── Leer cuántos archivos hay en el Paso 2 ──
    info = await page.evaluate(JS_INFO_PASO2, None)
    if "error" in info:
        print(f"  ✗ {info['error']}")
        await page.screenshot(path=destino / "error_paso2.png")
        return []

    n = info["radioCount"]
    labels = info.get("labels", [f"Archivo {i+1}" for i in range(n)])
    print(f"  Paso 2: {n} archivo(s) disponible(s):\n")

    if debug:
        for i, lbl in enumerate(labels):
            print(f"    [{i+1}] {lbl}")
        print()

    # ── Descarga de cada archivo ──
    for i in range(n):
        etiqueta = labels[i] if i < len(labels) else f"Archivo {i+1}"
        print(f"  [{i+1:2d}/{n}] {etiqueta[:50]:50s}", end="  ", flush=True)

        recibidos: list = []
        nota_dialogo = ""
        # Margen de 60 s hacia atrás por si el reloj local y el de Gmail no
        # coinciden exactamente.
        despues_de = datetime.now(timezone.utc) - timedelta(seconds=60)
        for intento in range(2):   # ver comentario de "break" incondicional más abajo
            # Recargar la página (misma URL, mismo año — no volver a URL genérica)
            if not await recargar_actas(page):
                print("✗ No se pudo recargar", end="  ")
                break

            def _on_dl(dl, _buf=recibidos):
                _buf.append(dl)

            page.on("download", _on_dl)
            vio_generar = False
            try:
                resultado = await page.evaluate(JS_INFO_PASO2, i)
                if "error" in resultado:
                    print(f"✗ {resultado['error']}", end="  ")
                    break

                # Esperar a que lleguen las descargas. Si aparece el diálogo
                # "Ya existe un reporte…", responderlo y extender la espera
                # (regenerar el archivo 4 puede tardar bastante más de 15 s).
                limite = 30            # × 0,5 s = 15 s sin diálogo
                # Siempre "Generar": "fecha" en el diálogo de NAPSIS es solo
                # el día calendario, no la hora — un reporte "de hoy" puede
                # ser de hace varias horas y no reflejar notas ingresadas
                # después. Para asegurar que archivo 4/5 queden con la
                # información al día, se regenera siempre, sin importar la
                # fecha que diga el diálogo.
                modo_dialogo = "Generar"
                dialogo_respondido = False
                ticks = 0
                while ticks < limite:
                    await page.wait_for_timeout(500)
                    ticks += 1
                    if recibidos:
                        # Dar 2 s extra por si hay más partes (ej. Archivo 4 → 4_1, 4_2, 4_3)
                        await page.wait_for_timeout(2000)
                        break
                    # El diálogo se responde una sola vez por intento: volver
                    # a clickearlo si reaparece (p.ej. mientras el reporte se
                    # regenera) podría pedir "Descargar" antes de que la
                    # regeneración recién pedida termine.
                    if dialogo_respondido:
                        continue
                    try:
                        dlg = await page.evaluate(JS_DIALOGO_REPORTE, modo_dialogo)
                    except Exception:
                        continue   # la página está navegando; reintentar en el próximo tick
                    if dlg.get("found"):
                        if not dlg.get("clicked"):
                            nota_dialogo += f"[diálogo: {dlg.get('error')}] "
                            break
                        nota_dialogo += (f"[existente {dlg.get('fecha')} → "
                                         f"{dlg['clicked']}] ")
                        if debug:
                            print(f"\n      diálogo: {dlg}", end="  ")
                        vio_generar = dlg["clicked"] == "Generar"
                        dialogo_respondido = True
                        limite = ticks + 240   # hasta 2 min más, sin volver a clickear
            finally:
                page.remove_listener("download", _on_dl)

            # No se reintenta con un 2.º clic en "Generar": bajo el flujo por
            # correo eso solo reiniciaría la regeneración ya en curso. Si no
            # llegó nada directo, se agota la espera de arriba y se espera
            # el correo de confirmación (más abajo) en vez de reintentar acá.
            break

        if nota_dialogo:
            print(nota_dialogo, end="", flush=True)

        # Desde nov-2026, cuando hay que regenerar un archivo (p.ej. 4 o 5),
        # NAPSIS no lo entrega como descarga directa: manda un correo cuando
        # termina. Se usa ese correo solo como señal de "ya está listo" —no
        # se abre su link— y se vuelve a pedir en NAPSIS con "Descargar",
        # que es la vía que ya se probó confiable. Puede tardar varios
        # minutos; si esta corrida no alcanza a esperar tanto, una corrida
        # posterior el mismo día ya lo encuentra listo y lo baja directo.
        if not recibidos and vio_generar:
            print("[sin descarga directa — esperando correo de NAPSIS] ",
                  end="", flush=True)
            try:
                listo = await asyncio.to_thread(
                    gmail_napsis.esperar_correo_listo, despues_de)
            except Exception as e:
                listo = False
                print(f"[error Gmail: {e}] ", end="")

            if listo and await recargar_actas(page):
                print("[correo recibido — reintentando en NAPSIS] ",
                      end="", flush=True)

                def _on_dl2(dl, _buf=recibidos):
                    _buf.append(dl)

                page.on("download", _on_dl2)
                try:
                    resultado = await page.evaluate(JS_INFO_PASO2, i)
                    if "error" not in resultado:
                        for _ in range(30):            # hasta 15 s
                            await page.wait_for_timeout(500)
                            if recibidos:
                                await page.wait_for_timeout(2000)
                                break
                            try:
                                await page.evaluate(JS_DIALOGO_REPORTE, "Descargar")
                            except Exception:
                                pass
                finally:
                    page.remove_listener("download", _on_dl2)

        if not recibidos:
            print("✗ Sin descarga")
            await page.screenshot(path=destino / f"error_archivo_{i+1}.png")
            continue

        # Guardar cada descarga con su nombre tal cual lo entrega NAPSIS, y
        # extraer primero si viene en ZIP (el contenedor puede llamarse
        # "a8833_..." aunque los archivos de adentro no).
        archivos_finales: list[Path] = []
        for dl in recibidos:
            nombre = dl.suggested_filename or f"a8833_{i+1}.txt"
            destino_archivo = destino / nombre
            await dl.save_as(destino_archivo)

            if nombre.lower().endswith(".zip"):
                with zipfile.ZipFile(destino_archivo) as zf:
                    extraidos = zf.namelist()
                    zf.extractall(destino)
                destino_archivo.unlink()
                archivos_finales.extend(destino / ex for ex in extraidos)
            else:
                archivos_finales.append(destino_archivo)

        # NAPSIS entrega estos archivos (directo, por correo, o dentro de un
        # ZIP) con un nombre propio que incluye un timestamp distinto cada
        # corrida (p.ej. archivo_4_20261129025338_1.txt) — si se dejara así,
        # se acumularían versiones viejas junto a las nuevas. Se detecta por
        # el nombre final (no por el del ZIP contenedor, que sí puede venir
        # como "a8833_...") y se renombra al patrón de siempre, limpiando
        # antes las versiones anteriores del mismo archivo.
        necesita_renombre = any(
            not p.name.lower().startswith("a8833") for p in archivos_finales)
        if necesita_renombre:
            vigentes = set(archivos_finales)
            for viejo in destino.glob(f"a8833_{i+1}_*.*"):
                if viejo not in vigentes:
                    viejo.unlink()

        partes = []
        for k, ruta in enumerate(archivos_finales, start=1):
            if necesita_renombre:
                ruta_final = destino / f"a8833_{i+1}_{k}{ruta.suffix or '.txt'}"
                if ruta != ruta_final:
                    ruta.replace(ruta_final)
            else:
                ruta_final = ruta
            size_kb = ruta_final.stat().st_size / 1024
            partes.append(f"{ruta_final.name} ({size_kb:.1f} KB)")
            descargados.append(ruta_final.name)

        print("✓  " + "  |  ".join(partes))

    return descargados


async def descargar_anio(page, anio: int, debug: bool = False) -> list:
    """
    Selecciona el año y descarga los archivos de actas.
    - Primera vez (2026): navega a la página de actas, que ya muestra 2026.
    - Años siguientes: cambia el selector estando ya en actas → la página se
      recarga con los datos del nuevo año sin salir de la sección.
    """
    print(f"\n{'═'*62}")
    print(f"  AÑO {anio}")
    print(f"{'═'*62}")

    # Si no estamos en la página de actas, ir allí (solo ocurre la primera vez)
    if "actfin" not in page.url:
        if not await ir_a_actas(page):
            return []

    # Cambiar el año en el selector (si ya es el año correcto, no hace nada)
    ok = await seleccionar_anio(page, anio)
    if not ok:
        print(f"  Se omite el año {anio}.")
        return []

    # Esperar a que la página esté completamente estable tras el cambio de año
    await page.wait_for_load_state("networkidle", timeout=15000)
    await page.wait_for_timeout(800)

    print(f"  ✓ Año {anio} seleccionado")

    destino = BASE_DIR / "NAPSIS" / str(anio) / "Actas"
    print(f"  Destino: {destino}\n")

    return await descargar_archivos(page, destino, debug=debug)


async def main(anios: list[int], headless: bool = False, debug: bool = False) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print()
    print("=" * 62)
    print("  DESCARGADOR DE ACTAS — NAPSIS")
    print("  Liceo María Luisa Bombal")
    print("=" * 62)
    print("  (Ctrl+C para interrumpir y ver resumen parcial)")

    resumen: dict[int, list] = {}

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=headless)
        context = await browser.new_context(accept_downloads=True)
        page    = await context.new_page()

        await login(page)

        try:
            for anio in anios:
                descargados = await descargar_anio(page, anio, debug=debug)
                resumen[anio] = descargados
        except KeyboardInterrupt:
            print("\n\n  ⚠ Interrumpido por el usuario (Ctrl+C)")

        # Resumen final
        print(f"\n{'═'*62}")
        print("  RESUMEN FINAL")
        print(f"{'═'*62}")
        total = 0
        for anio, archivos in resumen.items():
            n = len(archivos)
            total += n
            estado = "✓" if n > 0 else "⚠"
            print(f"  {estado} {anio}:  {n} archivo(s) descargado(s)")
            if debug:
                for nombre in archivos:
                    print(f"       · {nombre}")
        print(f"\n  Total: {total} archivo(s)")
        print(f"  Archivos en: {BASE_DIR / 'NAPSIS'}")
        print(f"{'═'*62}\n")

        try:
            input("  Presiona Enter para cerrar el navegador: ")
        except (KeyboardInterrupt, EOFError):
            pass
        try:
            await browser.close()
        except Exception:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Descarga las Actas de NAPSIS")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--año",   type=int,
                       help="Descargar solo este año (ej: --año 2025)")
    group.add_argument("--todos", action="store_true",
                       help=f"Descargar todos los años ({ANIOS_TODOS[0]}–{ANIOS_TODOS[-1]})")
    parser.add_argument("--headless", action="store_true",
                        help="Ejecutar sin ventana de navegador")
    parser.add_argument("--debug",    action="store_true",
                        help="Diagnóstico adicional")
    args = parser.parse_args()

    if args.todos:
        anios = ANIOS_TODOS
    elif args.año:
        anios = [args.año]
    else:
        anios = seleccionar_anios_interactivo()

    asyncio.run(main(anios, headless=args.headless, debug=args.debug))
