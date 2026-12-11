from pathlib import Path

SETUP = "Sorry I'm late: I left on time"
TWIST = "but my train, my umbrella, and my dignity all chose different platforms."
ENTRY = ", ".join((SETUP, TWIST))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
