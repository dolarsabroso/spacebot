import asyncio
import json
from collections.abc import AsyncIterator, Iterator
from urllib.parse import urlencode

import websockets


class DeepgramTranscriber:
    def __init__(self, api_key: str, model: str, language: str) -> None:
        self.api_key = api_key
        self.params = {
            "model": model,
            "language": language,
            "encoding": "linear16",
            "sample_rate": "16000",
            "channels": "1",
            "interim_results": "true",
            "smart_format": "true",
            "punctuate": "true",
            "endpointing": "300",
            "utterance_end_ms": "1000",
        }

    async def transcribe(self, audio_chunks: Iterator[bytes]) -> AsyncIterator[dict[str, object]]:
        url = f"wss://api.deepgram.com/v1/listen?{urlencode(self.params)}"
        async with websockets.connect(
            url,
            additional_headers={"Authorization": f"Token {self.api_key}"},
            max_size=None,
        ) as socket:
            sender = asyncio.create_task(self._send_audio(socket, audio_chunks))
            try:
                async for raw_message in socket:
                    message = json.loads(raw_message)
                    if message.get("type") != "Results":
                        continue
                    alternatives = message.get("channel", {}).get("alternatives", [])
                    if not alternatives:
                        continue
                    transcript = alternatives[0].get("transcript", "").strip()
                    if transcript:
                        yield {
                            "text": transcript,
                            "is_final": bool(message.get("is_final")),
                            "speech_final": bool(message.get("speech_final")),
                        }
            finally:
                sender.cancel()
                await asyncio.gather(sender, return_exceptions=True)

    @staticmethod
    async def _send_audio(socket: object, audio_chunks: Iterator[bytes]) -> None:
        while True:
            chunk = await asyncio.to_thread(next, audio_chunks)
            await socket.send(chunk)

