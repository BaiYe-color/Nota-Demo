from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
backup = path.parent / "qa" / "index.before-round2.html"
backup.write_text(text, encoding="utf-8")

new_assistant = '''        <!-- 07 · Assistant -->
        <section class="slide slide--assistant" data-title="智能助手" data-section="Product · Assistant" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Assistant</span>
            <span class="folio">07 / 16</span>
          </div>
          <div class="assistant-stage">
            <div class="assistant-copy">
              <header class="assistant-head">
                <h2 class="title">智能助手</h2>
                <p class="head-note">本机查系统，写作模型动笔；<br>改动先成草稿，确认后再保存。</p>
              </header>
              <div class="assistant-modes" aria-label="助手模式">
                <span>本机模式</span>
                <span>写作模型模式</span>
              </div>
              <ul class="assistant-list">
                <li class="assistant-item">
                  <span class="assistant-item__no">01</span>
                  <div>
                    <h3>了解系统操作</h3>
                    <p>读取页面、记录和只读诊断。</p>
                  </div>
                </li>
                <li class="assistant-item">
                  <span class="assistant-item__no">02</span>
                  <div>
                    <h3>分析运行报错</h3>
                    <p>定位当前阶段与失败原因。</p>
                  </div>
                </li>
                <li class="assistant-item">
                  <span class="assistant-item__no">03</span>
                  <div>
                    <h3>辅助写笔记</h3>
                    <p>写作模型模式下问答、起草和局部修改。</p>
                  </div>
                </li>
                <li class="assistant-item">
                  <span class="assistant-item__no">04</span>
                  <div>
                    <h3>编辑模板 / 创建 Skill</h3>
                    <p>先形成草稿，确认后保存。</p>
                  </div>
                </li>
              </ul>
            </div>
            <figure class="assistant-shot assistant-shot--full">
              <img src="assets/ui/assistant-full.webp" width="694" height="1156" alt="Nota 智能助手完整界面：本机与写作模型模式">
            </figure>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>智能助手有两条路径：</strong>本机只读工具负责查询，写作模型模式负责动笔。</p>
            <ul>
              <li>本机：了解系统操作，读取页面、记录与运行诊断，帮助你分析报错。</li>
              <li>写作模型：辅助编写笔记、编辑模板、创建 Skill；工具先形成草稿，不自动改文件。</li>
              <li>边界：提问和草稿只有在用户选择写作模型时才发送；保存或应用修改仍需要确认。</li>
            </ul>
          </div>
        </section>

'''

live_generation = '''        <!-- 08 · While generating -->
        <section class="slide slide--lifecycle slide--live" data-title="生成中，可以先读" data-section="Product · While generating" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · While generating</span>
            <span class="folio">08 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">生成中，可以先读。</h2>
            <p class="head-note">已经完成的部分先可读；每一步都保存，<br>暂停、中断或失败不会清零。</p>
          </header>
          <div class="lifecycle">
            <section class="draft-panel" aria-label="生成中的可读状态">
              <div class="draft-panel__top">
                <span class="small-label">Live reading</span>
                <span class="panel-code">章节状态示意</span>
              </div>
              <h3>可以先读，再等它跑完。</h3>
              <div class="draft-list">
                <div class="draft-row">
                  <span class="draft-row__no">03</span>
                  <div class="draft-row__main">
                    <b>正文草稿</b>
                    <span>等待核对，也可继续阅读</span>
                  </div>
                  <span class="status-chip status-chip--wait">等待核对</span>
                </div>
                <div class="draft-row">
                  <span class="draft-row__no">04</span>
                  <div class="draft-row__main">
                    <b>原文摘录</b>
                    <span>可继续整理，不丢失已有正文</span>
                  </div>
                  <span class="status-chip">可整理</span>
                </div>
                <div class="draft-row">
                  <span class="draft-row__no">05</span>
                  <div class="draft-row__main">
                    <b>已完成</b>
                    <span>已进入审校，或可导出</span>
                  </div>
                  <span class="status-chip status-chip--done">可阅读</span>
                </div>
              </div>
              <p class="draft-note">等待中的章节不阻塞已完成的章节；已生成的部分可以继续读、继续核对。</p>
            </section>
            <section class="version-panel save-panel" aria-label="生成步骤保存">
              <div class="version-panel__top">
                <span class="small-label">Step log</span>
                <span class="small-label">保存示意</span>
              </div>
              <div class="version-list">
                <div class="version-row version-row--current">
                  <span class="version-row__v">01</span>
                  <div class="version-row__main">
                    <b>解析与知识提取</b>
                    <span>完成后立即保存；续跑可跳过已完成步骤</span>
                  </div>
                  <span class="version-row__tag">Saved</span>
                </div>
                <div class="version-row">
                  <span class="version-row__v">02</span>
                  <div class="version-row__main">
                    <b>章节草稿</b>
                    <span>写出一节，保存一节；已生成部分先可读</span>
                  </div>
                  <span class="version-row__tag">Draft</span>
                </div>
                <div class="version-row">
                  <span class="version-row__v">03</span>
                  <div class="version-row__main">
                    <b>审校与失败恢复</b>
                    <span>从可确认的步骤继续，不从空白重来</span>
                  </div>
                  <span class="version-row__tag">Resume</span>
                </div>
              </div>
              <p class="version-note"><strong>保存的是进度，不是一次性结果。</strong>暂停、中断或失败后，已完成的内容继续保留；恢复只补未完成步骤。</p>
            </section>
          </div>
          <footer class="lifecycle-actions lifecycle-actions--save">
            <div class="action-group">
              <span class="small-label">继续任务</span>
              <span class="tag">继续未完成步骤</span>
              <span class="tag">仅核对本节</span>
              <span class="tag">用当前模型配置重试</span>
              <span class="tag">生成基础正文</span>
              <span class="tag">补读插图</span>
            </div>
          </footer>
          <div class="slide-notes" hidden>
            <p><strong>生成中：</strong>已经完成的章节可以先读；保存点让暂停、中断或失败不把已有内容清零。</p>
            <ul>
              <li>等待中的章节不阻塞已完成的章节，用户可以按自己的顺序阅读、核对。</li>
              <li>解析、知识提取、章节草稿都有持久化状态；续跑会跳过已保存的步骤。</li>
              <li>任务记录提供继续未完成步骤、仅核对本节、用当前配置重试、生成基础正文、补读插图等恢复动作。</li>
            </ul>
          </div>
        </section>

'''

