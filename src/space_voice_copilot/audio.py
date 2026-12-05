from collections.abc import Iterator

import numpy as np


def audio_devices() -> list[object]:
    # SoundCard initializes the host audio server during import. Import lazily so
    # non-audio commands and tests can run on machines without an audio service.
    import soundcard as sc

    return list(sc.all_microphones(include_loopback=True))


def is_loopback(device: object) -> bool:
    return bool(getattr(device, "isloopback", False)) or "loopback" in str(device).lower()


def find_loopback_device(name_fragment: str = "") -> object:
    devices = audio_devices()
    candidates = [device for device in devices if is_loopback(device)]
    if name_fragment:
        match = next(
            (device for device in candidates if name_fragment.lower() in str(device).lower()),
            None,
        )
        if match is None:
            raise RuntimeError(f"No encontré un loopback que contenga: {name_fragment}")
        return match
    if not candidates:
        raise RuntimeError(
            "No encontré un dispositivo loopback. Ejecuta `space-copilot devices` y "
            "configura AUDIO_DEVICE_NAME."
        )
    return candidates[0]


def _pcm16_mono(audio: np.ndarray, input_rate: int, output_rate: int = 16_000) -> bytes:
    mono = audio.mean(axis=1) if audio.ndim > 1 else audio
    if input_rate != output_rate:
        output_length = max(1, round(len(mono) * output_rate / input_rate))
        source = np.arange(len(mono), dtype=np.float64)
        target = np.linspace(0, max(0, len(mono) - 1), output_length)
        mono = np.interp(target, source, mono)
    clipped = np.clip(mono, -1.0, 1.0)
    return (clipped * 32767).astype("<i2").tobytes()


def pcm_chunks(device: object, input_rate: int, chunk_ms: int = 100) -> Iterator[bytes]:
    frames = round(input_rate * chunk_ms / 1000)
    with device.recorder(samplerate=input_rate, channels=1, blocksize=frames) as recorder:
        while True:
            block = recorder.record(numframes=frames)
            yield _pcm16_mono(block, input_rate)

