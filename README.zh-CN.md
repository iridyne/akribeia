# Akribeia (ἀκρίβεια)

<p>
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp;|&nbsp;
  <a href="https://github.com/iridyne/akribeia/actions/workflows/validate.yml"><img src="https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg" alt="validate"/></a>
  <img src="https://img.shields.io/badge/corpus-1%2C104%20sessions%20%C2%B7%2024.58B%20tokens-0969da" alt="Corpus: 1,104 Real Sessions"/>
  <img src="https://img.shields.io/badge/claims-51%20falsifiable%20%C2%B7%208%20refuted-8250df" alt="51 Falsifiable Claims"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black" alt="License: MIT"/></a>
</p>

**为什么基准跑分时代的 Agent 外壳假设会在真实长周期人机协作中失效——以及四项可证伪的人机协作架构假说提案。**  
*基于 `1,104` 场真实编程与研究会话（`131,687` 次工具调用、`245.8 亿` 输入 Token）的元层实证研究、活跃假说账本与最小参考原型。*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia 研究框架：三大封闭考场假设 vs 长周期真实协作实证发现" width="100%">
</p>

---

## 一、实证起点：三个“封闭考场”假设为何全部失效

现有主流 Agent 基准与自动调优研究（`SWE-bench`、`Terminal-Bench`、外环提示词搜索）默认建立在**封闭考场假设**之上：首轮在干净仓库内给定完整静态需求、叠加提示词与工具脚手架可单调提效、以及高轮次自治后可凭现成单测或简单前后对比判定改进。

在**无预置判卷测试集的数月开放人机协作语料**（`1,031` 场 OMP + `73` 场 Claude Code，单开发者纵向 $N\text{-of-}1$ 场景）中检验这三项前提，结果全部被推翻：

| 封闭考场隐含假设 | `1,104` 场真实会话与盲测校准实况 | 核心实证发现 |
| :--- | :--- | :--- |
| **假设 1：**<br>*“人类意图在 $t=0$ 静态给定，且始于干净仓库。”* | **`63.0%–78.1%`** 的探索会话直接从无项目根的 `/tmp` 临时目录启动（工具报错率高出 **`2.16 倍`**），写进全局文档的自然语言禁令因晚于目录选择而失效（`F-008`）。在 `20` 会话盲测人工校准（$\kappa = 0.30$，四档敏感性区间 `[0.10, 0.40] < 0.60`）中，**`60%` 的非关键词 `Esc` 中断实为流式输出中途顺手追加上下文**，并非报错纠偏（`F-007`）。 | **发现 1 — 流式意图与前置入口惯性：**<br>单输入框线性对话把“并发追加”与“纠偏叫停”混成同一失真信号，且提示词文本无法约束会话创建前的入口习惯。 |
| **假设 2：**<br>*“多叠规则、插件和 MCP 工具单调增益。”* | 底层请求报文取证证伪了 `8` 项流行做法（[`falsification-register.md`](reports/falsification-register.md)）：某“省 Token”提示词改写插件**反令首轮请求膨胀 `+9,667` 字符**（`F-001`）；全局挂载 171 工具 MCP 使所有无关项目白交 **`+61.8%`（`+60,223` 字符）首轮税**（`F-002`）；6 个启动崩溃的扩展令无配对反向检查**空过报假绿灯**（`F-004`）。反之，**做减法 + 下沉 `hashline` 确定性编辑接口**使文件编辑失败率下降 **`8.9 倍`（`7.21% → 0.81%`）**，单次完工会话 Token 下降 **`-57.1%`（`2,855 万 → 1,224 万`）**。 | **发现 2 — 外壳加法衰减与确定性控制下沉：**<br>软提示词随上下文熵增衰减；持久收益来自**删除冗余脚手架**，并将约束下沉至工具 Schema 与带正向见证的报文门禁。 |
| **假设 3：**<br>*“跑 400 轮更省心，改前改后对比能验效。”* | 解剖 `465` 轮自治长跑（父轨迹 `1,786` 轮，**`149.9:1` 内部推理与可见文本压缩比**）定位出五类**理解债务**崩塌（`M1–M5`），含跨源数据串味、`26,000` 字内外混装倾泻及自造`可信-不能判定`骑墙词。同时，蒙特卡洛建模（$\rho = 0.7, N = 40$）证明单开发者日常任务自相关会使朴素前后对比产生 **`41.6%` 假阳性**（名义显著性 $\alpha = 0.05$ 的 `8 倍`，`F-005`）。 | **发现 3 — `150:1` 理解悬崖与单样本自相关幻觉：**<br>无界压缩将系统瓶颈转移至人类心智模型维护，而日常任务强自相关令朴素前后对比彻底失真。 |

