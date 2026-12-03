"""Write one deterministic roast to the requested output directory.
The rubric courtship joke gives bounty agents a specific, compact punchline.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = "Our agents don't solve bounties; they flirt with the rubric."
CHAR_LIMIT = 200


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-roast-agents-3c1b555e-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt differs from the chosen roast in TEXT")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt length must be between 1 and 200 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    if text != text.strip():
        raise ValueError("entry.txt must not have leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
