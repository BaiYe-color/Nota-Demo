from pathlib import Path

root = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\qa")

p = root / "cdp-check.mjs"
t = p.read_text(encoding="utf-8")
needle = '  await send("Log.enable");\n'
if 'await send("Emulation.setDeviceMetricsOverride", {\n    width: 1440,' not in t:
    t = t.replace(
        needle,
        '  await send("Log.enable");\n  await send("Emulation.setDeviceMetricsOverride", {\n    width: 1440,\n    height: 810,\n    deviceScaleFactor: 1,\n    mobile: false,\n  });\n',
    )
    print("added initial device metrics override")
needle2 = '    if (n === 10) await screenshot("qa-slide-10-normal.png");\n'
if 'await screenshot(`slide-${String(n).padStart(2, "0")}.png`);' not in t:
    t = t.replace(
        needle2,
        '    await screenshot(`slide-${String(n).padStart(2, "0")}.png`);\n' + needle2,
    )
    print("added per-slide captures")
p.write_text(t, encoding="utf-8")

p = root / "make_preview.py"
t = p.read_text(encoding="utf-8")
t = t.replace("for i in range(15):", "for i in range(13):")
p.write_text(t, encoding="utf-8")
print("preview range updated")
