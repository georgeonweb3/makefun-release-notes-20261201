import os

# Release Notes From Real Life: one changelog line, at most 160 characters.
LINE = "v0.9.4 \u2014 Patched 'I'll start Monday' for the 212th time. Regression: Monday still arrives with the same body attached."
MAX_CHARS = 160


def entry_text():
    """Return the entry line, guarded against the competition's length gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    return LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
