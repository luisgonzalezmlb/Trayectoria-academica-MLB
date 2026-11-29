#!/usr/bin/env python3
"""
gmail_napsis.py
===============
Desde nov-2026, cuando hay que regenerar algunos archivos de "Actas de
calificaciones" (en particular el archivo 4, notas por asignatura, y el 5),
NAPSIS no los entrega como descarga directa en el navegador: manda un
correo cuando el reporte queda listo. Este módulo solo detecta que ESE
correo llegó — no abre su link — y descargar_actas_napsis.py usa esa señal
para volver a pedir el archivo en NAPSIS y descargarlo con el botón
"Descargar" (vía ya probada, mucho más confiable que el link del correo:
ese link puede confundirse con otras URLs del cuerpo del correo, o quedar
invalidado si se genera una versión más nueva entre medio).

Credenciales OAuth (Gmail API, scope readonly) — FUERA del repo:
    ~/.config/napsis_gmail/credentials.json   (descargado desde Google Cloud
                                                Console: proyecto con Gmail
                                                API habilitada, credencial
                                                OAuth tipo "Desktop app")
    ~/.config/napsis_gmail/token.json         (se genera solo tras autorizar
                                                una vez en el navegador)

Dependencias:
    pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib

La cuenta que recibe el correo es luis.gonzalez@marialuisabombal.cl (no la
personal) — la autorización OAuth (run_local_server) hay que hacerla
iniciando sesión con ESA cuenta.
"""

import time
from datetime import datetime
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
CONFIG_DIR = Path.home() / ".config" / "napsis_gmail"
CREDENTIALS_FILE = CONFIG_DIR / "credentials.json"
TOKEN_FILE = CONFIG_DIR / "token.json"

# Confirmados con un correo real (26-nov-2026): remitente "Napsis SND
# <snd@napsis.cl>", asunto "Reporte generado por Napsis finalizado".
NAPSIS_SENDER_HINT = "snd@napsis.cl"
NAPSIS_SUBJECT_HINT = "Reporte generado por Napsis finalizado"


def _gmail_service():
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                raise RuntimeError(
                    f"Falta {CREDENTIALS_FILE} — descárgalo desde Google Cloud "
                    "Console (credencial OAuth tipo 'Desktop app' con la Gmail "
                    "API habilitada) y colócalo ahí."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("gmail", "v1", credentials=creds)


def esperar_correo_listo(despues_de: datetime, timeout_s: int = 900,
                          intervalo_s: int = 10) -> bool:
    """
    Espera (reintentando) a que llegue el correo de NAPSIS confirmando que
    el reporte quedó listo. Devuelve True apenas aparece, o False si se
    agota `timeout_s` sin que llegue.
    """
    service = _gmail_service()
    query = (f'from:{NAPSIS_SENDER_HINT} subject:"{NAPSIS_SUBJECT_HINT}" '
             f"after:{int(despues_de.timestamp())}")
    esperado = 0
    while True:
        resultado = service.users().messages().list(
            userId="me", q=query, maxResults=1).execute()
        if resultado.get("messages"):
            return True
        if esperado >= timeout_s:
            return False
        time.sleep(intervalo_s)
        esperado += intervalo_s
