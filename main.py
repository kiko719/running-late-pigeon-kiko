"""One-line excuse: the helmet became a pigeon nest."""
import os
from pathlib import Path

EXCUSE = (
    "I'm late because a pigeon turned my motorcycle helmet into a nest, "
    "complete with eggs, and evicting a new mother before breakfast felt illegal."
)
MAX_CHARS = 200


def check(text):
    problems = []
    if len(text) > MAX_CHARS:
        problems.append(f"too long: {len(text)} > {MAX_CHARS}")
    if not text:
        problems.append("empty")
    if text.strip() != text:
        problems.append("padded")
    if any(ch in text for ch in "\r\n"):
        problems.append("multi-line")
    if not text.isascii():
        problems.append("non-ascii")
    if not text.endswith("."):
        problems.append("must end with a full stop")
    if text.count(".") != 1:
        problems.append("must be exactly one sentence")
    return problems


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="ascii")
    return target


def run():
    problems = check(EXCUSE)
    if problems:
        raise SystemExit("; ".join(problems))
    written = emit(EXCUSE)
    assert written.read_text(encoding="ascii") == EXCUSE
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
