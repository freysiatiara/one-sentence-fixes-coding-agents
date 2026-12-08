"""Write one system prompt line for AI coding agents to /output/entry.txt.

The sentence targets a real failure mode — hallucinated API calls written
from memory instead of checked against the real library — and closes the
loop by forcing the agent to open the real docs or source and quote the
exact signature before writing any call.

Stdlib only. Output is written with plain open/write and chmod 0644.
"""

import os

SENTENCE = (
    "Before calling any library function, open its real docs or source "
    "and quote the exact signature; never write a call from memory alone."
)


def resolve_output_path():
    """Resolve where entry.txt goes, in priority order."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate_entry(text):
    """Guard the entry before any write: must be valid UTF-8, non-empty,
    and 1-200 characters. Fails loudly (non-zero exit) otherwise."""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8: {exc}")
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry must not be empty")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    return text


def main():
    validate_entry(SENTENCE)
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    print(main())
