#!/usr/bin/env python3
"""Checks, p256 DP-rho v24.
Seed JSON stdin (argv/default fallback); one JSON object out."""
import json, math, sys

M_MUL = 125  # inlined SOS/Comba Montgomery mul
S_SQR = 113  # dedicated SOS squaring
FIELD_OPS = 5 * M_MUL + S_SQR  # 5M+1S=738
OVERHEAD = 114.0  # phases A/B/C expected (37.75+4.5+71.75)
INVERSION_AMORT = 0.8  # Fermat 384x125/2^16=0.732 + setup, charged 0.8
PERTURB_EXTRAS = 1.5  # perturb check 1 + prev-j reload 0.5 (j unshifted: no lsl)
SQR_SPILL = 0.0  # itemised spill eliminated (kernel.md)
PHASE_C_SPILL_ALLOWANCE = 6.0
PER_STEP_CONSERVATIVE = (FIELD_OPS + OVERHEAD + INVERSION_AMORT
                         + PERTURB_EXTRAS + SQR_SPILL
                         + PHASE_C_SPILL_ALLOWANCE)   # 860.3
PER_STEP_OPTIMISTIC = PER_STEP_CONSERVATIVE - PHASE_C_SPILL_ALLOWANCE

LOG2_SQRT_NO = 127.5000
GATE_G = 0.390531
CAP_K = 4.0
WASTE_BITS = 0.0017
EXPECTED_COLD_LOG2_STEPS = 126.469166

THETA_LOG2 = -36
PER_DP = 4608 + 32 + 40 * 128 + 32 + 256
HOP_ITEMISED = 36 + 10 + 18 + 14 + 22 + 6 + 16


def score(per_step):
    return EXPECTED_COLD_LOG2_STEPS + math.log2(per_step / 1000.0) + WASTE_BITS


def liveness_checks(seed):
    import random
    rng = random.Random(seed ^ 0x11FE)
    cases = 0
    for arrival in range(-1, 40):  # -1 = source ring (identity 40)
        for _ in range(64):
            mask = rng.getrandbits(40) & (~0 << (arrival + 1))
            mask &= (1 << 40) - 1
            if mask == 0:
                continue  # arrival at destination: sink, never parks
            link = (mask & -mask).bit_length() - 1  # lowest differing bit
            assert link > arrival, (arrival, link)
            cases += 1
    assert ((1 << 39) & -(1 << 39)).bit_length() - 1 == 39
    assert 41 < 256 and 4 * 64 == 256
    flood_log2 = math.log2((2**40 - 1) * 128 / 1000.0)
    latency = 40 * 1024
    batch_overshoot_log2 = 56 + math.log2(PER_STEP_CONSERVATIVE / 1000.0)
    latency_work_log2 = 40 + math.log2(latency / 1000.0)
    inflight_log2 = 54.3 + math.log2(PER_DP / 1000.0)
    detection_log2 = 92 + math.log2(PER_STEP_CONSERVATIVE / 1000.0)
    assert flood_log2 < 47 and latency < 2**16
    assert batch_overshoot_log2 < 56 and latency_work_log2 < 46
    assert inflight_log2 < 58 and detection_log2 < 92
    assert max(flood_log2, batch_overshoot_log2, latency_work_log2,
               inflight_log2, detection_log2) < 126.26 - 34
    stop_check_per_step = 3.0 / 2**16
    assert stop_check_per_step < 5e-5
    assert score(PER_STEP_CONSERVATIVE + stop_check_per_step) \
        - score(PER_STEP_CONSERVATIVE) < 1e-7
    return {"wait_graph_cases": cases, "flood_log2_equiv": round(flood_log2, 3),
            "batch_overshoot_log2_equiv": round(batch_overshoot_log2, 3),
            "detection_delay_log2_equiv": round(detection_log2, 3),
            "stop_check_per_step": stop_check_per_step}


def checks(seed):
    s_open = 1.0 - math.exp(-CAP_K ** 2 / 2.0)
    e_min = math.sqrt(math.pi / 2.0) * math.erf(CAP_K / math.sqrt(2.0))
    cold_success = GATE_G * s_open
    cold_steps_log2 = LOG2_SQRT_NO + math.log2(GATE_G * e_min)
    assert abs(s_open - 0.99966454) < 1e-8, s_open
    assert abs(e_min - 1.25323475) < 1e-7, e_min
    assert cold_success >= 0.39015, cold_success
    assert abs(cold_steps_log2 - EXPECTED_COLD_LOG2_STEPS) < 1e-5, cold_steps_log2

    assert FIELD_OPS == 738
    assert PER_STEP_CONSERVATIVE == 860.3, PER_STEP_CONSERVATIVE
    assert PER_STEP_OPTIMISTIC == 854.3, PER_STEP_OPTIMISTIC
    assert HOP_ITEMISED == 122 and HOP_ITEMISED <= 128
    assert PER_DP == 10048, PER_DP
    amortised_per_step_log2 = math.log2(PER_DP) + THETA_LOG2  # ~-22.71
    assert amortised_per_step_log2 < -22.0

    assert abs(score(PER_STEP_CONSERVATIVE + (6*160 - FIELD_OPS)) - 126.584966) < 1e-6  # M=S=160
    assert abs(score(PER_STEP_CONSERVATIVE + 12) - 126.273762) < 1e-6  # S=M=125
    assert abs(score(PER_STEP_CONSERVATIVE + 54) - 126.341606) < 1e-6  # standalone M=134/S=122
    assert score(PER_STEP_CONSERVATIVE + 999*PER_DP/2**36) - score(PER_STEP_CONSERVATIVE) < 1e-6
    assert abs(1000*2**(126.26-EXPECTED_COLD_LOG2_STEPS-WASTE_BITS) - 864.02) < 0.01

    kern = kernel_checks(seed)
    ovh = overhead_checks(seed)
    walk = walk_checks(seed)
    succ = success_checks(seed)
    rout = routing_checks(seed)
    prf = prf_checks(seed)
    live = liveness_checks(seed)
    coll = collision_checks(seed)
    pre = preproc_checks(seed)
    ctr = counter_checks(seed)
    heur = heuristic_checks(seed)
    gate = gate_checks(seed)
    reg = reg_checks(seed)
    deg = degenerate_checks(seed)
    sc, so = score(PER_STEP_CONSERVATIVE), score(PER_STEP_OPTIMISTIC)
    assert 126.25 < sc < 126.26, sc          # claim 126.26 rounds up
    assert so < sc

    for h in (0, (1 << 128) - 1, (1 << 33) - 1, 0xDEADBEEF << 80):
        w6, w7 = h & (2**64 - 1), h >> 64
        dest, slot = w7 >> 24, ((w7 & 0xFFFFFF) << 31) | (w6 >> 33)
        assert dest == h >> 88 and slot == (h >> 33) & (2**55 - 1)

    return {
        "ok": True, "seed": seed, "version": "v24",
        "checks": {
            "score_recomputation": True,
            "gate_cap_arithmetic": True,
            "routing_amortisation": True,
            "descriptor_extraction_spot": True,
            "kernel_asm_transliteration": kern,
            "canonical_sub_parity_overhead": ovh,
            "walk_phases_transliteration": walk,
            "success_simulation": succ,
            "routing_credit_simulation": rout,
            "gate_prf_specification": prf,
            "liveness_overshoot_arithmetic": live,
            "collision_handoff": coll,
            "preprocessing_itemisation": pre,
            "counter_widths_layouts": ctr,
            "heuristic_distribution": heur,
            "gate_expected_total": gate,
            "kernel_register_allocation": reg,
            "degenerate_redraw_epoch": deg,
        },
        "per_step_conservative": PER_STEP_CONSERVATIVE,
        "per_step_optimistic": PER_STEP_OPTIMISTIC,
        "score_conservative": round(sc, 6),
        "score_optimistic": round(so, 6),
        "claim": 126.26,
        "cold_success": round(cold_success, 6),
        "expected_cold_log2_steps": round(cold_steps_log2, 6),
        "per_dp_instructions": PER_DP,
        "routing_amortised_log2_per_step": round(amortised_per_step_log2, 4),
    }


