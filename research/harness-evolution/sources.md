# 来源表

检索日期：2026-12-25。等级：A = 论文、源码、官方文档、公告；B = 维护者博客、厂商研究、可信二手报道；C = 社区讨论。

核验列：
- **复核**：主代理亲自重新打开了摘要或 README，引文已逐字对过。
- **scout**：只由只读子代理打开过，主代理没有复核。引用前要再开一次原文。

## 本仓库自有证据

| ID | 内容 | 位置 | 等级 |
|---|---|---|---|
| A01 | 编辑格式换成 hashline 后，编辑失败率从 7.21%（86/1192）降到 0.81%（2/247），Claude Code 为 0.82%（1/122）。这是捆绑改动，只算探索性证据 | `reports/2026-12-12-longitudinal-evolution-study.md:37` | 自测 |
| A02 | “省 token”插件让首轮负载多 +9,667 字符；171 个工具的全局 MCP 让首轮负载多 +60,223 字符（+61.8%） | `reports/falsification-register.md:14` | 自测 |
| A03 | 写进指令的 `/tmp` 禁令只把 `/tmp` 会话占比从 78.1% 压到 63.0%；那里的工具出错率是具名项目的 2.16 倍 | `reports/falsification-register.md:20` | 自测 |
| A04 | 按 Esc 打断的情况里，60% 是边跑边补充信息，不是纠错（盲评 20 场，κ=0.30） | `docs/co-evolution.md:18` | 自测 |
| A05 | 一次 465 轮的长任务：代理内部推理约 123 万字符，人看到的约 8,200 字符，约 150:1 | `docs/co-evolution.md:25` | 自测 |
| A06 | 单人数据自相关 ρ=0.7 时，“改前 vs 改后”误报 41.6%；随机交替配对置换降到 5.6% | `reports/falsification-register.md:17` | 自测 |

## 研究与开源项目

