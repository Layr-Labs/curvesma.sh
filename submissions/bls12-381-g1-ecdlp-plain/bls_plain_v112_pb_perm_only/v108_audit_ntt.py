"""18x W52 NEW12BF + R8_12BF + R8x8_bot + Seam B NTT/DFT live emulator & smulh-floor prover for bls-v108-w52 (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import random, struct
from typing import Dict, List, Tuple
from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF, V80_PROF
from ledger_prob import HEADLINE_CRT_STEP, V76_CRT10_18X_C_LIST
from v108_audit_fuse import (
    FWD12_SIGNS, S_R8_12BF,
    _center_mod as center_mod, _exact_round_div as exact_round_div,
    _find_g, _pack_inv12_r4fuse_tw, _pack_new12bf_spec, _pack_r8x8_tile_tw,
    _pack_r8_12bf_tw_grp, _py_r8_ct_ref, _py_r8_gs_ref, _py_r8x8_ref, _shoup_pair,
    add_iv, bar_pos, mul2_iv, mx_iv, neg_iv, shoup_iv, sub_iv, union_iv,
    verify_v108_fused_corners,
)
from v108_audit_leaf import _verify_ct_inv_3d_and_tab3_moment
from v108_audit_seams import (
    _verify_live_zero_f2_seams,
    verify_w48_hybrid_18x_intervals,
    verify_w48_r8_12bf_and_r8x8_ir_and_pro,
)

_AUDIT_IDFT6_ODD_UNREDUCED = False
_AUDIT_GS_Y0_NOBAR_B0 = False
_AUDIT_DC_PAD_Q = 0.5


def step_dft6_3in_bar0(qv, H, a_iv):
    """W56 dft6_pruned_3in_bar0 (p0..p3): bars y0 only (drops y2/y4 bars -> -96 Ir/144e)."""
    s02, d02 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
    t2 = shoup_iv(a_iv, H, False)
    e2, e1 = sub_iv(d02, t2), add_iv(a_iv, t2)
    y0_raw = add_iv(s02, a_iv)
    y0 = bar_pos(y0_raw, qv)
    y1 = sub_iv(y0, mul2_iv(a_iv))
    neg_a1 = neg_iv(a_iv)
    t1 = shoup_iv(a_iv, H, False)
    o1 = sub_iv(neg_a1, t1)
    y4, y5 = add_iv(e1, o1), sub_iv(e1, o1)
    y2, y3 = add_iv(e2, t1), sub_iv(e2, t1)
    tw_c2 = shoup_iv(d02, H, False)
    e1_c2 = sub_iv(tw_c2, a_iv)
    e2_tmp = add_iv(a_iv, tw_c2)
    e2_c2 = neg_iv(e2_tmp)
    y2_c2 = add_iv(e1_c2, a_iv)
    y3_c2 = sub_iv(y2_c2, mul2_iv(a_iv))
    y4_c2 = add_iv(e2_c2, a_iv)
    y5_c2 = sub_iv(y4_c2, mul2_iv(a_iv))
    pk = mx_iv(
        a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, y0_raw, y0, y1, neg_a1, t1, mul2_iv(t1),
        o1, mul2_iv(o1), y4, y5, y2, y3, tw_c2, e1_c2, e2_tmp, e2_c2,
        y2_c2, y3_c2, y4_c2, y5_c2,
    )
    return pk, union_iv(y0, y2, y4, y2_c2, y4_c2), union_iv(y1, y3, y5, y3_c2, y5_c2)


def step_dft6_3in_nobar(qv, H, a_iv):
    """W56 dft6_pruned_3in_nobar (p4..p9): 0 Barretts (-144.015625 Ir/144e)."""
    s02, d02 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
    t2 = shoup_iv(a_iv, H, False)
    e2, e1 = sub_iv(d02, t2), add_iv(a_iv, t2)
    y0 = add_iv(s02, a_iv)
    y1 = sub_iv(y0, mul2_iv(a_iv))
    neg_a1 = neg_iv(a_iv)
    t1 = shoup_iv(a_iv, H, False)
    o1 = sub_iv(neg_a1, t1)
    y4, y5 = add_iv(e1, o1), sub_iv(e1, o1)
    y2, y3 = add_iv(e2, t1), sub_iv(e2, t1)
    tw_c2 = shoup_iv(d02, H, False)
    e1_c2 = sub_iv(tw_c2, a_iv)
    e2_tmp = add_iv(a_iv, tw_c2)
    e2_c2 = neg_iv(e2_tmp)
    y2_c2 = add_iv(e1_c2, a_iv)
    y3_c2 = sub_iv(y2_c2, mul2_iv(a_iv))
    y4_c2 = add_iv(e2_c2, a_iv)
    y5_c2 = sub_iv(y4_c2, mul2_iv(a_iv))
    pk = mx_iv(
        a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, y0, y1, neg_a1, t1, mul2_iv(t1),
        o1, mul2_iv(o1), y4, y5, y2, y3, tw_c2, e1_c2, e2_tmp, e2_c2,
        y2_c2, y3_c2, y4_c2, y5_c2,
    )
    return pk, union_iv(y0, y2, y4, y2_c2, y4_c2), union_iv(y1, y3, y5, y3_c2, y5_c2)


def step_dft6_4in_bar0(qv, H, a_iv):
    s02, d02 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
    t2 = shoup_iv(a_iv, H, False)
    e2, e1 = sub_iv(d02, t2), add_iv(a_iv, t2)
    s13, d31 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
    t1 = shoup_iv(a_iv, H, False)
    o1 = sub_iv(d31, t1)
    u4, u5 = add_iv(e1, o1), sub_iv(e1, o1)
    y4, y5 = shoup_iv(u4, H, False), shoup_iv(u5, H, False)
    o2 = add_iv(a_iv, t1)
    u2, u3 = add_iv(e2, o2), sub_iv(e2, o2)
    y2, y3 = shoup_iv(u2, H, False), shoup_iv(u3, H, False)
    u0, y1 = add_iv(s02, s13), sub_iv(s02, s13)
    y0 = bar_pos(u0, qv)
    pk = mx_iv(a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, s13, d31, t1, o1, u4, u5, y4, y5, o2, u2, u3, y2, y3, u0, y1, y0)
    return pk, union_iv(y0, y2, y4), union_iv(y1, y3, y5)


def verify_v108_ntt_suite(emu: ScalarArm64Emu, syms: Dict[str, Tuple], qs: List[int], quick: bool = True) -> Dict:
    prof = PRIMARY_PROF
    v80p = V80_PROF
    rng = random.Random(20269445)

    def run(sym: str, args: List[int], sp_mod: int = 48) -> int:
        ins, lbl = syms[sym]
        init_sp = (len(emu.mem) - 4096) + sp_mod
        emu.sp = init_sp
        ir = emu.run(ins, lbl, sym, args)
        assert emu.sp == init_sp, f"SP mismatch after {sym}"
        return ir

    spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x140000, 0x200000
    max_ct_bar_q = max_ct_nb_p_q = max_ub4_q = max_ub5_q = 0.0
    ir_r8_ct_bar = ir_r8_ct_nb_p = ir_r8_ct_bar_nv8 = ir_r8_ct_nb_p_nv8 = 0.0
    ir_ct_untw = ir_ub4 = ir_ub5 = ir_ub4n = ir_ub5n = 0.0
    ir_pw_ct = ir_idft6 = ir_idft6_nb = ir_fold_sub2 = ir_d6_3 = ir_d6_4 = ir_fwd12 = ir_inv12 = ir_inv12_n = 0.0
    ir_fold_surv = id6_max_q = 0.0
    i12_min_q = 1e9
    i12_max_q = 0.0
    ctinv_cert = seam_cert = w45_r8_r444_ir = None

    for p_idx, (c, q) in enumerate(zip(V76_CRT10_18X_C_LIST, qs)):
        mu = exact_round_div(1 << 64, q)
        g = _find_g(c, q)
        w8 = pow(g, (q - 1) // 8, q)
        w8i = pow(w8, -1, q)
        inv2 = (q + 1) // 2
        w4 = pow(w8, 2, q)
        w4i = pow(w8i, 2, q)
        w6 = pow(g, (q - 1) // 6, q)
        w6p = [pow(w6, k, q) for k in range(6)]
        w6i = pow(w6, -1, q)
        w6ip = [pow(w6i, k, q) for k in range(6)]
        w3p = pow(g, (q - 1) // 3, q)
        w3i_p = pow(w3p, -1, q)
        w3ip = [pow(w3i_p, k, q) for k in range(3)]
        w4p = pow(g, (q - 1) // 4, q)
        w4i_p = pow(w4p, -1, q)
        w4ip = [pow(w4i_p, k, q) for k in range(4)]
        _tw_exp = [4, 2, 6, 1, 5, 3, 7]

        def _load_sp(sp):
            for i, sv in enumerate(sp):
                emu.write_s64(spec_a + 8 * i, sv)

        # 1. Live 10-prime R8_12BF v107 check (bar & nobar, r8bf & nr8bf)
        _load_sp([q, mu])
        in256 = [rng.randint(-3 * q, 3 * q) for _ in range(256)]
        bts_12 = [pow(g, (q - 1) // 64 * (gi + 1), q) for gi in range(8)]
        for sym_12, is_b12, is_nr in (
            ("_ntt60_v108_18x_r8_12bf_bar_r8bf_ls64_asm", True, False),
            ("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", False, False),
            ("_ntt60_v108_18x_r8_12bf_nobar_nr8bf_ls64_asm", False, True),
        ):
            _nv_t = 2 if (not quick or p_idx in (0, 9)) else 1
            _ge = _nv_t * 64
            _nb = _nv_t * 8
            for gi in range(8):
                isn = (gi < 4) if is_nr else (gi >= 4)
                _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_12[gi], w8, w4, q, isn)
                _sg = -1 if isn else 1
                for i in range(_ge):
                    emu.write_s64(buf_a + 8 * (gi * _ge + i), _sg * in256[(i + gi * 17) & 255])
            run(sym_12, [buf_a, _nv_t, _ge, tw_a, spec_a, 8], sp_mod=(p_idx % 4) * 16)
            mq = 0.0
            for gi in range(8):
                tr = [pow(bts_12[gi], e, q) for e in _tw_exp]
                for blk in range(_nb):
                    g8 = [emu.read_s64(buf_a + 8 * (gi * _ge + blk + _nb * l)) for l in range(8)]
                    e8 = _py_r8_ct_ref([in256[(blk + _nb * l + gi * 17) & 255] for l in range(8)], tr, w8, q)
                    for l, (gv, ev) in enumerate(zip(g8, e8)):
                        assert (S_R8_12BF[l] * gv) % q == ev
                        mq = max(mq, abs(gv) / q)
            if is_b12:
                max_ct_bar_q = max(max_ct_bar_q, mq)
            else:
                max_ct_nb_p_q = max(max_ct_nb_p_q, mq)

        # 2. Live 10-prime NEW12BF_B2 / B3 / B4 / B4S1 / B5 / B4_neg / B5_neg u128 functional + Ir/pro check
        in_ub = [rng.randint(-4 * q, 4 * q) for _ in range(512)]
        u64_in = [rng.randint(-4 * q, 4 * q) for _ in range(8192)] if p_idx == 0 else []
        u64_in_pb = struct.pack("<8192q", *u64_in) if p_idx == 0 else b""
        u64_in_nb = struct.pack("<8192q", *(-v for v in u64_in)) if p_idx == 0 else b""
        for sym_ub, lim_ub, b_kind, is_neg in (
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b2_u128_ls64_asm", prof.ir_r8_ct_untw_b2_256e, 2, False),
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b3_u128_ls64_asm", prof.ir_r8_ct_untw_b3_256e, 3, False),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b4_u128_ls64_asm", prof.ir_r8_ct_untw_b4_256e, 4, False),
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b4s1_u128_ls64_asm", prof.ir_r8_ct_untw_b4s1_256e, 6, False),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b5_u128_ls64_asm", prof.ir_r8_ct_untw_b5_256e, 5, False),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b4_neg_u128_ls64_asm", prof.ir_r8_ct_untw_b4_neg_256e, 4, True),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b5_neg_u128_ls64_asm", prof.ir_r8_ct_untw_b5_neg_256e, 5, True),
        ):
            _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=is_neg))
            struct.pack_into("<512q", emu.mem, buf_a, *((-v) if is_neg else v for v in in_ub))
            run(sym_ub, [buf_a, 4, 512, tw_a, spec_a, 1], sp_mod=(p_idx % 4) * 16)
            mq_u = 0.0
            for blk in range(32):
                got8 = [emu.read_s64(buf_a + 8 * (blk + 64 * l)) for l in range(8)]
                exp8 = _py_r8_ct_ref([in_ub[blk + 64 * l] for l in range(8)], [1] * 7, w8, q)
                for l, (g_v, e_v) in enumerate(zip(got8, exp8)):
                    assert (S_R8_12BF[l] * g_v) % q == e_v
                    mq_u = max(mq_u, abs(g_v) / q)
            if b_kind == 4:
                max_ub4_q = max(max_ub4_q, mq_u)
            elif b_kind == 5:
                max_ub5_q = max(max_ub5_q, mq_u)
            if p_idx == 0:
                emu.mem[buf_a : buf_a + 65536] = u64_in_nb if is_neg else u64_in_pb
                _u1 = run(sym_ub, [buf_a, 128, 8192, tw_a, spec_a, 1])
                _qlim_u = 16.0 if b_kind in (2, 3, 6) else 6.5
                for blk in (0, 63, 255, 511, 1023):
                    got8 = [emu.read_s64(buf_a + 8 * (blk + 1024 * l)) for l in range(8)]
                    exp8 = _py_r8_ct_ref([u64_in[blk + 1024 * l] for l in range(8)], [1] * 7, w8, q)
                    for l, (g_v, e_v) in enumerate(zip(got8, exp8)):
                        assert (S_R8_12BF[l] * g_v) % q == e_v and abs(g_v) < _qlim_u * q
                _u2 = run(sym_ub, [buf_a, 256, 16384, tw_a, spec_a, 1])
                _ru = Fraction(_u2 - _u1, 32)
                _pro_u = _u1 - (_u2 - _u1)
                assert _pro_u <= prof.pro_r8_ct_untw_bar and _ru <= lim_ub, f"{sym_ub}: pro={_pro_u} ru={_ru} > {lim_ub}"
                if b_kind == 4 and not is_neg:
                    ir_ub4 = float(_ru)
                elif b_kind == 5 and not is_neg:
                    ir_ub5 = float(_ru)
                elif b_kind == 4 and is_neg:
                    ir_ub4n = float(_ru)
                elif b_kind == 5 and is_neg:
                    ir_ub5n = float(_ru)

        # 3. Live 10-prime idft6 u32 (bar2 & nobar_x0) + ALL 5 edge modes (0, 2, 4, 5, 13) + fold_sub2
        s3_a, tw8_a = 0x7E000, 0x80000
        d3_id6 = (w3i_p - w3p) % q
        for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
            emu.write_s64(s3_a + 8 * i, sv)
        n_id6_v = 5
        w_id6_lanes = [pow(g, rng.randrange(1, q - 1), q) for _ in range(n_id6_v * 8)]
        for v_i in range(n_id6_v):
            for l in range(8):
                wl = w_id6_lanes[8 * v_i + l]
                wd3l = (wl * d3_id6) % q
                wc_w, sh_w = _shoup_pair(wl, q, False)
                wc_d, sh_d = _shoup_pair(wd3l, q, False)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
        in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
        tw8_m = tw8_a + 0x4000
        _bm = 0x300000
        _offm = 0x4000
        _rsm = 0x10000
        if p_idx == 0:
            _tw_blk = []
            for l in range(8):
                _tw_blk.extend(_shoup_pair(w_id6_lanes[l], q, False))
            for l in range(8):
                _tw_blk.extend(_shoup_pair((w_id6_lanes[l] * d3_id6) % q, q, False))
            _tw_raw = struct.pack("<32q", *_tw_blk) * 256
            emu.mem[tw8_m : tw8_m + len(_tw_raw)] = _tw_raw
            _u64_pre = [[rng.randint(-4 * q, 4 * q) for _ in range(128 * 8)] for _ in range(6)]
            _u64_pb = [struct.pack("<1024q", *_u64_pre[_sl]) for _sl in range(6)]
            _u64_o3b = [struct.pack("<1024q", *(S_R8_12BF[_l & 7] * _u64_pre[_sl][_l] for _l in range(1024))) for _sl in range(6)]
            _z8k = bytes(1032 * 8)

            def _id6_yv(_ix: int) -> List[int]:
                _Xn = [0] * 6
                _wl = w_id6_lanes[_ix & 7]
                for _sl, _kn in enumerate(in_perm):
                    _vs = _u64_pre[_sl][_ix] % q
                    _Xn[_kn] = (_vs * _wl) % q if (_kn & 1) else _vs
                _ye = [(2 * sum(_Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                return [(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)]
        for sym_id6, is_nb in (
            ("_ntt60_v110_idft6_nolsl_fold_bar2_u128_ls64_asm", False),
            ("_ntt60_v110_idft6_nolsl_fold_nobar_x0_u128_ls64_asm", True),
        ):
            b_lim = 4 if is_nb else 5
            id6_in = [[b_lim * q - 1 - slot if l == 0 else (-b_lim * q + 1 + slot if l == 1 else rng.randint(-b_lim * q, b_lim * q)) for l in range(n_id6_v * 8)] for slot in range(6)]
            row_str = n_id6_v * 64
            for lane in range(6):
                for l in range(n_id6_v * 8):
                    emu.write_s64(buf_a + lane * row_str + 8 * l, id6_in[lane][l])
            run(sym_id6, [buf_a, n_id6_v, row_str, s3_a, tw8_a, 0, 12], sp_mod=(p_idx % 4) * 16)
            for l in range(n_id6_v * 8):
                X_nat = [0] * 6
                for slot, k_nat in enumerate(in_perm):
                    v_s = id6_in[slot][l] % q
                    X_nat[k_nat] = (v_s * w_id6_lanes[l]) % q if (k_nat & 1) else v_s
                y_exp = [(2 * sum(X_nat[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                for slot, j_nat in enumerate(out_perm):
                    if j_nat == 3:
                        continue
                    gv = emu.read_s64(buf_a + slot * row_str + 8 * l)
                    assert (((2 * gv) % q == y_exp[j_nat]) if j_nat == 0 else ((-gv) % q == y_exp[j_nat]))
                    if not is_nb:
                        id6_max_q = max(id6_max_q, abs(gv) / q)
            if p_idx == 0:
                _bf = 0x280000
                _off_f = 128
                _rs_f = 0x1000
                _pre = [[rng.randint(-4 * q, 4 * q) for _ in range(7 * 8)] for _ in range(6)]
                for _sl in range(6):
                    for _l in range(7 * 8):
                        emu.write_s64(_bf + _sl * _rs_f + 8 * _l, _pre[_sl][_l])
                run(sym_id6, [_bf + _off_f, 5, _rs_f, s3_a, tw8_a, _off_f, 0], sp_mod=32 if is_nb else 16)
                _sim = [list(_r) for _r in _pre]
                for _vi in range(5):
                    for _l in range(8):
                        _ix = 16 + 8 * _vi + _l
                        _Xn = [0] * 6
                        for _sl, _kn in enumerate(in_perm):
                            _vs = _sim[_sl][_ix] % q
                            _Xn[_kn] = (_vs * w_id6_lanes[8 * _vi + _l]) % q if (_kn & 1) else _vs
                        _ye = [(2 * sum(_Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                        _yv = [(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)]
                        for _sl, _jw, _jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                            _sim[_sl][_ix] = _yv[_jw]
                            _sim[_sl][_ix - 16] = (_sim[_sl][_ix - 16] + _yv[_jf]) % q
                for _sl in (0, 2, 5):
                    for _l in range(7 * 8):
                        _gv = emu.read_s64(_bf + _sl * _rs_f + 8 * _l)
                        assert _gv % q == _sim[_sl][_l] % q
                        if _l < 5 * 8:
                            assert abs(_gv) < 1.25 * q
                _can = 0x13579BDF2468ACE0
                _ep = [[(_can if (_l < 8 or _l >= 88) else rng.randint(-4 * q, 4 * q)) for _l in range(96)] for _ in range(6)]
                _ev_yv = []
                for _l in range(40):
                    _Xn = [0] * 6
                    for _sl, _kn in enumerate(in_perm):
                        _vs = _ep[_sl][48 + _l] % q
                        _Xn[_kn] = (_vs * w_id6_lanes[_l]) % q if (_kn & 1) else _vs
                    _ye = [(2 * sum(_Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                    _ev_yv.append([(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)])
                for _md in (13, 5, 4, 2):
                    for _sp_m in (0, 16, 32, 48):
                        for _sl in range(6):
                            for _l in range(96):
                                emu.write_s64(_bf + _sl * _rs_f + 8 * _l, _ep[_sl][_l])
                        run(sym_id6, [_bf + 384, 5, _rs_f, s3_a, tw8_a, 320, _md], sp_mod=_sp_m)
                        for _sl in range(6):
                            for _l in (*range(8), *range(88, 96)):
                                assert emu.read_s64(_bf + _sl * _rs_f + 8 * _l) == _can
                        for _l in range(40):
                            _yv = _ev_yv[_l]
                            assert emu.read_s64(_bf + 5 * _rs_f + 8 * (48 + _l)) % q == _yv[1]
                            if _md & 8:
                                assert emu.read_s64(_bf + 4 * _rs_f + 8 * (48 + _l)) % q == _yv[4]
                                assert emu.read_s64(_bf + 3 * _rs_f + 8 * (48 + _l)) % q == _yv[5]
                            else:
                                _g5 = emu.read_s64(_bf + 5 * _rs_f + 8 * (8 + _l))
                                _g2 = emu.read_s64(_bf + 2 * _rs_f + 8 * (8 + _l))
                                assert _g5 % q == (_ep[5][8 + _l] + _yv[4]) % q and abs(_g5) < 1.25 * q
                                assert _g2 % q == (_ep[2][8 + _l] + _yv[5]) % q and abs(_g2) < 1.25 * q
                            if not (_md & 2):
                                assert emu.read_s64(_bf + 2 * _rs_f + 8 * (48 + _l)) % q == _yv[2]
                            if not (_md & 1):
                                assert emu.read_s64(_bf + 8 * (48 + _l)) % q == _yv[0]
                            if not (_md & 4):
                                _g0 = emu.read_s64(_bf + 8 * (8 + _l))
                                assert _g0 % q == (_ep[0][8 + _l] + _yv[3]) % q and abs(_g0) < 1.25 * q
                # Functional check of u128 loop (nv=128) across non-lane-0 lanes (non-overlapping fold_off=_offm)!
                for _sl in range(6):
                    emu.mem[_bm + _offm + _sl * _rsm : _bm + _offm + _sl * _rsm + 8192] = _u64_pb[_sl]
                    emu.mem[_bm + _sl * _rsm : _bm + _sl * _rsm + 8192] = _z8k[:8192]
                _m1 = run(sym_id6, [_bm + _offm, 128, _rsm, s3_a, tw8_m, _offm, 0])
                for _vi in (0, 63, 127):
                    for _l in (0, 7):
                        _ix = 8 * _vi + _l
                        _yv = _id6_yv(_ix)
                        for _sl, _jw, _jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                            assert emu.read_s64(_bm + _offm + _sl * _rsm + 8 * _ix) % q == _yv[_jw]
                            assert emu.read_s64(_bm + _sl * _rsm + 8 * _ix) % q == _yv[_jf]
                _m2 = run(sym_id6, [_bm + _offm, 256, _rsm, s3_a, tw8_m, _offm, 0])
                _ir_s4 = Fraction(_m2 - _m1, 64)
                _pro_s4 = _m1 - (_m2 - _m1)
                _lim_s4 = prof.ir_idft6_v95_nb_s4_96e if is_nb else prof.ir_idft6_v95_s4_96e
                assert _ir_s4 <= _lim_s4 and _pro_s4 <= prof.pro_idft6, f"{sym_id6}: s4={_ir_s4}>{_lim_s4} pro={_pro_s4}"
                # Verify off3_u128 steady-state s4 & all edge modes (s1/s2/s3/s5) at REAL off_b === 24 (mod 64) with exact outputs!
                sym_o3 = sym_id6.replace("_u128_", "_off3_u128_")
                _offm_o3 = _offm - 40  # === 24 (mod 64) -> off_e === 3 (mod 8)
                for _sl in range(6):
                    emu.mem[_bm + _offm + _sl * _rsm : _bm + _offm + _sl * _rsm + 8192] = _u64_o3b[_sl]
                    emu.mem[_bm + _sl * _rsm : _bm + _sl * _rsm + 8256] = _z8k
                _mo1 = run(sym_o3, [_bm + _offm, 128, _rsm, s3_a, tw8_m, _offm_o3, 0])
                for _vi in (0, 63, 127):
                    for _l in (0, 3, 7):
                        _ix = 8 * _vi + _l
                        _yv = _id6_yv(_ix)
                        for _sl, _jw, _jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                            assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + _sl * _rsm + 8 * _ix)) % q == _yv[_jw]
                            _gf = emu.read_s64(_bm + 40 + _sl * _rsm + 8 * _ix)
                            assert (S_R8_12BF[(5 + _ix) & 7] * _gf) % q == _yv[_jf] and abs(_gf) < 1.25 * q
                _mo2 = run(sym_o3, [_bm + _offm, 256, _rsm, s3_a, tw8_m, _offm_o3, 0])
                _ir_s4_o3 = Fraction(_mo2 - _mo1, 64)
                assert _ir_s4_o3 <= _lim_s4 and (_mo1 - (_mo2 - _mo1)) <= prof.pro_idft6, f"{sym_o3}: s4={_ir_s4_o3}>{_lim_s4}"
                _elims = (
                    ((13, prof.ir_idft6_v95_nb_s1_48e), (5, prof.ir_idft6_v95_nb_s2_48e), (4, prof.ir_idft6_v95_nb_s3_48e), (2, prof.ir_idft6_v95_nb_s5_48e))
                    if is_nb
                    else ((13, prof.ir_idft6_v95_s1_48e), (5, prof.ir_idft6_v95_s2_48e), (4, prof.ir_idft6_v95_s3_48e), (2, prof.ir_idft6_v95_s5_48e))
                )
                for _md, _lim in _elims:
                    for _sl in range(6):
                        emu.mem[_bm + _offm + _sl * _rsm : _bm + _offm + _sl * _rsm + 4096] = _u64_pb[_sl][:4096]
                        emu.mem[_bm + _sl * _rsm : _bm + _sl * _rsm + 4096] = _z8k[:4096]
                    _e1 = run(sym_id6, [_bm + _offm, 64, _rsm, s3_a, tw8_m, _offm, _md])
                    for _vi in (0, 63):
                        _ix = 8 * _vi + 7
                        _yv = _id6_yv(_ix)
                        assert emu.read_s64(_bm + _offm + 5 * _rsm + 8 * _ix) % q == _yv[1]
                    _e2 = run(sym_id6, [_bm + _offm, 128, _rsm, s3_a, tw8_m, _offm, _md])
                    _re = Fraction(_e2 - _e1, 64)
                    assert _re <= _lim and (_e1 - (_e2 - _e1)) <= prof.pro_idft6, f"{sym_id6} mode={_md}: {_re}>{_lim}"
                    for _sl in range(6):
                        emu.mem[_bm + _offm + _sl * _rsm : _bm + _offm + _sl * _rsm + 4096] = _u64_o3b[_sl][:4096]
                        emu.mem[_bm + _sl * _rsm : _bm + _sl * _rsm + 4160] = _z8k[:4160]
                    _eo1 = run(sym_o3, [_bm + _offm, 64, _rsm, s3_a, tw8_m, _offm_o3, _md])
                    for _vi in (0, 63):
                        for _l in (0, 3, 7):
                            _ix = 8 * _vi + _l
                            _yv = _id6_yv(_ix)
                            assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + 5 * _rsm + 8 * _ix)) % q == _yv[1]
                            if _md & 8:
                                assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + 4 * _rsm + 8 * _ix)) % q == _yv[4]
                                assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + 3 * _rsm + 8 * _ix)) % q == _yv[5]
                            else:
                                for _sl, _jf in ((5, 4), (2, 5)):
                                    _gf = emu.read_s64(_bm + 40 + _sl * _rsm + 8 * _ix)
                                    assert (S_R8_12BF[(5 + _ix) & 7] * _gf) % q == _yv[_jf] and abs(_gf) < 1.25 * q
                            if not (_md & 2):
                                assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + 2 * _rsm + 8 * _ix)) % q == _yv[2]
                            if not (_md & 1):
                                assert (S_R8_12BF[_l] * emu.read_s64(_bm + _offm + 8 * _ix)) % q == _yv[0]
                            if not (_md & 4):
                                _g0 = emu.read_s64(_bm + 40 + 8 * _ix)
                                assert (S_R8_12BF[(5 + _ix) & 7] * _g0) % q == _yv[3] and abs(_g0) < 1.25 * q
                    _eo2 = run(sym_o3, [_bm + _offm, 128, _rsm, s3_a, tw8_m, _offm_o3, _md])
                    _reo = Fraction(_eo2 - _eo1, 64)
                    assert _reo <= _lim and (_eo1 - (_eo2 - _eo1)) <= prof.pro_idft6, f"{sym_o3} mode={_md}: {_reo}>{_lim}"
                if is_nb:
                    ir_idft6_nb = float(_ir_s4_o3)
                else:
                    ir_idft6 = float(_ir_s4_o3)
                    _f1 = [rng.randint(-int(3.5 * q), int(3.5 * q)) for _ in range(136)]
                    _f2 = [rng.randint(-int(5.5 * q), int(5.5 * q)) for _ in range(136)]
                    for _l in range(136):
                        emu.write_s64(_bm + 8 * _l, _f1[_l])
                        emu.write_s64(_bm + 0x1000 + 8 * _l, _f2[_l])
                    emu.write_s64(_bm + 136 * 8, 0x123456789ABCDEF)
                    run("_ntt60_v108_fold_sub2_surv_u64_ls64_asm", [_bm, _bm + 0x1000, 17, s3_a], sp_mod=32)
                    assert emu.read_s64(_bm + 136 * 8) == 0x123456789ABCDEF
                    for _l in range(136):
                        _gv = emu.read_s64(_bm + 8 * _l)
                        assert _gv % q == (_f2[_l] - 2 * _f1[_l]) % q and abs(_gv) < 1.25 * q
                    _fsa = [rng.randint(-int(3.5 * q), int(3.5 * q)) for _ in range(520)]
                    _fsb = [rng.randint(-int(5.5 * q), int(5.5 * q)) for _ in range(520)]
                    struct.pack_into("<512q", emu.mem, _bm, *_fsa[:512])
                    struct.pack_into("<512q", emu.mem, _bm + 0x4000, *_fsb[:512])
                    _fs1 = run("_ntt60_v108_fold_sub2_surv_u64_ls64_asm", [_bm, _bm + 0x4000, 64, s3_a])
                    for _t in (0, 7, 255, 504, 511):
                        _gv = emu.read_s64(_bm + 8 * _t)
                        assert _gv % q == (_fsb[_t] - 2 * _fsa[_t]) % q and abs(_gv) < 1.25 * q
                    _fs2 = run("_ntt60_v108_fold_sub2_surv_u64_ls64_asm", [_bm, _bm + 0x4000, 128, s3_a])
                    ir_fold_sub2 = Fraction(_fs2 - _fs1, 64)
                    assert ir_fold_sub2 <= prof.ir_fold_sub2_8e and (_fs1 - (_fs2 - _fs1)) <= prof.pro_fold_sub2
                    struct.pack_into("<512q", emu.mem, _bm, *(S_R8_12BF[_k & 7] * _fsa[_k] for _k in range(512)))
                    struct.pack_into("<520q", emu.mem, _bm + 0x4000, *(S_R8_12BF[_k & 7] * _fsb[_k] for _k in range(520)))
                    _fso1 = run("_ntt60_v108_fold_sub2_surv_off3_u64_ls64_asm", [_bm, _bm + 0x4018, 64, s3_a])
                    for _t in (0, 3, 7, 255, 504, 511):
                        _gv = emu.read_s64(_bm + 8 * _t)
                        assert (S_R8_12BF[_t & 7] * _gv) % q == (_fsb[_t + 3] - 2 * _fsa[_t]) % q and abs(_gv) < 1.25 * q
                    _fso2 = run("_ntt60_v108_fold_sub2_surv_off3_u64_ls64_asm", [_bm, _bm + 0x4018, 128, s3_a])
                    assert Fraction(_fso2 - _fso1, 64) <= prof.ir_fold_sub2_8e and (_fso1 - (_fso2 - _fso1)) <= prof.pro_fold_sub2

        # 4. Live 10-prime inv12_r4fuse u64 (ALL 4 variants: +, -, s8, ns8!)
        # 4. Live 10-prime W56 inv12_v110 (all 4 tiers x 4 sign variants = 16 symbols!)
        tw12_a, s12_a = 0x7EA00, 0x7E800
        tw_b12 = pow(g, rng.randrange(1, q - 1), q)
        _pack_inv12_r4fuse_tw(emu, tw12_a, tw_b12, w4i_p, q)
        for i, sv in enumerate([q, mu, *_shoup_pair((-w4i_p) % q, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
            emu.write_s64(s12_a + 8 * i, sv)
        _H_p = ((1 << 63) - 1) / q
        _t_for_p = ("1bar10_", 4.5) if p_idx == 0 else (("", 14.5) if p_idx <= 3 else (("nobar_", 4.5) if p_idx <= 8 else ("1bar16_", 10.5)))
        _stag_p, _in_q_p = _t_for_p
        i12_in = [[int(_in_q_p * q) if l == 0 else (-int(_in_q_p * q) if l == 1 else rng.randint(-int(_in_q_p * q), int(_in_q_p * q))) for l in range(8)] for _ in range(12)]
        _i12_sg_map = (
            ("", (1, 1, 1, 1, 1, 1, 1, 1)),
            ("neg_", (-1, -1, -1, -1, -1, -1, -1, -1)),
            ("s8_", S_R8_12BF),
            ("ns8_", tuple(-s for s in S_R8_12BF)),
        )
        for _mid, lane_sg in _i12_sg_map:
            sym_i12 = f"_ntt60_v110_18x_inv12_r4fuse_{_stag_p}{_mid}crt10_aosoa8_640_u128_ls64_asm"
            for k in range(12):
                for l in range(8):
                    emu.write_s64(buf_a + 64 * k + 8 * l, lane_sg[l] * i12_in[k][l])
            run(sym_i12, [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=(p_idx % 4) * 16)
            for l in range(8):
                M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
                A4 = [[sum(M12[k3][k4] * w4ip[(c4 * k4) & 3] for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
                got12 = [emu.read_u64(out_a + 640 * k + 8 * l) for k in range(12)]
                for uv in got12:
                    i12_min_q = min(i12_min_q, uv / q)
                    i12_max_q = max(i12_max_q, uv / q)
                    assert 2.0 * q < uv < (2.0 * _H_p - 2.0) * q
                for c3 in range(3):
                    for c4 in range(4):
                        _gv = got12[(8 * c3 + 9 * c4) % 12]
                        _ev = (2 * sum(A4[k3][c4] * w3ip[(c3 * k3) % 3] for k3 in range(3))) % q
                        assert (((2 * _gv) % q == _ev) if c3 == 0 else ((-_gv) % q == _ev))
        if p_idx == 0:
            i12_u64_in = [[rng.randint(-4 * q, 4 * q) for _ in range(8)] for _ in range(64 * 12)]
            _tier_specs = (
                ("", prof.ir_inv12_crt10_96e, 16, q),
                ("1bar10_", prof.ir_inv12_1bar10_crt10_96e, 20, 0),
                ("1bar16_", prof.ir_inv12_1bar16_crt10_96e, 32, 0),
                ("nobar_", prof.ir_inv12_nobar_crt10_96e, 24, 0),
            )
            for _stag, _lim_i12, _zq, _ztol in _tier_specs:
                sym_i12_u = f"_ntt60_v110_18x_inv12_r4fuse_{_stag}crt10_aosoa8_640_u128_ls64_asm"
                struct.pack_into("<6144q", emu.mem, buf_a, *(row[l] for row in i12_u64_in for l in range(8)))
                _t1 = run(sym_i12_u, [buf_a, 128, s12_a, out_a, tw12_a])
                for v in (0, 31, 63):
                    for l in range(8):
                        M12 = [[(i12_u64_in[v * 12 + (4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
                        A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
                        got12 = [emu.read_u64(out_a + v * 7680 + 640 * k + 8 * l) for k in range(12)]
                        for c3 in range(3):
                            for c4 in range(4):
                                _gv = got12[(8 * c3 + 9 * c4) % 12]
                                _ev = (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
                                assert (((2 * _gv) % q == _ev) if c3 == 0 else ((-_gv) % q == _ev))
                _t2 = run(sym_i12_u, [buf_a, 256, s12_a, out_a, tw12_a])
                _ri12 = Fraction(_t2 - _t1, 128)
                assert _ri12 <= _lim_i12 and (_t1 - (_t2 - _t1)) <= prof.pro_inv12, f"{sym_i12_u}: {_ri12}>{_lim_i12} pro={_t1-(_t2-_t1)}"
                if _stag == "":
                    ir_inv12 = _ri12
                elif _stag == "nobar_":
                    ir_inv12_n = _ri12
                emu.mem[buf_a : buf_a + 768] = bytes(768)
                for _mid, _ in _i12_sg_map:
                    sym_z = f"_ntt60_v110_18x_inv12_r4fuse_{_stag}{_mid}crt10_aosoa8_640_u128_ls64_asm"
                    run(sym_z, [buf_a, 1, s12_a, out_a, tw12_a])
                    for k in range(12):
                        for l in range(8):
                            _zv = emu.read_u64(out_a + 640 * k + 8 * l)
                            assert _zv % q == 0 and abs(_zv - _zq * q) <= _ztol

        # 5. Live 10-prime W56 fwd12_bar_r0 u128 (-32 Ir/96e vs W54!)
        for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
            emu.write_s64(s12_a + 8 * i, sv)
        f12_in = [4 * q - 1 if (k & 7) == 0 else (-4 * q + 1 if (k & 7) == 1 else rng.randint(-4 * q, 4 * q)) for k in range(192)]
        for k, v in enumerate(f12_in):
            emu.write_s64(buf_a + 8 * k, v)
        run("_ntt60_v110_18x_fwd12_1mul_bar4_bar_r0_soa8_u128_ls64_asm", [buf_a, 1, s12_a], sp_mod=(p_idx % 4) * 16)
        for sl in (0, 4, 8):
            assert max(abs(emu.read_s64(buf_a + 64 * sl + 8 * l)) / q for l in range(8)) < 4.55
        for l in range(8):
            xe = [f12_in[8 * j + l] % q for j in range(6)]
            xo = [f12_in[8 * (6 + j) + l] % q for j in range(6)]
            for k6 in range(6):
                r_ev = pow((q - w3p) % q, k6, q)
                assert (FWD12_SIGNS[2 * k6] * emu.read_s64(buf_a + 64 * (2 * k6) + 8 * l)) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q
                r_od = (w3i_p * w4i_p * r_ev) % q
                assert (FWD12_SIGNS[2 * k6 + 1] * emu.read_s64(buf_a + 64 * (2 * k6 + 1) + 8 * l)) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q
        if p_idx == 0:
            f12_u64_in = [rng.randint(-4 * q, 4 * q) for _ in range(128 * 96)]
            struct.pack_into("<12288q", emu.mem, buf_a, *f12_u64_in)
            _f12_1 = run("_ntt60_v110_18x_fwd12_1mul_bar4_bar_r0_soa8_u128_ls64_asm", [buf_a, 128, s12_a])
            for ch in (0, 63, 127):
                base_c = buf_a + ch * 768
                for sl in (0, 4, 8):
                    assert max(abs(emu.read_s64(base_c + 64 * sl + 8 * l)) / q for l in range(8)) < 4.55
                for l in range(8):
                    xe = [f12_u64_in[ch * 96 + 8 * j + l] % q for j in range(6)]
                    xo = [f12_u64_in[ch * 96 + 8 * (6 + j) + l] % q for j in range(6)]
                    for k6 in range(6):
                        r_ev = pow((q - w3p) % q, k6, q)
                        assert (FWD12_SIGNS[2 * k6] * emu.read_s64(base_c + 64 * (2 * k6) + 8 * l)) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q
                        r_od = (w3i_p * w4i_p * r_ev) % q
                        assert (FWD12_SIGNS[2 * k6 + 1] * emu.read_s64(base_c + 64 * (2 * k6 + 1) + 8 * l)) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q
            _f12_2 = run("_ntt60_v110_18x_fwd12_1mul_bar4_bar_r0_soa8_u128_ls64_asm", [buf_a, 256, s12_a])
            ir_fwd12 = Fraction(_f12_2 - _f12_1, 128)
            assert ir_fwd12 <= prof.ir_fwd12_96e and (_f12_1 - (_f12_2 - _f12_1)) <= prof.pro_fwd12
            assert prof.bo1_t_stage0_neg_frac >= Fraction(sum(1 for _sl in range(12) if _sl not in (0, 4, 8) and FWD12_SIGNS[_sl] < 0), 9)
            assert prof.bp1_t_stage0_neg_frac >= Fraction(sum(1 for _sg in S_R8_12BF if _sg < 0), 8)
            assert prof.ip2a_ct_stage0_neg_frac >= Fraction(sum(1 for _sg in S_R8_12BF if _sg < 0), 8)

        # 6. Primes p0 (and p9 functional checks in full mode): NEW12BF_untw, NEW12BF_pw_mont, fold_mask_surv, dft6_3in/4in, R8_12BF+R8x8 Ir/pro, V80 checks!
        if p_idx == 0 or (not quick and p_idx == 9):
            _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=False))
            in_u4 = [rng.randint(-q, q) for _ in range(512)]
            in_u4_b = struct.pack("<512q", *in_u4)
            for _spm in (0, 16, 32, 48):
                emu.mem[buf_a : buf_a + 4096] = in_u4_b
                run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [buf_a, 5, 512, tw_a, spec_a, 1], sp_mod=_spm)
                for blk in range(40):
                    got8 = [emu.read_s64(buf_a + 8 * (blk + 64 * l)) for l in range(8)]
                    assert [(S_R8_12BF[l] * v) % q for l, v in enumerate(got8)] == _py_r8_ct_ref([in_u4[blk + 64 * l] for l in range(8)], [1] * 7, w8, q)
            if p_idx == 0:
                u64_nb_in = [rng.randint(-q, q) for _ in range(8192)]
                struct.pack_into("<8192q", emu.mem, buf_a, *u64_nb_in)
                _u4_1 = run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [buf_a, 128, 8192, tw_a, spec_a, 1])
                for blk in (0, 63, 255, 504, 1023):
                    got8 = [emu.read_s64(buf_a + 8 * (blk + 1024 * l)) for l in range(8)]
                    assert [(S_R8_12BF[l] * v) % q for l, v in enumerate(got8)] == _py_r8_ct_ref([u64_nb_in[blk + 1024 * l] for l in range(8)], [1] * 7, w8, q)
                _u4_2 = run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [buf_a, 256, 16384, tw_a, spec_a, 1])
                ir_ct_untw = Fraction(_u4_2 - _u4_1, 64)
                assert ir_ct_untw <= prof.ir_r8_ct_untw_128e and (_u4_1 - (_u4_2 - _u4_1)) <= prof.pro_r8_ct_untw

            # W56 NEW12BF_pw_mont_tr8_perm u256 (PERM=[5,1,3,7,2,6,4,0], 0 extra Ir)
            out_b = 0x240000
            _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
            q_inv_pos = pow(q, -1, 1 << 64)
            r_inv_q = pow(1 << 64, -1, q)
            pw_a_buf, pw_b_buf = buf_a, buf_a + 131072
            n_pw = 4096 if p_idx == 0 else 192
            pw_A = [rng.randint(-4 * q, 4 * q) for _ in range(n_pw)]
            pw_B = [rng.randint(-4 * q, 4 * q) for _ in range(n_pw)]
            _pw_perm = (5, 1, 3, 7, 2, 6, 4, 0)
            pw_A_p = [pw_A[(i & ~7) | _pw_perm[i & 7]] for i in range(n_pw)]
            pw_B_p = [pw_B[(i & ~7) | _pw_perm[i & 7]] for i in range(n_pw)]
            struct.pack_into(f"<{n_pw}q", emu.mem, pw_a_buf, *pw_A_p)
            struct.pack_into(f"<{n_pw}q", emu.mem, pw_b_buf, *pw_B_p)
            if p_idx == 0:
                _pw1 = run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 256, spec_a, q_inv_pos, 64])
                for t_pw in (0, 15, 31):
                    for r_loc in range(8):
                        r_pw = 8 * t_pw + r_loc
                        vec_r = [(pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q) % q for k in range(8)]
                        exp_r = _py_r8_gs_ref(vec_r, [1] * 7, w8i, q)
                        for k in range(8):
                            v64 = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
                            assert (S_R8_12BF[k] * v64) % q == exp_r[k] and abs(v64) < 4.0 * q
                _pw2 = run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 512, spec_a, q_inv_pos, 64])
                ir_pw_ct = Fraction(_pw2 - _pw1, 64)
                assert ir_pw_ct <= prof.ir_pw_mont_tr8_64e and (_pw1 - (_pw2 - _pw1)) <= prof.pro_pw_mont
            for sgn_pw in (1, -1):
                struct.pack_into("<192q", emu.mem, pw_b_buf, *(sgn_pw * v for v in pw_B_p[:192]))
                run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 12, spec_a, q_inv_pos, 64], sp_mod=16)
                run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_b, pw_a_buf, pw_b_buf, 12, spec_a, q_inv_pos, 256], sp_mod=32)
                for t_pw in range(3):
                    for r_loc in range(8):
                        r_pw = 8 * t_pw + r_loc
                        vec_r = [(sgn_pw * pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q) % q for k in range(8)]
                        exp_r = _py_r8_gs_ref(vec_r, [1] * 7, w8i, q)
                        for k in range(8):
                            v64 = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
                            assert v64 == emu.read_s64(out_b + k * 256 + r_pw * 8) and (S_R8_12BF[k] * v64) % q == exp_r[k] and abs(v64) < 4.0 * q

            # fold_mask_surv & fold_mask_surv_off3
            meta_f = 0x7E400
            emu.write_u64(meta_f, q)
            emu.write_u64(meta_f + 8, mu)
            va = [rng.randint(-7 * q, 7 * q) for _ in range(160)]
            vb = [rng.randint(-7 * q, 7 * q) for _ in range(160)]
            struct.pack_into("<160q", emu.mem, buf_a, *va)
            struct.pack_into("<160q", emu.mem, buf_a + 16384, *vb)
            run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [out_a, buf_a, buf_a + 16384, 19, meta_f], sp_mod=16)
            for k in range(152):
                gv = emu.read_s64(out_a + 8 * k)
                assert gv % q == (va[k] + vb[k]) % q and abs(gv) < 1.25 * q
            if p_idx == 0:
                _fl1 = run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384, 32, meta_f])
                _fl2 = run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384, 96, meta_f])
                ir_fold_32e = (_fl2 - _fl1) / 16.0
                ir_fold_surv = ir_fold_32e / 4.0
                assert ir_fold_32e <= prof.ir_fold_surv_32e and (_fl1 - 8 * ir_fold_32e) <= prof.pro_fold_surv
            assert run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [out_a, buf_a, buf_a + 16384, 0, meta_f]) == 2 and prof.ir_fold_skip_8e == 0
            struct.pack_into("<520q", emu.mem, buf_a, *(va[k % 160] for k in range(520)))
            struct.pack_into("<520q", emu.mem, buf_a + 16384, *(vb[k % 160] for k in range(520)))
            _flo1 = run("_ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384 + 24, 64, meta_f])
            for t in (0, 7, 504, 511):
                sg_o3 = S_R8_12BF[t & 7] * S_R8_12BF[(t + 3) & 7]
                gv = emu.read_s64(buf_a + 8 * t)
                assert gv % q == (va[t % 160] + sg_o3 * vb[(t + 3) % 160]) % q and abs(gv) < 1.25 * q
            if p_idx == 0:
                _flo2 = run("_ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384 + 24, 128, meta_f])
                _ir_fmo3 = Fraction(_flo2 - _flo1, 16)
                assert _ir_fmo3 <= prof.ir_fold_surv_32e and (_flo1 - 16 * _ir_fmo3) <= prof.pro_fold_surv

            # W56 dft6_3in_bar0 (p0..p3) & dft6_3in_nobar (p4..p9) + dft6_4in
            s6_a = 0x7E100
            w3_d6 = pow(w6, 2, q)
            tw2_d6, tw4_d6 = pow(w6, 2, q), pow(w6, 4, q)
            for i, sv in enumerate([q, mu, *_shoup_pair(w3_d6, q, False), *_shoup_pair(tw2_d6, q, False), *_shoup_pair(tw4_d6, q, False)]):
                emu.write_s64(s6_a + 8 * i, sv)
            d6_perm = [0, 3, 2, 5, 4, 1]
            d3_jmaps = ((0, 1, 2), (4, 5, 0), (2, 3, 4))
            d3_in = [4 * q - (k + 1) if (k & 7) == 0 else (-4 * q + (k + 1) if (k & 7) == 1 else rng.randint(-4 * q, 4 * q)) for k in range(3 * 48)]
            for _d3_sym, _d3_lim, _d3_ev_max in (
                ("_ntt60_v110_dft6_pruned_3in_bar0_soa8_u64_ls64_asm", prof.ir_dft6_3in_bar0_144e, 10.5),
                ("_ntt60_v110_dft6_pruned_3in_nobar_soa8_u64_ls64_asm", prof.ir_dft6_3in_nobar_144e, 13.6),
            ):
                struct.pack_into("<144q", emu.mem, buf_a, *d3_in)
                run(_d3_sym, [out_a, buf_a, 192, 1, s6_a])
                for sl in (0, 2, 4):
                    assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < _d3_ev_max
                for k in range(24):
                    x3 = [d3_in[s * 24 + k] % q for s in range(3)]
                    j0, j1, j2 = d3_jmaps[k >> 3]
                    for sl, kk in enumerate(d6_perm):
                        exp_d3 = (x3[0] * w6p[(kk * j0) % 6] + x3[1] * w6p[(kk * j1) % 6] + x3[2] * w6p[(kk * j2) % 6]) % q
                        assert emu.read_s64(out_a + sl * 192 + 8 * k) % q == exp_d3
                if p_idx == 0:
                    d3_u32_in = [rng.randint(-4 * q, 4 * q) for _ in range(64 * 3 * 24)]
                    struct.pack_into("<4608q", emu.mem, buf_a, *d3_u32_in)
                    _d31 = run(_d3_sym, [out_a, buf_a, 192 * 64, 64, s6_a])
                    for ch in (0, 31, 63):
                        for k in range(24):
                            x3 = [d3_u32_in[s * 1536 + ch * 24 + k] % q for s in range(3)]
                            j0, j1, j2 = d3_jmaps[k >> 3]
                            for sl, kk in enumerate(d6_perm):
                                exp_d3 = (x3[0] * w6p[(kk * j0) % 6] + x3[1] * w6p[(kk * j1) % 6] + x3[2] * w6p[(kk * j2) % 6]) % q
                                assert emu.read_s64(out_a + sl * 12288 + ch * 192 + 8 * k) % q == exp_d3
                    _d32 = run(_d3_sym, [out_a, buf_a, 192 * 128, 128, s6_a])
                    _ir_d3_m = Fraction(_d32 - _d31, 64)
                    assert _ir_d3_m <= _d3_lim < prof.ir_dft6_3in_144e and (_d31 - (_d32 - _d31)) <= prof.pro_dft6_3in
                    if "bar0" in _d3_sym:
                        ir_d6_3 = _ir_d3_m

            d4_in = [3 * q - (k + 1) if (k & 7) == 0 else (-3 * q + (k + 1) if (k & 7) == 1 else rng.randint(-3 * q, 3 * q)) for k in range(4 * 16)]
            struct.pack_into("<64q", emu.mem, buf_a, *d4_in)
            run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a], sp_mod=32)
            for sl in (0, 2, 4):
                assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 1.25
            for sl in (1, 3, 5):
                assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 13.20
            d4_scales = [1, 1, tw2_d6, tw2_d6, tw4_d6, tw4_d6]
            for k in range(8):
                x4 = [d4_in[s * 8 + k] % q for s in range(4)]
                for sl, kk in enumerate(d6_perm):
                    exp_d4 = (d4_scales[sl] * sum(x4[j] * w6p[(kk * j) % 6] for j in range(4))) % q
                    assert emu.read_s64(out_a + sl * 64 + 8 * k) % q == exp_d4
            if p_idx == 0:
                _d41 = run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a])
                _d42 = run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64 * 17, 17, s6_a])
                ir_d6_4 = (_d42 - _d41) / 16.0
                assert ir_d6_4 <= prof.ir_dft6_4in_48e and (_d41 - ir_d6_4) <= prof.pro_dft6_4in

            if p_idx == 0:
                w48_r8_r8x8_ir = verify_w48_r8_12bf_and_r8x8_ir_and_pro(emu, run, prof, q, mu, buf_a, tw_a, spec_a)
                ir_r8_ct_bar = w48_r8_r8x8_ir["r8_12bf_bar_nv128_256e"]
                ir_r8_ct_bar_nv8 = w48_r8_r8x8_ir["r8_12bf_bar_nv8_256e"]
                ir_r8_ct_nb_p = w48_r8_r8x8_ir["r8_12bf_nobar_nv128_256e"]
                ir_r8_ct_nb_p_nv8 = w48_r8_r8x8_ir["r8_12bf_nobar_nv8_256e"]
                ctinv_cert = _verify_ct_inv_3d_and_tab3_moment(q, g)
                seam_cert = _verify_live_zero_f2_seams(emu, run, q, g, qs, quick=quick)

                # Honest ARMv8.0 (0-ls64) V80_PROF live verification across all 19 NTT v80 symbols!
                w8p = ((w8 + pow(w8, 3, q)) * inv2) % q
                w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
                _load_sp([q, mu, *_shoup_pair(w4, q, False), *_shoup_pair((-w8p) % q, q, False), *_shoup_pair((-w8m) % q, q, False)])
                tw_ct_raw = [pow(g, (q - 1) // 64 * e, q) for e in _tw_exp]
                for r_i in range(256):
                    for k in range(7):
                        wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=False)
                        emu.write_s64(tw_a + r_i * 128 + 16 * k, wc)
                        emu.write_s64(tw_a + r_i * 128 + 16 * k + 8, sh)

                def _v80ci(sym: str, args: List[int], div: float) -> float:
                    r = run(sym, args)
                    assert emu.last_ls64_ops == 0
                    return r / div

                v80_checks = [
                    ("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128], 8.0, (v80p.ir_r8_ct_nobar_p_256e, v80p.ir_r8_ct_nobar_m_256e, v80p.ir_r8_ct_nobar_p_nv8_256e, v80p.ir_r8_ct_nobar_m_nv8_256e)),
                    ("_ntt60_w13_6x_r8_ct_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128], 8.0, (v80p.ir_r8_ct_bar_256e, v80p.ir_r8_ct_bar_nv8_256e)),
                    ("_ntt60_w13_6x_r8_gs_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128, 0], 8.0, (v80p.ir_r8_gs_256e, v80p.ir_r8_gs_nv8_256e)),
                    ("_ntt60_w14_16x_r8_ct_untw_nosub4_v80_asm", [buf_a, 64, tw_a, spec_a, 64], 8.0, (v80p.ir_r8_ct_untw_128e,)),
                    ("_ntt60_w14_16x_r8_gs_untw_bar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 64], 8.0, (v80p.ir_r8_gs_untw_bar_128e,)),
                    ("_ntt60_w14_16x_r8_ct_twl_tr8_nobar_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_ct_tr8_nobar_64e,)),
                    ("_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_bo2_3in_tr8_64e,)),
                    ("_ntt60_w13_6x_bo2_bar_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_bo2_3in_tr8_64e, v80p.ir_bo2_4in_tr8_64e)),
                    ("_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_gs_tr8_64e,)),
                    ("_ntt60_w11_pw_mont_gs_twl_tr8_v80_asm", [out_a, pw_a_buf, pw_b_buf, 32, spec_a, tw_a, q_inv_pos, 64], 8.0, (v80p.ir_pw_mont_tr8_64e,)),
                    ("_ntt60_w9_r8_gs_twl_sub4q_v80_asm", [buf_a, 32, spec_a, tw_a], 8.0, (v80p.ir_gs_twl_32e,)),
                    ("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm", [buf_a, 64, spec_a, tw_a], 8.0, (v80p.ir_bp2b_bar_64e, v80p.ir_bp2b_sa_bar_64e, v80p.ir_bp2b_nobar_64e, v80p.ir_bp2b_nobar_m_64e)),
                    ("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm", [buf_a, 32, 256, spec_a], 8.0, (v80p.ir_idft6_48e, v80p.ir_idft6_nobar_x0_48e)),
                    ("_ntt60_w5_dft6_pruned_3in_v80_asm", [out_a, buf_a, 192 * 32, 32, s6_a], 8.0, (v80p.ir_dft6_3in_144e,)),
                    ("_ntt60_w5_dft6_pruned_4in_v80_asm", [out_a, buf_a, 64 * 32, 32, s6_a], 8.0, (v80p.ir_dft6_4in_48e,)),
                ]
                for sym, args, div, lims in v80_checks:
                    ci_ir = _v80ci(sym, args, div)
                    for lim in lims:
                        assert ci_ir <= lim, f"{sym}: CI {ci_ir:.2f} > {lim}"
                for i, mv in enumerate([q, mu, 64, 0, 1000, 2000]):
                    emu.write_u64(meta_f + 8 * i, mv)
                assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 16384, 32, meta_f], 8.0) <= v80p.ir_fold_surv_32e
                for i, mv in enumerate([q, mu, 0, 100, 1000, 2000]):
                    emu.write_u64(meta_f + 8 * i, mv)
                assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 16384, 32, meta_f], 32.0) <= v80p.ir_fold_skip_8e
                mhalf = (q - 1) // 2
                for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
                    emu.write_s64(s12_a + 8 * i, sv)
                assert _v80ci("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm", [buf_a, 64, s12_a], 8.0) <= v80p.ir_fwd12_96e
                for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3i_p - w3p) * mhalf, q, False)]):
                    emu.write_s64(s12_a + 8 * i, sv)
                assert _v80ci("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm", [buf_a, 64, s12_a, out_a], 8.0) <= v80p.ir_inv12_crt10_96e

    assert max_ct_bar_q < 5.5 and max_ct_nb_p_q < 9.5 and max_ub4_q < 4.6 and max_ub5_q < 4.6 and id6_max_q < 7.0
    fuse_cert = verify_v108_fused_corners(emu, run, V76_CRT10_18X_C_LIST, qs)
    w48_iv_cert = verify_w48_hybrid_18x_intervals(
        qs, step_dft6_3in_bar0, step_dft6_3in_nobar, step_dft6_4in_bar0,
        _AUDIT_IDFT6_ODD_UNREDUCED, _AUDIT_GS_Y0_NOBAR_B0, _AUDIT_DC_PAD_Q,
    )
    return {
        "fused_shoup_bf_proof": fuse_cert,
        "w48_r8_12bf_and_r8x8_ir": w48_r8_r8x8_ir,
        "pw_mont_new12bf_u128_64e_ir": float(ir_pw_ct),
        "idft6_v106_bar2_s4_96e_ir": round(ir_idft6, 5),
        "idft6_v106_nobar_x0_s4_96e_ir": round(ir_idft6_nb, 5),
        "fold_sub2_surv_u4_8e_ir": round(float(ir_fold_sub2), 4),
        "idft6_tw8_live_max_q": round(id6_max_q, 3),
        "dft6_3in_bar024_u16_144e_ir": float(ir_d6_3),
        "dft6_4in_bar0_48e_ir": round(ir_d6_4, 2),
        "fold_mask_surv_8e_ir": round(ir_fold_surv, 2),
        "fwd12_1mul_bar4_u32_96e_ir": float(ir_fwd12),
        "inv12_1mul_tw_u32_96e_ir": float(ir_inv12),
        "inv12_1mul_tw_neg_u32_96e_ir": float(ir_inv12_n),
        "inv12_1mul_live_u64_q": [round(i12_min_q, 2), round(i12_max_q, 2)],
        "ct_inv_and_tab3_proof": ctinv_cert,
        "zero_f2_live_seams": seam_cert,
        "r8_ct_bar_64e_ir": round(ir_r8_ct_bar / 4.0, 5),
        "r8_ct_bar_nv8_64e_ir": round(ir_r8_ct_bar_nv8 / 4.0, 5),
        "r8_ct_nobar_p_64e_ir": round(ir_r8_ct_nb_p / 4.0, 5),
        "r8_ct_nobar_p_nv8_64e_ir": round(ir_r8_ct_nb_p_nv8 / 4.0, 5),
        "r8_ct_untw_128e_ir": float(ir_ct_untw),
        "r8_ct_untw_b4_256e_ir": ir_ub4,
        "r8_ct_untw_b5_256e_ir": ir_ub5,
        "r8_ct_untw_b4_neg_256e_ir": ir_ub4n,
        "r8_ct_untw_b5_neg_256e_ir": ir_ub5n,
        "r8_max_q": {
            "ct_bar": round(max_ct_bar_q, 3),
            "ct_nobar_p": round(max_ct_nb_p_q, 3),
            "ct_untw_b4": round(max_ub4_q, 3),
            "ct_untw_b5": round(max_ub5_q, 3),
        },
        "interval_proof_w48_hybrid_18x": w48_iv_cert,
    }


verify_v107_ntt_suite = verify_v108_ntt_suite
verify_v106_ntt_suite = verify_v108_ntt_suite
