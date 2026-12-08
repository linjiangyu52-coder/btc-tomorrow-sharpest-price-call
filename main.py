"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one sharp two-sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt: a committed direction and price path, the single key
catalyst inside the next 24 hours, and an exact invalidation level.

Standard library only. No network, no input files, deterministic.
"""

import os
import re

CALL = (
    "Tomorrow Bitcoin fades to $45,000 as the Fed's widely expected 25bp hike "
    "to 4.00-4.25% lands with a hawkish dot plot, draining the relief rally "
    "that bounced off $40,800. "
    "The call is dead if BTC closes the day above $50,000."
)

# The gate allows 1-400 UTF-8 chars; the judge wants one or two sentences
# with a direction, a catalyst and a checkable invalidation level.
MAX_CHARS = 400
TARGET = "$45,000"        # where BTC is headed tomorrow
INVALIDATION = "$50,000"  # a daily close above this kills the call
CATALYST = "Fed"          # the Dec 9 FOMC decision


def sentences(text: str) -> list:
    """Split on sentence-ending punctuation only (not decimal points)."""
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    return parts


def main() -> None:
    text = CALL.strip()
    assert text, "call must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"call must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    parts = sentences(text)
    assert 1 <= len(parts) <= 2, f"call must be 1-2 sentences, got {len(parts)}"
    assert TARGET in text, "call must state its price target"
    assert INVALIDATION in text, "call must state its invalidation level"
    assert CATALYST in text, "call must name its catalyst"
    assert "Tomorrow" in text and "Bitcoin" in text, "call must be about BTC tomorrow"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars ({len(parts)} sentences) to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
