"""One viral AI joke, one line.

Why this one: it flips the usual fear — instead of AI taking your
job, the AI hands in its notice first and you end up working for it.
Short, self-aware, and easy to repost with zero context needed.
"""

import os
from pathlib import Path

JOKE = "I asked AI to write my resignation letter. It quit first — now I work for it."

LIMIT = 140


def joke_ok(text):
    """A viral one-liner has to be exactly one line and short."""
    cleaned = text.strip()
    assert cleaned, "joke is empty"
    assert "\n" not in cleaned, "joke must fit on one line"
    assert len(cleaned) <= LIMIT, f"joke is {len(cleaned)} chars, limit {LIMIT}"
    assert "AI" in cleaned, "joke must actually be about AI"
    assert cleaned[-1] in ".!?", "one-liner needs a punchline ending"
    return cleaned


def emit():
    final = joke_ok(JOKE)
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(final + "\n", encoding="utf-8")
    print(final)


if __name__ == "__main__":
    emit()
