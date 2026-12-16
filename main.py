import os
from pathlib import Path

LINE = (
    "Sorry — the blanket has filed for custody, the pillow is testifying "
    "against your alarm, and gravity just renewed our lease for five more minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