import hashlib as _hashlib, os as _os, random as _random
MONT_MUL_SRC = '// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, SOS/Comba, inlined\n// a=x0-x3 b=x4-x7 p0=x17 p1=x18 p3=x19 (hoisted consts); out x12 x8 x9 x10\n\t.text\n\t.globl mont_mul_inlined\nmont_mul_inlined:\n\tmul x13, x0, x4\n\tumulh x14, x0, x4\n\tmul x20, x0, x5\n\tumulh x21, x0, x5\n\tadds x14, x14, x20\n\tadcs x15, x21, xzr\n\tadc x16, xzr, xzr\n\tmul x20, x1, x4\n\tumulh x21, x1, x4\n\tadds x14, x14, x20\n\tadcs x15, x15, x21\n\tadc x16, x16, xzr\n\tmul x20, x0, x6\n\tumulh x21, x0, x6\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, xzr, xzr\n\tmul x20, x1, x5\n\tumulh x21, x1, x5\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, x12, xzr\n\tmul x20, x2, x4\n\tumulh x21, x2, x4\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, x12, xzr\n\tmul x20, x0, x7\n\tumulh x21, x0, x7\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, xzr, xzr\n\tmul x20, x1, x6\n\tumulh x21, x1, x6\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tmul x20, x2, x5\n\tumulh x21, x2, x5\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tmul x20, x3, x4\n\tumulh x21, x3, x4\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tmul x20, x1, x7\n\tumulh x21, x1, x7\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, xzr, xzr\n\tmul x20, x2, x6\n\tumulh x21, x2, x6\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, x9, xzr\n\tmul x20, x3, x5\n\tumulh x21, x3, x5\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, x9, xzr\n\tmul x20, x2, x7\n\tumulh x21, x2, x7\n\tadds x8, x8, x20\n\tadcs x9, x9, x21\n\tadc x10, xzr, xzr\n\tmul x20, x3, x6\n\tumulh x21, x3, x6\n\tadds x8, x8, x20\n\tadcs x9, x9, x21\n\tadc x10, x10, xzr\n\tmul x20, x3, x7\n\tumulh x21, x3, x7\n\tadds x9, x9, x20\n\tadcs x10, x10, x21\n\tadc x11, xzr, xzr\n\tlsl x20, x13, #32\n\tlsr x21, x13, #32\n\tmul x11, x13, x19\n\tumulh x13, x13, x19\n\tadds x14, x14, x20\n\tadcs x15, x15, x21\n\tadcs x16, x16, x11\n\tadcs x12, x12, x13\n\tadc x13, xzr, xzr\n\tlsl x20, x14, #32\n\tlsr x21, x14, #32\n\tmul x11, x14, x19\n\tumulh x14, x14, x19\n\tadds x14, x14, x13\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadcs x12, x12, x11\n\tadcs x8, x8, x14\n\tadc x14, xzr, xzr\n\tlsl x20, x15, #32\n\tlsr x21, x15, #32\n\tmul x11, x15, x19\n\tumulh x15, x15, x19\n\tadds x15, x15, x14\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadcs x8, x8, x11\n\tadcs x9, x9, x15\n\tadc x15, xzr, xzr\n\tlsl x20, x16, #32\n\tlsr x21, x16, #32\n\tmul x11, x16, x19\n\tumulh x16, x16, x19\n\tadds x16, x16, x15\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadcs x9, x9, x11\n\tadcs x10, x10, x16\n\tadc x16, xzr, xzr\n\tsubs x13, x12, x17\n\tsbcs x14, x8, x18\n\tsbcs x15, x9, xzr\n\tsbcs x20, x10, x19\n\tccmp x16, #1, #4, cc\n\tcsel x12, x13, x12, eq\n\tcsel x8, x14, x8, eq\n\tcsel x9, x15, x9, eq\n\tcsel x10, x20, x10, eq\n// output limbs: x12 x8 x9 x10 (canonical, in [0,p))\n'
MONT_SQR_SRC = '// P-256 Montgomery squaring a^2*R^-1 mod p, R=2^256, SOS/Comba, inlined\n// a=x0-x3 p0=x17 p1=x18 p3=x19 (hoisted consts); out x12 x8 x9 x10\n\t.text\n\t.globl mont_sqr_inlined\nmont_sqr_inlined:\n\tmul x13, x0, x0\n\tumulh x14, x0, x0\n\tmul x20, x0, x1\n\tumulh x21, x0, x1\n\tadds x14, x14, x20\n\tadcs x15, x21, xzr\n\tadc x16, xzr, xzr\n\tadds x14, x14, x20\n\tadcs x15, x15, x21\n\tadc x16, x16, xzr\n\tmul x20, x0, x2\n\tumulh x21, x0, x2\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, xzr, xzr\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, x12, xzr\n\tmul x20, x1, x1\n\tumulh x21, x1, x1\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadc x12, x12, xzr\n\tmul x20, x0, x3\n\tumulh x21, x0, x3\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, xzr, xzr\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tmul x20, x1, x2\n\tumulh x21, x1, x2\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadc x8, x8, xzr\n\tmul x20, x1, x3\n\tumulh x21, x1, x3\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, xzr, xzr\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, x9, xzr\n\tmul x20, x2, x2\n\tumulh x21, x2, x2\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadc x9, x9, xzr\n\tmul x20, x2, x3\n\tumulh x21, x2, x3\n\tadds x8, x8, x20\n\tadcs x9, x9, x21\n\tadc x10, xzr, xzr\n\tadds x8, x8, x20\n\tadcs x9, x9, x21\n\tadc x10, x10, xzr\n\tmul x20, x3, x3\n\tumulh x21, x3, x3\n\tadds x9, x9, x20\n\tadcs x10, x10, x21\n\tadc x11, xzr, xzr\n\tlsl x20, x13, #32\n\tlsr x21, x13, #32\n\tmul x11, x13, x19\n\tumulh x13, x13, x19\n\tadds x14, x14, x20\n\tadcs x15, x15, x21\n\tadcs x16, x16, x11\n\tadcs x12, x12, x13\n\tadc x13, xzr, xzr\n\tlsl x20, x14, #32\n\tlsr x21, x14, #32\n\tmul x11, x14, x19\n\tumulh x14, x14, x19\n\tadds x14, x14, x13\n\tadds x15, x15, x20\n\tadcs x16, x16, x21\n\tadcs x12, x12, x11\n\tadcs x8, x8, x14\n\tadc x14, xzr, xzr\n\tlsl x20, x15, #32\n\tlsr x21, x15, #32\n\tmul x11, x15, x19\n\tumulh x15, x15, x19\n\tadds x15, x15, x14\n\tadds x16, x16, x20\n\tadcs x12, x12, x21\n\tadcs x8, x8, x11\n\tadcs x9, x9, x15\n\tadc x15, xzr, xzr\n\tlsl x20, x16, #32\n\tlsr x21, x16, #32\n\tmul x11, x16, x19\n\tumulh x16, x16, x19\n\tadds x16, x16, x15\n\tadds x12, x12, x20\n\tadcs x8, x8, x21\n\tadcs x9, x9, x11\n\tadcs x10, x10, x16\n\tadc x16, xzr, xzr\n\tsubs x13, x12, x17\n\tsbcs x14, x8, x18\n\tsbcs x15, x9, xzr\n\tsbcs x20, x10, x19\n\tccmp x16, #1, #4, cc\n\tcsel x12, x13, x12, eq\n\tcsel x8, x14, x8, eq\n\tcsel x9, x15, x9, eq\n\tcsel x10, x20, x10, eq\n// output limbs: x12 x8 x9 x10 (canonical, in [0,p))\n'
MONT_MUL_SHA256 = "690bd9839b2a9d9676ecc9074d1e125451796c0a7ba8c7dffee1c38946bdea19"
MONT_SQR_SHA256 = "80d7424d0991ac73effadc56d0bfafc99a018b0120bbee657984de0860af2b53"
_P256_P = (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
_MASK64 = (1 << 64) - 1

def _parse_asm(text):
    prog = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("//") or line.startswith(".") or line.endswith(":"):
            continue
        op, rest = line.split(None, 1)
        prog.append((op, [a.strip() for a in rest.split(",")]))
    return prog

def _run_asm(prog, inputs):
    R = {f"x{i}": (0x9E3779B97F4A7C15 * (i + 1)) & _MASK64 for i in range(31)}  # poison: no zero-init reliance
    R["xzr"] = 0
    R.update(inputs)
    p = _P256_P
    R["x17"], R["x18"], R["x19"] = p & _MASK64, (p >> 64) & _MASK64, (p >> 192) & _MASK64
    N = Z = C = V = 0
    def val(s):
        return int(s[1:], 0) if s.startswith("#") else R[s]
    def setr(d, v):
        if d != "xzr":
            R[d] = v & _MASK64
    for op, args in prog:
        if op == "mul":
            setr(args[0], val(args[1]) * val(args[2]))
        elif op == "umulh":
            setr(args[0], (val(args[1]) * val(args[2])) >> 64)
        elif op in ("adds", "adcs", "adc"):
            s = val(args[1]) + val(args[2]) + (C if op in ("adcs", "adc") else 0)
            setr(args[0], s)
            if op != "adc":
                N, Z, C, V = (s >> 63) & 1, int((s & _MASK64) == 0), int(s >> 64 > 0), 0
        elif op in ("subs", "sbcs"):
            s = val(args[1]) - val(args[2]) - (0 if op == "subs" else 1 - C)
            setr(args[0], s)
            N, Z, C, V = (s >> 63) & 1, int((s & _MASK64) == 0), int(s >= 0), 0
        elif op == "lsl":
            setr(args[0], val(args[1]) << val(args[2]))
        elif op == "lsr":
            setr(args[0], val(args[1]) >> val(args[2]))
        elif op == "ccmp":
            assert args[3] == "cc"
            if C == 0:
                s = val(args[0]) - val(args[1])
                N, Z, C, V = (s >> 63) & 1, int((s & _MASK64) == 0), int(s >= 0), 0
            else:
                nzcv = val(args[2])
                N, Z, C, V = (nzcv >> 3) & 1, (nzcv >> 2) & 1, (nzcv >> 1) & 1, nzcv & 1
        elif op == "csel":
            assert args[3] == "eq"
            setr(args[0], val(args[1]) if Z else val(args[2]))
        else:
            raise AssertionError(op)
    return sum(R[r] << (64 * i) for i, r in enumerate(["x12", "x8", "x9", "x10"]))

def _limbs(x, base):
    return {f"x{base+i}": (x >> (64 * i)) & _MASK64 for i in range(4)}

def kernel_checks(seed):
    for name, text, digest in (("mont_mul.s", MONT_MUL_SRC, MONT_MUL_SHA256),
                               ("mont_sqr.s", MONT_SQR_SRC, MONT_SQR_SHA256)):
        assert _hashlib.sha256(text.encode()).hexdigest() == digest, name
        sib = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), name)
        if _os.path.exists(sib):
            with open(sib, "rb") as fh:
                assert _hashlib.sha256(fh.read()).hexdigest() == digest, name
    mul_prog, sqr_prog = _parse_asm(MONT_MUL_SRC), _parse_asm(MONT_SQR_SRC)
    assert len(mul_prog) == 125, len(mul_prog)   # M=125 inlined, no ret/call
    assert len(sqr_prog) == 113, len(sqr_prog)   # S=113 inlined
    for prog, prod in ((mul_prog, 77), (sqr_prog, 65)):
        li = next(i for i, (op, _) in enumerate(prog) if op == 'lsl')
        si = next(i for i, (op, _) in enumerate(prog) if op == 'subs')
        assert (li, si - li, len(prog) - si) == (prod, 39, 9)  # product+reduction+condsel
    p, rinv = _P256_P, pow(1 << 256, -1, _P256_P)
    rng = _random.Random(seed ^ 0x6B65726E)
    mul_cases = [(0, 0), (0, p-1), (1, 1), (p-1, p-1), (p-1, p-2),
                 (p-2, p-1), (1, p-1), (p-1, 1), (2, p-1)]
    mul_cases += [(rng.randrange(p), rng.randrange(p)) for _ in range(7500)]
    mul_cases += [(rng.randrange(p), rng.choice([0, 1, p-1, p-2]))
                  for _ in range(2500)]
    for a, b in mul_cases:
        inp = _limbs(a, 0); inp.update(_limbs(b, 4))
        r = _run_asm(mul_prog, inp)
        assert r == (a * b * rinv) % p and 0 <= r < p, (hex(a), hex(b))
    sqr_cases = [0, 1, 2, p-1, p-2, p//2, (1 << 255) - 1, 1 << 255]
    sqr_cases += [rng.randrange(p) for _ in range(7500)]
    sqr_cases += [rng.choice([0, 1, p-1, p-2]) for _ in range(2500)]
    for a in sqr_cases:
        r = _run_asm(sqr_prog, _limbs(a, 0))
        assert r == (a * a * rinv) % p and 0 <= r < p, hex(a)
    return {"mul_cases": len(mul_cases), "sqr_cases": len(sqr_cases),
            "mul_instructions": len(mul_prog), "sqr_instructions": len(sqr_prog)}


_P_LIMBS = [0xFFFFFFFFFFFFFFFF, 0x00000000FFFFFFFF, 0,
            0xFFFFFFFF00000001]

def _limb_list(x):
    return [(x >> (64 * i)) & _MASK64 for i in range(4)]

def _from_limbs(limbs):
    return sum(v << (64 * i) for i, v in enumerate(limbs))

def _canon_sub(a, b):
    A, B = _limb_list(a), _limb_list(b)
    d, C = [], 1
    for i in range(4):                      # subs/sbcs x4
        v = A[i] - B[i] - (1 - C)
        d.append(v & _MASK64); C = int(v >= 0)
    t = [_P_LIMBS[i] if C == 0 else 0 for i in range(4)]  # csel x3
    assert t[2] == 0
    r, carry = [], 0
    for i in range(4):                      # adds/adcs x4
        v = d[i] + t[i] + carry
        r.append(v & _MASK64); carry = v >> 64
    return _from_limbs(r), 11

def _negate_p_minus(y):
    Y, d, C = _limb_list(y), [], 1
    for i in range(4):                      # subs/sbcs x4 vs hoisted p
        v = _P_LIMBS[i] - Y[i] - (1 - C)
        d.append(v & _MASK64); C = int(v >= 0)
    return _from_limbs(d)

def _parity_canon(y):
    if y & 1:
        return _negate_p_minus(y), True, 6
    return y, False, 2


def overhead_checks(seed):
    p = _P256_P
    assert _limb_list(p) == _P_LIMBS and _P_LIMBS[2] == 0
    assert p & 1 == 1  # parity fold: exactly one of Y, p-Y even
    rng = _random.Random(seed ^ 0x6F766865)
    sub_cases = [(0, 0), (0, p-1), (p-1, 0), (p-1, p-1), (1, p-1),
                 (p-1, 1), (p//2, p//2+1), (p//2+1, p//2), (2, 1)]
    sub_cases += [(rng.randrange(p), rng.randrange(p))
                  for _ in range(6000)]
    sub_cases += [(rng.randrange(p), rng.choice([0, 1, p-1, p-2]))
                  for _ in range(2000)]
    for a, b in sub_cases:
        r, n = _canon_sub(a, b)
        assert n == 11 and r == (a - b) % p and 0 <= r < p
    parity_cases = [0, 1, 2, 3, p-1, p-2, p//2-1, p//2, p//2+1,
                    (1 << 255) - 1, 1 << 255]
    parity_cases += [rng.randrange(p) for _ in range(6000)]
    parity_cases += [rng.randrange(p) | 1 for _ in range(250)]
    parity_cases += [rng.randrange(p) & ~1 for _ in range(250)]
    flips = 0
    for y in parity_cases:
        yc, flip, n = _parity_canon(y)
        flips += flip
        assert flip == bool(y & 1) and yc == (p - y if flip else y)
        assert yc % 2 == 0 and 0 <= yc < p and n == (6 if flip else 2)
    assert abs(flips / len(parity_cases) - 0.5) < 0.03
    assert 0.5 * 6 + 0.5 * 2 == 4.0  # expected parity-fold charge
    for _ in range(2000):
        x = rng.randrange(p)
        assert (((x >> 192) & 0xFFFFFFFFF0000000) == 0) == (x < (1 << 220))
        off = x & 0xFFFFFFF  # j stored unshifted
        assert 0 <= off < (1 << 28)
        d = _limb_list(x)
        assert ((d[0] | d[1] | d[2] | d[3]) == 0) == (x == 0)
        trig = d[3] == 0
        handler_sub = trig and (d[0] | d[1] | d[2]) == 0
        assert handler_sub == (x == 0)  # false trigger proceeds unsubstituted
    assert ((0 >> 192) & 0xFFFFFFFFF0000000) == 0
    for dx, want_sub, want_cost in ((0, True, 4), (1, False, 4),
            ((1 << 192) - 1, False, 4), (1 << 192, False, 1),
            (p - 1, False, 1)):  # dx3=0,dx!=0: handler, no substitution
        d = _limb_list(dx); cost = 1 + (3 if d[3] == 0 else 0)
        assert cost == want_cost and ((d[3] == 0 and (d[0]|d[1]|d[2]) == 0) == want_sub)
    assert 2**-64 * 40 < 2**-58  # false-trigger handler amortised
    U, B = 4, 2**16
    assert B % U == 0 and (B // U) * U == B
    loop = 2 / U            # subs+b.ne per 4-walker block, per phase
    rec_ptr = 1 / U         # one add/sub 320 per block (A add, C sub)
    assert 3 * loop == 1.5 and 2 * rec_ptr == 0.5  # vs 6 and 2 unrolled
    phase_a = 5 + 5 + 2*11 + 1 + 4 + loop + rec_ptr  # loads5 (X2 Y2 j1)
    phase_b = 2 + 2 + loop  # dx loads, prefix stores, loop
    phase_c = 14 + 4*11 + 4.0 + 2 + 1 + 5 + loop + rec_ptr + 1
    assert (phase_a, phase_b, phase_c) == (37.75, 4.5, 71.75)
    assert phase_a + phase_b + phase_c == OVERHEAD == 114.0
    for j in (0, 1, 2**28 - 2, 2**28 - 1):
        assert j < 2**28 and ((j + 1) & (2**28 - 1)) == (j + 1) % 2**28
    return {"canon_sub_cases": len(sub_cases),
            "canon_sub_instructions": 11,
            "parity_cases": len(parity_cases),
            "parity_charged_expected": 4.0,
            "dx_handler_cases": 2005,
            "phase_overhead": [phase_a, phase_b, phase_c]}


_P256_R = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
_P256_B = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
_P256_G = (0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296,
           0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5)

def _ec_add(P, Q):
    p=_P256_P
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: lam=(3*P[0]*P[0]-3)*pow(2*P[1],-1,p)%p
    else: lam=(Q[1]-P[1])*pow((Q[0]-P[0])%p,-1,p)%p
    x3=(lam*lam-P[0]-Q[0])%p
    return (x3,(lam*(P[0]-x3)-P[1])%p)

def _ec_mul(k,P):
    R=None
    while k:
        if k&1: R=_ec_add(R,P)
        P=_ec_add(P,P); k>>=1
    return R

def walk_checks(seed):
    import struct as _st
    p,r,G=_P256_P,_P256_R,_P256_G
    assert (G[1]*G[1]-G[0]**3+3*G[0]-_P256_B)%p==0
    rng=_random.Random(seed^0x77616c6b)
    secret=rng.randrange(1,r); Q=_ec_mul(secret,G)
    K,B,ITERS=64,32,100
    RM=(1<<256)%p;RI=pow(1<<256,-1,p);mm=lambda a,b:a*b*RI%p
    for v in (0,1,2,p-1,p//2):  # conversions, f(1), orbit X
        assert mm(v,(1<<512)%p)==v*RM%p and mm(v*RM%p,1)==v
    assert mm(RM,RM)==RM
    steps=[]
    for j in range(K):
        a,b=rng.randrange(1,1<<40),rng.randrange(1,1<<40)
        P=_ec_add(_ec_mul(a,G),_ec_mul(b,Q))
        steps.append(((P[0]*RM%p,P[1]*RM%p),a,b))
    walkers=[]
    for _ in range(B):
        a,b=rng.randrange(1,1<<40),rng.randrange(1,1<<40)
        P=_ec_add(_ec_mul(a,G),_ec_mul(b,Q))
        Yc,flip,_=_parity_canon(P[1]*RM%p)
        if flip: a,b=(-a)%r,(-b)%r
        walkers.append([P[0]*RM%p,Yc,a,b,None])
    stats={"steps":0,"flips":0,"perturbs":0,"dp_hits":0,"dx0_subs":0}
    def batch_step(walkers,steps):
        prep=[]
        for w in walkers:
            j=w[4] if w[4] is not None else (w[0]&0xFFFFFFF)%K
            w[4]=None; tries=0
            while True:
                R,sa,sb=steps[j]
                dx,_=_canon_sub(R[0],w[0]); dy,_=_canon_sub(R[1],w[1])
                if dx!=0: break
                j=(j+1)%K; tries+=1; stats["dx0_subs"]+=1
                assert tries<K
            prep.append([w,j,dx,dy,sa,sb])
        pref=[]; acc=RM
        for pr in prep: acc=mm(acc,pr[2]); pref.append(acc)
        inv,base,e=RM,acc,p-2
        while e:
            if e&1: inv=mm(inv,base)
            base=mm(base,base); e>>=1
        assert mm(acc,inv)==RM
        inv_dxs=[0]*len(prep)
        for i in range(len(prep)-1,-1,-1):
            inv_dxs[i]=mm(inv,pref[i-1] if i else RM)
            inv=mm(inv,prep[i][2])
        assert inv==RM
        for pr,inv_dx in zip(prep,inv_dxs):
            w,j,dx,dy,sa,sb=pr; R=steps[j][0]
            assert mm(inv_dx,dx)==RM
            lam=mm(dy,inv_dx); assert mm(lam,dx)==dy
            x3,_=_canon_sub(mm(lam,lam),w[0]); x3,_=_canon_sub(x3,R[0])
            t,_=_canon_sub(w[0],x3)
            y3,_=_canon_sub(mm(lam,t),w[1])
            ref=_ec_add((w[0]*RI%p,w[1]*RI%p),(R[0]*RI%p,R[1]*RI%p))
            assert (x3,y3)==(ref[0]*RM%p,ref[1]*RM%p)
            yc,flip,_=_parity_canon(y3)
            a,b=(w[2]+sa)%r,(w[3]+sb)%r
            if flip: a,b=(-a)%r,(-b)%r; stats["flips"]+=1
            j_new=(x3&0xFFFFFFF)%K
            nxt=None
            if flip and j_new==j:
                nxt=(j_new+1)%K; stats["perturbs"]+=1
            if x3<(1<<220): stats["dp_hits"]+=1  # DP on X
            w[0],w[1],w[2],w[3],w[4]=x3,yc,a,b,nxt
            stats["steps"]+=1
    for it in range(ITERS):
        batch_step(walkers,steps)
        if it%25==24:  # coefficient audit vs scalar (a+b*secret)G
            for w in walkers:
                assert _ec_mul((w[2]+w[3]*secret)%r,G)==(w[0]*RI%p,w[1]*RI%p)
                assert w[1]%2==0  # parity-canonical Y
    assert stats["steps"]==B*ITERS and stats["flips"]>0
    assert stats["perturbs"]>0, stats  # K=64 makes rule exercised
    for sgn in (1,-1):
        a0=rng.randrange(1,1<<40); P=_ec_mul(a0,G)
        X,Y=P[0]*RM%p,P[1]*RM%p
        Yc,flip,_=_parity_canon(Y)
        if flip: a0=(-a0)%r
        j=(X&0xFFFFFFF)%K
        tbl=list(steps)
        tbl[j]=((X,Yc if sgn>0 else (p-Yc)%p),a0 if sgn>0 else (-a0)%r,0)
        w=[[X,Yc,a0,0,None]]; before=stats["dx0_subs"]
        batch_step(w,tbl)
        assert stats["dx0_subs"]==before+1
        R=steps[(j+1)%K][0]
        ref=_ec_add((X*RI%p,Yc*RI%p),(R[0]*RI%p,R[1]*RI%p))
        rY,_,_=_parity_canon(ref[1]*RM%p)
        assert (w[0][0],w[0][1])==(ref[0]*RM%p,rY)
    for w in walkers[:8]:
        off=(w[0]&0xFFFFFFF)  # j unshifted
        rec=_st.pack("<32s32sQ8s",w[0].to_bytes(32,"little"),
                     w[1].to_bytes(32,"little"),off,b"\0"*8)
        assert len(rec)==80
        x2,y2,off2,pad=_st.unpack("<32s32sQ8s",rec)
        assert int.from_bytes(x2,"little")==w[0]
        assert int.from_bytes(y2,"little")==w[1] and off2==off
    return {"toy_K":K,"toy_B":B,"iterations":ITERS,"mont_form":True,**stats,
            "coeff_audits":4*B,"dx0_both_parities":True,
            "packed_record_bytes":80}


def _splitmix64(v):
    x = (v + 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
    return x ^ (x >> 31)

def success_checks(seed):
    n_toy, K_toy, theta_bits = 4194301, 256, 6
    No = (n_toy - 1) // 2
    sqrt_no = math.sqrt(No)
    cap = int(CAP_K * sqrt_no)
    trail_cap = 20 * (1 << theta_bits)
    e_min_model = math.sqrt(math.pi / 2.0) * math.erf(CAP_K / math.sqrt(2.0)) * sqrt_no
    s_open_model = 1.0 - math.exp(-CAP_K ** 2 / 2.0)

    def rm_trial(rng):
        seen, total, trails = {}, 0, 0
        while total < cap:
            trails += 1
            v, tlen = rng.randrange(No), 0
            while True:
                if _splitmix64(v) >> (64 - theta_bits) == 0:
                    if v in seen and seen[v] != trails:
                        return total, True, trails
                    seen[v] = trails
                    break
                if tlen >= trail_cap or total >= cap:
                    break
                v = _splitmix64(v ^ 0xABCDEF) % No
                total += 1; tlen += 1
        return total, False, trails

    def aw_trial(rng):
        steps = [rng.randrange(1, n_toy) for _ in range(K_toy)]
        seen, total, trails, aborts, perturbs, flips = {}, 0, 0, 0, 0, 0
        while total < cap:
            trails += 1
            v = rng.randrange(1, n_toy)
            if v & 1:
                v = n_toy - v  # parity-canonical orbit rep
            nxt, tlen = None, 0
            while True:
                hv = _splitmix64(v)
                if hv >> (64 - theta_bits) == 0:
                    if v in seen and seen[v] != trails:
                        return total, True, trails, aborts, perturbs, flips
                    seen[v] = trails
                    break
                if tlen >= trail_cap or total >= cap:
                    aborts += 1
                    break
                j = nxt if nxt is not None else hv % K_toy
                nxt = None
                w = (v + steps[j]) % n_toy
                if w == 0:
                    w = steps[(j + 1) % K_toy] % n_toy
                flip = bool(w & 1)
                if flip:
                    w = n_toy - w; flips += 1
                jn = _splitmix64(w) % K_toy
                if flip and jn == j:
                    nxt = (jn + 1) % K_toy; perturbs += 1
                v = w; total += 1; tlen += 1
        return total, False, trails, aborts, perturbs, flips

    rng = _random.Random(seed ^ 0x73756363)
    rm = [rm_trial(rng) for _ in range(96)]
    rm_mean = sum(r[0] for r in rm) / len(rm)
    rm_succ = sum(r[1] for r in rm)
    assert 0.80 < rm_mean / e_min_model < 1.35, rm_mean / e_min_model
    assert rm_succ >= 88, rm_succ  # model s_open=0.99966 at cap
    for k, tol in ((1.0, 0.16), (2.0, 0.13)):
        emp = sum(1 for r in rm if r[1] and r[0] <= k * sqrt_no) / len(rm)
        model_k = 1.0 - math.exp(-k * k / 2.0)
        assert abs(emp - model_k) < tol, (k, emp, model_k)
    cold_succ_est = GATE_G * rm_succ / len(rm)
    cold_steps_est = GATE_G * rm_mean
    assert abs(cold_succ_est - GATE_G * s_open_model) < 0.04
    assert 0.80 < cold_steps_est / (GATE_G * e_min_model) < 1.35

    aw = [aw_trial(rng) for _ in range(48)]
    aw_mean = sum(r[0] for r in aw) / len(aw)
    aw_succ = sum(r[1] for r in aw)
    aw_trails = sum(r[2] for r in aw)
    aw_aborts = sum(r[3] for r in aw)
    assert 0.85 < aw_mean / e_min_model < 1.50, aw_mean / e_min_model
    assert aw_succ >= 40, aw_succ
    assert aw_aborts / aw_trails < 0.02, (aw_aborts, aw_trails)
    assert sum(r[4] for r in aw) > 0 and sum(r[5] for r in aw) > 0
    return {"toy_n": n_toy, "toy_N_o": No, "toy_K": K_toy,
            "theta_bits": theta_bits, "cap_steps": cap,
            "model_e_min_steps": round(e_min_model, 1),
            "model_s_open": round(s_open_model, 6),
            "rm_trials": len(rm), "rm_mean_ratio": round(rm_mean / e_min_model, 3),
            "rm_success": rm_succ,
            "cold_success_est": round(cold_succ_est, 4),
            "aw_trials": len(aw), "aw_mean_ratio": round(aw_mean / e_min_model, 3),
            "aw_success": aw_succ, "aw_abort_rate": round(aw_aborts / aw_trails, 4),
            "aw_perturbs": sum(r[4] for r in aw)}


def _link_of(cur, dest):
    xor = dest ^ cur                    # (6) eor
    if xor == 0:
        return None                     # (7) cbz -> destination
    return (xor & -xor).bit_length() - 1  # (8) rbit + (9) clz = lowest set bit


class _RouteSim:
    def __init__(self, dim=4, cap=8, batch=4, mailbox_delay=0):
        self.dim, self.cap, self.batch = dim, cap, batch
        self.mailbox_delay = mailbox_delay
        self.nodes = list(range(1 << dim))
        self.inb = {(n, l): [] for n in self.nodes for l in range(dim)}
        self.out = {(n, l): [None] * cap for n in self.nodes for l in range(dim)}
        self.out_tail = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.out_occ = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.credits = {(n, l): cap for n in self.nodes for l in range(dim)}
        self.owed = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.cum = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.mailbox = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.last_seen = {(n, l): 0 for n in self.nodes for l in range(dim)}
        self.waiters = {(n, l): [] for n in self.nodes for l in range(dim)}
        self.blocked_flag = {(n, r): 0 for n in self.nodes
                             for r in range(dim + 1)}
        self.src = {n: [] for n in self.nodes}
        self.delivered = []
        self.stats = dict(parks=0, resumes=0, flushes=0, returns=0,
                          mailbox_accounted=0, waiter_max=0, hops=0,
                          max_out_occ=0)

    def check_credits(self):
        for n in self.nodes:
            for l in range(self.dim):
                recv = n ^ (1 << l)
                pending = (self.mailbox[(recv, l)]
                           - self.last_seen[(recv, l)]) % (1 << 64)
                total = (self.credits[(n, l)] + len(self.inb[(recv, l)])
                         + self.out_occ[(n, l)] + self.owed[(recv, l)]
                         + pending)
                assert total == self.cap, (n, l, total)
                assert self.out_occ[(n, l)] <= self.cap
                assert len(self.inb[(n, l)]) <= self.cap
                assert len(self.waiters[(n, l)]) <= self.dim + 1

    def return_credits(self, receiver, link, count, deliver=True):
        self.cum[(receiver, link)] += count
        self.mailbox[(receiver, link)] = self.cum[(receiver, link)]
        self.stats["returns"] += 1
        if deliver and not self.mailbox_delay:
            self.consume_mailbox(receiver, link)

    def consume_mailbox(self, receiver, link):
        sender = receiver ^ (1 << link)
        diff = (self.mailbox[(receiver, link)]
                - self.last_seen[(receiver, link)]) % (1 << 64)
        self.last_seen[(receiver, link)] = self.mailbox[(receiver, link)]
        self.credits[(sender, link)] += diff
        assert self.credits[(sender, link)] <= self.cap
        self.stats["mailbox_accounted"] += diff
        batch_remaining = diff
        while batch_remaining > 0 and self.waiters[(sender, link)]:
            self.dispatch(sender, link)
            batch_remaining -= 1

    def owed_credit(self, receiver, link):
        self.owed[(receiver, link)] += 1
        sent = 0
        if self.owed[(receiver, link)] == self.batch:
            self.owed[(receiver, link)] = 0
            self.return_credits(receiver, link, self.batch)
            sent = 1
        elif not self.inb[(receiver, link)] and self.owed[(receiver, link)]:
            count = self.owed[(receiver, link)]
            self.owed[(receiver, link)] = 0
            self.stats["flushes"] += 1
            self.return_credits(receiver, link, count)
            sent = 1
        assert sent <= 1

    def _enqueue(self, n, link, d):
        tail = self.out_tail[(n, link)]
        assert self.out[(n, link)][tail] is None, "stale tail overwrite"
        self.out[(n, link)][tail] = d
        self.out_tail[(n, link)] = (tail + 1) % self.cap
        self.out_occ[(n, link)] += 1
        self.stats["max_out_occ"] = max(self.stats["max_out_occ"],
                                        self.out_occ[(n, link)])
        assert self.out_occ[(n, link)] <= self.cap

    def transport(self, n, link):
        while self.out_occ[(n, link)] > 0:
            head = (self.out_tail[(n, link)] - self.out_occ[(n, link)]) % self.cap
            d = self.out[(n, link)][head]
            assert d is not None
            self.out[(n, link)][head] = None
            self.out_occ[(n, link)] -= 1
            recv = n ^ (1 << link)
            assert len(self.inb[(recv, link)]) < self.cap
            self.inb[(recv, link)].append(d)
            d["debits"] = 0
            self.stats["hops"] += 1

    def queue_of(self, n, ring):
        return self.src[n] if ring == self.dim else self.inb[(n, ring)]

    def dispatch(self, n, link):
        ring, head, wlink = self.waiters[(n, link)].pop(0)
        assert wlink == link and self.blocked_flag[(n, ring)] == 1
        d = self.queue_of(n, ring)[0]
        credit_reg = self.credits[(n, link)]   # (53) fresh reload
        assert credit_reg >= 1
        self.credits[(n, link)] = credit_reg - 1   # (54)-(55) dispatcher debit
        d["debits"] += 1
        self.blocked_flag[(n, ring)] = 0       # (63) clear
        self.queue_of(n, ring).pop(0)
        self.stats["resumes"] += 1
        self._enqueue(n, link, d)
        self.credits[(n, link)] = credit_reg - 1   # continuation re-store, idempotent
        assert d["debits"] == 1
        if ring < self.dim:
            self.owed_credit(n, ring)
        self.transport(n, link)

    def forward_head(self, n, ring):
        if not self.queue_of(n, ring) or self.blocked_flag[(n, ring)]:
            return False
        d = self.queue_of(n, ring)[0]
        link = _link_of(n, d["dest"])
        if link is None:
            self.queue_of(n, ring).pop(0)
            self.delivered.append(d)
            if ring < self.dim:
                self.owed_credit(n, ring)
            return True
        if self.credits[(n, link)] < 1:        # (13)-(14) park, no dequeue
            assert self.blocked_flag[(n, ring)] == 0
            assert len(self.waiters[(n, link)]) < self.dim + 1
            self.waiters[(n, link)].append((ring, 0, link))
            self.blocked_flag[(n, ring)] = 1   # (46) set
            self.stats["parks"] += 1
            self.stats["waiter_max"] = max(self.stats["waiter_max"],
                                           len(self.waiters[(n, link)]))
            return False
        credit_reg = self.credits[(n, link)]   # (12)
        self.queue_of(n, ring).pop(0)
        self._enqueue(n, link, d)
        self.credits[(n, link)] = credit_reg - 1   # (26)-(29) single debit
        d["debits"] += 1
        assert d["debits"] == 1
        if ring < self.dim:
            self.owed_credit(n, ring)
        self.transport(n, link)
        return True

    def run(self, max_rounds=100000):
        for rnd in range(max_rounds):
            if self.mailbox_delay and rnd % self.mailbox_delay == self.mailbox_delay - 1:
                for n in self.nodes:
                    for l in range(self.dim):
                        self.consume_mailbox(n, l)
            progress = False
            for n in self.nodes:
                for ring in range(self.dim + 1):
                    if self.forward_head(n, ring):
                        progress = True
            self.check_credits()
            if all(not v for v in self.inb.values()) and \
               all(not v for v in self.src.values()) and \
               all(o == 0 for o in self.out_occ.values()):
                for n in self.nodes:
                    for l in range(self.dim):
                        self.consume_mailbox(n, l)
                assert all(v == 0 for v in self.blocked_flag.values())
                assert all(not v for v in self.waiters.values())
                return
            assert progress or any(self.blocked_flag.values()), \
                "deadlock: no progress, no park"
        raise AssertionError("did not quiesce")


def routing_checks(seed):
    rng = _random.Random(seed ^ 0x726f757465)
    for _ in range(4000):
        x, tid, h = rng.getrandbits(256), rng.getrandbits(97), rng.getrandbits(128)
        w = [x & _MASK64, (x >> 64) & _MASK64, (x >> 128) & _MASK64,
             (x >> 192) & _MASK64, tid & _MASK64, (tid >> 64) & _MASK64,
             h & _MASK64, (h >> 64) & _MASK64]
        dest, slot = w[7] >> 24, ((w[7] & 0xFFFFFF) << 31) | (w[6] >> 33)
        spare = w[6] & ((1 << 33) - 1)
        assert dest == h >> 88 and dest < (1 << 40)
        assert slot == (h >> 33) & ((1 << 55) - 1)
        assert (dest << 88) | (slot << 33) | spare == h
        assert sum(w[i] << (64 * i) for i in range(4)) == x
    assert ((1 << 128) - 1) >> 88 == (1 << 40) - 1
    h = (1 << 33) - 1
    assert h >> 88 == 0 and (h >> 33) & ((1 << 55) - 1) == 0
    for _ in range(2000):
        cur, dest = rng.getrandbits(40), rng.getrandbits(40)
        node, hops, last = cur, 0, -1
        while True:
            link = _link_of(node, dest)
            if link is None:
                break
            assert link > last and 0 <= link < 40
            node ^= 1 << link
            last, hops = link, hops + 1
        assert node == dest and hops == bin(cur ^ dest).count("1") <= 40
    assert _link_of(0, 1 << 39) == 39 and _link_of(5, 5) is None
    for ring in range(41):
        for head in (0, 1, 255):
            for link in range(40):
                e = (head << 8) | ring | (link << 16)
                assert e & 0x3F == ring
                assert (e >> 8) & 0xFF == head
                assert (e >> 16) & 0x3F == link
    sim = _RouteSim()
    sent = 0
    for i in range(400):
        src, dest = rng.randrange(16), rng.randrange(16)
        if len(sim.src[src]) < sim.cap:
            sim.src[src].append(dict(dest=dest, debits=0, id=i))
            sent += 1
    sim.check_credits()
    sim.run()
    assert len(sim.delivered) == sent
    sim.check_credits()
    assert sim.stats["parks"] == sim.stats["resumes"]
    sim3 = _RouteSim(dim=4, cap=4, batch=2)
    sent3 = 0
    for n in sim3.nodes:
        for i in range(4):
            sim3.src[n].append(dict(dest=15, debits=0, id=(n, i)))
            sent3 += 1
    sim3.run()
    assert len(sim3.delivered) == sent3
    assert sim3.stats["parks"] > 0
    assert sim3.stats["resumes"] == sim3.stats["parks"]
    sim3.check_credits()
    sim4 = _RouteSim(dim=4, cap=4, batch=2, mailbox_delay=7)
    sent4 = 0
    for n in sim4.nodes:
        for i in range(4):
            sim4.src[n].append(dict(dest=15, debits=0, id=(n, i)))
            sent4 += 1
    sim4.run()
    assert len(sim4.delivered) == sent4
    assert sim4.stats["parks"] > 0
    assert sim4.stats["resumes"] == sim4.stats["parks"]
    assert sim4.stats["max_out_occ"] <= sim4.cap  # overshoot bounded by ring cap
    sim4.check_credits()
    sim2 = _RouteSim()
    sim2.credits[(0, 0)] = sim2.cap - 5
    sim2.return_credits(1, 0, 3, deliver=False)
    sim2.return_credits(1, 0, 2, deliver=False)
    before = sim2.credits[(0, 0)]
    sim2.consume_mailbox(1, 0)
    assert sim2.credits[(0, 0)] == before + 5
    sim2.consume_mailbox(1, 0)
    assert sim2.credits[(0, 0)] == before + 5
    return {"descriptor_cases": 4002, "routes_dim40": 2000,
            "waiter_pack_cases": 41 * 3 * 40,
            "random_delivered": sent, "random_parks": sim.stats["parks"],
            "contention_delivered": sent3,
            "contention_parks": sim3.stats["parks"],
            "delayed_mailbox_delivered": sent4,
            "delayed_mailbox_parks": sim4.stats["parks"],
            "max_out_occ_delayed": sim4.stats["max_out_occ"],
            "mailbox_overwrite": True}


def prf_checks(seed):
    """Gate/PRF spec (proof.md): SHAKE256, fixed-width inputs.

    Step: seed32 || 0x01 || j uint32 LE || attempt u uint8 (u<4).
    Trail: seed32 || 0x02 || trail_id uint128 LE (tag bit 127 set,
    node40|walker16<<40|counter40<<56) || attempt v uint8 (v<4).
    Output 128B = two 64B halves reduced mod r. Gate: fresh
    independent 128-bit draw, open iff U < floor(g*2^128).
    """
    import hashlib, random
    rng = random.Random(seed ^ 0x505246)
    r = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
    K = 1 << 28
    def step_input(sd, j, u):
        assert 0 <= j < K and 0 <= u < 4
        return sd + bytes([0x01]) + j.to_bytes(4, "little") + bytes([u])
    def trail_id(node, walker, counter):
        assert 0 <= node < (1 << 40) and 0 <= walker < (1 << 16)
        assert 0 <= counter < (1 << 40)
        return (1 << 127) | node | (walker << 40) | (counter << 56)
    def trail_input(sd, tid, v):
        assert tid >> 127 == 1 and 0 <= v < 4
        return sd + bytes([0x02]) + tid.to_bytes(16, "little") + bytes([v])
    def coeffs(inp):
        out = hashlib.shake_256(inp).digest(128)
        return (int.from_bytes(out[:64], "little") % r,
                int.from_bytes(out[64:], "little") % r)
    sd = bytes(rng.randrange(256) for _ in range(32))
    assert len(step_input(sd, K - 1, 3)) == 38 < 136
    assert len(trail_input(sd, trail_id((1 << 40) - 1, (1 << 16) - 1,
                                        (1 << 40) - 1), 3)) == 50 < 136
    tid = trail_id((1 << 40) - 1, (1 << 16) - 1, (1 << 40) - 1)
    assert tid & ((1 << 40) - 1) == (1 << 40) - 1
    assert (tid >> 40) & 0xFFFF == (1 << 16) - 1
    assert (tid >> 56) & ((1 << 40) - 1) == (1 << 40) - 1
    assert tid >> 96 == (1 << 31)  # tag bit 127, bits 96..126 zero
    inputs = set()
    pairs = set()
    cases = 0
    for _ in range(256):
        j, u = rng.randrange(K), rng.randrange(4)
        inp = step_input(sd, j, u)
        if inp not in inputs:
            inputs.add(inp); pairs.add(coeffs(inp)); cases += 1
        tid2 = trail_id(rng.randrange(1 << 40), rng.randrange(1 << 16),
                        rng.randrange(1 << 38))
        inp2 = trail_input(sd, tid2, rng.randrange(4))
        if inp2 not in inputs:
            inputs.add(inp2); pairs.add(coeffs(inp2)); cases += 1
    assert len(pairs) == cases  # no collision on seeded cases
    assert len({step_input(sd, 7, u) for u in range(4)}) == 4
    assert len({trail_input(sd, tid, v) for v in range(4)}) == 4
    assert step_input(sd, 7, 0)[32] != trail_input(sd, tid, 0)[32]
    thr = int(GATE_G * (1 << 128))  # floor for positive g
    assert 0 < thr < (1 << 128)
    assert abs(thr / (1 << 128) - GATE_G) < 2 ** -128
    assert math.log2(2**37.5 + 2**26.8) < 38 < 40  # trails+discards/walker
    assert 2 * 95.5 - 513 == -322.0       # SHAKE256 capacity-512 bound
    assert 28 - 4 * 256 < -990            # step all-identity abort
    assert 93.5 - 4 * 256 < -925          # trail all-identity abort
    assert (1 << 512) // r > (1 << 255)
    return {"step_input_bytes": 38, "trail_input_bytes": 50,
            "output_bytes": 128, "attempt_cap": 4,
            "seeded_cases": cases, "gate_threshold_bits": 128,
            "prf_price_per_call": 8448}


def collision_checks(seed):
    """Handoff checks; recovery toy K=64, DP X<2^252 (f-form)."""
    import hashlib,random
    rng=random.Random(seed^0xC0111510);r,G=_P256_R,_P256_G
    words=lambda x:[(x>>(64*i))&((1<<64)-1) for i in range(4)]
    def probe(table,ax,aid,st,cap=1024):
        aw,slot,pr,cm,ins=words(ax),0,0,0,0
        while pr<cap:
            pr+=1;rec=table[slot%len(table)];ins+=2
            if rec is None:
                table[slot%len(table)]=(ax,aid);return "inserted",pr,cm,ins
            sx,sid=rec;sw=words(sx);ins+=1
            mism=None
            for i in range(4):
                ins+=1 if i==2 else 0;cm+=1;ins+=2
                if sw[i]!=aw[i]:mism=i;break
            if mism is None:
                if aid==sid:return "duplicate_self",pr,cm,ins
                if st[0]:return "suppressed_duplicate",pr,cm,ins
                st[0]=st[1]=True;st[2]=(ax,sid,aid)
                return "collision",pr,cm,ins
            ins+=4;slot+=1
        return "probe_cap_drop",pr,cm,ins
    gx=rng.getrandbits(220);gw=words(gx)
    al1,al2=gx^(1<<64),gx^(1<<192)
    assert words(al1)[0]==gw[0] and words(al2)[:3]==gw[:3]
    id_s=(1<<127)|111|(7<<40)|(3<<56);id_a=(1<<127)|222|(9<<40)|(5<<56)
    id_x=(1<<127)|333|(1<<40)
    base=[(al1,id_x),(al2,id_x+(1<<56)),(gx,id_s),None]+[None]*12
    for cap in (1,2):
        st=[False,False,None]
        assert probe(list(base),gx,id_a,st,cap)[0]=="probe_cap_drop"
        assert not st[1] and st[2] is None
    st=[False,False,None];table=list(base);out=probe(table,gx,id_a,st)
    assert out[0]=="collision" and out[1]==3 and out[2]==10
    assert out[3]<=48 and st[1] and st[2]==(gx,id_s,id_a)
    assert table[2]==(gx,id_s)
    assert probe(table,gx,id_a+(1<<56),st)[0]=="suppressed_duplicate"
    st=[False,False,None]
    assert probe([(gx,id_s)]+[None]*15,gx,id_s,st)[0]=="duplicate_self"
    assert not st[1] and st[2] is None
    st=[False,False,None]
    t=[(al1,id_x),(al2,id_x+(1<<56)),None]+[None]*13
    assert probe(t,gx,id_a,st)[:2]==("inserted",3) and not st[1]
    nodes=1<<10;fwd=[False]*nodes;q=rng.sample(range(nodes),200)
    msgs=deliv=0
    while q:
        n=q.pop()
        if fwd[n]:continue
        fwd[n]=True
        if n==0:deliv+=1
        else:msgs+=1;q.append(n&(n-1))
    assert deliv==1 and msgs<=nodes-1
    sd=hashlib.shake_256(b"v24-collision-toy"
        +(seed&0xFFFFFFFF).to_bytes(4,"little")).digest(32)
    secret=rng.randrange(1,r);Q=_ec_mul(secret,G);K,dpb=64,1<<252
    tid=lambda n,w,c:(1<<127)|n|(w<<40)|(c<<56)
    def coeffs(inp):
        o=hashlib.shake_256(inp).digest(128)
        return (int.from_bytes(o[:64],"little")%r,
                int.from_bytes(o[64:],"little")%r)
    def start(t):
        for v in range(4):
            a,b=coeffs(sd+b"\x02"+t.to_bytes(16,"little")+bytes([v]))
            P=_ec_add(_ec_mul(a,G),_ec_mul(b,Q))
            if P is not None:return a,b,P
        raise AssertionError("all-identity start")
    cache={}
    def entry(j,ovr):
        if j in ovr:return ovr[j]
        if j not in cache:
            for u in range(4):
                al,be=coeffs(sd+b"\x01"+j.to_bytes(4,"little")+bytes([u]))
                R=_ec_add(_ec_mul(al,G),_ec_mul(be,Q))
                if R is not None:cache[j]=(R,al,be);break
        return cache[j]
    RM=(1<<256)%_P256_P;RI=pow(1<<256,-1,_P256_P)
    def rewalk(t,ovr):  # state (X,Y) f-form, as production
        a,b,P=start(t);Yc,flip,_=_parity_canon(P[1]*RM%_P256_P)
        if flip:a,b=(-a)%r,(-b)%r
        P,steps,off=(P[0]*RM%_P256_P,Yc),0,None
        while P[0]>=dpb:
            j=off if off is not None else (P[0]&0xFFFFFFF)%K;off=None
            tries=0
            while True:
                R,al,be=entry(j,ovr)
                if R[0]*RM%_P256_P!=P[0]:break
                j=(j+1)%K;tries+=1;assert tries<K
            S=_ec_add((P[0]*RI%_P256_P,P[1]*RI%_P256_P),R)
            a,b=(a+al)%r,(b+be)%r
            XS=S[0]*RM%_P256_P;Yc,flip,_=_parity_canon(S[1]*RM%_P256_P)
            if flip:a,b=(-a)%r,(-b)%r
            jn=(XS&0xFFFFFFF)%K
            if flip and jn==j:off=(jn+1)%K
            P,steps=(XS,Yc),steps+1;assert steps<=4096
        return P[0],a,b,steps
    def solve(notice,ovr):
        nx,i1,i2=notice;assert i1!=i2
        x1,a1,b1,s1=rewalk(i1,ovr);x2,a2,b2,s2=rewalk(i2,ovr)
        assert x1==nx and x2==nx
        if (b1-b2)%r==0:return None,s1,s2
        rec=(-(a1-a2)*pow((b1-b2)%r,-1,r))%r
        assert _ec_mul(rec,G)==Q;return rec,s1,s2
    idA=tid(12345,7,0);aA,bA,PA=start(idA)
    Yc,flip,_=_parity_canon(PA[1]*RM%_P256_P)
    if flip:aA,bA=(-aA)%r,(-bA)%r
    PA=(PA[0]*RM%_P256_P,Yc);beta_c=12345;idB=None
    for c in range(64):
        cand=tid(54321,9,c);aB,bB,PB=start(cand)
        Yc,flip,_=_parity_canon(PB[1]*RM%_P256_P)
        if flip:aB,bB=(-aB)%r,(-bB)%r
        PB=(PB[0]*RM%_P256_P,Yc)
        if PB[0]>=dpb and PB!=PA and (bB+beta_c-bA)%r:idB=cand;break
    assert idB is not None
    alpha_c=((aA+bA*secret)-(aB+bB*secret)-beta_c*secret)%r
    Rc=_ec_add(_ec_mul(alpha_c,G),_ec_mul(beta_c,Q))
    PBp=(PB[0]*RI%_P256_P,PB[1]*RI%_P256_P)
    PAp=(PA[0]*RI%_P256_P,PA[1]*RI%_P256_P)
    assert Rc is not None and Rc[0]*RM%_P256_P!=PB[0] and _ec_add(PBp,Rc)==PAp
    ovr={(PB[0]&0xFFFFFFF)%K:(Rc,alpha_c,beta_c)}
    rec,sa,sb=solve((rewalk(idA,ovr)[0],idA,idB),ovr)
    assert rec==secret and sb==sa+1
    for log2n,bound in ((91.77,27.54),(93.5,31.0)):
        pairs=2*log2n-1
        assert abs(pairs-95-(87.54 if log2n<92 else 91.0))<0.01
        assert pairs-95-64+4<bound+0.01
    assert 16*16==256 and 31+math.log2(7)-math.log2(1000)<24
    notice=16+32+40*128+32;assert notice<2**13<2**20
    per_iter=2**16*1024+2*2**21
    rw_e=37+math.log2(per_iter)-math.log2(1000)
    rw_w=46.7+math.log2(per_iter)-math.log2(1000)
    assert rw_e<54 and rw_w<63 and 126.26-54>72
    assert math.log2(1+2**(54-126.254))<1e-18
    assert 40+7-math.log2(1000)<38
    return {"alias_before_genuine_probes":3,"prefix_never_stops":True,
      "notice_bytes":64,"notice_instr_bound":notice,
      "forwarding_messages_bound_log2":40,"toy_recovery_steps":[sa,sb],
      "toy_recovered":True,"compared_alias_log2_cap":31.0,
      "rewalk_expected_equiv_log2":round(rw_e,2),
      "rewalk_worst_equiv_log2":round(rw_w,2)}

def preproc_checks(seed):
    """Step build/broadcast/zeroing/init counts (proof.md)."""
    import random
    rng=random.Random(seed^0x9E37);G=_P256_G;r=_P256_R
    def shamir(a,b,Q):
        tab=[None,G,Q,_ec_add(G,Q)];acc=None
        for i in range(255,-1,-1):
            acc=_ec_add(acc,acc)
            acc=_ec_add(acc,tab[((a>>i)&1)|(((b>>i)&1)<<1)])
        return acc
    cases=0
    for Q in (G,_ec_mul(r-1,G),_ec_mul(12345,G)):
        for a,b in ((0,0),(0,1),(1,0),(1,1),(r-1,r-1),
                    (rng.randrange(r),rng.randrange(r))):
            assert shamir(a,b,Q)==_ec_add(_ec_mul(a,G),_ec_mul(b,Q))
            cases+=1
    assert shamir(0,0,G) is None  # identity attempt: redraw
    # +store 64 = 68208.
    per_bit=4*134+6*122+12*134+3*122+32
    attempt=256*per_bit+8448+8192+64+8
    entry=4*attempt+68208
    assert (per_bit,attempt,entry)==(3274,854856,3487632)
    assert entry<2**22 and attempt+68208<2**20
    assert 34/16==2.125 and (2**55)%16==0 and (81*256)%16==0
    e,K=2**40-1,2**28
    bcast=e*K*4.125+e*(K//2**16)*64+e*256
    nodes,chunks=64,8;got={0:set(range(chunks))};desc=0
    for n in range(1,nodes):
        par=n&(n-1);got[n]=set(got[par]);desc+=chunks
        assert got[n]==set(range(chunks))
    assert desc==(nodes-1)*chunks
    zero=2**95*2.125
    rest=(2**40*(81*256+2**24//64+2**18//64)*2.125+2**40*32
          +2**40*4096+2**56*8+K*entry+8192+bcast)
    tot=math.log2((zero+rest)/1000)
    assert 86.12<tot<86.2 and abs(tot-86.121679)<1e-6,tot
    return {"shamir_cases":cases,"entry_worst_instr":entry,
      "entry_cap":2**22,"broadcast_instr_log2":round(math.log2(bcast),3),
      "zeroing_per_store":2.125,"preproc_equiv_log2":round(tot,6)}

def counter_checks(seed):
    """Counter widths/packed layouts (proof.md, item 11)."""
    import random,struct as st
    rng=random.Random(seed^0xC07)
    cases=[(0,0,0),(2**40-1,2**16-1,2**40-1)]+[(rng.getrandbits(40),
      rng.getrandbits(16),rng.getrandbits(40)) for _ in range(256)]
    for node,walk,ctr in cases:
        i=node|(walk<<40)|(ctr<<56)|(1<<127)
        assert i&(2**40-1)==node and (i>>40)&0xffff==walk
        assert (i>>56)&(2**40-1)==ctr and i>>96==1<<31
    assert 2**37.5+2**26.8<2**38<2**40
    E=int(2**46.7); assert E<2**47 and 2**73.5/E<2**27<2**64<2**73.5
    h=0
    for _ in range(300): h=(h+1)&255
    assert h==44 and 41<256 and 1024<2**11
    assert ((2**55-1)+1024)&(2**55-1)==1023
    for base in (0,2**64-10,2**63,rng.getrandbits(64)):
        for d in (0,1,64,256):
            assert ((base+d)%2**64-base)%2**64==d
    off=2**28-1; assert off<2**28  # j stored unshifted
    rec=st.pack("<32s32sQ8s",b"\xff"*32,b"\x01"*32,off,b"\0"*8)
    assert len(rec)==80 and st.unpack("<32s32sQ8s",rec)[2]==off
    assert len(st.pack("<32s16s16s",b"\0"*32,b"\0"*16,b"\0"*16))==64
    assert len(st.pack("<32s16sQQ",b"\0"*32,b"\0"*16,0,0))==64
    for ring,head,link in [(0,0,0),(40,255,39),(40,0,0)]:
        e=ring|(head<<8)|(link<<16)
        assert e&0x3f==ring and (e>>8)&0xff==head and e>>16==link
    return {"trail_id_cases":len(cases),"epoch_E_log2":round(math.log2(E),4),
      "mailbox_wrap_exact":True,"layouts_bytes":[80,64,64]}


def heuristic_checks(seed):
    """Item 12: measured X=f(x)/Y=f(y) distribution on real P-256
    points (seeded offset, then +G; distinct orbits asserted).
    Supports partition/parity/DP heuristics; not walk dynamics."""
    rng=_random.Random(seed^0xBE57);p=_P256_P;RM=(1<<256)%p;N=16384
    P=_ec_mul(rng.randrange(1,_P256_R),_P256_G)
    flip=dp=js=0;lo=[0]*16;hi=[0]*16;xs=set()
    for _ in range(N):
        X=P[0]*RM%p;Y=P[1]*RM%p;xs.add(X);j=X&(2**28-1)
        flip+=Y&1;dp+=X<1<<248;js+=j;lo[j&15]+=1;hi[j>>24]+=1
        P=_ec_add(P,_P256_G)
    chi=lambda b:sum((c-N//16)**2/(N//16) for c in b)
    assert len(xs)==N and abs(flip/N-.5)<.02 and 32<=dp<=96
    assert chi(lo)<45 and chi(hi)<45 and abs(js/N/2**28-.5)<.012
    assert score(PER_STEP_CONSERVATIVE+2)-score(PER_STEP_CONSERVATIVE)<.0034
    assert score(PER_STEP_CONSERVATIVE+2)<126.26
    assert 126.26-score(PER_STEP_CONSERVATIVE)>.006
    return {"points":N,"flip_rate":round(flip/N,4),
      "dp_scaled_count":dp,"dp_scaled_expected":64,
      "chi2_partition_lo":round(chi(lo),1),
      "chi2_partition_hi":round(chi(hi),1)}


def gate_checks(seed):
    """Item 13: expected-total sum, no gate-averaging (proof)."""
    emin=math.sqrt(math.pi/2)*math.erf(CAP_K/math.sqrt(2))
    opened=LOG2_SQRT_NO+math.log2(emin)  # E[min(T,L)] steps log2
    step=opened+math.log2(PER_STEP_CONSERVATIVE/1000)+WASTE_BITS
    assert step>126.26  # opened run alone exceeds claim: expected only
    routing=opened-36+math.log2(PER_DP/1000)
    starts=math.log2(2**(opened-36)+2**(opened-46.7)+2**56)
    restart=starts+20-math.log2(1000)
    aux=[86.2,math.log2(1.024),54,56,92+math.log2(PER_STEP_CONSERVATIVE/1000)]
    tot=math.log2(sum(2**v for v in aux+[step+math.log2(GATE_G),
      routing+math.log2(GATE_G),restart+math.log2(GATE_G)]))
    unscaled=math.log2(sum(2**v for v in aux+[step+math.log2(GATE_G),
      routing,restart]))  # aux charged without g: still negligible
    assert abs(opened-127.825657)<1e-6 and abs(step-127.610268)<1e-6
    assert abs(routing-95.154493)<1e-6 and abs(restart-101.860739)<1e-6
    assert abs(tot-126.253777)<1e-6 and tot<126.26 and unscaled-tot<1e-7
    return {"opened_step_work_log2":round(step,6),
      "expected_total_log2":round(tot,6),"unscaled_aux_delta":round(unscaled-tot,9)}


def reg_checks(seed):
    """Item 14: kernel inlining/register allocation (kernel.md)."""
    facts=[]
    for text,n,nd,inp in ((MONT_MUL_SRC,125,22,8),(MONT_SQR_SRC,113,18,4)):
        prog=_parse_asm(text); ops={op for op,_ in prog}
        regs={a for _,args in prog for a in args if a.startswith("x") and a[1:].isdigit()}
        writes={args[0] for _,args in prog}
        assert len(prog)==n and len(regs)==nd and not ops&{"bl","ret","b"}
        assert not writes&{f"x{i}" for i in range(inp)}  # inputs survive
        assert not writes&{"x17","x18","x19"}  # consts survive
        if inp==4:
            assert not writes&{"x4","x5","x6","x7"}  # sqr leaves x4-x7
        # disjoint live-across: writes disjoint from inputs/consts and
        # from a renamed live-across bank disjoint from the pool.
        pool={int(r[1:]) for r in regs}
        live_across=[r for r in range(31) if r not in pool][:4]
        assert len(live_across)==4 or n==125  # mul pool 22 leaves 9 free
        assert not writes&{f"x{i}" for i in live_across}
        facts.append((n,nd))
    # A28 B25 C: inv_dx27 update31 lambda31 sqr28(conserv.) Y31.
    live=[16+3+3+5+1,22+3,22+5,22+5+4,22+5+4,18+6+4,22+5+4]
    assert live==[28,25,27,31,31,28,31] and max(live)<=31
    # const materialisation 5 (p0 1,p1 1,p3 3) + ptr setup
    # <=16, inside Fermat allowance: 384*125+21 < 0.8*2^16.
    assert 384*125+5+16<0.8*2**16
    assert PER_STEP_CONSERVATIVE==738+114+0.8+1.5+0+6==860.3
    return {"mul_sqr_instr_regs":facts,"live_sets":live,"spill_itemised":0,
            "spill_allowance_kept":6}


def degenerate_checks(seed):
    """Item 15: degenerate/redraw/epoch accounting (proof)."""
    import math
    epoch=2**36/2**46.7; l4=3/(4*2**56)*2**46.7/2; w=epoch+l4
    assert abs(epoch-2**-10.7)<1e-12 and abs(math.log2(1+w)-0.0017)<3e-5
    cold=0.390531*((1-math.exp(-8))-(1-math.exp(-8*(1-w)**2)))
    assert 0<cold<3e-6<2.5e-4  # detection loss inside margin
    assert 91.827+20-10-256<-154 and 28+math.log2(854856)-10-256<-218
    assert 129.5+1-256<-125  # expected dx=0 substitutions at cap
    return {"epoch_discard_frac":round(epoch,6),"waste":round(w,6),
            "cold_loss":cold}

def read_seed():
    try:
        data = sys.stdin.read()
        return int(json.loads(data)["seed"])
    except Exception:
        try:
            return int(sys.argv[1])
        except Exception:
            return 20261223


if __name__ == "__main__":
    print(json.dumps(checks(read_seed())))
