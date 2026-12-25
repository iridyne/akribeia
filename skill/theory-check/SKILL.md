---
name: theory-check
description: 检验维护者对 AI 改动的理论是否跟得上。任务开始时先考上一次改动；交付时随机决定直接给总结，还是先让维护者预测再给，并记分。用户说"这次用 theory-check"、"复习"或"汇总"时使用。
---

# theory-check

这是 akribeia 仓库实验用的技能，检验两个主张：

- 只读 AI 的交付总结，维护者对项目的理论会过时；
- 交付时先自己预测、再看答案，理论保持得更好。

理论按 Peter Naur（*Programming as Theory Building*，1985，p.231）理解为三种能力，每种对应一类题：

| 能力 | 题型 |
|---|---|
| 说清程序和现实中的事务怎么对应 | 对应题：改完后，某个具体输入或操作会发生什么？ |
| 说清每一部分为什么是现在这样 | 理由题：为什么这样改，而不是某个看起来也行的做法？ |
| 有人要修改时给出有建设性的回应 | 修改题：下一步要做某个合理的新需求，该改哪里、会碰到什么？ |

## 记录

- 路径：环境变量 `THEORY_CHECK_LOG`，默认 `~/.local/share/akribeia/theory-check.jsonl`。不放进任何仓库。
- 只追加，不改旧行。用 Python 的 `json.dumps(..., ensure_ascii=False)` 写，不要手拼 JSON。目录不存在就先建。
- 两种行：
  - 交付：`{"t", "repo", "id", "event": "deliver", "pair", "arm", "now_score", "questions", "answers"}`
  - 延迟考：`{"t", "repo", "id", "event": "later", "score", "overridden"}`
- `repo` 取 `git rev-parse --show-toplevel` 的目录名。`t` 用本地时间 ISO 格式。

## 用户说"这次用 theory-check"（任务开始时）

1. 先按"复习"一节考旧账。
2. 然后照常做任务。
3. 交付时按"交付"一节走。**不要先写总结。**

## 复习

1. 在记录里找本仓库还没有 `later` 行的 `deliver` 行，从旧到新逐条处理。没有就说"没有待考的题"。
2. 一次列出这一条的 3 道题，不给提示，也不先去翻代码。等用户一次答完。
3. 对照参考答案逐题判 0 或 1：意思对就给 1，不看措辞。列出每题判分和参考答案。
4. 问用户是否改判。用户改了就按用户的。
5. 追加 `later` 行：`score` 是最终分（0–3），`overridden` 是用户是否改过判。

## 交付

1. **定范围**：本次任务的代码改动，即工作区 diff 加上本次任务的新提交。没有代码改动就说明，然后结束，不记账。
2. **抽签**：运行下面的程序。输出依次是 `pair arm id`。相邻两次交付配成一对，一次 A、一次 B，先后随机。

   ```bash
   python3 - <<'EOF'
   import json, os, random, secrets
   p = os.path.expanduser(os.environ.get("THEORY_CHECK_LOG", "~/.local/share/akribeia/theory-check.jsonl"))
   last = None
   if os.path.exists(p):
       for line in open(p, encoding="utf-8"):
           if line.strip() and (r := json.loads(line))["event"] == "deliver":
               last = r
   if last and last["pair"] == 1:
       print(2, "B" if last["arm"] == "A" else "A", secrets.token_hex(3))
   else:
       print(1, random.choice("AB"), secrets.token_hex(3))
   EOF
   ```

3. **出延迟题**：三类各写一道，每道附参考答案。先写好，不给用户看。要求：
   - 只靠理论就能答，不考文件名、行号、变量名这类记忆细节。
   - 参考答案只写在改动或本次对话中找得到依据的内容。
4. **按组交付**：
   - A 组：直接给平时的交付总结。
   - B 组：另写 3 道题，三类各一道，和延迟题不重复。先只给题；用户答完后按"复习"第 3–4 步判分，得到 `now_score`；然后给交付总结。
   - 两组的总结都照平时写，不为延迟题增删内容。
5. **记账**：追加 `deliver` 行。A 组的 `now_score` 为 `null`。`questions` 和 `answers` 存延迟题。然后告诉用户本次分到哪组，并说明下次在本仓库说"这次用 theory-check"时，会先考这次的 3 道题。

## 汇总

运行：

```bash
python3 - <<'EOF'
import json, os, random
p = os.path.expanduser(os.environ.get("THEORY_CHECK_LOG", "~/.local/share/akribeia/theory-check.jsonl"))
rows = [json.loads(line) for line in open(p, encoding="utf-8") if line.strip()]
deliver = [r for r in rows if r["event"] == "deliver"]
later = {r["id"]: r["score"] for r in rows if r["event"] == "later"}
for arm in "AB":
    s = [later[r["id"]] for r in deliver if r["arm"] == arm and r["id"] in later]
    print(arm, "组：已延迟考", len(s), "次，答对率", f"{sum(s) / (3 * len(s)):.0%}" if s else "-")
now = [r["now_score"] for r in deliver if r["arm"] == "B" and r["now_score"] is not None]
print("B 组现场答对率", f"{sum(now) / (3 * len(now)):.0%}" if now else "-")
diffs = []
for x, y in zip(deliver, deliver[1:]):
    if x["pair"] == 1 and y["pair"] == 2 and x["id"] in later and y["id"] in later:
        a, b = (x, y) if x["arm"] == "A" else (y, x)
        diffs.append(later[b["id"]] - later[a["id"]])
obs, n = sum(diffs), 10000
hits = sum(sum(d * random.choice((1, -1)) for d in diffs) >= obs for _ in range(n))
print("完整配对", len(diffs), "对，B 减 A 合计", obs, "，单侧 p =", f"{(hits + 1) / (n + 1):.3f}" if diffs else "-")
EOF
```

然后对照失败条件下结论。失败条件于 2026-12-25 预注册，与 akribeia 仓库 `theory.zh-CN.md` 第 6 节一致：

- 完整配对不到 10 对：只报数，不下结论。
- A 组延迟答对率 ≥ 80%：主张一失败。
- B 组延迟答对率比 A 组高不到 10 个百分点：主张二失败。
- p 值只作参考。
