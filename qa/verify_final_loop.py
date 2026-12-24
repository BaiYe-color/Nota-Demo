import zipfile
from pathlib import Path

zip_path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief.zip")
with zipfile.ZipFile(zip_path) as z:
    names = z.namelist()
    index = z.read("nota-product-brief/index.html").decode("utf-8")
    print("rhine-loop.js:", "nota-product-brief/rhine-loop.js" in names)
    print("slides:", index.count('class="slide '))
    print("rhine canvases:", index.count('class="rhine-loop"'))
    print("rhine script:", '<script src="rhine-loop.js"></script>' in index)
    print("V5.5 in index:", "V5.5" in index)
    print("files:", len(names))
