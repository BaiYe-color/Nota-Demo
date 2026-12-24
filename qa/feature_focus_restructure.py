from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
backup = path.parent / "qa" / "index.before-focus-split.html"
backup.write_text(text, encoding="utf-8")

new_features = '''        <!-- 04 · From materials -->
        <section class="slide slide--feature slide--from-materials" data-title="从材料到笔记" data-section="Product · Generate" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Generate</span>
            <span class="folio">04 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">从材料到笔记</h2>
            <p class="head-note">文档、图片、文本和录音一起进入；输出分层、可读的笔记。</p>
          </header>
          <div class="feature-flow">
            <figure class="feature-shot">
              <figcaption><span>Input</span>多模态材料</figcaption>
              <img src="assets/ui/workbench.webp" width="1600" height="900" alt="Nota 工作台：上传材料与生成入口">
            </figure>
            <div class="feature-flow__arrow" aria-hidden="true"><b>→</b><span>生成</span></div>
            <figure class="feature-shot">
              <figcaption><span>Output</span>分层笔记</figcaption>
              <img src="assets/ui/note-reader.webp" width="1600" height="900" alt="Nota 笔记阅读页：目录、正文、来源标注与待核对项">
            </figure>
          </div>
          <footer class="feature-punch">
            <span class="small-label">Progressive</span>
            <p>渐进式生成：已经生成的部分先渲染，边生成边阅读。</p>
          </footer>
          <div class="slide-notes" hidden>
            <p><strong>两大能力：</strong>原始材料进入，生成一份分层、可读的笔记；已经生成的部分提前渲染。</p>
            <ul>
              <li>输入不要求先整理成纯文本：文档、图片、文本和录音可以在同一次任务里组合。</li>
              <li>输出不是一段摘要，而是带目录、正文、配图、公式和待核对项的笔记。</li>
              <li>渐进式生成本质上是流式的阅读体验：用户不必等到全篇完成才看到内容。</li>
            </ul>
          </div>
        </section>

        <!-- 05 · Read and revise -->
        <section class="slide slide--feature slide--revise" data-title="回看与修改" data-section="Product · Read & revise" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Read &amp; revise</span>
            <span class="folio">05 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">回看与修改</h2>
            <p class="head-note">出处回到原文，修改回到版本；每一步都能看见。</p>
          </header>
          <div class="revise-layout">
            <figure class="revise-shot">
              <img src="assets/ui/compare.webp" width="1600" height="900" alt="Nota 对照阅读：左侧原始 PDF 选区，右侧笔记">
              <figcaption>对照阅读：左侧原始材料，右侧笔记；当前副本实拍。</figcaption>
            </figure>
            <div class="revise-copy">
              <article class="revise-feature">
                <span class="small-label">01 / Trace</span>
                <h3>图文回溯 · 对照原材料</h3>
                <p>正文和配图能回到原页、原图或录音时间，并与原材料并排查看。</p>
              </article>
              <article class="revise-feature">
                <span class="small-label">02 / Revise</span>
                <h3>模型生成 / 对话修订 / 手动修改</h3>
                <p>每次修改留下新版本，可对比、可恢复。</p>
              </article>
            </div>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>回看与修改，是同一份笔记的两个方向。</strong></p>
            <ul>
              <li>回看：正文、配图和录音都能回到出处；左侧原始材料与右侧笔记并排显示，方便核对。</li>
              <li>修改：模型初次生成、对话修订、手动修改都会留下版本；旧版本可对比、可恢复。</li>
              <li>这一页的截图来自当前副本的“对照阅读”；不是示意图。</li>
            </ul>
          </div>
        </section>

        <!-- 06 · Templates and skills -->
        <section class="slide slide--feature slide--methods" data-title="模板与 Skill" data-section="Product · Method assets" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Method assets</span>
            <span class="folio">07 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">模板与 Skill</h2>
            <p class="head-note">写法与做法，都变成可复用的方法资产。</p>
          </header>
          <div class="method-duo">
            <article class="method-card">
              <figure class="method-card__image">
                <img src="assets/ui/templates.webp" width="1600" height="900" alt="Nota 模板模块：模板目录、结构编辑与样稿预览">
              </figure>
              <div class="method-card__copy">
                <span class="small-label">Templates</span>
                <h3>模板学习</h3>
                <p>手动编辑新模板，或导入材料 + 成品笔记，让系统学习写作偏好。</p>
                <small>1–6 组样本 · 试写确认后进入模板库</small>
              </div>
            </article>
            <article class="method-card">
              <figure class="method-card__image">
                <img src="assets/ui/skills.webp" width="1600" height="900" alt="Nota 技能库：技能目录、技能概览与技能试算">
              </figure>
              <div class="method-card__copy">
                <span class="small-label">Skills</span>
                <h3>Skill 模块</h3>
                <p>新建、导入、拆分、组合；按范围和阶段生效。</p>
                <small>主编按节选用 · 每节最多 8 个</small>
              </div>
            </article>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>模板复用“长成什么样”，Skill 复用“怎么做”。</strong></p>
            <ul>
              <li>模板：可以手动编辑，也可以从 1–6 组材料与成品样本中学习；本机统计为主，试写一节确认后再入库。</li>
              <li>Skill：可从提示词或 Markdown 导入，先本机拆分，确认后才用模型拆分；可组合、可限定范围，主编按节选用。</li>
            </ul>
          </div>
        </section>

        <!-- 07 · Assistant -->
        <section class="slide slide--feature slide--assistant" data-title="智能助手" data-section="Product · Assistant" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Assistant</span>
            <span class="folio">06 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">智能助手</h2>
            <p class="head-note">本机查系统，写作模型动笔；改动先成草稿，确认后再保存。</p>
          </header>
          <div class="assistant-layout">
            <div class="assistant-copy">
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
            <figure class="assistant-shot">
              <img src="assets/ui/assistant.webp" width="1600" height="900" alt="Nota 智能助手：本机与写作模型模式的选择">
              <figcaption>智能助手：本机与写作模型两种模式。</figcaption>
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

new_compare = '''        <!-- 10 · Comparison experiment -->
        <section class="slide slide--compare" data-title="一次无提示词对照：效率优势与质量取舍" data-section="Product · Experiment" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Experiment</span>
            <span class="folio">10 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">一次无提示词对照：<br><span class="fine">效率优势与质量取舍。</span></h2>
            <p class="head-note">同一份资料、无提示词、单次运行；Nota 的 token 与交付速度优势明显，Codex 总分最高。</p>
          </header>
          <div class="compare-grid">
            <article class="compare-card compare-card--nota">
              <h3>Nota</h3>
              <p class="compare-model">GPT 6.3 Astra-Mid + DeepSeek V4.1 Flash-High</p>
              <div class="compare-metrics">
                <div class="compare-metric"><span>Token</span><strong>557,338</strong></div>
                <div class="compare-metric"><span>交付</span><strong>6:28 / 9:02</strong><small>首个可读稿 / 终稿</small></div>
                <div class="compare-metric compare-metric--score"><span>总分</span><strong>84<small>/ 100</small></strong></div>
              </div>
            </article>
            <article class="compare-card compare-card--codex">
              <h3>Codex</h3>
              <p class="compare-model">GPT 6.3 Astra-Ultra</p>
              <div class="compare-metrics">
                <div class="compare-metric"><span>Token</span><strong>1,909,817</strong></div>
                <div class="compare-metric"><span>交付</span><strong>20:08</strong></div>
                <div class="compare-metric compare-metric--score"><span>总分</span><strong>88<small>/ 100</small></strong></div>
              </div>
            </article>
            <article class="compare-card compare-card--dsh">
              <h3>DeepSeek Harness</h3>
              <p class="compare-model">DeepSeek V4.1 Flash-High</p>
              <div class="compare-metrics">
                <div class="compare-metric"><span>Token</span><strong>12,774,989</strong></div>
                <div class="compare-metric"><span>交付</span><strong>9:36</strong></div>
                <div class="compare-metric compare-metric--score"><span>总分</span><strong>82<small>/ 100</small></strong></div>
              </div>
            </article>
          </div>
          <div class="compare-read">
            <span class="small-label">Read</span>
            <p>效率看 Nota，总分看 Codex；Nota 的短板是可读性与复习实用性。</p>
          </div>
          <footer class="compare-foot">条件：同一份资料、无提示词、单次运行；模型组合不同，token 为各系统自报，质量分为文件中记录的 Claude 单次评分。原始记录：<span class="mono">references/token-and-time.txt</span>。</footer>
          <div class="slide-notes" hidden>
            <p><strong>这是一次对照观察，不是严格基准。</strong>同一份资料、无提示词；三个系统各自使用不同的模型组合与运行方式。</p>
            <ul>
              <li>Efficiency：Nota 557,338 tokens、6:28 首个可读草稿、9:02 终稿；Codex 1,909,817 tokens、20:08；DeepSeek Harness 12,774,989 tokens、9:36。</li>
              <li>Nota 的 token 约为 Codex 的 29.2%、DeepSeek Harness 的 4.4%；终稿时间快于 Codex，也略快于 DeepSeek Harness。</li>
              <li>Quality：原始文件中的 A=Codex、B=Nota、C=DeepSeek Harness；本页已按系统名重排。总分 Codex 88 / Nota 84 / DeepSeek Harness 82；五个维度为准确性 24/24/19、覆盖度 18/16/19、讲解深度 21/23/18、可读性 11/14/12、复习实用性 10/11/14。</li>
              <li>读法：Nota 的强项是 token 与首个可读草稿；可读性与复习实用性仍是短板。页面只保留 token、时间和总分，五个维度的明细留在讲稿和原始记录里。</li>
            </ul>
          </div>
        </section>

