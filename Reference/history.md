# 人离开一会儿，回来后还要知道什么？

[资料库](README.md) · [人的表现](people.md) · [机器能替人守住什么](change.md) · [谁能改规则](choice.md)

下面按问题读历史，不假定后一个作者受过前一个作者影响。除标出的摘要、转引和待核项，依据为原文所列段落。查阅日 2026-12-25。每节末尾的追问属于本项目。

## 精确到哪一步才够

亚里士多德在[《尼各马可伦理学》第一卷第 3 节，Ross 英译](https://classics.mit.edu/Aristotle/nicomachaen.1.i.html)讨论的，是不同对象允许不同程度的精确。它能提醒我们先问判断对象，不能替我们规定什么误差可接受。没有找到项目据此命名的同期记录。

同一套账单，如果只问“哪批要复核”，批次标记也许足够；问“明天每张收多少”，它可能完全不够。后一个问题才是[当前计划](../plans/2026-12-25-ignorability.md#共同案例)要固定的任务。不能先替人换问题，再说他可以少知道一点。

## 留下路径和保住方向

| 原文与位置 | 当时要解决的困难 | 留给今天的问题 |
|---|---|---|
| Bush，1945，[As We May Think](https://web.mit.edu/sts.035/www/PDFs/think.pdf)，检索 “When the user is building a trail” 与弓箭例 | 在设想的 memex 中，人把资料串成有名字、可岔开的阅读路径，同一条目能属于多条路径 | 人能沿旧线索找回当时的理由。谁来发现目标已经换了，旧理由虽能找回却不再适用？ |
| Licklider，1960，[Man-Computer Symbiosis](https://groups.csail.mit.edu/medg/people/psz/Licklider.html)，Summary | 不只求解已经表述好的题，也帮助人形成问题。文中的设想把目标、假设、判据和评价留给人 | 如果 AI 写了方案又写验收标准，人什么时候还能改变“什么叫做好”？这是分工设想，不是效果实验 |
| Engelbart，1962，[Augmenting Human Intellect](https://dougengelbart.org/pubs/augment-3906.html#2a4)，§2a4–2a4d | 同时考察器具、语言、办事方法和训练。人的能力变化可能来自整套工作方式 | 同样的改进，换成普通文字或多给练习时间还在吗？不能把整套效果算给一个界面 |
| Hutchins，1995，[How a Cockpit Remembers Its Speeds](https://pages.ucsd.edu/~johnson/COGS102B/Hutchins95.pdf)，Cognitive Science 19(3):265–288，检索 “Representations and Processes Outside the Pilots”；[作者存本](https://pages.ucsd.edu/~ehutchins/documents/CockpitSpeeds.pdf) · [书目](https://pages.ucsd.edu/~ehutchins/vitae/pubs.htm) | 速度卡、仪表标记、机组口头核对和人的记忆共同保有速度信息。分析单位是驾驶舱 | 能借助工具做对，本身就是能力。若要声称个人也学会了，才需要撤掉帮助另测。不能从航空案例外推编程效果 |
| Hutchins，[The Distributed Cognition Perspective on Human Interaction](https://pages.ucsd.edu/~ehutchins/integratedCogSci/DCOG-Interaction.pdf)，第 14 章开头 | 把互动想成几轮对话或把共享环境也算进去，会决定去哪里找证据 | 除了聊天，还看需求、代码和人在项目里真能改什么；这是一种取证角度 |
| Weiser、Brown，1996-10-05，[The Coming Age of Calm Technology](https://calmtech.com/papers/coming-age-calm-technology)，The Periphery | 让信息从注意边缘回到中心，再退回边缘 | 暂时不显眼与无需查阅不同。前者仍可能要求人一直留神 |

**追问：** 给两个人同样可检索的项目历史。只改变一件事：其中一人的明确判断依据能排除接下来的某种实现。若两者在未见过的变化上同样能辨认何时要改方向，先保留普通的可查记录。

## 让机器换一种做法

**Parnas，1971。** [技术报告 CMU-CS-71-101](https://prl.khoury.northeastern.edu/img/p-tr-1971.pdf) 的 *The Criteria* 比较按处理步骤拆模块与按隐藏的设计决定拆模块。紧接着的循环移位例里，连暴露列表顺序都可能无意排除一种可行实现。要少知道内部细节，可以先改变程序边界。参照 [1972 年期刊版](https://doi.org/10.1145/361598.361623) 时只沿用题录和摘要，不把报告页码套给它。

**Bainbridge，1983。** [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8)，[扫描页 777](https://craigtrim.com/articles/ironies-of-automation/images/pdf/page-03.png) 左栏 §2.2 前的段落明确限定：如果操作员必须监督计算机决策的细节，计算机就应采用他能跟上的方法、判据和速度，哪怕技术上不最省事。同页 §3.3 又警告，只显示正常工作所需的信息，可能掩盖异常的形成。依据是印刷页图像，另有[整篇扫描件](https://ckrybus.com/static/papers/Bainbridge%5F1983%5FAutomatica.pdf)和[学会资料页](https://tc.ifac-control.org/4/1/newsletter/ironies-of-automation)。

这已经排除了一个太宽的首创说法：**为了人能监督，让机器舍弃某个技术上更优的解，并非新想法。** 更窄的问题是：人能否指明自己不想再分辨哪两种情形？系统能否在新增区别前举出不得不分的例子，在撤回区别前说明哪里已不可能再出例外？

**Naur，1985。** [作者书目与摘要](https://www.naur.com/comp/c1-4.html)列出 *Programming as Theory Building* 原刊 15:253–261。[本项目引用的重印本](https://pages.cs.wisc.edu/~remzi/Naur.pdf)用另一套页码。[原研究 §2](../theory.zh-CN.md#2-前提来自-naur本仓库不检验)按印刷页 231、235 引出两点：掌握程序要能联系现实、说明设计、回应修改；仅靠文档不能保证重建这种掌握。重印本这次未能直接提取正文，页码和解读沿用原研究。它是已明确引用的前提，不是 AI 干预的效果证据。

## 自动化顺利时和出错时

| 来源 | 有什么证据 | 不能据此决定什么 |
|---|---|---|
| Endsley、Kaber，1999，[动态控制任务](https://pubmed.ncbi.nlm.nih.gov/10048306/)，Ergonomics 42(3):462–492，摘要 | 30 人模拟。把执行交给机器在正常条件下有利，却可能妨碍故障后的恢复。自动选择方案也出现较低负荷、较高情境意识 | 不能简单主张人参与越多越好。正常执行、发现例外、恢复应分开看 |
| Horvitz，CHI 1999，[Principles of Mixed-Initiative User Interfaces](https://doi.org/10.1145/302979.303030)，[论文](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/chi99horvitz.pdf) *Principles for Mixed-Initiative UI* | 自动化要考虑额外价值、目标的不确定性、行动时机、代价与人修正结果的机会。曾读到该段，另一次链接探测返回 403 | 不能从这些原则算出应提问几次。每项委托至多停一次是本项目的取舍。旧索引：LIT-016、旧调研 H16 |
| **待核**：Endsley、Kiris，1995，[The Out-of-the-Loop Performance Problem and Level of Control in Automation](https://journals.sagepub.com/doi/10.1518/001872095779064555) | 出版页和另一份全文入口均返回 403 | 不引用其结果。上面的 1999 年研究作者、实验和年份都不同，不能代替它 |

**追问：** 少打断可能因为实现消除了例外，也可能因为人再也看不到例外。让一次确实改变后果的要求出现，再给一个无需停下的相似变化。分别记错放和误停，只数停顿会奖励两种相反的失败。

## 回到工作和不再执行旧动作

**找回工作。** Parnin、Rugaber 的 [ICPC 2009 论文](https://chrisparnin.me/pdf/parnin-icpc09.pdf)（[另一存本](https://sites.cc.gatech.edu/reverse/repository/resumptionstrategies.pdf)）摘要报告对 85 名程序员、10,000 次编程会话的探索性分析：10% 在一分钟内开始编码，7% 在编辑前未导航到其他位置。不是说其余时间都浪费了，也没有证明人忘了项目。作者的[发表目录](http://chrisparnin.me/pdf/CV.pdf)将同题期刊文章和会议文章分列；这些数字只引会议稿。

**先和好用的提示比。** Parnin、DeLine，[Evaluating Cues for Resuming Interrupted Programming Tasks](https://chrisparnin.me/pdf/cues-chi09.pdf)，按首页为 **CHI 2010**。摘要分开写了对 371 名程序员的问卷和另外的受控实验。实验中两种自动提示的任务成功率都约为仅做笔记的两倍，参与者更偏好按时间排列的代码片段。问卷人数不是实验人数。恢复原任务与发现原任务已不合适，要分开检验。

**外部帮助未必伤害记忆。** Grinschgl、Papenmeier、Meyerhoff，2021，[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8358584/) · [摘要](https://pubmed.ncbi.nlm.nih.gov/33752519/)，QJEP 74(9):1477–1496。图案复制实验中，提高借助外部记录的代价伴随当下表现下降、意外测验记忆变好。实验二仅预告测试仍有代价；实验三要求最大限度借助外部记录时，明确记忆目标几乎抵消了代价。不能把提前知道要测的表现当作日常协作的自然结果。

**记得去做，也要能停止做。** 下列研究的对象是原本准备将来执行的动作。它们不检验软件规则，也不能证明某项检查已经没有业务必要。

| 原文摘要 | 可借用的区别 | 相反解释或限制 |
|---|---|---|
| [Whoops, I Did It Again](https://pmc.ncbi.nlm.nih.gov/articles/PMC3295914/)，Psychology and Aging 27(1)，2012，46–53 | 明确告知任务完成后，让旧提示词重现，仍会有人按旧指令响应。两年龄组最初表现接近，后续误做不同 | 先前做对与后来能停手是两个结果，不是同一分数 |
| Bugg 等，[Strengthening Encoding…](https://pmc.ncbi.nlm.nih.gov/articles/PMC3669231/)，2013，20(3):522–527 | 在该实验里，强化“出现线索就执行”的计划，相比普通编码让任务结束后误做的风险加倍 | 不是“多写一条规则，项目错误翻倍” |
| Streeper、Bugg，[Deactivation of prospective memory intentions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7523690/)，2020 在线，2021 卷期，实验 1a、1b、2 | 以往实际响应可能反而有助停止，作者提醒稳健性仍待检验；频繁响应时，人也可能把动作绑在环境而非目标上 | 编码强度、执行次数、触发线索不同。不能一概说越熟练越难改 |
| Sanderson 等，[更正信息与事件分段](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0271566)，PLoS ONE 17(7)，2022，摘要、综合讨论 | 空间场景边界会妨碍更正的预测没有得到两次实验支持：一次未见影响，一次方向相反 | 更正一条原来就错的信息，不同于一条原来正确的规则到期。不能仅凭换了上下文判人失去理解 |

**追问：** 把“旧要求仍在”“要求已结束”“证据看不全”做成外观相似的三个任务。先核实系统能否判断，再看人会不会误用旧规则。若连要求是否成立都没证据，不能把这次未知记成人的失败。
