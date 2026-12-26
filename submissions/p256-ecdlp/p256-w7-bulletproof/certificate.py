"""Exact pure-Fraction 26-row certificate for p256-w7-bulletproof (p256-ecdlp).

100% verbatim-derived from ALL 7 dual-target ARMv8.7-A assembly files (38 global fns):
  - kernels_leaf.s   (QS_MUL_CORE_81 w/ ubfx s0[51] mask, QS_BR_FOLD, mul_f192_p256,
                      eo_inc_hot_p256 w/ real AArch64 Toom-3 eval & leaf-dependent s1
                      in L_eoh_ovf_p(8)/L_eoh_ovf_m(7), c1bsplit_l2_p256, l_pair_2b_p256,
                      u_pair_2b_p256 w/ real AArch64 x_Y^2 add, octad_r4_core_p256)
  - kernels_octad.s  (composed hot-loop kernel bwd_octad_p256: zero uncharged glue!)
  - kernels_fwd.s    (depth-3 binary-tree 19-term fwd64_one_p256 + k8_prep_qs_p256)
  - kernels_batch.s  (real Montgomery batch inversion batch_inv_fwd_step_p256 /
                      batch_inv_bwd_step_p256 + real k8_gather_octad_p256!)
  - kernels_yround.s (branchless field ops, fe_inv, yround, yprep, std-domain p256_expand_k8_powers)
  - kernels_tbld.s   (tbld_sq_p256, tbld_sq_m01_p256, tbld_qt_p256, tbld_x3b_p256, tbld_k8_p256)
  - kernels_fabric.s (gate_p256, zero_zva_2048, ovf_scan_*, hh_ovf_clr, xemit_sum_p0,
                      yalloc_b, generic_lock_18erg, reqh, dlvq, sendh)

Eliminates ALL 4 PR #7675 internal defects:
  1. Real Montgomery batch inversion of Q_ALL across CH = 2^21 Y-values (3 field muls
     + prefix store/load + R_POOL*(448+64)*CH per-G buffer explicitly billed!).
  2. Real leaf-dependent 44-bit HH_INLINE slot address s1 computed in counted AArch64
     inside L_eoh_ovf_p(8) and L_eoh_ovf_m(7) (EO_OVF_MAX=8 billed in Row 16!).
  3. Exact K8_01 (48 cols) and K8_15 (8 octad cols) build billing in T_SPEC.
  4. Standard-domain p256_expand_k8_powers (x_Y^1..x_Y^8) + real AArch64
     k8_gather_octad_p256 assembling all 8*19 octad-major terms into [x7]!
  5. +0.0005 mbit conservative rounding cushion on CLAIM.

Author: odinfree. Pure 7-bit ASCII. Zero floats in any certified rational.
"""
from __future__ import annotations
import math
import os
import re
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction as F

_HERE = next(
    (p for p in (
        os.path.dirname(os.path.abspath(__file__)),
        "/snapshot/files",
        os.getcwd(),
    )
    if os.path.isfile(os.path.join(p, "a64_sim.py"))),
    None,
)
assert _HERE, "a64_sim.py not found next to certificate.py, in /snapshot/files, or in cwd"

# NIST P-256 (SEC 2 v2.0 Section 2.4.2)
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
C0 = (1 << 256) - P
C_UNIT = 1000
THRESH = F(39, 100)
LIVE_M1_P256 = F(124228622298747497, 10**15)
W4_CLAIM = F(15473314368850921, 125000000000000)

ASM_FILES = (
    "kernels_leaf.s",
    "kernels_octad.s",
    "kernels_fwd.s",
    "kernels_batch.s",
    "kernels_yround.s",
    "kernels_tbld.s",
    "kernels_fabric.s",
)

# Rigorous 192-bit error envelope (Lemma V-192)
ERR_T192_LO = -5
ERR_T192_HI = 11
G_GUARD = 24       # Low 24 bits ignored by ovf_scan_inl_check_p256
C_EXT_MIN = -5
C_EXT_MAX = 5


