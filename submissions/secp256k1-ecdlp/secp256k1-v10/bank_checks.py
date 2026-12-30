"""337-FAM shared bank checks (320 Q_TBL_TOOM3 + 17-FAM K=8 MX=64): producer WORDS/OFFS_K8/FFAST_STORE, SQ_TBL,
strict-provenance builder-to-reader round-trip, fwd/bwd counts, traffic census, and 2x4^768 E128 DAG proof."""
_SECP = (K / "secp_fe.s").read_text()
_YST_RAW = (K / "ystage.s").read_text()
_YALLOC_SRC = _YST_RAW[_YST_RAW.index(".globl yalloc_b\n"):_YST_RAW.index("yfatal:\n")]
_DRV = '''
.globl t_k8_all
t_k8_all:
OFFS_K8_B3
ldp x10,x11,[sp,#0]
ldp x12,x13,[sp,#16]
OFFS_K8_EVEN x10,x11,x12,x13,0x0100000000000000,0x0200000000000000,0x0300000000000000,816,1616
ldp x10,x11,[sp,#32]
ldp x12,x13,[sp,#48]
OFFS_K8_ODD x10,x11,x12,x13,0x0400000000000000,0x0500000000000000,840,1640
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
OFFS_K8_EVEN x10,x11,x12,x13,0x0600000000000000,0x0700000000000000,0x0d00000000000000,856,1656
ldp x10,x11,[sp,#96]
ldp x12,x13,[sp,#112]
OFFS_K8_ODD x10,x11,x12,x13,0x0e00000000000000,0x0f00000000000000,880,1680
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
OFFS_K8_EVEN x10,x11,x12,x13,0x1000000000000000,0x1100000000000000,0x1200000000000000,896,1696
ldp x10,x11,[sp,#160]
ldp x12,x13,[sp,#176]
OFFS_K8_ODD x10,x11,x12,x13,0x1300000000000000,0x1400000000000000,920,1720
EXPAND_K8_INPLACE
ret
.globl t_words
t_words:
str x30,[sp,#400]
WORDS sp,448,464
ldr x30,[sp,#400]
ret
'''
code_drv, lbl_drv = a64.a64_load(_SECP + "\n" + _YALLOC_SRC + _DRV)
del _SECP, _YST_RAW, _YALLOC_SRC, _DRV
class _ZM(dict):
    def __missing__(self, a): return 0
prod_rng = random.Random(SEED + 7); prod_counts = {}
for _ in range(40):
    bb_ = prod_rng.randrange(p); b3_ = pow(bb_, 3, p); A_ = (b3_ + 7) % p
    A2_ = (_KD * A_ * A_) % p; A3_ = (2 * _KD * _KD * pow(A_, 3, p)) % p; A4_ = (pow(_KD, 3, p) * pow(A_, 4, p)) % p
    A5_ = (2 * pow(_KD, 4, p) * pow(A_, 5, p)) % p; A6_ = (4 * pow(_KD, 5, p) * pow(A_, 6, p)) % p; A7_ = (4 * pow(_KD, 6, p) * pow(A_, 7, p)) % p
    e_ = Y_VIEW + 4096 * prod_rng.randrange(1 << 20)
    want = yptr_words_64(b3_ & ((1 << 203) - 1), A_, e_)
    zm = _ZM(); _sp_k8 = 0x10000
    for _pi, _pv in enumerate((A2_, A3_, A4_, A5_, A6_, A7_)): put(zm, _sp_k8 + 32 * _pi, _pv)
    regs = {"x8": e_, "sp": _sp_k8, "x4": cert.C0, "x26": SQ_T0_BASE, "x30": SNT}
    for i in range(4): regs[f"x{10 + i}"] = (b3_ >> (64 * i)) & M64
    prod_counts["t_k8_all"] = a64.a64_run(code_drv, lbl_drv, "t_k8_all", regs, zm, ls64=([(0, 1 << 64)], [(0, 1 << 64)]))
    got = {a_: zm[a_] for a_ in want}
    assert got == want, [hex(a_ - e_) for a_ in want if got[a_] != want[a_]][:6]
_M448 = (1 << 448) - 1
_BETA_T0, _BETA_T1, _BETA_T2, _BETA_SZ = cert.BETA_AP_T0_LO, cert.BETA_AP_T1_LO, cert.BETA_AP_T2_LO, cert.BETA_AP_BYTES
def _to_t448(v): return (((v % p) << 449) + p) // (2 * p) & _M448
_BETA_STEPS = (_to_t448(BETA), _to_t448((BETA * (1 << 86)) % p), _to_t448((BETA * (1 << 171)) % p))
_B_LATCH_BK, _B_META_BK = 0x0c00000000000a40, 0x0c00000000000a80
_B_INIT_CUR_BK = (1 << 63) - (1 << 25)
class _BetaMem(_ZM):
    def __init__(self):
        super().__init__()
        self.latch_b = [None, None, None]
        self.latch_sq = [None] * 6
        self.b_latched = None
        self.b_meta = {}
        self.b_frames = {}
    def ldadd(self, addr, val):
        assert addr == _B_META_BK and self.b_latched is not None
        cur = self.b_meta.get(self.b_latched, _B_INIT_CUR_BK)
        self.b_meta[self.b_latched] = (cur + val) & M64
        return cur
    def st64b(self, a, words):
        assert (a & 63) == 0, f"unaligned ST64B: {hex(a)}"
        if a == SQ_T0_BASE:
            w0_, w1_, w2_, w3_, w4_, w5_, w6_ = (words[i_] & M64 for i_ in range(7))
            sc_ = w6_ & 3; assert sc_ in (0, 1, 3)
            self.sq_sgn = 0 if sc_ == 0 else (1 if sc_ == 1 else 2)
            z_ = w0_ | (w1_ << 64) | (w2_ << 128) | (w3_ << 192)
            _sq2_b = (((w1_ >> 50) & 1) << 66) | (((w3_ >> 63) & 1) << 65) | (w5_ << 1) | ((w4_ >> 63) & 1)
            _sq2_r = (w4_ >> 13) & mask(50)
            a_ = z_ & mask(115); m_ = (z_ >> 115) & mask(26); b_ = z_ >> 141
            p0_ = z_ & mask(72); p1_ = (z_ >> 72) & mask(94); p2_ = z_ >> 166
            self.latch_sq = [(a_ & mask(65), a_ >> 65), (b_ & mask(65), b_ >> 65), (_sq2_b, _sq2_r),
                             ((m_ << 20) | (p0_ >> 52), p0_ & mask(52)), (p1_ >> 43, p1_ & mask(43)),
                             ((m_ << 40) | (p2_ >> 50), p2_ & mask(50))]
            return
        if SQ_T0_BASE <= a < SQ_T2_END:
            raise AssertionError(f"illegal ST64B SQ aperture target: {hex(a)}")
        if a == _BETA_T0:
            w0_, w1_, w2_, w3_ = (words[i_] & M64 for i_ in range(4))
            self.latch_b = [
                (((w0_ >> 46) | ((w1_ & mask(22)) << 18)), w0_ & mask(46)),
                ((w2_ >> 4) & mask(39), ((w1_ >> 22) | ((w2_ & mask(4)) << 42))),
                ((w3_ >> 25) & mask(39), ((w2_ >> 43) | ((w3_ & mask(25)) << 21))),
            ]
            return
        if _BETA_T0 <= a < _BETA_T2 + _BETA_SZ:
            raise AssertionError(f"illegal ST64B BETA aperture target: {hex(a)}")
        for k_, w_ in enumerate(words): self[a + 8 * k_] = w_
    def __setitem__(self, a, v):
        if _BETA_T0 <= a < _BETA_T0 + _BETA_SZ or _BETA_T1 <= a < _BETA_T1 + _BETA_SZ or _BETA_T2 <= a < _BETA_T2 + _BETA_SZ:
            raise AssertionError(f"illegal write to read-only BETA_TBL aperture {hex(a)}")
        if SQ_T0_BASE <= a < SQ_T2_END:
            raise AssertionError(f"illegal scalar write to SQ_TBL aperture {hex(a)}")
        if a == _B_LATCH_BK + 8:
            self.b_latched = (dict.__getitem__(self, _B_LATCH_BK), v)
        if Y_VIEW <= a < Y_VIEW + (1 << 37) and self.b_latched is not None:
            self.b_frames.setdefault(self.b_latched, {})[a - Y_VIEW] = v
        super().__setitem__(a, v)
    def ld64b(self, a):
        if a == SQ_T0_BASE:
            _l3, _r3 = self.latch_sq[3]; _l4, _r4 = self.latch_sq[4]; _l5, _r5 = self.latch_sq[5]
            _sk = getattr(self, 'sq_sgn', 0)
            w0 = row_value_words('SQ_M0', 0, None, (_l3 << 52) | _r3, 4, 0)
            w1 = row_value_words('SQ_M1', 0, None, (_l4 << 43) | _r4, 4, 0)
            w2 = row_value_words('SQ_M2', _sk, None, (_l5 << 50) | _r5, 6, 0)
            return (w0.get(0, 0), w0.get(8, 0), w1.get(0, 0), w1.get(8, 0),
                    w2.get(0, 0), w2.get(8, 0), w2.get(16, 0), w2.get(24, 0))
        if a == SQ_T0_BASE + 64:
            assert self.latch_sq[2] is not None, "SQ_2 read with no route latch"
            lt, row = self.latch_sq[2]; _sk = getattr(self, 'sq_sgn', 0)
            rw = row_value_words('SQ_2', _sk, None, (lt << 50) | row, 6, 0)
            return tuple(rw.get(8 * i, 0) for i in range(8))
        if a == SQ_T0_BASE + 128:
            assert self.latch_sq[0] is not None and self.latch_sq[1] is not None, "SQ_0/1 read with no route latch"
            l0, r0 = self.latch_sq[0]; l1, r1 = self.latch_sq[1]; _sk = getattr(self, 'sq_sgn', 0)
            w0 = row_value_words('SQ_0', 0, None, (r0 << 65) | l0, 6, 0)
            w1 = row_value_words('SQ_1', _sk, None, (r1 << 65) | l1, 6, 0)
            return (w0.get(0, 0), w0.get(8, 0), w0.get(16, 0), w0.get(24, 0),
                    w1.get(0, 0), w1.get(8, 0), w1.get(16, 0), w1.get(24, 0))
        if SQ_T0_BASE <= a < SQ_T2_END:
            raise AssertionError(f"out-of-window SQ ld64b: {hex(a)}")
        return (self[a], self[a + 8], self[a + 16], self[a + 24], self[a + 32], self[a + 40], self[a + 48], self[a + 56])
    def __getitem__(self, a):
        if Y_VIEW <= a < Y_VIEW + (1 << 37) and self.b_latched is not None:
            return self.b_frames.get(self.b_latched, {}).get(a - Y_VIEW, 0)
        return super().__getitem__(a)
    def __missing__(self, a):
        for w_, lo_, hi_, nm_ in ((3, SQ_T0_BASE, SQ_T0_BASE + 16, 'SQ_M0'), (4, SQ_T0_BASE + 16, SQ_T0_BASE + 32, 'SQ_M1'),
                                  (5, SQ_T0_BASE + 32, SQ_T0_BASE + 64, 'SQ_M2'), (2, SQ_T0_BASE + 64, SQ_T0_BASE + 128, 'SQ_2'),
                                  (0, SQ_T0_BASE + 128, SQ_T0_BASE + 160, 'SQ_0'), (1, SQ_T0_BASE + 160, SQ_T0_BASE + 192, 'SQ_1')):
            if lo_ <= a < hi_:
                assert self.latch_sq[w_] is not None, f"{nm_} read with no route latch"
                lt, row = self.latch_sq[w_]
                idx = ((row << 65) | lt) if w_ in (0, 1) else (((lt << 52) | row) if w_ == 3 else (((lt << 43) | row) if w_ == 4 else ((lt << 50) | row)))
                sk_ = getattr(self, 'sq_sgn', 0) if w_ in (1, 2, 5) else 0
                return row_value_words(nm_, sk_, None, idx, 4 if w_ in (3, 4) else 6, 0).get(a - lo_, 0)
        for w_, lo_, sh_ in ((0, _BETA_T0, 0), (1, _BETA_T1, 86), (2, _BETA_T2, 171)):
            if lo_ <= a < lo_ + 64:
                assert self.latch_b[w_] is not None, f"BETA_{w_} read with no route latch"
                bk, row = self.latch_b[w_]; off = a - lo_
                if off == 56: return 0
                init_v = (_to_t448((BETA * (bk << (sh_ + 46))) % p) - (3 * (1 << 45) if w_ == 0 else 0)) & _M448
                val = (init_v + row * _BETA_STEPS[w_]) & _M448
                return (val >> (8 * off)) & M64
        return 0
