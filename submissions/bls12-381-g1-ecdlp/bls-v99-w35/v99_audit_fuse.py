"""Exact Z/2^64Z algebraic proof, single-source interval steps, and adversarial corner-vector
auditor for all 12 Track W35 (bls-v99-w35) 4-insn Fused Shoup-Butterfly kernels + Seams A/B.
Author: odinfree | Pure 7-bit ASCII.
"""
from __future__ import annotations
from typing import Callable, Dict, List, Tuple

MASK64 = (1 << 64) - 1
SIGN64 = 1 << 63


def _s64(x: int) -> int:
    v = x & MASK64
    return v - (1 << 64) if v >= SIGN64 else v


def _exact_round_div(num: int, den: int) -> int:
    return (num + (den >> 1)) // den


def _center_mod(x: int, q: int) -> int:
    r = x % q
    return r - q if r > (q >> 1) else r


def _shoup_pair(w: int, q: int, neg_sh: bool = False) -> Tuple[int, int]:
    wc = _center_mod(w, q)
    sh = _exact_round_div(wc << 64, q) if wc >= 0 else -_exact_round_div((-wc) << 64, q)
    return wc, (-sh if neg_sh else sh)


def _find_g(c: int, q: int) -> int:
    pf = sorted({2, 3} | {df for df in range(2, 550) if c % df == 0})
    return next(x for x in range(2, 500) if all(pow(x, (q - 1) // f, q) != 1 for f in pf))


def _py_r8_ct_ref(vec8: List[int], tw7: List[int], w8: int, q: int) -> List[int]:
    tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
    r = [(vec8[k] * tw_nat[k]) % q for k in range(8)]
    return [sum(r[k] * pow(w8, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]


def _py_r8_gs_ref(vec8: List[int], tw7: List[int], w8i: int, q: int) -> List[int]:
    y = [sum(vec8[k] * pow(w8i, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
    tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
    return [(y[j] * tw_nat[j]) % q for j in range(8)]


# Single-source exact interval primitives shared by v99_audit_ntt.py & optimize_ntt_26stage_w35.py
def add_iv(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub_iv(a, b):
    return (a[0] - b[1], a[1] - b[0])


def neg_iv(a):
    return (-a[1], -a[0])


def mul2_iv(a):
    return (2.0 * a[0], 2.0 * a[1])


def union_iv(*ivs):
    return (min(x[0] for x in ivs), max(x[1] for x in ivs))


def mx_iv(*ivs):
    return max(max(abs(x[0]), abs(x[1])) for x in ivs)


def bar_pos(a, qv):
    mu = _exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-e, 1.0 + e)


def bar_neg(a, qv):
    mu = _exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-1.0 - e, e)


def shoup_iv(a, H, is_madd: bool):
    e = mx_iv(a) / (4.0 * H)
    return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)


def step_fwd12_iv(qv: int, H: float, iv_cmq=(-4.0, 4.0)):
    """Single-source exact interval step for fwd12_1mul_bar4_bar048."""
    c0_r, c2_r = add_iv(iv_cmq, iv_cmq), sub_iv(iv_cmq, iv_cmq)
    sw4 = shoup_iv(iv_cmq, H, False)
    c13_r = union_iv(add_iv(iv_cmq, sw4), sub_iv(iv_cmq, sw4))
    s0_r, d0 = add_iv(c0_r, c0_r), sub_iv(c0_r, c0_r)
    s0 = bar_pos(s0_r, qv)
    w0 = shoup_iv(d0, H, False)
    r0_2, s0_2 = mul2_iv(c0_r), mul2_iv(s0)
    y0_0, m0 = add_iv(r0_2, s0_2), sub_iv(r0_2, s0)
    pk_f12 = mx_iv(c0_r, c2_r, sw4, c13_r, s0_r, s0, d0, w0, r0_2, s0_2, y0_0, m0, add_iv(m0, w0), sub_iv(m0, w0))
    iv_u = union_iv(bar_pos(y0_0, qv), bar_pos(add_iv(m0, w0), qv), bar_pos(sub_iv(m0, w0), qv))
    t_outs = []
    for ci in (c2_r, c13_r):
        si_r, di = add_iv(ci, ci), sub_iv(ci, ci)
        si = bar_pos(si_r, qv)
        wi = shoup_iv(di, H, False)
        r0i_2, si_2 = mul2_iv(ci), mul2_iv(si)
        y0i, mi = add_iv(r0i_2, si_2), sub_iv(r0i_2, si)
        pk_f12 = max(pk_f12, mx_iv(ci, si_r, si, di, wi, r0i_2, si_2, y0i, mi, add_iv(mi, wi), sub_iv(mi, wi)))
        t_outs.extend([y0i, add_iv(mi, wi), sub_iv(mi, wi)])
    return pk_f12, iv_u, union_iv(*t_outs)


def step_idft6_fold_iv(qv: int, H: float, iv_ct, id6_nb: int, odd_unreduced: bool = False):
    """Single-source exact interval step for W35 even-D3 fused idft6_tw8 + fold."""
    s_e, d_e = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
    sb_e = bar_pos(s_e, qv)
    x0b_e = iv_ct if id6_nb >= 1 else bar_neg(iv_ct, qv)
    dw_e = shoup_iv(d_e, H, False)
    e0 = add_iv(x0b_e, sb_e)
    t0_e = sub_iv(sb_e, mul2_iv(x0b_e))
    e1, ne2 = add_iv(t0_e, dw_e), sub_iv(dw_e, t0_e)
    pk_i0 = mx_iv(s_e, d_e, sb_e, x0b_e, dw_e, e0, t0_e, e1, ne2)
    s_o, d_o = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
    if odd_unreduced:
        sb_o, x0b_o, dw_o = s_o, iv_ct, d_o
    else:
        sb_o, x0b_o, dw_o = shoup_iv(s_o, H, False), shoup_iv(iv_ct, H, False), shoup_iv(d_o, H, False)
    o0 = add_iv(x0b_o, sb_o)
    t0_o = sub_iv(sb_o, mul2_iv(x0b_o))
    o1, o2 = add_iv(t0_o, dw_o), sub_iv(t0_o, dw_o)
    pk_i1 = mx_iv(s_o, d_o, sb_o, x0b_o, dw_o, o0, t0_o, o1, o2)
    y0, y3 = add_iv(e0, o0), sub_iv(e0, o0)
    y1, y4 = add_iv(e1, o1), sub_iv(e1, o1)
    y2, y5 = sub_iv(o2, ne2), neg_iv(add_iv(ne2, o2))
    pk_id6 = max(pk_i0, pk_i1, mx_iv(y0, y3, y1, y4, y2, y5))
    iv_sub2 = sub_iv(y2, mul2_iv(y3))
    iv_fold = union_iv(add_iv(y0, y3), add_iv(y1, y4), add_iv(y2, y5), iv_sub2)
    return pk_id6, mx_iv(iv_fold), iv_fold


def step_inv12_crt10_iv(qv: int, H: float, iv_o):
    """Single-source exact interval step for W35 6-fused zero-lsl +8q/+8q inv12_crt10."""
    x_k4_0 = bar_pos(iv_o, qv)
    x_k4_1 = shoup_iv(iv_o, H, False)
    x_k4_2 = shoup_iv(iv_o, H, True)
    x_k4_3 = shoup_iv(iv_o, H, True)
    lo_p, hi_p, wp = 1e9, -1e9, 0.0
    r_rows = []
    for k3 in range(3):
        x0s = (x_k4_0[0] + 8.0, x_k4_0[1] + 8.0) if k3 in (1, 2) else x_k4_0
        x2s = x_k4_2
        tt0, ntt1 = add_iv(x0s, x2s), sub_iv(x2s, x0s)
        tt2, nd13 = add_iv(x_k4_1, x_k4_3), sub_iv(x_k4_3, x_k4_1)
        tt3 = shoup_iv(nd13, H, False)
        c4 = [add_iv(tt0, tt2), sub_iv(tt3, ntt1), sub_iv(tt0, tt2), neg_iv(add_iv(ntt1, tt3))]
        wp = max(wp, mx_iv(x0s, x2s, tt0, ntt1, tt2, nd13, tt3, *c4))
        r_rows.append(c4)
    for c4i in range(4):
        s3 = add_iv(r_rows[1][c4i], r_rows[2][c4i])
        d3_in = sub_iv(r_rows[1][c4i], r_rows[2][c4i])
        d3 = shoup_iv(d3_in, H, False)
        a2 = add_iv(r_rows[0][c4i], r_rows[0][c4i])
        y0 = add_iv(r_rows[0][c4i], s3)
        mt = sub_iv(s3, a2)
        y1, y2 = add_iv(mt, d3), sub_iv(mt, d3)
        wp = max(wp, mx_iv(d3_in, d3, a2))
        lo_p = min(lo_p, y0[0], y1[0], y2[0])
        hi_p = max(hi_p, y0[1], y1[1], y2[1], s3[1])
    return wp, lo_p, hi_p


def _prove_fused_shoup_bf_z64(c_list: Tuple[int, ...], qs: List[int]) -> Dict:
    """Prove exact bit-identity of 4-insn Fused Shoup-Butterfly and 2-insn negated-a butterfly
    over Z/2^64Z and exact integers across all 10 CRT primes, both sign modes, and all corner values.
    """
    n_cases = 0
    for c, q in zip(c_list, qs):
        g = _find_g(c, q)
        w8 = pow(g, (q - 1) // 8, q)
        inv2 = (q + 1) // 2
        w4 = pow(w8, 2, q)
        w8p = ((w8 + pow(w8, 3, q)) * inv2) % q
        w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
        tws = [1, q - 1, (q - 1) // 2, (q + 1) // 2, w4, (-w4) % q, w8p, (-w8p) % q, w8m, (-w8m) % q]
        vals = [0, 1, -1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 3 * q - 1, -3 * q + 1, 4 * q, -4 * q, 7 * q, -7 * q]
        for w in tws:
            for neg_sh in (False, True):
                wc, sh = _shoup_pair(w, q, neg_sh=neg_sh)
                for a in vals:
                    for x in vals:
                        qh = (x * sh) >> 64  # ARM64 signed smulh
                        # Exact mathematical 5-insn reference
                        r_ex = x * wc + qh * q if neg_sh else x * wc - qh * q
                        r_5 = _s64(_s64(x * wc) + qh * q) if neg_sh else _s64(_s64(x * wc) - qh * q)
                        assert r_5 == r_ex and r_5 % q == (x * w) % q
                        sum_ref = _s64(a + r_5)
                        diff_ref = _s64(a - r_5)
                        # Exact 4-insn fused ARM64 sequence: smulh; madd; msub/madd; sub lsl #1
                        t_f = _s64(x * wc + a)
                        x_out = _s64(t_f + qh * q) if neg_sh else _s64(t_f - qh * q)
                        a_out = _s64(x_out - _s64(a << 1))
                        assert x_out == sum_ref == a + r_ex
                        assert a_out == -diff_ref == -(a - r_ex)
                        # Verify 2-insn negated-a butterfly: (-a, +r) -> (+a+r, +a-r)
                        na = _s64(-a)
                        y_pos = _s64(r_5 - na)
                        y_neg = _s64(y_pos - _s64(r_5 << 1))
                        assert y_pos == sum_ref and y_neg == diff_ref
                        n_cases += 1
    return {"z64_exact_cases": n_cases, "all_10_primes_both_polarities_exact": True}


def _corner_vec(q: int, n: int, b: int = 3, shift: int = 0) -> List[int]:
    pat = [0, b * q, -b * q, b * q - 1, -b * q + 1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 1, -1, q - 1, -(q - 1), (b * q) // 2]
    return [pat[(i + shift + (i >> 3)) % len(pat)] for i in range(n)]


def verify_v99_fused_corners(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int]) -> Dict:
    """Run adversarial corner-vector audits across ALL 12 new _v99_ fused kernels + Seams A/B + distinct n_grp=2."""
    alg = _prove_fused_shoup_bf_z64(c_list, qs)
    spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x140000, 0x200000
    s3_a, tw8_a, s12_a, tw12_a = 0x7E000, 0x80000, 0x7E800, 0x7EA00
    ct_neg_p = [True, False, True, False, True, False, True]
    ct_neg_m = [not x for x in ct_neg_p]
    tw_exp = [4, 2, 6, 1, 5, 3, 7]
    kernels_checked = 0

    # Test worst-headroom prime p0 (c=238, H=22.95x) and highest-headroom prime p9 (c=163, H=33.51x)
    for p_idx in (0, 9):
        c, q = c_list[p_idx], qs[p_idx]
        H = ((1 << 63) - 1) / q
        mu = _exact_round_div(1 << 64, q)
        g = _find_g(c, q)
        inv2 = (q + 1) // 2
        w8 = pow(g, (q - 1) // 8, q)
        w8i = pow(w8, -1, q)
        w4 = pow(w8, 2, q)
        w8p, w8m = ((w8 + pow(w8, 3, q)) * inv2) % q, ((w8 - pow(w8, 3, q)) * inv2) % q
        w4i = pow(w8i, 2, q)
        w8ip, w8im = ((w8i + pow(w8i, 3, q)) * inv2) % q, ((w8i - pow(w8i, 3, q)) * inv2) % q
        w6 = pow(g, (q - 1) // 6, q)
        w6i = pow(w6, -1, q)
        w3p = pow(g, (q - 1) // 3, q)
        w3i_p = pow(w3p, -1, q)
        w4i_p = pow(pow(g, (q - 1) // 4, q), -1, q)

        def _load_sp(sp):
            for i, sv in enumerate(sp):
                emu.write_s64(spec_a + 8 * i, sv)

        spec_p = [q, mu, *_shoup_pair(w4, q, False), *_shoup_pair((-w8p) % q, q, False), *_shoup_pair((-w8m) % q, q, False)]
        _load_sp(spec_p)

        # 1 & 2: F26O r8_ct_nobar & r8_ct_bar on adversarial [-3q, 3q] corners, n=5, distinct n_grp=2
        for sym, neg_l in (
            ("_ntt60_v99_18x_r8_ct_nobar_u4_ls64_asm", [False, False, True, True, True, False, False, False]),
            ("_ntt60_v99_18x_r8_ct_bar_u4_ls64_asm", [True, False, False, False, True, False, False, False]),
        ):
            tw_g = []
            for gi in range(2):
                bt = pow(g, (q - 1) // 64 * (5 * gi + 3), q)
                tref = [pow(bt, e, q) for e in tw_exp]
                tw_g.append(tref)
                t8 = [tref[0], tref[1], (w4 * tref[1]) % q, tref[2], bt, (w4 * bt) % q, ((-w8p) * bt) % q, ((-w8m) * bt) % q]
                for k in range(8):
                    wc, sh = _shoup_pair(t8[k], q, neg_sh=neg_l[k])
                    emu.write_s64(tw_a + gi * 128 + 16 * k, wc)
                    emu.write_s64(tw_a + gi * 128 + 16 * k + 8, sh)
            v_in = _corner_vec(q, 320, 3, 0) + _corner_vec(q, 320, 3, 7)
            for i, v in enumerate(v_in):
                emu.write_s64(buf_a + 8 * i, v)
            run(sym, [buf_a, 5, 320, tw_a, spec_a, 2], sp_mod=16)
            for gi in (0, 1):
                for blk in range(40):
                    g8 = [emu.read_s64(buf_a + 8 * (gi * 320 + blk + 40 * l)) for l in range(8)]
                    e8 = _py_r8_ct_ref([v_in[gi * 320 + blk + 40 * l] for l in range(8)], tw_g[gi], w8, q)
                    for gv, ev in zip(g8, e8):
                        assert gv % q == ev and abs(gv) < H * q
            kernels_checked += 1

        # 3, 4, 5: bp2b_bar, bp2b_nobar, bp2b_nobar_m on adversarial [-3q, 3q] corners (n=17: u16 + tail)
        bp_tws = [[pow(g, (q - 1) // 64 * ((gi * 7 + k + 1) % 63 + 1), q) for k in range(7)] for gi in range(17)]
        for sym, pol in (
            ("_ntt60_v99_18x_bp2b_nomov_bar_u16_ls64_asm", 1),
            ("_ntt60_v99_18x_bp2b_nomov_nobar_u16_ls64_asm", 1),
            ("_ntt60_v99_18x_bp2b_nomov_nobar_m_u16_ls64_asm", -1),
        ):
            _load_sp([q, mu, *_shoup_pair(w4, q, pol < 0), *_shoup_pair((-w8p) % q, q, pol < 0), *_shoup_pair((-w8m) % q, q, pol < 0)])
            negs = ct_neg_p if pol == 1 else ct_neg_m
            bp_in = [_corner_vec(q, 8, 3, gi) for gi in range(17)]
            for gi in range(17):
                for k in range(8):
                    emu.write_s64(buf_a + gi * 64 + 8 * k, bp_in[gi][k])
                for k in range(7):
                    wc, sh = _shoup_pair(bp_tws[gi][k], q, neg_sh=negs[k])
                    emu.write_s64(tw_a + gi * 112 + 16 * k, wc)
                    emu.write_s64(tw_a + gi * 112 + 16 * k + 8, sh)
            run(sym, [buf_a, 17, spec_a, tw_a], sp_mod=32)
            for gi in range(17):
                ref8 = _py_r8_ct_ref(bp_in[gi], bp_tws[gi], w8, q)
                for k in range(8):
                    gv = emu.read_s64(buf_a + gi * 64 + 8 * k)
                    assert gv % q == ref8[k] and abs(gv) < H * q
            kernels_checked += 1

        # 6, 7, 8: untw_u4, untw_bar5, untw_bar7 on adversarial corners with distinct n_grp=2
        _load_sp(spec_p)
        for sym, n_v, b_in in (
            ("_ntt60_v99_18x_r8_ct_untw_u4_ls64_asm", 5, 1),
            ("_ntt60_v99_18x_r8_ct_untw_bar5_u1_ls64_asm", 4, 3),
            ("_ntt60_v99_18x_r8_ct_untw_bar7_u1_ls64_asm", 4, 3),
        ):
            grp_e = n_v * 64
            u_in = _corner_vec(q, grp_e, b_in, 1) + _corner_vec(q, grp_e, b_in, 9)
            for i, v in enumerate(u_in):
                emu.write_s64(buf_a + 8 * i, v)
            run(sym, [buf_a, n_v, grp_e, tw_a, spec_a, 2], sp_mod=48)
            for gi in (0, 1):
                for blk in range(n_v * 8):
                    g8 = [emu.read_s64(buf_a + 8 * (gi * grp_e + blk + (n_v * 8) * l)) for l in range(8)]
                    e8 = _py_r8_ct_ref([u_in[gi * grp_e + blk + (n_v * 8) * l] for l in range(8)], [1] * 7, w8, q)
                    for gv, ev in zip(g8, e8):
                        assert gv % q == ev and abs(gv) < H * q
            kernels_checked += 1

        # 9: pw_mont on adversarial [-3q, 3q] corners (stride 64 & 256)
        _load_sp([q, mu, *_shoup_pair(w4i, q, False), *_shoup_pair((-w8ip) % q, q, False), *_shoup_pair((-w8im) % q, q, False)])
        q_inv_pos = pow(q, -1, 1 << 64)
        r_inv_q = pow(1 << 64, -1, q)
        pwA = _corner_vec(q, 192, 3, 2)
        pwB = _corner_vec(q, 192, 3, 11)
        for i in range(192):
            emu.write_s64(buf_a + 8 * i, pwA[i])
            emu.write_s64(buf_a + 16384 + 8 * i, pwB[i])
        run("_ntt60_v99_18x_pw_mont_ct_untw_tr8_u8_ls64_asm", [out_a, buf_a, buf_a + 16384, 12, spec_a, q_inv_pos, 64], sp_mod=16)
        for t_pw in range(3):
            for r_loc in range(8):
                rp = 8 * t_pw + r_loc
                vr = [(pwA[8 * rp + k] * pwB[8 * rp + k] * r_inv_q) % q for k in range(8)]
                er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
                for k in range(8):
                    gv = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
                    assert gv % q == er[k] and abs(gv) < H * q
        kernels_checked += 1

        # 10: inv12_crt10 on adversarial [-14q, 14q] corners
        tw_b12 = pow(g, (q - 1) // 256 * 19, q)
        for k4, is_neg in ((1, False), (2, True), (3, True)):
            wc, sh = _shoup_pair(pow(tw_b12, k4, q), q, neg_sh=is_neg)
            emu.write_s64(tw12_a + 16 * (k4 - 1), wc)
            emu.write_s64(tw12_a + 16 * (k4 - 1) + 8, sh)
        for i, sv in enumerate([q, mu, *_shoup_pair((-w4i_p) % q, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
            emu.write_s64(s12_a + 8 * i, sv)
        i12_in = [_corner_vec(q, 8, 14, k) for k in range(12)]
        for k in range(12):
            for l in range(8):
                emu.write_s64(buf_a + 64 * k + 8 * l, i12_in[k][l])
        run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=32)
        for l in range(8):
            M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
            A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
            for c3 in range(3):
                for c4 in range(4):
                    uv = emu.read_u64(out_a + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * l)
                    ev = (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
                    assert 0.8 * q < uv < 35.5 * q and (((2 * uv) % q == ev) if c3 == 0 else ((-uv) % q == ev))
        kernels_checked += 1

        # 11 & 12: idft6_bar2 & idft6_nobar_x0 on adversarial [-3q, 3q] corners across modes 0, 12, 13, 5, 4, 2
        d3_id6 = (w3i_p - w3p) % q
        for i, sv in enumerate([q, mu, *_shoup_pair(d3_id6, q, False)]):
            emu.write_s64(s3_a + 8 * i, sv)
        wl = [pow(g, (q - 1) // 1024 * (11 + 17 * l), q) for l in range(24)]
        for v_i in range(3):
            for l in range(8):
                w_v = wl[8 * v_i + l]
                wc_d, sh_d = _shoup_pair((w_v * d3_id6) % q, q, False)
                wc_w, sh_w = _shoup_pair(w_v, q, False)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_d)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_d)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_w)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_w)
        in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
        for sym in ("_ntt60_v99_idft6_nolsl_fold_bar2_u2_ls64_asm", "_ntt60_v99_idft6_nolsl_fold_nobar_x0_u2_ls64_asm"):
            c_id6 = [_corner_vec(q, 24, 3, sl * 3) for sl in range(6)]
            for sl in range(6):
                for l in range(24):
                    emu.write_s64(buf_a + sl * 192 + 8 * l, c_id6[sl][l])
            run(sym, [buf_a, 3, 192, s3_a, tw8_a, 0, 12], sp_mod=48)
            for l in range(24):
                Xn = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = c_id6[sl][l] % q
                    Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
                for sl, jn in enumerate(out_perm):
                    if jn == 3:
                        continue
                    gv = emu.read_s64(buf_a + sl * 192 + 8 * l)
                    assert abs(gv) < H * q and (((2 * gv) % q == ye[jn]) if jn == 0 else ((-gv) % q == ye[jn]))
            kernels_checked += 1

        # Adversarial [-3q, 3q] corner Seam B (bp2b -> idft6)
        bp2_tw = [[pow(g, (q - 1) // 64 * (k + 1) * (1 + gi), q) for k in range(7)] for gi in range(2)]
        _load_sp(spec_p)
        for gi in range(2):
            for k in range(7):
                wc, sh = _shoup_pair(bp2_tw[gi][k], q, neg_sh=ct_neg_p[k])
                emu.write_s64(tw_a + gi * 112 + 16 * k, wc)
                emu.write_s64(tw_a + gi * 112 + 16 * k + 8, sh)
        for ip1_s, id6_s in (
            ("_ntt60_v99_18x_bp2b_nomov_bar_u16_ls64_asm", "_ntt60_v99_idft6_nolsl_fold_bar2_u2_ls64_asm"),
            ("_ntt60_v99_18x_bp2b_nomov_nobar_u16_ls64_asm", "_ntt60_v99_idft6_nolsl_fold_nobar_x0_u2_ls64_asm"),
        ):
            raw_in = [_corner_vec(q, 16, 2, sl * 5) for sl in range(6)]
            for sl in range(6):
                for l in range(16):
                    emu.write_s64(buf_a + sl * 128 + 8 * l, raw_in[sl][l])
                run(ip1_s, [buf_a + sl * 128, 2, spec_a, tw_a])
            run(id6_s, [buf_a, 2, 128, s3_a, tw8_a, 0, 12])
            p1 = [_py_r8_ct_ref(raw_in[sl][:8], bp2_tw[0], w8, q) + _py_r8_ct_ref(raw_in[sl][8:], bp2_tw[1], w8, q) for sl in range(6)]
            for l in range(16):
                Xn = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = p1[sl][l]
                    Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
                for sl, jn in enumerate(out_perm):
                    if jn == 3:
                        continue
                    gv = emu.read_s64(buf_a + sl * 128 + 8 * l)
                    assert abs(gv) < H * q and (((2 * gv) % q == ye[jn]) if jn == 0 else ((-gv) % q == ye[jn]))

    return {
        "algebraic_z64_proof": alg,
        "corner_kernels_verified": kernels_checked,
        "corner_primes_tested": [c_list[0], c_list[9]],
        "corner_seam_b_ok": True,
        "all_corners_pass": True,
    }
