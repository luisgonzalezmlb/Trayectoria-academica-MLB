#!/usr/bin/env python3
"""
actualizar_todo.py
===================
Orquesta el pipeline completo de actualización del dashboard:
  1. Descarga Actas de NAPSIS      (descargar_actas_napsis.py)
  2. Descarga Detalle de NAPSIS    (descargar_detalle_napsis.py)
  3. Regenera el dashboard         (actualizar_dashboard.py)

Los pasos 1 y 2 se corren EN PARALELO por defecto (dos sesiones NAPSIS
simultáneas, para que ambas fuentes queden lo más cerca posible en el
tiempo). Si NAPSIS no tolera dos sesiones a la vez con el mismo usuario,
usar --secuencial.

Uso:
    python actualizar_todo.py                    # año actual, en paralelo
    python actualizar_todo.py --año 2026
    python actualizar_todo.py --secuencial        # actas, luego detalle
    python actualizar_todo.py --headless          # sin ventana de navegador
"""

import argparse
import concurrent.futures
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
REPORTES_DIR = SCRIPT_DIR / "Reportes"
PYTHON = sys.executable

AÑO_ACTUAL = datetime.now().year


def _logger(log_path: Path):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    f = log_path.open("a", encoding="utf-8")

    def log(msg: str = ""):
        linea = f"[{datetime.now():%H:%M:%S}] {msg}"
        print(linea, flush=True)
        f.write(linea + "\n")
        f.flush()

    return log, f


def correr(nombre: str, args: list[str], log) -> bool:
    inicio = time.time()
    log(f"▶ {nombre} iniciado ({' '.join(args)})")
    proc = subprocess.run(
        [PYTHON, *args], cwd=SCRIPT_DIR,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        stdin=subprocess.DEVNULL,
        # Sin stdin propio, un input() del subproceso (p. ej. el "Presiona
        # Enter para cerrar el navegador" de descargar_actas_napsis.py)
        # recibe EOF de inmediato en vez de quedar esperando una tecla que
        # nunca llega — la salida de este subproceso queda capturada en
        # silencio (no se ve en vivo), así que ese prompt invisible parecía
        # un cuelgue.
    )
    dur = time.time() - inicio
    ok = proc.returncode == 0
    estado = "✓" if ok else "✗"
    log(f"{estado} {nombre} terminó en {dur/60:.1f} min (código {proc.returncode})")
    if proc.stdout.strip():
        log(f"--- {nombre}: stdout ---\n{proc.stdout.strip()}")
    if proc.stderr.strip():
        log(f"--- {nombre}: stderr ---\n{proc.stderr.strip()}")
    return ok


def correr_en_paralelo(tareas: list[tuple[str, list[str]]], log) -> dict[str, bool]:
    resultados = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(tareas)) as ex:
        futuros = {ex.submit(correr, nombre, args, log): nombre for nombre, args in tareas}
        for fut in concurrent.futures.as_completed(futuros):
            resultados[futuros[fut]] = fut.result()
    return resultados


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Pipeline completo: Actas + Detalle + Dashboard")
    parser.add_argument("--año", type=int, default=AÑO_ACTUAL)
    parser.add_argument("--secuencial", action="store_true",
                         help="Correr Actas y Detalle uno tras otro (no en paralelo)")
    parser.add_argument("--headless", action="store_true")
    args = parser.parse_args()

    log_path = REPORTES_DIR / f"actualizar_todo_{datetime.now():%Y%m%d_%H%M%S}.log"
    log, f = _logger(log_path)

    flags_descarga = ["--año", str(args.año)]
    if args.headless:
        flags_descarga.append("--headless")

    log("=" * 60)
    log(f"  ACTUALIZACIÓN COMPLETA — año {args.año}")
    log(f"  Modo: {'secuencial' if args.secuencial else 'en paralelo'}")
    log("=" * 60)

    tareas = [
        ("Actas",   ["descargar_actas_napsis.py",   *flags_descarga]),
        ("Detalle", ["descargar_detalle_napsis.py", *flags_descarga]),
    ]

    if args.secuencial:
        ok_descargas = {nombre: correr(nombre, cmd, log) for nombre, cmd in tareas}
    else:
        ok_descargas = correr_en_paralelo(tareas, log)

    for nombre, ok in ok_descargas.items():
        if not ok:
            log(f"⚠ {nombre} terminó con errores — revisa el detalle más arriba. "
                f"El dashboard igual se regenera con lo que haya disponible.")

    log("\n" + "=" * 60)
    log("  REGENERANDO DASHBOARD")
    log("=" * 60)
    ok_dashboard = correr("Dashboard", ["actualizar_dashboard.py"], log)

    log("\n" + "=" * 60)
    log("  RESUMEN")
    log("=" * 60)
    for nombre, ok in {**ok_descargas, "Dashboard": ok_dashboard}.items():
        log(f"  {'✓' if ok else '✗'} {nombre}")
    log(f"\nLog completo: {log_path}")
    f.close()

    sys.exit(0 if ok_dashboard else 1)


if __name__ == "__main__":
    main()
