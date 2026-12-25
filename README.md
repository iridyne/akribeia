# Akribeia

**AI changes code faster than a person can follow. When you did not write the code, how do you keep your theory of the project?**

A theory is your hold on a program: you can use it to explain and change the program, not just remember its code (Naur 1985).

This repository is a one-person, theory-level research prototype. It contains a theory, an experiment that can refute it, and a skill to run the experiment.

中文：[README.zh-CN.md](README.zh-CN.md) (primary; the detailed theory is in Chinese: [theory.zh-CN.md](theory.zh-CN.md))

## Theory

Peter Naur, *Programming as Theory Building* (1985), makes two points. To understand a program is to have its theory. A theory cannot be rebuilt from documentation alone. When AI writes the code, the person receives only a diff, a summary, and docs. Two claims follow:

1. If you only read the AI's delivery summary, your theory of the project goes stale.
2. If you predict the change before you see the answer, your theory stays fresher.

## Prototype: theory-check

1. At the start of a task, tell the agent "这次用 theory-check" ("use theory-check this time"). It first quizzes you with 3 questions on the previous change. That score is the data for both claims.
2. The agent does the task as usual.
3. At delivery, the change is randomly assigned. Arm A shows the summary at once. Arm B asks 3 questions first, then shows the answers and the summary.
4. Say "汇总" ("summary") to see the results.

Each question maps to one of Naur's three abilities: what happens now, why it was built this way, and where the next change would go.

Install:

- Claude Code: `ln -s "$(pwd)/skill/theory-check" ~/.claude/skills/theory-check`
- OMP: add the absolute path of this repository's `skill` directory to `skills.customDirectories` in `config.yml`.

The log is `~/.local/share/akribeia/theory-check.jsonl`, outside every repository.

## Status

Preregistered on 2026-12-25. Data collection has started. The claims are judged after at least 20 tasks (10 pairs).

## Previous version

The previous version tuned the AI side and learned two things. A rule written for the AI cannot govern what happens before the AI reads it. Changing a tool's interface works better than changing the prompt. Then the bottleneck turned out to be on the human side: the ledger was complete, and the maintainer still could not say what the project was doing. All of it is preserved under the tag [`v0-archive`](https://github.com/iridyne/akribeia/tree/v0-archive).

## License

MIT
