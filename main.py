from pathlib import Path

# One tagline, written exactly as judged.

TAGLINE = (
    "Nightshift counts every payment in the real x402 "
    "agent-payments economy on-chain—corrections public."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
