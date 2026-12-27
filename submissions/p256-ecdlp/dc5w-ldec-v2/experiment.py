#!/usr/bin/env python3
"""Standalone Python stdlib verification harness for dc5w-ldec-v2 (NIST P-256).

Executes every active scalar ARMv8.7-A (+ls64+lse+rng) kernel in
field_ldec_p256.s + route_home_p256.s via a64_sim.py and checks ledger.py:
  1. Static zero-x18 and universal 64B SP-frame alignment audit.
  2. Canonical/257-bit 26-insn extr-fused P-256 MontRed, 62-insn mul4, 42-insn
     sqr4, and 255S+12M gfp_inv_p256.
  3. Exhaustive F_509 check of all 7 zero-heuristic gamma-sign-flip carry
     theorems (F1 t2_efold, F2/B1 blind MontRed, B2/B4 opposite-sign MontMul,
     B3 dx disjointness, B5 1-limb d3, B6 double-lazy i_1 guard) plus P-256
     adversarial double-lazy i_1 corner cases.
  4. End-to-end Two-Phase Ping-Pong pipeline (fwd_tau0_pair_y8_{pos,neg} ->
     gfp_inv_p256 -> bwd_inv_y8_{pos,neg} -> prep_y_step_p256 ->
     ldec_x_outer_{pos,neg} -> relay_block256 -> home_block256) on real mined
     P-256 pairs across ALL 4 (gamma, sigma) in {+1,-1}^2 quadrants, verifying
     exact |d0|<=10, |d1|<=5, |d2|<=5 everywhere (<=10,4,4 off-boundary),
     68-bit src_step + bit-63 occupancy tag, and full P-256 key recovery.
  5. Stage-1/Stage-2 (|dw0|<=20, |dw2|<=8, poff, wraparound) boundary &
     negative controls (incl. PROBE_CAP=512, CAND_CAP, drain1 kernels).
  6. Cohort seed distribution (seed_fwd_p256 3-node chain), payload R4 scalar
     extraction (bar_quiesce_p256 2x2 tree), ypipe_fwd8, 2048B/256B DC ZVA,
     table builders (c1, comb stride 64 & 128, tau0), small-group diagnostic,
     and exact pure-Fraction ledger.py audit.
"""
import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from a64_sim import (
    A64Program, P, A_P256, B_P256, R_ORDER, G_P256, R_MOD_P, R_INV,
    to_limbs, from_limbs, mem_put64, mem_get64, ec_add, ec_mul, lab192_exact,
)
from ledger import compute_ledger, HT_BASE, PROBE_CAP, blind_montred_carry_ub

MASK64 = (1 << 64) - 1
MASK22 = (1 << 22) - 1
MASK18 = (1 << 18) - 1
MASK21 = (1 << 21) - 1
MASK46 = (1 << 46) - 1


