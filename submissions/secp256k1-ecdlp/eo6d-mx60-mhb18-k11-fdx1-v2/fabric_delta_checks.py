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
    for _lt, _row in sorted(_rt_sqm2):
        _m = _lt >> 40; _p2_hi = _lt & mask(40); _r0 = _row & ~15
        _p2_0 = (_p2_hi << 50) | _r0; _pr0 = (_m * _p2_0) << 166
        _dst0 = cert.SQ_M2_DATA_LO + (_r0 << 6); _dst_row = cert.SQ_M2_DATA_LO + (_row << 6)
        _out = _rt_run(_rt_route, 'tbld_sq_m2', {},
                       dict(x0=_dst0, x1=(_pr0 >> 256) * cert.C0, x2=(_pr0 >> 128) & M64,
                            x3=(_pr0 >> 192) & M64, x4=_m << 38, x5=16),
                       cert.SQ_M2_DATA_LO, cert.SQ_M2_DATA_LO + cert.SQ_M2_DATA_BYTES)
        _rt_copy_strict(_out, _dst_row, 64, _rt_sqm2_banks.setdefault(_lt, {}))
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
                SQ_T0_BASE + 192, (_prj >> 256) * cert.C0, (_prj >> 128) & M64, (_prj >> 192) & M64, 0, 0, 0, 0)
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
        (Z_TRIG_LO + 64, "illegal ST64B Z_TRIG"), (Z_ACT_LO, "illegal ST64B multi-latch"), (Z_ACT_LO + 256, "illegal ST64B multi-latch"),
        (sub_base(300), "illegal ST64B multi-latch"),
        (T_LATCH_BASE + 8, "unaligned ST64B"), (T_LATCH_END - 8, "unaligned ST64B"), (T_LATCH_END, "out-of-range store"),
        (H_ACT_0 + 64, "illegal ST64B H_ACT"), (H_ACT_1 + 64, "illegal ST64B H_ACT"), (H_ACT_2 + 64, "illegal ST64B H_ACT"),
    ):
        try: DirectHomeMem({}).st64b(_bad_st64, [1] * 8); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_s in str(_ae))
    for _bad_rd, _want_r in (
        (Z_TRIG_LO, "illegal Z_TRIG read"), (Z_ACT_LO, "illegal Z_ACT read"),
        (H_ACT_0, "illegal read from H_ACT"), (H_ACT_0 + 8, "H_ACT access without latched h_bkt"), (H_ACT_1, "illegal read from H_ACT"),
        (SQ_T0_BASE, "unlatched SQ_M2"), (SQ_T0_BASE + 64, "unlatched SQ_M0"),
        (SQ_T0_BASE + 80, "unlatched SQ_M1"), (SQ_T0_BASE + 192, "unlatched SQ_0"),
        (SQ_T1_BASE, "unlatched SQ_1"), (SQ_T2_BASE, "unlatched SQ_2"),
    ):
        try: DirectHomeMem({}).ld64b(_bad_rd); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_r in str(_ae))
    _mzw = DirectHomeMem({}); _mzw.st64b(Z_TRIG_LO + 256 * 3, [1] * 8)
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
        def ld64b(self, a, _dg=dict.get):
            return (_dg(self, a, 0), _dg(self, a + 8, 0), _dg(self, a + 16, 0), _dg(self, a + 24, 0), _dg(self, a + 32, 0), _dg(self, a + 40, 0), _dg(self, a + 48, 0), _dg(self, a + 56, 0))
        def st64b(self, a, w, _ds=dict.__setitem__):
            _ds(self, a, w[0]); _ds(self, a + 8, w[1]); _ds(self, a + 16, w[2]); _ds(self, a + 24, w[3]); _ds(self, a + 32, w[4]); _ds(self, a + 40, w[5]); _ds(self, a + 48, w[6]); _ds(self, a + 56, w[7])
        def __setitem__(self, a, v, _ds=dict.__setitem__, _bl8=_YT_BLATCH + 8, _bl0=_YT_BLATCH):
            _ds(self, a, v)
            if a == _bl8: self.b_latched = (dict.__getitem__(self, _bl0), v)
        def __getitem__(self, a, _dg=dict.__getitem__, _bm0=_YT_BMETA, _bm8=_YT_BMETA + 8):
            if a < 864691128455135232: return _dg(self, a)
            if a == _bm0:
                sub_ = (self.b_latched[0] >> 9) & 0x3ff
                return ((1 << 63) - (1 << 25) + self.sub_counts.get(sub_, 0)) & M64
            if a == _bm8:
                sub_ = (self.b_latched[0] >> 9) & 0x3ff
                return (1 << 63) | ((self.k_tag + 1) if sub_ == self.bad_sub else self.k_tag)
            return _dg(self, a)
        def __missing__(self, a): return 0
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
    def _yt_run(cd_, lb_, ym_, x0_=(1 << 52) | 9, lim_=2000000):
        return a64.a64_run(cd_, lb_, "yconsume", {"x0": x0_, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT}, ym_, ls64=_YT_LS64, limit=lim_)
    ymem, thresh128 = _init_ymem({0: 4, 5: 2, 1023: 3}, M64, 0)
    for _sb_t in (0, 5, 1023):
        for _wi_t in range(120): ymem[G_SUB_CONST + _sb_t * 2048 + 320 + 8 * _wi_t] = (0xABCD0000 + (_sb_t << 8) + _wi_t)
    for _wi_t in range(120): ymem[G34_SCRATCH_K6 + 2432 + 8 * _wi_t] = 0xDEADBEEFCAFEBABE
    c_ychunk_run = _yt_run(code_yt_test, lbl_yt_test, ymem, (((1 << 33) | 0x55) << 19) | 9)
    assert ymem[ys_base + 360] == 3 and ymem[ys_base + 368] == 1 and ymem[ys_base + 352] == 3
    assert ymem[ys_base + 192] == 5 and ymem[ys_base + 200] == 1
    assert ymem[ys_base + 320] == 60 * 3 and ymem[ys_base + 328] == Y_VIEW + 768
    assert ymem[ys_base + 336] == (0x2a00_0000_0000 + ((2 * 1023 + 1) << 31)) - 640 * 3
    assert ymem[ys_base + 344] == G_SUB_CONST + 1023 * 2048
    assert ymem[ys_base + 376] == 0x1234567800000000 and ymem[ys_base + 384] == 0x2a00_8000_0000
    assert all(ymem[G34_SCRATCH_K6 + 2432 + 8 * _wi_t] == (0xABCD0000 + _wi_t) for _wi_t in range(120))
    assert ymem[(34 << 40) + 0x7120000] == 17
    for _s_ch in (0, 1023):
        _ym_ch, _ = _init_ymem({_s_ch: cert.CH}, 0, 0); _yt_run(code_yt_test, lbl_yt_test, _ym_ch)
        _anc = (42 << 40) + ((2 * _s_ch + 1) << 31); _lo_ch = _anc - 640 * cert.CH
        assert _ym_ch[ys_base + 336] == _lo_ch >= (42 << 40) + (_s_ch << 32) and _ym_ch[ys_base + 384] == _anc < (46 << 40)
        assert ((_lo_ch >> 31) & 1) == 0 and (((_anc - 640) >> 31) & 1) == 0 and ((_anc >> 31) & 1) == 1
    ym_split, _ = _init_ymem({0: 1500000, 1: 1500000}, 0, 0)
    _yt_run(code_yt_test, lbl_yt_test, ym_split)
    assert ym_split[ys_base + 360] == 2 and ym_split[ys_base + 368] == 2 and ym_split[ys_base + 352] == 2
    _stub_min = ".text\nsm_f:\nmov x0,#0\nret\nsm_i:\nret\nsm_b:\nmov x5,#0\nret\n"
    _c_yt_m, _l_yt_m = a64.a64_load((K / "ytransport.s").read_text() + "\n" + _stub_min)
    def _meas_yt(sc_):
        ym_, _ = _init_ymem(sc_, 0, 0)
        ym_[ys_base + 64], ym_[ys_base + 72], ym_[ys_base + 80] = _l_yt_m["sm_f"][0], _l_yt_m["sm_i"][0], _l_yt_m["sm_b"][0]
        return _yt_run(_c_yt_m, _l_yt_m, ym_, (1 << 52) | 9, 5000000)
    _drv_1chk = _meas_yt({i: 1 for i in range(1024)}) - (1024 * 4 + 1)
    _drv_split = _meas_yt({0: 2500000, **{i: 1 for i in range(1, 1024)}}) - (1025 * 4 + 2) - _drv_1chk
    _drv_bnd = _meas_yt({i: 2049 for i in range(1024)}) - (1024 * 4 + 2) - _drv_1chk
    _chk_drv_cap = cert.CHUNK_FIXED - int(cert.FB_FIX) - cert.INV
    assert _drv_1chk + 22 <= _chk_drv_cap + cert.N_SUB * (cert.SUB_OVERHEAD - int(cert.FB_FIX)), (_drv_1chk, _chk_drv_cap)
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
    # Phase-3 s_hi < 2^33 slice filter: s_hi = 2^33 - 1 skips in exact 5 insns (0 fwd/inv/bwd calls) and publishes k at [x2]; s_hi = 2^33 executes normally!
    ym_lo, _ = _init_ymem({0: 4}, 0, 0)
    c_yslice_skip = _yt_run(code_yt_test, lbl_yt_test, ym_lo, (((1 << 33) - 1) << 19) | 9)
    assert c_yslice_skip == 5 and ym_lo[ys_base + 360] == 0 and ym_lo[ys_base + 368] == 0 and ym_lo[ys_base + 352] == 0 and ym_lo[(34 << 40) + 0x7120000] == 17
    ym_hi, _ = _init_ymem({0: 4}, 0, 0)
    _yt_run(code_yt_test, lbl_yt_test, ym_hi, ((1 << 33) << 19) | 9)
    assert ym_hi[ys_base + 360] == 1 and ym_hi[ys_base + 368] == 1 and ym_hi[ys_base + 352] == 1 and ym_hi[(34 << 40) + 0x7120000] == 17
    return ymem, c_ychunk_run, c_ychunk_skip, ychunk_bad_tag_trapped, c_yslice_skip

