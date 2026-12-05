from openai import AsyncOpenAI


class ResponseWriter:
    def __init__(self, api_key: str, model: str, system_prompt: str) -> None:
        self._client = AsyncOpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
        self._model = model
        self._system_prompt = system_prompt

    async def suggest(self, recent_transcript: str) -> str:
        response = await self._client.chat.completions.create(
            model=self._model,
            temperature=0.8,
            max_tokens=160,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {
                    "role": "user",
                    "content": f"Fragmento reciente del Space:\n{recent_transcript[-4000:]}",
                },
            ],
        )
        return (response.choices[0].message.content or "[ESPERAR]").strip()

