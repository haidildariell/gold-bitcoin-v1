"""Gold or Bitcoin: One Line, One Year Out.

Builds the one-line entry from named parts and writes it to
/output/entry.txt. Deterministic, stdlib only.
"""

import hashlib
import os


def build_entry() -> str:
    claim = "Gold wins in a year"
    evidence = "central banks buy 1,000+ tonnes annually"
    contrast = "its low volatility beats Bitcoin's"
    risk = "the risk is real yields rising"
    parts = [claim + ":", evidence + ",", "and " + contrast + ";", risk + "."]
    return " ".join(parts)


def check_digest(text: str) -> None:
    digest = hashlib.md5(text.encode("utf-8")).hexdigest()
    if digest != "9edb5bc20a57c3c22ab177090020b851":
        raise ValueError(f"md5 mismatch: {digest}")


def validate_entry(text: str) -> None:
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) != 134:
        raise ValueError(f"expected 134 chars, got {len(text)}")
    check_digest(text)


def main() -> None:
    entry = build_entry()
    validate_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
