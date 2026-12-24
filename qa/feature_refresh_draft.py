from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
backup = path.parent / "qa" / "index.before-feature-refresh.html"
backup.write_text(text, encoding="utf-8")

new_main = '''        <!-- 04 · Main features -->
        <section class="slide slide--main-features" data-title="主要功能：从材料到笔记，再到继续加工" data-section="Product · Main features" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Main features</span>
            <span class="folio">04 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">主要功能：<br><span class="fine">从材料到笔记，再到继续加工。</span></h2>
            <p class="head-note">按用户会做的事来分组：先生成，再回看与修改，最后把方法与助手用起来。右侧为当前副本的真实界面。</p>
          </header>
          <div class="feature-board">
            <div class="feature-groups">
              <article class="feature-group">
                <div class="feature-group__top">
                  <span class="feature-group__no">01</span>
                  <span class="small-label">Generate</span>
                </div>
                <h3>从材料到笔记</h3>
                <ul>
                  <li><b>原始材料 → 笔记</b>：文档、图片、文本和录音一起进入；输出分层、可读的笔记。</li>
                  <li><b>渐进式生成</b>：已经生成的部分先渲染，边生成边阅读。</li>
                </ul>
              </article>
              <article class="feature-group">
                <div class="feature-group__top">
                  <span class="feature-group__no">02</span>
                  <span class="small-label">Read &amp; revise</span>
                </div>
                <h3>回看与修改</h3>
                <ul>
                  <li><b>图文回溯 · 对照原材料</b>：正文和配图能回到原页、原图或录音时间查看。</li>
                  <li><b>模型生成 / 对话修订 / 手动修改</b>：每次修改留下新版本，可对比、可恢复。</li>
                </ul>
              </article>
              <article class="feature-group">
                <div class="feature-group__top">
                  <span class="feature-group__no">03</span>
                  <span class="small-label">Reuse &amp; assist</span>
                </div>
                <h3>复用与辅助</h3>
                <ul>
                  <li><b>模板</b>：手动编辑新模板，或导入材料 + 成品笔记让系统学习新模板。</li>
                  <li><b>Skill 模块</b>：新建、导入、拆分、组合，按节和阶段按需使用。</li>
                  <li><b>智能助手</b>：了解系统操作、分析运行报错、辅助写笔记、编辑模板、创建 Skill。</li>
                </ul>
              </article>
            </div>
            <div class="module-wall" aria-label="当前副本的模块界面">
              <figure class="module-tile">
                <img src="assets/ui/workbench.webp" width="1600" height="900" alt="Nota 工作台：上传材料并生成笔记">
                <figcaption>工作台</figcaption>
              </figure>
              <figure class="module-tile">
                <img src="assets/ui/note-reader.webp" width="1600" height="900" alt="Nota 笔记阅读页：正文、目录与待核对状态">
                <figcaption>笔记阅读</figcaption>
              </figure>
              <figure class="module-tile">
                <img src="assets/ui/templates.webp" width="1600" height="900" alt="Nota 模板模块：模板目录、结构编辑与样稿预览">
                <figcaption>模板</figcaption>
              </figure>
              <figure class="module-tile">
                <img src="assets/ui/skills.webp" width="1600" height="900" alt="Nota 技能库：技能目录、技能概览与技能试算">
                <figcaption>技能</figcaption>
              </figure>
              <figure class="module-tile">
                <img src="assets/ui/assistant.webp" width="1600" height="900" alt="Nota 智能助手：本机与写作模型模式的选择">
                <figcaption>智能助手</figcaption>
              </figure>
              <figure class="module-tile">
                <img src="assets/ui/library.webp" width="1600" height="900" alt="Nota 笔记库：笔记列表与版本信息">
                <figcaption>笔记库</figcaption>
              </figure>
            </div>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>主要功能：</strong>按用户会做的事来串：先生成，再回看与修改，最后把方法与助手用起来。</p>
            <ul>
              <li>生成：多模态材料进入，输出分层笔记；渐进式生成让已经生成的部分提前渲染、边生成边读。</li>
              <li>回看与修改：图、文能回到原页或原图，并可对照原材料查看；模型生成、对话修订、手动修改都会留下新版本。</li>
              <li>复用与辅助：模板可手动编辑，或从材料 + 成品笔记学习；Skill 可新建、导入、拆分、组合；智能助手可以解释系统操作、分析运行报错、辅助写笔记、编辑模板、创建 Skill。</li>
            </ul>
          </div>
        </section>

'''

