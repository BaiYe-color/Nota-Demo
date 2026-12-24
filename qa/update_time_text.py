from pathlib import Path

root = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief")

p = root / "index.html"
t = p.read_text(encoding="utf-8")
t = t.replace("今天用十五分钟，回答两个问题", "今天用大约十三到十四分钟，回答两个问题")
t = t.replace("约 15 分钟。", "约 13–14 分钟。")
p.write_text(t, encoding="utf-8")

p = root / "speaker-notes.md"
t = p.read_text(encoding="utf-8")
t = t.replace("主编辑可以按页和章节补查", "主编可以按页和章节补查")
t = t.replace("需要时主编辑可按页或按章节回读", "需要时主编可按页或按章节回读")
p.write_text(t, encoding="utf-8")

print("time and wording updates done")