| ID | 标题 | URL | 类型 | 日期 | 关键结论（原文） | 局限 | 等级 | 核验 |
|---|---|---|---|---|---|---|---|---|
| R01 | Meta-Harness | https://arxiv.org/abs/2603.28052 | 论文 | 2026-03-30 | "the code that determines what information to store, retrieve, and present to the model" | 只在搜索集上有收益；见 R23–R25 | A | scout |
| R03 | Agentic Context Engineering (ACE) | https://arxiv.org/abs/2510.04618 | 论文 | 2025-10-06 | "structured, incremental updates that preserve detailed knowledge" | 只在基准上测过，没做真实长期使用 | A | scout |
| R08 | SWE-agent ACI | https://arxiv.org/abs/2405.15793 | 论文 | 2024-05-06 | "custom agent-computer interface (ACI) significantly enhances an agent's ability to create and edit code files" | 2024 年的结果 | A | scout |
| R09 | mini-swe-agent | https://github.com/SWE-agent/mini-swe-agent | 源码 | 2026 | "Does not have any tools other than bash" | 是对照基线，不是优化器 | A | scout |
| R12 | Evaluating AGENTS.md | https://arxiv.org/abs/2602.11988 | 论文 | 2026-02-12 | "does not generally improve task success rates, while increasing inference cost by over 20%" | 所测仓库原本没有开发者写的上下文文件 | A | scout |
| R14 | Do Context Files Help Coding Agents? | https://arxiv.org/abs/2607.27250 | 论文 | 2026-07-28 | "Context strategy does not measurably move correctness on either agent" | 288 次运行，统计功效有限 | A | scout |
| R15 | Guardrails Beat Guidance | https://arxiv.org/abs/2604.11088 | 论文 | 2026-04-13 | "every individually beneficial rule is a negative constraint" | 一个模型，一个基准；规则数 0–50 时通过率稳定 | A | 复核 |
| R17 | Why Does CLAUDE.md Keep Growing? | https://arxiv.org/abs/2608.11095 | 论文 | 2026-08-11 | "agentic prompts grow nearly monotonically, more than tripling over their lifetime (+226%)" | 观察性研究；“写注释”的解法只在小规模上验证过 | A | 复核 |
| R18 | Context Rot（Chroma） | https://www.trychroma.com/research/context-rot | 技术报告 | 2025-07-14 | "performance grows increasingly unreliable as input length grows" | 合成任务，不是代理轨迹 | B | scout |
| R21 | The Scaffold Effect in Coding Agents | https://arxiv.org/abs/2607.22585 | 论文 | 2026-06-08 | "up to a 40x difference in tokens per solved task" | 通过率只差 0–8 个百分点 | A | scout |
| R22 | Model or Scaffold? Explanatory IRT | https://arxiv.org/abs/2611.41619 | 论文 | 2026-11-30 | "the model carries 81% to 91% of the ability variance, the scaffold 5% to 14%" | SWE-bench 上模型和外壳大多混在一起，无法分开 | A | 复核 |
| R23 | Harness-Delta Attribution | https://arxiv.org/abs/2610.22466 | 论文 | 2026-10-15 | "overfitting and test-time scaling account for 54% and 14% of the gain on average" | 只覆盖基准任务 | A | 复核 |
| R24 | Do Agent Optimizers Compound? | https://arxiv.org/abs/2607.14004 | 论文 | 2026-07-15 | "gains compounded only when regression control was built into the optimization loop" | 单一实验室；RELAI-VCL 是作者自己的方法 | A | 复核 |
| R25 | Rethinking the Evaluation of Harness Evolution | https://arxiv.org/abs/2607.12227 | 论文 | 2026-07-14 | "fails to outperform simple test-time scaling methods both with and without test cases" | 游戏类任务上进化确实有效（+80% / +11%） | A | 复核 |
| R27 | Self-Harness | https://arxiv.org/abs/2606.09498 | 论文 | 2026-06-08 | "accepts candidate edits only after regression testing" | 留出集仍取自同一基准 | A | scout |
| R28 | Agentic Harness Engineering | https://arxiv.org/abs/2604.25850 | 论文 | 2026-04-28 | "localize the gain to tools, middleware, and long-term memory rather than the system prompt" | 只用 Terminal-Bench 2 | A | 复核 |
| R29 | How Coding Agents Fail Their Users | https://arxiv.org/abs/2605.29442 | 论文 | 2026-05-28 | "90.50% of episodes impose effort and trust costs ... 91.49% of visible resolutions still require explicit user correction" | 观察性研究，没做干预 | A | 复核 |
| R30 | TraceLab | https://arxiv.org/abs/2606.30560 | 论文 | 2026-06-29 | "roughly 4,300 coding-agent sessions ... about 350,000 LLM steps" | 只发布轨迹数据，没评估外壳改动 | A | scout |
| R32 | harness-evolve | https://github.com/oyekamal/harness-evolve | 源码 | 2026 | "update its harness ... only when an eval gate proves the change helps" | 3 星；需要约 20 个评测任务 | A | scout |
| R33 | evol | https://github.com/hop-top/evol | 源码 | 2026 | "30 candidates judged, 26 rejected" | pre-alpha；少于 8 个用例时显著性检验自动关闭 | A | 复核 |
| R34 | pi-continual-harness | https://github.com/pungggi/pi-continual-harness | 源码 | 2026 | "a manual /refine that proposes evidence-backed structured CRUD deltas" | 没有统计闸门 | A | scout |
| R35 | Prime Agent | https://arxiv.org/abs/2608.23552 | 论文 | 2026-08-24 | "small, evidence-backed updates to supplemental harness state" | 没做受控消融 | A | scout |

## 从业者观点

