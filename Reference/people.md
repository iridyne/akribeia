# 工作做好了，谁学会了什么？

[资料库](README.md) · [记忆、注意与自动化](history.md) · [换人接手和代理接手](change.md#改得动谁来改) · [改方向的权利](choice.md)

最该问的四个问题是：接手的是不是原来那个人？用的还是不是他刚才见过的实现？助手还在不在？新任务能不能靠复述原来的例子过关？

## 把“理解”拆成看得见的行为

[Synthesizing Research on Programmers’ Mental Models of Programs, Tasks and Concepts](https://arxiv.org/html/2212.07763v1)，2022-12-15，v1，摘要。对 187 篇文献的综述区分程序、任务和概念三种研究对象，也指出概念界定和现代工具情境上的缺口。对一个库能答题、对自己项目能动手、对委托目标能提出异议，不能互作替代。

| 原文与位置 | 可以沿用的区别 | 限制或反证 |
|---|---|---|
| Ginac，[Epistemological Debt](https://arxiv.org/pdf/2604.26855)，2026-04-29，P2、P3 | 从来没有形成过解释，与项目后来偏离了原有解释，会产生相似的接手困难 | 概念框架，不提供发生率。要声称原有判断失效，先得有它原来成立的证据 |
| [Why Johnny Can’t Vibe](https://arxiv.org/html/2611.36449)，v1，2026-11-26，§§4.2.6、7 | 分开观察解释、找位置、修理和修改；不同人愿意保留的工作也不同 | 按熟悉的目录约定也能找到正确文件。访谈和观察没有隔离这个因素 |
| Lindley 等，[Shared Understanding in Human-AI Teams](https://arxiv.org/pdf/2611.27746)，2026-11-20，PDF 第 18–20 页 | 不必随时想法相同。行动的后果足够重要时，才有理由重新确认共同理解 | 两项定性研究及自省个案，设计框架没有经过前瞻检验 |
| Ho 等，[People construct simplified mental representations to plan](https://arxiv.org/abs/2105.06948)，2021-05-14，摘要；[Shin、Gerstenberg](https://cicl.stanford.edu/papers/shin2023abstraction.pdf)，查阅稿，Goal-dependent mental representations | 做什么计划会影响保留什么区别。要先固定任务，才能问哪些区别可不看 | 两份表示能处理同一问题，不代表人脑中存了同样的字段 |
| Guo 等，[The Value of Information in Human-AI Decision-making](https://arxiv.org/abs/2502.06152v3)，v3，摘要；Sanneman、Tucker、Shah，[Understanding–Workload Tradeoff](https://facctconference.org/static/papers24/facct24-147.pdf)，FAccT 2024，§§4.3、6.1，DOI 10.1145/3630106.3659032 | 保留某条信息的价值与任务有关。简化程度、人的负担和理解应分别记录 | 后者的网格和颜色任务有已知奖励函数。不能把一列、一次点击或一个摘要字数直接当成人的认知成本 |

## 把交付、测验和接手分开

| 研究与复查入口 | 谁做了什么 | 可以支持什么，不能支持什么 |
|---|---|---|
| Shen、Tamkin，[How AI Impacts Skill Formation](https://arxiv.org/html/2601.20245v2)，§5.2、图 6、8；[研究方介绍](https://www.anthropic.com/research/AI-assistance-coding-skills) | 主试验 52 人，随机比较学习陌生 Python 异步库 Trio 时有无 AI 帮助。主试验与 §5.1 预试分开 | 主试验即时测验均分相差 4.15 分，满分 27 分，AI 组较低；平均用时差异未达显著。分题型分析属探索性。不是长期维护或代理自主开发实验。v2 页首标 2026-02-01，稿内署 2026-08-24，不混作一次发布日期 |
| Balepur 等，[(Im)Paired Programming](https://arxiv.org/html/2607.26375)，2026-07-29，§§3.4、4.1、4.3、附录 A.5；[作者存本](https://ctbaumler.github.io/files/impaired_programming.pdf) | 54 名学生做网页，比较会改代码的代理和聊天助手。初始任务后还要回答问题、扩展自己的网站 | 代理组初始完成较快、较准，回忆和推理成绩较低。扩展时禁用代理，**两组仍可聊天**。不能写成完全无辅助。旧代理调研 H07 仅初筛；这里另核正文，作者存本直读成功、状态探测未返回有效状态码 |
| Alakmeh 等，[AIRELI](https://aireli.hasel.dev/download/aireli-preprint.pdf)，ICPC 2026，DOI 10.1145/3794763.3794804，§§3、7；[研究页](https://aireli.hasel.dev/) · [逐人明细](https://aireli.hasel.dev/supplementary-material/) | 先实现注册，再在同一项目无外援实现登录。[复现材料 v1](https://zenodo.org/records/18328349) · [文件目录](https://zenodo.org/records/18328349/preview/aireli-replication-package.zip?include_deleted=0)，2026-01-21 | 接近“原来的人继续做”。须分开完成、部分完成与没有状态。学生样本、时间受限，第二阶段有缺失，未检验本项目干预。旧的站点根路径 PDF 返回 404，使用上述下载页 |
| Rojas-Galeano 等，[Between tool and trouble](https://learningletters.org/index.php/learn/article/download/66/107/853)，Learning Letters 7，2026，摘要及局限，DOI 10.20851/ll.v7.66 | 20 名学生先用 AI，再不用 AI 扩展自己的程序，报告体验 | 固定顺序，前后 90 与 30 分钟，任务难度不同。主观体验不能识别干预效果 |
| Chou 等，[Vibe-GUIDE](https://arxiv.org/pdf/2609.23859)，v1，2026-09-20，§§7、9 | 16 人用共享交互图或聊天处理项目。图能帮忙定位结构和改动 | 整体理解中位数为 6.0 与 5.5，满分 16；Cliff’s δ 为 0.03，95% 区间为 −0.49 至 0.53。未确立优势，也不能认定等效 |
| Pu 等，[Assistance or Disruption?](https://arxiv.org/html/2502.18658)，v4，2025-09-08，摘要 | 18 人各自体验只响应提示、主动帮助、附带状态及上下文的主动帮助 | 主动帮助提高效率，也打断工作。交代代理状态及上下文能缓解打扰。短时效率、知晓代理在做什么和独立接手不是同一个指标 |

最后一种对照尤其重要：在[历史上的恢复提示](history.md#回到工作和不再执行旧动作)之外，**让人看见 AI 当前正在做什么**也可能已经解决了困难。若它足够，就没有理由要求人反复改写判断规则。

## 别把好例子的功劳算给新交互

| 原文与位置 | 可能已有的解释 | 给下一次比较加的约束 |
|---|---|---|
| [Marton、Pang](https://frontlinelearningresearch.org/index.php/journal/article/download/16/99)，2013-08-27，摘要 | 让背景相同、仅关键属性不同，有助于辨出差别 | 同一组手填或导入、锁价或不锁价的案例也给对照组，不把会选例子算成新机制 |
| [Buçinca 等](https://arxiv.org/pdf/2410.04253)，v2，§§6.3、7.1.1 | 运动选择任务使用无 AI 前后测。一种对比解释比单向解释好，先让本人选择再给对比的条件却没有检出同样差异 | 要和有正反例的解释比较，不能只和一句笼统提示比较。不能据此断言编程时先猜一定有用 |
| [Nokes-Malach 等](https://www.lrdc.pitt.edu/sites/default/files/assets/Nokes/nokes-malach_et_al.%2C_2013.pdf)，DOI 10.1007/s10212-012-0164-z，摘要 | 自我解释、类比与阅读的比较结果会随物理迁移题而变 | 保留未见的近似题和判据不同的题。不要只挑练过的同型题 |
| **仅核题录**：Sidney、Hattikudur、Alibali，[How do contrasting cases and self-explanation promote learning?](https://api.crossref.org/works/10.1016/j.learninstruc.2015.07.006)，Learning and Instruction 40，2015，pp.29–38 | 题目同时涉及对比案例与自我解释。[作者存本](https://alibali.psych.wisc.edu/wp-content/uploads/sites/371/2018/02/SidneyHattikudurAlibali2015.pdf)未取得正文 | 本项目要分开考察看见对比和亲自解释。此处不引述分数除法实验的结果 |
| Kazemitabaar 等，[Exploring the Design Space of Cognitive Engagement Techniques](https://austinhenley.com/pubs/Kazemitabaar2025IUI_AIFriction.pdf)，按稿内 2410.08922v1，2024-10-11，§§6.7、7 | 揭晓前的引导可以让自评与表现更相符，却未确立任务成绩优势。该条件用时为基线的 1.82 倍 | 对齐人的总用时，另记额外练习和解释机会。这是短编程学习任务 |
| da Silva Neto 等，[Putting Brains Back in the Loop](https://sol.sbc.org.br/index.php/sbes/article/view/47180)，SBES 2026，DOI 10.5753/sbes.2026.26116，[另一入口](https://sol.sbc.org.br/index.php/sbes/article/download/47180/46936/)也只据摘要 | 写前列规格、写后用问题复核已有组合设计 | 19 人准实验，不能把差异归给其中一个环节 |
| Zhang、Wang、Dhillon，[Causal Inference for Human-Language Model Collaboration](https://aclanthology.org/2024.naacl-long.91.pdf)，NAACL 2024，摘要、§1 | 人改写文本是高维动作。作者专门定义了略微改变文风时要估计的效果及所需条件 | 这里借的是先说明比较哪一个变化的做法，不从聊天里出现了某类词就断定干预有效 |

## 保留选择权，和选择得好是两回事

- **让人仍能行动。** [Assistance via Empowerment](https://proceedings.neurips.cc/paper/2020/file/30de9ece7cf3790c8c39ccff1a044209-Paper.pdf)，NeurIPS 2020，摘要、图 1，研究不预先猜定目标而保留人的可行动作。Ellis 等，[Training LLM Agents to Empower Humans](https://proceedings.mlr.press/v306/ellis26a.html)，ICML 2026，PMLR 306:27966–27991，[全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/ellis26a/ellis26a.pdf) §§5.3、6，已把让出重要决定用于代码助手。前者是模拟遥操作，后者涉及编程竞赛题；偏好、采纳、删改不能代替无辅助的长期项目判断。
- **人是否真的有路可选。** [Conceptualizing the Relationship between AI Explanations and User Agency](https://arxiv.org/pdf/2312.03193)，v1，2023-12-05，摘要及关于 control 的讨论，用案例与思想实验区分可用动作、动作与后果的关系、预见后果的能力。Mitelut 等的[立场论文](https://proceedings.mlr.press/v235/mitelut24a.html)，ICML 2024，摘要，以及 Schlonsak 等，[The Cost of Convenience](https://www.imis.uni-luebeck.de/sites/default/files/2026-06/Schlonsak2026_Cost_of_Convenience.pdf)，CHI EA 2026，§§3.2、3.4、4.1，DOI 10.1145/3772363.3798760，提醒我们意图对齐、能看见选项和长期自主并不等价。这些论证不提供原型的效果量。
- **待核：可以控制什么。** Moon、Huang、Xiao，[Understanding the Affordances of Control in AI Reasoning for Human-AI Decision-Making](https://dl.acm.org/doi/full/10.1145/3772363.3798555)，CHI EA 2026，pp.1–9。只核到[作者目录第 3 项](https://jwnmn.github.io/)与[出版题录](https://api.crossref.org/works/10.1145/3772363.3798555)。[会议入口](https://programs.sigchi.org/chi/2026/program/content/229979)只返回浏览器提示，不据题名推断哪种控制有效。
- **同意结论不等于同意理由。** [Right Advice, Wrong Reasons](https://arxiv.org/html/2611.15732)，v1，摘要、图 1、引言，分开研究道德建议中结果和理由的一致。不能依据接受建议，反推人理解了理由，更不能把一次授权延长成永久同意。

回到本项目，先看人在[当时是否来得及纠正](../next-move.zh-CN.md#第一次交接发生在工作中)。若要进一步声称他学会了判断，才需要[换掉定制实现](../next-move.zh-CN.md#第二次交接换掉代理交付的版本)，拿走助手，在同样的参考版本上考察以前没做过的变化。两种结果可以方向相反。
