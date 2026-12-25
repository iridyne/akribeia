"""复算《AI 改完以后，我还能接着改吗？》。只用文末的六组汇总。

python3 replay.py             # 复算对照和反例
python3 -i replay.py 换类别   # 准备摘要，再试 ask(v, 'A+T')
"""

# 有停止标记、文件数、A 条数、T 条数。每组内所有文件的 A/T 有无相同。
GROUPS = (
    (True, 45, 70, 373),
    (True, 7, 8, 0),
    (True, 35, 0, 198),
    (True, 25, 0, 0),
    (False, 70, 0, 204),
    (False, 108, 0, 0),
)

FIELDS = {
    "A": ("A", "A_files"),
    "T": ("T", "T_files"),
    "A+T": ("A", "A_files", "T", "T_files", "both_files"),
    "noT": ("A_noT", "A_files", "both_files"),
}
CHANGES = {"换类别": ("T", "A+T"), "排除整份文件": ("noT",)}


def ask(v, move):
    """只读传入的摘要。缺数时返回 None，不能用完整输入代答。"""
    if move not in FIELDS:
        raise ValueError("可选操作：A、T、A+T、noT（排除含 T 的文件再选 A）")
    try:
        if move == "A+T":
            return v["A"] + v["T"], v["A_files"] + v["T_files"] - v["both_files"]
        if move == "noT":
            return v["A_noT"], v["A_files"] - v["both_files"]
        rows, files = FIELDS[move]
        return v[rows], v[files]
    except KeyError:
        return None


def _counts(groups):
    v = dict(A=0, A_files=0, T=0, T_files=0, both_files=0, A_noT=0)
    for _, files, a, t in groups:
        v["A"] += a
        v["T"] += t
        if t:
            v["T_files"] += files
        if a:
            v["A_files"] += files
            if t:
                v["both_files"] += files
            else:
                v["A_noT"] += a
    return v


def _plans(full):
    # 只留 A 行时，原文件是否有 T 的标记也随之丢失。
    yield "只留 A 行", _counts((m, n, a, 0) for m, n, a, _ in GROUPS if a)
    yield "预筛文件", _counts(group for group in GROUPS if group[0])
    yield "全部文件", full


def keep(*moves):
    """今天只选 A。用指定的下一步筛选方案，不切换今天的选择。"""
    full = _counts(GROUPS)
    wanted = {m: ask(full, m) for m in ("A", *moves)}
    for plan, counts in _plans(full):
        # 试人能带走的那份摘要，不在更多的数据上代他答题。
        v = {k: counts[k] for m in wanted for k in FIELDS[m]}
        if all(ask(v, m) == answer for m, answer in wanted.items()):
            return plan, v
    raise AssertionError("连完整输入生成的摘要也无法完成指定操作")


def _replay():
    expected = {
        "只留 A 行": ((78, 52), (0, 0), (78, 52), (78, 52)),
        "预筛文件": ((78, 52), (571, 80), (649, 87), (8, 7)),
        "全部文件": ((78, 52), (775, 150), (853, 157), (8, 7)),
    }
    print("准备方式：A、T、A+T、noT（条数，文件数）")
    full = _counts(GROUPS)
    for plan, counts in _plans(full):
        answers = tuple(ask(counts, m) for m in FIELDS)
        assert answers == expected[plan], (plan, answers)
        print(plan, *answers)

    plan, today = keep()
    assert (plan, today) == ("只留 A 行", {"A": 78, "A_files": 52})
    assert ask(today, "noT") is None
    plan, switch = keep(*CHANGES["换类别"])
    assert plan == "全部文件" and ask(switch, "A+T") == (853, 157)
    assert ask(switch, "A") == (78, 52) and ask(switch, "T") == (775, 150)
    assert ask(switch, "noT") is None
    plan, exclude = keep(*CHANGES["排除整份文件"])
    assert ask(exclude, "A") == (78, 52)
    assert plan == "预筛文件" and ask(exclude, "noT") == (8, 7)
    assert ask(exclude, "A+T") is None and ask(exclude, "T") is None
    assert keep("T", "A+T", "noT") == ("全部文件", full)

    # 固定五项计数，重新分配前两组中的 A。每个含 A 的文件至少一条。
    a, files = switch["A"], switch["A_files"]
    mixed = switch["both_files"]
    solo = files - mixed
    possible = []
    for i in range(a + 1):
        if i < solo or a - i < mixed:
            continue
        other = _counts(((True, mixed, a - i, GROUPS[0][3]), (True, solo, i, 0), *GROUPS[2:]))
        assert switch.items() <= other.items() and ask(other, "noT") == (i, solo)
        possible.append(i)
    assert possible == list(range(7, 34))
    print(f"同一份五项摘要：排除含 T 的文件后可能剩 {min(possible)}–{max(possible)} 条，共 {len(possible)} 种。")

    # 反过来排除含 A 的文件：六项摘要没存这个条数，须从分组计算。
    t_only = sum(t for _, _, a, t in GROUPS if not a)
    assert (t_only, full["T_files"] - mixed) == (402, 105)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        from argparse import ArgumentParser

        parser = ArgumentParser(description="今天固定看 A。只指定以后要做的修改。")
        parser.add_argument("changes", choices=CHANGES, nargs="+")
        changes = parser.parse_args().changes
        moves = [m for change in changes for m in CHANGES[change]]
        plan, v = keep(*moves)
        print(f"{plan}。今天只看 A：{ask(v, 'A')}（条数，文件数）。")
        print(f"这份 v 已核对：{'、'.join(changes)}（{'、'.join(moves)}）。")
        print(f"v = {v}")
    elif not sys.flags.interactive:
        _replay()