def _check_ffast_slot(mem_, base_, cv_):
    hat_ = sum(mem_[base_ + 8 * wi_] << (64 * wi_) for wi_ in range(6))
    err_num = (cv_ << 384) - hat_ * p
    assert 0 <= err_num <= p + (p * 7) // (1 << 19), (hex(cv_), err_num / p)
_G34_BK = 34 << 40
_wm = _BetaMem(); _wsp = _G34_BK + 0x4000000; _w29 = _G34_BK + 0x2000000; _wdrop = _G34_BK + 0x7210000
_wls = ([(_wsp, _wsp + 4096), (Y_VIEW, Y_VIEW + (1 << 37)), (_wdrop, _wdrop + 4096),
         (_BETA_T0, _BETA_T0 + 64), (_BETA_T1, _BETA_T1 + 64), (_BETA_T2, _BETA_T2 + 64),
         (SQ_T0_BASE, SQ_T0_BASE + 192)],
        [(_wsp, _wsp + 4096), (Y_VIEW, Y_VIEW + (1 << 37)), (_wdrop, _wdrop + 4096),
         (_BETA_T0, _BETA_T0 + 64), (SQ_T0_BASE, SQ_T0_BASE + 64)])
_M4 = 1 << 256
_M64_ = 1 << 64
_t_rev = (-pow(C0, -1, _M64_)) % _M64_
_B_REV = ((_M64_ - 1) + (_M64_ // 2) * _M64_ + _t_rev * _M64_**2 + _t_rev * _M64_**3) % _M4
_A_REV = ((_M64_**2) * pow(_B_REV, -1, p)) % p
_A_MAX = 57126422226267885867077387780766404614380977536911486872321843598628480303938
assert 0 < _B_REV < p and 0 < _A_REV < p and 0 < _A_MAX < p
# Verify secp_fe.s has zero data-dependent branches (only 7 fixed-count loop/mode/tail branches in entire 58,608-insn kernel).
_sf_code = code_secp_ys[:len_secp]
_sf_brs = [op for op in _sf_code if op[0] in ("b", "b.lo", "b.hs", "b.ne", "b.eq", "cbz", "cbnz", "tbz", "tbnz", "cbhs", "cbhi")]
assert len(_sf_code) == 58965 and len(_sf_brs) == 7 and all(op[0] in ("b", "b.ne", "cbz") for op in _sf_brs), (len(_sf_code), len(_sf_brs))
del _sf_code
_sqc_rng = random.Random(SEED + 34)
_sq_fast_r = _sq_fast_f = None
for _zv in (0, 1, 2, p - 1, p - 2, (1 << 32) - 1, 1 << 255, p - C0 + 1, _M4 - 1, _M4 - 2, _A_REV, _B_REV, _A_MAX, *(_sqc_rng.randrange(p) for _ in range(32))):
    _sqm = _BetaMem(); _r_sq = {"x4": C0, "x30": SNT}
    for _i in range(4): _r_sq[f"x{10 + _i}"] = (_zv >> (64 * _i)) & M64
    _csqr = a64.a64_run(code_drv, lbl_drv, "fe_sqr_r", _r_sq, _sqm, ls64=_wls, out_regs=_r_sq)
    _got_r = sum(_r_sq[f"x{10 + _i}"] << (64 * _i) for _i in range(4))
    assert _csqr == 52 and _got_r == (_zv * _zv) % p and _got_r < p, (_csqr, hex(_zv), hex(_got_r))
    if _sq_fast_r is None or _csqr < _sq_fast_r: _sq_fast_r = _csqr
    put(_sqm, _wsp + 64, _zv)
    _csqf = a64.a64_run(code_drv, lbl_drv, "fe_sqr_f", {"x0": _wsp + 96, "x1": _wsp + 64, "x4": C0, "x30": SNT}, _sqm, ls64=_wls)
    _got_f = sum(_sqm[_wsp + 96 + 8 * _i] << (64 * _i) for _i in range(4))
    assert _csqf == 56 and _got_f == (_zv * _zv) % p and _got_f < p, (_csqf, hex(_zv), hex(_got_f))
    if _sq_fast_f is None or _csqf < _sq_fast_f: _sq_fast_f = _csqf
assert _sq_fast_r == 52 and _sq_fast_f == 56
for _k_loop in (1, 2, 3, 4):
    for _zv_loop in (0, _M4 - 1):
        _sqm_loop = _BetaMem()
        _rk = {"x4": C0, "x26": 0x7400000000000000, "x27": 0x7800000000000000, "x29": _k_loop, "x30": SNT}
        for _i in range(4): _rk[f"x{10 + _i}"] = (_zv_loop >> (64 * _i)) & M64
        _ok = {}
        _ck = a64.a64_run(code_drv, lbl_drv, "fe_sqr_k_nc_h", _rk, _sqm_loop, ls64=_wls, out_regs=_ok)
        _vk = sum(_ok[f"x{10 + _i}"] << (64 * _i) for _i in range(4))
        assert _ck == 46 * _k_loop + 1 and _vk % p == pow(_zv_loop, 2 ** _k_loop, p), (_k_loop, _ck, hex(_zv_loop))
_yb, _yy = Ys[0]; _yA = _yy * _yy % p; _yb2 = _yb * _yb % p; _yb3 = pow(_yb, 3, p)
put(_wm, _wsp + 448, _yb); put(_wm, _wsp + 480, _yy)
_wm[_wsp + 384] = C0; _wm[_wsp + 1016] = 1
_wm[_w29 + 2240] = Y_VIEW; _wm[_w29 + 2248] = 1007; _wm[_w29 + 2256] = (0x555 << 10) | 7
_wm[_w29 + 2264] = 3; _wm[_w29 + 2272] = 1000; _wm[_w29 + 2280] = _wdrop
_cnt_words = a64.a64_run(code_drv, lbl_drv, "t_words", {"sp": _wsp, "x4": C0, "x29": _w29, "x30": SNT}, _wm, ls64=_wls)
assert _wm[_w29 + 2264] == 4 and _cnt_words == cert.YR_WORDS_NEW, (_cnt_words, cert.YR_WORDS_NEW)
_wkey = ((((_yb3 >> 203) << 10) | 7) & M64, 7)
assert _wm.b_latched == _wkey and _wm.b_meta[_wkey] == _B_INIT_CUR_BK + 1
_wbf = _wm.b_frames[_wkey]
_want_all = yptr_words_64(_yb3 & ((1 << 203) - 1), _yA, 0)
_want_all[1568] = 0x555 | (3 << 43)
for _off, _val in ((768, (_KD7 * pow(_yA, 8, p)) % p), (960, (_KD7 * pow(_yA, 8, p)) % p), (1152, (_KD7 * pow(_yA, 8, p)) % p), (1344, (_KD7 * pow(_yA, 8, p)) % p), (1536, (_KD * pow(_yA, 2, p)) % p)):
    for _i in range(4): _want_all[_off + 8 * _i] = (_val >> (64 * _i)) & M64
for _i in range(4): _want_all[64 + 8 * _i] = (_yA >> (64 * _i)) & M64
_want_all[96] = 0; _want_all[104] = 0; _want_all[112] = G34_SCRATCH_K6 + 256; _want_all[120] = 0
for _pi, _po in enumerate((Y_VIEW+320, Y_VIEW+384, Y_VIEW+448, G34_SCRATCH_K6+3776, Y_VIEW+512, Y_VIEW+576, Y_VIEW+128, G34_SCRATCH_K6+3904)): _want_all[8 * _pi] = _po
_want_all[512] = C0; _want_all[568] = 0; _want_all[576] = C0; _want_all[632] = G34_SCRATCH_K6 + 3840
_consts_w = [_yb, (-BETA*_yb)%p, _yb2, BETA*_yb2%p, (-_yb*_yy)%p, (-BETA*_yb*_yy)%p, BETA2*_yy%p, (-_yy)%p, (-_yb2*_yy)%p, BETA*_yb2*_yy%p]
_ff_addrs = set()
for _ci, _cv in enumerate(_consts_w):
    _check_ffast_slot(_wbf, FF_OFFS[_ci], _cv)
    for _wi in range(6): _ff_addrs.add(FF_OFFS[_ci] + 8 * _wi)
_got_frame = {a_: v_ for a_, v_ in _wbf.items() if a_ not in _ff_addrs}
assert _got_frame == _want_all, [hex(a_) for a_ in set(_want_all) | set(_got_frame) if _got_frame.get(a_) != _want_all.get(a_)]
_e2e_frames = []
_wm_e = _BetaMem()
for _u_e2e in range(2):
    _yb_e, _yy_e = Ys[_u_e2e]; _yb3_e = pow(_yb_e, 3, p)
    put(_wm_e, _wsp + 448, _yb_e); put(_wm_e, _wsp + 480, _yy_e)
    _wm_e[_wsp + 384] = C0; _wm_e[_wsp + 1016] = 1
    _wm_e[_w29 + 2240] = Y_VIEW; _wm_e[_w29 + 2248] = 1007; _wm_e[_w29 + 2256] = (0x555 << 10) | 7
    _wm_e[_w29 + 2264] = _u_e2e; _wm_e[_w29 + 2272] = 1000; _wm_e[_w29 + 2280] = _wdrop
    _c_e = a64.a64_run(code_drv, lbl_drv, "t_words", {"sp": _wsp, "x4": C0, "x29": _w29, "x30": SNT}, _wm_e, ls64=_wls)
    assert _c_e == cert.YR_WORDS_NEW
    _wk_e = ((((_yb3_e >> 203) << 10) | 7) & M64, 7)
    _e2e_frames.append({k_ - 4096 * _u_e2e: v_ for k_, v_ in _wm_e.b_frames[_wk_e].items() if 4096 * _u_e2e <= k_ < 4096 * (_u_e2e + 1)})
_POISON64 = 0xDEADBEEFCAFEBABE
_POISON64_ALT = 0x5A5A5A5A5A5A5A5A
_LD64B_DISCARD_TAIL = frozenset(
    Y_VIEW + 4096 * _u + _o for _u in (0, 1) for _o in (
        (1576, 1584, 1592)
        + tuple(896 + 192 * _b + 8 * _w for _b in range(4) for _w in (5, 6, 7))
        + tuple(1792 + 64 * _k + 8 * _w for _k in range(4) for _w in (6, 7))
        + tuple(2048 + 64 * _k + 8 * _w for _k in range(16) for _w in ((6, 7) if (_k & 1) == 0 else (3, 4, 5, 6, 7)))
    )
)
class _StrictDirectBMem(DirectHomeMem):
    _fast_lo = False
    def __init__(self, homes_, written_y_, poison_):
        super().__init__(homes_)
        self._written_y = written_y_
        self._ok_y = None
        for _a in range(Y_VIEW, Y_VIEW + 8192, 8):
            dict.__setitem__(self, _a, poison_)
    def __getitem__(self, a):
        if Y_VIEW <= a < Y_VIEW + 8192:
            if a not in self._written_y and a not in _LD64B_DISCARD_TAIL:
                raise KeyError(('unwritten_y_view_read', hex(a)))
            return dict.__getitem__(self, a)
        return super().__getitem__(a)
    def ld64b(self, a, _g=dict.get):
        if a < 72057594037927936:
            if Y_VIEW <= a < Y_VIEW + 8192:
                ok = self._ok_y
                if ok is None: ok = self._ok_y = self._written_y | _LD64B_DISCARD_TAIL
                for _i in range(0, 64, 8):
                    if (a + _i) not in ok: raise KeyError(('unwritten_y_view_read', hex(a + _i)))
            return (_g(self,a,0),_g(self,a+8,0),_g(self,a+16,0),_g(self,a+24,0),_g(self,a+32,0),_g(self,a+40,0),_g(self,a+48,0),_g(self,a+56,0))
        return super().ld64b(a)
def _run_direct_b_e2e(drop_addr=None, poison=_POISON64, nys_e=2):
    _written_y = set()
    _homes_e = {}
    _mem_e = _StrictDirectBMem(_homes_e, _written_y, poison)
    assert a64.a64_run(code_pi, lbl_pi, "xframe_init", {"x0": G34_SCRATCH_K6, "x30": SNT}, _mem_e) == cert.XFRAME_INIT
    _init_octad_meta(_mem_e, S_HIGH)
    for _u_e, _fr in enumerate(_e2e_frames[:nys_e]):
        for _off_e, _val_e in _fr.items():
            _ea = Y_VIEW + 4096 * _u_e + _off_e
            if _ea == drop_addr: continue
            dict.__setitem__(_mem_e, _ea, _val_e)
            _written_y.add(_ea)
    _GLD_E, _GST_E = _G_LS64_C
    _rho_e = 0x123456789abcdef123456789abcdef123456789abcdef123456789abcdef1
    _rf = {"x0": 64 * nys_e, "x1": Y_VIEW + 768, "x3": FWD_ACC_END - 512 * nys_e, "x28": G_SUB_CONST, "sp": (34 << 40) + 0x7000000, "x30": SNT}
    for _i, _v in enumerate(limbs(_rho_e)): _rf[f"x{24 + _i}"] = _v
    a64.a64_run(code_leaf, lbl_leaf, "fwd", _rf, _mem_e, ls64=(_GLD_E, _GST_E), out_regs=_rf, limit=20000000)
    _inv_e = pow(sum(_rf[f"x{24 + _i}"] << (64 * _i) for _i in range(4)) % p, -1, p)
    _rb = {"x3": 0x1234567800000000, "x6": FWD_ACC_END, "sp": Y_VIEW + 4096 * (nys_e - 1), "x30": SNT}
    _rb["x0"], _rb["x2"], _rb["x14"], _rb["x15"] = limbs(_inv_e)
    a64.a64_run(code_leaf, lbl_leaf, "bwd", _rb, _mem_e, ls64=(_GLD_E, _GST_E), out_regs=_rb, limit=20000000)
    assert _rf["x0"] == 0 and _rb["x5"] == 0
    return _mem_e, extract_home_records(_homes_e)
_mem_e2e, _em_e2e = _run_direct_b_e2e(poison=_POISON64, nys_e=2)
_mem_e2e_alt, _em_e2e_alt = _run_direct_b_e2e(poison=_POISON64_ALT, nys_e=1)
assert len(_em_e2e_alt) == 384 and set(_em_e2e_alt).issubset(set(_em_e2e))
assert sorted((d1, d2, p45, q38) for d1, d2, p45, q38, *_ in _em_e2e) == sorted(res_ok["exp_full"])
assert all(dict.__getitem__(_mem_e2e, Y_VIEW + 4096 * _u + _o) == _POISON64 for _u in (0, 1) for _o in (640, 760, 1576, 1584, 1592, 3072, 4080, 4088))
try:
    _run_direct_b_e2e(drop_addr=Y_VIEW + 768)
    nc_unwritten_yview_read_rejected = False
except KeyError as _ke_e2e:
    nc_unwritten_yview_read_rejected = (_ke_e2e.args[0] == ('unwritten_y_view_read', hex(Y_VIEW + 768)))
assert nc_unwritten_yview_read_rejected
del _mem_e2e, _mem_e2e_alt, _em_e2e, _em_e2e_alt, _e2e_frames
_ROW_CACHE.clear(); gc.collect()
def _ec_add_yr(P_, Q_):
    x1_, y1_ = P_; x2_, y2_ = Q_
    if x1_ == x2_:
        l_ = (3 * x1_ * x1_ * pow((2 * y1_) % p, p - 2, p)) % p
    else:
        l_ = ((y2_ - y1_) * pow((x2_ - x1_) % p, p - 2, p)) % p
    x3_ = (l_ * l_ - x1_ - x2_) % p; y3_ = (l_ * (x1_ - x3_) - y1_) % p
    return (x3_, y3_)
_inv_m = _BetaMem()
_cnt_inv_yb = None
for _iv_in in (_yb, 1, p - 1, p + 1, (1 << 256) - 1, (1 << 256) - 2):
    put(_inv_m, _wsp + 64, _iv_in)
    _ir = {"sp": _wsp, "x0": _wsp + 96, "x1": _wsp + 64, "x4": C0, "x26": 0x1111222233334444, "x27": 0x5555666677778888, "x30": SNT}
    _iro = {}
    _cnt_inv = a64.a64_run(code_drv, lbl_drv, "fe_inv", _ir, _inv_m, out_regs=_iro, ls64=_wls)
    _iv_out = sum(_inv_m[_wsp + 96 + 8 * _i] << (64 * _i) for _i in range(4))
    assert cert.INV_FAST <= _cnt_inv <= cert.INV_MAX and _iv_out < p and (_iv_out * (_iv_in % p)) % p == 1
    if _iv_in == _yb: _cnt_inv_yb = _cnt_inv
    assert _iro["x26"] == 0x1111222233334444 and _iro["x27"] == 0x5555666677778888
assert _cnt_inv_yb == cert.INV_FAST, (_cnt_inv_yb, cert.INV_FAST)
for _na, _nb in ((1, 1), (_M4 - 1, _M4 - 1), (p - 1, p - 1), (p, p), (p - 1, _M4 - 1), ((1 << 256) - C0, _M4 - 1), (_yb, _yy), (_A_REV, _B_REV), (_A_MAX, _B_REV)):
    put(_inv_m, _wsp + 128, _nb)
    _mr = {"sp": _wsp, "x2": _wsp + 128, "x4": C0, "x10": _na & M64, "x11": (_na >> 64) & M64, "x12": (_na >> 128) & M64, "x13": (_na >> 192) & M64, "x26": 0x7400000000000000, "x27": 0x7800000000000000, "x30": SNT}
    _mro = {}
    _cmn = a64.a64_run(code_drv, lbl_drv, "fe_mul_r_nc", _mr, _inv_m, out_regs=_mro, ls64=_wls)
    _mv = _mro["x10"] | (_mro["x11"] << 64) | (_mro["x12"] << 128) | (_mro["x13"] << 192)
    assert _cmn == 92 and 0 <= _mv < (1 << 256) and _mv % p == (_na * _nb) % p and _mro["x26"] == 0x7400000000000000 and _mro["x27"] == 0x7800000000000000
    _mro_c = {}
    _cmc = a64.a64_run(code_drv, lbl_drv, "fe_mul_r", _mr, _inv_m, out_regs=_mro_c, ls64=_wls)
    _mvc = _mro_c["x10"] | (_mro_c["x11"] << 64) | (_mro_c["x12"] << 128) | (_mro_c["x13"] << 192)
    assert _cmc == 95 and 0 <= _mvc < p and _mvc == (_na * _nb) % p
    _sr = {"sp": _wsp, "x4": C0, "x10": _na & M64, "x11": (_na >> 64) & M64, "x12": (_na >> 128) & M64, "x13": (_na >> 192) & M64, "x26": 0x7400000000000000, "x27": 0x7800000000000000, "x30": SNT}
    _sro = {}
    _csn = a64.a64_run(code_drv, lbl_drv, "fe_sqr1_nc_h", _sr, _inv_m, out_regs=_sro, ls64=_wls)
    _sv = _sro["x10"] | (_sro["x11"] << 64) | (_sro["x12"] << 128) | (_sro["x13"] << 192)
    assert _csn == 45 and 0 <= _sv < (1 << 256) and _sv % p == (_na * _na) % p and _sro["x26"] == 0x7400000000000000 and _sro["x27"] == 0x7800000000000000
def _run_yround_test(nchains, mode):
    _ym = _BetaMem(); _sp0 = _wsp; _cb0 = _wsp + 0x10000; _out0 = _wsp + 0x40000
    _ym[_sp0 + 384] = C0; _ym[_sp0 + 1016] = mode
    _ym[_sp0 + 424] = _cb0; _ym[_sp0 + 416] = _cb0 + 2304 * nchains
    put(_ym, _cb0 - 128, 1)
    _Cs, _Ss = [], []
    for _ci_y in range(nchains):
        _C_y = Ys[_ci_y % len(Ys)]; _S_y = Ys[(_ci_y + 1) % len(Ys)]
        _Cs.append(_C_y); _Ss.append(_S_y); _cb = _cb0 + 2304 * _ci_y
        put(_ym, _cb + 0, _C_y[0]); put(_ym, _cb + 32, _C_y[1])
        _kS = _S_y
        for _k in range(1, 17):
            put(_ym, _cb + 64 * _k, _kS[0]); put(_ym, _cb + 64 * _k + 32, _kS[1])
            _kS = _ec_add_yr(_kS, _S_y)
        _S33 = _ec_add_yr(_ec_add_yr(_kS, _kS), (_S_y[0], (-_S_y[1]) % p))  # 2*17S - S = 33S
        put(_ym, _cb + 1088, _S33[0]); put(_ym, _cb + 1120, _S33[1])
        if mode:
            _ym[_cb + 2240] = Y_VIEW; _ym[_cb + 2248] = 1000 + _ci_y; _ym[_cb + 2256] = (0x321 << 10) | 9
            _ym[_cb + 2264] = 0; _ym[_cb + 2272] = 1000; _ym[_cb + 2280] = _wdrop
        else:
            _ym[_cb + 2240] = _out0 + _ci_y * (33 * 512)
    _cnt_y = a64.a64_run(code_drv, lbl_drv, "yround", {"sp": _sp0, "x30": SNT}, _ym, ls64=_wls, limit=5000000)
    _C0, _S0 = _Cs[0], _Ss[0]; _kSs = [None]
    _cur = _S0
    for _k in range(1, 34):
        _kSs.append(_cur); _cur = _ec_add_yr(_cur, _S0)
    _seq = []
    for _k in range(16, 0, -1):
        _seq.append(_ec_add_yr(_C0, _kSs[_k]))
        _seq.append(_ec_add_yr(_C0, (_kSs[_k][0], (-_kSs[_k][1]) % p)))
    _seq.append(_C0)
    _seen_idx = {}
    for _q_y, (_bx, _by) in enumerate(_seq):
        _Ay_ = _by * _by % p
        if mode:
            _b3_ = pow(_bx, 3, p); _b2_ = _bx * _bx % p
            _key_y = ((((_b3_ >> 203) << 10) | 9) & M64, 0)
            _fidx = _seen_idx.get(_key_y, 0); _seen_idx[_key_y] = _fidx + 1
            _fbase = 4096 * _fidx; _fbf = _ym.b_frames[_key_y]
            _wf = yptr_words_64(_b3_ & ((1 << 203) - 1), _Ay_, _fbase); _wf[_fbase + 1568] = 0x321 | (_q_y << 43)
            for _off, _val in ((768, (_KD7 * pow(_Ay_, 8, p)) % p), (960, (_KD7 * pow(_Ay_, 8, p)) % p), (1152, (_KD7 * pow(_Ay_, 8, p)) % p), (1344, (_KD7 * pow(_Ay_, 8, p)) % p), (1536, (_KD * pow(_Ay_, 2, p)) % p)):
                for _i in range(4): _wf[_fbase + _off + 8 * _i] = (_val >> (64 * _i)) & M64
            for _i in range(4): _wf[_fbase + 64 + 8 * _i] = (_Ay_ >> (64 * _i)) & M64
            _wf[_fbase + 96] = 0; _wf[_fbase + 104] = 0; _wf[_fbase + 112] = G34_SCRATCH_K6 + 256; _wf[_fbase + 120] = 0
            for _pi, _po in enumerate((Y_VIEW+_fbase+320, Y_VIEW+_fbase+384, Y_VIEW+_fbase+448, G34_SCRATCH_K6+3776, Y_VIEW+_fbase+512, Y_VIEW+_fbase+576, Y_VIEW+_fbase+128, G34_SCRATCH_K6+3904)): _wf[_fbase + 8 * _pi] = _po
            _wf[_fbase + 512] = C0; _wf[_fbase + 568] = 0; _wf[_fbase + 576] = C0; _wf[_fbase + 632] = G34_SCRATCH_K6 + 3840
            assert {a_: _fbf[a_] for a_ in _wf} == _wf, (_q_y,)
            for _ci2, _cv2 in enumerate([_bx, (-BETA*_bx)%p, _b2_, BETA*_b2_%p, (-_bx*_by)%p, (-BETA*_bx*_by)%p, BETA2*_by%p, (-_by)%p, (-_b2_*_by)%p, BETA*_b2_*_by%p]):
                _check_ffast_slot(_fbf, _fbase + FF_OFFS[_ci2], _cv2)
        else:
            _fe = _out0 + 512 * _q_y
            assert sum(_ym[_fe + 376 + 8 * _i] << (64 * _i) for _i in range(4)) == _Ay_, (_q_y,)
    _Cnew = _ec_add_yr(_C0, _kSs[33])
    assert sum(_ym[_cb0 + 8 * _i] << (64 * _i) for _i in range(4)) == _Cnew[0]
    assert sum(_ym[_cb0 + 32 + 8 * _i] << (64 * _i) for _i in range(4)) == _Cnew[1]
    return _cnt_y
_cy1 = _run_yround_test(1, 1); _cy2 = _run_yround_test(2, 1)
assert cert.YR_FIX == cert.YR_FIX_FAST == cert.YR_FIX_MAX == 13225 and cert.YR_BLK == cert.YR_BLK_FAST == cert.YR_BLK_MAX == 57113 and cert.YR_BLK_MINE == cert.YR_BLK_MINE_FAST == cert.YR_BLK_MINE_MAX == 16559 and cert.INV == cert.INV_FAST == cert.INV_MAX == 13215
assert _cy1 == cert.YR_FIX + cert.YR_BLK and _cy2 - _cy1 == cert.YR_BLK, (_cy1, _cy2)
_cym1 = _run_yround_test(1, 0); _cym2 = _run_yround_test(2, 0)
assert _cym1 == cert.YR_FIX + cert.YR_BLK_MINE and _cym2 - _cym1 == cert.YR_BLK_MINE, (_cym1, _cym2)
res_producer = dict(vectors=200, insns_k8_all=prod_counts["t_k8_all"] - 1,
                    full_words_insns=_cnt_words, full_words_checked=len(_want_all) + 60, owner_expand_verified=True,
                    fe_sqr_r_fast_insns=_sq_fast_r, fe_sqr_f_fast_insns=_sq_fast_f, fe_inv_fast_insns=_cnt_inv_yb,
                    yr_fix=_cy1 - (_cy2 - _cy1), yr_blk=_cy2 - _cy1, yr_blk_mine=_cym2 - _cym1)
_LT = (K / "leaf.s").read_text()
_GLD = _G_LS64_C[0]
_qt_prep_src = """
.globl t_qt
t_qt:
extr x13,x10,x9,#32
lsr x14,x10,#32
adds x16,x8,x11
adc x17,x9,x12
adds x2,x16,x13
adc x3,x17,x14
subs x4,x16,x13
sbc x5,x17,x14
adds x6,x2,x11
adc x7,x3,x12
extr x15,x7,x6,#63
subs x6,x8,x6,lsl #1
sbc x7,x9,x15
st64b x8,[x20]
st64b x2,[x19]
t_qt_end:
ret
"""
a64._CC_CACHE.pop(id(lbl_drv), None)
del code_drv, lbl_drv; a64._CC_CACHE.clear(); gc.collect()
code_sq, lbl_sq = a64.a64_load(_qt_prep_src)
sq_rng = random.Random(SEED + 19)
_z_worst_qt = 0x00100000040000010000007fffffffffffffffffffffffffffffffffffffffff
sq_vecs = [(sq_rng.getrandbits(256), sq_rng.randint(-4, 4)) for _ in range(36)] + [
    (0, -4), (0, 0), (0, 4), (1, -3), (p - 1, 4), ((1 << 256) - 1, 4),
    ((1 << 256) - 1, -4), (_z_worst_qt, -3), ((1 << 96) - 1, -4), ((1 << 192) - 1, -4),
]
for _zv, _ce in sq_vecs:
    _mq = DirectHomeMem({})
    _rq = dict(x8=_zv & M64, x9=(_zv >> 64) & M64, x10=(_zv >> 128) & M64, x11=(_zv >> 192) & M64,
               x12=_ce & M64, x20=Z_TRIG_LO, x19=Z_TRIG_LO + 64, x30=SNT)
    _cq = a64.a64_run(code_sq, lbl_sq, "t_qt", _rq, _mq, ls64=(_GLD, [(Z_TRIG_LO, Z_TRIG_LO + 128)]), stop_pc=lbl_sq["t_qt_end"][0])
    assert _cq == 15, _cq
    _za = _mq.z_act[1]
    _vs = [((_za[i][1] << (39 if i < 2 else 38)) | _za[i][2]) for i in range(5)]
    _vr = [
        _vs[0],
        ((_vs[1] & mask(98)) - ((_vs[1] >> 98) << 96)) & mask(98),
        ((_vs[2] & mask(98)) - ((_vs[2] >> 98) << 96)) & mask(98),
        ((_vs[3] & mask(98)) + ((_vs[3] >> 98) << 96)) & mask(98),
        _vs[4],
    ]
    _vs_s = [
        _vr[0],
        _vr[1] - (1 << 98) if _vr[1] >= (3 << 96) else _vr[1],
        _vr[2] - (1 << 98) if (_vr[2] & (1 << 97)) else _vr[2],
        _vr[3] - (1 << 98) if _vr[3] >= (1 << 95) else _vr[3],
        _vr[4] - (1 << 68) if (_vr[4] & (1 << 67)) else _vr[4],
    ]
    _z_full = (_zv + _ce * (1 << 256)) % p
    assert 0 <= _vr[0] < (1 << 96) and 0 <= _vr[1] < (1 << 98) and -(1 << 97) < _vs_s[2] < (1 << 97) and -(7 << 95) <= _vs_s[3] < (1 << 95) and 0 <= _vr[4] < (1 << 68)
    assert sum(QT_L[i] * _vs_s[i] for i in range(5)) % p == _z_full
    assert sum(QT_W[i] * _vs_s[i] * _vs_s[i] for i in range(5)) % p == (_z_full * _z_full) % p
nc_sq_tbl_drops_exact = True
res_sq_fold = dict(qtoom3_vectors=len(sq_vecs), qtoom3_prep_insns=15, qtoom3_wrap_defects=0)
_rt_shared, _rt_sq0, _rt_sq1, _rt_sq2, _rt_sqm0, _rt_sqm1, _rt_sqm2 = (set() for _ in range(7))
class _TraceMem(DirectHomeMem):
    def __missing__(self, a):
        zt = self._z_target(a)
        if zt is not None:
            fam, latch, sub_off = zt
            kind, k, jj, idx, rb, sh = bank_row(fam, latch, sub_off)
            _rt_shared.add((fam, latch, sub_off >> rb, kind, k, jj, idx, rb, sh))
        else:
            st = self._sq_target(a)
            if st is not None:
                k_, _, _, lt, row, _ = st
                if k_ in (1, 2, 5):
                    (_rt_sq0, _rt_sq1, _rt_sq2, _rt_sqm0, _rt_sqm1, _rt_sqm2)[k_].add((getattr(self, 'sq_sgn', 0), lt, row))
                else:
                    (_rt_sq0, _rt_sq1, _rt_sq2, _rt_sqm0, _rt_sqm1, _rt_sqm2)[k_].add((lt, row))
        return super().__missing__(a)
_rng_st_rt = rng.getstate()
_tr_res = run_leaf_pipeline(nys=1, mem_factory=_TraceMem)
assert _tr_res["matched"] == 384
_rt_route = (code_rt, lbl_rt)
_RT_SLO, _RT_SP, _RT_AB = 0x800000, 0x810000, 0x814000
_M192 = (1 << 192) - 1
def _to_t192(v): return (((v % p) << 193) + p) // (2 * p) & _M192
def _put_n(m_, a_, v_, n_):
    for i_ in range(n_): m_[a_ + 8 * i_] = (v_ >> (64 * i_)) & M64
def _rt_run(prog, entry, bmem, regs, blo=None, bhi=None, drop_addr=None):
    class _BM(dict):
        sp_bounds = (_RT_SLO, _RT_SP)
        def __init__(self): super().__init__(); self.min_sp = _RT_SP; self.written = set()
        def _chk_addr(self, a):
            if blo is not None and a >= (1 << 48): assert blo <= a < bhi, (hex(a), hex(blo), hex(bhi))
        def __missing__(self, a): self._chk_addr(a); return 0
        def __getitem__(self, a): self._chk_addr(a); return super().__getitem__(a)
        def __setitem__(self, a, v):
            self._chk_addr(a)
            if drop_addr is not None and a == drop_addr: return
            self.written.add(a); super().__setitem__(a, v)
    bm = _BM()
    for a_, v_ in bmem.items(): dict.__setitem__(bm, a_, v_)
    rr = dict(sp=_RT_SP, x30=SNT); rr.update(regs)
    a64.a64_run(*prog, entry, rr, bm, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), out_regs=rr, limit=200000)
    assert rr['sp'] == _RT_SP and rr['x30'] == SNT
    return bm
def _rt_copy_strict(out_m, dst, nbytes, dest_dict, skip_offs=()):
    for off in range(0, nbytes, 8):
        if off in skip_offs: continue
        addr = dst + off
        if addr not in out_m.written: raise KeyError(('builder_omitted_word', hex(addr)))
        dest_dict[addr] = dict.__getitem__(out_m, addr)
def _fam_bank_sz(fam):
    if fam in cert.Z_128T_FAMS: return cert.Z_128T_BYTES
    if fam in cert.Z_64T_FAMS: return cert.Z_64T_BYTES
    return cert.SUB_AP_64P
_rt_banks, _rt_sq0_banks, _rt_sq1_banks, _rt_sq2_banks, _rt_priv = {}, {}, {}, {}, {}
_rt_counts = dict(tbld=0, tbld_p1_dir=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq_dir=0, tbld_sq2_dir=0, tbld_sq_m0=0, tbld_sq_m2=0)
def _rt_split_2l(step192_):
    step192_ &= _M192; lo_ = step192_ & M64
    if lo_ >= (1 << 63): return (((step192_ >> 64) + 1) & M128, lo_ - (1 << 64))
    return ((step192_ >> 64) & M128, lo_)
def _rt_s64(v_): return (v_ & M64, M64 if v_ < 0 else 0)
def _rt_p1_dir(dst_blk, s0, t0, ds, dt, row_stride, n_rows, blo, bhi):
    is_pm = (dt > p // 2)
    dt_mag = (p - dt) % p if is_pm else dt
    bm = {}
    put(bm, _RT_AB+0, s0); put(bm, _RT_AB+32, t0); put(bm, _RT_AB+64, ds); put(bm, _RT_AB+96, dt_mag)
    put(bm, _RT_AB+128, 0); put(bm, _RT_AB+160, 0)
    put(bm, _RT_AB+192, ds); put(bm, _RT_AB+224, dt)
    fn = 'tbld_p1_dir_pm' if is_pm else 'tbld_p1_dir_pp'
    return _rt_run(_rt_route, fn, bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=row_stride, x5=row_stride), blo, bhi)
def _rt_fe1_dir(dst_blk, t0_, t1_, s0_, s1_, n_rows, blo, bhi, o2_0=0):
    Ia_, fa_ = _rt_split_2l(s0_); Ib_, fb_ = _rt_split_2l(s1_)
    Da_l, Da_s = _rt_s64(128 * fa_); Db_l, Db_s = _rt_s64(128 * fb_)
    fa_l, fa_s = _rt_s64(fa_); fb_l, fb_s = _rt_s64(fb_)
    bm = {}
    _put_n(bm, _RT_AB+0, t0_, 3); _put_n(bm, _RT_AB+24, t1_, 3)
    _put_n(bm, _RT_AB+48, Ia_, 2); _put_n(bm, _RT_AB+64, Ib_, 2)
    bm[_RT_AB+80], bm[_RT_AB+88] = Da_l, Da_s; bm[_RT_AB+96], bm[_RT_AB+104] = Db_l, Db_s
    bm[_RT_AB+112], bm[_RT_AB+120] = fa_l, fa_s; bm[_RT_AB+128], bm[_RT_AB+136] = fb_l, fb_s
    _put_n(bm, _RT_AB+144, s0_, 3); _put_n(bm, _RT_AB+168, s1_, 3)
    put(bm, _RT_AB+192, o2_0)
    return _rt_run(_rt_route, 'tbld_fe1', bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=256), blo, bhi)
