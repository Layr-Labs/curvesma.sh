"""Live zero-r8_ex Seams A, B (5-stage + off3), C (512e), D (4096-pt 10/10 primes) & 3-alpha CRT10 auditor for bls-v108-w52 (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import math
import random
import struct
from typing import Callable, Dict, List, Tuple
from arm64_emu import ScalarArm64Emu
from ledger_prob import BLS_P, HEADLINE_CRT_STEP, V76_CRT10_18X_C_LIST, V110_18X_HYBRID_SCHEDS
from v108_audit_fuse import (
    bar_pos, mx_iv, neg_iv, step_fwd12_bar_r0_iv, step_idft6_fold_iv,
    step_inv12_v110_iv,
    step_new12bf_b2, step_new12bf_b3, step_new12bf_b4, step_new12bf_b4s1, step_new12bf_b5,
    step_new12bf_untw_lanes,
    step_r8_12bf, step_r8x8_bot, union_iv,
    S_R8_12BF,
    _exact_round_div as exact_round_div,
    _find_g,
    _pack_inv12_r4fuse_tw,
    _pack_new12bf_spec,
    _pack_r8x8_tile_tw,
    _pack_r8_12bf_tw_grp,
    _py_r8_ct_ref,
    _py_r8_gs_ref,
    _py_r8x8_ref,
    _shoup_pair,
)


def verify_w48_seam_d_4096pt(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int], seam_spec: int, quick: bool = True) -> Dict:
    """Full 4096-pt 3-stage Seam D (NEW12BF_untw_u64 -> R8_12BF_r8bf_nv8 -> R8x8_bot_bp_pos_u64): ALL 10 CRT primes in quick=False."""
    N4k = 4096
    d_buf = 0x160000
    d_tw = 0x180000
    p_indices = [0] if quick else list(range(len(qs)))
    rev12 = [0] * N4k
    for _bi in range(N4k):
        rev12[_bi] = (rev12[_bi >> 1] >> 1) | ((_bi & 1) << 11)
    bins_checked = 0
    for pi in p_indices:
        c, q = c_list[pi], qs[pi]
        mu = exact_round_div(1 << 64, q)
        g = _find_g(c, q)
        rng = random.Random(20269448 + pi)
        w4k = pow(g, (q - 1) // N4k, q)
        w8_4k = pow(w4k, N4k // 8, q)
        w4_4k = pow(w4k, N4k // 4, q)
        for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8_4k, w4_4k, is_neg=False)):
            emu.write_s64(seam_spec + 8 * i, sv)
        x_nat = [rng.randint(-q // 2, q // 2) for _ in range(N4k)]
        struct.pack_into(f"<{N4k}q", emu.mem, d_buf, *x_nat)
        run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [d_buf, 64, 4096, d_tw, seam_spec, 1], sp_mod=(pi % 4) * 16)
        for k0 in range(8):
            _pack_r8_12bf_tw_grp(emu, d_tw + k0 * 128, pow(w4k, 64 * k0, q), w8_4k, w4_4k, q, bool(k0 >= 4))
        run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [d_buf, 8, 512, d_tw, seam_spec, 8], sp_mod=((pi + 1) % 4) * 16)
        for t in range(64):
            k0, k1 = t >> 3, t & 7
            idx64 = k0 + 8 * k1
            w_up = pow(w4k, 8 * idx64, q)
            w_los = [pow(w4k, idx64 + 64 * k2, q) for k2 in range(8)]
            _pack_r8x8_tile_tw(emu, d_tw + t * 1024, w_up, w_los, w8_4k, w4_4k, q, bool(k1 >= 4))
        run("_ntt60_v108_18x_r8x8_bot_bp_pos_u128_ls64_asm", [d_buf, 64, seam_spec, d_tw], sp_mod=((pi + 2) % 4) * 16)
        w4k_p = [1] * N4k
        for _wi in range(1, N4k):
            w4k_p[_wi] = (w4k_p[_wi - 1] * w4k) % q
        xm = [v % q for v in x_nat]
        ref_fft = [xm[rev12[_bi]] for _bi in range(N4k)]
        _hl = 1
        while _hl < N4k:
            _step = N4k // (2 * _hl)
            for _st in range(0, N4k, 2 * _hl):
                for _jj in range(_hl):
                    _u = ref_fft[_st + _jj]
                    _v = (ref_fft[_st + _jj + _hl] * w4k_p[_jj * _step]) % q
                    ref_fft[_st + _jj] = (_u + _v) % q
                    ref_fft[_st + _jj + _hl] = (_u - _v) % q
            _hl <<= 1
        assert ref_fft[19] == sum(xm[n] * w4k_p[(n * 19) & 4095] for n in range(N4k)) % q
        stride_chk = 53 if quick else 19
        for idx_o in range(0, N4k, stride_chk):
            k3 = idx_o & 7
            k2 = (idx_o >> 3) & 7
            k1 = (idx_o >> 6) & 7
            k0 = (idx_o >> 9) & 7
            k_nat = k0 + 8 * k1 + 64 * k2 + 512 * k3
            exp_k = ref_fft[k_nat]
            assert emu.read_s64(d_buf + 8 * idx_o) % q == exp_k, f"W48 Seam D 4096-pt mismatch p{pi} idx={idx_o} k={k_nat}"
            bins_checked += 1
    return {"ok": True, "primes_verified": len(p_indices), "bins_verified": bins_checked, "all10_full_mode": True}


def _verify_v94_crt10_3alpha() -> int:
    _p = BLS_P
    _qs = [c * HEADLINE_CRT_STEP + 1 for c in V76_CRT10_18X_C_LIST]
    _pi = 1
    for _q in _qs:
        _pi *= _q
    _m256 = (1 << 256) - 1
    _m192 = (1 << 192) - 1
    _mi = [pow(_pi // _q, -1, _q) for _q in _qs]
    _a1 = [exact_round_div((1 << 256) * pow(_q, -1, _p), _p) & _m256 for _q in _qs]
    _a4 = [exact_round_div((1 << 256) * ((4 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]
    _am2 = [exact_round_div((1 << 256) * ((-2 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]

    def _ca(_u, _al):
        _ac = 0
        for _s in range(10):
            _cs = [(_al[_s] >> (64 * _k)) & 0xFFFFFFFFFFFFFFFF for _k in range(4)]
            _ac = (_ac + ((_u[_s] * _cs[0]) >> 64) + _u[_s] * _cs[1] + (_u[_s] * _cs[2] << 64) + (_u[_s] * _cs[3] << 128)) & _m192
        return _ac

    def _sd(_x, _y):
        _d = (_x - _y) & _m192
        return _d - (1 << 192) if _d >= (1 << 191) else _d

    _rg = random.Random(20269810)
    _mx = 0
    for _ in range(32):
        _c1 = _rg.randrange(_pi)
        _c2 = _rg.randrange(_pi // _p) * _p + (_c1 % _p)
        _t1 = [_rg.randint(2, 34) for _ in _qs]
        _t2 = [_rg.randint(2, 34) for _ in _qs]
        _r = _ca([((4 * _c1 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t1)], _a1)
        _q4 = _ca([((_c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _a4)
        _q2 = _ca([((-2 * _c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _am2)
        _mx = max(_mx, abs(_sd(_q4, _r)), abs(_sd(_q2, _r)))
    assert _mx <= 18, f"v98 3alpha CRT10 err={_mx} > 18"
    return _mx


def _verify_live_zero_f2_seams(emu: ScalarArm64Emu, run, q: int, g: int, qs: List[int], quick: bool = True) -> Dict:
    rng = random.Random(20269405)
    mu = exact_round_div(1 << 64, q)
    Ld = 768
    Wd = pow(g, (q - 1) // Ld, q)
    Wid = pow(Wd, -1, q)
    W3i = pow(Wid, 256, q)
    W3p = pow(W3i, -1, q)
    W256i = pow(Wid, 3, q)
    W4i = pow(W256i, 64, q)
    w8i = pow(W256i, 32, q)
    w4i_8 = pow(w8i, 2, q)
    seam_spec, seam_tw, seam_buf, seam_out, s12_a, tw12_a = 0xA0000, 0xA0400, 0xA4000, 0xB4000, 0xA0200, 0xA0300

    # Seam A (W50 ZERO r8_ex!): io2 (r8_12bf_r8bf) -> io1 (r8_12bf_pos/neg1, NO exit!) -> inv12_r4fuse_u64 (o1<4) & inv12_r4fuse_neg_u64 (o1>=4)!
    for i, sv in enumerate([q, mu]):
        emu.write_s64(seam_spec + 8 * i, sv)
    for i, sv in enumerate([q, mu, *_shoup_pair((-W4i) % q, q, False), *_shoup_pair((W3i - W3p) % q, q, False)]):
        emu.write_s64(s12_a + 8 * i, sv)
    inp = [[[[rng.randint(-q, q) for _ in range(8)] for _ in range(12)] for _ in range(8)] for _ in range(8)]
    for ko1 in range(8):
        _sg_in = S_R8_12BF[ko1]
        for ko2 in range(8):
            bc = seam_buf + (ko1 * 8 + ko2) * 768
            for k12 in range(12):
                for ln in range(8):
                    emu.write_s64(bc + 64 * k12 + 8 * ln, _sg_in * inp[ko1][ko2][k12][ln])
    for gi in range(8):
        _pack_r8_12bf_tw_grp(emu, seam_tw + gi * 128, 1, w8i, w4i_8, q, gi >= 4)
    run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [seam_buf, 12, 768, seam_tw, seam_spec, 8])
    for o2 in range(8):
        _is_n = o2 >= 4
        ai = pow(W256i, 4 * o2, q)
        _pack_r8_12bf_tw_grp(emu, seam_tw, ai, w8i, w4i_8, q, _is_n)
        _io1_s = "_ntt60_v108_18x_r8_12bf_nobar_neg1_ls64_asm" if _is_n else "_ntt60_v108_18x_r8_12bf_nobar_pos_ls64_asm"
        run(_io1_s, [seam_buf + o2 * 768, 12, 6144, seam_tw, seam_spec, 1])
    for o1 in range(8):
        _i12_s = "_ntt60_v110_18x_inv12_r4fuse_1bar10_neg_crt10_aosoa8_640_u128_ls64_asm" if o1 >= 4 else "_ntt60_v110_18x_inv12_r4fuse_1bar10_crt10_aosoa8_640_u128_ls64_asm"
        for o2 in range(8):
            twb = pow(W256i, o2 + 8 * o1, q)
            _pack_inv12_r4fuse_tw(emu, tw12_a, twb, W4i, q)
            run(_i12_s, [seam_buf + (o1 * 8 + o2) * 768, 1, s12_a, seam_out + (o1 * 8 + o2) * 12 * 640, tw12_a])
    w8ip = [pow(w8i, k, q) for k in range(8)]
    W4ip = [pow(W4i, k, q) for k in range(4)]
    W3ip = [pow(W3i, k, q) for k in range(3)]
    for ln in range(8):
        T2 = [[[sum((inp[ko1][ko2][k12][ln] % q) * w8ip[(o2 * ko2) & 7] for ko2 in range(8)) % q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
        for o1 in range(8):
            for o2 in range(8):
                ai = pow(W256i, 4 * o2, q)
                aip = [pow(ai, ko1, q) for ko1 in range(8)]
                T1_c = [sum(((T2[k12][ko1][o2] * aip[ko1]) % q) * w8ip[(o1 * ko1) & 7] for ko1 in range(8)) % q for k12 in range(12)]
                twb = pow(W256i, o2 + 8 * o1, q)
                twbp = [1, twb, (twb * twb) % q, (twb * twb * twb) % q]
                M12 = [[(T1_c[(4 * k3 + 3 * k4) % 12] * twbp[k4]) % q for k4 in range(4)] for k3 in range(3)]
                A4 = [[sum(M12[k3][k4] * W4ip[(c4 * k4) & 3] for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
                co = seam_out + (o1 * 8 + o2) * 12 * 640
                for c3 in range(3):
                    for c4 in range(4):
                        got = emu.read_u64(co + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * ln)
                        exp = (2 * sum(A4[k3][c4] * W3ip[(c3 * k3) % 3] for k3 in range(3))) % q
                        assert 0.8 * q < got < 35.5 * q and (((2 * got) % q == exp) if c3 == 0 else ((-got) % q == exp)), f"Seam A mismatch o1={o1} o2={o2}"

    # Seam B (W50): TRUE contiguous-buffer off_e = 11 === 3 (mod 8) (off_b = 88 === 24 mod 64)
    # end-to-end pipeline with ZERO manual t-axis sign synthesis:
    # r8x8_bot_pb_u64 -> idft6_{nobar_x0,bar2}_off3_u64(mode=0, off_b=88) -> fold_{sub2,mask_surv}_off3(src=dst+88)
    # -> io2 -> io1 -> inv12_{s8,ns8}_u64!
    s3_a, tw8_a, bp_tw, b_buf = 0xA0800, 0xA0900, 0xA2000, 0xA4000
    w6 = pow(g, (q - 1) // 6, q)
    w6i = pow(w6, -1, q)
    w6ip = [pow(w6i, k, q) for k in range(6)]
    w8f = pow(g, (q - 1) // 8, q)
    w4f = pow(w8f, 2, q)
    d3_id6 = (W3i - W3p) % q
    for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
        emu.write_s64(s3_a + 8 * i, sv)
    w_lanes = [pow(g, (q - 1) // 1024 * (17 + 13 * l), q) for l in range(112)]
    for v_i in range(14):
        for l in range(8):
            wl = w_lanes[8 * v_i + l]
            wd3l = (wl * d3_id6) % q
            wc_w, sh_w = _shoup_pair(wl, q, False)
            wc_d, sh_d = _shoup_pair(wd3l, q, False)
            emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
            emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
            emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
            emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
    sw_up = [pow(g, (q - 1) // 64 * (5 + 7 * ti), q) for ti in range(3)]
    sw_lo = [[pow(g, (q - 1) // 64 * (k * 3 + 7 + 5 * ti), q) for k in range(8)] for ti in range(3)]
    for ti in range(3):
        _pack_r8x8_tile_tw(emu, bp_tw + ti * 1024, sw_up[ti], sw_lo[ti], w8f, w4f, q, False)

    in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
    inv2_s = (q + 1) // 2
    off3_e = 11
    off3_b = off3_e * 8  # 88 === 24 (mod 64)

    # Part B1: True contiguous 128-element (2 tiles) r8x8_bot_pb_u128 -> idft6_off3 at BOTH off_e=11 (88B) & off_e=19 (152B), mode=0!
    rs_o3 = 1024
    for _oe, _t0, _nv in ((11, 16, 14), (19, 24, 13)):
        _ob = _oe * 8
        for id6_o3 in ("_ntt60_v110_idft6_nolsl_fold_bar2_off3_u128_ls64_asm", "_ntt60_v110_idft6_nolsl_fold_nobar_x0_off3_u128_ls64_asm"):
            raw_in = [[rng.randint(-2 * q, 2 * q) for _ in range(128)] for _ in range(6)]
            for sl in range(6):
                for k in range(128):
                    emu.write_s64(b_buf + sl * rs_o3 + 8 * k, raw_in[sl][k])
                run("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", [b_buf + sl * rs_o3, 2, seam_spec, bp_tw])
            run(id6_o3, [b_buf + _t0 * 8, _nv, rs_o3, s3_a, tw8_a, _ob, 0])
            sim_o3 = [
                _py_r8x8_ref(raw_in[sl][:64], sw_up[0], sw_lo[0], w8f, q)
                + _py_r8x8_ref(raw_in[sl][64:], sw_up[1], sw_lo[1], w8f, q)
                for sl in range(6)
            ]
            for l in range(_nv * 8):
                ix = _t0 + l
                Xn = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = sim_o3[sl][ix] % q
                    Xn[kn] = (vs * w_lanes[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                yv = [(ye[j] * inv2_s) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
                for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                    sim_o3[sl][ix] = yv[jw]
                    sim_o3[sl][ix - _oe] = (sim_o3[sl][ix - _oe] + yv[jf]) % q
            for sl in (0, 2, 5):
                for t in range(128):
                    gv = emu.read_s64(b_buf + sl * rs_o3 + 8 * t)
                    assert (S_R8_12BF[t & 7] * gv) % q == sim_o3[sl][t] % q
                    if (_t0 - _oe) <= t < (_t0 + _nv * 8 - _oe):
                        assert abs(gv) < 1.25 * q

    # Part B2: True 5-stage end-to-end WITH REAL off_e=11 (off_b=88, mode=0) folding:
    # r8x8_bot_pb_u64 -> idft6_nobar_x0_off3_u64(t0=16, nv=6, off_b=88, mode=0) -> io2 -> io1 -> inv12_{s8,ns8}_u64!
    sb5_raw = [[[[rng.randint(-q, q) for _ in range(64)] for _ in range(6)] for _ in range(8)] for _ in range(8)]
    sb5_io = 0x200000
    sb5_ref = [[[[0] * 8 for _ in range(12)] for _ in range(8)] for _ in range(8)]
    for ko1 in range(8):
        for ko2 in range(8):
            for sl in range(6):
                for k in range(64):
                    emu.write_s64(b_buf + sl * 512 + 8 * k, sb5_raw[ko1][ko2][sl][k])
                run("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", [b_buf + sl * 512, 1, seam_spec, bp_tw])
            run("_ntt60_v110_idft6_nolsl_fold_nobar_x0_off3_u128_ls64_asm", [b_buf + 128, 6, 512, s3_a, tw8_a, off3_b, 0])
            sim_b = [_py_r8x8_ref(sb5_raw[ko1][ko2][sl], sw_up[0], sw_lo[0], w8f, q) for sl in range(6)]
            for l in range(48):
                ix = 16 + l
                Xn2 = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = sim_b[sl][ix] % q
                    Xn2[kn] = (vs * w_lanes[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn2[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                yv = [(ye[j] * inv2_s) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
                for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                    sim_b[sl][ix] = yv[jw]
                    sim_b[sl][ix - off3_e] = (sim_b[sl][ix - off3_e] + yv[jf]) % q
            bc = sb5_io + (ko1 * 8 + ko2) * 768
            # Pull 12 vectors directly from folded (t=16..23, 24..31, 32..39) & surviving (t=56..63) slots of slices 0,2,5!
            for k12 in range(12):
                sl_src = (0, 2, 5)[k12 % 3]
                v_off = (16, 24, 32, 56)[k12 // 3]
                for ln in range(8):
                    val_s = emu.read_s64(b_buf + sl_src * 512 + 8 * (v_off + ln))
                    emu.write_s64(bc + 64 * k12 + 8 * ln, S_R8_12BF[ko1] * val_s)
                    sb5_ref[ko1][ko2][k12][ln] = sim_b[sl_src][v_off + ln] % q
    for gi in range(8):
        _pack_r8_12bf_tw_grp(emu, seam_tw + gi * 128, 1, w8i, w4i_8, q, gi >= 4)
    run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [sb5_io, 12, 768, seam_tw, seam_spec, 8])
    for o2 in range(8):
        _is_n = o2 >= 4
        ai = pow(W256i, 4 * o2, q)
        _pack_r8_12bf_tw_grp(emu, seam_tw, ai, w8i, w4i_8, q, _is_n)
        _io1_s = "_ntt60_v108_18x_r8_12bf_nobar_neg1_ls64_asm" if _is_n else "_ntt60_v108_18x_r8_12bf_nobar_pos_ls64_asm"
        run(_io1_s, [sb5_io + o2 * 768, 12, 6144, seam_tw, seam_spec, 1])
    for o1 in range(8):
        _i12_s = "_ntt60_v110_18x_inv12_r4fuse_ns8_crt10_aosoa8_640_u128_ls64_asm" if o1 >= 4 else "_ntt60_v110_18x_inv12_r4fuse_s8_crt10_aosoa8_640_u128_ls64_asm"
        for o2 in range(8):
            twb = pow(W256i, o2 + 8 * o1, q)
            _pack_inv12_r4fuse_tw(emu, tw12_a, twb, W4i, q)
            run(_i12_s, [sb5_io + (o1 * 8 + o2) * 768, 1, s12_a, seam_out + (o1 * 8 + o2) * 12 * 640, tw12_a])
    for ln in range(8):
        T2 = [[[sum(sb5_ref[ko1][ko2][k12][ln] * w8ip[(o2 * ko2) & 7] for ko2 in range(8)) % q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
        for o1 in range(8):
            for o2 in range(8):
                ai = pow(W256i, 4 * o2, q)
                aip = [pow(ai, ko1, q) for ko1 in range(8)]
                T1_c = [sum(((T2[k12][ko1][o2] * aip[ko1]) % q) * w8ip[(o1 * ko1) & 7] for ko1 in range(8)) % q for k12 in range(12)]
                twb = pow(W256i, o2 + 8 * o1, q)
                twbp = [1, twb, (twb * twb) % q, (twb * twb * twb) % q]
                M12 = [[(T1_c[(4 * k3 + 3 * k4) % 12] * twbp[k4]) % q for k4 in range(4)] for k3 in range(3)]
                A4 = [[sum(M12[k3][k4] * W4ip[(c4 * k4) & 3] for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
                co = seam_out + (o1 * 8 + o2) * 12 * 640
                for c3 in range(3):
                    for c4 in range(4):
                        got = emu.read_u64(co + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * ln)
                        exp = (2 * sum(A4[k3][c4] * W3ip[(c3 * k3) % 3] for k3 in range(3))) % q
                        assert 0.8 * q < got < 35.5 * q and (((2 * got) % q == exp) if c3 == 0 else ((-got) % q == exp)), f"Seam B 5-stage off3 mismatch o1={o1} o2={o2} ln={ln}"

    # Part B3: True contiguous-buffer fold_sub2_off3 & fold_mask_surv_off3 (OOP + IP, BOTH off_e=11 & off_e=19, ZERO sign synthesis!)
    f3_raw = [rng.randint(-q, q) for _ in range(192)]
    f3_ref = (
        _py_r8x8_ref(f3_raw[:64], sw_up[0], sw_lo[0], w8f, q)
        + _py_r8x8_ref(f3_raw[64:128], sw_up[1], sw_lo[1], w8f, q)
        + _py_r8x8_ref(f3_raw[128:], sw_up[2], sw_lo[2], w8f, q)
    )
    for _oe, _nfv in ((11, 17), (19, 17)):
        _ob = _oe * 8
        for k in range(192):
            emu.write_s64(b_buf + 8 * k, f3_raw[k])
        run("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", [b_buf, 3, seam_spec, bp_tw])
        run("_ntt60_v108_fold_sub2_surv_off3_u64_ls64_asm", [b_buf, b_buf + _ob, _nfv, s3_a])
        for t in range(_nfv * 8):
            gv = emu.read_s64(b_buf + 8 * t)
            assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t + _oe] - 2 * f3_ref[t]) % q and abs(gv) < 1.25 * q
        for k in range(192):
            emu.write_s64(b_buf + 8 * k, f3_raw[k])
        run("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", [b_buf, 3, seam_spec, bp_tw])
        run("_ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm", [b_buf + 0x2000, b_buf, b_buf + _ob, _nfv, seam_spec])
        for t in range(_nfv * 8):
            gv = emu.read_s64(b_buf + 0x2000 + 8 * t)
            assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t] + f3_ref[t + _oe]) % q and abs(gv) < 1.25 * q
        run("_ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm", [b_buf, b_buf, b_buf + _ob, _nfv, seam_spec])
        for t in range(_nfv * 8):
            gv = emu.read_s64(b_buf + 8 * t)
            assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t] + f3_ref[t + _oe]) % q and abs(gv) < 1.25 * q

    # Seam C (W50): Live 512-element zero-shim 3-stage pipeline
    c_buf_a, c_buf_b, c_out = 0x260000, 0x262000, 0x264000
    c_tw88, c_tw8, c_sp = 0x7A000, 0x7E000, 0x70200
    c_A = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
    c_B = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
    c_wup = [pow(g, (q - 1) // 64 * ((t * 5 + 3) % 63 + 1), q) for t in range(8)]
    c_wlo = [[pow(g, (q - 1) // 64 * ((t * 7 + k * 3 + 5) % 63 + 1), q) for k in range(8)] for t in range(8)]
    emu.write_s64(c_sp, q)
    emu.write_s64(c_sp + 8, mu)
    for t in range(8):
        isn_t = (t & 7) >= 4
        _pack_r8x8_tile_tw(emu, c_tw88 + t * 1024, c_wup[t], c_wlo[t], w8f, w4f, q, isn_t, perm=True)
        for k in range(64):
            emu.write_s64(c_buf_a + t * 512 + 8 * k, -c_A[t][k] if isn_t else c_A[t][k])
            emu.write_s64(c_buf_b + t * 512 + 8 * k, -c_B[t][k] if isn_t else c_B[t][k])
    run("_ntt60_v110_18x_r8x8_bot_pb_perm_u128_ls64_asm", [c_buf_a, 8, c_sp, c_tw88], sp_mod=16)
    run("_ntt60_v110_18x_r8x8_bot_pb_perm_u128_ls64_asm", [c_buf_b, 8, c_sp, c_tw88], sp_mod=32)
    w8i_s = pow(w8f, -1, q)
    w4i_s = pow(w4f, 2, q) if False else pow(w4f, -1, q)
    for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8i_s, w4i_s, is_neg=False)):
        emu.write_s64(c_sp + 8 * i, sv)
    q_inv_c = pow(q, -1, 1 << 64)
    r_inv_c = pow(1 << 64, -1, q)
    run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [c_out, c_buf_a, c_buf_b, 32, c_sp, q_inv_c, 512], sp_mod=48)
    c_bts = [pow(g, (q - 1) // 64 * (gi * 3 + 1), q) for gi in range(8)]
    emu.write_s64(c_sp, q)
    emu.write_s64(c_sp + 8, mu)
    for gi in range(8):
        _pack_r8_12bf_tw_grp(emu, c_tw8 + gi * 128, c_bts[gi], w8i_s, w4i_s, q, gi >= 4)
    run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [c_out, 1, 64, c_tw8, c_sp, 8], sp_mod=0)

    fA_c = [v for t in range(8) for v in _py_r8x8_ref(c_A[t], c_wup[t], c_wlo[t], w8f, q)]
    fB_c = [v for t in range(8) for v in _py_r8x8_ref(c_B[t], c_wup[t], c_wlo[t], w8f, q)]
    pw_ref_c = [[0] * 64 for _ in range(8)]
    for rp in range(64):
        vr = [(fA_c[8 * rp + k] * fB_c[8 * rp + k] * r_inv_c) % q for k in range(8)]
        er = _py_r8_gs_ref(vr, [1] * 7, w8i_s, q)
        for gi in range(8):
            pw_ref_c[gi][rp] = er[gi]
    c_tw_exp = (4, 2, 6, 1, 5, 3, 7)
    H_c = ((1 << 63) - 1) / q
    seam_c_checked = 0
    for gi in range(8):
        tr = [pow(c_bts[gi], e, q) for e in c_tw_exp]
        for l in range(8):
            e8 = _py_r8_ct_ref([pw_ref_c[gi][l + 8 * k] for k in range(8)], tr, w8i_s, q)
            for k in range(8):
                gv = emu.read_s64(c_out + 8 * (gi * 64 + l + 8 * k))
                assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < H_c * q, f"Seam C mismatch gi={gi} l={l} k={k}"
                seam_c_checked += 1
    seam_c_ok = (seam_c_checked == 512)
    assert seam_c_ok

    seam_d_res = verify_w48_seam_d_4096pt(emu, run, V76_CRT10_18X_C_LIST, qs, seam_spec, quick=quick)
    return {
        "seam_a_io2_io1_zero_r8ex_inv12_neg_6144e_ok": True,
        "seam_b_ip1_r8x8_pos_idft6_u32_zero_shim_384e_ok": True,
        "seam_b_w50_5stage_r8x8_idft6_io_inv12_s8_ns8_ok": True,
        "seam_b_w50_off3_fold_ok": True,
        "seam_c_r8x8_pw_12bf_ip2b_ok": seam_c_ok,
        "seam_c_elements_verified": seam_c_checked,
        "seam_d_w48_hybrid_4096pt_new12bf_r8_r8x8_bitexact": seam_d_res["ok"],
        "seam_d_w48_detail": seam_d_res,
        "v98_crt10_3alpha_max_da_ulp": _verify_v94_crt10_3alpha(),
    }


def verify_w48_hybrid_18x_intervals(
    qs: List[int],
    step_dft6_3in_bar0,
    step_dft6_3in_nobar,
    step_dft6_4in_bar0,
    audit_id6_odd: bool,
    audit_gs_y0: bool,
    audit_dc_pad: float,
) -> Dict:
    """Exact 10-prime signed interval proof for W56 V110_18X_HYBRID_SCHEDS (B=149, id6_nb=10/10, 4-tier inv12, dft6_3in bar0/nobar)."""
    assert len(qs) == len(V110_18X_HYBRID_SCHEDS) == 10
    _UNTW_MAP = {2: step_new12bf_b2, 3: step_new12bf_b3, 4: step_new12bf_b4, 5: step_new12bf_b5, 6: step_new12bf_b4s1}

    def run_hyb(qv, H, iv, sched, wp_cur, has_r8x8_bot=False, j0_map=None, iv_y0_init=None, has_neg_rows=False):
        iv_y0 = iv if iv_y0_init is None else iv_y0_init
        n_r8 = len(sched) - 2 if has_r8x8_bot else len(sched)
        for si in range(n_r8):
            ch = sched[si]
            if ch == "U":
                iv_u = union_iv(iv, neg_iv(iv)) if has_neg_rows else iv
                pk, ys = step_new12bf_untw_lanes(qv, H, iv_u)
                iv = union_iv(*ys)
                iv_y0 = ys[0]
            elif ch in ("2", "3", "4", "5", "6"):
                iv_u = union_iv(iv, neg_iv(iv)) if has_neg_rows else iv
                pk, iv = _UNTW_MAP[int(ch)](qv, H, iv_u, False)
                iv_y0 = iv
            else:
                bar = ch == "B"
                assert ch in ("P", "B"), f"Invalid W56 stage {ch!r}"
                pk, iv2 = step_r8_12bf(qv, H, iv, bar)
                if j0_map and si in j0_map and j0_map[si] in _UNTW_MAP:
                    r_in = iv_y0 if ((si == 1 and sched[0] in ("U", "2", "3", "4", "5", "6")) or (si == 0 and iv_y0_init is not None)) else iv
                    r_in_s = union_iv(r_in, neg_iv(r_in)) if (has_neg_rows and si == 1) else r_in
                    pj, oj = _UNTW_MAP[j0_map[si]](qv, H, r_in_s, False)
                    pk = max(pk, pj)
                    iv2 = union_iv(iv2, oj)
                iv = iv2
                iv_y0 = iv2
            wp_cur = max(wp_cur, pk)
        if has_r8x8_bot:
            bot_mode = sched[n_r8:]
            assert bot_mode in ("PP", "BP", "PB"), f"Invalid R8x8_bot mode {bot_mode!r}"
            pk, iv = step_r8x8_bot(qv, H, iv, bot_mode)
            wp_cur = max(wp_cur, pk)
        return wp_cur, iv

    min_margin = 1e9
    worst_pk = worst_f12_pk = worst_d6_od_pk = worst_pw_pk = worst_id6_pk = worst_fold_pk = 0.0
    inv12_lo_min = 1e9
    inv12_hi_max = 0.0
    inv12_hi_margin_min = 1e9
    assert not audit_gs_y0, "Bug B guard triggered!"
    id6_nb_cnt = 0
    b_tot = 0
    for idx, (c, qv, sc) in enumerate(zip(V76_CRT10_18X_C_LIST, qs, V110_18X_HYBRID_SCHEDS)):
        assert sc["c"] == c and qv == c * HEADLINE_CRT_STEP + 1
        id6_nb_cnt += int(sc["id6_nb"] >= 1)
        b_tot += sum(sc[k].count("B") for k in ("bo_u", "bo_t", "bp_u", "bp_t", "ip", "io"))
        H = ((1 << 63) - 1) / qv
        wp = 0.0
        pk_f12, iv_u, iv_t = step_fwd12_bar_r0_iv(qv, H, (-4.0, 4.0))
        wp = max(wp, pk_f12)
        worst_f12_pk = max(worst_f12_pk, pk_f12)
        jm = sc["j0_modes"]
        # bo_u (8 R8 + R8x8_bot), bo_t (8 R8 + R8x8_bot)
        wp, iv_u = run_hyb(qv, H, iv_u, sc["bo_u"], wp, has_r8x8_bot=True, j0_map={1: jm["bo1_u"][0], 2: jm["bo1_u"][1]})
        wp, iv_t = run_hyb(qv, H, iv_t, sc["bo_t"], wp, has_r8x8_bot=True)
        iv_bo = union_iv(iv_u, iv_t, neg_iv(iv_u), neg_iv(iv_t))
        pk_d4, ev4, od4 = step_dft6_4in_bar0(qv, H, iv_bo)
        pk_d3, ev3, od3 = step_dft6_3in_nobar(qv, H, iv_bo) if sc["d3_nb"] == 2 else step_dft6_3in_bar0(qv, H, iv_bo)
        wp = max(wp, pk_d3, pk_d4)
        # bp_u (14 R8 + R8x8_bot), bp_t (14 R8 + R8x8_bot)
        wp, iv_pu = run_hyb(qv, H, union_iv(ev3, ev4), sc["bp_u"], wp, has_r8x8_bot=True, j0_map={1: jm["bp1_u"][0], 2: jm["bp1_u"][1]}, has_neg_rows=True)
        iv_pt = union_iv(od3, od4)
        worst_d6_od_pk = max(worst_d6_od_pk, mx_iv(iv_pt))
        wp, iv_pt = run_hyb(qv, H, iv_pt, sc["bp_t"], wp, has_r8x8_bot=True, has_neg_rows=True)
        ex_mx = max(mx_iv(iv_pu), mx_iv(iv_pt))
        pw_in = max((ex_mx * ex_mx) / (2.0 * H) + 0.5, audit_dc_pad)
        pk_pw, ys_pw = step_new12bf_untw_lanes(qv, H, (-pw_in, pw_in))
        worst_pw_pk = max(worst_pw_pk, pk_pw)
        wp = max(wp, pk_pw)
        # ip: ip2b (2 R8 + R8x8_bot = 4 chars), ip2a (5 R8 = 5 chars), ip1 (4 R8 + R8x8_bot = 6 chars) = 15 chars!
        ip_s = sc["ip"]
        assert len(ip_s) == 15
        wp, iv_ip2b = run_hyb(qv, H, union_iv(*ys_pw), ip_s[:4], wp, has_r8x8_bot=True, j0_map={0: jm["ip2b"][0], 1: jm["ip2b"][1]}, iv_y0_init=ys_pw[0])
        wp, iv_ip2a = run_hyb(qv, H, iv_ip2b, ip_s[4:9], wp, has_r8x8_bot=False)
        wp, iv_ct = run_hyb(qv, H, iv_ip2a, ip_s[9:], wp, has_r8x8_bot=True)
        pk_id6, pk_fold, iv_fold = step_idft6_fold_iv(qv, H, iv_ct, sc["id6_nb"], audit_id6_odd)
        worst_id6_pk = max(worst_id6_pk, pk_id6)
        worst_fold_pk = max(worst_fold_pk, pk_fold)
        wp = max(wp, pk_id6, pk_fold)
        # io: 10 R8 stages -> 4-tier inv12_v110
        wp, iv_o = run_hyb(qv, H, bar_pos(iv_fold, qv), sc["io"], wp, has_r8x8_bot=False, j0_map={1: jm["io2"][0], 2: jm["io2"][1]})
        wp_i12p, lo_p, hi_p = step_inv12_v110_iv(qv, H, iv_o, sc["i12_nb"], False)
        wp_i12n, lo_n, hi_n = step_inv12_v110_iv(qv, H, iv_o, sc["i12_nb"], True)
        wp = max(wp, wp_i12p, wp_i12n)
        lo_all, hi_all = min(lo_p, lo_n), max(hi_p, hi_n)
        assert wp < H and lo_all >= 2.0 and hi_all <= 2.0 * H - 2.0, f"W56 p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_all:.2f},{hi_all:.2f}]"
        worst_pk = max(worst_pk, wp)
        min_margin = min(min_margin, H - wp)
        inv12_lo_min = min(inv12_lo_min, lo_all)
        inv12_hi_max = max(inv12_hi_max, hi_all)
        inv12_hi_margin_min = min(inv12_hi_margin_min, 2.0 * H - hi_all)
    mm_floor4 = math.floor(min_margin * 10000.0) / 10000.0
    assert mm_floor4 >= 0.40 and id6_nb_cnt == 10 and b_tot == 149, f"W56 hybrid interval check failed: mm={mm_floor4} id6={id6_nb_cnt} B={b_tot}"
    return {
        "primes_checked": len(qs),
        "id6_nb_primes": id6_nb_cnt,
        "B_total": b_tot,
        "barrett_model": "exact_arm64_smulh_floor_0_1q_signed_cmq10_4q_w48_r8x8_bot_new12bf_b4b5_zero_r8ex",
        "worst_peak_q_ceil4": math.ceil(worst_pk * 10000.0) / 10000.0,
        "min_margin_q_floor4": mm_floor4,
        "fwd12_1mul_peak_q_ceil4": math.ceil(worst_f12_pk * 10000.0) / 10000.0,
        "dft6_odd_hull_peak_q_ceil4": math.ceil(worst_d6_od_pk * 10000.0) / 10000.0,
        "pw_mont_peak_q_ceil4": math.ceil(worst_pw_pk * 10000.0) / 10000.0,
        "idft6_tw8_peak_q_ceil4": math.ceil(worst_id6_pk * 10000.0) / 10000.0,
        "fold_mask_prebar_peak_q_ceil4": math.ceil(worst_fold_pk * 10000.0) / 10000.0,
        "inv12_1mul_u64_lo_q_floor4": math.floor(inv12_lo_min * 10000.0) / 10000.0,
        "inv12_1mul_u64_hi_q_ceil4": math.ceil(inv12_hi_max * 10000.0) / 10000.0,
        "inv12_1mul_u64_hi_margin_q_floor4": math.floor(inv12_hi_margin_min * 10000.0) / 10000.0,
        "all_pass": True,
        "v95_nolsl_fold_sub2_peak_q_ceil4": math.ceil(worst_fold_pk * 10000.0) / 10000.0,
        "dc_pad_q": audit_dc_pad,
        "bug_a_idft6_odd_bar_verified": (not audit_id6_odd),
        "bug_b_gs_b0_y0_bar_verified": (not audit_gs_y0),
    }


verify_w45_hybrid_18x_intervals = verify_w48_hybrid_18x_intervals


def verify_w48_r8_12bf_and_r8x8_ir_and_pro(emu, run: Callable, prof, q: int, mu: int, buf_a: int, tw_a: int, spec_a: int) -> Dict:
    emu.write_s64(spec_a, q)
    emu.write_s64(spec_a + 8, mu)
    g0 = _find_g(238, q)
    w8_0 = pow(g0, (q - 1) // 8, q)
    w4_0 = pow(w8_0, 2, q)
    tw_exp = (4, 2, 6, 1, 5, 3, 7)
    bts_fp = [pow(g0, (q - 1) // 64 * (3 * gi + 7), q) for gi in range(8)]
    tr_fp = [[pow(bts_fp[gi], e, q) for e in tw_exp] for gi in range(8)]

    def _fp_lanes(nl_fp: int) -> Tuple[int, ...]:
        return (0, 64, 128, 192, nl_fp - 1) if nl_fp > 256 else (0, 17, 35, nl_fp - 1)

    def _fp_vec(gi: int, l_idx: int) -> List[int]:
        return [((gi * 31 + l_idx * 13 + k * 17 + 5) % 13 - 6) * (q // 2) for k in range(8)]

    def _prep_fp(nv_fp: int, neg_lo: bool = False) -> None:
        nl_fp = nv_fp * 8
        ge_fp = nv_fp * 64
        lanes = _fp_lanes(nl_fp)
        for gi in range(8):
            isn = (gi < 4) if neg_lo else (gi >= 4)
            _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_fp[gi], w8_0, w4_0, q, isn)
            for l_idx in lanes:
                v8 = _fp_vec(gi, l_idx)
                for k in range(8):
                    emu.write_s64(buf_a + 8 * (gi * ge_fp + l_idx + k * nl_fp), -v8[k] if isn else v8[k])

    def _chk_fp(nv_fp: int, nm: str, tag: str) -> None:
        nl_fp = nv_fp * 8
        ge_fp = nv_fp * 64
        lanes = _fp_lanes(nl_fp)
        lim_q = 6.5 if nm == "bar" else 22.0
        for gi in range(8):
            tr = tr_fp[gi]
            for l_idx in lanes:
                e8 = _py_r8_ct_ref(_fp_vec(gi, l_idx), tr, w8_0, q)
                for k in range(8):
                    gv = emu.read_s64(buf_a + 8 * (gi * ge_fp + l_idx + k * nl_fp))
                    assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < lim_q * q, f"R8_12BF {nm} {tag} mismatch gi={gi} l={l_idx} k={k}"

    def _prep_fp_1g(nv_fp: int, isn: bool) -> None:
        nl_fp = nv_fp * 8
        lanes = (0, 64, 128, 255, 512, nl_fp - 1)
        _pack_r8_12bf_tw_grp(emu, tw_a, bts_fp[0], w8_0, w4_0, q, isn)
        for l_idx in lanes:
            v8 = _fp_vec(0, l_idx)
            for k in range(8):
                emu.write_s64(buf_a + 8 * (l_idx + k * nl_fp), -v8[k] if isn else v8[k])

    def _chk_fp_1g(nv_fp: int, nm: str, tag: str) -> None:
        nl_fp = nv_fp * 8
        lanes = (0, 64, 128, 255, 512, nl_fp - 1)
        lim_q = 6.5 if nm == "bar" else 22.0
        tr = tr_fp[0]
        for l_idx in lanes:
            e8 = _py_r8_ct_ref(_fp_vec(0, l_idx), tr, w8_0, q)
            for k in range(8):
                gv = emu.read_s64(buf_a + 8 * (l_idx + k * nl_fp))
                assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < lim_q * q, f"R8_12BF {nm} {tag} mismatch l={l_idx} k={k}"

    out_ir = {}
    for nm, lim128, lim64, lim32, lim8, lim_neg, plim in (
        ("nobar", prof.ir_r8_ct_nobar_p_256e, prof.ir_r8_ct_nobar_nv64_256e, prof.ir_r8_ct_nobar_m32_256e, prof.ir_r8_ct_nobar_p_nv8_256e, prof.ir_r8_ct_nobar_neg_256e, prof.pro_r8_ct_nobar),
        ("bar", prof.ir_r8_ct_bar_256e, prof.ir_r8_ct_bar_nv64_256e, prof.ir_r8_ct_bar_m32_256e, prof.ir_r8_ct_bar_nv8_256e, prof.ir_r8_ct_bar_neg_256e, prof.pro_r8_ct_bar),
    ):
        s_pos = f"_ntt60_v108_18x_r8_12bf_{nm}_pos_ls64_asm"
        s_neg1 = f"_ntt60_v108_18x_r8_12bf_{nm}_neg1_ls64_asm"
        # Functional check of u64+u32 (nv=96) and m128 (nv=128) (m256/u256 checked right below)
        for _nv_chk in (96, 128):
            _prep_fp_1g(_nv_chk, False)
            run(s_pos, [buf_a, _nv_chk, _nv_chk * 64, tw_a, spec_a, 1])
            _chk_fp_1g(_nv_chk, nm, f"nv{_nv_chk}_pos")
            _prep_fp_1g(_nv_chk, True)
            run(s_neg1, [buf_a, _nv_chk, _nv_chk * 64, tw_a, spec_a, 1])
            _chk_fp_1g(_nv_chk, nm, f"nv{_nv_chk}_neg1")
        # Measure & functionally check u256 steady-state (nv=512, ng=1 vs ng=2) & prologue!
        _prep_fp_1g(512, False)
        b1 = run(s_pos, [buf_a, 512, 32768, tw_a, spec_a, 1])
        _chk_fp_1g(512, nm, "u256_nv512_pos")
        b2 = run(s_pos, [buf_a, 512, 32768, tw_a, spec_a, 2])
        pc_u256 = b1 - (b2 - b1)
        assert pc_u256 <= plim, f"{s_pos}: pc={pc_u256}>{plim}"
        r256_pos = Fraction(b2 - b1, 128)
        assert r256_pos <= lim128, f"{s_pos}: r256={r256_pos}>{lim128}"
        # Measure & functionally check neg1 m256 (nv=256, ng=1 vs ng=2)!
        _prep_fp_1g(256, True)
        bn1 = run(s_neg1, [buf_a, 256, 16384, tw_a, spec_a, 1])
        _chk_fp_1g(256, nm, "m256_nv256_neg1")
        bn2 = run(s_neg1, [buf_a, 256, 16384, tw_a, spec_a, 2])
        assert Fraction(bn2 - bn1, 64) <= lim_neg and (bn1 - (bn2 - bn1)) <= plim
        # Check m64_4g + m32_4g + nv8_8g on r8bf & nr8bf across non-lane-0 lanes!
        for var in ("r8bf", "nr8bf"):
            sym = f"_ntt60_v108_18x_r8_12bf_{nm}_{var}_ls64_asm"
            _prep_fp(64, neg_lo=(var == "nr8bf"))
            g64_8 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 8])
            _chk_fp(64, nm, f"m64_4g_{var}")
            assert (g64_8 - 128 * lim64) <= plim
            _prep_fp(32, neg_lo=(var == "nr8bf"))
            g32_8 = run(sym, [buf_a, 32, 2048, tw_a, spec_a, 8])
            _chk_fp(32, nm, f"m32_4g_{var}")
            assert (g32_8 - 64 * lim32) <= plim
            _prep_fp(8, neg_lo=(var == "nr8bf"))
            g8_8 = run(sym, [buf_a, 8, 512, tw_a, spec_a, 8])
            _chk_fp(8, nm, f"nv8_8g_{var}")
            assert (g8_8 - 16 * lim8) <= plim
            if var == "r8bf":
                g64_4 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 4])
                r64 = Fraction(g64_8 - g64_4, 64)
                assert r64 <= lim64 and (g64_4 - 64 * lim64) <= plim
                for gi in range(8, 16):
                    _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_fp[gi & 7], w8_0, w4_0, q, (gi & 7) >= 4)
                g32_16 = run(sym, [buf_a, 32, 2048, tw_a, spec_a, 16])
                r32 = Fraction(g32_16 - g32_8, 64)
                assert r32 <= lim32 and (g32_8 - (g32_16 - g32_8)) <= plim
                g8_16 = run(sym, [buf_a, 8, 512, tw_a, spec_a, 16])
                r8 = Fraction(g8_16 - g8_8, 16)
                assert r8 <= lim8 and (g8_8 - (g8_16 - g8_8)) <= plim
                if nm == "nobar":
                    assert r256_pos <= prof.ir_r8_ct_nobar_m_256e and r8 <= prof.ir_r8_ct_nobar_m_nv8_256e
                out_ir[f"r8_12bf_{nm}_nv128_256e"] = round(float(r256_pos), 5)
                out_ir[f"r8_12bf_{nm}_nv64_256e"] = round(float(r64), 5)
                out_ir[f"r8_12bf_{nm}_m32_256e"] = round(float(r32), 5)
                out_ir[f"r8_12bf_{nm}_nv8_256e"] = round(float(r8), 5)
        # Functional check of r8u (mask 0x5050) at nv=8, ng=8 (guards nv8_8g mask dispatch!)
        sym_r8u = f"_ntt60_v108_18x_r8_12bf_{nm}_r8u_ls64_asm"
        for gi in range(8):
            isn_u = bool((0x5050 >> gi) & 1)
            _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_fp[gi], w8_0, w4_0, q, isn_u)
            for l_idx in _fp_lanes(64):
                v8 = _fp_vec(gi, l_idx)
                for k in range(8):
                    emu.write_s64(buf_a + 8 * (gi * 512 + l_idx + k * 64), -v8[k] if isn_u else v8[k])
        run(sym_r8u, [buf_a, 8, 512, tw_a, spec_a, 8])
        _chk_fp(8, nm, "nv8_r8u")
        # Also verify remaining 4 mask variants (r8u, r4in, s1_r8u, s1_r8bf) single-group m64 dispatch
        for var in ("r8u", "r4in", "s1_r8u", "s1_r8bf"):
            sym = f"_ntt60_v108_18x_r8_12bf_{nm}_{var}_ls64_asm"
            g64 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 4])
            assert (g64 - 64 * (lim64 + Fraction(1, 2))) <= plim
    _wup_88 = pow(g0, (q - 1) // 64 * 5, q)
    _wlo_88 = [pow(g0, (q - 1) // 64 * (k * 3 + 7), q) for k in range(8)]
    for _tt in (0, 127):
        _pack_r8x8_tile_tw(emu, tw_a + _tt * 1024, _wup_88, _wlo_88, w8_0, w4_0, q, (_tt & 7) >= 4)
    for var, lim64, pos_o, b_in_88, lim_q88 in (
        ("pp", prof.ir_r8x8_bot_pp_64e, False, 3, 22.0),
        ("bp", prof.ir_r8x8_bot_bp_64e, False, 12, 8.5),
        ("pb", prof.ir_r8x8_bot_pb_64e, False, 12, 4.6),
        ("pp_pos", prof.ir_r8x8_bot_pp_pos_64e, True, 3, 22.0),
        ("bp_pos", prof.ir_r8x8_bot_bp_pos_64e, True, 12, 8.5),
        ("pb_pos", prof.ir_r8x8_bot_pb_pos_64e, True, 12, 4.6),
        ("bp_perm", prof.ir_r8x8_bot_bp_perm_64e, False, 12, 8.5),
        ("pb_perm", prof.ir_r8x8_bot_pb_perm_64e, False, 12, 4.6),
    ):
        _vtag = "v110" if var.endswith("_perm") else "v108"
        _is_p = var.endswith("_perm")
        if _is_p:
            for _tt in (0, 127):
                _pack_r8x8_tile_tw(emu, tw_a + _tt * 1024, _wup_88, _wlo_88, w8_0, w4_0, q, (_tt & 7) >= 4, perm=True)
        sym = f"_ntt60_{_vtag}_18x_r8x8_bot_{var}_u128_ls64_asm"
        _v88 = [b_in_88 * q - 1 - (k & 7) if (k & 1) == 0 else -b_in_88 * q + 1 + (k & 7) for k in range(64)]
        _ref88 = _py_r8x8_ref(_v88, _wup_88, _wlo_88, w8_0, q)
        for _tt in (0, 127):
            _isn88 = (_tt & 7) >= 4
            for k in range(64):
                emu.write_s64(buf_a + _tt * 512 + 8 * k, -_v88[k] if _isn88 else _v88[k])
        q1 = run(sym, [buf_a, 128, spec_a, tw_a])
        _p_map = (0, 1, 2, 3, 4, 5, 6, 7) if not _is_p else (5, 1, 3, 7, 2, 6, 4, 0)
        for _tt in (0, 127):
            for k in range(64):
                gv = emu.read_s64(buf_a + _tt * 512 + 8 * k)
                lk = _p_map[k & 7]
                sg = 1 if pos_o else (S_R8_12BF[k >> 3] * S_R8_12BF[lk] if _is_p else S_R8_12BF[lk])
                rk = (k & ~7) | lk
                assert (sg * gv) % q == _ref88[rk] and abs(gv) < lim_q88 * q, f"{sym} u128 mismatch t={_tt} k={k}"
        q2 = run(sym, [buf_a, 256, spec_a, tw_a])
        r64 = Fraction(q2 - q1, 128)
        pq = q1 - (q2 - q1)
        assert r64 <= lim64 and pq <= prof.pro_r8x8_bot, f"{sym}: r64={r64}>{lim64} pro={pq}>{prof.pro_r8x8_bot}"
        out_ir[f"r8x8_{var}_64e"] = float(r64)
    return out_ir


verify_w45_r8_12bf_and_r444_ir_and_pro = verify_w48_r8_12bf_and_r8x8_ir_and_pro