'''

# Replace old 04 + 05 with the four focused feature pages.
start = text.index("        <!-- 04 · Main features -->")
end = text.index("        <!-- 06 · Evidence interaction -->")
text = text[:start] + new_features + text[end:]

# Remove the old 07 Supervisor and 08 Method assets pages.
start = text.index("        <!-- 07 · Supervisor -->")
end = text.index("        <!-- 09 · Lifecycle -->")
text = text[:start] + text[end:]

# Replace the old dense experiment page.
start = text.index("        <!-- 10 · Experiment -->")
end = text.index("        <!-- 11 · Architecture -->")
text = text[:start] + new_compare + text[end:]

# Renumber top-level section comments in order.
comment_counter = 0
def comment_number(match):
    global comment_counter
    comment_counter += 1
    return f"        <!-- {comment_counter:02d} · {match.group(1)} -->"

text = re.sub(r"(?m)^        <!-- \d{2} · (.+?) -->$", comment_number, text)
print("section comments renumbered:", comment_counter)

# Renumber all visible folios to the final 16-page order.
folio_counter = 0
def folio(match):
    global folio_counter
    folio_counter += 1
    return f'<span class="folio">{folio_counter:02d} / 16</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)
print("folios renumbered:", count)

path.write_text(text, encoding="utf-8")
print("written", path, "bytes", path.stat().st_size)