| ID | 标题 | URL | 类型 | 日期 | 关键结论（原文） | 局限 | 等级 | 核验 |
|---|---|---|---|---|---|---|---|---|
| P01 | Harness engineering（OpenAI） | https://openai.com/index/harness-engineering/ | 博客 | 2026-02-11 | "Humans steer. Agents execute." | 厂商自述；没说是什么产品 | B | scout |
| P04 | Effective context engineering（Anthropic） | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 博客 | 2025-09-29 | "a finite resource with diminishing marginal returns" | 概念性文章 | B | scout |
| P06 | Code execution with MCP（Anthropic） | https://www.anthropic.com/research/code-execution-with-mcp | 博客 | 2025-11-04 | "loading all tool definitions upfront ... slows down agents" | 文中 98.7% 是最好情况 | B | scout |
| P10 | Multi-Agents: What's Actually Working（Cognition） | https://cognition.com/blog/multi-agents-working | 博客 | 2026-04-22 | "multiple agents contribute intelligence ... while writes stay single-threaded" | 厂商自报 | B | scout |
| P11 | Improving Deep Agents with harness engineering（LangChain） | https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering | 博客 | 2026-02-17 | "We only changed the harness."（52.8→66.5） | 收益绑定特定模型 | B | scout |
| P16 | Why Software Factories Fail（HumanLayer） | https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md | 博客 | 2026-07 | "the lights off factory does not work." | 作者自己说 "I can't prove this" | B | scout |
| P17 | The importance of Agent Harness in 2026 | https://www.philschmid.de/agent-harness-2026 | 博客 | 2026-01-05 | "our infrastructure (Harness) must be lightweight" | 观点文章 | B | scout |
| P18 | Harness engineering for coding agent users（Fowler 网站） | https://martinfowler.com/articles/harness-engineering.html | 博客 | 2026-04-02 | "we need ways to increase our confidence in their result" | 只是思维模型 | B | scout |
| P19 | Are Harnesses Worth the Cost?（Fowler 网站） | https://martinfowler.com/articles/are-harnesses-worth-the-cost.html | 博客实验 | 2026-10-13 | "succeeded in only 3 of 10 unharnessed runs and all 10 with the harness" | 一个小实验；没算外壳的编写成本 | B | scout |
| P20 | We removed 80% of our agent's tools（Vercel） | https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools | 博客 | 2025-12-22 | "The agent got simpler and better at the same time." | n=5 个查询 | B | scout |
| P21 | Getting Out of the Model's Way | https://www.corepass.com/research/getting-out-of-the-models-way | 博客实验 | 2026-11-05 | "Tool-call failures collapsed by 90% (80 → 8), but output truncations doubled" | 一个模型，一个种子 | B | scout |
| P24 | Freehand | https://arxiv.org/abs/2612.02442 | 论文 | 2026-12-01 | "with lower-tier models the first-party harnesses win again ... the best harness is the one that decides the least" | 预印本 | A | 复核 |
| P25 | Specialize by Subtraction | https://arxiv.org/abs/2612.08852 | 论文 | 2026-12-05 | "reduces recorded Claude Code charges by 24.2%" | 成本的 95% 区间跨过 0 | A | scout |
| P26 | An Empirical Study of Harness Design | https://arxiv.org/abs/2609.20804 | 论文 | 2026-09-17 | "Planning shifts from an accuracy scaffold for weaker models to a cost saver for stronger models" | 一个轻量外壳，四个模型 | A | 复核 |
| P31 | Best practices for Claude Code | https://code.claude.com/docs/en/best-practices | 官方文档 | 2026-12-25 访问 | "enforce the rules that can't have exceptions" | 是建议，不是评测 | A | scout |

## Manus 与通用代理

| ID | 标题 | URL | 类型 | 日期 | 关键结论（原文） | 局限 | 等级 | 核验 |
|---|---|---|---|---|---|---|---|---|
| M01 | Context Engineering for AI Agents: Lessons from Building Manus | https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus | 博客 | 2025-07-18 | "the KV-cache hit rate is the single most important metric for a production-stage AI agent" | 自述经验，没做对照；主代理复核时连接被重置 | A | scout |
| M03 | Introducing Manus 2.0 | https://manus.im/blog/introducing-manus-2-0 | 博客 | 2026 | 新外壳名为 "Cascade" | 没有架构细节 | B | scout |
| M04 | Manus Joins Meta | https://business.meta.com/news/manus-joins-meta-accelerating-ai-innovation-for-businesses/ | 公告 | 2025-12-29 | "served more than 147T tokens and created more than 80M virtual computers" | 收购方的宣传稿 | A | scout |
| M05 | China blocks Meta's acquisition of Manus（日经） | https://asia.nikkei.com/business/technology/china-blocks-meta-s-2bn-acquisition-of-manus-after-security-review | 新闻 | 2026-04-27 | "Beijing has prohibited Meta's acquisition" | 付费墙，只读到导语 | B | scout |
| M06 | Manus Resumes Independent Operations | https://manus.im/blog/manus-resumes-independent-operations | 博客 | 2026-09-01 | "formally resumed independent operations" | 没讲中断原因 | B | scout |
| M12 | pi coding agent 设计记录 | https://mariozechner.at/posts/2025-11-30-pi-coding-agent/ | 设计文档 | 2025-11-30 | "if I don't need it, it won't be built" | 个人偏好，没有评测 | A | scout |
| M13 | How we contain Claude across products（Anthropic） | https://www.anthropic.com/research/how-we-contain-claude | 工程文章 | 2026-05-25 | 用户批准了约 93% 的权限请求；钓鱼提示在 25 次重试中有 24 次窃取了凭据 | 厂商自报 | A | scout |
| M18 | Unrolling the Codex agent loop | https://openai.com/index/unrolling-the-codex-agent-loop/ | 博客 | 2026-01-23 | "context window management is one of the agent's many responsibilities" | 只讲 Codex CLI | B | scout |
| M21 | The Coding Agent Is Dead（Amp） | https://ampcode.com/news/the-coding-agent-is-dead | 博客 | 2026-02-19 | "the prompts and tools you wrap around a model — is no longer the limiting factor" | 有利益相关，没有数据 | B | scout |
| M22 | Droid 1.0: Building a Frontier Harness（Factory） | https://factory.com/news/frontier-harness | 博客 | 2026-10-29 | 用程序批量调工具：312 次工具调用合并成 2 次请求 | 对照组是估算的，不是实测 | B | scout |
| M10 | ClawHavoc（Palo Alto Networks） | https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/ | 安全研究 | 2026-02-01 | 恶意技能从 341 个涨到 824 个 | 扫描的市场一直在变 | B | scout |
| M26 | The Day Claude Decided to Delete My Whole Codebase | https://sebastianspicker.github.io/posts/the-day-claude-deleted-my-codebase/ | 事故报告 | 2026-10-05 | "a better model in a poorly constrained harness just fails more impressively" | N=1；作者关了沙箱 | B | scout |

