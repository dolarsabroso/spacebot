from space_voice_copilot.audio import is_loopback


class Device:
    isloopback = True


def test_loopback_uses_device_property() -> None:
    assert is_loopback(Device())

