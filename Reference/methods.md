# 怎样不让一个好分数代替原来的问题

[资料库](README.md) · [项目记录与更正](project.md) · [人的表现](people.md) · [代理与运行环境](harness.md)

给助手加了一条“调价时记得查合同”的提醒，下一次它果然查了。**如果合同已经全部到期，这次遵守提醒反而可能是研究想消除的负担。** 一个只给“有没有查”打分的实验，会奖励错误的方向。

这页回查两份早期记录：[文献账本](https://github.com/iridyne/akribeia/blob/v0-archive/claims/literature.toml)写的是当时相信什么，[方法比较](https://github.com/iridyne/akribeia/blob/v0-archive/docs/prior-art.md)写的是当时打算借什么。两份都可在本地标签 `v0-archive` 查阅。早期写下“采用”不证明实施过。下面把旧主张、能核对的原文、今天还值得用的办法分开。动态页面查阅于 2026-12-25，仓库说明不作运行验证。

## 先问评分会不会奖错东西

[早期方法比较 §1](https://github.com/iridyne/akribeia/blob/v0-archive/docs/prior-art.md#1-agent-evaluation-frameworks)把执行、评判、汇总分开。用在今天，同一个结果可能有三种来历：助手替人判断，程序变得容易修改，或人能够独立判断。评分时不区分是谁做的，后面再精确也没有用。

| 原文与定位 | 可以借的办法 | 还需要防什么 |
|---|---|---|
| UK AISI，[Inspect AI](https://inspect.aisi.org.uk/)，Hello, Inspect | 分开准备样本、产生答案和评判答案。先固定哪些后果才算改向。 | 评判器读到了预期答案，不能让接受检验的人也看到答案。 |
| Kapoor 等，[Holistic Agent Leaderboard](https://arxiv.org/html/2510.11977)，2025-10-13，v1 §2；Princeton PLI，[HAL 说明](https://github.com/princeton-pli/hal-harness)，Features | 保持运行条件可比较，同时记录成绩、费用和执行过程。 | 记录代理的用量，不等于量到了维护者用于阅读、答复和复核的时间。 |
| Harbor，[Terminal-Bench](https://github.com/harbor-framework/terminal-bench)，Running the Benchmark | 先拿已知正确的解验证评测能工作。本项目还要有应当被判错的反例。 | 程序验收通过不保证人能预测结果。不要拿同一批反例既教又考。 |
| Promptfoo，[Assertions and Metrics](https://www.promptfoo.dev/docs/configuration/expected-outputs/)，`equals` 示例与模型评分字段 | 可直接判定的后果先直接比。例如普通单应跟调，已结清单不动。 | “给出了详尽解释”不是“人已掌握判断”，换模型评分也不解决。 |
| Shankar 等，[Who Validates the Validators?](https://arxiv.org/abs/2404.12272)，2024-04-18，摘要；[出版入口](https://dl.acm.org/doi/fullHtml/10.1145/3654777.3676450)未读通 | EvalGen 让人评一部分输出，用来选择符合人意的评判办法。作者同时发现，看过输出会改变人所用的标准。 | 探索时可以据此修正问题；不能看完结果再把新标准说成原定标准。这里依据预印本，不假定两版相同。 |

**对本项目最有用的反例**：助手在答复前已经按旧规则做了决定，答复后又准确复述了新规则。只看最后一句会判对，查看[第一个有后果的动作](../distinctions.zh-CN.md#等到了回答也可能已经替人做了决定)才看得出问题。反过来，如果普通助手也能随答复真正改向，就应保留这个强对照。

## 记录决定，也记录什么会让它失效

旧方法比较 §2 关心怎样把研究过程留给后来者。眼下更难的问题是：**当初留下的线索非常容易找到，但已经不值得再照做，谁来发现？**

| 出处 | 读到的做法与局限 |
|---|---|
| [Research Ledger Lite](https://t46.github.io/blogs/research_ledger_lite.html)，AI 撰写、Shiro Takagi 编辑，§§1–3 | 把主张、证据、实验、决定、失败、信念变化和产物分开。能保留反证推翻过什么；不能靠记录的完整程度证明人仍明白方向。 |
| van Kampen 等，[ENCORE](https://pmc.ncbi.nlm.nih.gov/articles/PMC11405857/)，2024，Results → Evolution and evaluation | 研究组推广统一目录并回看使用情况。第二次评估发现不少项目采用了目录，文档却仍有缺失，维护成本和详略不清是困难。目录存在不是实际使用的证据。 |
| Chen 等，[GitHub is an effective platform for collaborative and reproducible laboratory research](https://pmc.ncbi.nlm.nih.gov/articles/PMC11844616/)，2025-02-10 预印本 v2，Use issues to organize and collaborate | 用一条议题组织一次实验，保留过程与结论。这是协作实践，不要求单人研究另建一套追踪系统，更不要求公开原始记录。 |
| qzSOS，[ResearchMemoryKit](https://github.com/qzSOS/ResearchMemoryKit)，README；[决定模板](https://github.com/qzSOS/ResearchMemoryKit/blob/5247a9d8/templates/minimal/DECISIONS.md)，`5247a9d8` | 把当前状态与决定分开，模板已有理由、备选、重议条件、来源。旧表只列名称，这里补的是可查版本。写下重议条件已有先例，何时真的发现条件成立仍要检验。 |

本项目只保留[已经选了什么、为什么](../Decision.md)、[这一轮怎么做、做到哪里](../plans/2026-12-25-ignorability.md)和[依据能支持到哪一步](README.md)。旧档案曾经很完整，维护者仍说不清项目在做什么，见[问题的原始表述](../theory.zh-CN.md#1-问题)。因此，能复原一份历史记录不是研究终点。

## 只有一个维护者，能比较什么

旧方法比较 §3 提到的单人交替实验，是让同一人在不同时间经历不同条件。它适合回答某项能开关的帮助，在场时是否有用。**学过的区别不能像开关一样关掉。** 先学会看合同的人，即使下一轮拿掉提示，仍可能记得刚刚练过的答案。

| 出处与定位 | 可用之处 | 迁移边界 |
|---|---|---|
| Taylor 等，[QuantifyMe](https://pmc.ncbi.nlm.nih.gov/articles/PMC5948910/)，Sensors 18(4):1097，2018，§4.1；[出版入口](https://www.mdpi.com/1424-8220/18/4/1097)未读通 | 论文先讨论基线与干预的交替，实际采用一个基线期和三个干预期，每期 4–7 天，比较不同强度。 | 健康行为研究的周期不是软件研究所需的样本量。不能把介绍过的设计当作实际执行的设计。 |
| Zenner、Böttinger、Konigorski，[StudyMe](https://doi.org/10.1186/s13063-022-06893-7)，Trials 23:1045，2022，[正文 Flexible scheduling、图 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793632/) | 默认按基线、干预、基线、干预交替，每期七天，可以改动。 | 默认排程不保证学习、熟悉项目或工作负荷的影响已消失。 |
| Miura Meng，[nof1kit](https://haomeng797-ship-it.github.io/nof1kit/)，0.1.0.9000，`design_schedule` 与 `sim_power` 示例 | 预定随机种子和同一条件连续出现的上限，模拟相邻日期相互影响时能否看出差别。 | 模拟用的相关程度须说明，不能拿例子里的参数当本项目的实测值。 |
| 鲁汶大学研究组，[SCRT-R](https://ppw.kuleuven.be/mesrg/software-and-apps/scrt-r)，页面更新 2017-08-02；CRAN，[scan](https://cran.r-project.org/web/packages/scan/refman/scan.html)，0.68.1，Description | 前者介绍单人数据的非参数分析，后者列有分阶段、多基线分析和随机化检验。 | 仅核对工具说明。若条件从未随机分配，事后换用检验函数不会使它成为随机实验。 |
| Swan、Pustejovsky、Grekov，[SingleCaseES](https://cran.r-project.org/web/packages/SingleCaseES/vignettes/Using-SingleCaseES.html)，2026-04-02，Individual effect size functions | 列出同一个案中两期数据重叠程度等差异指标。 | 描述差异大小，不识别差异究竟来自帮助、练习还是题目变容易。 |

[项目自己的单人模拟](project.md#旧自测还能用到哪里)给了反例：即使假定干预没有效果，连续几次相似的结果也会让简单前后比较频繁误报。换成随机交替配对，特定条件下误报变少。那不是人类试验，也没有据此确定本项目需要多少次观测。

因此，问“当场能不能纠偏”要看可改向的机会和实际动作；问“离开助手还会不会判断”要换未练过的情形，让各组使用共同实现、同等人时，同时记录错误放行和错误叫停。旧的[交付实验及失败标准](../theory.zh-CN.md#6-什么结果算失败)回答另一件事，不用这些方法追改。

## 自动寻找好规则，不能自动决定什么值得保留

旧方法比较 §§4–5 里的优化器可以提议新办法。若拿“用户少拒绝了几次”作唯一目标，连不再给人机会拒绝也可能看起来是改进。首先要保留[干预机会这个分母](harness.md#一次允许执行同时放走了什么)。

| 原文与位置 | 找候选的方法 | 不替我们作的决定 |
|---|---|---|
| Lee 等，[Meta-Harness](harness.md#可以改进自己能否证明改进还在)，2026，原文与反面结果同列 | 根据过去的候选实现、成绩、过程提议新实现。 | 更多尝试和记住旧题也能提高分数。须与同预算的简单办法比较，再换题。 |
| [GEPA 说明](https://github.com/gepa-ai/gepa)，README 开篇；[DSPy 的 GEPA 文档](https://dspy.ai/current/diving-deeper/gepa-in-depth/)，第 4 点、The reflective loop | 看具体失败，提出指令修订；在不同例子上各有所长的候选可以暂时并存。 | 用于反复选候选的验证题已经参与了选择，不再当最后的新题。 |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)，README 的 Results 与示例 | 让程序候选随评价结果迭代。 | 示例追求可量的程序表现。没有可辩护的人的判断标准，搜索只会更擅长追逐代理指标。 |
| Fernando 等，[Promptbreeder](https://arxiv.org/abs/2309.16797)，2023-09-28，摘要；Yang 等，[Large Language Models as Optimizers（OPRO）](https://arxiv.org/abs/2309.03409)，2023-09-07，摘要 | 前者连产生提示变体的指令也一起改；后者把旧解与分数放进下一次提议。旧表将二者并列，不表示是同一算法。 | 目标函数仍来自实验者，自动生成许多解不能找回被目标遗漏的要求。 |
| OpenTelemetry，[GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai)，README 与 Schema URL；HAL 的成本记录见上 | 统一表示一次调用、事件和指标，说明采用哪版约定。 | 标准字段不含“人这时还来得及改变什么”的答案。可追踪不等于应该保存或公开原始对话。 |

## 旧文献账本的十七条判断

下面的“支持／概念”和“高／中”是 `v0-archive` 中 `status` 与 `confidence` 的原值译写，**不是今天的结论**。同一篇文章可以产生多条判断。除标出页节或另有说明，核对范围为对应作者摘要，日期按所链版本题录。相同出处的证据和反例放在同一处。

| 旧条目与当时评级 | 一手出处 | 重新核对后能说到哪里 |
|---|---|---|
| LIT-001 · 支持／高 | Macedo，[What makes a harness a harness](https://arxiv.org/abs/2606.10106)，2026-06-08，[v1 §4](https://arxiv.org/html/2606.10106#S4) | 作者提议用运行时循环、可改变环境的工具、上下文管理和独立于模型的控制来划界。是定义提案，不是四项各自能提高成绩的实验。 |
| LIT-002、LIT-011、LIT-012 · 均为概念／中 | Gu，[From Model Scaling to System Scaling](https://arxiv.org/abs/2605.26112)，2026-05-25，[v1 §§3、4.2、5.2 表 4](https://arxiv.org/html/2605.26112#S4.SS2) | 分别是组件如何配合、为何看多次使用的过程、为什么旧记忆检索成功仍要对照现状。最后一项针对代理取回的内容，不能直接当成人会误用旧判断的证据。 |
| LIT-003 · 支持／高 | Yang 等，2024，[SWE-agent 与简化对照](harness.md#让模型自己决定的反例)，旧调研 R08 | 给代理换操作方式有可能改变结果；没比较人对产物的理解。 |
| LIT-004、LIT-005 · 均为支持／中 | METR，[Measuring the impact of post-training enhancements](https://metr.org/blog/2024-03-15-measuring-post-impact-enhancements/)，2024-03-15，开篇、§§3–4 | 在该组 GPT-4 时代的任务上，额外改进合计增加 8 个百分点，未达显著；同一模型配所试的 ReAct、AutoGPT 反而差于简单版本。不能归因于单个组件，更不能按常数外推。 |
| LIT-006 · 支持／中 | Xia 等，[Agentless](https://arxiv.org/abs/2407.01489)，2024-07-01 | 先定位、再修复、再验补丁的固定流程，在当时的 SWE-bench Lite 比较中可胜过复杂代理。不是所有开放任务都适合预排步骤。 |
| LIT-007 · 支持／中 | Raj 等，[Model or Harness?](https://arxiv.org/abs/2607.28802)，2026-07-30，[v1 开篇的工具错误对例](https://arxiv.org/pdf/2607.28802) | 工具没把错误送达与模型收到后忽略，表象相同，修复位置不同。作者以交互双方和责任方描述 41 类失败，从结局回溯最早未恢复的失败。缺失的观察不能靠末尾结果补全。 |
| LIT-008 · 支持／高 | Cemri 等，[Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657)，2025-03-17 | 从标注轨迹归纳系统设计、代理间偏离、任务核验三类共 14 种失败。分类描述现象，不证明多加一条提示能解决。 |
| LIT-009 · 支持／中 | Pan 等，[Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723)，2026-03-26 | 共用运行程序解释可编辑文字，落实交接、检查和产物要求。普通说明文件不具备同样的执行保证。 |
| LIT-010 · 概念／高 | Ren 等，[Self-Improvements in Modern Agentic Systems](https://arxiv.org/abs/2607.13104)，2026-07-14 | 综述按什么被更新、什么信号驱动更新来分类。更新了提示、工具或记忆不等于改善，更不表示人学会了。 |
| LIT-013 · 概念／高 | Gertler、Novelli、Floridi，[Towards Portable Specification of the Agent Harness](https://arxiv.org/abs/2610.40917)，2026-10-29 | 建议记录实际生效的模型与运行配置，连同一次运行中的变化。能重建配置，不等于能重建人的判断。 |
| LIT-014 · 支持／高 | Liu 等，[预印本](https://arxiv.org/abs/2307.03172)，2023-07-06；[Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)，TACL 12，2024，pp.157–173，摘要 | 旧表写 2024，却链接预印本。多文档问答和键值检索中，信息位置会影响模型表现。不是人类记忆曲线。 |
| LIT-015 · 支持／中 | Khattab 等，[DSPy](https://arxiv.org/abs/2310.03714)，2023-10-05 | 以给定指标编译和优化多步模型程序。留出独立题目是本项目对比较的要求，不能把优化目标本身当验证结果。 |
| LIT-016 · 支持／高 | Horvitz，[Principles of Mixed-Initiative User Interfaces](https://doi.org/10.1145/302979.303030)，CHI 1999，见[历史材料](history.md)与旧调研 H16 | 混合主动权的设计原则早于今天的模型。具体由谁批准、停几次、是否写入版本库都是项目选择，不是论文证明的最优制度。 |
| LIT-017 · 支持／高 | Lee 等，2026，[Meta-Harness 与对照结果](harness.md#可以改进自己能否证明改进还在)，旧调研 R01、R23–R25 | 旧条目把能查看丰富历史写成必要条件。展示这种做法有效，不等于排除了更小的记录也能奏效，更不能据此要求公开原始轨迹。 |

## 文章的写法从哪里来

Anthropic 的 [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)（2026-11-06）是**写作参照**。从 Memory notes 到 Steering Claude to write memory，再到 Dreaming can correct memory，可以看见作者怎样从一个实际困难展开，追踪不同处理办法各自留下的问题。这里借的是组织长文的方法。论文研究的对象仍是人在项目持续变化时能否独立判断，不从该文移用机制、数据或人的效果结论。
