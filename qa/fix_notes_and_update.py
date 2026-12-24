from pathlib import Path
import runpy

p = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\speaker-notes.md")
raw = p.read_bytes().decode("utf-8")
raw = raw.replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")
p.write_text(raw, encoding="utf-8")

runpy.run_path(str(p.parent / "qa" / "update_notes_11.py"), run_name="__main__")

t = p.read_text(encoding="utf-8")
t = t.replace("## 01 封面 · 把材料变成可核对的笔记", "## 01 封面 · Nota Harness")
t = t.replace("第一，Nota 解决什么问题", "第一，Nota Harness 解决什么问题")
t = t.replace("用一句话说，Nota 是一个本地运行的知识工作台", "用一句话说，Nota Harness 是一个本地运行的知识工作台")
t = t.replace("Nota 的 token 与首个可读草稿速度优势明显", "Nota Harness 的 token 与首个可读草稿速度优势明显")
t = t.replace("Nota 的可读性与复习实用性", "Nota Harness 的可读性与复习实用性")
p.write_text(t, encoding="utf-8")
print("notes bytes", p.stat().st_size)
