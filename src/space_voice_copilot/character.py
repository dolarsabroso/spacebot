import json
from pathlib import Path
from typing import Any


def load_character(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_system_prompt(character: dict[str, Any]) -> str:
    voice = character.get("voice", {})
    tones = ", ".join(voice.get("tone", []))
    avoid = "; ".join(voice.get("avoid", []))
    catchphrases = ", ".join(character.get("catchphrases", [])) or "ninguna obligatoria"
    examples = character.get("examples", [])
    examples_text = "\n".join(f"- {item}" for item in examples) or "- Sin ejemplos todavía."

    return f"""Eres el motor de escritura del personaje {character['name']}.
No digas que eres la persona que está hablando ni imites a una persona real.
Divulgación del personaje: {character.get('disclosure', '')}
Misión: {character.get('mission', '')}
Tono: {tones}
Idioma: {voice.get('language', 'español')}
Longitud: {voice.get('response_length', 'breve')}
Muletillas permitidas: {catchphrases}
Evita: {avoid}

Ejemplos de estilo:
{examples_text}

Tu tarea es proponer UNA intervención oral breve que responda al fragmento reciente.
No inventes contexto. Si el fragmento no es suficiente, responde exactamente: [ESPERAR]
Devuelve únicamente la intervención, sin explicación, comillas ni etiquetas.
"""

