import asyncio
import time
from collections import deque

from .audio import find_loopback_device, pcm_chunks
from .character import build_system_prompt, load_character
from .config import Settings
from .deepgram import DeepgramTranscriber
from .llm import ResponseWriter


async def dry_run(settings: Settings, text: str) -> str:
    settings.require_groq()
    character = load_character(settings.character_path)
    writer = ResponseWriter(
        api_key=settings.groq_api_key,
        model=settings.groq_model,
        system_prompt=build_system_prompt(character),
    )
    return await writer.suggest(text)


async def listen(settings: Settings) -> None:
    settings.require_live_keys()
    device = find_loopback_device(settings.audio_device_name)
    print(f"Audio: {device}")
    print("Escuchando. Ctrl+C para terminar. No se guardan audio ni transcripciones.\n")

    character = load_character(settings.character_path)
    writer = ResponseWriter(
        api_key=settings.groq_api_key,
        model=settings.groq_model,
        system_prompt=build_system_prompt(character),
    )
    transcriber = DeepgramTranscriber(
        api_key=settings.deepgram_api_key,
        model=settings.deepgram_model,
        language=settings.deepgram_language,
    )
    chunks = pcm_chunks(device, settings.audio_input_sample_rate)
    context: deque[str] = deque(maxlen=20)
    last_suggestion_at = 0.0

    async for event in transcriber.transcribe(chunks):
        text = str(event["text"])
        if not event["is_final"]:
            print(f"\r… {text[:120]:<120}", end="", flush=True)
            continue

        print(f"\r✓ {text:<120}")
        context.append(text)
        now = time.monotonic()
        if len(text) < settings.min_utterance_chars:
            continue
        if now - last_suggestion_at < settings.suggestion_cooldown_seconds:
            continue

        last_suggestion_at = now
        suggestion = await writer.suggest("\n".join(context))
        if suggestion != "[ESPERAR]":
            print(f"\nSUGERENCIA PARA EL PERSONAJE:\n{suggestion}\n")


def run(coroutine: object) -> object:
    try:
        return asyncio.run(coroutine)
    except KeyboardInterrupt:
        print("\nSesión terminada. No se guardó una transcripción.")
        return None