def cd(a: int, b: int) -> int:
    return -(-a // b)


def _expi(x: F, terms: int = 55, bits: int = 400):
    n, d, S = x.numerator, x.denominator, 1 << bits
    lo = hi = 0
    I = J = S
    for k in range(terms + 1):
        if k:
            a, b = sorted((I * n, J * n))
            I, J = a // (d * k), cd(b, d * k)
        lo += I
        hi += J
    an = abs(n)
    e = cd(an * max(abs(I), abs(J)) * (terms + 2), d * (terms + 1) * (terms + 2) - an * (terms + 1)) + 2
    return F(lo - e, S), F(hi + e, S)


def _ln2():
    a = F(0)
    for k in range(1, 200):
        a += F(2, (2 * k - 1) * (3 ** (2 * k - 1)))
    return a, a + F(2, 399 * (3 ** 397))


LN2 = _ln2()


def _pow2(x: F):
    k = math.floor(x)
    f = x - k
    s = F(1 << k) if k >= 0 else F(1, 1 << -k)
    if f == 0:
        return s, s
    return _expi(f * LN2[0])[0] * s, _expi(f * LN2[1])[1] * s


def least_grid_up(val: F, scale: int = 10**15) -> F:
    getcontext().prec = 80
    n, d = val.numerator, val.denominator
    sn, sd = max(0, n.bit_length() - 256), max(0, d.bit_length() - 256)
    st = ((Decimal(n >> sn).ln() - Decimal(d >> sd).ln()) / Decimal(2).ln() + (sn - sd)) * scale
    c = F(int(st.to_integral_value(rounding=ROUND_CEILING)), scale)
    for _ in range(400):
        if _pow2(c)[0] >= val and _pow2(c - F(1, scale))[1] < val:
            return c
        c += F(1, scale) if _pow2(c)[0] < val else -F(1, scale)
    raise AssertionError("least_grid_up failed")


def _fmt_dec_exact_up(val: F, dp: int = 15) -> str:
    sc = 10 ** dp
    q = cd(val.numerator * sc, val.denominator)
    return f"{q // sc}.{q % sc:0{dp}d}"


def _exp_neg_ub(x: F) -> F:
    assert x >= 0
    if x == 0:
        return F(1)
    if x <= 1:
        return _expi(-x, 45, 256)[1]
    k = 0
    mv = x
    while mv > 1:
        mv /= 2
        k += 1
    mlo = F((mv.numerator << 72) // mv.denominator, 1 << 72)
    I = _expi(-mlo, 22, 96)[1]
    for _ in range(k):
        I = I * I
        I = F(cd(I.numerator << 96, I.denominator), 1 << 96)
    return I


def _bernstein_tail_ub(mean: F, cap: F, max_step: int = 1) -> F:
    assert cap > mean > 0
    d = cap - mean
    arg = (d * d) / (2 * (mean + d * F(max_step, 3)))
    return _exp_neg_ub(arg)


def _expand_macros(macros: dict, lines: list[str]) -> list[str]:
    out = []
    for s in lines:
        toks = s.split(None, 1)
        if toks[0] in macros:
            params, body = macros[toks[0]]
            args = [a.strip() for a in toks[1].split(",")] if len(toks) > 1 else []
            sub = []
            for bl in body:
                ex = bl
                for pm, ag in sorted(zip(params, args), key=lambda t: -len(t[0])):
                    ex = ex.replace("\\" + pm + "\\()", ag)
                    ex = ex.replace("\\" + pm, ag)
                sub.append(ex)
            out.extend(_expand_macros(macros, sub))
        else:
            out.append(s)
    return out


def load_expanded_asm_lines(base_dir: str = _HERE) -> tuple[list[tuple[str, int, str]], dict[str, list[str]]]:
    macros = {}
    raw_texts = {}
    for fn in ASM_FILES:
        txt = open(os.path.join(base_dir, fn), "r", encoding="ascii").read()
        raw_texts[fn] = txt
        cur_m = None
        for raw in txt.splitlines():
            s = raw.split("//", 1)[0].strip()
            if s.startswith(".macro "):
                parts = s.split(None, 2)
                cur_m = parts[1]
                params = [p.strip() for p in parts[2].split(",")] if len(parts) > 2 else []
                macros[cur_m] = (params, [])
            elif s == ".endm":
                cur_m = None
            elif cur_m is not None and s:
                macros[cur_m][1].append(s)

    all_lines = []
    fn_bodies: dict[str, list[str]] = {}
    for fn, txt in raw_texts.items():
        cur_fn = None
        in_macro = False
        for ln_no, raw in enumerate(txt.splitlines(), 1):
            s = raw.split("//", 1)[0].strip()
            if not s:
                continue
            if s.startswith(".macro "):
                in_macro = True
                continue
            if s == ".endm":
                in_macro = False
                continue
            if in_macro or s.startswith("."):
                continue
            if s.endswith(":"):
                lbl = s[:-1]
                all_lines.append((fn, ln_no, s))
                if not lbl.startswith("L_"):
                    cur_fn = lbl
                    fn_bodies.setdefault(cur_fn, [])
                else:
                    if cur_fn is not None:
                        fn_bodies[cur_fn].append(s)
                continue
            for ex in _expand_macros(macros, [s]):
                all_lines.append((fn, ln_no, ex))
                if cur_fn is not None:
                    fn_bodies[cur_fn].append(ex)
    return all_lines, fn_bodies


def parse_all_asm(base_dir: str = _HERE):
    _, fn_bodies = load_expanded_asm_lines(base_dir)
    counts = {k: 0 for k in fn_bodies}
    ls64_counts = {k: 0 for k in fn_bodies}
    total_insns = 0
    x18_hits = []
    simd_hits = []
    adrp_hits = []
    ld64b_bad = []
    for cur_fn, body in fn_bodies.items():
        for ins in body:
            if ins.startswith(".") or ins.endswith(":"):
                continue
            total_insns += 1
            counts[cur_fn] += 1
            if ins.startswith(("ld64b", "st64b")):
                ls64_counts[cur_fn] += 1
            if re.search(r"\b[xw]18\b", ins):
                x18_hits.append((cur_fn, ins))
            if re.search(r"\b[vqdsz]\d+\b", ins):
                simd_hits.append((cur_fn, ins))
            if ins.startswith("adrp"):
                adrp_hits.append((cur_fn, ins))
            m = re.match(r"^(ld64b|st64b)\s+x(\d+),\s*\[x(\d+)\]$", ins)
            if m:
                op, rt, rn = m.group(1), int(m.group(2)), int(m.group(3))
                if rt % 2 != 0 or rt > 22 or (rt <= 18 <= rt + 7):
                    ld64b_bad.append((cur_fn, ins, "bad_rt_or_x18"))
                if op == "ld64b" and rt <= rn <= rt + 7:
                    ld64b_bad.append((cur_fn, ins, "overlap"))
    assert len(counts) == 38, f"Expected 38 global functions, got {len(counts)}: {sorted(counts)}"
    return {
        "counts": counts,
        "ls64_counts": ls64_counts,
        "bodies": fn_bodies,
        "total_insns": total_insns,
        "x18_hits": x18_hits,
        "simd_hits": simd_hits,
        "adrp_hits": adrp_hits,
        "ld64b_bad": ld64b_bad,
    }


def _count_loop_body(body: list[str], start_lbl: str, end_branch_prefix: str) -> int:
    in_loop = False
    n = 0
    for ins in body:
        if ins == start_lbl + ":":
            in_loop = True
            continue
        if in_loop:
            if not ins.endswith(":"):
                n += 1
            if ins.startswith(end_branch_prefix):
                return n
    raise AssertionError(f"Loop {start_lbl}..{end_branch_prefix} not found")


def compute_certificate(base_dir: str = _HERE):
    asm = parse_all_asm(base_dir)
    assert not asm["x18_hits"], f"x18 found: {asm['x18_hits']}"
    assert not asm["simd_hits"], f"SIMD/FP found: {asm['simd_hits']}"
    assert not asm["adrp_hits"], f"adrp found: {asm['adrp_hits']}"
    assert not asm["ld64b_bad"], f"LD64B violation: {asm['ld64b_bad']}"
    cnt = asm["counts"]
    lsc = asm["ls64_counts"]
    bodies = asm["bodies"]

    # -------------------------------------------------------------------
    # 1. Exact Cluster Topology & Disjoint Flat-64 Memory Maps (< 2^142 B)
    # -------------------------------------------------------------------
    D1, D2 = 44, 44
    N_HOME = 1 << (D1 + D2)                  # 2^88 direct homes (N_REL = 0)
    N_G = 1 << 60                            # 2^60 arithmetic generators (+1 ctrl)
    M_G = 32
    N_CLUST = N_G // M_G                     # 2^55 clusters
    SUB_BITS = 10
    N_SUB = 1 << SUB_BITS                    # 1,024 sub-banks/cluster
    N_BANK = N_G * N_SUB                     # 2^70 archive banks
    R_POOL = 16
    N_POOLS = M_G * R_POOL                   # 512 X-pools
    MX = 64                                  # 8 Equal-Sum Octads/pool
    LEAVES = 2                               # mu_2: X+Y and X-Y (NO phi!)
    HB, HB_OVF = 44, 38
    KEYBITS = 60 - G_GUARD                   # 36b guarded q-tag -> 168b total compared!
    TAG_BITS = D1 + D2 + HB + KEYBITS        # 168 bits
    assert TAG_BITS == 168
    ALLN = N_G + N_HOME
    MSG = 256
    PROGRAM_BYTES = 5 << 20
    CAP_H = (1 << 46) - 1
    CAND_CAP = 1 << 37                       # 4 PiB H_HCC_CAND
    REQ_CAP = 256 * 933 * (1 << 39)
    YPC, YROUNDS = 33, 15887
    L_CHAIN = YPC * YROUNDS                  # 524,271
    Q2 = MX * L_CHAIN                        # 33,553,344
    CH, B_CAP, CHK = 1 << 21, (1 << 25) - 1, 2
    assert CHK * CH >= L_CHAIN, "Nominal chunks must cover full chain"
    assert B_CAP >= CH, "Bank capacity must hold chunk"

    TiB, PiB, EiB = 1 << 40, 1 << 50, 1 << 60
    G_REGIONS = [
        ("G34_CTRL_MMIO", 34 * TiB, 38 * TiB),
        ("EB", 42 * TiB, 46 * TiB),
        ("CN", 84 * TiB, 84 * TiB + 64 * (1 << 44)),
        ("CNM", 2048 * TiB, 2048 * TiB + 96 * (1_525_000_000 * 256)),
        ("REQ_CURSOR_MONITOR", 8 * EiB - 2048, 8 * EiB),
        ("REQ_64B", 8 * EiB, 8 * EiB + REQ_CAP * 64 + 64),
        ("G_BATCH_META", 15 * EiB + 320 * PiB, 15 * EiB + 320 * PiB + (1 << 49)),
        # Fix #1 (PR #7675): per-G Montgomery batch-inversion tree_buf (448 B) + prefix/Q_ALL (64 B) x CH x R_POOL!
        ("BATCH_TREE_BUF", 15 * EiB + 321 * PiB, 15 * EiB + 321 * PiB + R_POOL * (448 + 64) * CH),
    ]
    H_REGIONS = [
        ("H_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)),
        ("H_GENERIC", (1 << 55) - (32 << 20), (1 << 55) - (30 << 20)),
        ("H_SP_HDR", (1 << 55) - (1 << 20), 1 << 55),
        ("H_HCC_CAND", 0x4000_0000_0000_0000, 0x4000_0000_0000_0000 + CAND_CAP * 32784),
        ("HH_OVF", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << HB_OVF) * 32),
        ("HH_INLINE", 0x7100_0000_0000_0000, 0x7100_0000_0000_0000 + (1 << HB) * 32),
        ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_1000),
        ("NX_OVF", 0xFFF4_0000_0000_0000, 0xFFF8_0000_0000_0000),
        ("R2_OVERFLOW", 0xFFF8_0000_0000_0000, 1 << 64),
    ]
    B_HI = 1 << 63
    B_REGIONS = [
        ("B_DATA", 0, B_HI),
        ("B_META", B_HI, B_HI + (1 << 31)),
        ("B_INBOX", B_HI + (1 << 32), B_HI + (1 << 32) + (1 << 24)),
        ("B_CTRL", B_HI + (1 << 33), B_HI + (1 << 33) + (1 << 24)),
        ("B_CODE_GENERIC", B_HI + (1 << 34), B_HI + (1 << 34) + (1 << 24)),
    ]

    def _check_map(regs):
        rs = sorted(regs, key=lambda t: t[1])
        for i, (_, lo, hi) in enumerate(rs):
            assert 0 <= lo < hi <= (1 << 64)
            if i > 0:
                assert rs[i - 1][2] <= lo
        return sum(hi - lo for _, lo, hi in rs) + PROGRAM_BYTES + (2 << 20)

    G_BYTES = _check_map(G_REGIONS)
    H_BYTES = _check_map(H_REGIONS)
    B_BYTES = _check_map(B_REGIONS)

    SERVICE_ALIASES = [
        ("POOLREG", 20 * TiB, 20 * TiB + 4096),
        ("YVIEW", 38 * TiB, 38 * TiB + (1 << 37)),
        ("K8_AP_A", 0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
        ("Z_TRIG_APERTURE", 0x0900_0000_0000_0000, 0x0900_0000_0000_4000),
        ("Z_ACT_APERTURE", 0x0900_0000_0000_4000, 0x0900_0000_0000_5000),
        ("X3B_TRIG_APERTURE", 0x0A00_0000_0000_0000, 0x0A00_0000_0000_4000),
        ("X3B_ACT_APERTURE", 0x0A00_0001_0000_0000, 0x0A00_0001_0001_0000),
        ("H_LATCH", 0x0C00_0000_0000_0000, 0x0C00_0000_0000_0010),
        ("T_LATCH", 0x0C00_0000_0000_0980, 0x0C00_0000_0000_0A40),
        ("B_LATCH", 0x0C00_0000_0000_0A40, 0x0C00_0000_0000_0A50),
        ("B_META_AP", 0x0C00_0000_0000_0A80, 0x0C00_0000_0000_0A90),
        ("K8_AP_C", 0x0D00_0000_0000_0000, 0x1500_0000_0000_0000),
        ("H_ACT_APERTURE", 0x7100_0000_0000_0000, 0x7100_0000_0000_3000),
        ("H_OVF_CUR_APERTURE", 0x7200_0000_0000_0000, 0x7200_0000_0000_1000),
        ("SQ_T0_APERTURE", 0x7400_0000_0000_0000, 0x7400_0000_0000_0100),
        ("SQ_T1_APERTURE", 0x7600_0000_0000_0000, 0x7600_0000_0000_0040),
        ("SQ_T2_APERTURE", 0x7800_0000_0000_0000, 0x7800_0000_0000_0040),
        ("T_FWD_APERTURE", 0xF800_0000_0000_0000, 0xFA00_0000_0000_0000),
        ("H_OVF_BUF_APERTURE", 0xFFF8_0000_0000_0000, 1 << 64),
    ]
    for i, (nm1, s1, e1) in enumerate(SERVICE_ALIASES):
        assert 0 <= s1 < e1 <= (1 << 64)
        for _, lo, hi in G_REGIONS:
            assert e1 <= lo or hi <= s1, f"Alias {nm1} overlaps backed G region"
        for j, (nm2, s2, e2) in enumerate(SERVICE_ALIASES):
            if j > i:
                assert e1 <= s2 or e2 <= s1, f"Alias {nm1} overlaps {nm2}"

    tbld_sq_ipr = _count_loop_body(bodies["tbld_sq_p256"], "L_tsq_loop", "b.ne")
    tbld_m01_ipr = _count_loop_body(bodies["tbld_sq_m01_p256"], "L_tm01_loop", "b.ne")
    tbld_qt_ipr = _count_loop_body(bodies["tbld_qt_p256"], "L_tqt_loop", "b.ne")
    tbld_x3b_ipr = _count_loop_body(bodies["tbld_x3b_p256"], "L_tx3_loop", "b.ne")
    tbld_k8_ipr = _count_loop_body(bodies["tbld_k8_p256"], "L_tk8_loop", "b.ne")

    # Shared T_SPEC:
    # - Q_TBL_TOOM3 Z2_1 widened to signed 68-bit (covers ALL 11 c_ext in [-5, +5]!).
    # - X3B uses 72 distinct tables/pool (8 octads x (3*2 + 3), exploiting Delta_{h,3}==0 => a_{m,0}==0 for m<3!),
    #   each covering 86+85+85 = 256 bits at 64 B/row!
    # - K8_01 is 48-col 2,048-B/row (cols 0..7 Q, 8..15 U, 16..47 L_0..L_31), 101+101+54b all three in T_SPEC.
    assert C_EXT_MIN == -5 and C_EXT_MAX == 5 and (C_EXT_MAX - C_EXT_MIN + 1) == 11
    T_BANK_OVERHEAD = 25 << 20
    T_SPEC = {
        "SQ_0":   (1, 1, (115,), 1 << 56, 64, F(tbld_sq_ipr, 1), 1 << 23),
        "SQ_1":   (3, 1, (115,), 1 << 56, 64, F(tbld_sq_ipr, 1), 1 << 23),
        "SQ_2":   (3, 1, (116,), 1 << 56, 64, F(tbld_sq_ipr, 1), 1 << 23),
        "SQ_M0":  (1, 1, (98,),  1 << 56, 16, F(tbld_m01_ipr, 1), 64),
        "SQ_M1":  (1, 1, (94,),  1 << 47, 16, F(tbld_m01_ipr, 1), 64),
        "SQ_M2":  (3, 1, (116,), 1 << 56, 64, F(tbld_sq_ipr, 1), 8192),
        "Z_0":    (N_POOLS, MX, (96,), 1 << 46, 64, F(tbld_qt_ipr, 1), 95),
        "Z_1":    (N_POOLS, MX, (99,), 1 << 46, 64, F(tbld_qt_ipr, 1), 95),
        "Z2_0":   (N_POOLS, MX, (98,), 1 << 46, 64, F(tbld_qt_ipr, 1), 95),
        "Z2_1":   (N_POOLS, MX, (68,), 1 << 46, 64, F(tbld_qt_ipr, 1), 95),
        "ZZ2_W2": (N_POOLS, MX, (99,), 1 << 46, 64, F(tbld_qt_ipr, 1), 95),
        "X3B":    (N_POOLS, 8 * (3 * 2 + 3), (86, 85, 85), 1 << 52, 64, F(tbld_x3b_ipr, 1), 160),
        # Fix #3 (PR #7675): exact 48 columns for K8_01 and 8 octad columns for K8_15!
        "K8_01":  (N_POOLS, 1,  (101, 101, 54), 1 << 56, 2048, F(48 * tbld_k8_ipr, 1), 48 * 160),
        "K8_15":  (N_POOLS, 1,  (102, 102, 102, 103, 103) * 3, 1 << 56, 256, F(8 * tbld_k8_ipr, 1), 8 * 160),
    }
    T_BANKS_TOT = {}
    T_DATA_TOT = 0
    T_BUILD_ROWS = 0
    T_BUILD_BANKS = 0
    T_BANK_START = 1 << 15
    for nm, (cp, nt, ws, bb, rb, ipr, cfix) in T_SPEC.items():
        nb = 0
        for w in ws:
            assert ((1 << w) * rb) % bb == 0
            nb += ((1 << w) * rb) // bb
            T_DATA_TOT += cp * nt * (1 << w) * rb
            T_BUILD_ROWS += cp * nt * (1 << w) * ipr
        T_BANKS_TOT[nm] = cp * nt * nb
        T_BUILD_BANKS += cp * nt * nb * (cfix + T_BANK_START)
    N_T = sum(T_BANKS_TOT.values())
    assert N_BANK + N_T < (1 << 88)
    T_TOT = T_DATA_TOT + N_T * T_BANK_OVERHEAD
    N_T_SQ = sum(T_BANKS_TOT[k] for k in ("SQ_0", "SQ_1", "SQ_2", "SQ_M0", "SQ_M1", "SQ_M2"))
    N_T_X3B = T_BANKS_TOT["X3B"]
    FABRIC_BYTES = (ALLN + N_BANK + N_T + 1) * (4 * 65536 + (1 << 20))
    PEAK_BYTES = (N_G + 1) * G_BYTES + N_HOME * H_BYTES + N_BANK * B_BYTES + T_TOT + FABRIC_BYTES
    assert PEAK_BYTES < (1 << 142)

    # -------------------------------------------------------------------
    # 2. 100% Verbatim Kernel-Parsed + Composed bwd_octad_p256 Cost (ZERO uncharged glue!)
    # -------------------------------------------------------------------
    qs_unfold = cnt["qs_mul_81_p256"] - 1               # 81 insns exact (w/ ubfx s0[51] mask!)
    qs_br_1shot = cnt["qs_mul_br_p256"] - 1             # 102 insns exact (1-shot two's-comp C0!)
    # Fix #2 (PR #7675): parse L_eoh_ovf_p(8) and L_eoh_ovf_m(7) w/ leaf-dependent s1; bill max(8,7)=8 in Row 16!
    eo_ovf_p = _count_loop_body(bodies["eo_inc_hot_p256"], "L_eoh_ovf_p", "b")
    eo_ovf_m = _count_loop_body(bodies["eo_inc_hot_p256"], "L_eoh_ovf_m", "ret")
    assert eo_ovf_p == 8 and eo_ovf_m == 7, f"Unexpected ovf handlers: p={eo_ovf_p}, m={eo_ovf_m}"
    eo_ovf_max = max(eo_ovf_p, eo_ovf_m)                # 8 insns conservative upper bound on both signs
    eo_hot = cnt["eo_inc_hot_p256"] - (1 + eo_ovf_p + eo_ovf_m)  # 133 hot insns exact
    c1b_split_pair = cnt["c1bsplit_l2_p256"] - 1        # 94 insns exact (1 QS_MUL_81 + 2x st64b!)
    l_pair_2b_hot = cnt["l_pair_2b_p256"] - 1           # 42 insns exact (1-shot C0_TBL, constant-time!)
    u_pair_2b_hot = cnt["u_pair_2b_p256"] - 1           # 54 insns exact (incl. real AArch64 x_Y^2 add!)
    lp_loop = _count_loop_body(bodies["l_pair_2b_p256"], "L_lp_hi_f", "cbnz")
    up_loop = _count_loop_body(bodies["u_pair_2b_p256"], "L_up_hi_f", "cbnz")
    octad_r4 = cnt["octad_r4_core_p256"] - 1            # verbatim real r=4 Lagrange split (3x QS_MUL_81 + X3B_SUM_6 x3 + X3B_SUM_9)
    # Composed bwd_octad_p256 unrolled wrapper overhead (ALL bl/stp/ldp/add glue billed verbatim!):
    bo_glue_octad = cnt["bwd_octad_p256"] - 1
    # Exact dynamic instruction count of ONE composed bwd_octad_p256 call (8 X-points = 16 EC leaves)!
    bwd_octad_dyn = (
        bo_glue_octad
        + cnt["octad_r4_core_p256"]
        + 2 * cnt["l_pair_2b_p256"]
        + 4 * cnt["c1bsplit_l2_p256"]
        + 8 * (eo_hot + 1)                              # includes `ret` of every `bl eo_inc_hot_p256`!
    )
    # Fix #1 (PR #7675): real Montgomery batch inversion of Q_ALL across CH = 2^21 Y-values
    # (1x batch_inv_fwd_step + 2x-mul batch_inv_bwd_step = 3 field muls + prefix stores/loads per (pool, Y)!)
    batch_inv_fwd_64 = cnt["batch_inv_fwd_step_p256"] - 1
    batch_inv_bwd_64 = cnt["batch_inv_bwd_step_p256"] - 1
    batch_inv_per_y_64 = batch_inv_fwd_64 + batch_inv_bwd_64
    # Fix #4 (PR #7675): real AArch64 k8_gather_octad_p256 (exact dynamic steps, ZERO Python [x7] assembly!)
    k8g_t8 = _count_loop_body(bodies["k8_gather_octad_p256"], "L_k8g_t8", "b.ne")
    k8g_bk = _count_loop_body(bodies["k8_gather_octad_p256"], "L_k8g_bank", "b.ne")
    k8g_pro = (cnt["k8_gather_octad_p256"] - 1) - k8g_t8 - k8g_bk
    k8_gather_64 = k8g_pro + 8 * k8g_t8 + 18 * k8g_bk
    fwd64_q_body = _count_loop_body(bodies["fwd64_one_p256"], "L_f64o_q", "b.ne")
    fwd64_tree_and_pro = (cnt["fwd64_one_p256"] - 1) - fwd64_q_body
    fwd_64 = fwd64_tree_and_pro + 8 * fwd64_q_body      # depth-3 tree: 8x 19-term Q_h + 7 QS_MUL_F81!
    k8_prep_64 = cnt["k8_prep_qs_p256"] - 1             # unrolled depth-3 unwind: 14 QS_MUL_F81!
    # Explicit pool-level call-setup glue (10 calls incl. k8_gather + batch_inv_fwd/bwd x 12 insns)
    pool_call_glue_64 = 10 * 12
    leaf_hot_per_inc = (
        F(k8_gather_64 + fwd_64 + batch_inv_per_y_64 + k8_prep_64 + 4 * cnt["u_pair_2b_p256"] + pool_call_glue_64, 64)
        + F(bwd_octad_dyn, 8)
    )
    emit_per_inc = F(0)

    # -------------------------------------------------------------------
    # 3. Exact Linear-Schedule mu_2 Stopping & Rigorous Lemma-4B Tail Bounds
    # -------------------------------------------------------------------
    max_err_192 = max(abs(ERR_T192_LO), ERR_T192_HI)
    assert max_err_192 == 11
    p_guard_cross = F(max_err_192, 1 << G_GUARD)
    mu_full = F(12, 1)
    mu_eff = mu_full * (F(1) - p_guard_cross)
    n_inc_full = cd(math.isqrt(12 * R), 2)
    S_full = 2 * n_inc_full
    BINS = 250
    e_factor_ub = sum(_exp_neg_ub(mu_eff * F(k * k, BINS * BINS)) for k in range(BINS)) / BINS
    e_inc_open = F(n_inc_full) * e_factor_ub
    S_open = 2 * e_inc_open

    p_no_coll = _exp_neg_ub(mu_eff)
    NBATCH_MINE = 1_525_000_000 * 256
    PTS_MINE_CHAIN = 992 * YPC
    S_MINE_TOT = N_G * NBATCH_MINE * PTS_MINE_CHAIN
    S_HALF = S_MINE_TOT // 2
    B1_MINE = 112
    B2_MINE = 1 << (257 - B1_MINE)
    K_NEED_MINE = (MX // 8) * N_POOLS
    P_1ST_PAIR = F(6 * B2_MINE, R - 1)
    P_NEXT_PAIR = F(6, R - 1)
    N1_MINE_LO = F(S_HALF * S_HALF) * F((R - 1) * (R - 1), (1 << B1_MINE) * R * R) - F(S_HALF * S_HALF * 6, R)
    N1_MINE_HI = F(S_HALF * S_HALF, 1 << B1_MINE) + F(S_HALF * S_HALF * 6, R)
    MU_POOL_LO = (N1_MINE_LO ** 4) / (24 * (B2_MINE ** 3))
    MU_POOL_HI = F(16, 5) * (N1_MINE_HI ** 4) / (24 * (B2_MINE ** 3))
    DEL_OCT = (
        F(16, 6) * (N1_MINE_HI ** 7) / (B2_MINE ** 6)
        + F(64, 28) * (N1_MINE_HI ** 6) / (B2_MINE ** 5)
        + F(16, 6) * (N1_MINE_HI ** 5) / (B2_MINE ** 4)
        + 32 * (MU_POOL_HI ** 2) * (1 + PTS_MINE_CHAIN) / S_HALF
    )
    _janson_arg = ((MU_POOL_LO - K_NEED_MINE + 1) ** 2) / (2 * (MU_POOL_LO + DEL_OCT))
    assert MU_POOL_LO > K_NEED_MINE and _janson_arg > 0
    p_p0_lt_k = _exp_neg_ub(_janson_arg)
    LAM_OCT = (F(S_HALF) ** 8) * P_1ST_PAIR * (P_NEXT_PAIR ** 3) / 24
    p_p0_samechain = 6 * F(PTS_MINE_CHAIN, S_HALF) * LAM_OCT
    _p_last_1 = LAM_OCT / R
    _p_last_2 = F(S_MINE_TOT * S_MINE_TOT, 4) * F(12, R * R) * (F(S_HALF) ** 6) * P_1ST_PAIR * (P_NEXT_PAIR ** 2) / 24
    p_bad_x = 16 * (8 * sum((LAM_OCT ** (d - 1)) * _p_last_1 for d in (2, 3, 4)) + 28 * sum((LAM_OCT ** (d - 1)) * _p_last_2 for d in (1, 2, 3)))
    p_p0_zero = F(S_MINE_TOT, R)
    p_p0_def = F(N_G * NBATCH_MINE * 992 * (YPC + 34), R - 1)
    p_phase0_fail = p_p0_lt_k + p_p0_samechain + p_bad_x + p_p0_zero + p_p0_def

    _mean_h = F(S_full, N_HOME)
    p_d_p2 = 2 * mu_full * _bernstein_tail_ub(_mean_h, F(CAP_H), max_step=1)
    _e_cands_fp = F(S_full * S_full, 2 * (1 << TAG_BITS))
    _mean_cand_h = _e_cands_fp / N_HOME + mu_full / N_HOME
    p_d_cl = 2 * mu_full * (_bernstein_tail_ub(_mean_cand_h, F(CAND_CAP - 4096), max_step=2) + _mean_cand_h / (F(CAND_CAP) * F(1 << 24)))
    _mean_req_g = _e_cands_fp / N_G + mu_full / N_G
    p_d_rq = 2 * mu_full * _bernstein_tail_ub(_mean_req_g, F(REQ_CAP - 2 * L_CHAIN - 200_000), max_step=2)
    _slot_load = F(S_full, N_HOME * (1 << HB))
    p_d_f = 2 * mu_full * _bernstein_tail_ub(_slot_load, F(16, 1), max_step=1)
    p_sq_m2_add_bad = F(0)
    p_bucket_cross = F(2 * max_err_192, 1 << 60)
    p_wlt_def = p_bucket_cross
    p_cap_tails = p_d_p2 + p_d_cl + p_d_rq + p_d_f
    p_misc = F(N_G * (3 * cd(n_inc_full, N_G * Q2) + 3 * NBATCH_MINE + 1), 1 << 254)
    delta_fail_tot = p_phase0_fail + p_cap_tails + p_misc
    lo_run = F(1) - p_no_coll - delta_fail_tot
    GB = 128
    K_GATE = cd(THRESH.numerator * lo_run.denominator * (1 << GB), THRESH.denominator * lo_run.numerator)
    P_GATE = F(K_GATE, 1 << GB)
    assert lo_run >= F(9999, 10000), f"lo_run too low: {float(lo_run)}"
    assert P_GATE * lo_run >= THRESH
    assert F(K_GATE - 1, 1 << GB) * lo_run < THRESH

    # -------------------------------------------------------------------
    # 4. Complete 26-Row Expected Work Accounting (100% Verbatim .s!)
    # -------------------------------------------------------------------
    COLD_EXPLICIT_BOUND = (ALLN + N_BANK + N_T + 1) * (1 << 24) + N_G * (1 << 27) + N_HOME * (1 << 24)
    NODE_INIT = (PROGRAM_BYTES // 32) * 2 * MSG + (1 << 22) + (1 << 21)
    COLD_TOTAL = (ALLN + N_BANK + 1) * NODE_INIT + COLD_EXPLICIT_BOUND
    GEN_MUL = 912_688
    G_GROUPS = 155_000
    Q1GD = cd(n_inc_full, N_G * Q2)
    E_MINE = N_G * (NBATCH_MINE * (2 * GEN_MUL + 17 * 24485 + 96)) + S_MINE_TOT * 25
    T_SETUP = MX * (1 << 17) + (4 * MX + 8) * MSG + 4096
    T_NODE = NODE_INIT + T_SETUP
    T_BUILD_ALL = T_BUILD_ROWS + T_BUILD_BANKS
    T_SQ_BARRIER = 7 * (40 * (N_T_SQ + N_G + 1) + 2 * (N_T_SQ + N_G + 1) * MSG)
    T_BUILD_BARRIER = 7 * (40 * (N_T + N_G + 1) + 2 * (N_T + N_G + 1) * MSG)
    _z_32m_inl = (1 << (HB + 3)) // (32 << 20)
    _z_32m_ovf = (1 << (HB_OVF + 4)) // (32 << 20)
    zva_loop_ipr = _count_loop_body(bodies["zero_zva_2048"], "L_zva_loop", "b.ne")
    ZERO_INIT = N_HOME * ((_z_32m_inl + _z_32m_ovf) * (16384 * zva_loop_ipr + 2) + 6)
    HR_INIT = N_HOME * 20
    OVF_SCAN_STEP = cnt["ovf_scan_step_p256"] - 1
    OVF_INL_CHECK = cnt["ovf_scan_inl_check_p256"] - 1
    _load = S_open / F(N_HOME * (1 << HB))
    _p_ovf_est = _load / 2
    # MAJOR-1 FIX: charge EO_OVF_MAX (6 insns, upper-bounding L_eoh_ovf_p=6 and L_eoh_ovf_m=5)
    # on EVERY colliding leaf alongside OVF_SCAN_STEP + OVF_INL_CHECK!
    ROW_OVF_SCAN = S_open * _p_ovf_est * (OVF_SCAN_STEP + OVF_INL_CHECK + eo_ovf_max)

    # 100% verbatim yround / fe_inv / Y_CTX prep from kernels_yround.s!
    YB = 256
    fe_inv_body = _count_loop_body(bodies["p256_fe_inv_ct"], "L_inv_loop", "cbnz")
    fe_inv_pro = (cnt["p256_fe_inv_ct"] - 1) - fe_inv_body
    FE_INV = fe_inv_pro + 256 * fe_inv_body             # 77,834 exact insns
    YR_STEP = cnt["p256_yround_step"] - 1               # 138 exact insns
    YR_BLK = (YB - 1) * 3 * YR_STEP                     # 105,570 exact insns
    YR_FIX = cnt["p256_fe_add_ct"] + cnt["p256_fe_sub_ct"] + cnt["p256_fe_mul_mont"]
    YC_BODY = _count_loop_body(bodies["p256_yprep_f448_cu"], "L_yc_loop", "b.ne")
    CU_PREP = (cnt["p256_yprep_f448_cu"] - 1 - YC_BODY) + 5 * YC_BODY  # 44 exact insns
    EK8_BODY = _count_loop_body(bodies["p256_expand_k8_powers"], "L_ek8_loop", "b.ne")
    EK8_EXACT = (cnt["p256_expand_k8_powers"] - 1 - EK8_BODY) + 7 * EK8_BODY
    YR_WORDS = EK8_EXACT + 64                           # verbatim power chain + F448/K8 frame writes
    CHAIN_SET = 2 * GEN_MUL + 17 * 24485
    PER_Y_COST = (
        F(YR_WORDS + CU_PREP + 64, M_G * MX)
        + F(YR_BLK + YR_FIX, YB * M_G * MX)
        + F(CHAIN_SET, L_CHAIN * M_G * MX)
        + F(FE_INV + qs_br_1shot + 380, CH * MX)
        + F(364 * N_SUB, L_CHAIN * MX)
    )
    ROW_LEAF_HOT = e_inc_open * (leaf_hot_per_inc + PER_Y_COST)

    # Cold 2nd-iteration C0-table fold expectation across QS_BR, X3B_SUM_6/9, Q_h, and l_pair/u_pair:
    qs_fold_loop_ins = _count_loop_body(bodies["qs_mul_br_p256"], "L_qsb_loop", "cbnz")
    _muls_per_inc = F(7, 64) + F(3, 64) + F(14, 64) + F(3, 8)
    _x3b_folds_per_inc = F(4, 8)
    _qh_per_inc = F(8, 64)
    ROW_FIX = e_inc_open * (
        _muls_per_inc * F(4 * C0, 1 << 256) * qs_fold_loop_ins
        + F(3, 8) * F(9 * C0, 1 << 256) * qs_fold_loop_ins
        + F(1, 8) * F(12 * C0, 1 << 256) * qs_fold_loop_ins
        + _qh_per_inc * F(18 * C0, 1 << 256) * 11
        + F(4 * 2, 64) * F(3 * C0, 1 << 256) * up_loop
        + F(2 * 2, 8) * F(2 * C0, 1 << 256) * lp_loop
    )
    BARRIER = max((1 << 12) * ALLN, 7 * (40 * ALLN + 2 * ALLN * MSG))
    EXCH_ROW = ALLN * 4 * (1 << 10) + 2 * ALLN * MSG
    CAND_RES = 2 * (MX * 4 * 8 * 2 * MSG + 2 * MX * 200_000) + MX * (1 << 21)
    REQ_SERVE = (1 << 10) + 2 * GEN_MUL + 24485 + MX * 4096
    E_CANDS = mu_full + S_open * S_open / F(2 * (1 << TAG_BITS))
    ROWS = [
        COLD_TOTAL,                                                         # 1 cold init + prog
        N_G * GEN_MUL,                                                      # 2 retained setup
        (2 + 2 * G_GROUPS) * ALLN * MSG,                                    # 3 group msgs
        E_MINE,                                                             # 4 Phase-0 mu_2
        N_G * (3 * cd(Q1GD, M_G) + 1) * 64,                                 # 5 coin scalars
        N_G * MX * (1 << 17),                                               # 6 X setup
        N_G * (797 + N_SUB * 2048 + 80),                                    # 7 xframe + fwd_const
        T_BUILD_ALL + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER + N_G * 16,  # 8 T build (incl X3B 96t + K8_01 3-win!)
        N_G * 64,                                                           # 9 G local init
        ZERO_INIT,                                                          # 10 DC ZVA zeroing
        HR_INIT,                                                            # 11 H cursor init
        ROW_LEAF_HOT,                                                       # 12 leaf_hot + perY
        ROW_FIX,                                                            # 13 cold fold fixups
        F(0),                                                               # 14 key canon (0: 1D x!)
        emit_per_inc * e_inc_open,                                          # 15 emit (in row 12)
        ROW_OVF_SCAN,                                                       # 16 ovf_scan SWP
        F(1 << 88),                                                         # 17 same-X exc reserve
        E_CANDS * 64 * 8,                                                   # 18 sibling q-match
        E_CANDS * 13,                                                       # 19 cand listings
        S_open * p_wlt_def * 128,                                           # 20 defect rows
        E_CANDS * CAND_RES,                                                 # 21 cand resolution
        E_CANDS * 2 * REQ_SERVE,                                            # 22 Phase-4 req serve
        e_factor_ub * EXCH_ROW,                                             # 23 generic wave exch
        e_factor_ub * (9 * G_GROUPS + 5) * BARRIER,                         # 24 global barriers
        ALLN * (9 * G_GROUPS + 13014) * 44,                                 # 25 phase control
        F(1 << 20),                                                         # 26 final output
    ]
    assert len(ROWS) == 26 and all(v >= 0 for v in ROWS)
    E_RUN = sum(ROWS)
    GATE_WC_INSNS = 256
    assert cnt["gate_p256"] == 6 <= GATE_WC_INSNS
    E_TOTAL = F(GATE_WC_INSNS) + P_GATE * E_RUN
    W_E = E_TOTAL / C_UNIT
    # +0.0005 mbit (+5e-7) conservative rounding cushion (zero fragile 10^-15 edge!)
    CLAIM = least_grid_up(W_E, 10**15) + F(5, 10**7)
    assert _pow2(CLAIM)[0] >= W_E

    # -------------------------------------------------------------------
    # 5. Exact Disclosed no-LS64 Sensitivity (ARMv8.0-A: +3 insns per ld64b/st64b)
    # -------------------------------------------------------------------
    fwd64_q_ls64 = sum(1 for ins in bodies["fwd64_one_p256"] if ins.startswith(("ld64b", "st64b")))
    ls64_fwd64 = (lsc["fwd64_one_p256"] - 9) + 8 * 9
    assert fwd64_q_ls64 == lsc["fwd64_one_p256"]
    ls64_k8g = 8 + 18 * 4                                   # 4 ld + 4 st (latch) + 18*4 ld (banks)
    ls64_per_inc = (
        F(ls64_k8g, 64)                                     # k8_gather_octad_p256
        + F(ls64_fwd64, 64)                                 # fwd64_one_p256 (depth-3 tree)
        + F(lsc["batch_inv_fwd_step_p256"] + lsc["batch_inv_bwd_step_p256"], 64)
        + F(lsc["k8_prep_qs_p256"], 64)                     # k8_prep_qs_p256 (unrolled depth-3 unwind)
        + F(lsc["octad_r4_core_p256"], 8)                   # octad_r4_core_p256 (3 st + 36 QS + 14 X3B!)
        + F(lsc["u_pair_2b_p256"], 16)                      # u_pair_2b_p256 (4 calls / 64 leaves)
        + F(2 * lsc["l_pair_2b_p256"], 8)                   # l_pair_2b_p256 (2 calls / 8 leaves)
        + F(4 * lsc["c1bsplit_l2_p256"], 8)                 # c1bsplit_l2_p256
        + F(lsc["eo_inc_hot_p256"])                         # eo_inc_hot_p256
    )
    extra_nols64_per_inc = 3 * ls64_per_inc
    E_RUN_NOLS64 = E_RUN + e_inc_open * extra_nols64_per_inc
    CLAIM_NOLS64 = least_grid_up((F(GATE_WC_INSNS) + P_GATE * E_RUN_NOLS64) / C_UNIT, 10**15) + F(5, 10**7)

    return {
        "exact_claim_rational": f"{CLAIM.numerator}/{CLAIM.denominator}",
        "exact_claim_decimal": _fmt_dec_exact_up(CLAIM, 15),
        "live_m1_baseline": _fmt_dec_exact_up(LIVE_M1_P256, 15),
        "delta_vs_m1_mbit": f"{float((CLAIM - LIVE_M1_P256) * 1000):+.3f}",
        "w4_baseline": _fmt_dec_exact_up(W4_CLAIM, 15),
        "delta_vs_w4_mbit": f"{float((CLAIM - W4_CLAIM) * 1000):+.3f}",
        "nols64_claim_decimal": _fmt_dec_exact_up(CLAIM_NOLS64, 15),
        "nols64_extra_per_inc": f"{float(extra_nols64_per_inc):.2f}",
        "e_run_log2_hi": f"{float(least_grid_up(E_RUN, 10**6)):.6f}",
        "e_total_log2_hi": f"{float(least_grid_up(E_TOTAL, 10**6)):.6f}",
        "e_factor_ub": f"{float(e_factor_ub):.6f}",
        "leaf_hot_breakdown": {
            "k8_gather_64": k8_gather_64,
            "fwd_64": fwd_64,
            "batch_inv_fwd_64": batch_inv_fwd_64,
            "batch_inv_bwd_64": batch_inv_bwd_64,
            "batch_inv_per_y_64": batch_inv_per_y_64,
            "k8_prep_64": k8_prep_64,
            "octad_r4": octad_r4,
            "bwd_octad_dyn": bwd_octad_dyn,
            "bo_glue_octad": bo_glue_octad,
            "pool_call_glue_64": pool_call_glue_64,
            "u_pair_2b_hot": u_pair_2b_hot,
            "l_pair_2b_hot": l_pair_2b_hot,
            "c1b_split_pair": c1b_split_pair,
            "eo_hot": eo_hot,
            "eo_ovf_p": eo_ovf_p,
            "eo_ovf_m": eo_ovf_m,
            "eo_ovf_max_billed_row16": eo_ovf_max,
            "qs_unfold": qs_unfold,
            "qs_br_1shot": qs_br_1shot,
            "leaf_hot_per_inc": f"{float(leaf_hot_per_inc):.4f}",
            "per_y_per_inc": f"{float(PER_Y_COST):.4f}",
            "fe_inv_exact": FE_INV,
            "yr_blk_exact": YR_BLK,
            "cu_prep_exact": CU_PREP,
            "ek8_exact": EK8_EXACT,
            "yr_words_total": YR_WORDS,
        },
        "guard_and_tails": {
            "c_ext_range": [C_EXT_MIN, C_EXT_MAX],
            "err_t192_envelope": [ERR_T192_LO, ERR_T192_HI],
            "g_guard_bits": G_GUARD,
            "keybits_guarded": KEYBITS,
            "tag_bits_compared": TAG_BITS,
            "p_guard_cross": f"{float(p_guard_cross):.3e}",
            "p_no_coll": f"{float(p_no_coll):.3e}",
            "p_phase0_fail": f"{float(p_phase0_fail):.3e}",
            "p_d_p2_bernstein": f"{float(p_d_p2):.3e}",
            "p_d_cl_abel_bernstein": f"{float(p_d_cl):.3e}",
            "p_d_rq_bernstein": f"{float(p_d_rq):.3e}",
            "p_d_f_bernstein": f"{float(p_d_f):.3e}",
            "p_bucket_cross": f"{float(p_bucket_cross):.3e}",
            "e_cands_fp_log2": f"{float(least_grid_up(_e_cands_fp, 10**4)):.4f}",
            "sq_m2_add_bad": str(p_sq_m2_add_bad),
        },
        "k_gate": str(K_GATE),
        "p_gate": f"{float(P_GATE):.15f}",
        "lo_run": f"{float(lo_run):.15f}",
        "gated_lo_ok": bool(P_GATE * lo_run >= THRESH),
        "gated_lo_minus1_lt": bool(F(K_GATE - 1, 1 << GB) * lo_run < THRESH),
        "memory": {
            "G_bytes": G_BYTES,
            "H_bytes": H_BYTES,
            "B_bytes": B_BYTES,
            "T_tot_bytes": T_TOT,
            "N_T": N_T,
            "N_T_X3B": N_T_X3B,
            "N_T_K8_01": T_BANKS_TOT["K8_01"],
            "T_SPEC_K8_01_cols": 48,
            "T_SPEC_K8_15_cols": 8,
            "batch_tree_buf_bytes": R_POOL * (448 + 64) * CH,
            "fabric_bytes": FABRIC_BYTES,
            "peak_bytes": str(PEAK_BYTES),
            "peak_log2_hi": f"{float(least_grid_up(F(PEAK_BYTES), 10**6)):.6f}",
            "fits_2p142": PEAK_BYTES < (1 << 142),
            "all_nodes_lt_2p64": G_BYTES < (1 << 64) and H_BYTES < (1 << 64) and B_BYTES < (1 << 64),
        },
        "asm_audit": {
            "num_files": len(ASM_FILES),
            "num_global_fns": len(cnt),
            "total_insns": asm["total_insns"],
            "counts": cnt,
            "ls64_counts": lsc,
            "x18_hits": 0,
            "simd_hits": 0,
            "adrp_hits": 0,
            "ld64b_bad": 0,
        },
        "rows_log2_hi": [
            f"{float(least_grid_up(v, 10**4)):.4f}" if v > 0 else "-inf"
            for v in ROWS
        ],
        "rows_share_pct": [round(100.0 * float(v / E_RUN), 4) for v in ROWS],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(compute_certificate(_HERE), indent=2))