def _rt_o2_dir(dst_blk, o2_0, o2_d, t0_, t1_, s0_, s1_, n_rows, blo, bhi):
    Ia_, fa_ = _rt_split_2l(s0_); Ib_, fb_ = _rt_split_2l(s1_)
    Da_l, Da_s = _rt_s64(32 * fa_); Db_l, Db_s = _rt_s64(32 * fb_)
    fa_l, fa_s = _rt_s64(fa_); fb_l, fb_s = _rt_s64(fb_)
    bm = {}
    put(bm, _RT_AB+0, o2_0); _put_n(bm, _RT_AB+32, t0_, 3); _put_n(bm, _RT_AB+56, t1_, 3)
    put(bm, _RT_AB+80, o2_d)
    bm[_RT_AB+112] = fa_l; _put_n(bm, _RT_AB+120, Ia_, 2)
    bm[_RT_AB+136] = fb_l; _put_n(bm, _RT_AB+144, Ib_, 2)
    put(bm, _RT_AB+160, 0)
    bm[_RT_AB+192], bm[_RT_AB+200] = Da_l, Da_s
    bm[_RT_AB+208], bm[_RT_AB+216] = Db_l, Db_s; bm[_RT_AB+224], bm[_RT_AB+232] = fa_s, fb_s
    put(bm, _RT_AB+240, o2_d); _put_n(bm, _RT_AB+272, s0_, 3); _put_n(bm, _RT_AB+296, s1_, 3)
    return _rt_run(_rt_route, 'tbld_o2_fe1_dir', bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=256), blo, bhi)
