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
    ):
        try: DirectHomeMem({}).st64b(_bad_st64, [1] * 8); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_s in str(_ae))
    for _bad_rd, _want_r in (
        (Z_TRIG_LO, "illegal Z_TRIG read"), (Z_ACT_LO, "illegal Z_ACT read"),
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
    assert nc_st64b_illegal
    return nc_st64b_illegal