revise_draft = '''        <!-- 09 · Revise after draft -->
        <section class="slide slide--lifecycle slide--revise-draft" data-title="初稿之后，继续改" data-section="Product · Revise" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Revise</span>
            <span class="folio">09 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">初稿之后，继续改。</h2>
            <p class="head-note">对话修订、手动改字、手动改图，<br>每一步都留下新版本。</p>
          </header>
          <div class="edit-layout">
            <section class="version-panel" aria-label="版本历史">
              <div class="version-panel__top">
                <span class="small-label">Version stack</span>
                <span class="small-label">版本示意</span>
              </div>
              <div class="version-list">
                <div class="version-row version-row--current">
                  <span class="version-row__v">v3</span>
                  <div class="version-row__main">
                    <b>手动编辑</b>
                    <span>改字、改图；保留旧版，只提交当前章节</span>
                  </div>
                  <span class="version-row__tag">Current</span>
                </div>
                <div class="version-row">
                  <span class="version-row__v">v2</span>
                  <div class="version-row__main">
                    <b>对话修订</b>
                    <span>只改指定章节，其余内容保留</span>
                  </div>
                  <span class="version-row__tag">Revise</span>
                </div>
                <div class="version-row">
                  <span class="version-row__v">v1</span>
                  <div class="version-row__main">
                    <b>初次成稿</b>
                    <span>生成完成后保存为不可变版本</span>
                  </div>
                  <span class="version-row__tag">Base</span>
                </div>
              </div>
              <p class="version-note"><strong>恢复旧版本 = 创建一个新版本。</strong>历史版本不会被覆盖，可继续做 diff、导出或再修订。</p>
            </section>
            <figure class="edit-shot">
              <div class="edit-shot__canvas">
                <img src="assets/ui/figure-review.webp" width="1588" height="1292" alt="Nota 插图校对界面：选择原始页面、替换图片并编辑图题">
              </div>
              <figcaption>插图校对：重新框选原页、替换图片、编辑图题；原页保留。</figcaption>
            </figure>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>初稿之后：</strong>对话修订、手动改字和手动改图，都会产生可追踪的新版本。</p>
            <ul>
              <li>对话修订只改指定章节，其余内容保留；手动编辑可以改字，也可以在插图校对里改图。</li>
              <li>插图校对支持从原页重新选图、更换插图、编辑图题；新增或更换插图会生成新版本并保留原页。</li>
              <li>恢复旧版本不会覆盖历史，而是创建另一个新版本；旧版始终可以对比。</li>
            </ul>
          </div>
        </section>

'''

