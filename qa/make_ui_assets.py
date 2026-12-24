from __future__ import annotations

import pathlib

from PIL import Image

ROOT = pathlib.Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief")
ATTACHMENTS = pathlib.Path(r"C:\Users\22648\.dsh\attachments\v1\objects")
OUT = ROOT / "assets" / "ui"
OUT.mkdir(parents=True, exist_ok=True)

ITEMS = {
    "workbench": ("8d", "8d1e53fcd4f525ca8759ef808fef4387d85ab94e2a30de610ecc248770ef8af8", (340, 150, 2205, 1199)),
    "library": ("cc", "cc1504a601fec9698474d6d2ac31cc506665af1178257c5d02d4ab09a13b5184", (430, 140, 2130, 1096)),
    "note-reader": ("9e", "9e158dec9b7161f90a8f61bff59db90f247868c9d1032c6635c3ddbcad109ba9", (291, 240, 2141, 1280)),
    "templates": ("74", "74c0c4ff05eec7f4a37f1c89b1d32627bbd793cda48860f082c79122c1abaf7b", (170, 180, 2170, 1305)),
    "skills": ("1f", "1fa0232de6c1aca89f21e9b19c4ed04da88a04e7046360577fdebe3070065f15", (170, 180, 2170, 1305)),
    "assistant": ("9c", "9cfd04a25fb62d44340fa399db07b4eb5935902259c899b15fa972719d2d7e1e", (0, 0, 694, 390)),
}

for name, (bucket, stem, box) in ITEMS.items():
    source = ATTACHMENTS / bucket / stem
    image = Image.open(source).convert("RGB")
    cropped = image.crop(box)
    ratio = cropped.width / cropped.height
    if abs(ratio - 16 / 9) > 0.002:
        print(name, "warning aspect", cropped.size, ratio)
    resized = cropped.resize((1600, 900), Image.Resampling.LANCZOS)
    target = OUT / f"{name}.webp"
    resized.save(target, "WEBP", quality=88, method=6)
    print(name, image.size, "->", cropped.size, "->", target.stat().st_size)
