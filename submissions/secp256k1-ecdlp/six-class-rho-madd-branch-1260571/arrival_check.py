#!/usr/bin/env python3
"""Check the counted AArch64 arrival snippets without running native code.

Run inside the benchmark's isolated, credential-free Docker environment. This
interpreter executes only the instructions present in kernels/arrival_f1.s.
It also exercises the deliberately exceptional sign interval explicitly.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ASM = ROOT / "kernels" / "arrival_f1.s"
MASK = (1 << 64) - 1
P = (1 << 256) - (1 << 32) - 977
R = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
C0 = (1 << 32) + 977
BETA = int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee", 16)
G = (1 << 384) * BETA // P
BAD_START = (P + 1) // 2
BAD_END = 1 << 255
BAD_WIDTH = BAD_END - BAD_START


def limbs(value: int, n: int = 4) -> list[int]:
    return [(value >> (64 * i)) & MASK for i in range(n)]


def snippet(label: str) -> list[tuple[str, list[str]]]:
    lines = ASM.read_text().splitlines()
    start = lines.index(label + ":") + 1
    result: list[tuple[str, list[str]]] = []
    for line in lines[start:]:
        line = line.split("/*", 1)[0].strip()
        if line.startswith(".size " + label):
            break
        if not line or line.startswith("//"):
            continue
        if line.endswith(":"):
            result.append(("label", [line[:-1].lower()]))
        elif line == "ret":
            result.append(("ret", []))
        else:
            opcode, operands = line.split(None, 1)
            result.append((opcode.lower(), [op.strip().lower() for op in operands.split(",")]))
    else:
        raise AssertionError(f"missing size directive after {label}")
    return result


def execute(program: list[tuple[str, list[str]]], initial: dict[str, int]) -> tuple[dict[str, int], dict[str, int], int]:
    regs = {f"x{i}": 0 for i in range(31)}
    regs.update(initial)
    flags = {"c": 1, "z": 0}
    labels = {ops[0]: i for i, (op, ops) in enumerate(program) if op == "label"}
    pc = 0
    count = 0

    def subtract(dest: str, a: str, b: str, borrow: int) -> None:
        raw = regs[a] - regs[b] - borrow
        regs[dest] = raw & MASK
        flags["c"] = int(raw >= 0)
        flags["z"] = int(regs[dest] == 0)

    while pc < len(program):
        opcode, ops = program[pc]
        pc += 1
        if opcode == "label":
            continue
        if opcode == "ret":
            return regs, flags, count
        count += 1
        if opcode == "umulh":
            dest, a, b = ops
            regs[dest] = (regs[a] * regs[b]) >> 64
        elif opcode == "madd":
            dest, a, b, acc = ops
            regs[dest] = (regs[a] * regs[b] + regs[acc]) & MASK
        elif opcode == "add":
            if len(ops) == 3:
                dest, a, b = ops
                rhs = int(b[1:], 0) if b.startswith("#") else regs[b]
            else:
                dest, a, b, shift = ops
                assert shift.startswith("lsl #")
                rhs = regs[b] << int(shift[5:])
            regs[dest] = (regs[a] + rhs) & MASK
        elif opcode == "mov":
            dest, source = ops
            regs[dest] = regs[source]
        elif opcode == "asr":
            dest, source, shift = ops
            value = regs[source]
            signed = value if value < (1 << 63) else value - (1 << 64)
            regs[dest] = (signed >> int(shift.removeprefix("#"))) & MASK
        elif opcode == "eor":
            dest, a, b, shift = ops
            assert shift.startswith("lsr #")
            regs[dest] = regs[a] ^ (regs[b] >> int(shift[5:]))
        elif opcode == "cmp":
            a, b = ops
            raw = regs[a] - regs[b]
            flags["c"] = int(raw >= 0)
            flags["z"] = int(raw == 0)
        elif opcode == "subs":
            dest, a, b = ops
            subtract(dest, a, b, 0)
        elif opcode == "sbcs":
            dest, a, b = ops
            subtract(dest, a, b, 1 - flags["c"])
        elif opcode == "sbc":
            dest, a, b = ops
            saved = dict(flags)
            subtract(dest, a, b, 1 - flags["c"])
            flags = saved
        elif opcode == "tbz":
            a, bit, target = ops
            if not (regs[a] & (1 << int(bit.removeprefix("#")))):
                pc = labels[target]
        elif opcode == "tbnz":
            a, bit, target = ops
            if regs[a] & (1 << int(bit.removeprefix("#"))):
                pc = labels[target]
        elif opcode == "cbz":
            a, target = ops
            if regs[a] == 0:
                pc = labels[target]
        elif opcode == "b":
            (target,) = ops
            pc = labels[target]
        elif opcode == "b.ne":
            (target,) = ops
            if not flags["z"]:
                pc = labels[target]
        elif opcode == "b.lo":
            (target,) = ops
            if not flags["c"]:
                pc = labels[target]
        elif opcode == "and":
            dest, a, immediate = ops
            regs[dest] = regs[a] & int(immediate.removeprefix("#"), 0)
        elif opcode == "tst":
            a, immediate = ops
            flags["z"] = int((regs[a] & int(immediate.removeprefix("#"), 0)) == 0)
        elif opcode == "csel":
            dest, yes, no, condition = ops
            assert condition == "ne"
            regs[dest] = regs[yes] if not flags["z"] else regs[no]
        else:
            raise AssertionError(f"unexpected instruction: {opcode} {ops}")
    raise AssertionError("snippet fell through without RET")


def test_f1(program: list[tuple[str, list[str]]]) -> int:
    counts = Counter(op for op, _ in program if op != "ret")
    assert counts == {"umulh": 4, "madd": 4, "add": 3}, counts
    assert len(program) == 12

    edge = {0, 1, P - 1, P, (1 << 256) - 1, C0, 1 << 192}
    for i in range(4):
        edge.update({1 << (64 * i), ((1 << 64) - 1) << (64 * i)})
    # Force x, beta*x and beta^2*x close in the integer representation.
    for a, b in ((1, BETA), (BETA, pow(BETA, 2, P)), (1, pow(BETA, 2, P))):
        inv = pow((a - b) % P, -1, P)
        for delta in range(-128, 129):
            edge.add((inv * delta) % P)
    beta_inv = pow(BETA, -1, P)
    for delta in range(0, 129):
        edge.add((beta_inv * delta) % P)
        edge.add((beta_inv * (P - 1 - delta)) % P)

    rng = random.Random(0xF101A64)
    samples = sorted(edge) + [rng.randrange(P) for _ in range(20_000)]
    G_limbs = limbs(G, 6)
    worst_omitted_carry = 0
    for x in samples:
        init = {f"x{14+i}": v for i, v in enumerate(limbs(x))}
        init.update({f"x{6+i}": G_limbs[i] for i in range(1, 6)})
        regs, _, count = execute(program, init)
        assert count == 11
        fused = regs["x18"]
        old = sum(
            ((limbs(x)[i] * G_limbs[5 - i]) & MASK)
            + ((limbs(x)[i] * G_limbs[4 - i]) >> 64)
            for i in range(4)
        ) & MASK
        assert fused == old, (x, fused, old)
        exact_bits = (x * G >> 320) & MASK
        omitted_carry = (exact_bits - fused) & MASK
        assert omitted_carry <= 14, (x, omitted_carry)
        worst_omitted_carry = max(worst_omitted_carry, omitted_carry)
    print(f"F1: {len(samples)} edge/near-tie/random inputs; 11-instruction arithmetic body; max omitted carry {worst_omitted_carry}")
    return len(samples)


def test_sign(batch_program: list[tuple[str, list[str]]], program: list[tuple[str, list[str]]]) -> int:
    batch_counts = Counter(op for op, _ in batch_program if op not in ("label", "ret"))
    assert batch_counts == {"add": 2, "asr": 1}, batch_counts
    counts = Counter(op for op, _ in program if op not in ("label", "ret"))
    assert counts == {"tbnz": 1, "eor": 1, "cbz": 3, "and": 2, "add": 4,
                      "b": 2, "subs": 1, "sbcs": 2, "sbc": 1, "cmp": 3,
                      "b.ne": 2, "b.lo": 1}, counts
    assert BAD_WIDTH == (C0 - 1) // 2 == (1 << 31) + 488

    edge = set()
    for center in (1, BAD_START, BAD_END, P - 1):
        edge.update(y for d in range(-256, 257) if 1 <= (y := center + d) < P)
    for i in range(4):
        edge.update(y for y in (1 << (64 * i), (1 << (64 * i)) - 1) if 1 <= y < P)
    rng = random.Random(0x5169A64)
    samples = sorted(edge) + [rng.randrange(1, P) for _ in range(20_000)]
    corrected_boundary = 0
    slab_seen = 0
    path_counts: Counter[int] = Counter()
    for y in samples:
        init = {f"x{14+i}": v for i, v in enumerate(limbs(y))}
        init.update({"x4": 0x100000, "x12": P & MASK, "x13": MASK, "x19": 2})
        init, _, batch_count = execute(batch_program, init)
        assert batch_count == 3
        assert init["x23"] == init["x4"] + 256
        assert init["x24"] == BAD_START & MASK
        regs, _, count = execute(program, init)
        k = sum(regs[f"x{14+i}"] << (64 * i) for i in range(4))
        top_sign = y >= BAD_END
        true_sign = y >= BAD_START
        assert k == min(y, P - y), y
        assert regs["x20"] == (k & ((1 << 20) - 1))
        distinguished = limbs(k)[1] == 0
        slab = limbs(y)[3] == (1 << 63) - 1
        slab_seen += slab
        if distinguished:
            assert count <= 18
        else:
            assert regs["x21"] == init["x4"] + 256 * true_sign + ((k & ((1 << 20) - 1)) << 9) + (2 << 6)
            assert count == (9 if top_sign else 8) if not slab else count <= 18
        path_counts[count] += 1
        assert (top_sign != true_sign) == (BAD_START <= y < BAD_END), y
        if top_sign != true_sign:
            corrected_boundary += 1
            assert slab

    # At most three x-roots for y^2-7. This upper-bounds cold-path work
    # conditional on uniform/pseudorandom point arrivals; correctness is exact.
    upper = 3 * (1 << 192) * (1 << 128) / (R - 1)
    assert upper < 2**66
    assert max(path_counts) <= 18
    print(f"sign+table: {len(samples)} edge/random inputs; path counts {dict(sorted(path_counts.items()))}; {slab_seen} slab, {corrected_boundary} corrected boundary")
    print(f"cold slab y3=2^63-1; max 18 instructions (9 surcharge); <2^128 arrivals expected cold count <2^{math.log2(upper):.3f} under H1")
    return len(samples)


def main() -> None:
    f1 = snippet("arrival_f1_core")
    batch = snippet("arrival_batch_constants")
    sign = snippet("arrival_sign_table_core")
    test_f1(f1)
    test_sign(batch, sign)
    print("ARRIVAL CHECK: PASS")


if __name__ == "__main__":
    main()
