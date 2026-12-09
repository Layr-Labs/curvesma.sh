#!/usr/bin/env python3
"""Interpret the listed AArch64 checkpoint instructions, in isolation.

Run inside a no-network container. The interpreter checks exact logical
equivalence, instruction paths, and hostile marker/equality boundaries.
It deliberately does not execute generated code on the host.
"""

from collections import Counter
from pathlib import Path
import random
import re

ASM = Path(__file__).parent / "kernels" / "checkpoint_mid_first.s"
MASK = (1 << 64) - 1


def parse(name):
    lines = ASM.read_text().splitlines()
    start = lines.index(name + ":") + 1
    stop = next((i for i in range(start, len(lines)) if lines[i].strip().startswith(".globl ")), len(lines))
    ops, labels = [], {}
    for raw in lines[start:stop]:
        line = raw.split("/*", 1)[0].split("//", 1)[0].strip()
        if not line or line.startswith("*") or line.startswith(".text") or line.startswith(".p2align"):
            continue
        if line.endswith(":"):
            labels[line[:-1].lower()] = len(ops)
        else:
            ops.append(line.lower())
    return ops, labels


def execute(name, fp, cp, length):
    ops, labels = parse(name)
    reg = {"x14": fp[0], "x16": fp[1], "x17": fp[2], "x25": length,
           "x26": 0, "x27": 40,
           "x18": MASK, "x19": MASK, "x22": MASK, "x21": 0x12345678}
    memory = [cp[1], cp[0], cp[2]]  # physical slot order K2,K0,K3
    pc, count, z = 0, 0, False
    cycle_label = ".lcycle" if name == "checkpoint_mid_first" else ".lbaseline_cycle"
    while True:
        assert 0 <= pc < len(ops), (name, pc)
        ins = ops[pc]
        pc += 1
        if ins == "ret":
            logical_cp = (memory[1], memory[0], memory[2])
            return (pc - 1 == labels[cycle_label]), logical_cp, count, reg
        count += 1
        if ins.startswith("ldr ") or ins.startswith("str "):
            m = re.fullmatch(r"(ldr|str) (x\d+), \[x26(?:, #(\d+))?\]", ins)
            assert m, ins
            op, r, off = m.groups()
            slot = int(off or 0) // 8
            if op == "ldr":
                reg[r] = memory[slot]
            else:
                memory[slot] = reg[r]
        elif ins.startswith("ldp ") or ins.startswith("stp "):
            m = re.fullmatch(r"(ldp|stp) (x\d+), (x\d+), \[x26(?:, #(\d+))?\]", ins)
            assert m, ins
            op, a, b, off = m.groups()
            slot = int(off or 0) // 8
            if op == "ldp":
                reg[a], reg[b] = memory[slot:slot + 2]
            else:
                memory[slot:slot + 2] = [reg[a], reg[b]]
        elif ins.startswith("cmp "):
            a, b = re.fullmatch(r"cmp (x\d+), (x\d+)", ins).groups()
            z = reg[a] == reg[b]
        elif ins.startswith("ccmp "):
            a, b = re.fullmatch(r"ccmp (x\d+), (x\d+), #0, eq", ins).groups()
            z = z and reg[a] == reg[b]
        elif ins == "tst x25, #63":
            z = length & 63 == 0
        elif ins.startswith("b."):
            cond, dest = re.fullmatch(r"b\.(eq|ne) (\.l\w+)", ins).groups()
            if z == (cond == "eq"):
                pc = labels[dest]
        else:
            raise AssertionError(ins)
        assert count <= 12, (name, fp, cp, length)


def check(fp, cp, length, paths):
    fast = execute("checkpoint_mid_first", fp, cp, length)
    base = execute("checkpoint_mid_baseline", fp, cp, length)
    expected_cycle = fp == cp
    expected_cp = cp if expected_cycle or length & 63 else fp
    assert fast[:2] == base[:2] == (expected_cycle, expected_cp), (fp, cp, length, fast, base)
    assert fast[3]["x21"] == base[3]["x21"] == 0x12345678
    assert all(fast[3][r] == base[3][r] == v for r, v in zip(("x14", "x16", "x17", "x25", "x27"), (*fp, length, 40)))
    # Stored words are charged independently, exactly twice on the write path.
    stored = int(not expected_cycle and length & 63 == 0) * 2
    assert base[2] == (6 if expected_cycle else 8) + stored
    assert fast[2] == (7 if expected_cycle else 9 if fp[1] == cp[1] else 5) + stored
    paths[("cycle" if expected_cycle else "first-word match" if fp[1] == cp[1] else "ordinary", bool(stored))] += 1


def main():
    rng = random.Random(0xC0FFEE)
    paths = Counter()
    fp_edge = [0, 1, (1 << 20) - 1, 1 << 20, (1 << 63) - 1, 1 << 63, MASK]
    top_edge = [0, 1, (1 << 63) - 2, (1 << 63) - 1]
    lengths = [0, 1, 63, 64, 65, 127, 128, MASK]
    # Every exact-equality position and the stale-marker case, including
    # first-word equality with a mismatch in only limb 2 or only limb 3.
    for low in fp_edge:
        for mid in fp_edge:
            for top in top_edge:
                fp = (low, mid, top)
                alternatives = [fp, (low ^ 1, mid, top), (low, mid ^ 1, top),
                                (low, mid, top ^ 1), (low, mid ^ 1, top ^ 1),
                                (low, mid, MASK)]
                for cp in alternatives:
                    for length in lengths:
                        check(fp, cp, length, paths)
    # Random full-width values, forcing each equality/mismatch class.
    for _ in range(25000):
        fp = (rng.getrandbits(64), rng.getrandbits(64), rng.getrandbits(63))
        mode = rng.randrange(5)
        cp = list(fp)
        if mode == 0:
            cp[0] ^= 1 << rng.randrange(64)
        elif mode == 1:
            cp[1] ^= 1 << rng.randrange(64)
        elif mode == 2:
            cp[2] ^= 1 << rng.randrange(64)
        elif mode == 3:
            cp[2] = MASK
        check(fp, tuple(cp), rng.getrandbits(64), paths)
    assert all(paths[k] for k in (("ordinary", False), ("ordinary", True),
                                  ("first-word match", False), ("first-word match", True),
                                  ("cycle", False)))
    print("K2-first checkpoint path: 5 ordinary, 9 first-word false match, 7 exact cycle instructions")
    print("optional checkpoint write: 2 separately metered instructions")
    print("baseline: 8 ordinary or false-match, 6 exact cycle instructions")
    print(f"equivalence: PASS over {sum(paths.values())} boundary/random cases; paths {dict(paths)}")


if __name__ == "__main__":
    main()
