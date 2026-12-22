"""Report duration and format for local PCM WAV files."""
import argparse
import json
from pathlib import Path
import wave


def describe(path):
    with wave.open(str(path), "rb") as audio:
        rate = audio.getframerate()
        frames = audio.getnframes()
        return {"file": path.name, "frames": frames, "sample_rate": rate,
                "channels": audio.getnchannels(), "sample_bits": audio.getsampwidth() * 8,
                "duration_seconds": frames / rate}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    report = []
    failed = False
    for path in args.files:
        try:
            report.append(describe(path))
        except (OSError, EOFError, wave.Error) as error:
            report.append({"file": path.name, "error": str(error) or "incomplete WAV header"})
            failed = True
    print(json.dumps(report, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
