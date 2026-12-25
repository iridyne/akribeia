# 项目变了，哪些东西仍然成立？

[资料库](README.md) · [同一份交付的反例](project.md#同一份交付换个问题就不够了) · [人的表现](people.md) · [谁能改判断规则](choice.md)

“还在”至少有四种意思：记录还在，能算出答案，能按原办法操作，原来的判断仍然可靠。譬如保存了一份旧合同，并不能说明它今天仍然适用；反过来，一张单的新费率变了，也未必要求人多查一项。

## 同样的摘要能否给出答案

**信息足够，和能按手上的方法算出来。** Nash、Segoufin、Vianu，[Views and Queries: Determinacy and Rewriting](https://www.di.ens.fr/~segoufin/Papers/Mypapers/views.pdf)，查阅稿 §§1–2。若两份输入给出同一组可见结果，它们是否也必然给出同一查询答案？这是信息够不够的问题。能否用指定语言、只看这些结果写出查询，是另一个问题。前者成立不保证后者，更不保证人知道怎样写。另一个 [ICDT 2007 入口](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/NSV-icdt07.pdf)未能提取正文，不拿它补章节或结论。

[去重计数的说明](https://learn.microsoft.com/en-us/dax/distinctcount-function-dax#understanding-distinct-count-totals)，Microsoft Learn，2026-01-22，给出分组总数不可简单相加的例子。它能帮助读懂[五项摘要](../next-move.zh-CN.md#五个数能保住一整类改法)，不是本地数据的来源。若只要两类的总文件数，保留交集数即可；若要排除含另一类的整份文件，同样的摘要可以给出不同答案。

**能否删掉一列。** Pawlak、Skowron，[Rudiments of rough sets](https://bcpw.bg.pw.edu.pl/Content/1968/Rudiments.pdf)，Information Sciences 177，2007，§3.5 式 (12)。在决策表中，能找出保持对决定属性依赖度的极小条件属性集。“极小”指再删会破坏这个性质，不是说只存在一种最短列表。保住现有表的依赖度，不保证后来加入的新情形也可不看那一列。

[Akribeia 的问题](../distinctions.zh-CN.md#一条判断依据什么时候够用)还允许同一情形有多个合格决定。两种情形各自允许的结果不同，仍可能有共同可选的结果。只有当每种情形都要求唯一答案时，才可以简单问“相同的可见信息是否给出相同答案”。这里借用的是构造可区分反例的办法，不声称上述文献证明了本项目的判据。

## 没查到和确定没有

| 原文与位置 | 原问题 | 对撤回检查的启发与限制 |
|---|---|---|
| Razniewski、Nutt，[Completeness of Queries over Incomplete Databases](https://www.vldb.org/pvldb/vol4/p749-razniewski.pdf)，PVLDB 4，2011，检索 *Query Completeness* 与例 2 | 在现有数据库与理想数据库上，**指定查询的答案相等**。可由部分表的完整性信息推断查询是否完整 | 只需证明这个问题的答案不受缺项影响，不要求项目的每条记录都齐全。一次查无结果本身不是这种证明 |
| Nutt、Razniewski，[Completeness of Queries over SQL Databases](https://www.inf.unibz.it/~nutt/Publications/12-cikm.pdf)，CIKM 2012，摘要及引言 | 可能缺整条记录，也可能有记录但字段为空。空值的含义会影响推断 | “没找到合同”“找到了合同但续期信息未知”“适用承诺确已终止”不能合成一个否定值。数据库形式化不替人认定合同效力 |
| [VLDB 1996 论文入口](https://www.vldb.org/conf/1996/P402.PDF)，待核 | 探测返回 403，另一次读取未提取正文 | 仅作回溯入口，不据此归属术语或优先权 |

落到[计划中的虚构例子](../plans/2026-12-25-ignorability.md#共同案例)，查询对象是“在这个时点，本批次里还有哪些单据受固定价约束”。有一张仍受约束就能反驳“全都不需要查”。要从空结果走到“本批可免逐张核查”，还得说明现有材料为何不会漏掉适用义务。谁维护这份范围证据、什么时候过期，是业务和交互问题，不由查询理论给出答案。

## 改得动，谁来改

| 原文与位置 | 哪一步已经做过 | 不能借用的结论 |
|---|---|---|
| Bengtsson 等，[Analyzing Software Architectures for Modifiability](https://www.cs.vu.nl/~hans/publications/y2000/hk-11.pdf)，查阅稿 §§3.1、7.2；[Architecture-level modifiability analysis](https://www.cs.vu.nl/~hans/publications/y2004/alma.pdf)，JSS 69，2004，§§7.3–7.5 | 用同一组未来变更情形比较候选架构，按支持程度、影响或成本选择。和[Parnas](history.md#让机器换一种做法)一样，要求回头看设计决定 | 影响分析可以不真的动手，更没检验原维护者能否照原办法修改。用未来选今天不是新想法 |
| [A Case for Backward Compatibility for Human-AI Teams](https://arxiv.org/pdf/1906.01148)，v1，2019-06-04，Locally-Compatible Update、Compatibility Score | 关注模型更新是否在原本正确的地方引入新错 | 任务要求改变后，正确结果本身可以改变。保护旧结果不等于保护判断所需的依据 |
| Zhu 等，[Needle in the Repo](https://www.cs.ucr.edu/~qzhang/nitr-ase26.pdf)，ASE 2026，§6.2，DOI 10.1145/3832783.3834401 | 21 个小型 C++ 仓库的 483 个结果中，64 个通过功能测试却未通过隐藏的结构检查 | 手写探针测复用、位置等结构要求，不是人的理解失败率 |
| Borg 等，[Echoes of AI](https://arxiv.org/abs/2507.00788v3)，v3，第二阶段；[期刊版](https://link.springer.com/article/10.1007/s10664-026-10889-1)，Empirical Software Engineering 31:161，2026，另核[出版摘要](https://api.crossref.org/works/10.1007/s10664-026-10889-1) | 期刊摘要所列 151 人是两阶段合计。第二阶段由另一批开发者不用 AI 扩展实现，未检出完成时间或代码质量的显著差异 | 换了接手的人。未检出差异不等于证明等效。第一阶段的用时差异是观察结果 |
| Pan 等，[SWE-Maintain](https://arxiv.org/abs/2610.14768v1)，v1，2026-10-10，§§2.2、6；Patel 等，[Is Agent Code Less Maintainable Than Human Code?](https://arxiv.org/pdf/2606.21804v1)，v1，2026-06-19，摘要 | 两者都比较不同前序修改怎样影响下游代理。后者的 CodeThread 在四种代理、四套基准上比较沿代理代码和人写的代码继续解题 | 接手者是代理。后者报告的最高降幅 13.1% 不是平均值，更不是人的损失 |
| Wang 等，[MaintainCoder / MaintainBench](https://arxiv.org/html/2503.24260v3)，v3，§§3.1–3.2 及两阶段实验；[Architecture-Aware Multi-Design Generation](https://arxiv.org/html/2603.01814v1)，v1，§3.4.2 | 固定生成器试后续需求；或结合新功能、回归和结构影响筛选补丁 | 机器能继续改，不等于委托者原来的改法还在 |
| [Foresight](https://github.com/tombrewsviews/foresight-skill) 的[技能 1.0.0](https://github.com/tombrewsviews/foresight-skill/blob/main/SKILL.md)；[CodeQualityBench](https://github.com/ariel-frischer/codequalitybench) 的[设计指令](https://github.com/ariel-frischer/codequalitybench/blob/main/benchmarks/instruction-sets/design-for-change.md)；[VulcanBench 维护评判 v3](https://github.com/morganlinton/VulcanBench/blob/main/docs/judging/code-quality-maintenance-v3.md) | 查阅日的公开文件分别要求实现后向前看、一般性地设计可扩展代码、自动评判后续修改 | 前两项没有在这些文件中要求重放某人的原操作，第三项无需真人参加。未运行这三个项目 |

## 从实现差异到行为证据

- **约定变化。** Yi 等，[Software Change Contracts](https://www.jooyongyi.com/papers/TOSEM15.pdf)，TOSEM 2015，18:3，讨论结构及行为应怎样改变。Wu 等，[SpecPath](https://arxiv.org/abs/2608.09799v1)，v1，2026-08-10，摘要，关注需求历史。Ribeiro 等，[CheckList](https://aclanthology.org/2020.acl-main.442.pdf)，ACL 2020，§2.2，区分扰动下保持不变和按方向改变。能借来要求“一件该变，一件不该变”；没明说要变，不代表禁止变。
- **合并后还保得住吗？** Sousa 等，[SafeMerge](https://arxiv.org/html/1802.06551)，v1，2018-02-19，定义 4.4、§7.1，给出合并保留双方行为变化的条件。Da Silva 等，[Detecting Semantic Conflicts via Automated Behavior Change Detection](https://www.cse.chalmers.se/~bergert/paper/2020-icsme-testconflicts.pdf)，ICSME 2020，图 2；[Detecting semantic conflicts with unit tests](https://pauloborba.cin.ufpe.br/publication/2024detecting_semantic_conflicts_with_unit_tests/2024-Leuson-Detecting-Semantic-Conflicts-with-Unit-Tests.pdf)，JSS，DOI 10.1016/j.jss.2024.112070，摘要。合并成功不等于保留了改动的效果。前者依赖程序分析假设，后两篇的测试只能部分描述变化，不能确定人的真实意图。
- **让差异暴露出来。** [Mutation Testing in Evolving Systems](https://arxiv.org/pdf/2112.14566)，v1，2021-12-29，摘要，研究哪些人为引入的程序变异与本次修改有关。[DiffWitness](https://github.com/tuzhechen2005/DiffWitness)，Apache-2.0，提交 `62c9b6df` 的[样例搜索](https://raw.githubusercontent.com/tuzhechen2005/DiffWitness/62c9b6dfa9b38a6fef78ae036d7f5dbb82ebef68/src/core/witness.ts)、[结果比较](https://raw.githubusercontent.com/tuzhechen2005/DiffWitness/62c9b6dfa9b38a6fef78ae036d7f5dbb82ebef68/src/core/compare.ts)、[命令行](https://raw.githubusercontent.com/tuzhechen2005/DiffWitness/62c9b6dfa9b38a6fef78ae036d7f5dbb82ebef68/src/cli.ts)展示两版运行同一输入、缩小样例、标记是否有意。[发行页](https://github.com/tuzhechen2005/DiffWitness/releases)查阅时无正式条目。只据源码，不作运行背书。同步纯函数的差异不能代替外部状态、授权或意图判断。

最便宜的对手是[普通回归测试](../next-move.zh-CN.md#这和写一个回归测试差在哪里)。它若已经覆盖本人用的入口、操作和预期结果，就可以直接复用。要多做研究，必须指出还有哪项区别不是这个测试能决定的。

## 让旧操作和新表示共存

| 材料 | 已经有的做法 | 仍缺的证据 |
|---|---|---|
| Freese，[Refactoring-aware version control](https://api.crossref.org/works/10.1145/1134285.1134461)，ICSE 2006，pp.953–956；Dig 等，[COPE](https://doi.org/10.1145/2889160.2889208)，ICSE Companion 2016，pp.773–776，[作者存本](https://mir.cs.illinois.edu/marinov/publications/DigETAL16COPEVision.pdf) §§2、2.2 第 4 项 | COPE 提议让人编写、修改、重放程序变换，并把变换本身作为存取单位，而非只存文本编辑 | 这是研究愿景。能重放一串操作，不等于知道哪些操作仍应保留。Freese 的[全文入口](https://www.irisa.fr/lande/lande/icse-proceedings/icse/p953.pdf)未读通，仅核题录，不作沿革推断 |
| van der Storm，[Semantic Deltas for Live DSL Environments](https://liveprogramming.github.io/2013/papers/semanticliveness.pdf)，2013，摘要；[Bidirectional Evaluation with Direct Manipulation](https://arxiv.org/html/1809.04209v2)，OOPSLA 2018，v2，摘要 | 用应用领域的含义表达变化；从人直接修改过的输出反推程序改法 | 改得出一个版本，不等于恢复了本人希望保住的全部操作 |
| Litt、van Hardenberg、Henry，[Project Cambria](https://www.inkandswitch.com/cambria/)，2020-10，开篇；[项目说明](https://github.com/inkandswitch/cambria-project)，README 开头；Edwards 等，[Schema Evolution in Interactive Programming Systems](https://arxiv.org/pdf/2412.06269)，稿内标 2024-10-15 发布，摘要 | 前者在不同数据结构间按需翻译，允许把对新表示的编辑反向传播；后者把既有数据与代码如何随结构一起变化放回交互过程 | 项目说明标明不宜用于生产。数据能互读不保证判断还相同。把新的业务义务翻译成旧字段，也可能恰好丢掉关键区别 |
| Petricek、Edwards，[Denicek](https://tomasp.net/academic/papers/denicek/uist-2025.pdf)，UIST 2025，摘要、图 1；Ink & Switch，[Malleable software](https://www.inkandswitch.com/essay/malleable-software/)，2025-06 | 将文档及公式的演化表示成可操作的编辑历史；让人在使用过程中继续改造工具 | 一个是编程基础设施，一个是研究议程，不是人保持自主性的效果证据 |
| [CoRenameAgent](https://arxiv.org/abs/2601.00482v2)，v2，摘要；[NaturalEdit](https://arxiv.org/abs/2510.04494v3)，v3，图 3、§7；[EvoGraph](https://arxiv.org/abs/2604.18883v1)，v1，§§5.1.1、7.3 | 分别把重命名传播到相关标识符、在自然语言表示上改动、通过图和检查点处理开发历史 | 有代理时能翻译或扩散一次操作，不能推出关闭代理后人还能掌握相同关系 |

这里的工程问题是怎样避免丢掉一种动作。至于**究竟要不要保留它**，要看当事人的目的和新要求，不能仅由旧程序的行为决定。
