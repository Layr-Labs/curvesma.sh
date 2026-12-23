# Exact-text emulator for mont_mul.s / mont_sqr.s (standalone evidence;
# experiment.py embeds the same texts and emulates them per seed).
# Parses the emitted .s text itself (no parallel schedule) and executes it
# with faithful AArch64 NZCV semantics for every instruction form used:
# mul, umulh, adds, adcs, adc, lsl, lsr, subs, sbcs, ccmp, csel.
# Unknown mnemonics / operand forms are rejected, so the count and the
# semantics checked are exactly those of the shipped text.
#
# Contract checked: mul a=x0-x3 b=x4-x7, sqr a=x0-x3,
# consts p0=x17 p1=x18 p3=x19, output limbs x12 x8 x9 x10 canonical.
# Internal t0..t8 = x13 x14 x15 x16 x12 x8 x9 x10 x11 (documented in the
# generators); snapshots at the first lsl (product end) and first subs
# (condsel start), located in the parsed text, assert the full product
# and T < 2p pre-condsel. All non-input registers start poison-filled,
# so any reliance on zero-initialised registers fails.
import os, random, re

p = 2**256 - 2**224 + 2**192 + 2**96 - 1
MASK = 2**64 - 1
P0, P1, P3 = p & MASK, (p >> 64) & MASK, (p >> 192) & MASK
T_REGS = [13, 14, 15, 16, 12, 8, 9, 10, 11]   # t0..t8
OUT_REGS = [12, 8, 9, 10]
O_REG = 16                                    # final o (t3 reg) pre-condsel

CONDS = {"eq": 0, "ne": 1, "cs": 2, "hs": 2, "cc": 3, "lo": 3, "mi": 4,
         "pl": 5, "vs": 6, "vc": 7, "hi": 8, "ls": 9, "ge": 10,
         "lt": 11, "gt": 12, "le": 13, "al": 14, "nv": 15}
OPS = {name: i for i, name in enumerate(
    ["mul", "umulh", "adds", "adcs", "adc", "lsl", "lsr",
     "subs", "sbcs", "ccmp", "csel"])}

def reg(tok):
    tok = tok.strip()
    if tok == "xzr":
        return 31
    m = re.fullmatch(r"x(\d+)", tok)
    assert m and int(m.group(1)) <= 30, f"bad register {tok!r}"
    return int(m.group(1))

def parse(path):
    prog = []
    for raw in open(path):
        line = raw.split("//")[0].strip()
        if not line or line.startswith(".") or line.endswith(":"):
            continue
        mnemonic, _, rest = line.partition(" ")
        assert mnemonic in OPS, f"unknown mnemonic {mnemonic!r} in {path}"
        args = [a.strip() for a in rest.split(",")]
        op = OPS[mnemonic]
        if mnemonic in ("mul", "umulh", "adds", "adcs", "adc", "subs", "sbcs"):
            assert len(args) == 3
            prog.append((op, reg(args[0]), reg(args[1]), reg(args[2]), 0))
        elif mnemonic in ("lsl", "lsr"):
            assert len(args) == 3 and args[2].startswith("#")
            prog.append((op, reg(args[0]), reg(args[1]), int(args[2][1:]), 0))
        elif mnemonic == "ccmp":
            assert len(args) == 4 and args[1].startswith("#") \
                and args[2].startswith("#") and args[3] in CONDS
            prog.append((op, reg(args[0]), int(args[1][1:]),
                         int(args[2][1:]), CONDS[args[3]]))
        elif mnemonic == "csel":
            assert len(args) == 4 and args[3] in CONDS
            prog.append((op, reg(args[0]), reg(args[1]), reg(args[2]),
                         CONDS[args[3]]))
    return prog

def cond_true(cond, N, Z, C, V):
    return (Z == 1, Z == 0, C == 1, C == 0, N == 1, N == 0, V == 1, V == 0,
            C == 1 and Z == 0, C == 0 or Z == 1, N == V, N != V,
            Z == 0 and N == V, Z == 1 or N != V, True, True)[cond]