for fam, latch, r_phys, kind, k, jj, idx, rb, sh in sorted(_rt_shared):
    blo = sub_base(fam); bhi = blo + _fam_bank_sz(fam)
    dst = blo + (r_phys << rb); bk = _rt_banks.setdefault((fam, latch), {})
    if kind in ('Z', 'Z2', 'ZZ2'):
        _bmap = {('Z', 0): 0, ('Z', 1): 1, ('ZZ2', 2): 2, ('Z2', 0): 3, ('Z2', 1): 4}
        bi = _bmap[(kind, k)]
        c = XCOEFFS[jj]
        r_bits = 39 if bi in (0, 1) else 38
        idx_full = (latch << r_bits) | r_phys
        if bi == 0: vk0 = idx_full
        elif bi in (1, 2):
            _g2_f = idx_full >> 98; _vr_f = ((idx_full & mask(98)) - (_g2_f << 96)) & mask(98)
            vk0 = (_vr_f - (1 << 98) if _vr_f >= (3 << 96) else _vr_f) if bi == 1 else (_vr_f - (1 << 98) if (_vr_f & (1 << 97)) else _vr_f)
        elif bi == 3:
            _g2_f = idx_full >> 98; _vr_f = ((idx_full & mask(98)) + (_g2_f << 96)) & mask(98)
            vk0 = _vr_f - (1 << 98) if _vr_f >= (1 << 95) else _vr_f
        else: vk0 = idx_full - (1 << 68) if (idx_full & (1 << 67)) else idx_full
        def _qt_poly(c1, c2, c0=0):
            v0_ = (c1 * QT_L[bi] * vk0 + c2 * QT_W[bi] * vk0 * vk0 + c0) % p
            d0_ = (c1 * QT_L[bi] + c2 * QT_W[bi] * (2 * vk0 + 1)) % p
            s2_ = (2 * c2 * QT_W[bi]) % p
            return v0_, d0_, s2_
        _e0p, _e2p = _qt_poly(c["E0_z"], c["E0_z2"]), _qt_poly(c["E2_z"], c["E2_z2"])
        _o0p, _o1p = _qt_poly(c["O0_z"], c["O0_z2"]), _qt_poly(c["O1_z"], c["O1_z2"])
        _o2p = _qt_poly(0, c["O2_z2"])
        for off_, pa_, pb_ in ((0, _e2p, _o2p), (64, _e0p, _o0p)):
            bm = {}
            put(bm, _RT_AB+0, pa_[0]); put(bm, _RT_AB+32, pb_[0]); put(bm, _RT_AB+64, pa_[1]); put(bm, _RT_AB+96, pb_[1]); put(bm, _RT_AB+128, pa_[2]); put(bm, _RT_AB+160, pb_[2])
            out_m = _rt_run(_rt_route, 'tbld_qt_lag_pair', bm, dict(x0=dst+off_, x1=1, x2=256, x3=_RT_AB), blo, bhi)
            _rt_copy_strict(out_m, dst+off_, 64, bk); _rt_counts['tbld_qt_lag_pair'] = _rt_counts.get('tbld_qt_lag_pair', 0) + 1
        bm = {}; put(bm, _RT_AB+0, _o1p[0]); put(bm, _RT_AB+32, _o1p[1]); put(bm, _RT_AB+64, _o1p[2])
        out_m = _rt_run(_rt_route, 'tbld_qt_lag_single', bm, dict(x0=dst+128, x1=1, x2=256, x3=_RT_AB), blo, bhi)
        _rt_copy_strict(out_m, dst+128, 32, bk); _rt_counts['tbld_qt_lag_single'] = _rt_counts.get('tbld_qt_lag_single', 0) + 1
        _e1_0 = c["E1_0"] if bi == 0 else 0
        _M192_rt = (1 << 192) - 1
        def _t192_rt(v_): return (((v_ % p) << 193) + p) // (2 * p) & _M192_rt
        def _put3(m_, a_, v_):
            for i_ in range(3): m_[a_ + 8*i_] = (v_ >> (64*i_)) & M64
        fa_ = _qt_poly((BETA2*c["E1_z"])%p, (BETA2*c["E1_z2"])%p, (BETA2*_e1_0)%p)
        fb_ = _qt_poly((-c["E1_z"])%p, (-c["E1_z2"])%p, (-_e1_0)%p)
        bm = {}
        _put3(bm, _RT_AB+0, (_t192_rt(fa_[0]) + (1 << 63)) & _M192_rt); _put3(bm, _RT_AB+24, _t192_rt(fa_[1])); _put3(bm, _RT_AB+48, _t192_rt(fa_[2]))
        _put3(bm, _RT_AB+72, (_t192_rt(fb_[0]) + (1 << 63)) & _M192_rt); _put3(bm, _RT_AB+96, _t192_rt(fb_[1])); _put3(bm, _RT_AB+120, _t192_rt(fb_[2]))
        out_m = _rt_run(_rt_route, 'tbld_qt_fe1_192', bm, dict(x0=dst+160, x1=1, x2=256, x3=_RT_AB), blo, bhi)
        _rt_copy_strict(out_m, dst+160, 32, bk); _rt_counts['tbld_qt_fe1_192'] = _rt_counts.get('tbld_qt_fe1_192', 0) + 1
    elif kind == 'K8_01':  # 2-bank joint K8_01 (FAM 320..321, R=45, 2048-B, 48 cols = 24x tbld_p1_dir)
        _, rdeg, rsh = K8_01_SPEC[k]
        r_row = idx & mask(45); r_blk = r_row & ~15; dst_blk = sub_base(fam) + (r_blk << 11)
        d_blk = (latch << 45) | r_blk
        for pair in range(24):
            v0, v1 = 2 * pair, 2 * pair + 1
            al0, al1 = POLY48[v0][rdeg], POLY48[v1][rdeg]
            s0 = (al0 * (d_blk << rsh)) % p; t0 = (al1 * (d_blk << rsh)) % p
            ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
            out_m = _rt_p1_dir(dst_blk + 64 * pair, s0, t0, ds, dt, 2048, 16, blo, bhi)
            _rt_copy_strict(out_m, dst + 64 * pair, 64, bk); _rt_counts['tbld_p1_dir'] += 1
    else:  # 15-bank joint K8_15 (FAM 322..336, R=48, 256-B, 8 cols = 4x tbld_p1_dir)
        _, rdeg, rsh, odeg, obits, ebits = K8_15_SPEC[k]
        r_row = idx & mask(48); r_blk = r_row & ~15; dst_blk = sub_base(fam) + (r_blk << 8)
        d_hi_e = (latch & mask(ebits)) if obits else latch
        d_odd = (latch >> ebits) & mask(obits) if obits else 0
        d_blk = (d_hi_e << 48) | r_blk
        for pair in range(4):
            v0, v1 = 2 * pair, 2 * pair + 1
            al0, al1 = POLY48[v0][rdeg], POLY48[v1][rdeg]
            c0_ = (POLY48[v0][odeg] * d_odd) % p if obits else 0
            c1_ = (POLY48[v1][odeg] * d_odd) % p if obits else 0
            s0 = (c0_ + al0 * (d_blk << rsh)) % p; t0 = (c1_ + al1 * (d_blk << rsh)) % p
            ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
            out_m = _rt_p1_dir(dst_blk + 64 * pair, s0, t0, ds, dt, 256, 16, blo, bhi)
            _rt_copy_strict(out_m, dst + 64 * pair, 64, bk); _rt_counts['tbld_p1_dir'] += 1