> **研究边界与 `Meta-Harness`（`arXiv:2603.28052`）对位：** 具体行为比例（如 `63.0%` 临时目录启动、`60%` 中途追加）严格限定于单开发者纵向样本（`docs/method.md` §8），其揭示的底层机制（启动目录早于提示词装载、单输入框信道混用、无正向见证反向断言空过、`AR(1)` 自相关放大前后对比假阳性）则属于当前 Agent 架构的通用结构属性。外环自动搜索（`Meta-Harness`）聚焦静态题库自动判分下的代码搜索，Akribeia 则探索**人类理解带宽受限且双向观测均带误差（$\hat{y} = y^* + \varepsilon$）的开放长周期人机共演化**。

---

## 二、前瞻研究议程：四项可证伪的架构假说提案

上述实证证伪暴露出的每一处结构断层，均在 [`claims/hypotheses.toml`](claims/hypotheses.toml) 与 [`experiments/experiments.toml`](experiments/experiments.toml) 中转化为预注册假说提案，事先锁定实验设计与证伪阈值：

| 前瞻提案 | 核心假说与新交互原语 | 实验设计 | 明确证伪条件（出现什么结果即推翻本假说） |
| :--- | :--- | :--- | :--- |
| **提案 I (`H-018`)**<br>*保理解的高自治契约* | 将起跑前 `<30 秒` 边界冻结（目录身份、允许/禁止数据源、默认前提）与交卷时 `delivery/`（一页二元决策简报）及 `audit/`（锚定证据底稿）双轨分离配对，可遏制 `150:1` 压缩引发的理解债务。 | `EXP-0020`：`10` 对预注册种子的随机交替高自治会话（`>=50` 轮；最小参考原型见 `comprehension_gate.py`）。 | 跑后多轮人工纠偏级联降幅不足 `50%`，或单次完工会话输入 Token 额外开销超过 `+15%`。 |
| **提案 II (`H-019`)**<br>*流式意图信道分型* | 将线性聊天框单一的 `Esc + 输入` 拆分为两种显式类型化原语——**无损中途上下文追加（In-Flight Append）**与**回滚式纠偏叫停（Corrective Halt）**——可消除信道混用失真（`F-007`），令真实协作摩擦变得可直接观测。 | `EXP-0021`：`20` 场交互会话（`>=10` 轮）+ `20` 次中途事件盲测人工校准与四档敏感性审计。 | 盲测人机一致性仍低于 **Cohen's $\kappa = 0.60$**，或中途补充资料仍在 `>50%` 事件上造成整轮生成作废重跑。 |
| **提案 III (`H-006` / `H-001`)**<br>*软提示与硬 Schema 杠杆分界* | 直接检验已被 `F-008` 与 `hashline` 动摇的早期提示词高杠杆假说（`H-006`, `contested`）：语义收尾塑形（`H-001`）在提示词层仍具性价比，而结构性与前置入口约束须下沉至工具 Schema 或钩子（`LIT-003`）。 | `EXP-0006` & `EXP-0011`：`5` 组配对的规则层 vs. 代码/Schema 干预对比（每千 Token 效应量）+ `ABAB` 收尾片段消融实验。 | 代码/Schema 改造在同等累计 Token 成本下于 `5` 组配对中取得更大中位效应（正式推翻 `H-006`），或 `H-001` 开关差异小于阶段自然波动。 |
| **提案 IV (`H-020`)**<br>*达尔文式 TTL 规则淘汰* | 为每条新增自然语言规则、Skill 或记忆模块强制绑定 `20` 会话随机交替试用期（TTL）——未通过配对符号翻转置换检验（$\alpha = 0.05$）即自动退役——可抑制现有 Agent 规则与记忆系统的单调上下文膨胀。 | `EXP-0022`：连续 `3` 轮候选规则 `10` 配对盲测周期（`>=60` 场会话 / `90` 天窗口，由 `nof1_experiment.py` 评估）。 | `90` 天内首轮载荷字符增长超过 `+15%` 而工具报错率未降 `>=20%`，或自动退役后正规仓库报错率恶化超过 `1.5` 个百分点。 |

