from __future__ import annotations

import itertools
import random
import sys
from pathlib import Path

MASK = (1 << 64) - 1
name = sys.argv[1] if len(sys.argv) > 1 else "decision11"
lines = (Path(__file__).parent / "kernels" / (name + ".s")).read_text().splitlines()
ops = []
labels = {}
for line in lines:
    line = line.split("/*", 1)[0].split("//", 1)[0].strip()
    if not line or line.startswith(".") or line.startswith("*"):
        continue
    if line.endswith(":"):
        labels[line[:-1]] = len(ops)
    elif line.split()[0].lower() in {"cmp", "ccmp", "subs", "neg", "b.hi", "b.lo", "b.ls", "sub", "mov", "csel", "b", "ret"}:
        op, _, args = line.partition(" ")
        ops.append((op.lower(), [a.strip() for a in args.split(",")]))


def run(vals: tuple[int, int, int]) -> tuple[int | None, int]:
    regs = {"x17": vals[0], "x18": vals[1], "x20": vals[2], "x19": None, "x21": None,
            "x22": None, "x27": 40}
    pc = labels["_" + name]
    cmp_result = 0
    count = 0
    while True:
        op, args = ops[pc]
        pc += 1
        if op == "ret":
            return (None if pc - 1 == labels["Lfallback"] else regs["x19"]), count
        count += 1
        if op == "cmp":
            rhs = int(args[1][1:]) if args[1].startswith("#") else regs[args[1]]
            cmp_result = regs[args[0]] - rhs
        elif op == "ccmp":
            assert args[2:] == ["#0", "hi"]
            cmp_result = regs[args[0]] - regs[args[1]] if cmp_result > 0 else 0
        elif op == "subs":
            cmp_result = regs[args[1]] - regs[args[2]]
            regs[args[0]] = cmp_result & MASK
        elif op == "neg":
            regs[args[0]] = -regs[args[1]] & MASK
        elif op == "sub":
            regs[args[0]] = (regs[args[1]] - regs[args[2]]) & MASK
        elif op == "mov":
            regs[args[0]] = int(args[1][1:])
        elif op == "csel":
            assert args[3] == "lo"
            regs[args[0]] = regs[args[1]] if cmp_result < 0 else regs[args[2]]
        elif op == "b.hi":
            if cmp_result > 0:
                pc = labels[args[0]]
        elif op == "b.lo":
            if cmp_result < 0:
                pc = labels[args[0]]
        elif op == "b.ls":
            if cmp_result <= 0:
                pc = labels[args[0]]
        elif op == "b":
            pc = labels[args[0]]
        else:
            raise AssertionError(op)


def expected(vals: tuple[int, int, int]) -> int | None:
    order = sorted(range(3), key=lambda i: vals[i])
    return order[0] if vals[order[1]] - vals[order[0]] > 40 else None


cases = 0
worst = 0
hist = {}
def check(vals: tuple[int, int, int]) -> None:
    global cases, worst
    got, n = run(vals)
    assert got == expected(vals), (vals, got, expected(vals))
    bound = {"decision9": 9, "decision10": 10, "decision11": 11, "decision12": 12}[name]
    assert n <= bound, (vals, n)
    worst = max(worst, n)
    hist[n] = hist.get(n, 0) + 1
    cases += 1


boundary = [0, 1, 39, 40, 41, 42, 1000, (1 << 32), MASK - 42, MASK - 41, MASK - 40,
            MASK - 39, MASK - 1, MASK]
for vals in itertools.product(boundary, repeat=3):
    check(vals)
for base in [0, 1, 1000, (1 << 32), MASK - 1000]:
    for d1, d2 in itertools.product(range(0, 44), repeat=2):
        if base + max(d1, d2) <= MASK:
            for vals in set(itertools.permutations((base, base + d1, base + d2))):
                check(vals)
rng = random.Random(20261209)
for _ in range(200_000):
    check(tuple(rng.getrandbits(64) for _ in range(3)))
print(f"PASS cases={cases} worst={worst} path_counts={dict(sorted(hist.items()))}")