def run(prog, regs, snap_at):
    """Execute prog on regs (list of 32, xzr=31 read-only). Returns
    (regs, {index: regs-copy}) with snapshots taken before snap_at idxs."""
    R = regs[:]
    N = Z = C = V = 0
    snaps = {}
    for idx, (op, a, b, c, d) in enumerate(prog):
        if idx in snap_at:
            snaps[idx] = R[:]
        if op == 0:    # mul
            if a != 31: R[a] = (R[b] * R[c]) & MASK
        elif op == 1:  # umulh
            if a != 31: R[a] = (R[b] * R[c]) >> 64
        elif op == 2 or op == 3:  # adds / adcs
            x, y = R[b], R[c]
            s = x + y + (C if op == 3 else 0)
            r = s & MASK
            N, Z, C = r >> 63, int(r == 0), s >> 64
            V = ((x ^ r) & (y ^ r)) >> 63
            if a != 31: R[a] = r
        elif op == 4:  # adc (no flags)
            if a != 31: R[a] = (R[b] + R[c] + C) & MASK
        elif op == 5:  # lsl imm (no flags)
            if a != 31: R[a] = (R[b] << c) & MASK
        elif op == 6:  # lsr imm (no flags)
            if a != 31: R[a] = R[b] >> c
        elif op == 7 or op == 8:  # subs / sbcs: x + ~y + (1 or C)
            x, y = R[b], R[c]
            s = x + (MASK ^ y) + (1 if op == 7 else C)
            r = s & MASK
            N, Z, C = r >> 63, int(r == 0), s >> 64
            V = ((x ^ y) & (x ^ r)) >> 63
            if a != 31: R[a] = r
        elif op == 9:  # ccmp Rn, #imm, #nzcv, cond
            if cond_true(d, N, Z, C, V):
                x = R[a]
                s = x + (MASK ^ b) + 1
                r = s & MASK
                N, Z, C = r >> 63, int(r == 0), s >> 64
                V = ((x ^ b) & (x ^ r)) >> 63
            else:
                N, Z, C, V = (c >> 3) & 1, (c >> 2) & 1, (c >> 1) & 1, c & 1
        elif op == 10:  # csel
            if a != 31: R[a] = R[b] if cond_true(d, N, Z, C, V) else R[c]
        R[31] = 0
    return R, snaps

def limbs(x):
    return [(x >> (64 * i)) & MASK for i in range(4)]

