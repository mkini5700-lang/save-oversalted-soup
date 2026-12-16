#!/usr/bin/env python3
"""Write one oversalted vegetable-soup rescue plan to entry.txt.

Standard library only, deterministic. The plan is the revised winner of
the four-way comparison in NOTES.md: it removes and saves salty broth,
replaces it with the same volume of boiling water plus unsalted bulk,
and only then rebalances flavour, because dilution is the one move
that actually lowers the salt concentration in twenty minutes.

Revision: this second version stores the plan as ordered lines and
validates its structure before writing -- the 120-word and
780-character limits (counting the trailing newline), steps 1-4 in
order, concrete amounts and times, no links, and exactly one closing
"Why it works" line -- then writes atomically with mode 0644 set
before os.replace and verifies the result by reading it back.
"""

import os
import re
import tempfile
from pathlib import Path

LINES = (
    "For a full 4-litre pot:",
    "1. Ladle out one-third of the broth, about 1.3 litres, pressing "
    "vegetables back with a spoon. Jar and refrigerate it to season a "
    "future pot; boil a kettle meanwhile.",
    "2. Replace with 1.3 litres boiling water. Add 300g frozen peas or "
    "grated carrot; simmer 8 minutes. Add no stock cube.",
    "3. Taste. If still salty, swap another 500ml broth for 500ml "
    "boiling water and simmer 3 minutes.",
    "4. Stir in 1 tablespoon lemon juice, 1 teaspoon sugar and "
    "2 tablespoons olive oil. Rest 2 minutes; serve with plain bread "
    "or rice.",
    "Why it works: swapping salty broth for unsalted volume truly "
    "dilutes salt, while acid, sweetness and fat rebalance flavour.",
)
ENTRY = "\n".join(LINES)

MAX_CHARS = 780  # gate limit, trailing newline included
MAX_WORDS = 120  # brief limit


def validate(text: str) -> bytes:
    """Enforce the gate and the brief; return the exact bytes to write."""
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank, no surrounding whitespace")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, limit is {MAX_WORDS}")
    if re.search(r"https?://|www\.", text, re.IGNORECASE):
        raise ValueError("entry must contain no links")
    steps = [line.split(".", 1)[0] for line in text.splitlines()
             if re.match(r"^[1-9]\. ", line)]
    if steps != ["1", "2", "3", "4"]:
        raise ValueError(f"numbered steps must run 1-4 in order, got {steps}")
    for token in ("1.3 litres", "300g", "500ml", "8 minutes",
                  "3 minutes", "2 minutes"):
        if token not in text:
            raise ValueError(f"entry is missing amount/time {token!r}")
    why = [line for line in text.splitlines()
           if line.startswith("Why it works:")]
    if len(why) != 1 or not text.splitlines()[-1].startswith("Why it works:"):
        raise ValueError("entry must end with one 'Why it works' line")
    data = (text + "\n").encode("utf-8")  # raises if not UTF-8 encodable
    chars = len(data.decode("utf-8"))
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, gate is 1..{MAX_CHARS}")
    return data


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then writable /output, else cwd."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        override = os.environ.get(var)
        if override:
            return Path(override)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path.cwd()


def main() -> None:
    data = validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    # Write beside the target and atomically replace it. mkstemp makes
    # mode 0600, so chmod 0644 before the replace (and again after) to
    # keep entry.txt readable by whichever user the grader reads as.
    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-",
                                    suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(data)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    os.chmod(target, 0o644)
    if target.read_bytes() != data:
        raise OSError(f"read-back check failed for {target}")


if __name__ == "__main__":
    main()