new_experiment = '''        <!-- 10 · Experiment -->
        <section class="slide slide--experiment" data-title="一次无提示词对照：效率优势与质量取舍" data-section="Product · Experiment" hidden>
          <div class="slide__top">
            <span class="section-label">01 / Product · Experiment</span>
            <span class="folio">10 / 16</span>
          </div>
          <header class="section-head">
            <h2 class="title">一次无提示词对照：<br><span class="fine">效率优势与质量取舍。</span></h2>
            <p class="head-note">同一份资料、无提示词、单次运行；Nota 的 token 与交付速度优势明显，但总分低于 Codex。</p>
          </header>
          <div class="experiment-board">
            <section class="exp-left" aria-label="Token、时间和页数对比">
              <div class="exp-head">
                <span class="small-label">01 / Efficiency</span>
                <span class="exp-meta">token 以 Nota = 1× · 时间 · 页数</span>
              </div>
              <div class="exp-rows">
                <article class="exp-row exp-row--nota">
                  <div class="exp-system">
                    <span class="exp-dot" aria-hidden="true"></span>
                    <div><b>Nota</b><small>GPT 6.3 Astra-Mid + DeepSeek V4.1 Flash-High</small></div>
                  </div>
                  <div class="exp-metrics">
                    <div class="exp-metric exp-metric--token"><strong>557,338</strong><span>tokens · 1×</span></div>
                    <div class="exp-metric"><strong>6:28 / 9:02</strong><span>首个可读草稿 / 终稿</span></div>
                    <div class="exp-metric exp-metric--pages"><strong>15</strong><span>页</span></div>
                  </div>
                </article>
                <article class="exp-row exp-row--codex">
                  <div class="exp-system">
                    <span class="exp-dot" aria-hidden="true"></span>
                    <div><b>Codex</b><small>GPT 6.3 Astra-Ultra</small></div>
                  </div>
                  <div class="exp-metrics">
                    <div class="exp-metric exp-metric--token"><strong>1,909,817</strong><span>tokens · 3.4×</span></div>
                    <div class="exp-metric"><strong>20:08</strong><span>完成</span></div>
                    <div class="exp-metric exp-metric--pages"><strong>8</strong><span>页</span></div>
                  </div>
                </article>
                <article class="exp-row exp-row--dsh">
                  <div class="exp-system">
                    <span class="exp-dot" aria-hidden="true"></span>
                    <div><b>DeepSeek Harness</b><small>DeepSeek V4.1 Flash-High</small></div>
                  </div>
                  <div class="exp-metrics">
                    <div class="exp-metric exp-metric--token"><strong>12,774,989</strong><span>tokens · 22.9×</span></div>
                    <div class="exp-metric"><strong>9:36</strong><span>完成</span></div>
                    <div class="exp-metric exp-metric--pages"><strong>11</strong><span>页</span></div>
                  </div>
                </article>
              </div>
            </section>
            <section class="exp-right" aria-label="Claude 单次评分">
              <div class="exp-head">
                <span class="small-label">02 / Quality</span>
                <span class="exp-meta">Claude 单次评分 · 满分 100</span>
              </div>
              <table class="score-table" aria-label="三个系统在五个维度上的 Claude 单次评分">
                <colgroup>
                  <col><col><col><col>
                </colgroup>
                <thead>
                  <tr>
                    <th scope="col">维度 <span>权重</span></th>
                    <th scope="col">Nota</th>
                    <th scope="col">Codex</th>
                    <th scope="col">DeepSeek Harness</th>
                  </tr>
                </thead>
                <tbody>
                  <tr><th scope="row">准确性 <small>25</small></th><td>24</td><td>24</td><td>19</td></tr>
                  <tr><th scope="row">覆盖度 <small>20</small></th><td>18</td><td>16</td><td>19</td></tr>
                  <tr><th scope="row">讲解深度 <small>25</small></th><td>21</td><td>23</td><td>18</td></tr>
                  <tr><th scope="row">可读性 <small>15</small></th><td>11</td><td>14</td><td>12</td></tr>
                  <tr><th scope="row">复习实用性 <small>15</small></th><td>10</td><td>11</td><td>14</td></tr>
                </tbody>
                <tfoot>
                  <tr><th scope="row">总分</th><td>84</td><td>88</td><td>82</td></tr>
                </tfoot>
              </table>
            </section>
          </div>
          <div class="exp-insight">
            <span class="small-label">Read</span>
            <p>Nota 的强项是 token 与首个可读草稿；<b>可读性与复习实用性</b>是下一轮最明确的改进方向。</p>
          </div>
          <footer class="exp-foot">条件：同一份资料、无提示词；单次运行，非严格 benchmark。模型组合不同，token 为各系统自报，质量分为文件中记录的 Claude 单次评分。原始记录：<span class="mono">references/token-and-time.txt</span>。</footer>
          <div class="slide-notes" hidden>
            <p><strong>这是一次对照观察，不是严格基准。</strong>同一份资料、无提示词；三个系统各自使用不同的模型组合与运行方式。</p>
            <ul>
              <li>Efficiency：Nota 557,338 tokens、6:28 首个可读草稿、9:02 终稿；Codex 1,909,817 tokens、20:08；DeepSeek Harness 12,774,989 tokens、9:36。</li>
              <li>Nota 的 token 约为 Codex 的 29.2%、DeepSeek Harness 的 4.4%；终稿时间明显快于 Codex，略快于 DeepSeek Harness。</li>
              <li>Quality：原始文件中的 A=Codex、B=Nota、C=DeepSeek Harness；本页已按系统名重排。总分 Codex 88 / Nota 84 / DeepSeek Harness 82。</li>
              <li>读法：Nota 的可读性 11 分、复习实用性 10 分，低于另外两者；这是下一轮产品优化最明确的抓手，而不是用总 token 或总分掩盖。</li>
            </ul>
          </div>
        </section>

'''

