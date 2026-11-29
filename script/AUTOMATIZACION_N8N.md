# Automatización del pipeline con n8n (PC secundario)

Objetivo: `actualizar_todo.py` corre solo, en dos modalidades:
- **Programado**: cada cierto tiempo, dentro de un rango horario.
- **A demanda**: le escribes a un bot de Telegram desde el celular, donde sea.

En ambos casos, n8n te avisa por Telegram cuando termina (o si falló).

---

## Fase 0 — Prerrequisitos en ESTE computador

Todo lo de hoy (credenciales, dependencias de Python) vive en el perfil de
Windows de cada PC — NO se sincroniza por Google Drive. Hay que repetirlo acá:

1. **Confirmar la ruta de Drive**: que la carpeta del proyecto quede
   exactamente en `G:\Mi unidad\Proyectos\Trayectoria académica MLB` (si
   Drive la monta en otra letra en este PC, hay que ajustar esa ruta en
   todos lados, incluido el nodo "Correr pipeline" de la Fase 3).
2. **Python + dependencias**:
   ```powershell
   cd "G:\Mi unidad\Proyectos\Trayectoria académica MLB\script"
   pip install -r requirements.txt
   playwright install chromium
   ```
3. **Credenciales de NAPSIS** — crear `C:\Users\<tu usuario>\.config\napsis\credentials.json`
   con el mismo usuario y contraseña que ya tienes en el PC principal (mismo
   formato: `{"usuario": "...", "password": "..."}`) — **no copiar la
   contraseña en ningún archivo de este repo**, solo en ese archivo local.
4. **Credenciales de Gmail** (para que `descargar_actas_napsis.py` espere el
   correo de archivo 4) — copiar `credentials.json` de
   `C:\Users\Luis\.config\napsis_gmail\` del PC principal a la misma ruta en
   este PC, y luego correr una vez a mano para generar el `token.json` propio
   de este PC (pide iniciar sesión con `luis.gonzalez@marialuisabombal.cl`
   en el navegador que se abre):
   ```powershell
   python -c "from gmail_napsis import _gmail_service; _gmail_service(); print('Token guardado')"
   ```
5. **Git**: confirmar que `git` esté instalado y que el repo tenga acceso de
   push a GitHub desde este PC (si `actualizar_dashboard.py` hace commit
   automático, como en el PC principal).
6. Probar el pipeline completo una vez a mano ANTES de automatizar nada:
   ```powershell
   python actualizar_todo.py --año 2026
   ```

---

## Fase 1 — Instalar n8n en el PC secundario

1. Instalar [Node.js](https://nodejs.org) (LTS) si no está instalado.
2. Instalar n8n:
   ```powershell
   npm install -g n8n
   ```
3. Probar que arranca:
   ```powershell
   n8n start
   ```
   Abre `http://localhost:5678` en el navegador — la primera vez pide crear una
   cuenta local (solo para ti, queda en ese PC). Déjalo así por ahora, lo
   dejamos corriendo solo más abajo (Fase 4).

---

## Fase 2 — Crear el bot de Telegram (2 minutos)

1. En Telegram, busca **@BotFather** y mándale `/newbot`.
2. Dale un nombre y un usuario (debe terminar en `bot`, ej. `mlb_dashboard_bot`).
3. BotFather te entrega un **token** (algo como `123456789:AAExxxxx...`) — cópialo,
   lo vas a pegar en n8n en la Fase 3.
4. Mándale **cualquier mensaje** a tu bot nuevo desde tu cuenta de Telegram
   (ej. "hola") — si no, n8n no puede identificar a quién responderte.

---

## Fase 3 — Armar el workflow en n8n

Ya está armado como archivo para importar: `script/n8n_workflow_actualizar_dashboard.json`
(mismo repo/carpeta de Drive). En n8n: menú (⋮) → **Import from File** → elegir
ese archivo. Quedan 3 cosas por rellenar a mano (no se pueden exportar/importar):

1. **Credencial de Telegram** (en los 2 nodos que la usan): crear una credencial
   nueva tipo "Telegram API" y pegar el token del bot (Fase 2).