## 人与代理的交互

| ID | 标题 | URL | 类型 | 日期 | 关键结论（原文） | 局限 | 等级 | 核验 |
|---|---|---|---|---|---|---|---|---|
| H01 | METR 早期 2025 RCT | https://arxiv.org/abs/2507.09089 | 论文 | 2025-07-12 | "increases completion time by 19%" | 被 H02 部分推翻 | A | scout |
| H02 | METR 实验设计更新 | https://metr.org/blog/2026-02-24-uplift-update/ | 博客 | 2026-02-24 | "we now estimate a speedup of -18%" | 置信区间跨 0 | B | scout |
| H06 | Faster but Not Wiser | https://arxiv.org/abs/2511.02922 | 论文 | 2025-11-04 | "no corresponding improvement in overall comprehension (p=0.59)" | n=15 | A | scout |
| H07 | (Im)Paired Programming | https://ctbaumler.github.io/files/impaired_programming.pdf | 预印本 | 2026 | "auto-accepted edits—are linked with lower comprehension" | n=54 名学生 | A | scout |
| H09 | Habituation at the Gate | https://arxiv.org/abs/2606.22721 | 论文 | 2026-06-21 | "approval rate from 30.1% to 36.8%" | 观察性研究 | A | 复核 |
| H12 | Oversight Has a Capacity | https://arxiv.org/abs/2606.08919 | 论文 | 2026-06-08 | "more human oversight can make a system less safe" | 是建模结果，不是人类实验 | A | 复核 |
| H13 | Who Is Watching Now, LLM or Human? | https://arxiv.org/abs/2612.36092 | 论文 | 2026-12-22 | "88% of these redirecting texts state a requirement the developer had not given before" | 只有 Claude Code；拒绝是从轨迹推断的 | A | 复核 |
| H16 | Principles of Mixed-Initiative UI（Horvitz） | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/chi99horvitz.pdf | 论文 | CHI 1999 | "efficient means by which users can directly invoke or terminate" | 1999 年的结果 | A | scout |
| H18 | Claude Code permissions | https://code.claude.com/docs/en/permissions.md | 官方文档 | 2026-12-25 访问 | "You can attach a note to Claude when you approve or deny a single action" | 没有使用频率数据 | A | scout |
| H19 | codex PR #13841 | https://github.com/openai/codex/pull/13841 | 源码 | 2026-03-09 | "split the pending input preview into labeled pending-steer and queued follow-up sections" | 只改了界面 | A | scout |
| H22 | GitHub Spec Kit | https://raw.githubusercontent.com/github/spec-kit/main/README.md | 官方文档 | 2026-12-25 访问 | "reviewing each result before continuing" | 没有效果评估 | A | scout |
| H23 | Interruptive Thinking（PPIG 2026） | https://ppig.org/files/2026-PPIG-37th-garg.pdf | 论文 | 2026 | "193 are hard and 218 soft" | 单人自我民族志 | A | scout |
| H25 | Human-Agent Collaboration Survey（ACL 2026 Findings） | https://aclanthology.org/2026.findings-acl.1811.pdf | 综述 | 2026 | "evaluative, corrective, guidance, and implicit feedback" | 分类没有经过实证验证 | A | scout |
