"""Finite SQ_M0/SQ_M1/SQ_M2 builder samples and adverse fabric route checks."""
def build_sqm_rows():
    _rt_sqm0_banks, _rt_sqm1_banks, _rt_sqm2_banks = {}, {}, {}
    # 1. SQ_M0 & SQ_M1 via tbld_sq_m0 (16x-unrolled + tail, <= 3.125 insns/row <= 4 charged)
    for _lt, _row in sorted(_rt_sqm0):
        _m = _lt >> 20; _p0_hi = _lt & mask(20); _r0 = _row & ~15
        _p0_0 = (_p0_hi << 52) | _r0; _v0 = _m * _p0_0
        _dst0 = cert.SQ_M0_DATA_LO + (_r0 << 4); _dst_row = cert.SQ_M0_DATA_LO + (_row << 4)
        _out = _rt_run(_rt_route, 'tbld_sq_m0', {},
                       dict(x0=_dst0, x1=_v0 & M64, x2=_v0 >> 64, x3=_m, x4=16),
                       cert.SQ_M0_DATA_LO, cert.SQ_M0_DATA_LO + cert.SQ_M0_DATA_BYTES)
        _rt_copy_strict(_out, _dst_row, 16, _rt_sqm0_banks.setdefault(_lt, {}))
        _rt_counts['tbld_sq_m0'] += 1
    for _lt, _row in sorted(_rt_sqm1):
        _m = _lt & mask(26); _r0 = _row & ~15
        _p1_0 = (_lt << 43) | _r0; _v0 = ((_m * _p1_0) << 8) - ((_m * _m) << 50)
        assert 0 <= _v0 < (1 << 128)
        _dst0 = cert.SQ_M1_DATA_LO + (_r0 << 4); _dst_row = cert.SQ_M1_DATA_LO + (_row << 4)
        _out = _rt_run(_rt_route, 'tbld_sq_m0', {},
                       dict(x0=_dst0, x1=_v0 & M64, x2=_v0 >> 64, x3=_m << 8, x4=16),
                       cert.SQ_M1_DATA_LO, cert.SQ_M1_DATA_LO + cert.SQ_M1_DATA_BYTES)
        _rt_copy_strict(_out, _dst_row, 16, _rt_sqm1_banks.setdefault(_lt, {}))
        _rt_counts['tbld_sq_m0'] += 1
    # 2. SQ_M2 via tbld_sq_m2 (256x-unrolled clz exact-run-length, <= (513/128)*n + 8192 charged; carry-wrap boundary test!)
    for _sk, _lt, _row in sorted(_rt_sqm2):
        _sgn = (0, 1, -1)[_sk]
        _m = _lt >> 40; _p2_hi = _lt & mask(40); _r0 = _row & ~15
        _p2_0 = (_p2_hi << 50) | _r0; _pr0 = (_m * _p2_0) << 166
        _w0_m2 = (_pr0 >> 256) * cert.C0 + _sgn * _m * cert.C0 + ((1 << 60) if _sgn == -1 else 0)
        _dst0 = cert.SQ_M2_DATA_LO + (_r0 << 6); _dst_row = cert.SQ_M2_DATA_LO + (_row << 6)
        _out = _rt_run(_rt_route, 'tbld_sq_m2', {},
                       dict(x0=_dst0, x1=_w0_m2, x2=(_pr0 >> 128) & M64,
                            x3=(_pr0 >> 192) & M64, x4=_m << 38, x5=16),
                       cert.SQ_M2_DATA_LO, cert.SQ_M2_DATA_LO + cert.SQ_M2_DATA_BYTES)
        _rt_copy_strict(_out, _dst_row, 64, _rt_sqm2_banks.setdefault((_sk, _lt), {}))
        _rt_counts['tbld_sq_m2'] += 1
    # Explicit carry-across-2^256 boundary test + exact instruction-count check for 256x clz tbld_sq_m2 (<= (513/128)*n + 8192):
    for _m_t, _p2_t, _n_t in (
        ((1 << 26) - 1, ((1 << 90) // ((1 << 26) - 1)) - 2, 17),
        ((1 << 26) - 1, ((1 << 90) // ((1 << 26) - 1)) - 260, 520),
        (1, (1 << 90) - 530, 520),
    ):
        _pr_t = (_m_t * _p2_t) << 166
        _rr_t = dict(sp=_RT_SP, x30=SNT, x0=cert.SQ_M2_DATA_LO, x1=(_pr_t >> 256) * cert.C0,
                     x2=(_pr_t >> 128) & M64, x3=(_pr_t >> 192) & M64, x4=_m_t << 38, x5=_n_t)
        _bm_t = {}
        _cnt_m2 = a64.a64_run(*_rt_route, 'tbld_sq_m2', _rr_t, _bm_t,
                              ls64=([(0, 1 << 64)], [(0, 1 << 64)]), out_regs=_rr_t, limit=200000)
        assert _rr_t['sp'] == _RT_SP and _rr_t['x30'] == SNT
        assert _cnt_m2 <= Fr(513, 128) * _n_t + 8192, (_cnt_m2, _n_t)
        for _j in range(_n_t):
            _prj = (_m_t * (_p2_t + _j)) << 166; _ra = cert.SQ_M2_DATA_LO + 64 * _j
            assert (_bm_t[_ra], _bm_t[_ra + 8], _bm_t[_ra + 16], _bm_t[_ra + 24],
                    _bm_t[_ra + 32], _bm_t[_ra + 40], _bm_t[_ra + 48], _bm_t[_ra + 56]) == (
                (_prj >> 256) * cert.C0, (_prj >> 128) & M64, (_prj >> 192) & M64, SQ_T0_BASE + 64, 0, 0, 0, 0)
    return _rt_sqm0_banks, _rt_sqm1_banks, _rt_sqm2_banks

def illegal_route_controls():
    # Negative control: illegal ST64B multi-latch & window-base read targets rejected!
    nc_st64b_illegal = True
    for _bad_st64, _want_s in (
        (SQ_T0_BASE + 64, "illegal ST64B SQ"), (SQ_T0_BASE + 192, "illegal ST64B SQ"),
        (SQ_T1_BASE, "illegal ST64B SQ"), (SQ_T2_BASE, "illegal ST64B SQ"),
        (SQ_T0_BASE + 8, "unaligned ST64B"),
        (BETA_T0_BASE + 64, "illegal ST64B BETA"), (BETA_T1_BASE, "illegal ST64B BETA"), (BETA_T2_BASE, "illegal ST64B BETA"),
        (BETA_T0_BASE + 8, "unaligned ST64B"),
        (Z_TRIG_LO + 128, "illegal ST64B Z_TRIG"), (Z_ACT_LO, "illegal ST64B multi-latch"), (Z_ACT_LO + 256, "illegal ST64B multi-latch"),
        (sub_base(320), "illegal ST64B multi-latch"),
        (T_LATCH_BASE + 8, "unaligned ST64B"), (T_LATCH_END - 8, "unaligned ST64B"), (T_LATCH_END, "out-of-range store"),
        (H_ACT_0 + 64, "illegal ST64B H_ACT"), (H_ACT_1 + 64, "illegal ST64B H_ACT"), (H_ACT_2 + 64, "illegal ST64B H_ACT"),
    ):
        try: DirectHomeMem({}).st64b(_bad_st64, [1] * 8); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_s in str(_ae))
    for _bad_rd, _want_r in (
        (Z_TRIG_LO, "illegal Z_TRIG read"), (Z_ACT_LO, "illegal Z_ACT read"),
        (H_ACT_0, "illegal read from H_ACT"), (H_ACT_0 + 8, "H_ACT access without latched h_bkt"), (H_ACT_1, "illegal read from H_ACT"),
        (SQ_T0_BASE, "unlatched SQ_M0"), (SQ_T0_BASE + 16, "unlatched SQ_M1"),
        (SQ_T0_BASE + 32, "unlatched SQ_M2"), (SQ_T0_BASE + 64, "unlatched SQ_2"),
        (SQ_T0_BASE + 128, "unlatched SQ_0"), (SQ_T0_BASE + 160, "unlatched SQ_1"),
        (SQ_T0_BASE + 192, "out-of-window SQ read"), (SQ_T1_BASE, "out-of-window SQ read"), (SQ_T2_BASE, "out-of-window SQ read"),
    ):
        try: DirectHomeMem({}).ld64b(_bad_rd); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_r in str(_ae))
    _mzw = DirectHomeMem({}); _mzw.st64b(Z_TRIG_LO + 256 * 3, [1] * 8); _mzw.st64b(Z_TRIG_LO + 256 * 3 + 64, [1] * 8)
    for _bad_rd2, _want_r2 in ((Z_TRIG_LO, "illegal Z_TRIG read"), (Z_TRIG_LO + 256 * 3 + 64, "illegal Z_TRIG read"), (Z_ACT_LO + 192, "illegal Z_ACT read")):
        try: _mzw.ld64b(_bad_rd2); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_r2 in str(_ae))
    try: DirectHomeMem({}).cas(H_ACT_1, 0, 1); nc_st64b_illegal = False
    except AssertionError as _ae: nc_st64b_illegal &= ("illegal CAS target" in str(_ae))
    assert nc_st64b_illegal
    return nc_st64b_illegal

def run_yconsume_tests():
    stub_src = """
.text
stub_fwd:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
stp x0,x1,[x8,#320]
stp x3,x28,[x8,#336]
ldr x9,[x8,#360]
add x9,x9,#1
str x9,[x8,#360]
mov x0,#1
lsl x0,x0,#32
mov x24,#1
mov x25,#0
mov x26,#0
mov x27,#0
ret
stub_inv:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
ldr x9,[x8,#368]
add x9,x9,#1
str x9,[x8,#368]
mov x8,#1
stp x8,xzr,[x0]
stp xzr,xzr,[x0,#16]
ret
stub_bwd:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
stp x3,x6,[x8,#376]
ldr x9,[x8,#352]
add x9,x9,#1
str x9,[x8,#352]
mov x5,#1
lsl x5,x5,#32
ret
"""
    code_yt_test, lbl_yt_test = a64.a64_load((K / "ytransport.s").read_text() + "\n" + stub_src)
    _YT_BLATCH, _YT_BMETA = 0x0c00_0000_0000_0a40, 0x0c00_0000_0000_0a80
    class YChunkMem(dict):
        def __init__(self, sub_counts=None, k_tag=17, bad_sub=None):
            super().__init__(); self.sub_counts = sub_counts or {}; self.k_tag = k_tag; self.bad_sub = bad_sub; self.b_latched = None
        def __setitem__(self, a, v):
            super().__setitem__(a, v)
            if a == _YT_BLATCH + 8: self.b_latched = (super().__getitem__(_YT_BLATCH), v)
        def __getitem__(self, a):
            if a == _YT_BMETA:
                sub_ = (self.b_latched[0] >> 10) & 0x3ff
                return ((1 << 63) - (1 << 25) + self.sub_counts.get(sub_, 0)) & M64
            if a == _YT_BMETA + 8:
                sub_ = (self.b_latched[0] >> 10) & 0x3ff
                return (1 << 63) | ((self.k_tag + 1) if sub_ == self.bad_sub else self.k_tag)
            return super().__getitem__(a)
        def __missing__(self, a): return 0
        def ld64b(self, a, _g=dict.get):
            return (_g(self,a,0),_g(self,a+8,0),_g(self,a+16,0),_g(self,a+24,0),_g(self,a+32,0),_g(self,a+40,0),_g(self,a+48,0),_g(self,a+56,0))
        def st64b(self, a, ws, _s=dict.__setitem__):
            _s(self,a,ws[0]);_s(self,a+8,ws[1]);_s(self,a+16,ws[2]);_s(self,a+24,ws[3]);_s(self,a+32,ws[4]);_s(self,a+40,ws[5]);_s(self,a+48,ws[6]);_s(self,a+56,ws[7])
        def rndr(self): return 1
    def _init_ymem(sub_counts, meter_lo, meter_hi, bad_sub=None):
        ym = YChunkMem(sub_counts=sub_counts, k_tag=17, bad_sub=bad_sub)
        ym[ys_base + 48] = 0x1234567800000000; ym[ys_base + 56] = 0
        ym[ys_base + 64] = lbl_yt_test["stub_fwd"][0]; ym[ys_base + 72] = lbl_yt_test["stub_inv"][0]; ym[ys_base + 80] = lbl_yt_test["stub_bwd"][0]
        for i, v in enumerate(limbs(cert.r)): ym[ys_base + 96 + 8 * i] = v
        thresh128 = cert.DELTA_F - 2 * cert.FIX_BATCH
        ym[ys_base + 208] = thresh128 & M64; ym[ys_base + 216] = thresh128 >> 64
        ym[ys_base + 192] = meter_lo; ym[ys_base + 200] = meter_hi
        return ym, thresh128
    _YT_LS64 = ([(34 << 40, 38 << 40)], [(34 << 40, 38 << 40)])
    def _yt_run(cd_, lb_, ym_, x0_=(1 << 53) | 9, lim_=2000000):
        return a64.a64_run(cd_, lb_, "yconsume", {"x0": x0_, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT}, ym_, ls64=_YT_LS64, limit=lim_)
    ymem, thresh128 = _init_ymem({0: 4, 5: 2, 1023: 3}, M64, 0)
    for _sb_t in (0, 5, 1023):
        for _wi_t in range(160): ymem[G_SUB_CONST + _sb_t * 2048 + 256 + 8 * _wi_t] = (0xABCD0000 + (_sb_t << 8) + _wi_t)
    for _wi_t in range(160): ymem[G34_SCRATCH_K6 + 4096 + 8 * _wi_t] = 0xDEADBEEFCAFEBABE
    c_ychunk_run = _yt_run(code_yt_test, lbl_yt_test, ymem, (((1 << 34) | 0x55) << 20) | 9)
    assert ymem[ys_base + 360] == 3 and ymem[ys_base + 368] == 1 and ymem[ys_base + 352] == 3
    assert ymem[ys_base + 192] == 5 and ymem[ys_base + 200] == 1
    assert ymem[ys_base + 320] == 64 * 3 and ymem[ys_base + 328] == Y_VIEW + 768
    assert ymem[ys_base + 336] == (0x2a00_0000_0000 + ((2 * 1023 + 1) << 31)) - 512 * 3
    assert ymem[ys_base + 344] == G_SUB_CONST + 1023 * 2048
    assert ymem[ys_base + 376] == 0x1234567800000000 and ymem[ys_base + 384] == 0x2a00_8000_0000
    assert all(ymem[G34_SCRATCH_K6 + 4096 + 8 * _wi_t] == (0xABCD0000 + _wi_t) for _wi_t in range(160))
    assert ymem[(34 << 40) + 0x7120000] == 17
    for _s_ch in (0, 1023):
        _ym_ch, _ = _init_ymem({_s_ch: cert.CH}, 0, 0); _yt_run(code_yt_test, lbl_yt_test, _ym_ch)
        _anc = (42 << 40) + ((2 * _s_ch + 1) << 31); _lo_ch = _anc - 512 * cert.CH
        assert _ym_ch[ys_base + 336] == _lo_ch >= (42 << 40) + (_s_ch << 32) and _ym_ch[ys_base + 384] == _anc < (46 << 40)
        assert ((_lo_ch >> 31) & 1) == 0 and (((_anc - 512) >> 31) & 1) == 0 and ((_anc >> 31) & 1) == 1
    ym_split, _ = _init_ymem({0: 1500000, 1: 1500000}, 0, 0)
    _yt_run(code_yt_test, lbl_yt_test, ym_split)
    assert ym_split[ys_base + 360] == 2 and ym_split[ys_base + 368] == 2 and ym_split[ys_base + 352] == 2
    _stub_min = ".text\nsm_f:\nmov x0,#0\nret\nsm_i:\nret\nsm_b:\nmov x5,#0\nret\n"
    _c_yt_m, _l_yt_m = a64.a64_load((K / "ytransport.s").read_text() + "\n" + _stub_min)
    def _meas_yt(sc_):
        ym_, _ = _init_ymem(sc_, 0, 0)
        ym_[ys_base + 64], ym_[ys_base + 72], ym_[ys_base + 80] = _l_yt_m["sm_f"][0], _l_yt_m["sm_i"][0], _l_yt_m["sm_b"][0]
        return _yt_run(_c_yt_m, _l_yt_m, ym_, (1 << 53) | 9, 5000000)
    _drv_1chk = _meas_yt({i: 1 for i in range(64)}) - (64 * 4 + 1)
    _drv_2s = _meas_yt({0: 1, 1: 1}) - (2 * 4 + 1)
    _drv_split = _meas_yt({0: 2500000, 1: 1}) - (3 * 4 + 2) - _drv_2s
    _drv_32s = _meas_yt({i: 1 for i in range(32)}) - (32 * 4 + 1)
    _drv_bnd = _meas_yt({i: 65537 for i in range(32)}) - (32 * 4 + 2) - _drv_32s
    _chk_drv_cap = cert.CHUNK_FIXED - int(cert.FB_FIX) - cert.INV
    assert _drv_1chk + 30 * (_drv_1chk - _drv_32s) + 22 <= _chk_drv_cap + cert.N_SUB * (cert.SUB_OVERHEAD - int(cert.FB_FIX)), (_drv_1chk, _drv_32s, _chk_drv_cap)
    assert (_drv_1chk - _drv_32s) <= 32 * (cert.SUB_OVERHEAD - int(cert.FB_FIX)), (_drv_1chk - _drv_32s,)
    assert max(_drv_split, _drv_bnd) + 22 <= _chk_drv_cap, (_drv_split, _drv_bnd, _chk_drv_cap)
    ym_eq, _ = _init_ymem({0: 4}, thresh128 & M64, thresh128 >> 64)
    _yt_run(code_yt_test, lbl_yt_test, ym_eq)
    assert ym_eq[ys_base + 352] == 1
    over128 = thresh128 + 1
    ym_skip, _ = _init_ymem({0: 4}, over128 & M64, over128 >> 64)
    c_ychunk_skip = _yt_run(code_yt_test, lbl_yt_test, ym_skip)
    assert ym_skip[ys_base + 352] == 0
    ymem[ys_base + 240] = ym_skip[ys_base + 352]
    ym_bad, _ = _init_ymem({7: 1}, 0, 0, bad_sub=7)
    ychunk_bad_tag_trapped = False
    try: _yt_run(code_yt_test, lbl_yt_test, ym_bad)
    except AssertionError as _exc_bt: ychunk_bad_tag_trapped = "UDF" in str(_exc_bt)
    assert ychunk_bad_tag_trapped
    # K_MINE_FILT=0 (unfiltered full slice space): s_hi = 0 executes normally (1 fwd/inv/bwd call) and publishes k at [x2]!
    ym_lo, _ = _init_ymem({0: 4}, 0, 0)
    c_yslice_lo = _yt_run(code_yt_test, lbl_yt_test, ym_lo, 9)
    assert c_yslice_lo > 20 and ym_lo[ys_base + 360] == 1 and ym_lo[ys_base + 368] == 1 and ym_lo[ys_base + 352] == 1 and ym_lo[(34 << 40) + 0x7120000] == 17
    ym_hi, _ = _init_ymem({0: 4}, 0, 0)
    _yt_run(code_yt_test, lbl_yt_test, ym_hi, ((1 << 34) << 19) | 9)
    assert ym_hi[ys_base + 360] == 1 and ym_hi[ys_base + 368] == 1 and ym_hi[ys_base + 352] == 1 and ym_hi[(34 << 40) + 0x7120000] == 17
    return ymem, c_ychunk_run, c_ychunk_skip, ychunk_bad_tag_trapped, c_yslice_lo

def run_split3_c1b_tests(lt_src):
    # Live test of fused 3-LD64B SQ_T0 QS_MUL_LD (71 insns), 4-reg-preserving QS_MUL_69 (69 insns), checked-fold QS_MUL_73_BR (72/84/85 insns), QS_MUL_73_BR_A20_B24_OUT6, and exact QS_MUL_75_BR (74/86/87 insns)!
    _hdr = lt_src[:lt_src.index(".globl fwd")]
    _s3_drv = _hdr + "\n.text\nt_qsm:\nQS_MUL_LD\nt_qsm_end:\nret\nt_q69:\nQS_MUL_69\nt_q69_end:\nret\nt_q73:\nQS_MUL_73_BR\nt_q73_end:\nret\nt_q73o6:\nQS_MUL_73_BR_A20_B24_OUT6\nt_q73o6_end:\nret\nt_q75:\nQS_MUL_75_BR\nt_q75_end:\nret\n"
    _c_s3, _l_s3 = a64.a64_load(_s3_drv)
    for _av, _bv, _exp_diff in (
        ((1 << 255) + 0x123456789abcdef0123456789abcdef, (1 << 255) + 0xfedcba9876543210fedcba987654321, 0),
        ((1 << 100) + 0x54321987654321, p - (1 << 40) - 0x7777777777777777, 0),
        (0x123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef, 0xfedcba9876543210fedcba9876543210fedcba9876543210fedcba987654321, 0),
        (p - (1 << 40), (1 << 255) + 0x12345, 1 << 64),
        (p - 1, p - 1, 0),
        (0, p - 1, 0),
        (1, p - 1, 0),
    ):
        _mq = DirectHomeMem({}); _mq[0x220007000000] = 0
        _rq = {"x0": C0, "x1": SQ_T0_BASE, "x2": _av & M64, "x3": (_av >> 64) & M64, "x4": (_av >> 128) & M64, "x5": (_av >> 192) & M64,
               "x16": _bv & M64, "x17": (_bv >> 64) & M64, "x18": (_bv >> 128) & M64, "x19": (_bv >> 192) & M64,
               "x24": 0x1111, "x25": 0x2222, "x26": 0x3333, "x27": 0x4444, "sp": 0x5000000, "x30": SNT}
        _cq = a64.a64_run(_c_s3, _l_s3, "t_qsm", dict(_rq), _mq, ls64=_G_LS64_C, stop_pc=_l_s3["t_qsm_end"][0], out_regs=_rq)
        _got = _rq["x2"] | (_rq["x3"] << 64) | (_rq["x4"] << 128) | (_rq["x5"] << 192)
        assert _cq == 71 and (_got - _av * _bv * K_SQ) % p == _exp_diff and (_rq["x24"], _rq["x25"], _rq["x26"], _rq["x27"]) == (0x1111, 0x2222, 0x3333, 0x4444), (_cq, hex(_av), hex(_bv), hex(_got))
        _r69 = {"x0": C0, "x1": SQ_T0_BASE, "x2": _av & M64, "x3": (_av >> 64) & M64, "x4": (_av >> 128) & M64, "x5": (_av >> 192) & M64,
                "x24": _bv & M64, "x25": (_bv >> 64) & M64, "x26": (_bv >> 128) & M64, "x27": (_bv >> 192) & M64,
                "sp": 0x5000000, "x30": SNT}
        _c69 = a64.a64_run(_c_s3, _l_s3, "t_q69", dict(_r69), DirectHomeMem({}), ls64=_G_LS64_C, stop_pc=_l_s3["t_q69_end"][0], out_regs=_r69)
        _c6s = _r69["x6"] - (1 << 64) if (_r69["x6"] & (1 << 63)) else _r69["x6"]
        _g69 = _r69["x2"] | (_r69["x3"] << 64) | (_r69["x4"] << 128) | (_r69["x5"] << 192)
        assert _c69 == 69 and -4 <= _c6s <= 3 and (_g69 + _c6s * (1 << 256) - _av * _bv * K_SQ) % p == 0
        assert (_r69["x24"] | (_r69["x25"] << 64) | (_r69["x26"] << 128) | (_r69["x27"] << 192)) == _bv
        _m73 = DirectHomeMem({}); _m73[0x220007000000] = 0
        _r73 = {"x0": C0, "x1": SQ_T0_BASE, "x2": _av & M64, "x3": (_av >> 64) & M64, "x4": (_av >> 128) & M64, "x5": (_av >> 192) & M64,
                "x16": _bv & M64, "x17": (_bv >> 64) & M64, "x18": (_bv >> 128) & M64, "x19": (_bv >> 192) & M64,
                "x24": 0x5555, "x25": 0x6666, "x26": 0x7777, "x27": 0x8888, "sp": 0x5000000, "x30": SNT}
        _c73 = a64.a64_run(_c_s3, _l_s3, "t_q73", dict(_r73), _m73, ls64=_G_LS64_C, stop_pc=_l_s3["t_q73_end"][0], out_regs=_r73)
        _g73 = _r73["x2"] | (_r73["x3"] << 64) | (_r73["x4"] << 128) | (_r73["x5"] << 192)
        assert _c73 in (72, 84, 85) and (_g73 - _av * _bv * K_SQ) % p == 0 and (_r73["x24"], _r73["x25"], _r73["x26"], _r73["x27"]) == (0x5555, 0x6666, 0x7777, 0x8888)
        _m73o = DirectHomeMem({}); _m73o[0x220007000000] = 0
        _r73o = {"x0": C0, "x1": SQ_T0_BASE, "x20": _av & M64, "x21": (_av >> 64) & M64, "x22": (_av >> 128) & M64, "x23": (_av >> 192) & M64,
                 "x24": _bv & M64, "x25": (_bv >> 64) & M64, "x26": (_bv >> 128) & M64, "x27": (_bv >> 192) & M64, "sp": 0x5000000, "x30": SNT}
        _c73o = a64.a64_run(_c_s3, _l_s3, "t_q73o6", dict(_r73o), _m73o, ls64=_G_LS64_C, stop_pc=_l_s3["t_q73o6_end"][0], out_regs=_r73o)
        _g73o = _r73o["x6"] | (_r73o["x7"] << 64) | (_r73o["x8"] << 128) | (_r73o["x9"] << 192)
        assert _c73o in (72, 84, 85) and (_g73o - _av * _bv * K_SQ) % p == 0 and _r73o["x18"] == G34_SCRATCH_K6 + 3904 and _r73o["x19"] == G34_SCRATCH_K6 + 3712 and _r73o["x23"] == G34_SCRATCH_K6 + 320
        assert (_r73o["x24"] | (_r73o["x25"] << 64) | (_r73o["x26"] << 128) | (_r73o["x27"] << 192)) == _bv
        _m75 = DirectHomeMem({}); _m75[0x220007000000] = 0
        _r75 = {"x0": C0, "x1": SQ_T0_BASE, "x2": _av & M64, "x3": (_av >> 64) & M64, "x4": (_av >> 128) & M64, "x5": (_av >> 192) & M64,
                "x16": _bv & M64, "x17": (_bv >> 64) & M64, "x18": (_bv >> 128) & M64, "x19": (_bv >> 192) & M64,
                "x24": 0x5555, "x25": 0x6666, "x26": 0x7777, "x27": 0x8888, "sp": 0x5000000, "x30": SNT}
        _c75 = a64.a64_run(_c_s3, _l_s3, "t_q75", dict(_r75), _m75, ls64=_G_LS64_C, stop_pc=_l_s3["t_q75_end"][0], out_regs=_r75)
        _g75 = _r75["x2"] | (_r75["x3"] << 64) | (_r75["x4"] << 128) | (_r75["x5"] << 192)
        assert _c75 in (74, 86, 87) and (_g75 - _av * _bv * K_SQ) % p == 0 and (_r75["x24"], _r75["x25"], _r75["x26"], _r75["x27"]) == (0x5555, 0x6666, 0x7777, 0x8888)
    return True, True


def _bwd_dag(roots_,loop_taken=False,allow_cold=True):
 n_code_=_n_leaf;color_=bytearray(n_code_);order_=_arr.array("I")
 for e_ in _epi_starts:color_[e_]=2
 _lo_cold=_lo_cold0;_lo_bwd=_blmap["bwd"];lo_min_=roots_[0];bb_next_=_bb_next
 bi_get=_base_info.get;bne1b_=_bne1b
 stk_=[(r_,False)for r_ in roots_]
 while stk_:
  u_,post_=stk_.pop()
  if post_:color_[u_]=2;order_.append(u_);continue
  if color_[u_]==2:continue
  assert color_[u_]==0,f"cycle at {u_}"
  assert(_lo_cold<=u_<n_code_ and not(_lo_bwd<=u_<lo_min_)),u_
  color_[u_]=1;stk_.append((u_,True))
  if loop_taken and u_ in bne1b_:continue
  inf_=bi_get(u_)
  if inf_ is None:
   v_=bb_next_[u_]
   assert(_lo_cold<=v_-1<n_code_ and not(_lo_bwd<=v_-1<lo_min_)),v_-1
   assert color_[v_]!=1
   if color_[v_]==0:stk_.append((v_,False))
  else:
   k_=inf_[0]
   if k_=="step1":
    v_=inf_[1];assert color_[v_]!=1
    if color_[v_]==0:stk_.append((v_,False))
   elif k_ in("cbhi","cbhs"):
    for v_ in(inf_[2],inf_[1]):
     assert color_[v_]!=1
     if color_[v_]==0:stk_.append((v_,False))
 del color_
 dp_b_=_arr.array("i",[-1])*n_code_;dp_di_=_arr.array("I",[0])*n_code_;nodes_=[None];_hi={};_ci={}
 def _cons(h_,ti_):
  hi_=_hi.get(h_)
  if hi_ is None:hi_=len(_hi);_hi[h_]=hi_
  ck_=(hi_,ti_);ni_=_ci.get(ck_)
  if ni_ is None:ni_=len(nodes_);nodes_.append((h_,ti_));_ci[ck_]=ni_
  return ni_
 _tc={}
 def _tadd(va_,vb_):
  if va_==(0,):return vb_
  if vb_==(0,):return va_
  k_=(va_,vb_);r_=_tc.get(k_)
  if r_ is None:r_=tuple(x+y for x in va_ for y in vb_);_tc[k_]=r_
  return r_
 def _flat(ps_):
  d_,v_=0,(0,)
  for f_ in ps_:d_+=f_[0];v_=_tadd(v_,f_[1])
  return d_,v_
 def _align(da_,db_):
  if da_==db_:return 0,0,(0,),(0,),da_
  seen_={};cur_=da_;pa_=[]
  for _ in range(7):
   seen_[cur_]=tuple(pa_)
   if cur_==0:break
   hd_,cur_=nodes_[cur_];assert hd_[0]>0;pa_.append(hd_)
  cur_=db_;pb_=[]
  for _ in range(7):
   if cur_ in seen_:d1_,v1_=_flat(seen_[cur_]);d2_,v2_=_flat(pb_);return d1_,d2_,v1_,v2_,cur_
   if cur_==0:break
   hd_,cur_=nodes_[cur_];assert hd_[0]>0;pb_.append(hd_)
  raise AssertionError("cross-leaf >6")
 for e_ in _epi_starts:dp_b_[e_]=0
 for pc_ in order_:
  if loop_taken and pc_ in bne1b_:dp_b_[pc_]=1;continue
  inf_=bi_get(pc_)
  if inf_ is None:
   v_=bb_next_[pc_];dp_b_[pc_]=dp_b_[v_]+(v_-pc_);dp_di_[pc_]=dp_di_[v_]
  else:
   k_=inf_[0]
   if k_=="none":dp_b_[pc_]=-1
   elif k_=="step1":
    v_=inf_[1];dp_b_[pc_]=dp_b_[v_]+1;dp_di_[pc_]=dp_di_[v_]
   elif k_=="cbhi":
    bf_,df_=dp_b_[inf_[1]],dp_di_[inf_[1]];bt_,dt_=dp_b_[inf_[2]],dp_di_[inf_[2]];dp_b_[pc_]=bf_+1
    if df_==dt_:dp_di_[pc_]=_cons((-1,(0,bt_-bf_)),df_)
    else:d1_,d2_,va_,vb_,r_=_align(df_,dt_);assert d1_==d2_;dp_di_[pc_]=_cons((-(d1_+1),va_+tuple((bt_-bf_)+x for x in vb_)),r_)
   elif k_=="cbhs":
    bf_,df_=dp_b_[inf_[1]],dp_di_[inf_[1]];bt_,dt_=dp_b_[inf_[2]],dp_di_[inf_[2]]
    (kf_,vf_),rf_=nodes_[df_];(kt_,vt_),rt_=nodes_[dt_];assert kf_<0 and kt_<0;hf_,ht_=len(vf_)//2,len(vt_)//2
    v0_,v2a_,v1_,v2b_=vf_[:hf_],vf_[hf_:],vt_[:ht_],vt_[ht_:]
    if rf_==rt_:assert kf_==kt_;dtot_,rest_=-kf_,rf_;w0_,w2a_,w1_,w2b_=v0_,v2a_,v1_,v2b_
    else:d1_,d2_,vr1_,vr2_,rest_=_align(rf_,rt_);assert(-kf_)+d1_==(-kt_)+d2_;dtot_=(-kf_)+d1_;w0_,w2a_,w1_,w2b_=_tadd(v0_,vr1_),_tadd(v2a_,vr1_),_tadd(v1_,vr2_),_tadd(v2b_,vr2_)
    c0_=bf_+1+w0_[0];vals_=tuple((bf_+1+x)-c0_ for x in w0_)+tuple((bt_+1+x)-c0_ for x in w1_)+tuple((bf_+1+x)-c0_ for x in w2a_)+tuple((bt_+1+x)-c0_ for x in w2b_)
    dp_b_[pc_]=c0_;dp_di_[pc_]=_cons((dtot_,vals_),rest_)
 del order_,_ci,_hi;return dp_b_,dp_di_,nodes_,_align
_P3C={}
def _proj3(d_,v_):
 r_=_P3C.get(v_)
 if r_ is not None:return r_
 assert len(v_)==4**d_
 for a_ in range(d_):
  st_=4**(d_-1-a_)
  for b_ in range(0,len(v_),4*st_):assert v_[b_+2*st_:b_+3*st_]==v_[b_+3*st_:b_+4*st_]
 out_=[]
 for i_ in range(3**d_):
  i4_,t_,m4_=0,i_,1
  for _ in range(d_):i4_+=(t_%3)*m4_;t_//=3;m4_*=4
  out_.append(v_[i4_])
 r_=tuple(out_);_P3C[v_]=r_;return r_
def _factor_stats(ds_,nodes_):
 c1_,c2_,c5_,nl_,md_={},{},{},0,Fr(0)
 while ds_!=0:
  (d_,v_),ds_=nodes_[ds_];w3_=_proj3(d_,v_)
  if d_==1:c1_[w3_]=c1_.get(w3_,0)+1
  elif d_==2:c2_[w3_]=c2_.get(w3_,0)+1
  elif d_==5:c5_[w3_]=c5_.get(w3_,0)+1
  else:raise AssertionError(d_)
  nl_+=d_;md_+=Fr(sum(w3_),3**d_)
 return nl_,c1_,c2_,c5_,md_
_HH_SLOTS=("p0","p1","p2","rp0","rp1","rp2","ep0","ep1","ep2","m0","m1","m2","rm0","rm1","rm2","em0","em1","em2")
_TAGS_2Y=[f"e{i_}a"for i_ in range(63,-1,-1)]+[f"e{i_}b"for i_ in range(63,-1,-1)]
def _hit_delta_1d_safe_pass(lo_,lo_b_,loop_taken_,tags_):
 cold_roots_=[_blmap[f"hh{s_}_{t_}"]for t_ in tags_ for s_ in _HH_SLOTS]
 dp_b_,dp_di_,nodes_,_align=_bwd_dag([lo_,lo_b_]+cold_roots_,loop_taken=loop_taken_)
 b2y_,st2y_=dp_b_[lo_],_factor_stats(dp_di_[lo_],nodes_);b1y_,st1y_=dp_b_[lo_b_],_factor_stats(dp_di_[lo_b_],nodes_);hot_hits_,seen_,q_={},bytearray(_n_leaf),[lo_,lo_b_]
 bi_get=_base_info.get;bne1b_=_bne1b
 while q_:
  u_=q_.pop()
  if seen_[u_] or u_ in _epi_starts:continue
  seen_[u_]=1;op_,a_=code_leaf[u_]
  if op_=="cbnz"and a_[0]=="x20":hot_hits_.setdefault(a_[1],[]).append((u_,u_+1,0))
  elif op_=="cbz"and a_[0]=="x20":hot_hits_.setdefault(code_leaf[u_+1][1][0],[]).append((u_,_blmap[a_[1]],1))
  if loop_taken_ and u_ in bne1b_:continue
  inf_=bi_get(u_)
  if inf_ is None:q_.append(_bb_next[u_])
  elif inf_[0]=="step1":q_.append(inf_[1])
  elif inf_[0]in("cbhi","cbhs"):q_.append(inf_[1]);q_.append(inf_[2])
 tot_num_,max_d_=0,0
 for t_ in tags_:
  for s_ in _HH_SLOTS:
   h_=f"hh{s_}_{t_}";assert h_ in hot_hits_;hp_=_blmap[h_];bh_,dsh_=dp_b_[hp_],dp_di_[hp_];wd_=None
   for u_,mpc_,hex_ in hot_hits_[h_]:
    bm_,dsm_=dp_b_[mpc_],dp_di_[mpc_]
    if dsh_==dsm_:d_=(bh_+hex_)-bm_
    else:d1_,d2_,vh_,vm_,_=_align(dsh_,dsm_);assert d1_==d2_ and d1_<=5;d_=max((bh_+hex_+x)-(bm_+y)for x,y in zip(vh_,vm_))
    wd_=d_ if wd_ is None else max(wd_,d_)
   max_d_=max(max_d_,wd_);tot_num_+=wd_
 del dp_b_,dp_di_,nodes_,hot_hits_,seen_;return b2y_,st2y_,b1y_,st1y_,Fr(tot_num_,18*len(tags_)),max_d_


def run_ct_branchless_tests(code_sf, lbl_sf):
    """Static zero-branch and dynamic fixed-trace verification of GEN_MUL *_ct routines in secp_fe.s."""
    b_ops = {'b', 'bl', 'br', 'blr', 'cbz', 'cbnz', 'tbz', 'tbnz', 'cbhs', 'cbhi', 'cbeq', 'cbne', 'cblt', 'cbge'}
    want_n = {'fe_mul_f': 99, 'fe_mul_ct': 95, 'fe_mul_nc_ct': 92, 'fadd_ct': 18, 'fsub_ct': 10, 'red_ct': 9}
    for fn, wn in want_n.items():
        pc = lbl_sf[fn][0]; n = 0
        while True:
            op, _ = code_sf[pc]; n += 1
            if op == 'ret': break
            assert op not in b_ops and not op.startswith('b.'), (fn, op)
            pc += 1
        assert n == wn, (fn, n, wn)
    _p, _c0 = cert.p, cert.C0
    _rng = random.Random(20261123)
    def pk(v): return [(v >> (64 * i)) & M64 for i in range(4)]
    def up(r, ks): return sum(r[k] << (64 * i) for i, k in enumerate(ks))
    edges = [0, 1, _c0 - 1, _c0, (1 << 64) - 1, _p - _c0, _p - 1]
    vecs_c = edges + [_rng.randrange(_p) for _ in range(3)]
    vecs_256 = [0, 1, _c0, _p - _c0, _p - 1, _p, _p + _c0 - 1, (1 << 256) - 1] + [_rng.randrange(1 << 256) for _ in range(2)]
    for a in vecs_256:
        la = pk(a); r = {'x4': _c0, 'x10': la[0], 'x11': la[1], 'x12': la[2], 'x13': la[3], 'x30': SNT}
        assert a64.a64_run(code_sf, lbl_sf, 'red_ct', r, {}, out_regs=r) == 9
        g = up(r, ('x10', 'x11', 'x12', 'x13'))
        assert 0 <= g < _p and g == a % _p
    for a in vecs_c:
        for b in vecs_c:
            la, lb = pk(a), pk(b)
            ra = {'x4': _c0, 'x10': la[0], 'x11': la[1], 'x12': la[2], 'x13': la[3], 'x14': lb[0], 'x15': lb[1], 'x16': lb[2], 'x17': lb[3], 'x30': SNT}
            assert a64.a64_run(code_sf, lbl_sf, 'fadd_ct', ra, {}, out_regs=ra) == 18
            ga = up(ra, ('x10', 'x11', 'x12', 'x13')); assert 0 <= ga < _p and ga == (a + b) % _p
            rs = {'x4': _c0, 'x10': la[0], 'x11': la[1], 'x12': la[2], 'x13': la[3], 'x14': lb[0], 'x15': lb[1], 'x16': lb[2], 'x17': lb[3], 'x30': SNT}
            assert a64.a64_run(code_sf, lbl_sf, 'fsub_ct', rs, {}, out_regs=rs) == 10
            gs = up(rs, ('x10', 'x11', 'x12', 'x13')); assert 0 <= gs < _p and gs == (a - b) % _p
    for a in vecs_256:
        for b in vecs_256:
            la, lb = pk(a), pk(b); m = {0x1000 + 8 * i: lb[i] for i in range(4)}
            rm = {'x2': 0x1000, 'x4': _c0, 'x10': la[0], 'x11': la[1], 'x12': la[2], 'x13': la[3], 'x30': SNT}
            assert a64.a64_run(code_sf, lbl_sf, 'fe_mul_ct', rm, m, out_regs=rm) == 95
            gm = up(rm, ('x10', 'x11', 'x12', 'x13')); assert 0 <= gm < _p and gm == (a * b) % _p
            rn = {'x2': 0x1000, 'x4': _c0, 'x10': la[0], 'x11': la[1], 'x12': la[2], 'x13': la[3], 'x30': SNT}
            assert a64.a64_run(code_sf, lbl_sf, 'fe_mul_nc_ct', rn, m, out_regs=rn) == 92
            gn = up(rn, ('x10', 'x11', 'x12', 'x13')); assert 0 <= gn < (1 << 256) and gn % _p == (a * b) % _p
    return True
