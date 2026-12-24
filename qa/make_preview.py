from __future__ import annotations

import html
import pathlib
import re

from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief")
text = (root / "index.html").read_text(encoding="utf-8")
titles = [html.unescape(x) for x in re.findall(r'data-title="([^"]+)"', text)]
print("titles", len(titles))

cols, rows = 4, 3
margin, gap, label_h = 28, 18, 36
col_w = 332
thumb_h = round(col_w * 810 / 1440)
row_h = thumb_h + label_h
w = margin * 2 + cols * col_w + (cols - 1) * gap
h = margin * 2 + rows * row_h + (rows - 1) * gap

canvas = Image.new("RGB", (w, h), "#121210")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 15)
    font_num = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 15)
except Exception:
    font_title = ImageFont.load_default()
    font_num = ImageFont.load_default()

for i in range(11):
    slide_no = i + 1
    col, row = i % cols, i // cols
    x = margin + col * (col_w + gap)
    y = margin + row * (row_h + gap)
    img = Image.open(root / "qa" / f"slide-{slide_no:02d}.png").convert("RGB")
    img = img.resize((col_w, thumb_h), Image.Resampling.LANCZOS)
    canvas.paste(img, (x, y))
    draw.rectangle([x, y, x + col_w - 1, y + thumb_h - 1], outline="#34322c", width=1)
    draw.text((x, y + thumb_h + 8), f"{slide_no:02d}", font=font_num, fill="#f26a00")
    title = titles[i] if i < len(titles) else ""
    max_width = col_w - 38
    while draw.textlength(title, font=font_title) > max_width and len(title) > 1:
        title = title[:-1]
    if title != titles[i]:
        title = title[:-1] + "…"
    draw.text((x + 31, y + thumb_h + 8), title, font=font_title, fill="#d9d3c6")

out = root / "preview.png"
canvas.save(out, optimize=True)
print("preview", canvas.size, out.stat().st_size)
