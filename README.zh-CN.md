# Akribeia (ἀκρίβεια)

<p>
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp;|&nbsp;
  <a href="https://github.com/iridyne/akribeia/actions/workflows/validate.yml"><img src="https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg" alt="validate"/></a>
  <img src="https://img.shields.io/badge/corpus-1%2C104%20sessions%20%C2%B7%2024.58B%20tokens-0969da" alt="Corpus: 1,104 Real Sessions"/>
  <img src="https://img.shields.io/badge/python-3.12%2B%20stdlib%20(0%20deps)-16a34a" alt="Python 3.12+ Stdlib"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black" alt="License: MIT"/></a>
</p>

**为什么基准跑分时代的 Agent 外壳假设，会在真实长周期人机协作中系统性失效？**  
*基于 `1,104` 场真实编程与研究会话（`131,687` 次工具调用、`245.8 亿` 输入 Token）的轨迹实证研究、可证伪账本与零依赖参考原型。*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia 研究框架：三大封闭考场假设 vs 长周期真实协作实证发现" width="100%">
</p>

---

## 核心命题与摘要

现有绝大多数 Agent 评测基准与自动调优研究（`SWE-bench`、`Terminal-Bench`、外环提示词搜索）默认建立在**“封闭考场”假设**之上：
1. 人类在第一轮给定干净完整的需求，且工作在已初始化的标准仓库内；
2. 往外壳里叠加规则、技能、提示词改写插件和 MCP 工具能单调提升表现；
3. 连续几百轮高自治能自动节省人力，而配置好坏可由现成单元测试或简单的“改前 vs 改后”对比直接判定。

**Akribeia** 面向**无预置判卷测试集的数月真实人机共事场景**（`1,031` 场 OMP + `73` 场 Claude Code，单开发者纵向 $N\text{-of-}1$ 语料），对上述三个假设逐一做实证检验与证伪。结果显示三个封闭考场假设全部失效：

| 封闭考场隐含假设 | `1,104` 场真实会话与盲测校准实况 | 核心实证发现与最小参考原型 |
| :--- | :--- | :--- |
| **假设 1：**<br>*“人类意图在 $t=0$ 静态给定，且始于干净仓库。”* | **`63.0%–78.1%`** 的探索会话直接从无项目根的 `/tmp` 临时目录启动（工具报错率高出 **`2.16 倍`**），写进全局文档的自然语言禁令因发生在目录选择之后而失效（`F-008`）。在 `20` 会话盲测人工校准（$\kappa = 0.30$，四档敏感性区间 `[0.10, 0.40] < 0.60`）中，**`60%` 的非关键词 `Esc` 中断实为流式输出中途顺手追加上下文**，并非报错纠偏（`F-007`）。 | **发现 1 — 流式意图与前置入口惯性：**<br>单输入框线性对话把“并发追加”与“纠偏叫停”混成同一信号；前置习惯须靠起跑契约约束（`scripts/comprehension_gate.py --mode entry`）。 |
| **假设 2：**<br>*“多叠规则、插件和 MCP 工具单调增益。”* | 底层请求报文取证证伪了 `8` 项流行做法（[`falsification-register.md`](reports/falsification-register.md)）：某“省 Token”提示词改写插件**反令首轮请求膨胀 `+9,667` 字符**（`F-001`）；全局挂载 171 工具 MCP 使所有无关项目白交 **`+61.8%`（`+60,223` 字符）首轮税**（`F-002`）；6 个启动崩溃的扩展令无配对反向检查**空过报假绿灯**（`F-004`）。反之，**做减法 + 下沉 `hashline` 确定性编辑接口**使文件编辑失败率下降 **`8.9 倍`（`7.21% → 0.81%`）**，单次完工会话 Token 下降 **`-57.1%`（`2,855 万 → 1,224 万`）**。 | **发现 2 — 外壳加法衰减与确定性控制下沉：**<br>软提示词随上下文熵增衰减；持久收益来自**删除冗余脚手架**，并将不变量下沉至工具 Schema 与带正向见证 `requires_witness` 的报文门禁（`scripts/payload_gate.py`）。 |
| **假设 3：**<br>*“跑 400 轮更省心，改前改后对比能验效。”* | 解剖 `465` 轮自治长跑（父轨迹 `1,786` 轮，**`149.9:1` 内部推理与可见文本压缩比**）定位出五类**理解债务**崩塌（`M1–M5`），含跨源数据串味、`26,000` 字内外混装倾泻及自造`可信-不能判定`骑墙词。同时，蒙特卡洛建模（$\rho = 0.7, N = 40$）证明单开发者日常任务自相关会使朴素前后对比产生 **`41.6%` 假阳性**（名义显著性 $\alpha = 0.05$ 的 `8 倍`，`F-005`）。 | **发现 3 — `150:1` 理解悬崖与单样本自相关幻觉：**<br>高自治交卷须拆分精简决策简报 `delivery/` 与证据链 `audit/`（`comprehension_gate.py --mode exit`）；单人调优须采用随机交替配对置换检验（假阳性 **`5.6%`**，功效 **`78.3%`**；`nof1_experiment.py`）。 |

