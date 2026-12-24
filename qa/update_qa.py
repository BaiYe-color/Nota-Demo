from pathlib import Path

p = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\qa\cdp-check.mjs")
t = p.read_text(encoding="utf-8")
repls = {
    'check("15 slides detected", initial.count === 15, String(initial.count));': 'check("13 slides detected", initial.count === 13, String(initial.count));',
    'check("overview lists all slides", overview.count === 15, String(overview.count));': 'check("overview lists all slides", overview.count === 13, String(overview.count));',
    'notesAfterNav.page === "09 / 15"': 'notesAfterNav.page === "09 / 13"',
    'for (let n = 1; n <= 15; n += 1) {': 'for (let n = 1; n <= 13; n += 1) {',
    'if (n === 11) await screenshot("qa-slide-11-normal.png");': 'if (n === 10) await screenshot("qa-slide-10-normal.png");\n    if (n === 11) await screenshot("qa-slide-11-normal.png");',
    '.arch-provider, .metric, .lifecycle-actions, .next-steps': '.arch-provider, .agent-node, .agent-cluster, .ctx-panel, .ctx-assembler, .ctx-scope, .ctx-rule, .agents-state, .metric, .lifecycle-actions, .next-steps',
}
for old, new in repls.items():
    if old not in t:
        print("NOT FOUND:", old[:100])
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8")
print("updated", p)
