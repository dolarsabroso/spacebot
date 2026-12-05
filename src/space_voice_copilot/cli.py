import argparse

from .app import dry_run, listen, run
from .audio import audio_devices, is_loopback
from .config import Settings


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="space-copilot")
    commands = root.add_subparsers(dest="command", required=True)
    commands.add_parser("devices", help="Lista fuentes de audio, incluidos loopbacks.")
    dry = commands.add_parser("dry-run", help="Genera una sugerencia sin escuchar audio.")
    dry.add_argument("text", help="Fragmento de conversación para probar.")
    commands.add_parser("listen", help="Transcribe el audio del sistema y sugiere respuestas.")
    return root


def main() -> None:
    args = parser().parse_args()
    settings = Settings()
    try:
        if args.command == "devices":
            for index, device in enumerate(audio_devices()):
                marker = " [loopback]" if is_loopback(device) else ""
                print(f"{index}: {device}{marker}")
        elif args.command == "dry-run":
            result = run(dry_run(settings, args.text))
            if result:
                print(result)
        elif args.command == "listen":
            run(listen(settings))
    except (RuntimeError, ValueError, FileNotFoundError) as error:
        raise SystemExit(f"Error: {error}") from error


if __name__ == "__main__":
    main()