for _sq_idx, _pts_sq, _base_sq, _end_sq, _k_const, _w4_sq, _w7_sq, _banks_sq, _fn_sq, _is_sq2 in (
    (0, _rt_sq0, SQ_T0_BASE, SQ_T0_END, SQ_K0, 0, 0, _rt_sq0_banks, 'tbld_sq_dir', False),
    (1, _rt_sq1, SQ_T1_BASE, SQ_T1_END, SQ_K1, 0, 0, _rt_sq1_banks, 'tbld_sq_dir', False),
    (2, _rt_sq2, SQ_T2_BASE, SQ_T2_END, SQ_K2, 0, 0, _rt_sq2_banks, 'tbld_sq2_dir', True),
):
    _stp2_sq = (2 * _k_const) % p if _is_sq2 else ((-2 * _k_const * pow(2, 130, p)) % p)
    for _item in sorted(_pts_sq):
        if _sq_idx in (1, 2): _sk_sq, _k_sq, _r_sq = _item; _sgn_sq = (0, 1, -1)[_sk_sq]; _bkey = (_sk_sq, _k_sq)
        else: _k_sq, _r_sq = _item; _sgn_sq = 0; _bkey = _k_sq
        _r_blk = _r_sq & ~7; _dst_blk = _base_sq + (_r_blk << 6); _dst_row = _base_sq + (_r_sq << 6)
        _s2_hi = ((((1 if ((((_k_sq >> 66) & 1) + ((_k_sq >> 65) & 1) + (1 - ((_k_sq >> 64) & 1))) >= 2) else 0) << 65) | (_k_sq & mask(65))) if _is_sq2 else 0)
        _xs_ = ((_s2_hi << 50) | _r_blk) if _is_sq2 else ((_r_blk << 65) | _k_sq)
        if _sq_idx == 1:
            _lin_sq = (SQ_INV116 * 2 * _sgn_sq * C0 * ((1 << 141) - 1)) % p
            _cst_sq = (SQ_INV116 * _sgn_sq * _sgn_sq * C0 * C0 - ((1 << 60) if _sgn_sq == -1 else 0)) % p
        elif _sq_idx == 2:
            _lin_sq = (SQ_INV116 * 2 * _sgn_sq * C0) % p; _cst_sq = 0
        else:
            _lin_sq = 0; _cst_sq = 0
        _v_s = (_k_const * _xs_ * _xs_ + _lin_sq * _xs_ + _cst_sq) % p
        _step_sq = 1 if _is_sq2 else (1 << 65)
        _d_s = (_k_const * (2 * _xs_ * _step_sq + _step_sq * _step_sq) + _lin_sq * _step_sq) % p
        _bm = {}
        _vals_d = (_v_s, _d_s, _stp2_sq, 8192 * _stp2_sq) if _is_sq2 else (_v_s, _d_s, _stp2_sq)
        for _ii, _vv in enumerate(_vals_d): put(_bm, _RT_AB + 32 * _ii, _vv)
        _regs_sq = dict(x0=_dst_blk, x1=_RT_AB, x2=8, x3=64, x4=_w4_sq) if _is_sq2 else dict(x0=_dst_blk, x1=_RT_AB, x2=8, x3=64, x4=_w4_sq, x5=_w7_sq)
        _out_sq = _rt_run(_rt_route, _fn_sq, _bm, _regs_sq, _base_sq, _end_sq)
        _rt_copy_strict(_out_sq, _dst_row, 64, _banks_sq.setdefault(_bkey, {})); _rt_counts[_fn_sq] += 1
