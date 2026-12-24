from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
backup = path.parent / "qa" / "index.before-round3.html"
backup.write_text(text, encoding="utf-8")

new_assistant = '''        <!-- 07 · Assistant -->
        <section class="slide slide--assistant" data-title="智能助手" data-section="Product · Assistant" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Assistant</span>
            <span class="folio">07 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">智能助手</h2>
            <p class="head-note">从工作台右下角的入口进入；<br>本机查系统，写作模型动笔。</p>
          </header>
          <div class="assistant-view">
            <div class="assistant-context">
              <figure class="assistant-context__frame">
                <img src="assets/ui/workbench-entry.webp" width="2549" height="1403" alt="Nota 工作台界面，右下角有智能助手入口">
                <div class="assistant-lens" aria-hidden="true"></div>
                <span class="assistant-entry-label">从这里进入</span>
              </figure>
            </div>
            <figure class="assistant-panel-shot">
              <img src="assets/ui/assistant-full.webp" width="694" height="1156" alt="Nota 智能助手完整界面：本机与写作模型模式">
              <figcaption>打开后的智能助手界面</figcaption>
            </figure>
          </div>
          <footer class="assistant-abilities" aria-label="智能助手能力">
            <div class="assistant-ability">
              <span class="assistant-ability__no">01</span>
              <div>
                <h3>了解系统操作</h3>
                <p>页面、记录与只读诊断</p>
              </div>
            </div>
            <div class="assistant-ability">
              <span class="assistant-ability__no">02</span>
              <div>
                <h3>分析运行报错</h3>
                <p>当前阶段与失败原因</p>
              </div>
            </div>
            <div class="assistant-ability">
              <span class="assistant-ability__no">03</span>
              <div>
                <h3>辅助写笔记</h3>
                <p>写作模型模式下的问答、起草与修改</p>
              </div>
            </div>
            <div class="assistant-ability">
              <span class="assistant-ability__no">04</span>
              <div>
                <h3>编辑模板 / 创建 Skill</h3>
                <p>先成草稿，确认后保存</p>
              </div>
            </div>
          </footer>
          <div class="slide-notes" hidden>
            <p><strong>从工作台右下角进入智能助手。</strong>左图保留入口位置，放大镜圈出入口，右图是打开后的完整界面。</p>
            <ul>
              <li>本机：了解系统操作，读取页面、记录与运行诊断，帮助你分析报错。</li>
              <li>写作模型：辅助编写笔记、编辑模板、创建 Skill；工具先形成草稿，不自动改文件。</li>
              <li>边界：提问和草稿只有在用户选择写作模型时才发送；保存或应用修改仍需要确认。</li>
            </ul>
          </div>
        </section>

'''

# Replace the assistant page.
start = text.index("        <!-- 07 · Assistant -->")
end = text.index("        <!-- 08 · While generating -->")
text = text[:start] + new_assistant + text[end:]

# Remove the "while generating" page.
start = text.index("        <!-- 08 · While generating -->")
end = text.index("        <!-- 09 · Revise after draft -->")
text = text[:start] + text[end:]

# Rename the revision page title, then shift its comment label after removal.
text = text.replace('data-title="初稿之后，继续改"', 'data-title="多轮修订"', 1)
text = text.replace('<h2 class="title">初稿之后，继续改。</h2>', '<h2 class="title">多轮修订</h2>', 1)
text = text.replace('<!-- 09 · Revise after draft -->', '<!-- 08 · Multi-round revision -->', 1)

# Renumber top-level section comments in order.
comment_counter = 0
def comment_number(match):
    global comment_counter
    comment_counter += 1
    return f"        <!-- {comment_counter:02d} · {match.group(1)} -->"

text = re.sub(r"(?m)^        <!-- \d{2} · (.+?) -->$", comment_number, text)
print("section comments renumbered:", comment_counter)

# Renumber visible folios.
folio_counter = 0
def folio(match):
    global folio_counter
    folio_counter += 1
    return f'<span class="folio">{folio_counter:02d} / {comment_counter}</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)
print("folios renumbered:", count)

path.write_text(text, encoding="utf-8")
print("written", path, "bytes", path.stat().st_size)