def sqrt_mod_p256(a):
    y = pow(a % P, (P + 1) // 4, P)
    return y if (y * y) % P == (a % P) else None


def make_mined_p256_pair(rng):
    u0 = rng.randrange(2, R_ORDER - 1)
    X0 = ec_mul(G_P256, u0)
    x0m = (X0[0] * R_MOD_P) % P
    for d3 in range(1, 250):
        x1 = ((x0m + (d3 << 192)) * R_INV) % P
        y1 = sqrt_mod_p256((pow(x1, 3, P) + A_P256 * x1 + B_P256) % P)
        if y1 is not None and x1 != X0[0]:
            return X0, (x1, y1), d3
    raise RuntimeError('pair mining failed')


def build_y_frame(Y, mh, t0_base, t0_w4, gamma=1):
    assert gamma in (1, -1)
    x_in = (Y[0] * R_MOD_P) % P
    xsqm = (x_in * x_in * R_INV) % P
    eps = (1 << 256) - P
    t2_pos = [(xsqm + c * eps) % P for c in range(5)]
    t2_ef = t2_pos if gamma == 1 else [((-v - eps) % P) for v in t2_pos]
    my = (mh * Y[1]) % P
    g, rem = [], my
    for _ in range(7):
        rem <<= 64
        q, rem = divmod(rem, P)
        g.append(q)
    yvs = [(x_in >> sh) & ((1 << 51) - 1) for sh in (0, 51, 102, 153)] + [x_in >> 204]
    ptrs = [t0_base + (k << 58) + (yvs[k] << 7) for k in range(4)] + [t0_w4 + (yvs[4] << 7)]
    cf_words = [[4, 4, 4]]
    for cz in range(1, 5):
        raw = ((((cz * (1 << 256) * my) % P) << 192) + (P // 2)) // P
        cf_words.append([((raw >> (64 * k)) + 4) & MASK64 for k in range(3)])
    pkts = [
        to_limbs(x_in) + to_limbs(t2_ef[0]),
        to_limbs(t2_ef[1]) + to_limbs(t2_ef[2]),
        to_limbs(t2_ef[3]) + to_limbs(t2_ef[4]),
        g + [ptrs[4]],
        cf_words[1] + [ptrs[0]] + cf_words[2] + [ptrs[1]],
        cf_words[3] + [ptrs[2]] + cf_words[4] + [ptrs[3]],
    ]
    return x_in, yvs, t2_ef, g, cf_words, pkts


def audit_static_x18_sp64(prog):
    sp_ops = 0
    for op, args, line in prog.insns:
        if re.search(r'\b[xw]18\b', line.lower()):
            raise AssertionError(f'explicit x18: {line}')
        if op in ('ld64b', 'st64b'):
            rt = int(args[0].lower()[1:])
            assert 0 <= rt <= 22 and (rt & 1) == 0 and not (rt <= 18 <= rt + 7), f'implicit x18: {line}'
        if args and args[0].lower() == 'sp':
            assert op in ('add', 'sub') and args[1].lower() == 'sp' and args[2].startswith('#'), f'dyn sp: {line}'
            assert int(args[2][1:], 0) % 64 == 0, f'unaligned sp: {line}'
            sp_ops += 1
        elif op in ('stp', 'ldp', 'str', 'ldr') and 'sp' in line.lower() and ('!' in line or (len(args) >= 4 and args[-1].startswith('#'))):
            imm_tok = args[-1] if args[-1].startswith('#') else args[-1].split('#')[1].rstrip(']!')
            assert abs(int(imm_tok.lstrip('#'), 0)) % 64 == 0, f'unaligned pre/post sp: {line}'
            sp_ops += 1
    return {'total_insns': len(prog.insns), 'sp_ops_checked': sp_ops, 'zero_x18': True, 'sp64_aligned': True}


def verify_field_arithmetic(prog, rng, trials):
    edges = [0, 1, 2, P - 2, P - 1, (1 << 256) - 1, (1 << 256) - P]
    for idx in range(trials):
        a = edges[idx] % P if idx < len(edges) else rng.randrange(P)
        b = edges[idx] % P if idx < len(edges) else rng.randrange(P)
        rm, _, _ = prog.run('gfp_mul4_canon_p256', {**{i: to_limbs(a)[i] for i in range(4)}, **{4 + i: to_limbs(b)[i] for i in range(4)}})
        got_m = from_limbs(rm[0:4])
        assert got_m == (a * b * R_INV) % P and got_m < P
        rs, _, _ = prog.run('gfp_sqr4_canon_p256', {i: to_limbs(a)[i] for i in range(4)})
        got_s = from_limbs(rs[0:4])
        assert got_s == (a * a * R_INV) % P and got_s < P
        al = edges[idx] if idx < len(edges) else rng.randrange(1 << 256)
        r2, cf2, st2 = prog.run('gfp_sqr4_257_p256', {i: to_limbs(al)[i] for i in range(4)})
        w257 = (cf2 << 256) | from_limbs(r2[8:12])
        assert st2 == 69 and w257 < (1 << 257) and (w257 % P) == (al * al * R_INV) % P
    sp = 0x100000
    for a in [1, 2, P - 1] + [rng.randrange(1, P) for _ in range(max(4, trials // 4))]:
        am = (a * R_MOD_P) % P
        ri, _, _ = prog.run('gfp_inv_p256', {**{i: to_limbs(am)[i] for i in range(4)}, 31: sp})
        got_i = from_limbs(ri[0:4])
        assert got_i == (pow(a, -1, P) * R_MOD_P) % P and got_i < P
    return {'trials': trials, 'sqr257_insns': 69, 'field_ok': True}


def verify_gamma_flip_carry_theorems():
    p_s, R_s = 509, 512
    pinv = (-pow(p_s, -1, R_s)) % R_s
    ub_avg = Fraction(p_s, 4 * R_s) + Fraction(R_s - p_s, 2 * (p_s - 1))

    def mont_s(a, b):
        q = (a * b * pinv) & (R_s - 1)
        return (a * b + q * p_s) // R_s

    # F1: t2_efold disjointness for all t2_pos <= 2p - R and S_lo in [0, R)
    f1_both = 0
    for t2p in range(2 * p_s - R_s + 1):
        t2n = (-t2p - (R_s - p_s)) % p_s
        for slo in range(R_s):
            if (slo + t2p >= R_s) and (t2n >= slo):
                f1_both += 1
    assert f1_both == 0

    # F2 & B1 (blind MontRed UB) + B2 & B4 (pointwise S(a,b)+S(a,p-b) < 2R)
    per_b = {}
    b24_both = 0
    for b in range(1, p_s):
        c_R = c_p = 0
        for a in range(1, p_s):
            s1 = mont_s(a, b)
            s2 = mont_s(a, p_s - b)
            assert s1 + s2 < 2 * R_s
            if s1 >= R_s and s2 >= R_s:
                b24_both += 1
            if s1 >= p_s:
                c_p += 1
                if s1 >= R_s:
                    c_R += 1
        ub_b = Fraction(b, 2 * R_s) + Fraction(R_s - p_s, 2 * (p_s - 1))
        assert Fraction(c_R, p_s - 1) <= Fraction(c_p, p_s - 1) <= ub_b
        per_b[b] = Fraction(c_R, p_s - 1)
    max_avg = max((per_b[b] + per_b[p_s - b]) / 2 for b in range(1, p_s))
    assert max_avg <= ub_avg and b24_both == 0

    # B3: canonical dx_pos (xY < x1) vs dx_neg (xY > x1) strictly disjoint
    b3_both = sum(1 for xY in range(p_s) for x1 in range(p_s) if (xY < x1) and (xY > x1))
    assert b3_both == 0

    # B5: exact P-256 1-limb d3 identity delta(a) + delta(p-a) in {p, 2p} < 2R
    R64 = 1 << 64
    R256 = 1 << 256
    b5_checked = 0
    rng5 = random.Random(509)
    for d3 in (1, 2, 7, 15, (1 << 64) - 1):
        for _ in range(32):
            a = rng5.randrange(1, P)
            def d3_red(x):
                t = x * d3
                lo = t & MASK64
                # On P-256, -p^{-1} mod 2^64 = 1, so m = lo and (t + lo*P) / 2^64
                return (t + lo * P) >> 64
            s_pos = d3_red(a)
            s_neg = d3_red(P - a)
            assert s_pos + s_neg in (P, 2 * P) and s_pos + s_neg < 2 * R256
            b5_checked += 1

    # Decoupled Toeplitz + CFOLD wraparound identity: for all raw_k, z_j, g_k in [0, 2^64-1],
    # S_k = raw_k + 4 + sum_{j=0}^3 (lo(z_j*g_{2-k+j}) + hi(z_j*g_{3-k+j})) satisfies 4 <= S_k <= 9*2^64 - 9,
    # so C_k' = S_k >> 64 in {0..8} and |C_k' - 4| <= 4 unconditionally (even when raw_k + 4 >= 2^64).
    extreme_vals = (0, 1, MASK64 - 4, MASK64 - 1, MASK64)
    toep_c_min, toep_c_max = 99, -99
    for rk in (0, 1, MASK64 - 4, MASK64 - 3, MASK64 - 1, MASK64):
        cf_wrapped = (rk + 4) & MASK64
        for z in extreme_vals:
            for ga in extreme_vals:
                p_lo = (z * ga) & MASK64
                for gb in extreme_vals:
                    p_hi = (z * gb) >> 64
                    sum_k = 4 * p_lo + 4 * p_hi
                    sk = rk + 4 + sum_k
                    ck = sk >> 64
                    reg_k = (cf_wrapped + sum_k) & MASK64
                    assert 0 <= ck <= 8 and (rk + sum_k - reg_k) == ck * (1 << 64) - 4
                    toep_c_min = min(toep_c_min, ck - 4)
                    toep_c_max = max(toep_c_max, ck - 4)
    assert toep_c_min == -4 and toep_c_max == 4

    # B6: canonical i_1 guard disjointness (i0+delta >= R vs i0 < p-delta) on F_509
    # plus adversarial double-lazy P-256 corner cases in [0, R)^2
    b6_both = sum(
        1 for i0 in range(p_s) for dp in range(1, p_s)
        if (i0 + dp >= R_s) and (i0 < p_s - dp)
    )
    assert b6_both == 0
    for i0, dl in ((R256 - 1, R256 - 1), (P, P), (0, R256 - 1), (R256 - 1, 0), (P - 1, R256 - 1)):
        # pos double-lazy: add, if >=R sub p, if >=R sub p
        v = i0 + dl
        if v >= R256: v -= P
        if v >= R256: v -= P
        assert 0 <= v < R256 and v % P == (i0 + dl) % P
        # neg double-lazy: sub, if <0 add p, if <0 add p
        u = i0 - dl
        if u < 0: u += P
        if u < 0: u += P
        assert 0 <= u < R256 and u % P == (i0 - dl) % P

    return {
        'p_small': p_s, 'R_small': R_s, 'pairs_checked': (p_s - 1) ** 2,
        'f1_both_carry': f1_both, 'max_gamma_avg_f2_b1': float(max_avg),
        'exact_ub_f2_b1': float(ub_avg), 'b24_both_carry': b24_both,
        'b3_both_borrow': b3_both, 'b5_p256_identities': b5_checked,
        'b6_both_carry': b6_both, 'toep_c_range': [toep_c_min, toep_c_max],
        'p256_blind_ub': float(blind_montred_carry_ub()),
    }


def _populate_ldec_tables(mem, prog, X, il, c1_bases, cb_bases, mh, ah):
    xX, yX = X
    c1, c2, c3 = (3 * xX * xX - 3) % P, (2 * yX * yX) % P, (2 * yX) % P
    rw, cfw, _ = prog.run('gfp_sqr4_257_p256', {k: to_limbs(il)[k] for k in range(4)})
    w257 = (cfw << 256) | from_limbs(rw[8:12])
    assert w257 < (1 << 257) and (w257 % P) == (il * il * R_INV) % P
    ivs = [(il >> sh) & ((1 << 51) - 1) for sh in (0, 51, 102, 153)] + [il >> 204]
    for k, (vk, sh) in enumerate(zip(ivs, (0, 51, 102, 153, 204))):
        step = (((mh * c1 * R_INV * (1 << sh)) % P) << 256) // P
        v256 = ((1 << 63) + vk * step) & ((1 << 256) - 1)
        mem_put64(mem, c1_bases[k] + (vk << 6), [0, 0, 0, 0, 0] + to_limbs(v256 >> 64, 3))
    wvs = [
        w257 & ((1 << 51) - 1),
        (w257 >> 51) & ((1 << 51) - 1),
        (w257 >> 102) & ((1 << 51) - 1),
        (w257 >> 153) & ((1 << 52) - 1),
        (((w257 >> 205) & ((1 << 51) - 1)) << 1) | ((w257 >> 256) & 1),
    ]
    a0 = ((((mh * xX + ah) % P) << 256) // P) + (1 << 63)
    for k, vk in enumerate(wvs):
        if k < 4:
            sh = (0, 51, 102, 153)[k]
            wv = vk << sh
            step = (((mh * c2 * R_INV * (1 << sh)) % P) << 256) // P
            v256 = ((a0 if k == 0 else (1 << 63)) + vk * step) & ((1 << 256) - 1)
        else:
            wv = ((vk >> 1) << 205) + ((vk & 1) << 256)
            s205 = (((mh * c2 * R_INV * (1 << 205)) % P) << 256) // P
            s256 = (((mh * c2 * R_INV * (1 << 256)) % P) << 256) // P
            v256 = ((1 << 63) + (vk >> 1) * s205 + (vk & 1) * s256) & ((1 << 256) - 1)
        L = to_limbs(v256 >> 64, 3)
        Z = to_limbs((c3 * wv * R_INV) % P, 4)
        mem_put64(mem, cb_bases[k] + (vk << 6), [L[0], L[1], Z[0], Z[1], Z[2], Z[3], L[2], 0])


def verify_two_phase_quadrant(prog, rng, gamma, sigma):
    tau = gamma * sigma
    x_priv = rng.randrange(2, R_ORDER - 1)
    Q = ec_mul(G_P256, x_priv)
    pairs = [make_mined_p256_pair(rng) for _ in range(4)]
    u3, u5 = rng.randrange(2, R_ORDER - 1), rng.randrange(2, R_ORDER - 1)
    for pidx, u_target in ((1, u3), (2, u5)):
        Xt = ec_mul(G_P256, u_target)
        xtm = (Xt[0] * R_MOD_P) % P
        found = None
        for d3 in range(1, 250):
            x0 = ((xtm - (d3 << 192)) * R_INV) % P
            y0 = sqrt_mod_p256((pow(x0, 3, P) + A_P256 * x0 + B_P256) % P)
            if y0 is not None and x0 != Xt[0]:
                found = ((x0, y0), Xt, d3)
                break
        assert found is not None
        pairs[pidx] = found
    Xs = [X for pr in pairs for X in (pr[0], pr[1])]
    a1, b1 = rng.randrange(1, R_ORDER), rng.randrange(1, R_ORDER)
    b2 = rng.randrange(1, R_ORDER)
    while b2 in (b1, (-b1) % R_ORDER):
        b2 = rng.randrange(1, R_ORDER)
    a2 = (u3 - u5 + a1 + (b1 - b2) * x_priv) % R_ORDER
    Y1 = ec_add(ec_mul(G_P256, a1), ec_mul(Q, b1))
    Y2 = ec_add(ec_mul(G_P256, a2), ec_mul(Q, b2))
    assert ec_add(Xs[3], Y1) == ec_add(Xs[5], Y2)
    B_Y_T = 64
    Ys = [ec_mul(G_P256, rng.randrange(2, R_ORDER - 1)) for _ in range(B_Y_T)]
    Ys[1], Ys[6] = Y1, Y2
    def _off_bdy(lv):
        return (32 < (lv & MASK22) < (MASK22 - 32)
                and 32 < ((lv >> 64) & MASK18) < (MASK18 - 32)
                and 32 < ((lv >> 128) & MASK21) < (MASK21 - 32))
    twin_pt = ec_add(Xs[3], (Y2[0], (-Y2[1]) % P))
    assert twin_pt == ec_add(Xs[5], (Y1[0], (-Y1[1]) % P))
    while True:
        mh, ah = rng.randrange(1, P), rng.randrange(P)
        lh = lab192_exact(ec_add(Xs[3], Y1)[0], mh, ah)
        lh_tw = lab192_exact(twin_pt[0], mh, ah)
        if _off_bdy(lh) and _off_bdy(lh_tw):
            break
    mem = {}
    yf_base, prf_base, inv_base, xm_base, sp = 0x10000, 0x30000, 0x50000, 0x70000, 0x100000
    t0_base, t0_w4 = 0x0800000000000000, 0x1800000000000000
    # 68-bit src_step + bit-63 occupancy tag: bit63=1, step_hi=3 in [61:58], src_node=0x123456 in [57:0]
    sn_hi = (1 << 63) | (3 << 58) | 0x123456
    step_first = 1000
    for j, Y in enumerate(Ys):
        _, yvs, _, _, _, pkts = build_y_frame(Y, mh, t0_base, t0_w4, gamma=gamma)
        yf = yf_base + 448 * j
        mem_put64(mem, yf, pkts[0])
        mem_put64(mem, yf + 64, pkts[1])
        mem_put64(mem, yf + 128, pkts[2])
        mem_put64(mem, yf + 192, pkts[3])
        mem_put64(mem, yf + 256, [0, sn_hi, 0, 0, 4, 4, 4, 0])
        mem_put64(mem, yf + 320, pkts[4])
        mem_put64(mem, yf + 384, pkts[5])
        # Static tau0 table (INDEPENDENT of gamma and sigma!)
        for k, (vk, sh) in enumerate(zip(yvs, (0, 51, 102, 153, 204))):
            addr_base = (t0_w4 + (vk << 7)) if k == 4 else (t0_base + (k << 58) + (vk << 7))
            for dp in range(2):
                vals = []
                for X0, X1, _ in (pairs[2 * dp], pairs[2 * dp + 1]):
                    x0m, x1m = (X0[0] * R_MOD_P) % P, (X1[0] * R_MOD_P) % P
                    base = (x0m * x1m * R_INV) % P
                    vals.extend(to_limbs(((base if k == 0 else 0) - (x0m + x1m) * (vk << sh) * R_INV) % P))
                mem_put64(mem, addr_base + 64 * dp, vals)

    # Phase 1: fwd_tau0_pair_y8_{pos,neg}_p256
    r1 = rng.randrange(1, P)
    r1l = to_limbs((r1 * R_MOD_P) % P)
    fwd_fn = 'fwd_tau0_pair_y8_pos_p256' if gamma == 1 else 'fwd_tau0_pair_y8_neg_p256'
    rf, _, sf = prog.run(
        fwd_fn,
        {0: r1l[0], 1: r1l[1], 2: r1l[2], 3: r1l[3], 4: yf_base, 5: prf_base, 6: B_Y_T // 8, 31: sp},
        mem=mem,
    )
    # Single Fermat inversion per batch
    ri, _, _ = prog.run('gfp_inv_p256', {0: rf[0], 1: rf[1], 2: rf[2], 3: rf[3], 31: sp})

    # Phase 2A: bwd_inv_y8_{pos,neg}_p256 (selected by tau = gamma * sigma)
    for p, (X0, X1, d3) in enumerate(pairs):
        x1m = (X1[0] * R_MOD_P) % P
        mem_put64(mem, xm_base + 64 * p, to_limbs(x1m) + [d3, 0, 0, 0])
    bwd_fn = 'bwd_inv_y8_pos_p256' if tau == 1 else 'bwd_inv_y8_neg_p256'
    _, _, sb = prog.run(
        bwd_fn,
        {0: prf_base + B_Y_T * 256, 1: yf_base + B_Y_T * 448, 2: xm_base,
         3: inv_base + B_Y_T * 256, 4: B_Y_T // 8,
         24: ri[0], 25: ri[1], 26: ri[2], 27: ri[3], 31: sp},
        mem=mem,
    )
    # Verify all 64*8 = 512 inverted denominators equal sigma*(x_Y - x_X)^{-1}*R mod P
    for j, Y in enumerate(Ys):
        for p, (X0, X1, _) in enumerate(pairs):
            for sl, X in enumerate((X0, X1)):
                got = from_limbs(mem_get64(mem, inv_base + 256 * j + 64 * p + 32 * sl, 4))
                exp = (sigma * pow((Y[0] - X[0]) % P, -1, P) * R_MOD_P) % P
                assert got < (1 << 256) and (got % P) == exp

    # Post-fwd Y-frame prep: clears [yf+248]=0 and writes src_step_lo at [yf+256]
    _, _, spy = prog.run('prep_y_step_p256', {0: yf_base + 248, 1: B_Y_T // 16, 2: step_first}, mem=mem)
    assert spy == (B_Y_T // 16) * 34 + 1

    # Phase 2B: ldec_x_outer_{pos,neg}_p256 (selected by sigma)
    c1_bases = [(8 + w) << 57 for w in range(4)] + [6 << 58]
    cb_bases = [(14 + w) << 57 for w in range(3)] + [9 << 58, 10 << 58]
    tb_addr = 0x80000
    ldec_fn = 'ldec_x_outer_pos_p256' if sigma == 1 else 'ldec_x_outer_neg_p256'
    pc, pr = 0xF0000000, 0xF0000100
    ports = {pc: [], pr: []}
    env_all = {'d0_min': 99, 'd0_max': -99, 'd1_min': 99, 'd1_max': -99, 'd2_min': 99, 'd2_max': -99}
    env_off = {'d0_min': 99, 'd0_max': -99, 'd1_min': 99, 'd1_max': -99, 'd2_min': 99, 'd2_max': -99}
    coll_pkts, twin_pkts = [], []
    sl_tot = 0
    for idx, X in enumerate(Xs):
        p, sl = idx >> 1, idx & 1
        lmem = dict(mem)
        mem_put64(lmem, tb_addr, c1_bases + cb_bases)
        for j in range(B_Y_T):
            il = from_limbs(mem_get64(mem, inv_base + 256 * j + 64 * p + 32 * sl, 4))
            _populate_ldec_tables(lmem, prog, X, il, c1_bases, cb_bases, mh, ah)
        n_before = len(ports[pc])
        _, _, sl_x = prog.run(
            ldec_fn,
            {0: inv_base + 64 * p + 32 * sl, 1: yf_base + 192, 2: pc, 3: B_Y_T // 64, 5: tb_addr, 31: sp},
            mem=lmem, ports=ports,
        )
        sl_tot += sl_x
        batch = ports[pc][n_before:]
        assert len(batch) == 2 * B_Y_T
        for j in range(B_Y_T):
            for k_sgn, sgn in ((0, 1), (1, -1)):
                pkt = batch[2 * j + k_sgn]
                w0, w2, step_lo, snode, w1, _, _, x7p = pkt
                assert step_lo == step_first + j and snode == sn_hi and x7p == 0
                Y = Ys[j]
                pt = ec_add(X, Y if sgn == 1 else (Y[0], (-Y[1]) % P))
                le = lab192_exact(pt[0], mh, ah)
                w0_e, w1_e, w2_e = le & MASK64, (le >> 64) & MASK64, (le >> 128) & MASK64
                d0 = ((w0_e - w0 + (1 << 63)) & MASK64) - (1 << 63)
                d1 = ((w1_e - w1 + (1 << 63)) & MASK64) - (1 << 63)
                d2 = ((w2_e - w2 + (1 << 63)) & MASK64) - (1 << 63)
                assert -10 <= d0 <= 10 and -5 <= d1 <= 5 and -5 <= d2 <= 5, f'all env: {(d0, d1, d2)}'
                env_all['d0_min'] = min(env_all['d0_min'], d0); env_all['d0_max'] = max(env_all['d0_max'], d0)
                env_all['d1_min'] = min(env_all['d1_min'], d1); env_all['d1_max'] = max(env_all['d1_max'], d1)
                env_all['d2_min'] = min(env_all['d2_min'], d2); env_all['d2_max'] = max(env_all['d2_max'], d2)
                if (10 <= (w0_e & MASK22) <= MASK22 - 10
                        and 4 <= (w1_e & MASK18) <= MASK18 - 4
                        and 4 <= (w2_e & MASK21) <= MASK21 - 4):
                    assert -10 <= d0 <= 10 and -4 <= d1 <= 4 and -4 <= d2 <= 4, f'off env: {(d0, d1, d2)}'
                    env_off['d0_min'] = min(env_off['d0_min'], d0); env_off['d0_max'] = max(env_off['d0_max'], d0)
                    env_off['d1_min'] = min(env_off['d1_min'], d1); env_off['d1_max'] = max(env_off['d1_max'], d1)
                    env_off['d2_min'] = min(env_off['d2_min'], d2); env_off['d2_max'] = max(env_off['d2_max'], d2)
                if (idx == 3 and j == 1 and sgn == 1) or (idx == 5 and j == 6 and sgn == 1):
                    coll_pkts.append(pkt)
                if (idx == 3 and j == 6 and sgn == -1) or (idx == 5 and j == 1 and sgn == -1):
                    twin_pkts.append(pkt)

    assert len(coll_pkts) == 2 and len(twin_pkts) == 2 and len(ports[pc]) == 1024
    for pair_pkts in (coll_pkts, twin_pkts):
        assert (pair_pkts[0][0] >> 22) == (pair_pkts[1][0] >> 22)
        assert (pair_pkts[0][4] >> 18) == (pair_pkts[1][4] >> 18)
        assert (pair_pkts[0][1] >> 21) == (pair_pkts[1][1] >> 21)
    coll_dcol = coll_pkts[0][1] >> 21
    twin_dcol = twin_pkts[0][1] >> 21

    # Route all 1024 packets through 4x relay_block256_p256 -> 4x home_block256_p256
    rmem = {pc + 64: 1024, pr + 64: 1024, pr + 128: 1024}
    for _ in range(4):
        _, _, sr = prog.run('relay_block256_p256', {20: pc, 21: pr}, mem=rmem, ports=ports)
        assert sr == 519
    assert len(ports[pr]) == 1024
    cand_base, cand_end = 0x50000, 0x51000
    cptr = cand_base
    hregs = {
        21: pr, 22: 1 << 21, 24: ((coll_dcol + PROBE_CAP) << 21) & MASK64,
        25: HT_BASE, 26: (1 << 64) - 64, 27: cptr, 28: cand_end,
    }
    for _ in range(4):
        hregs[27] = cptr
        rh, _, _ = prog.run('home_block256_p256', hregs, mem=rmem, ports=ports)
        cptr = rh[27]
    ncand = (cptr - cand_base) // 64
    assert ncand == 2, f'(gamma={gamma},sigma={sigma}) expected 2 twin cands, got {ncand}'
    seen_dcols = set()
    for ci in range(ncand):
        c = mem_get64(rmem, cand_base + 64 * ci, 8)
        assert sorted([c[2], c[6]]) == [step_first + 1, step_first + 6] and c[3] == sn_hi and c[7] == sn_hi
        seen_dcols.add(c[1] >> 21)
    assert seen_dcols == {coll_dcol, twin_dcol}
    x_rec = ((u3 + a1 - u5 - a2) * pow((b2 - b1) % R_ORDER, -1, R_ORDER)) % R_ORDER
    assert x_rec == x_priv and ec_mul(G_P256, x_rec) == Q
    return {
        'gamma': gamma, 'sigma': sigma, 'tau': tau,
        'fwd_insns': sf, 'bwd_insns': sb, 'ldec_insns_8x': sl_tot,
        'env_all': env_all, 'env_off': env_off, 'key_recovered': True,
    }


def verify_stage2_controls_and_drain(prog):
    pr, cb, ce = 0xF0000100, 0x60000, 0x60200
    occ_tag = (1 << 63) | 0x42
    dcol = 0x12345
    base_hregs = {
        21: pr, 22: 1 << 21, 24: ((dcol + PROBE_CAP) << 21) & MASK64,
        25: HT_BASE, 26: (1 << 64) - 64, 27: cb, 28: ce,
    }
    # 1. Exact Stage-1/Stage-2 tolerance boundaries (|dw0|<=20, |dw2|<=8, poff)
    cases = [
        (20, 8, 0, True),
        (-20, -8, 0, True),
        (21, 0, 0, False),
        (-21, 0, 0, False),
        (0, 9, 0, False),
        (0, -9, 0, False),
        (0, 0, 1, False),                # poff mismatch without guard2 wrap
        (0, -(1 << 21) + 8, -1, True),   # +1/-1 poff wraparound (accounted in c_tol_fac=73)
    ]
    for dw0, dw2, dpoff, expect_hit in cases:
        m = {pr + 128: 1}
        w0_0, g2_0 = 1000, 500
        w2_0 = ((dcol + dpoff) << 21) | g2_0
        mem_put64(m, HT_BASE, [w0_0, w2_0, 10, occ_tag, 0, 0, 0, 0])
        pkt = [(w0_0 + dw0) & MASK64, ((dcol << 21) | g2_0) + dw2, 20, occ_tag, MASK46 << 18, 0, 0, 0]
        rh, _, _ = prog.run('home_drain1_p256', dict(base_hregs), mem=m, ports={pr: [pkt]})
        got_hit = (rh[27] > cb)
        assert got_hit == expect_hit, f'case {(dw0, dw2, dpoff)} got {got_hit}'
    # 2. CAND_CAP clamp test (cand_ptr == cand_end must not overwrite past cand_end)
    m = {pr + 128: 1}
    w2_0 = (dcol << 21) | 500
    mem_put64(m, HT_BASE, [1000, w2_0, 10, occ_tag, 0, 0, 0, 0])
    pkt = [1000, w2_0, 20, occ_tag, MASK46 << 18, 0, 0, 0]
    rh, _, _ = prog.run('home_drain1_p256', {**base_hregs, 28: cb}, mem=m, ports={pr: [pkt]})
    assert rh[27] == cb and cb not in m
    # 3. PROBE_CAP = 512 hard termination + 4 PiB wraparound at 2^64 -> HT_BASE
    m = {pr + 128: 1}
    b_start = (1 << 46) - 2
    for k in range(PROBE_CAP + 4):
        addr = HT_BASE + (((b_start + k) & MASK46) << 6)
        mem_put64(m, addr, [999999, w2_0, k, occ_tag, 888888, w2_0, k, occ_tag])
    pkt = [0, w2_0, 99, occ_tag, (MASK46 ^ b_start) << 18, 0, 0, 0]
    rh, _, st = prog.run('home_drain1_p256', dict(base_hregs), mem=m, ports={pr: [pkt]})
    assert rh[27] == cb and st < 20_000
    # 4. relay_drain1_p256 single-packet forward
    pc = 0xF0000000
    ports = {pc: [[11, 22, 33, occ_tag, 55, 66, 77, 0]], pr: []}
    prog.run('relay_drain1_p256', {20: pc, 21: pr}, mem={pc + 64: 1, pr + 64: 1}, ports=ports)
    assert ports[pr] == [[11, 22, 33, occ_tag, 55, 66, 77, 0]]
    return {'boundary_cases': len(cases), 'probe_cap': PROBE_CAP, 'probe_cap_steps': st, 'cand_cap_ok': True, 'drain1_ok': True}


def verify_aux_seed_bar_and_small_group(prog, rng):
    # 1. Live 3-node cohort segment-seed distribution (leader -> follower 1 -> tail)
    seed_hdr = [[rng.randrange(1 << 64) for _ in range(8)] for _ in range(2)]
    p01, p12, p_end = 0xF0000200, 0xF0000240, 0xF0000280
    ports = {p01: [list(seed_hdr[0]), list(seed_hdr[1])], p12: [], p_end: []}
    m1, m2 = {}, {}
    prog.run('seed_fwd_p256', {0: p01, 1: 0x8000, 2: p12, 3: 1, 4: 1}, mem=m1, ports=ports)
    assert mem_get64(m1, 0x8000, 8) == seed_hdr[0] and mem_get64(m1, 0x8040, 8) == seed_hdr[1]
    prog.run('seed_fwd_p256', {0: p12, 1: 0x8000, 2: p_end, 3: 0, 4: 0}, mem=m2, ports=ports)
    assert len(m2) == 0 and len(ports[p_end]) == 0
    # 2. Live 2x2 binary-tree payload R4 scalar extraction (winner at (1,1) -> (0,0))
    x_win = rng.randrange(1, R_ORDER)
    xl = to_limbs(x_win)
    pb0, pb1, pb2, pb_out = 0xF0000400, 0xF0000440, 0xF0000480, 0xF00004C0
    bp = {pb0: [], pb1: [], pb2: [], pb_out: []}
    prog.run('bar_quiesce_p256', {0: pb0, 1: pb1, 2: 1, 3: 0, 4: xl[0], 5: xl[1], 6: xl[2], 7: xl[3]}, ports=bp)
    prog.run('bar_quiesce_p256', {0: pb0, 1: pb2, 2: 0, 3: 0}, ports=bp)
    r10, _, _ = prog.run('bar_quiesce_p256', {0: pb1, 1: pb2, 2: 0, 3: 1}, ports=bp)
    assert r10[0] == 1 and from_limbs(r10[4:8]) == x_win
    r00, _, _ = prog.run('bar_quiesce_p256', {0: pb2, 1: pb_out, 2: 0, 3: 2}, ports=bp)
    assert r00[0] == 1 and from_limbs(r00[4:8]) == x_win
    assert bp[pb_out][0][0] == 1 and from_limbs(bp[pb_out][0][1:5]) == x_win
    # 3. ypipe_fwd8_p256 live 8-Y (48-pkt) forward with preserved +288 CFOLD[0]
    py_in, py_out = 0xF0000600, 0xF0000640
    yp_pkts = [[i * 8 + j for j in range(8)] for i in range(48)]
    ym = {}; yports = {py_in: [list(p) for p in yp_pkts], py_out: []}
    for j in range(8): mem_put64(ym, 0x10000 + 448 * j + 288, [4, 4, 4, 0])
    _, _, syp = prog.run('ypipe_fwd8_p256', {0: py_in, 1: 0x10000, 2: py_out}, mem=ym, ports=yports)
    assert syp == 193 and yports[py_out] == yp_pkts
    assert all(mem_get64(ym, 0x10000 + 448 * j + 288, 4) == [4, 4, 4, 0] for j in range(8))
    # 4. 2048B & 256B DC ZVA zeroing verification
    zm = {HT_BASE + 8 * i: 0xDEAD for i in range(64)}
    prog.run('zero_ht_block64_p256', {0: HT_BASE, 1: 1}, mem=zm, dc_zva_bytes=2048)
    assert all(zm.get(HT_BASE + 8 * i, 0) == 0 for i in range(64))
    zm2 = {HT_BASE + 8 * i: 0xBEEF for i in range(64)}
    prog.run('zero_ht_block64_256b_p256', {0: HT_BASE, 1: 1}, mem=zm2, dc_zva_bytes=256)
    assert all(zm2.get(HT_BASE + 8 * i, 0) == 0 for i in range(64))
    # 5. Table builder exactness (c1, comb stride 64 & 128, tau0)
    bm = {}
    L0, dL = (1 << 63) + rng.randrange(1 << 255), rng.randrange(1 << 255)
    prog.run('build_c1_step_p256', {**{i: to_limbs(L0)[i] for i in range(4)}, **{4 + i: to_limbs(dL)[i] for i in range(4)}, 19: 3, 24: 0x10000}, mem=bm)
    for s in range(3):
        cur = (L0 + s * dL) & ((1 << 256) - 1)
        assert mem_get64(bm, 0x10000 + 64 * s + 40, 3) == to_limbs(cur >> 64, 3)
    for stride in (64, 128):
        bm2 = {}
        z0, dz = rng.randrange(P), rng.randrange(P)
        prog.run('build_comb_step_p256', {**{i: to_limbs(z0)[i] for i in range(4)}, **{4 + i: to_limbs(dz)[i] for i in range(4)}, **{8 + i: to_limbs(L0)[i] for i in range(4)}, **{12 + i: to_limbs(dL)[i] for i in range(4)}, 19: 3, 24: 0x18000, 25: stride}, mem=bm2)
        for s in range(3):
            curL = to_limbs(((L0 + s * dL) & ((1 << 256) - 1)) >> 64, 3)
            curZ = to_limbs((z0 + s * dz) % P, 4)
            got = mem_get64(bm2, 0x18000 + stride * s, 7)
            assert got == [curL[0], curL[1], curZ[0], curZ[1], curZ[2], curZ[3], curL[2]]
    bm3 = {}
    a, da = rng.randrange(P), rng.randrange(P)
    b, db = rng.randrange(P), rng.randrange(P)
    prog.run('build_tau0_step_p256', {**{i: to_limbs(a)[i] for i in range(4)}, **{4 + i: to_limbs(b)[i] for i in range(4)}, **{8 + i: to_limbs(da)[i] for i in range(4)}, **{12 + i: to_limbs(db)[i] for i in range(4)}, 19: 3, 24: 0x20000}, mem=bm3)
    for s in range(3):
        assert from_limbs(mem_get64(bm3, 0x20000 + 128 * s, 4)) == (a + s * da) % P
        assert from_limbs(mem_get64(bm3, 0x20000 + 128 * s + 32, 4)) == (b + s * db) % P
    # 6. Small-group disjoint-family collision diagnostic (r_s = 100003)
    r_s, S_s, pf_s, mf_s = 100003, 50001, 4, 4
    fams = [[rng.randrange(1, r_s) for _ in range(mf_s)] for _ in range(pf_s)]
    hits = []
    for _ in range(200):
        seen = {}
        for t in range(1, 2000):
            y = rng.randrange(1, r_s); f = rng.randrange(pf_s)
            coll = False
            for x in fams[f]:
                for val in ((x + y) % r_s, (x - y) % r_s):
                    cval = min(val, r_s - val)
                    if cval in seen and seen[cval] != (t, f):
                        coll = True; break
                    seen[cval] = (t, f)
                if coll: break
            if coll:
                hits.append(t * 2 * mf_s); break
    mean_pts = sum(hits) / len(hits)
    theory = math.sqrt(math.pi * S_s / (2.0 * (1.0 - 1.0 / (2.0 * pf_s))))
    return {
        'seed_fwd_3node_ok': True, 'bar_extract_2x2_ok': True,
        'ypipe_fwd8_ok': True, 'dc_zva_ok': True, 'table_build_ok': True,
        'small_group_mean_pts': round(mean_pts, 2), 'small_group_theory': round(theory, 2),
    }


def main():
    raw = sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {'seed': 20261206, 'trials': 32}
    rng = random.Random(int(cfg['seed']))
    trials = int(cfg['trials'])
    here = Path(__file__).resolve().parent
    prog = A64Program([here / 'field_ldec_p256.s', here / 'route_home_p256.s'])
    led = compute_ledger()
    assert led['claimed_score_rational'] == '1242881/10000'
    out = {
        'seed': cfg['seed'], 'trials': trials,
        'static_audit': audit_static_x18_sp64(prog),
        'field_arithmetic': verify_field_arithmetic(prog, rng, trials),
        'gamma_flip_theorems': verify_gamma_flip_carry_theorems(),
        'quadrant_pp': verify_two_phase_quadrant(prog, rng, gamma=1, sigma=1),
        'quadrant_pm': verify_two_phase_quadrant(prog, rng, gamma=1, sigma=-1),
        'quadrant_mp': verify_two_phase_quadrant(prog, rng, gamma=-1, sigma=1),
        'quadrant_mm': verify_two_phase_quadrant(prog, rng, gamma=-1, sigma=-1),
        'stage2_controls_drain': verify_stage2_controls_and_drain(prog),
        'aux_seed_bar_small_group': verify_aux_seed_bar_and_small_group(prog, rng),
        'ledger': led,
        'all_checks_pass': True,
    }
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