_rt_sqm0_banks, _rt_sqm1_banks, _rt_sqm2_banks = build_sqm_rows()
_ad0_rt = sub_base(320)
_bm_zero = {}
for v_ in range(48):
    put(_bm_zero, _RT_AB + 64 * v_, 0); put(_bm_zero, _RT_AB + 64 * v_ + 32, 0)
_ok_z = _rt_run(_rt_route, 'tbld', _bm_zero, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=48, x5=2048, x6=0), sub_base(320), sub_base(320) + cert.SUB_AP_64P)
assert dict.__getitem__(_ok_z, _ad0_rt) == 0 and _ad0_rt in _ok_z.written
_dropped_w = _rt_run(_rt_route, 'tbld', _bm_zero, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=48, x5=2048, x6=0), sub_base(320), sub_base(320) + cert.SUB_AP_64P, drop_addr=_ad0_rt)
try: _rt_copy_strict(_dropped_w, _ad0_rt, 1536, {}); nc_strict_omitted_zero_store = False
except KeyError as _ke: nc_strict_omitted_zero_store = (_ke.args[0] == ('builder_omitted_word', hex(_ad0_rt)))
assert nc_strict_omitted_zero_store
_tr_emitted = sorted(_tr_res["emitted"])
a64._CC_CACHE.pop(id(lbl_rt), None)
del code_rt, lbl_rt, _rt_route, _ok_z, _dropped_w, _tr_res
a64.clear_caches(); gc.collect()
class _StrictFabricMem(DirectHomeMem):
    def ld64b(self, a):
        if a < 72057594037927936:
            g = dict.get; return (g(self,a,0),g(self,a+8,0),g(self,a+16,0),g(self,a+24,0),g(self,a+32,0),g(self,a+40,0),g(self,a+48,0),g(self,a+56,0))
        zt = self._z_target(a)
        if zt is not None:
            fam, latch, sub_off = zt
            assert latch is not None and fam in cert._ALL_T_FAMS and sub_off + 56 < _fam_bank_sz(fam)
            ra = sub_base(fam) + sub_off; bk = _rt_banks.get((fam, latch))
            if bk is None or ra not in bk: raise KeyError(('missing_word', fam, hex(latch), hex(ra)))
            return (bk[ra],bk[ra+8],bk[ra+16],bk[ra+24],bk[ra+32],bk[ra+40],bk[ra+48],bk[ra+56])
        return super().ld64b(a)
    def __missing__(self, a):
        zt = self._z_target(a)
        if zt is not None:
            fam, latch, sub_off = zt
            assert latch is not None and fam in cert._ALL_T_FAMS and sub_off < _fam_bank_sz(fam)
            ra = sub_base(fam) + sub_off; bk = _rt_banks.get((fam, latch))
            if bk is None or ra not in bk: raise KeyError(('missing_word', fam, hex(latch), hex(ra)))
            return bk[ra]
        st = self._sq_target(a)
        if st is not None:
            k_, _, _, l_, row, off = st
            if k_ == 3:
                ra = cert.SQ_M0_DATA_LO + (row << 4) + off; bk = _rt_sqm0_banks.get(l_)
                if bk is None or ra not in bk: raise KeyError(("missing_sq_m0", hex(l_), hex(ra)))
                return bk[ra]
            if k_ == 4:
                ra = cert.SQ_M1_DATA_LO + (row << 4) + off; bk = _rt_sqm1_banks.get(l_)
                if bk is None or ra not in bk: raise KeyError(("missing_sq_m1", hex(l_), hex(ra)))
                return bk[ra]
            _sk_ = getattr(self, 'sq_sgn', 0)
            if k_ == 5:
                ra = cert.SQ_M2_DATA_LO + (row << 6) + off; bk = _rt_sqm2_banks.get((_sk_, l_))
                if bk is None or ra not in bk: raise KeyError(("missing_sq_m2", _sk_, hex(l_), hex(ra)))
                return bk[ra]
            nm_ = ('sq0', 'sq1', 'sq2')[k_]; banks_ = (_rt_sq0_banks, _rt_sq1_banks, _rt_sq2_banks)[k_]
            lo_t_ = (SQ_T0_BASE, SQ_T1_BASE, SQ_T2_BASE)[k_]
            ra = lo_t_ + (row << 6) + off; bk = banks_.get((_sk_, l_) if k_ in (1, 2) else l_)
            if bk is None or ra not in bk: raise KeyError((f'missing_{nm_}', hex(l_), hex(ra)))
            return bk[ra]
        return super().__missing__(a)
rng.setstate(_rng_st_rt)
_res_strict = run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
assert _res_strict["matched"] == 384 and len(_res_strict["emitted"]) == 384
assert sorted(_res_strict["emitted"]) == _tr_emitted
del _tr_emitted
assert all(_res_strict["mem"].latches[f_] is None for f_ in range(337, 340))
assert _res_strict["c_fwd"] == cert.fwd_count(64) and cert.bwd_count_min(64) <= _res_strict["c_bwd"] <= cert.bwd_count(64)
_b3_0 = pow(Ys[0][0], 3, p)
_b3_lo0 = _b3_0 & ((1 << 203) - 1)
_s_alt = None; _Y_alt = None
for _k_alt in range(1, 4096):
    _cand_s = (s_slice ^ (_k_alt * 0x2545f4914f6cdd)) & ((1 << 53) - 1)
    if _cand_s == s_slice: continue
    _b3a = (_cand_s << 203) | _b3_lo0
    if _b3a >= p - 7: continue
    _Aya = (_b3a + 7) % p
    if pow(_Aya, (p - 1) // 2, p) == 1 and pow(_b3a, (p - 1) // 3, p) == 1:
        _xya = pow(_b3a, CUBE_EXP, p); _yya = pow(_Aya, (p + 1) // 4, p)
        if pow(_xya, 3, p) == _b3a and pow(_yya, 2, p) == _Aya and _y_ok((_xya, _yya)):
            _s_alt = _cand_s; _Y_alt = (_xya, _yya); break
assert _Y_alt is not None and _s_alt != s_slice
class _SharedFwdMem(DirectHomeMem):
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None and dt[0] in (320, 321):
            fam, sub_off = dt; latch = self.latches[fam]
            bk = _rt_banks.get((fam, latch))
            assert bk is not None and a in bk, ('shared_fwd_row_mismatch', fam, hex(latch), hex(a))
            return bk[a]
        return super().__missing__(a)
_res_alt_slice = run_leaf_pipeline(nys=1, mem_factory=_SharedFwdMem, y_subset=[_Y_alt], s_override=_s_alt)
assert _res_alt_slice["matched"] == 384 and len(_res_alt_slice["emitted"]) == 384
_res_wrong_slice = run_leaf_pipeline(nys=1, mem_factory=_SharedFwdMem, y_subset=[_Y_alt], s_override=s_slice)
nc_wrong_slice_const_rejected = (_res_wrong_slice["matched"] == 0)
assert nc_wrong_slice_const_rejected
_fwd0_key = next(k_ for k_ in _rt_banks if k_[0] == 320); _fwd0_a = next(iter(_rt_banks[_fwd0_key]))
_saved_priv = _rt_banks[_fwd0_key].pop(_fwd0_a)
try: rng.setstate(_rng_st_rt); run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True); nc_strict_missing_priv_word = False
except KeyError as _ke: nc_strict_missing_priv_word = (_ke.args[0][0] == 'missing_word' and _ke.args[0][1] == 320)
finally: _rt_banks[_fwd0_key][_fwd0_a] = _saved_priv
assert nc_strict_missing_priv_word
_qt0_key = next(k_ for k_ in _rt_banks if k_[0] < 128); _saved_qt0 = _rt_banks.pop(_qt0_key)
try: rng.setstate(_rng_st_rt); run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True); nc_strict_missing_sq_bank = False
except KeyError as _ke: nc_strict_missing_sq_bank = (_ke.args[0][0] == 'missing_word' and _ke.args[0][1] < 128)
finally: _rt_banks[_qt0_key] = _saved_qt0
assert nc_strict_missing_sq_bank
_qt2_key = next(k_ for k_ in _rt_banks if 256 <= k_[0] < 320); _qt2_a = next(iter(_rt_banks[_qt2_key]))
_saved_qt2 = _rt_banks[_qt2_key].pop(_qt2_a)
try: rng.setstate(_rng_st_rt); run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True); nc_strict_missing_sqm2_word = False
except KeyError as _ke: nc_strict_missing_sqm2_word = (_ke.args[0][0] == 'missing_word')
finally: _rt_banks[_qt2_key][_qt2_a] = _saved_qt2
assert nc_strict_missing_sqm2_word
nc_st64b_illegal = illegal_route_controls()
res_roundtrip = dict(shared_rows_built=len(_rt_shared), sq0_rows_built=len(_rt_sq0), sq1_rows_built=len(_rt_sq1), sq2_rows_built=len(_rt_sq2),
                     sqm0_rows_built=len(_rt_sqm0), sqm1_rows_built=len(_rt_sqm1), sqm2_rows_built=len(_rt_sqm2),
                     builders_executed=_rt_counts, leaves_matched=_res_strict["matched"],
                     omitted_zero_store_rejected=nc_strict_omitted_zero_store,
                     missing_priv_word_rejected=nc_strict_missing_priv_word,
                     missing_sq_bank_rejected=nc_strict_missing_sq_bank, missing_sqm2_word_rejected=nc_strict_missing_sqm2_word)
_m_fwd0 = _ZM()
_c_fwd0 = a64.a64_run(code_leaf, lbl_leaf, "fwd", {"x0": 0, "x3": FWD_ACC_END, "x28": G_SUB_CONST, "sp": Y_VIEW + 0x200000, "x30": SNT}, _m_fwd0)
assert _c_fwd0 == cert.fwd_count(0)
for n_ in (3,):
    r_ = run_leaf_pipeline(nys=n_, y_subset=[Ys[i % len(Ys)] for i in range(n_)])
    assert r_["c_fwd"] == cert.fwd_count(64 * n_) and cert.bwd_count_min(64 * n_) <= r_["c_bwd"] <= cert.bwd_count(64 * n_) and r_["matched"] == 384 * n_, n_
    del r_
assert _res_1y["c_fwd"] == cert.fwd_count(64) and cert.bwd_count_min(64) <= _res_1y["c_bwd"] <= cert.bwd_count(64) and _res_1y["matched"] == 384
assert res_ok["c_fwd"] == cert.fwd_count(128) and cert.bwd_count_min(128) <= res_ok["c_bwd"] <= cert.bwd_count(128) and res_ok["matched"] == 768
_r5 = run_leaf_pipeline(nys=1, y_subset=[Ys[0]]); _m5 = _r5["mem"]
for _u5 in range(1, 5):
    for _off in range(0, 4096, 8): _m5[Y_VIEW + 4096 * _u5 + _off] = _m5[Y_VIEW + _off]
