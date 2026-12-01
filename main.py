"""Last Words at 1 Percent: write the phone's farewell line."""

import os

LINE = "1%. Find My gets my last breath, so your 'stuck in traffic' alibi dies with me."


def check_gate(text):
    """Mirror the sealed gate: UTF-8, 1-200 chars, not only whitespace."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry differs from the intended line"
    check_gate(written)


if __name__ == "__main__":
    main()
