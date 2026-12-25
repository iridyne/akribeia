# 代理能做得更多，人还有几次机会改变方向？

[资料库](README.md) · [项目里发生了什么](project.md) · [人怎样改变机器的选择](choice.md) · [怎样比较](methods.md)

同一个“拒绝”可能是“不准动这个文件”，也可能是“文件可以动，但不能按这个规则改”。把第一次点击省掉，可能连第二句话的机会也省掉了。反过来，能随时发消息，也不保证消息赶在选择之前到达。**要找的是人还有机会改变哪一步，不是界面上还剩几个按钮。**

这里把模型之外安排工具、上下文、执行顺序和检查的程序称为**运行环境**（agent harness）。它会影响代理做成什么，也会影响人何时能介入。下面分开看。旧号只定位 [2026-12-25 的运行环境调研](https://github.com/iridyne/akribeia/blob/v0-archive/research/harness-evolution/sources.md)，不与别的目录通用。旧表的 A、B 是出处类别；“复核”是当时重开过摘要或说明，“初查”对应旧表的 `scout`。它们不是本页的新评级。旧表 A01–A06 的本地观察与更正见[项目记录](project.md)。

下列论文除另注外，核对到链接所示的作者摘要，日期用题录日期；没有复现。产品页、仓库说明和讨论核对到所列位置，动态页面查阅于 2026-12-25。厂商写出了功能，不等于用户用过，更不等于它有效。

## 一次允许执行，同时放走了什么

Chen 等把一次权限请求拆出了两件事：是否允许运行，是否趁此说清工作应该怎样做。这个区分比拒绝率更值得保留。若两个助手都很少被拒绝，一个总在尚能改向时交出选择，另一个根本没有给过机会，不能因拒绝率相同判它们一样好。

| 旧号与旧核验 | 原文与位置 | 读到什么，边界在哪里 |
|---|---|---|
| H13 · A 复核 | Zihan Chen 等，[Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092)，2026-12-22 | Claude Code 的 88,787 项任务。默认模式下，29% 的拒绝附有文字。437 段文字中，64% 改方法、范围或顺序；**这些改向文字**中 88% 补了先前没给的要求。作者另核对了下一次相关行动。请求从轨迹推断；不能把 88% 用在所有拒绝、打断或用户上。 |
| R29 · A 复核 | Ningzhi Tang 等，[How Coding Agents Fail Their Users](https://arxiv.org/abs/2605.29442)，2026-05-28 | 20,574 场会话，以开发者提出异议来发现偏离。91.49% 的**可见解决过程**仍需用户明确纠正。沉默、没发现和来不及纠正的情况不在这个分母里。 |
| H23 · A 初查 | Sudhanshu Garg，[Interruptive Thinking](https://ppig.org/files/2026-PPIG-37th-garg.pdf)，PPIG 2026，摘要、§§3–4 | 作者本人的 29 场会话产生 47 份编码记录。有停顿强度标记的 411 个事件分成 193 次硬停、218 次软停。多份记录可来自同一场；不是 411 个人，更不是按键意图的标签。 |
| H25 · A 初查 | Zou 等，[LLM-Based Human-Agent Collaboration and Interaction Systems](https://aclanthology.org/2026.findings-acl.1811.pdf)，ACL Findings 2026，§3.2 | 综述区分评价、纠正、指导和隐含反馈。可借作读记录时的问题，不能仅凭动作自动判定是哪一种。 |
| H09 · A 复核 | Yu 等，[Habituation at the Gate](https://arxiv.org/abs/2606.22721)，2026-06-21 | 400 位重复审阅者、11,429 次评审。早期到后期批准率从 30.1% 到 36.8%，行内评论减少，等待却变长。这是代码评审观察，不是权限弹窗实验，也没直接量注意力。 |
| H12 · A 复核 | Emre Turan，[Oversight Has a Capacity](https://arxiv.org/abs/2606.08919)，2026-06-08 | 125 个刻意偏向困难情形的动作上，风险标注一致性有限。增加转交可能反而降低安全，是假设审阅人会随负荷疲劳的**模型结果**，不是测出了最佳提问次数。 |
| H16 · A 初查 | Horvitz，[Principles of Mixed-Initiative User Interfaces](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/chi99horvitz.pdf)，CHI 1999 | 直接发起和终止、错猜意图的代价早有讨论。与旧文献账本的 LIT-016 是同一作品，原文定位见[历史材料](history.md)。不能据此推出每次必须停一下。 |

[本项目的反例](project.md#按键不能说明意图)恰好防止把这些描述套过来：维护者可以直接补充要求，不需要先按 Esc。即便观察到打断后立刻补充，也不能由先后关系推出必须设计一个“打断再补充”的入口。

## 已经可以说话，为什么还得看下一步

| 旧号与旧核验 | 原文与位置 | 能做的事和仍缺的证据 |
|---|---|---|
| H18 · A 初查 | Anthropic，[Claude Code 权限说明](https://code.claude.com/docs/en/permissions.md)，Add a comment when you answer a permission prompt | 多种单次允许或拒绝可以附言；网页与浏览器请求、保存规则等情形例外。能写附言不保证后续遵守。 |
| H19 · A 初查 | OpenAI，[Codex #13841](https://github.com/openai/codex/pull/13841)，2026-03-07 提交、03-09 更新，Summary | 终端把待送的改向消息与排队的后续任务分开，说明下一次工具调用后送出和立即中断再送的区别。这是特定产品的合并说明，不是 OMP 的行为证据。 |
| H22 · A 初查 | GitHub，[Spec Kit](https://raw.githubusercontent.com/github/spec-kit/main/README.md)，Spec-Driven Development | 逐步给出指令，检查每步结果再继续。可作为频繁审阅的对照；没有表明哪一步非问不可。 |
| P01 · B 初查 | Ryan Lopopolo，[Harness engineering](https://openai.com/index/harness-engineering/)，OpenAI，2026-02-11，开篇与空仓库案例 | 描述工程师把握方向、代理执行的团队实践。不能只用代码产量判断人保住了什么能力。 |
| M18 · B 初查 | Michael Bolin，[Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)，OpenAI，2026-01-23，The agent loop | 模型选择动作、工具返回观察、模型再选择。区分消息已经发出与下一次决策已经用到它；只描述该文的 Codex CLI。 |
| P10 · B 初查 | Walden Yan，[Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)，Cognition，2026-04-22，开篇与代码评审例 | 多个代理可以提供看法，仍由一处写入。减少相互冲突的写入，不保证留下的选择就是人的选择。 |
| P16 · B 初查 | HumanLayer，[Why Software Factories Fail](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md)，旧表记 2026-07，文中讨论无人值守及其后自限段 | 作者质疑不靠人把关能否长期保持质量，也明确说无法证明。它提出了长期问题，不能给无人值守判死刑。 |
| P18 · B 初查 | Birgitta Böckeler，[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)，2026-04-02，导言与检查方式分类 | 让代理先用反馈纠正问题，减少交给人的检查。机器更容易检查的东西未必就是人关心的东西。 |
| P31 · A 初查 | Anthropic，[Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)，开篇、Enforce the rules that can't have exceptions | 区分写进提示的要求和由程序执行的约束。不能把一份文字原型说成运行时能保证的拦截。 |

**怎样用在比较里。** 给普通助手和专门交互同一件事、同样清楚的正反例和同样的改规则机会。记录人答复前什么还没定，答复后第一个受影响的动作和一项不该变的后果。若两者都照办，就不能把[普通助手也能做到的事](../distinctions.zh-CN.md#答复有没有改变下一步)算作新交互的贡献。

## Manus、OpenClaw 和使用者的不同选择

[Manus 快速入门](https://manus.im/docs/introduction/quickstart)的 Start your first task 第 4–5 步让人给目标、等待执行、在原任务里追问或另开分支。[Peter Steinberger 的 OpenClaw 介绍](https://openclaw.ai/blog/introducing-openclaw)（2026-01-29）和[个人助手说明](https://docs.openclaw.ai/start/openclaw)的 Good defaults first 则把代理接入已有通信渠道，单独配置工具权限。值得比较的是两种工作节奏：人离开后再回来，或在原来的谈话中随时改口。**两者都没有给出“方向已经变了，人何时发现”的测量。**

| 原文与位置 | 值得追问的事 | 不能当作什么 |
|---|---|---|
| Hacker News，[rzk 的提问](https://news.ycombinator.com/item?id=50151036)，2026-10-19，主帖引文与首条回应 | 一边担心自己在交付不理解的东西，另一边认为与信任同事相似，无须逐行检查。什么后果值得亲自判断？ | 主帖转引别人的经历，不是独立核实的访谈或发生率。 |
| Hacker News，[dgellow 的评论](https://news.ycombinator.com/item?id=47960715)，2026-04-30，首段 | 审阅时能跟上，后来被问细节时却可能答不出。若能很快找回依据，还能答对新问题吗？ | 自述没有对照，也没有测过停用助手后的迁移。 |
| Hacker News，[xiaoyu2006 的提问与两条回应](https://news.ycombinator.com/item?id=48542239)，2026-06-15 至 16 日 | 即使架构由本人定，代码也可能快到审不完。回应者分别提出按小块审阅、先审计划再让另一代理检查偏差。哪一步还能让本人改主意？ | 信心回升是自述。检查实现符合计划，仍可能漏掉计划本身错了。 |
| Hacker News，[trencedamp 的主帖](https://news.ycombinator.com/item?id=49622554)，2026-09-09，第 1–5 段 | 作者说自己无法解释新功能改了什么、会破坏什么，于是放弃代理开发的分支，回到手写。能否保留判断能力而不必放弃整个分支？ | 作者同时在意归属感和乐趣。不能由回到手写推出代理造成了技能退化。 |
| Hacker News，[evansjp 的 Grepathy 介绍](https://news.ycombinator.com/item?id=48920537)，2026-07-15，开头三段 | 作者说代理替项目决定怎样创建访客，自己被追问才发现。事后找回理由和事前有权决定，哪一个缺了？ | 同时在介绍自己的产品；不能由此验证产品效果或日志保留期限。 |

旧调查还追过 Manus 的产品和公司变化。把这些材料留在这里，避免把发布先后当作技术演进的因果链。

| 旧号与旧核验 | 出处与位置 | 适用范围 |
|---|---|---|
| M01 · A 初查 | Manus，[Context Engineering for AI Agents](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)，2025-07-18，缓存命中率一节 | 这次读到动作与观察不断累积，厂商称平均输入输出约 100:1，建议固定前缀、只追加。是模型侧用量，不是人漏读的比例，也不是[本地长任务](project.md)的计量口径。 |
| M03 · B 初查 | Manus，[Introducing Manus 2.0](https://manus.im/blog/introducing-manus-2-0)，2026，§1 | 厂商称按需要加载专门能力，列出新运行环境 Cascade；没有给出实现与对照。 |
| M04 · A 初查 | Meta，[Manus Joins Meta](https://business.meta.com/news/manus-joins-meta-accelerating-ai-innovation-for-businesses/)，2025-12-29，开头 | 记录当时公告。用量宣传不能当作协作质量，也不能据此断定之后的归属。 |
| M05 · B 初查 | Nikkei Asia，[收购受阻报道](https://asia.nikkei.com/business/technology/china-blocks-meta-s-2bn-acquisition-of-manus-after-security-review)，2026-04-27 | 仅核到标题与导语，未核全文或监管文件。 |
| M06 · B 初查 | Manus，[Manus Resumes Independent Operations](https://manus.im/blog/manus-resumes-independent-operations)，2026-09-01，首段 | 只记公司宣布恢复独立运营；不据此补写中间原因或推断技术改动。 |

## 把人和代理的成绩分开

| 旧号与旧核验 | 原文 | 正反结果该怎样读 |
|---|---|---|
| H01 · A 初查 | Becker 等，[METR 早期开发者研究](https://arxiv.org/abs/2507.09089)，2025-07-12 | 16 位熟悉所维护项目的开发者，246 项任务随机允许或禁止使用当时的 AI。允许使用时耗时增加 19%，事后本人却估计节省 20%。不能外推到所有工具、年份或新手。 |
| H02 · B 初查 | METR，[为什么更改研究设计](https://metr.org/blog/2026-02-24-uplift-update/)，2026-02-24，开篇与 Wider adoption | 后续研究中，原参与者子集估计值为 −18%，区间 −38% 至 +9%。作者指出不愿停用 AI 的人可能不再参与，并行使用也难计时。区间跨零，不能宣布效果已反转。 |
| H06 · A 初查 | Qiao 等，[Faster but Not Wiser](https://arxiv.org/abs/2511.02922)，2025-11-04 | 15 名计算机专业研究生在陌生代码库中分别用和不用 Copilot。完成表现提高，总体理解未检出相应提高（p=0.59）。不是证明理解不变或必然变差。 |
| H07 · A 初查 | Balepur 等，[(Im)Paired Programming](https://ctbaumler.github.io/files/impaired_programming.pdf)，2026 | [人的表现](people.md)保留了扩展任务的工具条件：禁用代理不等于不能用聊天。自动接受编辑与理解之间的关系也不能按随机干预解释。 |
| R30 · A 初查 | Zhu 等，[TraceLab](https://arxiv.org/abs/2606.30560)，2026-06-29 | 作者日常使用 Claude Code 和 Codex 的约 4,300 场会话、约 35 万个模型步骤，用来研究服务负载。长执行链与短输出不直接测量人的遗忘。 |

## 多写规则和少给工具，哪一种更好

**先固定问题。** 同一代理少花钱、做对更多题、减少人必须记住的例外，是三种不同的改进。旧调查把前两种当作运行环境的结果。第三种还要让人遇到新例外，自己决定能否照旧处理。

| 旧号与旧核验 | 出处与位置 | 结果与限制 |
|---|---|---|
| R03 · A 初查 | Qizheng Zhang 等，[Agentic Context Engineering](https://arxiv.org/abs/2510.04618)，2025-10-06 | 用结构化增量修订减少整篇重写时的细节流失。要保留什么策略与什么旧要求应当失效，是两个问题。 |
| R12 · A 初查 | Gloaguen 等，[Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)，2026-02-12 | 两类仓库任务中，提供上下文文件通常没提高成功率，平均推理成本增加超过 20%。但代理会遵守其中的指令，非常规做法仍可能值得写。 |
| R14 · A 初查 | Prakhar Khatri，[Do Context Files Help Coding Agents?](https://arxiv.org/abs/2607.27250)，2026-07-28 | 三个仓库、17 项任务、288 次运行。两种代理都没测出明确的正确率变化；任务少，不能排除较小差异。 |
| R15 · A 复核 | Xing Zhang 等，[Guardrails Beat Guidance](https://arxiv.org/abs/2604.11088)，2026-04-13 | 在可区分表现的 SWE-bench Verified 子集上，随机规则与精选规则同升 13.8 个百分点。单条获益者都是禁止性约束，但 0–50 条时通过率稳定。限定 Claude Code 与 Opus 4.6，不是禁止句的普遍定律。 |
| R17 · A 复核 | Chakrabarti 等，[Why Does CLAUDE.md Keep Growing?](https://arxiv.org/abs/2608.11095)，2026-08-11 | 1,867 个仓库的指令记录显示，添加容易，旧指令很少删除。注释实验和观察性增长不是同一证据。留下理由有助于追问还能否删，不能证明删后仍安全。 |
| R18 · B 初查 | Hong、Troynikov、Huber，[Context Rot](https://www.trychroma.com/research/context-rot)，Chroma，2025-07-14，开篇与 Needle in a Haystack Extension | 改变长度与检索条件来观察模型表现。不能直接当成长代理会话或人类注意力实验。 |
| P04 · B 初查 | Anthropic，[Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)，2025-09-29，Why context engineering…、长任务一节 | 比较压缩、记笔记和分派子任务。讨论给模型看什么，不决定人该坚持哪些判断。 |
| P06 · B 初查 | Anthropic，[Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)，2025-11-04，工具定义与中间结果两例 | 把处理放在程序中，按需取回结果。文中的最高节省幅度不是平均效果；摘要也可能省掉需本人裁决的例外。 |
| M22 · B 初查 | Factory，[Droid 1.0](https://factory.com/news/frontier-harness)，2026-10-29，Programmatic tool calling | 迁移并核对 151 项事务，312 次工具调用；脚本方式是 2 次模型请求，直接方式的 36 次是按每次 10 个调用建模，不是另一组实测。 |

### 让模型自己决定的反例

| 旧号与旧核验 | 出处与位置 | 结果与限制 |
|---|---|---|
| R08 · A 初查 | Yang 等，[SWE-agent](https://arxiv.org/abs/2405.15793)，2024-05-06 | 为代理专设浏览、编辑、测试的操作方式，报告了任务收益。这里改善的是模型使用计算机的能力，见[旧账本的 LIT-003](methods.md#旧文献账本的十七条判断)。 |
| R09 · A 初查 | SWE-agent，[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)，README 中 bash only 的说明 | 只给命令行也可组织一套代理工作方式，是应保留的简单对照；并非与上一行配对的同条件实验。 |
| M12 · A 初查 | Mario Zechner，[pi coding agent 设计记录](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)，2025-11-30，pi-ai 一节前 | 按作者本人需要删减功能。个人设计取舍不是性能证据。 |
| P17 · B 初查 | Philipp Schmid，[The importance of Agent Harness in 2026](https://www.philschmid.de/agent-harness-2026)，2026-01-05，The Bitter Lesson… | 模型变化后应重议外加的步骤。这是主张，不是已经量出的最优配置。 |
| M21 · B 初查 | Amp，[The Coding Agent Is Dead](https://ampcode.com/news/the-coding-agent-is-dead)，2026-02-19，开头三段 | 认为瓶颈已移到代码库和组织方式。若改清项目本身就能解决，就不该追加交互。原文未做对照。 |
| P24 · A 复核 | Zeng 等，[Freehand](https://arxiv.org/abs/2612.02442)，2026-12-01 | 作者在三类前沿模型的 11 种设置中报告更高分、更快且更便宜。换到能力较弱的模型，原厂环境又占优。 |
| P26 · A 复核 | Fan 等，[An Empirical Study of Harness Design](https://arxiv.org/abs/2609.20804)，2026-09-17 | 固定执行循环，四个模型、176 种匹配设置。计划对较弱模型偏向提高正确率，对较强模型偏向节省成本。工具取舍还依赖模型使用命令行的能力。 |
| P25 · A 初查 | Chi 等，[Specialize by Subtraction](https://arxiv.org/abs/2612.08852)，2026-12-05 | 按部署任务删工具。50 个终端任务上账单下降、完成率相同；换到 20 个新任务，成本区间包括增减两种可能。 |
| P20 · B 初查 | Andrew Qu，[We removed 80% of our agent’s tools](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)，Vercel，2025-12-22，结果表 | 内部数据查询助手从 4/5 变成 5/5。只多做对一题，不能用百分比掩盖样本量。 |
| P21 · B 初查 | Corepass，[Getting Out of the Model’s Way](https://www.corepass.com/research/getting-out-of-the-models-way)，2026-11-05，开篇三项结果、§2 | 在两边都正常完成的 106 题中，解出 64 对 61。删减工具后，调用失败 80→8，输出截断 72→149。改善一个错误计数可能把失败移到别处。 |
| P11 · B 初查 | LangChain，[Improving Deep Agents](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)，2026-02-17，开篇成绩与初始配置 | 固定 GPT-5.2-Codex，厂商报告 Terminal-Bench 2.0 从 52.8 到 66.5。改的是一组配套措施，不能归给其中某句提示。 |
| P19 · B 初查 | Naresh Jain，[Are Harnesses Worth the Cost?](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html)，2026-10-13，导言与 Experiment setup | 同一服务的外部验收，Sol 两边全过，Luna 从 3/10 到 10/10。单个服务，不能用运行费用代替编写与维护整套检查的成本。 |

## 可以改进自己，能否证明改进还在

人以后遇到的恰恰不是今天练过的题。若候选方案看过所有反例、花了更多次尝试，最后又用这些题验收，一个高分至少有两种更简单的解释：记住了题，或者多试了几次。

| 旧号与旧核验 | 出处与位置 | 什么结果会改变判断 |
|---|---|---|
| R21 · A 初查 | Vats、Golev，[The Scaffold Effect](https://arxiv.org/abs/2607.22585)，题录 2026-06-08 | 两个模型、三种运行环境、50 项任务。每解出一题的用量最多相差 40 倍；同一模型的通过率差为 0–8 个百分点。不能把最高倍数写成一般提速。 |
| R22 · A 复核 | Bulut 等，[Model or Scaffold?](https://arxiv.org/abs/2611.41619)，2026-11-30 | 在能交叉比较的配置中，模型解释能力方差的 81%–91%，环境占 5%–14%。许多模型只出现在一个环境中；这些比例不是可单独归因的成功率。 |
| R01 · A 初查 | Lee 等，[Meta-Harness](https://arxiv.org/abs/2603.28052)，2026-03-30 | 提案者可查过去候选源码、分数和执行轨迹。摘要还报告跨留出模型的数学结果，旧表的“只在搜索集上有收益”过强；反过来也不能证明原始轨迹不可替代。 |
| R23 · A 复核 | Ding 等，[Harness-Delta Attribution](https://arxiv.org/abs/2610.22466)，2026-10-15 | 在搜索集上有显著提升的 21 种设置中，作者估计平均 54% 的增益来自过拟合、14% 来自增加推理计算。余量不等于已证明能迁移的部分。 |
| R24 · A 复核 | Wenxiao Wang 等，[Do Agent Optimizers Compound?](https://arxiv.org/abs/2607.14004)，2026-07-15 | Terminal-Bench 2.0 两轮优化。首轮能迁移，次轮未必继续改善；作者的方法把防退步纳入循环。范围限于该比较。 |
| R25 · A 复核 | Yike Wang 等，[Rethinking the Evaluation of Harness Evolution](https://arxiv.org/abs/2607.12227)，2026-07-14 | 同预算的 Terminal-Bench 2.1 比较中未胜过简单的多试几次；在长程游戏上却有优势。不能只引否定的一半。 |
| R27 · A 初查 | Hangfan Zhang 等，[Self-Harness](https://arxiv.org/abs/2606.09498)，2026-06-08 | 从失败中提议小改、回归测试后才接受。作者报告九组模型与任务组合的留出成绩均提升；这检验的是代理，不是人的接手。 |
| R28 · A 复核 | Jiahang Lin 等，[Agentic Harness Engineering](https://arxiv.org/abs/2604.25850)，2026-04-28 | 作者将收益定位到工具、中间处理和长期记忆，而非系统提示。旧表写“只用 Terminal-Bench 2”太宽：摘要还列出冻结配置后在 SWE-bench Verified 的迁移结果。 |
| R35 · A 初查 | Karten 等，[Prime Agent](https://arxiv.org/abs/2608.23552)，2026-08-24 | 描述跨任务保留历史、技能和配置，也允许人查看会话。持久保存不保证旧判断今天仍然适用。 |
| R32 · A 初查 | oyekamal，[harness-evolve](https://github.com/oyekamal/harness-evolve)，仓库简介与 Layout | 项目声明在留出评估通过后才更新规则。未运行，不能据此认定评估集独立或更新可靠。 |
| R33 · A 复核 | hop-top，[evol](https://github.com/hop-top/evol)，README 开头、What sets it apart | 项目自报评过 30 项、拒绝 26 项。按案例配对，少于 8 个配对案例会停用显著性检验。不能把重复运行当成更多独立案例。 |
| R34 · A 初查 | pungggi，[pi-continual-harness](https://github.com/pungggi/pi-continual-harness)，README 开头与 Usage | 人可以主动请求一份有依据的增删改提议。提议、实际采用和证明有效要分开记。 |

## 哪怕人不必多看，保护仍要保留

| 旧号与旧核验 | 出处与位置 | 不可混用的判断 |
|---|---|---|
| M13 · A 初查 | Anthropic，[How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude)，2026-05-25，开篇权限遥测 | 厂商称约 93% 的权限提示被批准。批准不表示人理解后果，更不是以后都同意。 |
| M10 · B 初查 | Oren Yomtov，[ClawHavoc](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/)，2026-02-01，Intro 更新 | 第三方技能的调查记录提醒人核对来源。市场和调查范围都在变，不能推算普通用户的风险比例。 |
| M26 · B 初查 | Sebastian J. Spicker，[The Day Claude Decided to Delete My Whole Codebase](https://sebastianspicker.github.io/posts/the-day-claude-deleted-my-codebase/)，2026-10-05，The Title Is Wrong、What Actually Failed | 作者自己纠正标题：并非模型有意作出删除决定。执行环境缺少隔离与备份。是单一事故自述，不是不同防护方式的对照。 |

让人免查一项事实，不等于允许程序略过核验。让代理少问一次研究方向，也不能替代必要的操作授权。[哪些检查可以撤销](change.md#没查到和确定没有)，取决于证据覆盖的是哪项判断、哪个时点和哪些情况。