start = text.index("        <!-- 04 · Capability map -->")
end = text.index("        <!-- 05 · Workflow -->")
text = text[:start] + new_main + text[end:]

marker = "        <!-- 10 · Architecture -->"
text = text.replace(marker, new_experiment + marker, 1)

# Shift technical/closing comments after inserting the new slide.
comment_shifts = [
    ("        <!-- 15 · Closing -->", "        <!-- 16 · Closing -->"),
    ("        <!-- 14 · Engineering dossier -->", "        <!-- 15 · Engineering dossier -->"),
    ("        <!-- 13 · Routing and guardrails -->", "        <!-- 14 · Routing and guardrails -->"),
    ("        <!-- 12 · Durable execution -->", "        <!-- 13 · Durable execution -->"),
    ("        <!-- 11 · Evidence RAG -->", "        <!-- 12 · Evidence RAG -->"),
    ("        <!-- 10 · Architecture -->", "        <!-- 11 · Architecture -->"),
]
for old, new in comment_shifts:
    if old not in text:
        raise SystemExit(f"missing marker: {old}")
    text = text.replace(old, new, 1)

# Renumber every visible folio in document order.
counter = 0
def folio(match):
    global counter
    counter += 1
    return f'<span class="folio">{counter:02d} / 16</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)
print("folios renumbered:", count)

path.write_text(text, encoding="utf-8")
print("written", path, "bytes", path.stat().st_size)