> **研究边界与 `Meta-Harness`（`arXiv:2603.28052`）对位：** 具体行为比例（如 `63.0%` 临时目录启动、`60%` 中途追加）严格限定于单开发者纵向样本（`docs/method.md` §8），而其揭示的结构机制（启动目录早于提示词装载、单输入框信道混用、无正向见证反向断言空过、`AR(1)` 自相关放大前后对比假阳性）属于当前 Agent 架构的通用结构约束。外环自动搜索（`Meta-Harness`）聚焦静态题库自动判分下的代码搜索，Akribeia 则研究**人类理解带宽受限且双向观测均带误差（$\hat{y} = y^* + \varepsilon$）的开放长周期协作演化**。

---

## 专题实证报告与证伪登记簿（`reports/`）

所有实测数据、负向结果与混杂因素声明均以独立报告公开，并由结构化 TOML 账本（`49` 条声明、`20` 项实验、`34` 项 `100%` 映射变更）机械校验：

1. **[`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) — *`150:1` 高自治压缩微观机理与 `20` 会话盲测人工校准***
   - 还原 `123 万`字内部推理压缩为 `8,200` 字可见输出过程中的 5 类交互边最早失控点（`M1–M5`），并在四档敏感性误差区间（$\kappa \in [0.1000, 0.4000]$）内验证表面摩擦启发式失效与单行切片抽样约 `5%–15%` 的人工回溯误差。
2. **[`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md) — *系统减法与接口对齐纵向准实验及纯文本禁令衰减***
   - 对比简化改造前后的真实指标（编辑失败率 `7.21% → 0.81%`、单次完工会话 Token `-57.1%`、缓存命中率 `90.11% → 94.06%`、被迫上下文抖动 `17.69% → 7.53%`），诚实标注多变量打包准实验边界，并证伪纯 Markdown `/tmp` 禁令（`H-017` / `F-008`）。
3. **[`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md) & [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md) — *跨运行时结构规律（`OMP` vs. `Claude Code`）***
   - 横跨 `1,077` 场会话证实：工具输出占据 `70.8%` 上下文字符（用户输入仅占 `2.3%`），结构化 `read`/`grep` 失败率比原生 `bash` 低 **5–6 倍**，且双语工作流中 `97.6%`（`207 / 212`）的显式纠偏词为中文。
4. **[`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md) — *单样本 `AR(1)` 时间序列自相关与统计功效研究（`seed=42`）***
5. **[`reports/falsification-register.md`](reports/falsification-register.md) — *持续证伪登记簿（`F-001`–`F-008`）***

---

## 可复现研究仪器与最小参考原型（`scripts/`）

全部核验、轨迹解析、统计仿真与参考门禁均仅使用 **Python 3.12+ 标准库（`dependencies = []`）**：

| 模块 | 在研究中的角色 | 复现命令 |
| :--- | :--- | :--- |
| **`audit.py` & `report.py`** | 校验 `100%` 声明映射、跨表引用、`--selftest` 自检以及密钥/本地路径零泄露 | `python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit` |
| **`analyze_traces.py`** | 零原话外泄解析 `OMP`、`Claude Code`、`OpenAI Codex CLI` 本地 JSONL 轨迹（含 Bootstrap 95% 置信区间） | `python3 scripts/akribeia.py trace examples/demo-sessions --markdown` |
| **`nof1_power.py` & `nof1_experiment.py`** | 复现 `41.6% → 5.6%` `AR(1)` 蒙特卡洛研究，并生成随机交替排班、执行精确配对符号翻转置换检验 | `python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown`<br>`python3 scripts/akribeia.py experiment analyze --input examples/demo-experiments/paired_ab_demo.json --markdown` |
| **`payload_gate.py`** | **发现 2** 参考原型：跨 `Anthropic` / `OpenAI` / `OMP` 请求载荷校验、`requires_witness` 防空过、缓存 `SHA-256` 与 MCP 体积预算 | `python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml --payload examples/demo-payloads/anthropic_dead_extension.json` *(退出码 1)* |
| **`comprehension_gate.py`** | **发现 1 & 3** 参考原型：起跑意图契约校验（拦 `/tmp` 与未隔离数据源）及交卷 `delivery/` vs. `audit/` 双轨禁骑墙门禁 | `python3 scripts/akribeia.py contract --selftest`<br>`python3 scripts/akribeia.py contract --mode exit --delivery examples/demo-contracts/delivery_bad_hedged.md --audit examples/demo-contracts/audit_good.md` *(退出码 1)* |

一行运行完整 `25` 项零依赖单测套件（`< 0.3s`）：

```bash
python3 -m unittest discover -s tests -v
```

---

## 词源与核心文献锚点

*Akribeia*（古希腊语 ἀκρίβεια：亚里士多德《尼各马可伦理学》I.3 所指“与研究对象本性相匹配的精确度”）：随机智能体轨迹与人类快速判断均存在固有测量误差，因此每一项主张都须绑定可观测见证，每一次证伪都永久留档。

核心文献详见 [`claims/literature.toml`](claims/literature.toml) 与 [`docs/prior-art.md`](docs/prior-art.md)。MIT 协议开源，详见 [`LICENSE`](LICENSE)。