def check(path, claimed, prod_claimed, is_mul, cases):
    prog = parse(path)
    assert len(prog) == claimed, f"{path}: {len(prog)} insns != {claimed}"
    lsl_idx = next(i for i, ins in enumerate(prog) if ins[0] == OPS["lsl"])
    subs_idx = next(i for i, ins in enumerate(prog) if ins[0] == OPS["subs"])
    assert lsl_idx == prod_claimed, f"product {lsl_idx} != {prod_claimed}"
    assert subs_idx - lsl_idx == 39, f"reduction {subs_idx-lsl_idx} != 39"
    assert len(prog) - subs_idx == 9, "condsel != 9"
    written = {ins[1] for ins in prog if ins[0] != OPS["ccmp"]}
    inputs = set(range(8)) if is_mul else set(range(4))
    assert not (written & inputs), f"writes input regs {written & inputs}"
    assert not (written & {17, 18, 19}), "writes const regs"
    if not is_mul:
        assert not (written & {4, 5, 6, 7}), "sqr writes x4-x7"
    distinct = set()
    for op, a, b, c, d in prog:
        if op == OPS["ccmp"]:
            distinct.add(a)
        elif op in (OPS["lsl"], OPS["lsr"]):
            distinct.update((a, b))
        else:
            distinct.update((a, b, c))
    distinct.discard(31)
    for n, (a, b) in enumerate(cases):
        assert 0 <= a < p and 0 <= b < p
        poison = (0x9E3779B97F4A7C15 * (n + 1)) & MASK
        regs = [((poison << (i % 13)) | (poison >> (64 - i % 13))) & MASK
                if i else poison for i in range(32)]
        regs[0:4] = limbs(a)
        if is_mul:
            regs[4:8] = limbs(b)
        regs[17], regs[18], regs[19], regs[31] = P0, P1, P3, 0
        before = regs[:]
        R, snaps = run(prog, regs, {lsl_idx, subs_idx})
        # product snapshot: t0..t7 == a*b (or a^2), t8 == 0
        prod = sum(snaps[lsl_idx][T_REGS[i]] << (64 * i) for i in range(8))
        assert prod == a * b, f"product mismatch case {n}"
        assert snaps[lsl_idx][T_REGS[8]] == 0, f"t8 != 0 case {n}"
        # pre-condsel snapshot: T = t4..t7 + o*2^256, T < 2p, o in {0,1}
        pre = snaps[subs_idx]
        T = sum(pre[OUT_REGS[i]] << (64 * i) for i in range(4)) \
            + (pre[O_REG] << 256)
        assert pre[O_REG] in (0, 1) and T < 2 * p, f"T>=2p case {n}"
        out = sum(R[OUT_REGS[i]] << (64 * i) for i in range(4))
        expect = (a * b * pow(2, -256, p)) % p
        assert out == expect and 0 <= out < p, f"result mismatch case {n}"
        assert T == out or T == out + p, f"T/out relation case {n}"
        # inputs and consts preserved; sqr leaves x4-x7 untouched
        assert R[0:4] == before[0:4], f"a clobbered case {n}"
        if is_mul:
            assert R[4:8] == before[4:8], f"b clobbered case {n}"
        else:
            assert R[4:8] == before[4:8], f"sqr touched x4-x7 case {n}"
        assert R[17:20] == before[17:20], f"consts clobbered case {n}"
    return len(prog), len(distinct), len(cases)

here = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(20261223)
edges = [0, 1, 2, p - 1, p - 2, p // 2, 2**255 - 1, 2**255, 2**255 + 1,
         # max / patterned limb values that stay canonical (< p)
         sum(v << (64 * i) for i, v in
             enumerate([MASK, MASK, MASK, 0x7FFFFFFFFFFFFFFF])),
         sum(v << (64 * i) for i, v in
             enumerate([MASK, 0, MASK, 0x7FFFFFFFFFFFFFFF])),
         sum(v << (64 * i) for i, v in
             enumerate([0xAAAAAAAAAAAAAAAA, 0x5555555555555555,
                        0xAAAAAAAAAAAAAAAA, 0x5555555555555555])),
         sum(v << (64 * i) for i, v in
             enumerate([0xFFFFFFFF00000000, 0xFFFFFFFF00000000,
                        0xFFFFFFFF00000000, 0x7FFFFFFF00000000])),
         p - 2**32, 2**224, 2**192 + 2**96]
assert all(0 <= x < p for x in edges)
mul_cases = [(a, b) for a in edges for b in edges] \
    + [(p - 1, rng.randrange(p)) for _ in range(500)] \
    + [(rng.randrange(p), rng.randrange(p)) for _ in range(20000)]
sqr_cases = [(a, a) for a in edges] \
    + [(a := rng.randrange(p), a) for _ in range(20000)]

n, d, c = check(os.path.join(here, "mont_mul.s"), 125, 77, True, mul_cases)
print(f"mont_mul.s: M={n} (product 77 + reduction 39 + condsel 9), "
      f"distinct regs {d}, exact on {c} cases "
      f"({len(edges)}x{len(edges)} edges + 500 p-1xrandom + 20000 random)")
n, d, c = check(os.path.join(here, "mont_sqr.s"), 113, 65, False, sqr_cases)
print(f"mont_sqr.s: S={n} (product 65 + reduction 39 + condsel 9), "
      f"distinct regs {d}, exact on {c} cases "
      f"({len(edges)} edges + 20000 random)")
print("PASS: counts from text, canonical results, inputs/consts preserved, "
      "product exact, t8=0, T<2p pre-condsel, poison-init safe")