---

## 三、已发表实证报告与证伪登记簿（`reports/`）

全部数据、负向结论与混杂因素均经结构化账本（`51` 条声明、`22` 项实验、`35` 项 `100%` 映射变更）自动核验：

1. **[`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md)** — *`150:1` 高自治压缩五类失控机理（`M1–M5`）与 `20` 会话盲测人工校准（四档敏感性区间 $\kappa \in [0.10, 0.40]$）。*
2. **[`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md)** — *系统减法与接口对齐纵向准实验（`edit` `7.21% → 0.81%`、单会话 Token `-57.1%`、`94.06%` 缓存命中）及纯文本 `/tmp` 禁令证伪（`F-008`）。*
3. **[`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md) & [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md)** — *跨运行时结构规律（`OMP` vs. `Claude Code` `1,077` 场会话：`70.8%` 工具输出占比、结构化工具报错低 5–6 倍、`97.6%` 中文纠偏词）。*
4. **[`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md)** — *单样本 `AR(1)` 时间序列自相关与统计功效研究（朴素前后对比 `41.6%` 假阳性 vs. 随机交替配对置换 `5.6%`）。*
5. **[`reports/falsification-register.md`](reports/falsification-register.md)** — *持续证伪登记簿（`F-001`–`F-008`）：永久公开归档所有实测证伪的做法与回滚记录。*

---

## 四、理论文档导读（`docs/`）

- **[`docs/co-evolution.md`](docs/co-evolution.md)** — 研究总宪章：封闭考场与开放协作对位、双向测量误差（亚里士多德 *akribeia* 与几何圆公差类比）及四阶段研究工作流。
- **[`docs/theory.md`](docs/theory.md) & [`docs/taxonomy.md`](docs/taxonomy.md)** — 四要素外壳定义（`LIT-001`）、六因子系统框架（`LIT-002`）、六级证据等级与 `交互边 · 责任方 · 失效模式` 逆向最早失控点归因（`LIT-007`）。
- **[`docs/program.md`](docs/program.md), [`docs/method.md`](docs/method.md), [`docs/prior-art.md`](docs/prior-art.md), [`docs/playground.md`](docs/playground.md)** — 活跃假说议程、预注册与晋升规则、八大效度威胁及 15 项前人框架取舍评审。

---

## 五、实验复现与最小参考原型（`scripts/`）

仓库内的零依赖 **Python 3.12+ 标准库**脚本（`dependencies = []`）用于一键校验账本完整性、复现统计仿真并演示上述提案的最小参考机制：

```bash
# 运行全部 25 项自检与单元测试（< 0.3s）+ 账本完整性与零隐私扫描（51 条声明，35/35 100% 映射）
python3 -m unittest discover -s tests -v
python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit

# 复现单样本 AR(1) 统计功效仿真（41.6% -> 5.6% 假阳性）与配对符号翻转置换检验
python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown
python3 scripts/akribeia.py experiment analyze --input examples/demo-experiments/paired_ab_demo.json --markdown

# 验证提案 I & III 的最小参考机制（防空过报文门禁 + 交卷双轨禁骑墙门禁）
python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml \
                                 --payload examples/demo-payloads/anthropic_dead_extension.json   # 退出码 1（拦截死插件假绿灯）
python3 scripts/akribeia.py contract --mode exit --delivery examples/demo-contracts/delivery_bad_hedged.md \
                                                 --audit examples/demo-contracts/audit_good.md     # 退出码 1（拦截骑墙伪结论）
```

---

## 词源与许可

*Akribeia*（古希腊语 ἀκρίβεια，亚里士多德《尼各马可伦理学》I.3）：在人与智能体均带固有误差的协作系统中，每一项假说都须指明如何被推翻，每一次证伪都原样留存。MIT 协议开源，详见 [`LICENSE`](LICENSE)。
