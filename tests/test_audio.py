import numpy as np

from space_voice_copilot.audio import _pcm16_mono


def test_pcm_conversion_resamples_to_16khz() -> None:
    source = np.zeros((4_800, 1), dtype=np.float32)
    output = _pcm16_mono(source, input_rate=48_000)

    assert len(output) == 1_600 * 2

