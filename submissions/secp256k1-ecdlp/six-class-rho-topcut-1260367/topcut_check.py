#!/usr/bin/env python3
"""Interpret isolated AArch64 loops and test omitted top-borrow boundaries.

Run only in the no-network Docker container. It uses this package's AArch64
interpreter against its shipped field assembly. It never runs candidate code
on the host.
"""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import random
import runpy
import sys

ROOT = Path(__file__).parent
saved_stdin = sys.stdin
sys.stdin = StringIO('{"toy":false,"production_checks":0,"kernels":false}')
with redirect_stdout(StringIO()):
    e = runpy.run_path(str(ROOT / "experiment.py"))
sys.stdin = saved_stdin

MASK = (1 << 256) - 1
LO192 = (1 << 192) - 1
C0 = (1 << 32) + 977
P = (1 << 256) - C0
limbs = e["_limbs"]
a64_load, a64_run = e["a64_load"], e["a64_run"]


def runner(text, name, ninputs):
    prog, labels = a64_load(text)
    def call(*args):
        assert len(args) == ninputs
        mem = {}
        ptr = [0x2000, 0x3000, 0x4000]
        for i, v in enumerate(args):
            for j, limb in enumerate(limbs(v)):
                mem[ptr[i] + 8 * j] = limb
        a64_run(prog, labels, name,
                {"x0": 0x1000, "x1": ptr[0], "x2": ptr[1], "x3": ptr[2], "sp": 0x90000}, mem)
        return sum(mem[0x1000 + 8 * i] << (64 * i) for i in range(4))
    return call


def sub_formula(a, b):
    d = (a - b) & MASK
    correction = C0 if a < b else 0
    full = (d - correction) & MASK
    top_borrow = bool(correction and (d & LO192) < correction)
    shortcut = (full + (1 << 192 if top_borrow else 0)) & MASK
    return shortcut, full, top_borrow


def sub2_formula(a, b, c):
    d1 = (a - b) & MASK
    b1 = a < b
    d2 = (d1 - c) & MASK
    b2 = d1 < c
    correction = (b1 + b2) * C0
    assert d2 >= correction  # exclude the pre-existing final-borrow failure
    full = (d2 - correction) & MASK
    top_borrow = bool(correction and (d2 & LO192) < correction)
    shortcut = (full + (1 << 192 if top_borrow else 0)) & MASK
    return shortcut, full, top_borrow


def main():
    loops = (ROOT / "kernels/secp_loops.s").read_text()
    tests = (ROOT / "kernels/secp_tests.s").read_text()
    sub2 = (ROOT / "kernels/sub2_topcut.s").read_text()
    counts = e["_asm_counts"](loops)
    assert counts["pass1"]["loop_iteration_max"] == 104
    assert counts["pass2"]["loop_iteration_max"] == 461
    assert counts["pass1"]["loops"][0]["inner_branches"] == 0
    assert counts["pass2"]["loops"][0]["inner_branches"] == 0
    print("batch loops: pass1=104, pass2=461; both single-block")
    batch = e["asm_exec_check"](loops, sizes=(2, 3, 5, 9, 17))
    assert batch["mismatches"] == 0
    print("production-point batch interpreter: PASS", batch["walks_checked"], "walks")

    sub = runner(tests, "t_sub", 2)
    sub2_call = runner(sub2, "t_sub2_topcut", 3)
    rr = random.Random(20261209)
    nsub = nsub2 = rare_sub = rare_sub2 = 0
    for _ in range(2000):
        a, b = rr.getrandbits(256), rr.randrange(P)
        got = sub(a, b)
        want, full, rare = sub_formula(a, b)
        assert got == want and (got % P == (a - b) % P if not rare else got != full)
        nsub += 1
        rare_sub += rare
        a, b, c = rr.getrandbits(256), rr.randrange(P), rr.randrange(P)
        got = sub2_call(a, b, c)
        want, full, rare = sub2_formula(a, b, c)
        assert got == want and (got % P == (a - b - c) % P if not rare else got != full)
        nsub2 += 1
        rare_sub2 += rare
    assert rare_sub == rare_sub2 == 0

    # Force the exact transition at low192 = C0 and at low192 = 2*C0.
    for high in (1, 2, (1 << 64) - 1):
        for low in (0, 1, C0 - 1, C0, C0 + 1):
            d = (high << 192) + low
            a, b = 0, (-d) & MASK
            assert b < P
            got = sub(a, b)
            want, full, rare = sub_formula(a, b)
            assert got == want and rare == (low < C0)
            assert (got != full) == rare
            nsub += 1
        for low in (0, 1, C0 - 1, C0, C0 + 1, 2 * C0 - 1, 2 * C0, 2 * C0 + 1):
            d = (high << 192) + low
            # One-borrow construction: first raw subtraction wraps, second does not.
            a, c = 0, 1
            b = (-d - c) & MASK
            assert b < P
            got = sub2_call(a, b, c)
            want, full, rare = sub2_formula(a, b, c)
            assert got == want and rare == (low < C0)
            assert (got != full) == rare
            nsub2 += 1
            # Two-borrow construction: D1=C0+1, then subtract large C.
            d1 = C0 + 1
            b = (-d1) & MASK
            c = ((1 << 256) + d1 - d) & MASK
            assert b < P and c < P
            got = sub2_call(a, b, c)
            want, full, rare = sub2_formula(a, b, c)
            assert got == want and rare == (low < 2 * C0)
            assert (got != full) == rare
            nsub2 += 1
    print(f"sub: {nsub} random/boundary cases; sub2: {nsub2}; exact rare-boundary behavior PASS")


if __name__ == "__main__":
    main()
