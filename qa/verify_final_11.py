import zipfile
from pathlib import Path

zip_path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief.zip")
with zipfile.ZipFile(zip_path) as z:
    names = z.namelist()
    index = z.read("nota-product-brief/index.html").decode("utf-8")
    readme = z.read("nota-product-brief/README.md").decode("utf-8")
    notes = z.read("nota-product-brief/speaker-notes.md").decode("utf-8")
    credits = z.read("nota-product-brief/CREDITS.md").decode("utf-8")
    print("slides", index.count('class="slide '))
    print("V5.5 in main text:", any("V5.5" in x for x in (index, readme, notes, credits)))
    print("V1.0 count in index:", index.count("V1.0"))
    print("cover subtitle:", "自动摘要、智能配图的多模态笔记助手" in index)
    print("closing quote:", "我也享受创造的乐趣" in index)
    print("old pages removed:", "摘要越来越容易" not in index, "工程底座" not in index)
    print("files:", len(names))