2. **Chat ID** en el nodo "Avisar por Telegram": reemplazar
   `PEGAR_TU_CHAT_ID_AQUI` por tu chat ID (aparece en la ejecución de prueba
   del nodo "A demanda (Telegram)" después de mandarle un mensaje al bot).
3. **Ruta del comando** en el nodo "Correr pipeline": confirmar que
   `G:\Mi unidad\Proyectos\Trayectoria académica MLB\...` es la ruta real en
   ESTE computador (Google Drive a veces monta en otra letra de unidad) —
   ajustar si es distinta.

El horario del nodo "Programado" (`0 8-18/2 * * 1-5` = cada 2 h, de 8 a 18 h,
lunes a viernes) se puede cambiar desde la UI del nodo sin tocar el JSON.

Si la importación falla por alguna incompatibilidad de versión de n8n, armar
los mismos 4 nodos a mano siguiendo esta referencia:

### Nodo 1 — "Programado" (Schedule Trigger)
- Tipo: **Schedule Trigger**
- Define el patrón que quieras, por ejemplo "cada 2 horas, de 8 a 18 h": en
  modo **Cron**, expresión `0 8-18/2 * * 1-5` (de lunes a viernes). Ajusta a
  tu gusto desde la UI (tiene un modo visual, no hace falta escribir cron a mano).

### Nodo 2 — "A demanda" (Telegram Trigger)
- Tipo: **Telegram Trigger**
- Credencial nueva: pega el **token** del bot (Fase 2).
- Trigger on: **Message**.
- (Opcional) En un nodo **IF** después, puedes filtrar para que solo reaccione
  si el mensaje es exactamente `/actualizar`, así no se dispara con cualquier
  cosa que le escribas al bot.

### Nodo 3 — "Correr pipeline" (Execute Command)
- Tipo: **Execute Command**
- Command:
  ```
  python "G:\Mi unidad\Proyectos\Trayectoria académica MLB\script\actualizar_todo.py" --headless
  ```
- Conectar **ambos** triggers (Nodo 1 y Nodo 2) a este mismo nodo.

### Nodo 4 — "Avisar por Telegram" (Telegram → Send a text message)
- Tipo: **Telegram**
- Misma credencial del bot.
- Chat ID: el tuyo (n8n lo detecta solo si vino del Telegram Trigger; para el
  disparo programado, hay que poner tu chat ID fijo — aparece en la ejecución
  de prueba del Telegram Trigger, en el panel de n8n).
- Texto, usando el resultado del nodo anterior:
  ```
  {{ $json.exitCode === 0 ? "✅ Dashboard actualizado" : "❌ Falló (código " + $json.exitCode + ")" }}
  ```
- Conectar el Nodo 3 → Nodo 4.

Guardar y **activar** el workflow (switch arriba a la derecha).

---

## Fase 4 — Dejar n8n corriendo siempre (incluso tras reiniciar el PC)

Sin esto, los triggers no funcionan si el PC se reinicia o cierras la sesión.

1. Crear un archivo `iniciar_n8n.vbs` (evita que se abra una ventana de consola):
   ```vbscript
   Set objShell = CreateObject("WScript.Shell")
   objShell.Run "n8n start", 0, False
   ```
2. En el **Programador de tareas de Windows** (Task Scheduler):
   - Nueva tarea → Desencadenador: **Al iniciar sesión** (o "Al iniciar el
     sistema" si prefieres que no dependa de tener sesión abierta).
   - Acción: ejecutar `wscript.exe` con argumento la ruta completa a
     `iniciar_n8n.vbs`.
3. Reinicia el PC una vez para confirmar que `http://localhost:5678` levanta solo.

---

## Resumen de lo que queda

- El PC secundario tiene que quedar **encendido y conectado** para que esto
  funcione (ya lo hablamos: tú puedes dejarlo prendido sin problema).
- Disparo programado: automático, según el horario del Nodo 1.
- Disparo a demanda: escríbele a tu bot de Telegram desde donde estés.
- En ambos casos, Telegram te avisa cuando termina.
