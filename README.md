# Space Voice Copilot — MVP 1

Este prototipo genérico escucha una fuente de audio elegida por el operador, envía el
audio a Deepgram para transcripción y usa Groq para mostrar una respuesta sugerida de
un personaje sintético. No controla plataformas, no activa el micrófono, no publica y
no reproduce voz.

Por defecto no escribe audio ni transcripciones en disco. Aun así, el audio y el texto
se procesan en los proveedores configurados. Úsalo únicamente en conversaciones que
puedas grabar/procesar y avisa a los participantes cuando corresponda.

## 1. Requisitos

- Windows 10/11.
- Python 3.11 o 3.12.
- Un proyecto independiente en Deepgram y Groq.
- Claves API nuevas; no reutilices credenciales de otros proyectos.

## 2. Instalación

Abre PowerShell dentro de la carpeta del proyecto:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
```

Edita `.env` y añade `DEEPGRAM_API_KEY` y `GROQ_API_KEY`. No compartas ese archivo.

## 3. Comprobación sin escuchar audio

```powershell
space-copilot dry-run "El mercado volvió a cambiar y todos están buscando culpables."
```

Esto comprueba la personalidad y la conexión con Groq.

## 4. Encontrar el audio de X

```powershell
space-copilot devices
```

Busca un dispositivo marcado como `loopback`, normalmente relacionado con tus
altavoces o audífonos. Copia una parte distintiva del nombre a `AUDIO_DEVICE_NAME`
en `.env`. Si lo dejas vacío, el programa intenta usar el primer loopback encontrado.

## 5. Escuchar y sugerir

```powershell
space-copilot listen
```

Abre una conversación en vivo como oyente. Verás transcripciones parciales y, después
de intervenciones con suficiente contenido, una sugerencia. Termina con `Ctrl+C`.

## Límites deliberados del MVP

- No identifica de forma fiable quién habla.
- No almacena ni convierte voces en personajes.
- No clona voces.
- No entra ni habla automáticamente en un Space.
- No sustituye el consentimiento de los participantes.

El siguiente incremento será una interfaz con botón **Preparar respuesta**, historial
temporal y salida de voz autorizada hacia un micrófono virtual.