new_compare = '''        <!-- 10 · Comparison experiment -->
        <section class="slide slide--compare" data-title="与通用 Harness 的优势：效率与 Token 用量" data-section="Product · Experiment" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Experiment</span>
            <span class="folio">10 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">与通用 Harness 的优势：<br><span class="fine">效率与 Token 用量。</span></h2>
            <p class="head-note">同一份资料、无提示词、单次运行。</p>
          </header>
          <div class="compare-layout">
            <div class="compare-main">
              <div class="compare-grid">
                <article class="compare-card compare-card--nota" aria-label="Nota">
                  <div class="compare-brand">
                    <img src="assets/icons/nota.png" width="256" height="256" alt="Nota">
                  </div>
                  <p class="compare-model">GPT 6.3 Astra-Mid + DeepSeek V4.1 Flash-High</p>
                  <div class="compare-metrics">
                    <div class="compare-metric"><span>Token</span><strong>557,338</strong></div>
                    <div class="compare-metric"><span>交付</span><strong>6:28 / 9:02</strong><small>首个可读稿 / 终稿</small></div>
                    <div class="compare-metric compare-metric--score"><span>质量总分</span><strong>84<small>/ 100</small></strong></div>
                  </div>
                </article>
                <article class="compare-card compare-card--codex" aria-label="Codex">
                  <div class="compare-brand">
                    <img src="assets/icons/openai.svg" width="16" height="16" alt="OpenAI（Codex）">
                  </div>
                  <p class="compare-model">GPT 6.3 Astra-Ultra</p>
                  <div class="compare-metrics">
                    <div class="compare-metric"><span>Token</span><strong>1,909,817</strong></div>
                    <div class="compare-metric"><span>交付</span><strong>20:08</strong></div>
                    <div class="compare-metric compare-metric--score"><span>质量总分</span><strong>88<small>/ 100</small></strong></div>
                  </div>
                </article>
                <article class="compare-card compare-card--dsh" aria-label="DeepSeek Harness">
                  <div class="compare-brand">
                    <img src="assets/icons/dsh.png" width="512" height="512" alt="DeepSeek Harness">
                  </div>
                  <p class="compare-model">DeepSeek V4.1 Flash-High</p>
                  <div class="compare-metrics">
                    <div class="compare-metric"><span>Token</span><strong>12,774,989</strong></div>
                    <div class="compare-metric"><span>交付</span><strong>9:36</strong></div>
                    <div class="compare-metric compare-metric--score"><span>质量总分</span><strong>82<small>/ 100</small></strong></div>
                  </div>
                </article>
              </div>
              <div class="compare-read">
                <span class="small-label">Read</span>
                <p>效率看 Nota，总分看 Codex；评分由 Claude 单次给出。</p>
              </div>
              <footer class="compare-foot">条件：同一份资料、无提示词、单次运行；模型组合不同，token 为各系统自报，质量分为文件中记录的 Claude 单次评分；非严格 benchmark。原始记录：<span class="mono">references/token-and-time.txt</span>。</footer>
            </div>
            <aside class="compare-judge" aria-label="Claude 单次评分">
              <div class="judge-label">
                <span class="small-label">Scored by</span>
                <span>Claude 单次评分</span>
              </div>
              <div class="judge-figure">
                <img class="judge-portrait" src="assets/claude-girl.webp" width="902" height="1643" alt="Claude 娘插画，表示评分由 Claude 给出">
              </div>
            </aside>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>这是一次对照观察，不是严格基准。</strong>同一份资料、无提示词；三个系统各自使用不同的模型组合与运行方式。</p>
            <ul>
              <li>Efficiency：Nota 557,338 tokens、6:28 首个可读草稿、9:02 终稿；Codex 1,909,817 tokens、20:08；DeepSeek Harness 12,774,989 tokens、9:36。</li>
              <li>Nota 的 token 约为 Codex 的 29.2%、DeepSeek Harness 的 4.4%；终稿时间快于 Codex，也略快于 DeepSeek Harness。</li>
              <li>Quality：原始文件中的 A=Codex、B=Nota、C=DeepSeek Harness；本页已按系统名重排。总分 Codex 88 / Nota 84 / DeepSeek Harness 82；五个维度为准确性 24/24/19、覆盖度 18/16/19、讲解深度 21/23/18、可读性 11/14/12、复习实用性 10/11/14。</li>
              <li>读法：Nota 的强项是 token 与首个可读草稿；可读性与复习实用性仍是短板。页面只保留 token、时间和质量总分，五个维度的明细留在讲稿和原始记录里。</li>
            </ul>
          </div>
        </section>

'''

# Replace assistant.
start = text.index("        <!-- 07 · Assistant -->")
end = text.index("        <!-- 08 · Evidence interaction -->")
text = text[:start] + new_assistant + text[end:]

# Remove the interactive evidence page.
start = text.index("        <!-- 08 · Evidence interaction -->")
end = text.index("        <!-- 09 · Lifecycle -->")
text = text[:start] + text[end:]

# Replace lifecycle page with two focused pages.
start = text.index("        <!-- 09 · Lifecycle -->")
end = text.index("        <!-- 10 · Comparison experiment -->")
text = text[:start] + live_generation + revise_draft + text[end:]

# Replace comparison page.
start = text.index("        <!-- 10 · Comparison experiment -->")
end = text.index("        <!-- 11 · Architecture -->")
text = text[:start] + new_compare + text[end:]

# Renumber section comments in order.
comment_counter = 0
def comment_number(match):
    global comment_counter
    comment_counter += 1
    return f"        <!-- {comment_counter:02d} · {match.group(1)} -->"

text = re.sub(r"(?m)^        <!-- \d{2} · (.+?) -->$", comment_number, text)
print("section comments renumbered:", comment_counter)

# Renumber visible folios to the final 16-page order.
folio_counter = 0
def folio(match):
    global folio_counter
    folio_counter += 1
    return f'<span class="folio">{folio_counter:02d} / 16</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)
print("folios renumbered:", count)

path.write_text(text, encoding="utf-8")
print("written", path, "bytes", path.stat().st_size)
