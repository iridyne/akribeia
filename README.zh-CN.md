# Akribeia

**AI 改代码比人跟得快。代码不是你写的时候，你怎么保住自己对项目的理论？**

理论是一种对项目的掌握，区别在于能拿来解释和修改，而不只是记得代码（Naur 1985）。

本仓库是一个人的、理论层面的研究原型，包含三样东西：一个理论、一个可以被推翻的实验、一个用来做实验的技能。

English: [README.md](README.md)

## 理论

Peter Naur 在 1985 年的 *Programming as Theory Building* 中提出两点：懂一个程序，就是对它有理论；理论不能只靠文档重建。AI 写代码后，人拿到的只有 diff、总结和文档。由此得到两个主张：

1. 只读 AI 的交付总结，你对项目的理论会过时。
2. 交付时先自己预测、再看答案，理论保持得更好。

页码引文、测法、失败条件和局限见 [theory.zh-CN.md](theory.zh-CN.md)。

## 原型：theory-check

用法：

1. 开始一项任务时，对 AI 说"这次用 theory-check"。它会先考上一次改动的 3 道题；这次的分数就是检验两个主张用的数据。
2. AI 照常做任务。
3. 交付时随机分组：A 组直接看总结；B 组先答 3 道题，再看答案和总结。
4. 说"汇总"，看结果。

三道题各对应 Naur 说的一种能力：改完会发生什么、为什么这样改、下一步要改哪里。

安装：

- Claude Code：`ln -s "$(pwd)/skill/theory-check" ~/.claude/skills/theory-check`
- OMP：把本仓库 `skill` 目录的绝对路径加进 `config.yml` 的 `skills.customDirectories`。

记录写在 `~/.local/share/akribeia/theory-check.jsonl`，不进任何仓库。

## 现状

2026-12-25 预注册，开始收数。至少 20 次任务（10 对）后判定。

## 上一版

上一版先调 AI 一侧，学到两件事：写给 AI 的规则管不到它读规则之前发生的事；改工具接口比改提示词有效。随后发现瓶颈在人这边：账本记得很全，我自己却说不清项目在做什么。上一版全部内容在标签 [`v0-archive`](https://github.com/iridyne/akribeia/tree/v0-archive)。留下的结论和被推翻的结论见 [theory.zh-CN.md](theory.zh-CN.md) 第 7 节。

## 许可

MIT
