from pathlib import Path

root = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\qa")

p = root / "cdp-check.mjs"
t = p.read_text(encoding="utf-8")
t = t.replace('check("13 slides detected", initial.count === 13, String(initial.count));', 'check("11 slides detected", initial.count === 11, String(initial.count));')
t = t.replace('check("overview lists all slides", overview.count === 13, String(overview.count));', 'check("overview lists all slides", overview.count === 11, String(overview.count));')
t = t.replace('notesAfterNav.page === "09 / 13"', 'notesAfterNav.page === "09 / 11"')
t = t.replace('for (let n = 1; n <= 13; n += 1) {', 'for (let n = 1; n <= 11; n += 1) {')
p.write_text(t, encoding="utf-8")

p = root / "make_preview.py"
t = p.read_text(encoding="utf-8")
t = t.replace("cols, rows = 5, 3", "cols, rows = 4, 3")
t = t.replace("for i in range(13):", "for i in range(11):")
p.write_text(t, encoding="utf-8")
print("counts set to 11")
