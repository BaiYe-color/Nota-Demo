from pathlib import Path
import runpy
import zipfile

root = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief")
notes = root / "speaker-notes.md"
zip_path = root.parent / "nota-product-brief.zip"

with zipfile.ZipFile(zip_path) as z:
    icky = z.read("nota-product-brief/speaker-notes.md").decode("utf-8")

# Recover the UTF-8 text from the prior 13-page build, then reapply the 11-page edits.
notes.write_text(icky, encoding="utf-8")
runpy.run_path(str(root / "qa" / "update_notes_11.py"), run_name="__main__")

t = notes.read_text(encoding="utf-8")
t = t.replace("## 01 封面 · 把材料变成可核对的笔记", "## 01 封面 · Nota Harness")
t = t.replace("第一，Nota 解决什么问题", "第一，Nota Harness 解决什么问题")
t = t.replace("用一句话说，Nota 是一个本地运行的知识工作台", "用一句话说，Nota Harness 是一个本地运行的知识工作台")
t = t.replace("Nota 的 token 与首个可读草稿速度优势明显", "Nota Harness 的 token 与首个可读草稿速度优势明显")
t = t.replace("Nota 的可读性与复习实用性", "Nota Harness 的可读性与复习实用性")
notes.write_text(t, encoding="utf-8")
print("recovered", notes, "bytes", notes.stat().st_size)
