# Akribeia

**You looked away while the agent worked. Can you still pick up where you left off?**

[中文首页](README.zh-CN.md) · **[研究长文：AI 改完以后，我还能接着改吗？](next-move.zh-CN.md)**

Akribeia is a one-person research project about staying able to understand and steer a project while an AI agent works on it. The two experiments below run independently.

The article starts with a rewrite of this repository. It then compares three ways to select the same 78 records. Change one filter and one version misses 204 records. The counts are reproducible. We do not yet know whether the intervention helps a person understand the project.

## During the work: keep a move open

Tell the agent one change you still want to make yourself. It tries that move on the original and on the candidate before choosing an implementation. It ships today's change **without applying the rehearsal**.

From this checkout, load the [skill](skill/keep-move/SKILL.md) for one OMP run:

```sh
omp --no-session --skill ./skill/keep-move -p '留一步，演示换类别。今天只看 A。'
```

Replace `换类别` (switch categories) with `排除整份文件` (exclude entire files). Compare what you get to take away. [Try the next change without the agent](next-move.zh-CN.md#亲手试一次), or reproduce the comparisons with Python 3 alone:

```sh
python3 skill/keep-move/replay.py
```

For real work, pass the absolute path of `skill/keep-move` to `omp --skill` and say “留一步” followed by the move to preserve. In a [mid-task comparison](next-move.zh-CN.md#在任务中途补充一个条件), OMP revised its recommendation both with and without the skill. This is an instruction, not an enforcement hook. Do not combine it with the delivery experiment in the same task.

## At delivery: predict before seeing the answer

The [preregistered study](theory.zh-CN.md) asks whether predicting a change before reading the agent's summary helps more than reading the summary alone. The [study skill](skill/theory-check/SKILL.md) does not change how the agent works during the task.

1. At the start of a task, tell the agent "这次用 theory-check" ("use theory-check this time"). It first quizzes you with 3 questions on the previous change. That score is the data for both claims.
2. The agent does the task as usual.
3. At delivery, the change is randomly assigned. Arm A shows the summary at once. Arm B asks 3 questions first, then shows the answers and the summary.
4. Say "汇总" ("summary") to see the results.

The questions operationalize three abilities described by Peter Naur in *Programming as Theory Building* (1985): relating the program to the world, explaining its design, and responding to a new request for change.

Install:

- Claude Code: `ln -s "$(pwd)/skill/theory-check" ~/.claude/skills/theory-check`
- OMP: run `omp --skill ./skill/theory-check` from this checkout for one session.

The log is `~/.local/share/akribeia/theory-check.jsonl`, outside every repository.

Preregistered on 2026-12-25. The decision requires at least 10 complete pairs with delayed scores. Rehearsals from the other prototype do not count.

## Previous version

The earlier project kept a detailed ledger. Its maintainer still struggled to explain what the project was doing. The original work is preserved in [`v0-archive`](https://github.com/iridyne/akribeia/tree/v0-archive). See [what held up and what did not](theory.zh-CN.md#7-上一版留下的).

## License

MIT
