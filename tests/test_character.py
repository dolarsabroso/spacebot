from space_voice_copilot.character import build_system_prompt


def test_prompt_contains_identity_guardrail() -> None:
    character = {
        "name": "Synthetic Host",
        "mission": "Comentar",
        "disclosure": "Personaje sintético",
        "voice": {"tone": ["irónico"], "avoid": ["inventar"]},
    }

    prompt = build_system_prompt(character)

    assert "Synthetic Host" in prompt
    assert "No digas que eres la persona" in prompt
    assert "[ESPERAR]" in prompt

