"""It Works on My Machine: One Line Excuse. Writes one entry line to /output/entry.txt."""
import os
LINE = 'It works on my machine — the one machine where the cache is warm, the timezone is UTC, the env var is set, and nobody has clicked the button twice since 2023.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
