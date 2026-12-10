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
    # 2. SQ_M2 via tbld_sq_m2 (16x-unrolled + tail, <= 6.125 insns/row <= 7 charged; carry-wrap boundary test!)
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
    # Explicit carry-across-2^256 boundary test for tbld_sq_m2 + exact instruction-count check for tbld_sq_m0/m2:
    _m_t = (1 << 26) - 1; _p2_t = ((1 << 90) // _m_t) - 2
    _pr_t = (_m_t * _p2_t) << 166
    _out_t = _rt_run(_rt_route, 'tbld_sq_m2', {},
                     dict(x0=cert.SQ_M2_DATA_LO, x1=(_pr_t >> 256) * cert.C0, x2=(_pr_t >> 128) & M64,
                          x3=(_pr_t >> 192) & M64, x4=_m_t << 38, x5=17),
                     cert.SQ_M2_DATA_LO, cert.SQ_M2_DATA_LO + cert.SQ_M2_DATA_BYTES)
    for _j in range(17):
        _prj = (_m_t * (_p2_t + _j)) << 166; _ra = cert.SQ_M2_DATA_LO + 64 * _j
        assert (_out_t[_ra], _out_t[_ra + 8], _out_t[_ra + 16], _out_t[_ra + 24],
                _out_t[_ra + 32], _out_t[_ra + 40], _out_t[_ra + 48], _out_t[_ra + 56]) == (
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
        def __setitem__(self, a, v):
            super().__setitem__(a, v)
            if a == _YT_BLATCH + 8: self.b_latched = (super().__getitem__(_YT_BLATCH), v)
        def __getitem__(self, a):
            if a == _YT_BMETA:
                sub_ = (self.b_latched[0] >> 9) & 0x3ff
                return ((1 << 63) - (1 << 25) + self.sub_counts.get(sub_, 0)) & M64
            if a == _YT_BMETA + 8:
                sub_ = (self.b_latched[0] >> 9) & 0x3ff
                return (1 << 63) | ((self.k_tag + 1) if sub_ == self.bad_sub else self.k_tag)
            return super().__getitem__(a)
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
    def _yt_run(cd_, lb_, ym_, x0_=9, lim_=2000000):
        return a64.a64_run(cd_, lb_, "yconsume", {"x0": x0_, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT}, ym_, ls64=_YT_LS64, limit=lim_)
    ymem, thresh128 = _init_ymem({0: 4, 5: 2, 1023: 3}, M64, 0)
    for _sb_t in (0, 5, 1023):
        for _wi_t in range(120): ymem[G_SUB_CONST + _sb_t * 2048 + 320 + 8 * _wi_t] = (0xABCD0000 + (_sb_t << 8) + _wi_t)
    for _wi_t in range(120): ymem[G34_SCRATCH_K6 + 2432 + 8 * _wi_t] = 0xDEADBEEFCAFEBABE
    c_ychunk_run = _yt_run(code_yt_test, lbl_yt_test, ymem, (0x55 << 19) | 9)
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
        return _yt_run(_c_yt_m, _l_yt_m, ym_, 9, 5000000)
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
    return ymem, c_ychunk_run, c_ychunk_skip, ychunk_bad_tag_trapped

def sq_leaf_decoder_controls():
    """Leaf adder alias agrees with the CPU-keyed SQ window, including poisoned spare words."""
    _rng = random.Random(SEED ^ 0x5A5A)
    _cases = [0, 1, (1 << 64) - 1, 1 << 115, (1 << 115) - 1,
              1 << 140, (1 << 141) - 1, 1 << 141, (1 << 255) - 1,
              p - 1, p - 2, (1 << 256) - 1]
    _cases.extend(_rng.getrandbits(256) for _ in range(512))
    _reads = ((0, 64), (64, 8), (72, 8), (80, 8), (88, 8))
    for _z in _cases:
        _w = [(_z >> (64 * j)) & M64 for j in range(4)]
        _s = ((_z & mask(128)) + (_z >> 141)) & mask(116)
        _cpu = DirectHomeMem({})
        _ali = DirectHomeMem({})
        _cpu.st64b(SQ_T0_BASE, _w + [_s & M64, _s >> 64, 0, 0])
        _ali.st64b(SQ_LEAF_BASE, _w + [_rng.getrandbits(64), _rng.getrandbits(64), 0, 0])
        assert _cpu.latch_sq == _ali.latch_sq
        for _off, _n in _reads:
            _a = SQ_T0_BASE + _off; _b = SQ_LEAF_BASE + _off
            assert _cpu._sq_target(_a) == _ali._sq_target(_b)
            if _n == 64:
                assert _cpu.ld64b(_a) == _ali.ld64b(_b)
            else:
                assert _cpu[_a] == _ali[_b]
        # The alias and generic paths request the same four physical table rows.
        assert _cpu.lds == _ali.lds and _cpu.nreads == _ali.nreads
    _bad = (
        (SQ_LEAF_BASE + 8, "unaligned ST64B"),
        (SQ_LEAF_BASE + 64, "illegal ST64B SQ"),
        (SQ_LEAF_BASE + 192, "illegal ST64B SQ"),
    )
    for _addr, _msg in _bad:
        try: DirectHomeMem({}).st64b(_addr, [1] * 8)
        except AssertionError as _exc: assert _msg in str(_exc)
        else: raise AssertionError((hex(_addr), "ST64B unexpectedly accepted"))
    try: DirectHomeMem({})[SQ_LEAF_BASE + 8] = 1
    except AssertionError as _exc: assert "illegal SQ latch scalar write" in str(_exc)
    else: raise AssertionError("scalar SQ alias write unexpectedly accepted")
    try: DirectHomeMem({}).ld64b(SQ_LEAF_BASE + 96)
    except AssertionError as _exc: assert "out-of-window SQ read" in str(_exc)
    else: raise AssertionError("out-of-window SQ alias read unexpectedly accepted")
    return len(_cases)
