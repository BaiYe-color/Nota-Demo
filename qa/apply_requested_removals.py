from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
(path.parent / "qa" / "index.before-requested-removals.html").write_text(text, encoding="utf-8")

# 1. Remove the trust-gap page.
start = text.index("        <!-- 02 · The trust gap -->")
end = text.index("        <!-- 03 · Product snapshot -->")
text = text[:start] + text[end:]

# 2. Remove the engineering-status page.
start = text.index("        <!-- 12 · Engineering dossier -->")
end = text.index("        <!-- 13 · Closing -->")
text = text[:start] + text[end:]

# 3. Cover title, subtitle, browser labels, version.
text = text.replace(
    '<meta name="description" content="Nota V5.5 产品与技术汇报：产品价值、功能全景、技术实现、工程现状与下一步建议。">',
    '<meta name="description" content="Nota Harness V1.0 产品与技术汇报：产品价值、功能全景与技术实现。">',
)
text = text.replace("<title>Nota · 产品与技术汇报</title>", "<title>Nota Harness · 产品与技术汇报</title>")
text = text.replace('<main id="stage" aria-label="Nota 产品与技术汇报">', '<main id="stage" aria-label="Nota Harness 产品与技术汇报">')
text = text.replace(
    '<section class="slide slide--cover" data-title="把材料变成可核对的笔记" data-section="Nota · Product brief">',
    '<section class="slide slide--cover" data-title="Nota Harness" data-section="Nota · Product brief">',
)
text = text.replace('<span class="cover-edition">Product &amp; technology brief<br>V5.5 · 当前副本</span>', '<span class="cover-edition">Product &amp; technology brief<br>V1.0 · 当前副本</span>')
text = text.replace('<h1>把材料变成<br><span class="accent">可核对的笔记</span></h1>', '<h1>Nota <span class="accent">Harness</span></h1>')
text = text.replace('<p class="cover-sub">Nota 产品与技术汇报</p>', '<p class="cover-sub">自动摘要、智能配图的多模态笔记助手</p>')

# 4. All V5.5 in the deck -> V1.0.
text = text.replace("V5.5", "V1.0")

# Cover presenter notes: removed problem-page-era framing.
text = text.replace(
    "今天用大约十三到十四分钟，回答两个问题：Nota 解决什么问题，以及它靠什么实现。",
    "今天用大约十二到十三分钟，回答两个问题：Nota Harness 解决什么问题，以及它靠什么实现。",
)
text = text.replace(
    "<li>先给判断：Nota 不是另一个摘要工具，而是把证据、调度和恢复放进生成流程的本地知识工作台。</li>",
    "<li>先给判断：Nota Harness 不是另一个摘要工具，而是把证据、协作和上下文管理放进生成流程的本地多模态笔记助手。</li>",
)
text = text.replace(
    "<li>汇报分为产品、技术、判断三段；每段都只保留能支撑结论的内容。</li>",
    "<li>汇报分为产品、技术与收尾三段；每段都只保留能支撑结论的内容。</li>",
)
text = text.replace(
    "<li>演示假设：面向产品与技术团队，16:9 屏幕，浏览器离线播放，约 13–14 分钟。</li>",
    "<li>演示假设：面向产品与技术团队，16:9 屏幕，浏览器离线播放，约 12–13 分钟。</li>",
)

# 5. Closing page: replace business wrap-up copy with the requested quote.
closing_start = text.index("        <!-- 13 · Closing -->")
closing_end = text.index("      </main>")
closing = text[closing_start:closing_end]

closing = closing.replace(
    'data-title="从能生成到敢使用" data-section="Outlook"',
    'data-title="Agent 开发如同推动巨石的西西弗斯" data-section="Closing"',
)
closing = closing.replace('<span class="cover-edition">Outlook / 03<br>Discussion</span>', '<span class="cover-edition">Outlook / 03<br>Closing</span>')

copy_start = closing.index('            <div class="closing-copy">')
copy_end = closing.index('            <footer class="cover-foot">')
new_quote = '''            <div class="closing-quote">
              <h1>Agent 开发如同<br><span class="fine">推动巨石的西西弗斯</span></h1>
              <p class="closing-quote__body">即使模型迭代滚滚而来<br><span class="accent">我也享受创造的乐趣</span></p>
            </div>
'''
closing = closing[:copy_start] + new_quote + closing[copy_end:]

closing = closing.replace('            <div class="closing-mark">Open discussion<br>Q &amp; A</div>\n', '')
closing = closing.replace('            <div class="closing-thanks"><strong>谢谢</strong><span>讨论 · 反馈 · 下一步</span></div>\n', '')
closing = closing.replace('<span>Nota V1.0 · 产品与技术汇报</span>', '<span>Nota Harness V1.0 · 产品与技术汇报</span>')

old_notes_start = closing.index('          <div class="slide-notes" hidden>')
old_notes_end = closing.index('          </div>', old_notes_start) + len('          </div>')
new_notes = '''          <div class="slide-notes" hidden>
            <p><strong>收尾：</strong>Agent 开发如同推动巨石的西西弗斯；即使模型迭代滚滚而来，我也享受创造的乐趣。</p>
            <ul>
              <li>停一停，让这句话落下来；这不是功能总结，而是对 Agent 开发日常的自白。</li>
              <li>如果进入讨论，可以简单说“谢谢”，然后开始交流。</li>
            </ul>
          </div>'''
closing = closing[:old_notes_start] + new_notes + closing[old_notes_end:]
text = text[:closing_start] + closing + text[closing_end:]

# 6. Renumber comments and folios after the removals.
comment_counter = 0
def comment_number(match):
    global comment_counter
    comment_counter += 1
    return f"        <!-- {comment_counter:02d} · {match.group(1)} -->"

text = re.sub(r"(?m)^        <!-- \d{2} · (.+?) -->$", comment_number, text)

folio_counter = 0
def folio(match):
    global folio_counter
    folio_counter += 1
    return f'<span class="folio">{folio_counter:02d} / {comment_counter}</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)

path.write_text(text, encoding="utf-8")
print("comments", comment_counter, "folios", count, "bytes", path.stat().st_size)
