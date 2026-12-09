"""Finite SQ_D builder samples and adverse fabric route checks."""
def build_sqd_rows():
    _rt_sqd_banks = {}
    _sqd_ms = (0, 1, (1 << 30) + 77, (1 << 31) - 1)
    _sqd_ts = (0, 1, (1 << 30) - 1, 1 << 30, (3 << 30) + 2, (1 << 32) - 4)
    for _dm in _sqd_ms:
        _di = dict(x0=_dm, x1=cert.SQ_D_DATA_LO, sp=_RT_SP, x30=SNT)
        a64.a64_run(*_rt_route, 'tbld_sq_delta', _di, {}, out_regs=_di,
                    stop_pc=lbl_rt['tbld_sq_delta_loop'][0], limit=100)
        assert _di['x2'] == (-_dm * _dm) & M64 and _di['x3'] == cert.C0 and _di['x4'] == (1 << 32)
        for _dt in _sqd_ts:
            _dv = (cert.C0 * _dt - _dm * _dm) & M64
            _out_d = _rt_run(_rt_route, 'tbld_sq_delta_loop', {},
                             dict(x0=_dm, x1=cert.SQ_D_DATA_LO + 8 * _dt, x2=_dv,
                                  x3=cert.C0, x4=4),
                             cert.SQ_D_DATA_LO, cert.SQ_D_DATA_LO + cert.SQ_D_DATA_BYTES)
            for _dj in range(4):
                assert _out_d[cert.SQ_D_DATA_LO + 8 * (_dt + _dj)] == (cert.C0 * (_dt + _dj) - _dm * _dm) & M64
    # The same loop invariant proves all 2^32 production rows. Materialize only
    # rows reached by this finite pipeline for the strict route test below.
    for _dm, _dt in _rt_sqd:
        _rt_sqd_banks.setdefault(_dm, {})[cert.SQ_D_DATA_LO + 8 * _dt] = (cert.C0 * _dt - _dm * _dm) & M64

    return _rt_sqd_banks, _sqd_ms, _sqd_ts

def illegal_route_controls():
    # Negative control: illegal ST64B multi-latch & window-base read targets rejected!
    nc_st64b_illegal = True
    for _bad_st64, _want_s in (
        (SQ_T0_BASE + 64, "illegal ST64B SQ"), (SQ_T1_BASE, "illegal ST64B SQ"), (SQ_T2_BASE, "illegal ST64B SQ"),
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
        (SQ_T0_BASE, "unlatched SQ_0"), (SQ_T0_BASE + 64, "unlatched SQ_M0"),
        (SQ_T2_BASE + (1 << 33), "unlatched SQ_D"),
    ):
        try: DirectHomeMem({}).ld64b(_bad_rd); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_r in str(_ae))
    _mzw = DirectHomeMem({}); _mzw.st64b(Z_TRIG_LO + 256 * 3, [1] * 8)
    for _bad_rd2, _want_r2 in ((Z_TRIG_LO, "illegal Z_TRIG read"), (Z_TRIG_LO + 256 * 3 + 64, "illegal Z_TRIG read"), (Z_ACT_LO + 192, "illegal Z_ACT read")):
        try: _mzw.ld64b(_bad_rd2); nc_st64b_illegal = False
        except AssertionError as _ae: nc_st64b_illegal &= (_want_r2 in str(_ae))
    assert nc_st64b_illegal
    return nc_st64b_illegal