def run_split3_c1b_tests(lt_src):
    _s3_drv = lt_src[:lt_src.index(".globl fwd")] + "\n.text\nt_s3:\nSPLIT3_BODY 320,336,s3t\nt_s3_end:\nret\nSHX_FIX_S3_BLK s3t\nSPLIT3_SLOW_SHARED\nt_c1b:\nC1B_FS_NB_PRE 512,c1bt,x2,x8\nc1b_ok_c1bt:\nt_c1b_end:\nret\nC1B_SHX_FIX_BLK c1bt\n"
    _c_s3, _l_s3 = a64.a64_load(_s3_drv)
    def _run_s3_case(V_, A_, B_, C_):
        _m = dd(int); _x29_ = 0x5100000
        put(_m, _x29_ + 320, V_); put(_m, _x29_ + 352, C_)
        _rr = {"x0": C0, "x29": _x29_, "sp": 0x5000000, "x30": SNT,
               "x16": A_ & M64, "x17": (A_ >> 64) & M64, "x18": (A_ >> 128) & M64, "x19": (A_ >> 192) & M64,
               "x20": B_ & M64, "x21": (B_ >> 64) & M64, "x22": (B_ >> 128) & M64, "x23": (B_ >> 192) & M64}
        _cnt = a64.a64_run(_c_s3, _l_s3, "t_s3", _rr, _m, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), stop_pc=_l_s3["t_s3_end"][0], out_regs=_rr)
        _o1 = sum(_m[_x29_ + 256 + 8 * i] << (64 * i) for i in range(4))
        _o2 = sum(_m[_x29_ + 288 + 8 * i] << (64 * i) for i in range(4))
        _o3 = _rr["x16"] | (_rr["x17"] << 64) | (_rr["x5"] << 128) | (_rr["x6"] << 192)
        assert _o1 % p == (V_ * A_) % p and _o2 % p == (V_ * B_) % p and _o3 % p == (V_ * C_) % p
        return _cnt, _m[(34 << 40) + 0x7000000] // C0
    _v3m = (-pow(C0, -1, 1 << 64)) & M64
    _mk4 = lambda w0, w1, w2, w3: w0 | (w1 << 64) | (w2 << 128) | (w3 << 192)
    _s3_cnts = [
        _run_s3_case(0x123456789abcdef0123456789abcdef, 7, 11, 13),
        _run_s3_case(_mk4(M64, 1, 1, 1 << 63), 7, 11, 13),
        _run_s3_case(_mk4(1, 1, 1 << 63, _v3m), 7, 11, 13),
        _run_s3_case(_mk4(1, 1 << 63, _v3m, 0), 7, 11, 13),
        _run_s3_case(_mk4(1, 1 << 63, _v3m, _v3m), 7, 11, 13),
        _run_s3_case(_mk4(M64, 1 << 63, _v3m, _v3m), 7, 11, 13),
    ]
    assert _s3_cnts == [(230, 0), (246, 1), (246, 1), (248, 1), (251, 2), (256, 3)], _s3_cnts
    assert all(c_ <= 230 + f_ * cert.FIX_EXTRA["SHX"] for c_, f_ in _s3_cnts), _s3_cnts
    _mc1 = dd(int); _x29_ = 0x5100000; _Ay_ = (1 << 255) | M64; _Ax_ = 100; _invP_ = 17
    put(_mc1, 0x5200000, _Ay_); put(_mc1, _x29_ + 512 + 16, _Ax_); put(_mc1, 0x5300000, _invP_)
    _r1c = {"x0": C0, "x10": 0x5300000, "x19": 0x5200000, "x29": _x29_, "sp": 0x5000000, "x30": SNT}
    a64.a64_run(_c_s3, _l_s3, "t_c1b", _r1c, _mc1, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), stop_pc=_l_s3["t_c1b_end"][0], out_regs=_r1c)
    _shx1_out = _r1c["x28"] | (_r1c["x20"] << 64) | (_r1c["x21"] << 128) | (_r1c["x22"] << 192)
    assert _shx1_out % p == (((_Ay_ - _Ax_) << 64) % p) and _mc1[(34 << 40) + 0x7000000] == C0
    return True, True