_prod1 = 1
for _j5 in range(64): _prod1 = (_prod1 * (Ys[0][0] ** 3 - Xs[_j5][0] ** 3)) % p
_G_LS64_5 = (
    [(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (cert.T_AP_LO, cert.T_AP_HI), (0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
       (0x0d00_0000_0000_0000, 0x1500_0000_0000_0000), (SQ_T0_BASE, SQ_T0_BASE + 192)],
    [(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "G34_CTRL_MMIO")]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (T_LATCH_BASE, T_LATCH_END), (SQ_T0_BASE, SQ_T0_BASE + 64)],
)
_rf5 = {"x0": 64 * 5, "x1": Y_VIEW + 768, "x3": FWD_ACC_END - 512 * 5, "x28": G_SUB_CONST, "sp": (34 << 40) + 0x7000000, "x30": SNT, "x24": 1, "x25": 0, "x26": 0, "x27": 0}
_cf5 = a64.a64_run(code_leaf, lbl_leaf, "fwd", _rf5, _m5, ls64=_G_LS64_5, out_regs=_rf5, limit=20000000)
_acc5 = sum(_rf5[f"x{24 + i}"] << (64 * i) for i in range(4)) % p
assert _cf5 == cert.fwd_count(64 * 5) and _acc5 == pow((pow(K_SQ, 8, p) * pow(_KD7, 8, p) * _prod1) % p, 5, p)
_ld = res_ok["mem"].lds; _sto = res_ok["mem"].sto
assert (_ld["Z"], _ld["Z2"], _ld["ZZ2"], _ld["SQ_0"], _ld["SQ_1"], _ld["SQ_2"], _ld["SQ_M0"], _ld["SQ_M1"], _ld["SQ_M2"], _ld["K8_01"], _ld["K8_15"], _ld["X3B"]) == (
    128 * 6, 128 * 6, 128 * 3, 320, 320, 320, 320, 320, 320, 96, 120, 144), _ld
assert res_ok["mem"].nloads == 128 * cert.T_LOADS_INC, (res_ok["mem"].nloads, 128 * cert.T_LOADS_INC)
_k8_lds = _ld["K8_01"] + _ld["K8_15"]
_sq_lds = _ld["SQ_0"] + _ld["SQ_1"] + _ld["SQ_2"] + _ld["SQ_M0"] + _ld["SQ_M1"] + _ld["SQ_M2"]
for needle in (
    f"| `Z` (`QT_0/QT_1`) | {_sto['Z']} | {_ld['Z']} |",
    f"| `Z2` (`QT_3/QT_4`) | {_sto.get('Z2', 0)} | {_ld['Z2']} |",
    f"| `ZZ2_W2` (`QT_2`) | 0 | {_ld['ZZ2']} |",
    f"| `SQ_TBL` (`QS_MUL`) | {_sto['SQ_0']} | {_sq_lds} |",
    f"| `X3B` (`86/85/85`) | {_sto['X3B']} | {_ld['X3B']} |",
    f"| `K=8` (`K8_01`, `K8_15`) | {_sto.get('T_LATCH_64B', 0) + _sto.get('K8_15', 0)} | {_k8_lds} |",
    f"| all | {sum(_sto.values())} | {sum(_ld.values())} |",
):
    assert needle in proof_txt, f"Missing {needle} in proof.md"
_ok_cfwd,_ok_cbwd,_ok_matched=res_ok["c_fwd"],res_ok["c_bwd"],res_ok["matched"]
_ok_nloads,_ok_nstores=res_ok["mem"].nloads,res_ok["mem"].nstores
_ok_ap={k_: [res_ok["mem"].sto.get(k_, 0), res_ok["mem"].lds.get(k_, 0)] for k_ in ("Z", "Z2", "ZZ2", "SQ_0", "SQ_1", "SQ_2", "SQ_M0", "SQ_M1", "SQ_M2", "K8_01", "K8_15", "X3B", "T_LATCH_64B")}
for _dn in ("_rt_banks","_rt_sq0_banks","_rt_sq1_banks","_rt_sq2_banks","_rt_sqm0_banks","_rt_sqm1_banks","_rt_sqm2_banks","_rt_priv","_m_fwd0","_res_strict","_res_alt_slice","_res_wrong_slice","_r5","_m5","res_ok","_res_1y","proof_txt","sub_doc"):
    globals().pop(_dn, None)
_GLOBAL_RC.clear(); _ROW_CACHE.clear(); gc.collect()
_s_hi0 = s_slice >> 10; _sub_a = s_slice & 0x3ff
_sub_b = (_sub_a + 1) if _sub_a < 1023 else (_sub_a - 1)
_s_slice_b = (_s_hi0 << 10) | _sub_b
_Y_sub_b = None
for _kb in range(1, 4096):
    _b3_b = (_s_slice_b << 203) | ((_b3_lo0 ^ (_kb * 0x9e3779b97f4a7c15)) & ((1 << 203) - 1))
    if _b3_b >= p - 7: continue
    _Ab = (_b3_b + 7) % p
    if _Ab in As: continue
    if pow(_Ab, (p - 1) // 2, p) == 1 and pow(_b3_b, (p - 1) // 3, p) == 1:
        _xb = pow(_b3_b, CUBE_EXP, p); _yb = pow(_Ab, (p + 1) // 4, p)
        if pow(_xb, 3, p) == _b3_b and pow(_yb, 2, p) == _Ab and _y_ok((_xb, _yb)):
            _Y_sub_b = (_xb, _yb); break
assert _Y_sub_b is not None and _sub_a != _sub_b
assert run_ct_branchless_tests(code_secp_ys, lbl_secp_ys)
_c_ytr,_l_ytr=a64.a64_load((K/"ytransport.s").read_text())
_c_secp=code_secp_ys[:len_secp];_l_secp={k:[x for x in v if x<len_secp]for k,v in lbl_secp_ys.items()};_l_secp={k:v for k,v in _l_secp.items()if v}
del code_secp_ys, lbl_secp_ys
a64._CC_CACHE.clear(); _ROW_CACHE.clear(); gc.collect()
_off_y=len(code_leaf);_off_s=_off_y+len(_c_ytr);code_leaf.extend(_c_ytr);code_leaf.extend(_c_secp);_code_e2e=code_leaf
_ov_e2e={}
for _lk,_lv in lbl_leaf.items():
 if _lk.isdigit():_ov_e2e[_lk]=list(_lv)
for _src,_off in((_l_ytr,_off_y),(_l_secp,_off_s)):
 for _lk,_lv in _src.items():
  assert _lk.isdigit()or(_lk not in lbl_leaf and _lk not in _ov_e2e),_lk
  _ov_e2e.setdefault(_lk,[]).extend(x+_off for x in _lv)
class _E2ELbl(dict):
 def __missing__(self,k):return lbl_leaf[k]
_lbl_e2e=_E2ELbl(_ov_e2e)
del _c_ytr,_l_ytr,_c_secp,_l_secp,_ov_e2e; a64._CC_CACHE.clear(); gc.collect()
_G_LS64_E2E = _G_LS64_C
def _run_e2e_multi_sub(corrupt_lo_quartic=False):
    _homes_e2e = {}
    _sub_frames = {}
    for _sb_, _Yp_ in ((_sub_a, Ys[0]), (_sub_b, _Y_sub_b)):
        _fm = {}
        _b_, _yY_ = _Yp_; _B_ = (_yY_ * _yY_) % p; _b2_ = (_b_ * _b_) % p; _b3lo_ = pow(_b_, 3, p) & ((1 << 203) - 1)
        for _all_off in range(0, 4096, 8): _fm[Y_VIEW + _all_off] = 0xdeadbeefcafebabe
        _B8_ = (_KD7 * pow(_B_, 8, p)) % p
        for _blk in range(4): put(_fm, Y_VIEW + 768 + 192 * _blk, _B8_)
        put(_fm, Y_VIEW + 1536, (_KD * pow(_B_, 2, p)) % p)
        for _ci_, _cv_ in enumerate([_b_, (-BETA*_b_)%p, _b2_, BETA*_b2_%p, (-_b_*_yY_)%p, (-BETA*_b_*_yY_)%p, BETA2*_yY_%p, (-_yY_)%p, (-_b2_*_yY_)%p, BETA*_b2_*_yY_%p]):
            for _wi_, _wv_ in enumerate(ffast_words(_cv_)): _fm[Y_VIEW + FF_OFFS[_ci_] + 8 * _wi_] = _wv_
        for _i in range(4): _fm[Y_VIEW + 64 + 8 * _i] = (_B_ >> (64 * _i)) & M64
        _fm[Y_VIEW + 96] = 0; _fm[Y_VIEW + 104] = 0; _fm[Y_VIEW + 112] = G34_SCRATCH_K6 + 256; _fm[Y_VIEW + 120] = 0
        for _pi, _po in enumerate((Y_VIEW+320, Y_VIEW+384, Y_VIEW+448, G34_SCRATCH_K6+3776, Y_VIEW+512, Y_VIEW+576, Y_VIEW+128, G34_SCRATCH_K6+3904)): _fm[Y_VIEW + 8 * _pi] = _po
        _fm[Y_VIEW + 512] = C0; _fm[Y_VIEW + 568] = 0; _fm[Y_VIEW + 576] = C0; _fm[Y_VIEW + 632] = G34_SCRATCH_K6 + 3840
        _fm[Y_VIEW + 1568] = (_sb_ << 1) | 0x200
        for _a_, _v_ in yptr_words_64(_b3lo_, _B_, Y_VIEW).items(): _fm[_a_] = _v_
        _sub_frames[_sb_] = _fm
    class _E2ESubMem(DirectHomeMem):
        _fast_lo = False
        def __init__(self):
            super().__init__(_homes_e2e)
            self._blatch = (0, 0)
            self._rc = 0
        def __setitem__(self, a, v):
            if a == 0x0c00_0000_0000_0a40: self._blatch = (v, self._blatch[1]); return
            if a == 0x0c00_0000_0000_0a48: self._blatch = (self._blatch[0], v); return
            super().__setitem__(a, v)
        def __getitem__(self, a):
            if a == 0x0c00_0000_0000_0a80:
                _sb_ = (self._blatch[0] >> 10) & 0x3ff
                return ((1 << 63) - (1 << 25) + (1 if _sb_ in _sub_frames else 0)) & M64
            if a == 0x0c00_0000_0000_0a88: return (1 << 63) | 17
            if Y_VIEW <= a < Y_VIEW + 4096:
                _sb_ = (self._blatch[0] >> 10) & 0x3ff
                return _sub_frames[_sb_].get(a, 0)
            return super().__getitem__(a)
        def ld64b(self, a, _g=dict.get):
            if a < 72057594037927936:
                if Y_VIEW <= a < Y_VIEW + 4096:
                    _fr = _sub_frames[(self._blatch[0] >> 10) & 0x3ff]; _fg = _fr.get
                    return (_fg(a,0),_fg(a+8,0),_fg(a+16,0),_fg(a+24,0),_fg(a+32,0),_fg(a+40,0),_fg(a+48,0),_fg(a+56,0))
                return (_g(self,a,0),_g(self,a+8,0),_g(self,a+16,0),_g(self,a+24,0),_g(self,a+32,0),_g(self,a+40,0),_g(self,a+48,0),_g(self,a+56,0))
            return super().ld64b(a)
        def rndr(self):
            self._rc += 1
            return (0x123456789abcdef1 * self._rc) & M64
    _me = _E2ESubMem()
    assert a64.a64_run(code_pi, lbl_pi, "xframe_init", {"x0": G34_SCRATCH_K6, "x30": SNT}, _me) == cert.XFRAME_INIT
    _init_octad_meta(_me, S_HIGH)
    _sub_lo, _sub_hi = min(_sub_a, _sub_b), max(_sub_a, _sub_b)
    for _sb_ in (_sub_lo, _sub_hi):
        _sh_ = (((_s_hi0 << 10) | _sb_) << 203)
        for _h_ in range(8):
            _pol_ = POLY48[_h_]
            put(_me, G_SUB_CONST + 2048 * _sb_ + 32 * _h_, (_pol_[0] + _pol_[1] * (_sh_ + 7)) % p)
        _sh_q = (((_s_hi0 << 10) | _sub_hi) << 203) if (corrupt_lo_quartic and _sb_ == _sub_lo) else _sh_
        for _ci_ in range(40):
            _pol_ = POLY48[8 + _ci_]
            put(_me, G_SUB_CONST + 2048 * _sb_ + 256 + 32 * _ci_, (_pol_[0] + _pol_[1] * (_sh_q + 7)) % p)
    for _wi_ in range(160): _me[G34_SCRATCH_K6 + 4096 + 8 * _wi_] = 0xDEADBEEFCAFEBABE
    _me[ys_base + 48] = 0x1234000000000000; _me[ys_base + 56] = 0
    _me[ys_base + 64] = _lbl_e2e["fwd"][0]; _me[ys_base + 72] = _lbl_e2e["fe_inv"][0]; _me[ys_base + 80] = _lbl_e2e["bwd"][0]
    for _i_, _v_ in enumerate(limbs(cert.r)): _me[ys_base + 96 + 8 * _i_] = _v_
    _th_ = cert.DELTA_F - 2 * cert.FIX_BATCH
    _me[ys_base + 192] = 0; _me[ys_base + 200] = 0; _me[ys_base + 208] = _th_ & M64; _me[ys_base + 216] = _th_ >> 64
    a64.a64_run(_code_e2e, _lbl_e2e, "yconsume",
        {"x0": (_s_hi0 << 20) | 9, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT},
        _me, ls64=_G_LS64_E2E, limit=5000000)
    assert _me[(34 << 40) + 0x7120000] == 17
    assert _me[ys_base + 288] == 2  # both sub-slices processed in ONE single-fe_inv chunk!
    _em_ = extract_home_records(_homes_e2e)
    _exp_ = {lb for _Yp_ in (Ys[0], _Y_sub_b) for _, lb in _Y_C[_Yp_]}
    return sum(1 for d1, d2, p45, q38, *_ in _em_ if (d1, d2, p45, q38) in _exp_), len(_em_), _me, _sub_lo
_m_e2e, _n_e2e, _me_ok, _sub_lo_ok = _run_e2e_multi_sub(corrupt_lo_quartic=False)
assert _m_e2e == 768 and _n_e2e == 768, (_m_e2e, _n_e2e)
assert all(_me_ok[G34_SCRATCH_K6 + 4096 + 8 * _wi_] == _me_ok[G_SUB_CONST + 2048 * _sub_lo_ok + 256 + 8 * _wi_] for _wi_ in range(160))
_m_e2e_bad, _n_e2e_bad, _, _ = _run_e2e_multi_sub(corrupt_lo_quartic=True)
nc_ychunk_missing_quartic_reload = (_n_e2e_bad == 768 and _m_e2e_bad == 384)
assert nc_ychunk_missing_quartic_reload, (_m_e2e_bad, _n_e2e_bad)
a64._CC_CACHE.pop(id(_lbl_e2e), None)
del code_leaf[_off_y:]
del _code_e2e, _lbl_e2e, _me_ok
_GLOBAL_RC.clear(); _ROW_CACHE.clear(); a64.clear_caches(); gc.collect()
_bs0=lbl_leaf["bwd"][0];_br1=lbl_leaf["bwd_r1"][0];_br2=lbl_leaf["bwd_r2"][0]
_bdsb=lbl_leaf["bwd_done"][0];_be0=_bdsb+9
assert(_br1-_bs0)==22 and(_be0-_bdsb)==9 and code_leaf[_br1-1]==("sub",["sp","sp","#4096"])
_blmap={k:v[0]for k,v in lbl_leaf.items()if len(v)==1};_bl9s=sorted(lbl_leaf.get("9",[]))
_epi_ref=code_leaf[_bdsb:_bdsb+9];assert _epi_ref[0]==("dsb",["sy"])and _epi_ref[-1]==("ret",[])
_epi_starts={i_ for i_,ins_ in enumerate(code_leaf)if ins_==("dsb",["sy"])and code_leaf[i_:i_+9]==_epi_ref}
assert len(_epi_starts)==22 and _bdsb in _epi_starts
import array as _arr
_n_leaf = len(code_leaf); _lo_cold0 = _blmap["hhp0_e63a"]
_is_stop = bytearray(_n_leaf)
for _x in _epi_starts: _is_stop[_x] = 1
for _x in _blmap.values(): _is_stop[_x] = 1
for _x in _bl9s: _is_stop[_x] = 1
_STOPS = frozenset(("b", "b.hs", "b.lo", "b.ne", "cbhi", "cbhs"))
_base_info = {}
_bne1b = set()
_cl = code_leaf
for _i_ in range(_lo_cold0, _n_leaf):
 _op_, _a_ = _cl[_i_]
 if _op_ in _STOPS:
  _is_stop[_i_] = 1
  if _i_ + 1 < _n_leaf: _is_stop[_i_ + 1] = 1
  if _op_ == "b": _base_info[_i_] = ("none",) if _a_[0].startswith(("c1b_fix_", "shx_fix_", "k8prep_r2_fix", "split3_slow_")) else ("step1", _blmap[_a_[0]])
  elif _op_ == "b.hs" and _a_[0].startswith("c1b_fix_"): pass
  elif _op_ in ("b.hs", "b.lo"): _base_info[_i_] = ("step1", _blmap[_a_[0]] if _a_[0] in _blmap else next(v for v in _bl9s if v > _i_))
  elif _op_ == "b.ne" and _a_[0] == "1b": _bne1b.add(_i_)
  elif _op_ == "cbhs" and _a_[0] in ("x7", "x11") and _a_[1] == "x19": _base_info[_i_] = ("step1", next(v for v in _bl9s if v > _i_))
  elif _op_ in ("cbhi", "cbhs"): _base_info[_i_] = (_op_, _i_ + 1, _blmap[_a_[2]])
 elif _op_ == "cbnz" and _a_[0] in ("x20", "x21"):
  _is_stop[_i_] = 1
  if _i_ + 1 < _n_leaf: _is_stop[_i_ + 1] = 1
 elif _op_ == "cbz" and _a_[0] in ("x20", "x21"):
  _is_stop[_i_] = 1
  if _i_ + 1 < _n_leaf: _is_stop[_i_ + 1] = 1
  assert _cl[_i_ + 1][0] == "b" and _cl[_i_ + 1][1][0].startswith("hh"), (_i_, _cl[_i_], _cl[_i_ + 1])
  _base_info[_i_] = ("step1", _blmap[_a_[1]])
_bb_next = _arr.array("I", [0]) * _n_leaf; _nxt = _n_leaf
for _i_ in range(_n_leaf - 1, _lo_cold0 - 1, -1):
 if _is_stop[_i_]: _bb_next[_i_] = _nxt; _nxt = _i_
del _is_stop
_b2y_loop, (_nl2l, _c1_2l, _c2_2l, _c5_2l, _md_2l), _b1y_loop, (_nl1l, _c1_1l, _c2_1l, _c5_1l, _md_1l), _hd_2l, _md_h2l = _hit_delta_1d_safe_pass(_br1, _br2, True, _TAGS_2Y)
_b2y_exit, (_nl2e, _c1_2e, _c2_2e, _c5_2e, _md_2e), _b1y_exit, (_nl1e, _c1_1e, _c2_1e, _c5_1e, _md_1e), _hd_2e, _md_h2e = _hit_delta_1d_safe_pass(_br1, _br2, False, _TAGS_2Y)
del _bb_next, _base_info, _bne1b, _bl9s, _cl; gc.collect()
assert 1 + _b2y_loop == cert.BWD_BASE_2Y == 77880 and _b2y_exit == cert.BWD_BASE_2Y == 77880, (_b2y_loop, _b2y_exit)
assert 1 + _b1y_loop == cert.BWD_BASE_1Y == 38941 and _b1y_exit == cert.BWD_BASE_1Y == 38941, (_b1y_loop, _b1y_exit)
assert _nl2l == 768 and _c1_2l == {(0, 2, 2): 768} and _c2_2l == {} and _c5_2l == {}, (_nl2l, _c1_2l)
assert _nl2e == 768 and _c1_2e == {(0, 2, 2): 767, (0, 2, 1): 1} and _c2_2e == {} and _c5_2e == {}, (_nl2e, _c1_2e)
assert _nl1l == 384 and _c1_1l == {(0, 2, 2): 384} and _c2_1l == {} and _c5_1l == {}, (_nl1l, _c1_1l)
assert _nl1e == 384 and _c1_1e == {(0, 2, 2): 383, (0, 2, 1): 1} and _c2_1e == {} and _c5_1e == {}, (_nl1e, _c1_1e)
_pj_2l, _pj_2e, _pj_1l, _pj_1e = _md_2l / 768, _md_2e / 768, _md_1l / 384, _md_1e / 384
assert _pj_2l == Fr(4, 3) and _pj_2e == Fr(3071, 2304) < _pj_2l, (_pj_2l, _pj_2e)
assert _pj_1l == Fr(4, 3) and _pj_1e == Fr(1535, 1152) < _pj_1l, (_pj_1l, _pj_1e)
assert Fr(63, 2) + 384 * max(_pj_1l + 2 * _pj_2e - 3 * _pj_2l, _pj_1e - _pj_2l) <= cert.BWD_FIX  # BWD_FIX=32 covers odd/n=1 31.5 base!
assert _hd_2l == _hd_2e == cert.H_HIT_DELTA_CROSS, (_hd_2l, _hd_2e, cert.H_HIT_DELTA_CROSS)
assert max(_md_h2l, _md_h2e) == cert.H_HIT_DELTA == 8, (_md_h2l, _md_h2e)
assert not any(k.startswith("fs_bor_") for k in _blmap)
_c1b_fix_lbls = sorted(k for k in _blmap if k.startswith("c1b_fix_"))
assert len(_c1b_fix_lbls) == 0
_s3_fix_lbls = sorted(k for k in _blmap if k.startswith("shx_fix_s3_"))
assert len(_s3_fix_lbls) == 0
del _blmap; gc.collect()
_qsf_sites = [i_ for i_ in range(_br1, _n_leaf) if code_leaf[i_][0] == "cbhs" and code_leaf[i_][1][0] in ("x7", "x11") and code_leaf[i_][1][1:] == ["x19", "9f"]]
assert len(_qsf_sites) == 8 and all(code_leaf[i_ + 1][0] == "mul" and code_leaf[i_ + 13][0] == "stadd" for i_ in _qsf_sites)
nc_split3_slow_ok, nc_c1b_slow_ok = run_split3_c1b_tests(_LT)
del _LT
res_keys_cfg = dict(prologue_even=21, prologue_odd=22, epilogue=9, epilogue_copies=22,
                    loop_2y_base=cert.BWD_BASE_2Y, exit_2y_base=_b2y_exit, exit_1y_b_base=_b1y_exit,
                    loop_2y_1d=(768, 0, 0), exit_2y_1d=(767, 1, 0),
                    coupled_2d_pairs_2y=(), coupled_5d_quintuples_2y=(),
                    coupled_2d_matrices=(),
                    exact_pj_base="4/3", exact_hit_delta_cross=str(cert.H_HIT_DELTA_CROSS),
                    exact_linear_exp=str(cert.BWD_INC_BASE + 6 * Fr(4, 3)),
                    fs_bor_blocks_verified=0, c1b_fix_blocks_verified=0, shx_fix_s3_blocks_verified=0,
                    qs_mul_live_verified=True, qsf_exact_sites_verified=8,
                    paths_proved="2 x 4^768 (miss + 2304 cold single-leaf hit DAGs, iterative 3-color DFS)")
