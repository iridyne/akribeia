# 人说“不想分这两类”，机器会改掉哪种做法？

[资料库](README.md) · [信息够不够](change.md) · [怎么测人](people.md) · [项目里的失败](project.md#等到回答还可能已经选了边)

如果系统只让人看见一条差异，和让人用这条差异排除一种方案，看起来可能一样。要分辨两者，得看人的答复**还能淘汰什么**。以下按这个问题比较，不能把几篇论文分别没有回答的问题，合起来当作首创证明。

## 先改计划，还是先改人的预期

| 先例与定位 | 已经做到或提出什么 | 本项目仍需回答的窄问题 |
|---|---|---|
| Sreedharan 等，[Hierarchical Expertise Level Modeling for User Specific Contrastive Explanations](https://ijcai.org/proceedings/2018/0671.pdf)，IJCAI 2018，摘要、§1，简称 HELM | 把人理解的内容表示为一种抽象，搜索补充哪些事实，能解释为什么不采用另一个计划 | 人若不愿以后每次都查这些事实，能否反过来要求换掉实现？ |
| Chakraborti、Sreedharan、Kambhampati，[2017 年预印本](https://arxiv.org/abs/1708.00543)，摘要；[Balancing Explicability and Explanations in Human-Aware Planning](https://ijcai.org/proceedings/2019/185)，IJCAI 2019，§1、图 1，方法名 MEGA | 规划时已经可以在改变行动以贴合人的预期、通过解释改变人的预期之间权衡 | 改行动并非新意。人能否明确拒绝新增判断负担？原来不得不加的检查由谁举证撤回？ |
| Valmeekam 等，[RADAR-X](https://arxiv.org/html/2011.09644v2)，v2，首次发布 2020-11-19，Results and Analysis | 人可以先提另一套计划，系统给出对比解释和修订建议 | 35 名学生、简单物流任务。接受修订不是独立判断下一次变化 |
| Moorman 等，[Bi-Directional Mental Model Reconciliation](https://arxiv.org/html/2503.07547)，v1，2025-03-10，Approach、Proposed Evaluation | 用半结构化对话让机器人和人双方修正对彼此的理解 | 这是提案，不能把计划中的真人实验写成结果。先核实是谁弄错了，尤其是代理把人的实际操作想错的时候 |

再往前，[Bainbridge 1983 年的例子](history.md#让机器换一种做法)已经要求机器选择便于人监督的方法。以上材料足以否决“机器迁就人”这一宽泛首创说法。

## 给一个例子，还是改变一类情况

| 材料 | 人能改变什么 | 容易高估的地方 |
|---|---|---|
| [FlashProg](https://people.csail.mit.edu/rishabh/papers/uist15-flashprog.pdf)，UIST 2015，摘要、Conversational Clarification；Lahiri 等，[TiCoder](https://arxiv.org/pdf/2208.05950)，v2，2023-10-04，算法 1、Interaction simulation | 让候选程序在一个新输入上给出不同输出；用人对测试的判断排除候选实现 | 样例消歧已有先例。TiCoder 该稿的自动评估用参考实现模拟用户，不是人的迁移成绩 |
| Mu 等，[ClarifyGPT 预印本](https://arxiv.org/pdf/2310.10996)，v1，2023-10-17，§§3.2–3.3；[期刊版](https://dl.acm.org/doi/10.1145/3660810)，2024，pp.2332–2354，另核[出版摘要](https://api.crossref.org/works/10.1145/3660810) | 在生成的输入上比较候选程序，以行为不一致为澄清信号，再根据回答改写要求 | 论文区分真人答复与模拟答复，评的是代码生成。候选有分歧不证明要求本身有冲突，更不证明人必须多查一项 |
| Mitsui，[Pinning Decisions Before Failure](https://arxiv.org/pdf/2610.03237)，2026-10，§§3、5、6，尤其第 16–17 页 | 为歧义造两个临时实现，实际跑出分歧输入，保存并复验所选解释 | 不保证只隔离一个因素。没有在两个模型上都达到预设胜出标准，事后补足作用范围的文字规则在所测条件下追平。必须和写清范围的普通文字比 |
| Daly 等，[User Driven Model Adjustment via Boolean Rule Explanations](https://arxiv.org/abs/2203.15071)，2022-03-28，摘要 | 人通过附加规则改变模型怎样划分情况 | 模型按人的规则改了，不说明人以后还能独立判断 |
| Balcan、Blum，[Clustering with Interactive Feedback](https://www.cs.cmu.edu/%7Eavrim/Papers/split-merge.pdf)，查阅稿 §§1–2；Coden 等，[A Method to Accelerate Human in the Loop Clustering](https://marinadanilevsky.com/wp-content/uploads/2017/05/grouper.pdf)，查阅稿 §§3–3.1 | 前者允许要求拆开或合并组，后者的 Grouper 还能直接调分组、锁定部分结果，只重算其余部分 | 能调整眼前对象的分类，不等于该分类会约束今后的实现，更不说明何时允许合并回来 |
| [Case Law Grounding](https://arxiv.org/pdf/2310.07019)，v4，2025-06-20，图 2、引言；[ARIEL](https://www.petsymposium.org/popets/2026/popets-2026-0087.pdf)，PoPETs 2026(3)，第 378 页摘要 | 分别在内容判断中选用先例，或从数据披露的既往决定推断新决定 | 旧决定可以是参考，不是自动续期的同意。相同答案背后也可能是[不同理由](people.md#保留选择权和选择得好是两回事) |

这里有两个方向相反的操作：选一条规则来适应系统，或排除会迫使人学这条规则的系统。只给出一对不同输出，尚且分不出是程序写错了，还是要求真的变了。关于手填单和导入单，见[同一组案例如何拆穿两个都曾说得通的理由](../distinctions.zh-CN.md#拿掉一个碰巧正确的理由)。

## 让选择发生在还有用的时候

- **把并行选择摆到眼前。** Edwards、Mynatt，[Timewarp](https://chi1997.chistatic.hosting.acm.org/proceedings/paper/wke.html)，CHI 1997，摘要，展示人各自工作、再合并时可见且可编辑的时间与分歧状态。[Juxtapose](https://hci.stanford.edu/publications/2008/juxtapose/juxtapose-uist2008.pdf)，UIST 2008，摘要，支持多版本联动编辑，18 人研究涉及探索替代方案的速度。Zamfirescu-Pereira 等，[Beyond Code Generation](https://ucla-cdl.org/assets/files/zamfirescu2025pail.pdf)，CHI 2025，摘要、§1，让开发者同时探索问题表述与候选程序。它们使比较成为可行对照，未由此证明原维护者日后还能接手。
- **让问题暂时不定。** [Ambiguity as Interface](https://arxiv.org/abs/2612.33296v1)，v1，2026-12-20，摘要，主张让创作者表达哪些选择暂定或尚未决定。[From Control to Foresight](https://arxiv.org/html/2603.11677)，v1，2026-03-12，摘要，提出用模拟预看后续后果。保留未决和展示可能后果都有先例。模拟不代表实际后果，暂未决定也不授权代理先选一边。
- **直接修改中间结果。** [OmniScribble](https://arxiv.org/html/2611.04284)，2026 年预印稿，摘要、图 1，把对象拆分与运动规划变成可以接受、修复或重新生成的中间决定。八人的创作任务与持续维护不同；不能因中间产物可编辑就推断人学会了新的判断方法。
- **明确目标与保留项。** Yang 等，[Task-State Governance](https://arxiv.org/html/2610.20100)，v1，2026-10-14，摘要、图 1、§1（[PDF](https://arxiv.org/pdf/2610.20100)），把目标、必须保持的事实、实际观察放在同一可编辑任务中，另取新观察验证结果，区分可逆、可补偿和不可逆。已不只是让人看流程。要额外证明的，是人在多个版本后仍能据原有区别独立判断，不是再做一份目标清单。

## 在代理工作中改向

| 原文或版本 | 可观察到的操作 | 证据止于哪里 |
|---|---|---|
| Felder 等，[Waypoint](https://arxiv.org/pdf/2611.36197)，v1，2026-11-26，§§4.1、4.3、7.3 | 点出假设、直接反对、编辑计划、决定是否授权 | 更愿意授权，理解测验未见显著差异。授权是一项有范围的许可 |
| Yan 等，[VibeTrace](https://arxiv.org/pdf/2611.04466)，v1，2026-11-03，图 9、§§6.1–7 | 在执行轨迹中定位分歧，保留有用的前段，从指定步骤分叉，把纠正提炼为技能 | 轨迹界面的人体研究、算法评价与专家访谈不能混成一个结果。分叉不证明关闭代理后的迁移 |
| Zhang 等，[MemoSync](https://arxiv.org/html/2611.24165)，v1，2026-11-18，§8.5；[项目](https://github.com/SLEEPYBQ/MemoSync) MIT，[服务端源码](https://raw.githubusercontent.com/SLEEPYBQ/MemoSync/a331c46026e5767482547d18c422eaeeed784c65/src/server/agent.ts)，`a331c460`，2026-12-22 | 查看代理用了什么记忆、共同管理记忆 | 与代理记忆对齐，不等于无辅助接管。代码只核到具体提交 |
| Vaithilingam 等，[Semantic Commit](https://arxiv.org/html/2504.09283)，v1，2025-04-12，讨论中检索 *adjustable autonomy* | 人能在整体委托与局部修订之间调节，修改代理记忆中的意图说明 | 参与者如何选择编辑方式，不能代替日后独立使用规则的证据 |
| [Governable Consensus Layer](https://arxiv.org/pdf/2604.17883)，v2，2026-10-13，§§3.1、9；Doll、Si，[Making Hidden Misalignment Observable](https://ceur-ws.org/Vol-4266/paper04.pdf)，IUI Workshops 2026，摘要 | 前者记录候选解释、出处和选择者；后者讨论对话看似连贯，双方理解却在分离的情形 | 前者是立场论文，10 人校准试验接近满分；后者属方案。发现不同解释不等于知道谁错了 |
| [ContextBranch](https://arxiv.org/pdf/2512.13914)，v1，2025-12-15，§§4.3、6.3.2；Conklin、North，[Human-AI Chain-of-Thought](https://arxiv.org/pdf/2611.40014)，2026-11-29 | 保存、分支、切换与选择性注入上下文；区分历史、认可的内容、预览和实际生效 | 前者含人为污染情形及模型给模型打分，后者提供研究设计。不能把预览或依赖关系当成下游实际变化 |

## 哪些提醒值得重查

[配置事实比对](https://github.com/Marc-Dvci/Mental-Model-Drift)的 *What it does*、*The Assumption Firewall* 与 [plum](https://github.com/k3-mt/plum) 的 *What each command actually gives you*、*Two panes* 是项目自述，分别涉及事实变化、按真实调用和符号版本出题，未复现。[Rasoi](https://arxiv.org/html/2611.16293)，v1，摘要、引言，展示跨层结构差异。[Loom 的文档](https://loom.clickhouse.com/docs/architecture/provenance-and-conflicts)把上游变化 `upstream_changes` 和核对后依然成立 `still_holds` 分开。它们能帮助找位置；单看文件变了，推不出业务判断要变。

[Vercel 的决策记录指令](https://raw.githubusercontent.com/vercel/ai/08cdf6ae/skills/adr-skill/SKILL.md)（[代码页](https://github.com/vercel/ai/blob/08cdf6ae/skills/adr-skill/SKILL.md)，`08cdf6ae`，追问与采纳后第 5 步）和[另一份架构决策指令](https://github.com/robsonkades/agent-skills/blob/9ecadfd357387c857b7a4760a8c90d11f0775090/skills/architecture-decision-making/SKILL.md)（`9ecadfd3`，第 6 步）已经支持写下何时重看。**到点重看不代表条件已经消失。** 撤销一项检查还缺[适用范围的证据](change.md#没查到和确定没有)。

### 旧前提由谁撤掉

设想旧规则规定一批最多 50 行，后来改成 40 行。**数字改了，当初限制行数的原因也消失了吗？** 下面三种做法分别保留目标、猜测和仍待确认的前提。

- [Drift](https://github.com/sebhaan/drift) 的[设计说明](https://raw.githubusercontent.com/sebhaan/drift/98a2c1eed9aace1c449c9ce7fffaf553151e1fce/README.md)（`98a2c1ee`，2026-02-11，Core Ideas）以目标为主，改动挂在目标下。[dx](https://github.com/dewitt/dx) 的[声明示例](https://raw.githubusercontent.com/dewitt/dx/1f3deb50744dcb51596bba664f7f0f8ba676f19d/README.md)（`1f3deb50`，2026-05-26，开头与 `dx diff`）把猜测单列为假设，展示假设升为必须保持的条件。两项只据项目说明。能找回当初的目的，还得判断当时的根据是否适用。
- [Kibi](https://github.com/looted/kibi) 的[说明](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/README.md)（`d217e766`，2026-12-25，Why Kibi）把业务取舍交给人，日常维护交给代理。上面的数字来自它的[替换测试，第 111–123 行](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/cli/tests/consumer/record-supersede-assumptions.test.ts)：旧要求即使已关闭，新要求仍须带着旧前提。它还会把旧测试用于新代码，[重放逻辑第 31–38 行](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/cli/src/operations/proof/replay-base.ts)明确结果只作报告。
- **这项前提也可以撤。** Kibi 的[写入逻辑，第 149–190 行](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/cli/src/operations/mutation/assumptions.ts)在新清单漏写旧前提时会补回，除非所引话语表示它不再成立。[文字判断，第 45–89 行](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/agent-core/src/assumption-text.ts)检查同一句中有终止措辞且与旧前提至少共享两个实词。[测试第 294–330 行](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/cli/tests/consumer/upsert-assumptions.test.ts)对照了无关事物消失和明确指向旧例外的两种说法。[展示测试](https://raw.githubusercontent.com/Looted/kibi/d217e766fbd16d50d4716c1bb205a723da71ab62/packages/agent-core/tests/assumption-text.test.ts)另查有限篇幅下先显示哪条条件。这里只读了代码和断言，未运行项目。

因此，“记住前提、换规则时继承、经人更正后撤掉”已有具体实现。**识别有人说例外已经消失，与找齐可能尚存的例外，是不同的证据。** 后续用[停止新签、旧协议缺页、整批核清](../plans/2026-12-25-ignorability.md#共同案例)来区分两者。若普通的前提记录配上核对清单就能主动找齐，并在恰当的范围内提议撤回，不需要专门交互。

## 真实使用里的相反风险

| 入口和证据等级 | 描述的困难 | 不能外推的部分 |
|---|---|---|
| [Cline 项目](https://github.com/cline/cline)，Apache-2.0，[恢复代码 `e613ce6b`](https://github.com/cline/cline/commit/e613ce6b1bdbd29ac3f1616e10581afa26805a26)；[发行入口](https://github.com/cline/cline/releases/latest)查阅时为 [v4.1.30](https://github.com/cline/cline/releases/tag/v4.1.30) | `restoreCheckpoint` 区分恢复会话与恢复工作区。要看哪些状态跟着回退 | 发行页与所核提交分别定位，不断言所有版本或客户端都如此 |
| Cline [#4255](https://github.com/cline/cline/issues/4255)，2025-06-16；[讨论 #13447](https://github.com/cline/cline/discussions/13447)，2026-08-21，用户报告 | 有人担心回退会带走夹在中间的手改，另有人要更细的回退单位 | 前者 2025-07-26 已关闭。两项均未复现，不作为当前缺陷 |
| [Claude Code #8224](https://github.com/anthropics/claude-code/issues/8224)，2025-09-26，用户报告 | 批准前在差异视图改了建议，批准后写入的却仍是原建议 | 2026-02-10 由机器人关闭，未复现。已动手的编辑被覆盖，与尚未行使的选项消失不同 |
| [Claude Code #107555](https://github.com/anthropics/claude-code/issues/107555)，2026-11-05，报告版本 2.1.318 | 一次纠正被扩大成长期规定 | 未复现，不能推断频率、当前版本行为或报告者的认知状态 |

因此要同时防两件事：代理忽略刚作出的修正，或把它扩大到本人从未授权的范围。若[普通说明加正反例](../distinctions.zh-CN.md#然后给简单办法同样的机会)就能同样可靠地约束执行、改向和撤回，优先用普通说明。