def _bwd_dag(hot_roots_,cold_roots_,loop_taken=False):
 n_code_=_n_leaf;color_=bytearray(n_code_);order_=_arr.array("I")
 for e_ in _epi_starts:color_[e_]=2
 _lo_cold=_lo_cold0;_lo_bwd=_blmap["bwd"];lo_min_=hot_roots_[0]
 bb_next_=_bb_next;ek_=_cfg_ek;e1_=_cfg_e1;e2_=_cfg_e2;hcb_=_hot_cb;hcb_get=hcb_.get
 ord_app=order_.append;hot_hits_={}
 for phase_,rts_ in ((True,hot_roots_),(False,cold_roots_)):
  stk_=list(rts_);stk_pop=stk_.pop;stk_app=stk_.append
  while stk_:
   u_=stk_pop()
   if u_<0:u_=~u_;color_[u_]=2;ord_app(u_);continue
   cu_=color_[u_]
   if cu_==2:continue
   assert cu_==0,f"cycle at {u_}"
   assert(_lo_cold<=u_<n_code_ and not(_lo_bwd<=u_<lo_min_)),u_
   color_[u_]=1;stk_app(~u_)
   if phase_:
    hc_=hcb_get(u_)
    if hc_ is not None:hot_hits_.setdefault(hc_[0],[]).append((u_,hc_[1],hc_[2]))
   k_=ek_[u_]
   if k_==0:
    v_=bb_next_[u_]
    assert(_lo_cold<=v_-1<n_code_ and not(_lo_bwd<=v_-1<lo_min_)),v_-1
    cv_=color_[v_];assert cv_!=1
    if cv_==0:stk_app(v_)
   elif k_==1:
    v_=e1_[u_];cv_=color_[v_];assert cv_!=1
    if cv_==0:stk_app(v_)
   elif k_==2 or k_==3:
    v1_=e2_[u_];cv1_=color_[v1_];assert cv1_!=1
    if cv1_==0:stk_app(v1_)
    v2_=e1_[u_];cv2_=color_[v2_];assert cv2_!=1
    if cv2_==0:stk_app(v2_)
   elif k_==5:
    if not loop_taken:
     v_=bb_next_[u_]
     assert(_lo_cold<=v_-1<n_code_ and not(_lo_bwd<=v_-1<lo_min_)),v_-1
     cv_=color_[v_];assert cv_!=1
     if cv_==0:stk_app(v_)
 del color_
 dp_b_=_arr.array("i",[-1])*n_code_;dp_di_=_arr.array("I",[0])*n_code_;nodes_=[None];_hi={};_ci={}
 hi_get=_hi.get;ci_get=_ci.get;n_app=nodes_.append
 def _cons(h_,ti_):
  hi_=hi_get(h_)
  if hi_ is None:hi_=len(_hi);_hi[h_]=hi_
  ck_=(hi_,ti_);ni_=ci_get(ck_)
  if ni_ is None:ni_=len(nodes_);n_app((h_,ti_));_ci[ck_]=ni_
  return ni_
 def _tadd(va_,vb_):return vb_ if va_==(0,)else(va_ if vb_==(0,)else tuple(x+y for x in va_ for y in vb_))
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
  k_=ek_[pc_]
  if k_==0:
   v_=bb_next_[pc_];dp_b_[pc_]=dp_b_[v_]+(v_-pc_);dp_di_[pc_]=dp_di_[v_]
  elif k_==1:
   v_=e1_[pc_];dp_b_[pc_]=dp_b_[v_]+1;dp_di_[pc_]=dp_di_[v_]
  elif k_==2:
   f_,t_=e1_[pc_],e2_[pc_];bf_,df_=dp_b_[f_],dp_di_[f_];bt_,dt_=dp_b_[t_],dp_di_[t_];dp_b_[pc_]=bf_+1
   if df_==dt_:dp_di_[pc_]=_cons((-1,(0,bt_-bf_)),df_)
   else:d1_,d2_,va_,vb_,r_=_align(df_,dt_);assert d1_==d2_;dp_di_[pc_]=_cons((-(d1_+1),va_+tuple((bt_-bf_)+x for x in vb_)),r_)
  elif k_==3:
   f_,t_=e1_[pc_],e2_[pc_];bf_,df_=dp_b_[f_],dp_di_[f_];bt_,dt_=dp_b_[t_],dp_di_[t_]
   (kf_,vf_),rf_=nodes_[df_];(kt_,vt_),rt_=nodes_[dt_];assert kf_<0 and kt_<0;hf_,ht_=len(vf_)//2,len(vt_)//2
   v0_,v2a_,v1_,v2b_=vf_[:hf_],vf_[hf_:],vt_[:ht_],vt_[ht_:]
   if rf_==rt_:assert kf_==kt_;dtot_,rest_=-kf_,rf_;w0_,w2a_,w1_,w2b_=v0_,v2a_,v1_,v2b_
   else:d1_,d2_,vr1_,vr2_,rest_=_align(rf_,rt_);assert(-kf_)+d1_==(-kt_)+d2_;dtot_=(-kf_)+d1_;w0_,w2a_,w1_,w2b_=_tadd(v0_,vr1_),_tadd(v2a_,vr1_),_tadd(v1_,vr2_),_tadd(v2b_,vr2_)
   c0_=bf_+1+w0_[0];vals_=tuple((bf_+1+x)-c0_ for x in w0_)+tuple((bt_+1+x)-c0_ for x in w1_)+tuple((bf_+1+x)-c0_ for x in w2a_)+tuple((bt_+1+x)-c0_ for x in w2b_)
   dp_b_[pc_]=c0_;dp_di_[pc_]=_cons((dtot_,vals_),rest_)
  elif k_==4:dp_b_[pc_]=-1
  elif k_==5:
   if loop_taken:dp_b_[pc_]=1
   else:v_=bb_next_[pc_];dp_b_[pc_]=dp_b_[v_]+(v_-pc_);dp_di_[pc_]=dp_di_[v_]
 del order_,_ci,_hi;return dp_b_,dp_di_,nodes_,_align,hot_hits_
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
_TAGS_2Y=[f"e{i_}a"for i_ in range(59,-1,-1)]+[f"e{i_}b"for i_ in range(59,-1,-1)]
def _hit_delta_1d_safe_pass(lo_,lo_b_,loop_taken_,tags_):
 cold_roots_=[_blmap[f"hh{s_}_{t_}"]for t_ in tags_ for s_ in _HH_SLOTS]
 dp_b_,dp_di_,nodes_,_align,hot_hits_=_bwd_dag([lo_,lo_b_],cold_roots_,loop_taken=loop_taken_)
 b2y_,st2y_=dp_b_[lo_],_factor_stats(dp_di_[lo_],nodes_);b1y_,st1y_=dp_b_[lo_b_],_factor_stats(dp_di_[lo_b_],nodes_)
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
 del dp_b_,dp_di_,nodes_,hot_hits_;return b2y_,st2y_,b1y_,st1y_,Fr(tot_num_,18*len(tags_)),max_d_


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
