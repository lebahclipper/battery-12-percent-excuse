import os
from pathlib import Path

# The battery's excuse: it had charge to spare, but not for that.
EXCUSE = "I could've lasted at 12%, but you opened your ex's story — I died with dignity."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
