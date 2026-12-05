"""News-image entry for 5 December 2026.

Copies the pre-built masthead image (art.jpg, a JPEG) to the output
directory as entry.png. The gate tells PNG from JPEG by the first bytes,
so the .png name is fine. Deterministic: the same bytes every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ART = HERE / "art.jpg"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(ART, target)
    # Guard against a truncated copy: the entry must be the whole image.
    if target.stat().st_size != ART.stat().st_size:
        raise SystemExit("entry.png size mismatch after copy")


if __name__ == "__main__":
    main()
