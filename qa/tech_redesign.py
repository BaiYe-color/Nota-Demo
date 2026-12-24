from pathlib import Path
import re

path = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\index.html")
text = path.read_text(encoding="utf-8")
backup = path.parent / "qa" / "index.before-tech-redesign.html"
backup.write_text(text, encoding="utf-8")

new_tech = '''        <!-- 10 · Multi-agent architecture -->
        <section class="slide slide--dark slide--agents" data-title="多 Agent 协作架构" data-section="Engineering · Multi-agent" hidden>
          <div class="slide__top">
            <span class="section-label">02 / Engineering · Multi-agent</span>
            <span class="folio">10 / 15</span>
          </div>
          <header class="section-head">
            <h2 class="title">多 Agent 协作架构</h2>
            <p class="head-note">不是自由对话：主 Agent 调度，角色 Agent 只做窄任务；<br>同一模型可复用，边界靠提示、工具与输出契约。</p>
          </header>
          <div class="agents-board" aria-label="多 Agent 协作架构图">
            <svg class="agents-wires" viewBox="0 0 1284 552" preserveAspectRatio="none" aria-hidden="true">
              <defs>
                <marker id="agents-arrow-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#f26a00"></path></marker>
                <marker id="agents-arrow-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#7cc3c7"></path></marker>
                <marker id="agents-arrow-soft" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#bdb5a6"></path></marker>
              </defs>
              <path class="agent-wire agent-wire--teal" d="M172 30 H212" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--teal" d="M382 30 H422" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--teal" d="M602 30 H642" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--teal" d="M802 30 H842" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--orange" d="M1044 60 V80 Q1044 84 1040 84 H163 Q159 84 159 88 V108" marker-end="url(#agents-arrow-orange)"></path>
              <text class="wire-label" x="600" y="77">读取任务板 / 风险</text>
              <path class="agent-wire agent-wire--orange" d="M318 150 H352" marker-start="url(#agents-arrow-orange)" marker-end="url(#agents-arrow-orange)"></path>
              <path class="agent-wire agent-wire--teal agent-wire--dash" d="M640 184 H675" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--teal agent-wire--dash" d="M895 184 H930" marker-end="url(#agents-arrow-teal)"></path>
              <path class="agent-wire agent-wire--orange agent-wire--dash" d="M1080 248 V286 Q1080 290 1076 290 H514 Q510 290 510 286 V248" marker-end="url(#agents-arrow-orange)"></path>
              <text class="wire-label" x="795" y="311" text-anchor="middle">发现问题 → 返修 → 复核（≤1 轮）</text>
              <path class="agent-wire agent-wire--soft" d="M818 354 V376" marker-end="url(#agents-arrow-soft)"></path>
              <path class="agent-wire agent-wire--orange agent-wire--dash" d="M352 422 H318" marker-end="url(#agents-arrow-orange)"></path>
            </svg>

            <section class="agent-cluster" style="left:352px;top:108px;width:932px;height:246px" aria-hidden="true"></section>
            <div class="agent-cluster-head" style="left:368px;top:116px;width:900px">
              <span class="agent-node__label">Execution graph</span>
              <strong>章节 / 单元执行</strong>
              <span class="agent-chip">generic / learning</span>
              <span class="agent-chip">并发 ≤ 3</span>
            </div>

            <div class="agent-node agent-node--data agent-node--compact" style="left:0;top:0;width:172px;height:60px">
              <span class="agent-node__label">Local evidence</span>
              <strong>SourceBlock</strong>
              <small>页码 · 时间 · bbox</small>
            </div>
            <div class="agent-node agent-node--role agent-node--compact" style="left:212px;top:0;width:170px;height:60px">
              <span class="agent-node__label">Knowledge agent</span>
              <strong>Cards</strong>
              <small>知识卡 · 来源引用</small>
            </div>
            <div class="agent-node agent-node--data agent-node--compact" style="left:422px;top:0;width:180px;height:60px">
              <span class="agent-node__label">Shared IR</span>
              <strong>KnowledgeIR</strong>
              <small>主张 · 概念 · 公式 · 图证</small>
            </div>
            <div class="agent-node agent-node--role agent-node--compact" style="left:642px;top:0;width:160px;height:60px">
              <span class="agent-node__label">Plan agent</span>
              <strong>Outline</strong>
              <small>主线 · 章节 / 单元</small>
            </div>
            <div class="agent-node agent-node--data agent-node--compact" style="left:842px;top:0;width:442px;height:60px">
              <span class="agent-node__label">Shared task board</span>
              <strong>章节 / 单元队列</strong>
              <small>待派 · 执行中 · 待核 · 已通过</small>
            </div>

            <div class="agent-node agent-node--harness" style="left:0;top:108px;width:318px;height:340px">
              <span class="agent-node__label">Harness / main agent</span>
              <h3>主编</h3>
              <p>读任务板，下发 Brief，收结果；<br>Reader 的建议也在这里做质量取舍。</p>
              <div class="agent-actions">
                <span class="agent-actions__label">可请求的动作</span>
                <div><code>direct</code><span>一次派 1–8 节</span></div>
                <div><code>read_ranges</code><span>补查原页</span></div>
                <div><code>read_section</code><span>回看已写章节</span></div>
                <div><code>inspect_figure</code><span>核对局部图</span></div>
                <div><code>request_finish</code><span>检查交付条件</span></div>
              </div>
              <small class="agent-boundary">只提交动作：不能直接改库、改正文或更换供应商。</small>
            </div>

            <div class="agent-node agent-node--worker agent-node--compact" style="left:380px;top:160px;width:260px;height:88px">
              <span class="agent-node__label">Writer</span>
              <h3>写手</h3>
              <p>只拿本节 Brief 与证据；写正文、复习题。</p>
            </div>
            <div class="agent-node agent-node--worker agent-node--compact" style="left:675px;top:160px;width:220px;height:88px">
              <span class="agent-node__label">Vision / Reasoner</span>
              <h3>读图</h3>
              <p>局部图 + 具体问题；返回图证与不确定项。</p>
            </div>
            <div class="agent-node agent-node--worker agent-node--compact" style="left:930px;top:160px;width:300px;height:88px">
              <span class="agent-node__label">Audit</span>
              <h3>审校</h3>
              <p>独立核对来源与主张；问题交回，最多返修复核一轮。</p>
            </div>

            <div class="agent-node agent-node--reader" style="left:352px;top:376px;width:932px;height:92px">
              <span class="agent-node__label">Reader / 试读员 · 非快速质量模式</span>
              <h3>试读员</h3>
              <p>只看成稿与可见图注；不看原页，也不看事实审核结论。反馈交给 Harness 做质量取舍。</p>
            </div>

            <div class="agents-state" style="left:0;top:492px;width:1284px;height:50px">
              <span class="small-label">Shared local state</span>
              <span class="agent-state-chip">SourceBlock</span>
              <span class="agent-state-chip">KnowledgeIR</span>
              <span class="agent-state-chip">章节 / 单元板</span>
              <span class="agent-state-chip">审核问题</span>
              <span class="agent-state-chip">版本</span>
              <span class="agents-state__tail">LangGraph 检查点 · 请求账本 · 缓存</span>
            </div>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>多 Agent 不是自由对话。</strong>这是一个由 LangGraph 编排、Harness 主导的角色化执行架构：模型可复用，但提示、工具权限和输出契约按角色隔离。</p>
            <ul>
              <li>Cards 把来源块变成知识卡和 KnowledgeIR；Outline 组织主线、章节或学习单元；任务进入共享的章节 / 单元队列。</li>
              <li>Harness 不直接写完整章节：它读任务板，用 direct 一次派 1–8 节，或请求补查原页、回看已写章节、检查局部图。</li>
              <li>普通笔记与课程 / 单元执行图共用 Writer、Vision、Audit 等角色；章节最多并发三章。Writer 写、Vision 按需看图、Audit 独立核对，发现问题最多返修并复核一轮。</li>
              <li>Reader 只在均衡 / 精细等质量模式下运行，输入与事实审核隔离；它把阅读意见交回 Harness 做质量取舍。</li>
              <li>所有角色围绕同一份本地共享状态协作：SourceBlock、KnowledgeIR、任务板、问题与版本；状态保存在本机，检查点和请求账本支撑续跑。</li>
            </ul>
          </div>
        </section>

        <!-- 11 · Context management -->
        <section class="slide slide--dark slide--context" data-title="上下文如何管理" data-section="Engineering · Context" hidden>
          <div class="slide__top">
            <span class="section-label">02 / Engineering · Context</span>
            <span class="folio">11 / 15</span>
          </div>
          <header class="section-head">
            <h2 class="title">上下文如何管理</h2>
            <p class="head-note">完整状态留在本机；每次调用只为当前 Agent、当前章节、当前问题组装一小包上下文。</p>
          </header>
          <div class="context-board" aria-label="上下文管理示意">
            <svg class="context-wires" viewBox="0 0 1284 552" preserveAspectRatio="none" aria-hidden="true">
              <defs>
                <marker id="ctx-arrow-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#7cc3c7"></path></marker>
                <marker id="ctx-arrow-soft" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#bdb5a6"></path></marker>
              </defs>
              <path class="agent-wire agent-wire--teal" d="M300 160 H330" marker-end="url(#ctx-arrow-teal)"></path>
              <path class="agent-wire agent-wire--teal" d="M546 190 H570" marker-end="url(#ctx-arrow-teal)"></path>
              <path class="agent-wire agent-wire--soft agent-wire--dash" d="M570 372 H300" marker-end="url(#ctx-arrow-soft)"></path>
              <text class="wire-label" x="435" y="367" text-anchor="middle">调用结果回写</text>
            </svg>

            <section class="ctx-panel" style="left:0;top:0;width:300px;height:364px">
              <span class="agent-node__label">Local full state</span>
              <h3>完整状态留在本机</h3>
              <p>原文、完整章节、图证与历史不默认进入模型。</p>
              <div class="ctx-state-list">
                <div class="ctx-state-row"><code>SourceBlock</code><span>原页 · 页码 · 时间 · bbox</span></div>
                <div class="ctx-state-row"><code>KnowledgeIR</code><span>主张 · 概念 · 公式 · 图证</span></div>
                <div class="ctx-state-row"><code>章节 / 单元板</code><span>状态 · 版本 · 问题</span></div>
                <div class="ctx-state-row"><code>审核 / 试读</code><span>事实问题 · 阅读意见</span></div>
                <div class="ctx-state-row"><code>History</code><span>不可变版本</span></div>
              </div>
              <small class="ctx-note">上下文是一次性投影；调用结果回写本地状态。</small>
            </section>

            <section class="ctx-assembler" style="left:330px;top:64px;width:216px;height:228px">
              <span class="agent-node__label">Context assembler</span>
              <h3>每次调用<br>重新组装</h3>
              <div class="ctx-tags">
                <span>角色</span><span>章节</span><span>问题</span><span>预算</span>
              </div>
              <p>显式来源关系 · 按需回读 · 分批 / 摘要</p>
            </section>

            <section class="ctx-scope" style="left:570px;top:0;width:714px;height:364px" aria-label="角色作用域">
              <div class="ctx-scope__head">
                <span>角色</span><span>进入上下文的部分</span><span>隔离与边界</span>
              </div>
              <div class="ctx-scope__rows">
                <div class="ctx-scope__row"><strong>Harness / 主编</strong><span>任务画像、章节索引、未决前 5、近期 4 条</span><span>全文默认不进；可按页 / 章节回读</span></div>
                <div class="ctx-scope__row"><strong>Cards / Outline</strong><span>当前阶段选定的来源块与摘要</span><span>无关材料 / 章节不进入</span></div>
                <div class="ctx-scope__row"><strong>Writer</strong><span>本节 Brief、关联知识卡、来源片段</span><span>不发送其他章节全文</span></div>
                <div class="ctx-scope__row"><strong>Audit</strong><span>本节正文、核验批次、来源切片</span><span>独立批次；不看试读意见</span></div>
                <div class="ctx-scope__row"><strong>Vision / Reasoner</strong><span>局部图 / 原页 + 单一问题</span><span>不接整章生成、不带全文</span></div>
                <div class="ctx-scope__row"><strong>Reader / 试读员</strong><span>成稿、目录、可见图注、用途</span><span>不看原页、不看事实审核结论</span></div>
              </div>
            </section>

            <section class="ctx-rules" style="left:0;top:386px;width:1284px;height:154px">
              <article class="ctx-rule"><span class="ctx-rule__no">01</span><h3>预算</h3><p>默认窗口 32,768 / 输出 8,192；先扣输出与安全余量；主 Agent 单次输入 ≤ 9,200 tokens。</p></article>
              <article class="ctx-rule"><span class="ctx-rule__no">02</span><h3>分批</h3><p>长段按位置拆；Reader 按主题分组，放不下先摘要；主证据不截断。</p></article>
              <article class="ctx-rule"><span class="ctx-rule__no">03</span><h3>回读</h3><p>主编可按页、按章节补查；回看只用于衔接 / 去重，不新增引用权限。</p></article>
              <article class="ctx-rule"><span class="ctx-rule__no">04</span><h3>显式</h3><p>SourceBlock → 知识卡 → 章节映射选证据；不靠整库向量近邻。</p></article>
            </section>
          </div>
          <div class="slide-notes" hidden>
            <p><strong>上下文不是一个无限增大的聊天历史。</strong>系统把完整材料与状态留在本地，每次调用重新组装一个范围明确的上下文包。</p>
            <ul>
              <li>主编每次只拿任务画像、章节索引、前 5 条未决问题和最近 4 条事件；输入上限取 9,200 tokens 与模型可用窗口的较小值。必要时可按页或按关键词回读。</li>
              <li>Writer 只拿本节 Brief、关联知识卡和来源片段；Audit 按独立批次看本节正文、来源切片和核验问题；Vision 只拿局部图和具体问题；Reader 只看成稿、目录、可见图注和用途。</li>
              <li>预算按角色配置：先预留输出和安全余量，再估算输入；优先移除可选字段，不截断主证据。不同角色和模型可分别设置窗口与输出上限。</li>
              <li>长材料按位置切分；Reader 先分组、再模块汇总；内容完全一致时才复用缓存。质量报告可看到上下文输入峰值、分组和按需回读。</li>
              <li>证据选择靠 SourceBlock、知识卡和章节映射的显式关系，不依赖向量近邻；回看已写章节只帮助衔接和去重，不能给正文新增来源权限。</li>
            </ul>
          </div>
        </section>

'''

start = text.index("        <!-- 10 · Architecture -->")
end = text.index("        <!-- 14 · Engineering dossier -->")
text = text[:start] + new_tech + text[end:]

# Renumber section comments.
comment_counter = 0
def comment_number(match):
    global comment_counter
    comment_counter += 1
    return f"        <!-- {comment_counter:02d} · {match.group(1)} -->"

text = re.sub(r"(?m)^        <!-- \d{2} · (.+?) -->$", comment_number, text)
print("section comments renumbered:", comment_counter)

# Renumber folios.
folio_counter = 0
def folio(match):
    global folio_counter
    folio_counter += 1
    return f'<span class="folio">{folio_counter:02d} / {comment_counter}</span>'

text, count = re.subn(r'<span class="folio">\d{2} / \d{2}</span>', folio, text)
print("folios renumbered:", count)

path.write_text(text, encoding="utf-8")
print("written", path, "bytes", path.stat().st_size)
