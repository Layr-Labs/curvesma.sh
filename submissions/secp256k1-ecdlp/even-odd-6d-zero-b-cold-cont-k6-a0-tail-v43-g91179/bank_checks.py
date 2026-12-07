"""Checks of the 132-FAM shared table banks for 5-bank joint ZZ2_W2 + 12-FAM joint-packed K=6 (MX=24), run in experiment.py's namespace:
producer macros (WORDS + OFFS_K6_B3/A2..A5 + FFAST_STORE), SQ_TBL carry-drop exactness,
strict-provenance 132-FAM builder-to-reader round-trip (tbld_p1_dir_pp/pm, 128x 2-limb tbld_fe1, 2-limb tbld_o2_fe1_dir, tbld, tbld_sq),
fwd(n=0..5) & bwd(n=1..4) counts, traffic table cross-check, and exhaustive 2 x 4^288 + 2 x 4^144-path fused bwd DAG proof."""
_SECP = (K / "secp_fe.s").read_text()
_YST_RAW = (K / "ystage.s").read_text()
_YALLOC_SRC = _YST_RAW[_YST_RAW.index(".globl yalloc_b\n"):_YST_RAW.index("yfatal:\n")]
_DRV = '''
.globl t_fwd
t_fwd:
OFFS_K6_B3
ret
.globl t_a2
t_a2:
OFFS_K6_A2 x10,x11,x12,x13,x14,x15,x16
ret
.globl t_a3
t_a3:
OFFS_K6_A3 x10,x11,x12,x13,x14,x15,x16
ret
.globl t_a4
t_a4:
OFFS_K6_A4 x10,x11,x12,x13,x14,x15,x16
ret
.globl t_a5
t_a5:
OFFS_K6_A5 x10,x11,x12,x13,x14,x15,x16
ret
.globl t_words
t_words:
str x30,[sp,#400]
WORDS sp,448,464
ldr x30,[sp,#400]
ret
'''
code_drv, lbl_drv = a64.a64_load(_SECP + "\n" + _YALLOC_SRC + _DRV)
class _ZM(dict):
    def __missing__(self, a): return 0

# 4a. Producer macros OFFS_K6_B3 / A2..A5 (200 random vectors, compact col-0 ptrs) + full WORDS & EXPAND_K6_INPLACE check on Ys[0]!
def _compact_yptr(d_, e_):
    return {a_: v_ for a_, v_ in d_.items() if (a_ - e_) < 896 or 1088 <= (a_ - e_) < 1216}
prod_rng = random.Random(SEED + 7); prod_counts = {}
for _ in range(200):
    bb_ = prod_rng.randrange(p); b3_ = pow(bb_, 3, p); A_ = (b3_ + 7) % p
    A2_ = pow(A_, 2, p); A3_ = pow(A_, 3, p); A4_ = pow(A_, 4, p); A5_ = pow(A_, 5, p)
    e_ = Y_VIEW + 2048 * prod_rng.randrange(1 << 20)
    want = _compact_yptr(yptr_words_24(b3_ & ((1 << 202) - 1), A_, e_), e_)
    want_no_z = {a_: v_ for a_, v_ in want.items() if a_ - e_ not in (1184, 1192, 1200, 1208)}
    zm = _ZM(); _b3_out = {}
    for ent, v in (("t_fwd", b3_), ("t_a2", A2_), ("t_a3", A3_), ("t_a4", A4_), ("t_a5", A5_)):
        regs = {"x8": e_, "x30": SNT}
        if ent == "t_a2": regs["x22"], regs["x25"] = _b3_out["x22"], _b3_out["x25"]
        if ent == "t_a4": regs["x17"] = e_ + 1184
        for i in range(4): regs[f"x{10 + i}"] = (v >> (64 * i)) & M64
        _out_r = {}
        prod_counts[ent] = a64.a64_run(code_drv, lbl_drv, ent, regs, zm, out_regs=_out_r)
        if ent == "t_fwd": _b3_out = _out_r
    got = {a_: zm[a_] for a_ in want_no_z}
    assert got == want_no_z and set(zm) == set(want_no_z)

_M448 = (1 << 448) - 1
_BETA_T0, _BETA_T1, _BETA_T2, _BETA_SZ = cert.BETA_AP_T0_LO, cert.BETA_AP_T1_LO, cert.BETA_AP_T2_LO, cert.BETA_AP_BYTES
def _to_t448(v): return (((v % p) << 449) + p) // (2 * p) & _M448
_BETA_STEPS = (_to_t448(BETA), _to_t448((BETA * (1 << 86)) % p), _to_t448((BETA * (1 << 171)) % p))
_B_LATCH_BK, _B_META_BK = 0x0c00000000000480, 0x0c000000000004c0
_B_INIT_CUR_BK = (1 << 63) - (1 << 26)
class _BetaMem(_ZM):
    def __init__(self):
        super().__init__()
        self.latch_b = [None, None, None]
        self.latch_sq = [None, None, None]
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
            self.latch_sq = [words[0] & M64, words[2] & M64, words[4] & M64]
            return
        if SQ_T0_BASE <= a < SQ_T2_END:
            raise AssertionError(f"illegal ST64B SQ aperture target: {hex(a)}")
        for k_, w_ in enumerate(words): self[a + 8 * k_] = w_
    def __setitem__(self, a, v):
        if _BETA_T0 <= a < _BETA_T0 + 64:
            off = a - _BETA_T0
            assert (off & 7) == 0
            w = off >> 3
            if w < 3:
                lim = (1 << 40) if w == 0 else (1 << 39)
                assert 0 <= v < lim, (w, hex(v))
                self.latch_b[w] = v
            return
        if _BETA_T0 + 64 <= a < _BETA_T0 + _BETA_SZ or _BETA_T1 <= a < _BETA_T1 + _BETA_SZ or _BETA_T2 <= a < _BETA_T2 + _BETA_SZ:
            raise AssertionError(f"illegal write to read-only BETA_TBL aperture {hex(a)}")
        if SQ_T0_BASE <= a < SQ_T2_END:
            raise AssertionError(f"illegal scalar write to SQ_TBL aperture {hex(a)}")
        if a == _B_LATCH_BK + 8:
            self.b_latched = (dict.__getitem__(self, _B_LATCH_BK), v)
        if Y_VIEW <= a < Y_VIEW + (1 << 37) and self.b_latched is not None:
            self.b_frames.setdefault(self.b_latched, {})[a - Y_VIEW] = v
        super().__setitem__(a, v)
    def __getitem__(self, a):
        if Y_VIEW <= a < Y_VIEW + (1 << 37) and self.b_latched is not None:
            return self.b_frames.get(self.b_latched, {}).get(a - Y_VIEW, 0)
        return super().__getitem__(a)
    def __missing__(self, a):
        for w_, lo_, sh_ in ((0, _BETA_T0, 0), (1, _BETA_T1, 86), (2, _BETA_T2, 171)):
            if lo_ <= a < lo_ + _BETA_SZ:
                bk = self.latch_b[w_]
                assert bk is not None, f"BETA_{w_} read with no route latch"
                sub = a - lo_; row = sub >> 6; off = sub & 63
                if off == 56: return 0
                init_v = (_to_t448((BETA * (bk << (sh_ + 46))) % p) - (3 * (1 << 45) if w_ == 0 else 0)) & _M448
                val = (init_v + row * _BETA_STEPS[w_]) & _M448
                return (val >> (8 * off)) & M64
        for w_, lo_, hi_, nm_ in ((0, SQ_T0_BASE, SQ_T0_END, 'SQ_0'), (1, SQ_T1_BASE, SQ_T1_END, 'SQ_1'), (2, SQ_T2_BASE, SQ_T2_END, 'SQ_2')):
            if lo_ <= a < hi_:
                lk = self.latch_sq[w_]
                assert lk is not None, f"{nm_} read with no route latch"
                sub = a - lo_; idx = ((sub >> 6) << 64) | lk
                return row_value_words(nm_, 0, None, idx, 6, 0).get(sub & 63, 0)
        return 0
def _check_ffast_slot(mem_, base_, cv_):
    hat_ = sum(mem_[base_ + 8 * wi_] << (64 * wi_) for wi_ in range(6))
    err_num = (cv_ << 384) - hat_ * p
    assert 0 <= err_num <= p + (p * 7) // (1 << 19), (hex(cv_), err_num / p)

_G34_BK = 34 << 40
_wm = _BetaMem(); _wsp = _G34_BK + 0x4000000; _w29 = _G34_BK + 0x2000000; _wdrop = _G34_BK + 0x7210000
_wls = ([(_wsp, _wsp + 4096), (Y_VIEW, Y_VIEW + (1 << 37)), (_wdrop, _wdrop + 2048),
         (_BETA_T0, _BETA_T0 + _BETA_SZ), (_BETA_T1, _BETA_T1 + _BETA_SZ), (_BETA_T2, _BETA_T2 + _BETA_SZ),
         (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END)],
        [(_wsp, _wsp + 4096), (Y_VIEW, Y_VIEW + (1 << 37)), (_wdrop, _wdrop + 2048),
         (_BETA_T0, _BETA_T0 + 64), (SQ_T0_BASE, SQ_T0_BASE + 64)])
# Verify SQ_TBL-accelerated canonical fe_sqr_r (58 insns) and fe_sqr_f (62 insns) on edge + random inputs:
_sqc_rng = random.Random(SEED + 34)
for _zv in (0, 1, 2, p - 1, p - 2, (1 << 30) - 1, 1 << 255, p - C0 + 1, *(_sqc_rng.randrange(p) for _ in range(32))):
    _sqm = _BetaMem(); _r_sq = {"x4": C0, "x30": SNT}
    for _i in range(4): _r_sq[f"x{10 + _i}"] = (_zv >> (64 * _i)) & M64
    _csqr = a64.a64_run(code_drv, lbl_drv, "fe_sqr_r", _r_sq, _sqm, ls64=_wls, out_regs=_r_sq)
    _got_r = sum(_r_sq[f"x{10 + _i}"] << (64 * _i) for _i in range(4))
    assert _csqr == 58 and _got_r == (_zv * _zv) % p and _got_r < p, (_csqr, hex(_zv), hex(_got_r))
    put(_sqm, _wsp + 64, _zv)
    _csqf = a64.a64_run(code_drv, lbl_drv, "fe_sqr_f", {"x0": _wsp + 96, "x1": _wsp + 64, "x4": C0, "x30": SNT}, _sqm, ls64=_wls)
    _got_f = sum(_sqm[_wsp + 96 + 8 * _i] << (64 * _i) for _i in range(4))
    assert _csqf == 62 and _got_f == (_zv * _zv) % p and _got_f < p, (_csqf, hex(_zv), hex(_got_f))
_yb, _yy = Ys[0]; _yA = _yy * _yy % p; _yb2 = _yb * _yb % p; _yb3 = pow(_yb, 3, p)
put(_wm, _wsp + 448, _yb); put(_wm, _wsp + 480, _yy)
_wm[_wsp + 384] = C0; _wm[_wsp + 1016] = 1
_wm[_w29 + 2240] = Y_VIEW; _wm[_w29 + 2248] = 1007; _wm[_w29 + 2256] = (0x555 << 10) | 7
_wm[_w29 + 2264] = 3; _wm[_w29 + 2272] = 1000; _wm[_w29 + 2280] = _wdrop
_cnt_words = a64.a64_run(code_drv, lbl_drv, "t_words", {"sp": _wsp, "x4": C0, "x29": _w29, "x30": SNT}, _wm, ls64=_wls)
assert _wm[_w29 + 2264] == 4 and _cnt_words == cert.YR_WORDS_NEW, (_cnt_words, cert.YR_WORDS_NEW)
_wkey = ((((_yb3 >> 202) << 10) | 7) & M64, 7)
assert _wm.b_latched == _wkey and _wm.b_meta[_wkey] == _B_INIT_CUR_BK + 1
_wbf = _wm.b_frames[_wkey]
_want_all = yptr_words_24(_yb3 & ((1 << 202) - 1), _yA, 0)
_want_all[1248] = 0x555 | (3 << 42)
for _col in range(6): _want_all[1280 + 64 * _col + 56] = 0
for _off, _val in ((768, pow(_yA, 6, p)), (896, pow(_yA, 6, p)), (1216, pow(_yA, 4, p))):
    for _i in range(4): _want_all[_off + 8 * _i] = (_val >> (64 * _i)) & M64
for _i in range(2):
    _want_all[560 + 8 * _i] = (_yA >> (64 * _i)) & M64
    _want_all[624 + 8 * _i] = (_yA >> (64 * (_i + 2))) & M64
_consts_w = [_yb, BETA*_yb%p, _yb2, BETA*_yb2%p, (-_yb*_yy)%p, BETA*_yb*_yy%p, BETA2*_yy%p, (-_yy)%p, (-_yb2*_yy)%p, BETA*_yb2*_yy%p]
_ff_addrs = set()
for _ci, _cv in enumerate(_consts_w):
    _check_ffast_slot(_wbf, FF_OFFS[_ci], _cv)
    for _wi in range(6): _ff_addrs.add(FF_OFFS[_ci] + 8 * _wi)
_got_frame = {a_: v_ for a_, v_ in _wbf.items() if a_ not in _ff_addrs}
assert _got_frame == _want_all, [hex(a_) for a_ in set(_want_all) | set(_got_frame) if _got_frame.get(a_) != _want_all.get(a_)]
# End-to-end strict write-before-read integration test on 0xDEADBEEFCAFEBABE-poisoned B_DATA backing (ZERO yboot_yzero / ZERO Python Y_VIEW synthesis!):
_e2e_frames = []
for _u_e2e in range(2):
    _wm_e = _BetaMem(); _yb_e, _yy_e = Ys[_u_e2e]; _yb3_e = pow(_yb_e, 3, p)
    put(_wm_e, _wsp + 448, _yb_e); put(_wm_e, _wsp + 480, _yy_e)
    _wm_e[_wsp + 384] = C0; _wm_e[_wsp + 1016] = 1
    _wm_e[_w29 + 2240] = Y_VIEW; _wm_e[_w29 + 2248] = 1007; _wm_e[_w29 + 2256] = (0x555 << 10) | 7
    _wm_e[_w29 + 2264] = _u_e2e; _wm_e[_w29 + 2272] = 1000; _wm_e[_w29 + 2280] = _wdrop
    _c_e = a64.a64_run(code_drv, lbl_drv, "t_words", {"sp": _wsp, "x4": C0, "x29": _w29, "x30": SNT}, _wm_e, ls64=_wls)
    assert _c_e == cert.YR_WORDS_NEW
    _wk_e = ((((_yb3_e >> 202) << 10) | 7) & M64, 7)
    _e2e_frames.append(dict(_wm_e.b_frames[_wk_e]))
_POISON64 = 0xDEADBEEFCAFEBABE
_POISON64_ALT = 0x5A5A5A5A5A5A5A5A
_LD64B_DISCARD_TAIL = frozenset(Y_VIEW + 2048 * _u + _o for _u in (0, 1) for _o in (1256, 1264, 1272))
class _StrictDirectBMem(DirectHomeMem):
    def __init__(self, homes_, written_y_, poison_):
        super().__init__(homes_)
        self._written_y = written_y_
        for _a in range(Y_VIEW, Y_VIEW + 4096, 8):
            dict.__setitem__(self, _a, poison_)
    def __getitem__(self, a):
        if Y_VIEW <= a < Y_VIEW + 4096:
            if a not in self._written_y and a not in _LD64B_DISCARD_TAIL:
                raise KeyError(('unwritten_y_view_read', hex(a)))
            return dict.__getitem__(self, a)
        return super().__getitem__(a)
def _run_direct_b_e2e(drop_addr=None, poison=_POISON64):
    _written_y = set()
    _homes_e = {}
    _mem_e = _StrictDirectBMem(_homes_e, _written_y, poison)
    assert a64.a64_run(code_pi, lbl_pi, "xframe_init", {"x0": G34_SCRATCH_K6, "x30": SNT}, _mem_e) == cert.XFRAME_INIT
    for _q in range(12):
        put(_mem_e, G34_SCRATCH_K6 + 2048 + 64 * _q + 16, As[2 * _q + 1])
        _mem_e[G34_SCRATCH_K6 + 2048 + 64 * _q + 48] = (As[2 * _q + 1] - As[2 * _q]) % p
    for _pi in range(6):
        for _si in (0, 1):
            _pol = POLY16[4 + 2 * _pi + _si]
            put(_mem_e, G34_SCRATCH_K6 + 2816 + 64 * _pi + 32 * _si, (_pol[0] + _pol[1] * (S_HIGH + 7)) % p)
    for _hi in range(2):
        for _si in (0, 1):
            _pol = POLY16[2 * _hi + _si]
            put(_mem_e, G_SUB_CONST + 64 * _hi + 32 * _si, (_pol[0] + _pol[1] * (S_HIGH + 7)) % p)
    for _u_e, _fr in enumerate(_e2e_frames):
        for _off_e, _val_e in _fr.items():
            _ea = Y_VIEW + 2048 * _u_e + _off_e
            if _ea == drop_addr: continue
            dict.__setitem__(_mem_e, _ea, _val_e)
            _written_y.add(_ea)
    _GLD_E = ([(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
              + [(Y_VIEW, Y_VIEW + (1 << 37)), (Z_AP_LO, Z_AP_HI), (cert.T_AP_LO, cert.T_AP_HI),
                 (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END),
                 (0x0100_0000_0000_0000, 0x0800_0000_0000_0000), (0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)])
    _GST_E = ([(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "G34_CTRL_MMIO")]
              + [(Y_VIEW, Y_VIEW + (1 << 37)), (T_LATCH_BASE, T_LATCH_END), (SQ_T0_BASE, SQ_T0_BASE + 64)]
              + [(sub_base(f_), sub_base(f_) + 64) for f_ in range(0, 96, 2)])
    _rho_e = 0x123456789abcdef123456789abcdef123456789abcdef123456789abcdef1
    _rf = {"x0": 48, "x1": Y_VIEW + 768, "x3": FWD_ACC_END - 512, "x28": G_SUB_CONST, "sp": (34 << 40) + 0x7000000, "x30": SNT}
    for _i, _v in enumerate(limbs(_rho_e)): _rf[f"x{24 + _i}"] = _v
    a64.a64_run(code_leaf, lbl_leaf, "fwd", _rf, _mem_e, ls64=(_GLD_E, _GST_E), out_regs=_rf, limit=20000000)
    _inv_e = pow(sum(_rf[f"x{24 + _i}"] << (64 * _i) for _i in range(4)) % p, -1, p)
    _rb = {"x3": 0x1234567800000000, "x6": FWD_ACC_END, "sp": Y_VIEW + 2048, "x30": SNT}
    _rb["x0"], _rb["x2"], _rb["x14"], _rb["x15"] = limbs(_inv_e)
    a64.a64_run(code_leaf, lbl_leaf, "bwd", _rb, _mem_e, ls64=(_GLD_E, _GST_E), out_regs=_rb, limit=20000000)
    assert _rf["x0"] == 0 and _rb["x5"] == 0
    return _mem_e, extract_home_records(_homes_e)
_mem_e2e, _em_e2e = _run_direct_b_e2e(poison=_POISON64)
_mem_e2e_alt, _em_e2e_alt = _run_direct_b_e2e(poison=_POISON64_ALT)
assert sorted(_em_e2e) == sorted(_em_e2e_alt)
assert sorted((d1, d2, p45, q38) for d1, d2, p45, q38, *_ in _em_e2e) == sorted(res_ok["exp_full"])
assert all(dict.__getitem__(_mem_e2e, Y_VIEW + 2048 * _u + _o) == _POISON64 for _u in (0, 1) for _o in (0, 56, 64, 640, 1024, 1256, 1264, 1272, 1664, 2032, 2040))
try:
    _run_direct_b_e2e(drop_addr=Y_VIEW + 768)
    nc_unwritten_yview_read_rejected = False
except KeyError as _ke_e2e:
    nc_unwritten_yview_read_rejected = (_ke_e2e.args[0] == ('unwritten_y_view_read', hex(Y_VIEW + 768)))
assert nc_unwritten_yview_read_rejected
# Direct fe_inv + ordinary/mining yround verification (1-chain & 2-chain exact counts + all 33 Y_VIEW frames + C_new):
def _ec_add_yr(P_, Q_):
    x1_, y1_ = P_; x2_, y2_ = Q_
    if x1_ == x2_:
        l_ = (3 * x1_ * x1_ * pow((2 * y1_) % p, p - 2, p)) % p
    else:
        l_ = ((y2_ - y1_) * pow((x2_ - x1_) % p, p - 2, p)) % p
    x3_ = (l_ * l_ - x1_ - x2_) % p; y3_ = (l_ * (x1_ - x3_) - y1_) % p
    return (x3_, y3_)
_inv_m = _BetaMem()
for _iv_in in (_yb, 1, p - 1, p + 1, (1 << 256) - 1, (1 << 256) - 2):
    put(_inv_m, _wsp + 64, _iv_in)
    _ir = {"sp": _wsp, "x0": _wsp + 96, "x1": _wsp + 64, "x4": C0, "x26": 0x1111222233334444, "x27": 0x5555666677778888, "x30": SNT}
    _iro = {}
    _cnt_inv = a64.a64_run(code_drv, lbl_drv, "fe_inv", _ir, _inv_m, out_regs=_iro, ls64=_wls)
    _iv_out = sum(_inv_m[_wsp + 96 + 8 * _i] << (64 * _i) for _i in range(4))
    assert _cnt_inv == cert.INV and _iv_out < p and (_iv_out * (_iv_in % p)) % p == 1
    assert _iro["x26"] == 0x1111222233334444 and _iro["x27"] == 0x5555666677778888
# Adversarial boundary checks on non-canonical REDC_NC_OUT (fe_mul_r_nc) and SQR_TBL_NC_BODY_H (fe_sqr1_nc_h):
for _na, _nb in (((1 << 256) - 1, (1 << 256) - 1), (p - 1, p - 1), (p, p), (p - 1, (1 << 256) - 1), ((1 << 256) - C0, (1 << 256) - 1)):
    put(_inv_m, _wsp + 128, _nb)
    _mr = {"sp": _wsp, "x2": _wsp + 128, "x4": C0, "x10": _na & M64, "x11": (_na >> 64) & M64, "x12": (_na >> 128) & M64, "x13": (_na >> 192) & M64, "x26": 0x7400000000000000, "x27": 0x7800000000000000, "x30": SNT}
    _mro = {}
    _cmn = a64.a64_run(code_drv, lbl_drv, "fe_mul_r_nc", _mr, _inv_m, out_regs=_mro, ls64=_wls)
    _mv = _mro["x10"] | (_mro["x11"] << 64) | (_mro["x12"] << 128) | (_mro["x13"] << 192)
    assert _cmn == 92 and 0 <= _mv < (1 << 256) and _mv % p == (_na * _nb) % p and _mro["x26"] == 0x7400000000000000 and _mro["x27"] == 0x7800000000000000
    _sr = {"sp": _wsp, "x4": C0, "x10": _na & M64, "x11": (_na >> 64) & M64, "x12": (_na >> 128) & M64, "x13": (_na >> 192) & M64, "x26": 0x7400000000000000, "x27": 0x7800000000000000, "x30": SNT}
    _sro = {}
    _csn = a64.a64_run(code_drv, lbl_drv, "fe_sqr1_nc_h", _sr, _inv_m, out_regs=_sro, ls64=_wls)
    _sv = _sro["x10"] | (_sro["x11"] << 64) | (_sro["x12"] << 128) | (_sro["x13"] << 192)
    assert _csn == 52 and 0 <= _sv < (1 << 256) and _sv % p == (_na * _na) % p and _sro["x26"] == 0x7400000000000000 and _sro["x27"] == 0x7800000000000000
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
    # Verify chain 0 all 33 emitted full 21-line Y_VIEW frames in B_DATA[slot] + updated C + 33*S:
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
            _key_y = ((((_b3_ >> 202) << 10) | 9) & M64, 0)
            _fidx = _seen_idx.get(_key_y, 0); _seen_idx[_key_y] = _fidx + 1
            _fbase = 2048 * _fidx; _fbf = _ym.b_frames[_key_y]
            _wf = yptr_words_24(_b3_ & ((1 << 202) - 1), _Ay_, _fbase); _wf[_fbase + 1248] = 0x321 | (_q_y << 42)
            for _col in range(6): _wf[_fbase + 1280 + 64 * _col + 56] = 0
            for _off, _val in ((768, pow(_Ay_, 6, p)), (896, pow(_Ay_, 6, p)), (1216, pow(_Ay_, 4, p))):
                for _i in range(4): _wf[_fbase + _off + 8 * _i] = (_val >> (64 * _i)) & M64
            for _i in range(2):
                _wf[_fbase + 560 + 8 * _i] = (_Ay_ >> (64 * _i)) & M64
                _wf[_fbase + 624 + 8 * _i] = (_Ay_ >> (64 * (_i + 2))) & M64
            assert {a_: _fbf[a_] for a_ in _wf} == _wf, (_q_y,)
            for _ci2, _cv2 in enumerate([_bx, BETA*_bx%p, _b2_, BETA*_b2_%p, (-_bx*_by)%p, BETA*_bx*_by%p, BETA2*_by%p, (-_by)%p, (-_b2_*_by)%p, BETA*_b2_*_by%p]):
                _check_ffast_slot(_fbf, _fbase + FF_OFFS[_ci2], _cv2)
        else:
            _fe = _out0 + 512 * _q_y
            assert sum(_ym[_fe + 376 + 8 * _i] << (64 * _i) for _i in range(4)) == _Ay_, (_q_y,)
    _Cnew = _ec_add_yr(_C0, _kSs[33])
    assert sum(_ym[_cb0 + 8 * _i] << (64 * _i) for _i in range(4)) == _Cnew[0]
    assert sum(_ym[_cb0 + 32 + 8 * _i] << (64 * _i) for _i in range(4)) == _Cnew[1]
    return _cnt_y
_cy1 = _run_yround_test(1, 1); _cy2 = _run_yround_test(2, 1)
assert _cy1 == cert.YR_FIX + cert.YR_BLK and _cy2 - _cy1 == cert.YR_BLK, (_cy1, _cy2)
_cym1 = _run_yround_test(1, 0); _cym2 = _run_yround_test(2, 0)
assert _cym1 <= cert.YR_FIX + cert.YR_BLK_MINE and _cym2 - _cym1 == cert.YR_BLK_MINE, (_cym1, _cym2)
res_producer = dict(vectors=200, insns_b3=prod_counts["t_fwd"] - 1, insns_a2=prod_counts["t_a2"] - 1,
                    insns_a3=prod_counts["t_a3"] - 1, insns_a4=prod_counts["t_a4"] - 1, insns_a5=prod_counts["t_a5"] - 1,
                    full_words_insns=_cnt_words, full_words_checked=len(_want_all) + 60, owner_expand_verified=True,
                    fe_sqr_r_insns=58, fe_sqr_f_insns=62, fe_inv_insns=_cnt_inv,
                    yr_fix=_cy1 - (_cy2 - _cy1), yr_blk=_cy2 - _cy1, yr_blk_mine=_cym2 - _cym1)

# 4b. Direct SQ_TBL execution verifying exact mod-p formula z^2 - (c1+c4)*2^128 - c2*2^192 - c3*2^256 (mod p)
_LT = (K / "leaf.s").read_text()
_GLD = ([(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
        + [(Z_AP_LO, Z_AP_HI), (cert.T_AP_LO, cert.T_AP_HI),
           (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END)])
code_sq, lbl_sq = a64.a64_load(_LT[:_LT.index(".globl fwd")] + "\n.globl t_sq\nt_sq:\nSQ_TBL x8,x9,x10,x11\nt_sq_end:\nret\n")
def sq_run_and_model(z_val):
    mem_sq = DirectHomeMem({})
    z0, z1, z2, z3 = (z_val >> 0) & M64, (z_val >> 64) & M64, (z_val >> 128) & M64, (z_val >> 192) & M64
    out_sq = {}
    _s22 = {f"x{k}": 0xCAFE0000 + k for k in range(22, 28)}
    regs_sq = dict(x4=C0, x8=z0, x9=z1, x10=z2, x11=z3, x20=SQ_T0_BASE, x21=SQ_T2_BASE, x29=G34_SCRATCH_K6, x30=SNT)
    regs_sq.update(_s22)
    cnt_sq = a64.a64_run(code_sq, lbl_sq, "t_sq", regs_sq,
                         mem_sq, ls64=(_GLD, [(SQ_T0_BASE, SQ_T0_BASE + 64)]), stop_pc=lbl_sq["t_sq_end"][0], out_regs=out_sq)
    assert cnt_sq == 43 and out_sq["x29"] == G34_SCRATCH_K6 and all(out_sq[k] == v for k, v in _s22.items()), cnt_sq
    got_sq = out_sq["x16"] + (out_sq["x17"] << 64) + (out_sq["x18"] << 128) + (out_sq["x19"] << 192)
    c_ = z0 & mask(30); m_ = 2 * c_
    hi0 = (m_ * z0) >> 64; s1 = ((m_ * z1) & M64) + hi0; c1 = s1 >> 64
    hi1 = (m_ * z1) >> 64; s2 = ((m_ * z2) & M64) + hi1; c2 = s2 >> 64
    hi2 = (m_ * z2) >> 64; s3 = ((m_ * z3) & M64) + hi2; c3 = s3 >> 64
    hi3 = (m_ * z3) >> 64
    a_ = (z_val >> 30) & mask(113); b_ = (z_val >> 143) & mask(113)
    t0_ = (SQ_K0 * a_ * a_ - SQ_BIAS) % p; t1_ = (SQ_K1 * b_ * b_) % p; t2_ = (SQ_K2 * (a_ + b_) * (a_ + b_)) % p
    cz_low = ((m_ * z0) & M64) + ((s1 & M64) << 64) + ((s2 & M64) << 128) + ((s3 & M64) << 192)
    tot_ = t0_ + t1_ + t2_ + cz_low + (hi3 << 256)
    car_ = tot_ >> 256; low256_ = tot_ & ((1 << 256) - 1)
    delta_ = (car_ + (1 << 28)) * C0 - c_ * c_
    assert 0 < delta_ < (1 << 64)
    c4 = ((low256_ & ((1 << 128) - 1)) + delta_) >> 128
    want_mod_p = (z_val * z_val - (c1 + c4) * (1 << 128) - c2 * (1 << 192) - c3 * (1 << 256)) % p
    assert got_sq % p == want_mod_p
    return (c1, c2, c3, c4), got_sq % p, z_val * z_val % p

sq_rng = random.Random(SEED + 19)
sq_vecs = [sq_rng.getrandbits(256) for _ in range(30)] + [0, 1, p - 1, (1 << 256) - 1]
_c_max = (1 << 30) - 1; _m_max = 2 * _c_max
_z_hi = (((_m_max - 1) << 64) - 1) // _m_max
sq_vecs.append(M64 | (_z_hi << 64) | (1 << 128) | (1 << 192))
sq_vecs.append(M64 | (_z_hi << 64) | (_z_hi << 128) | (1 << 192))
sq_vecs.append(M64 | (_z_hi << 64) | (_z_hi << 128) | (_z_hi << 192))
for _k4 in range(1, 50):
    _cand_sq = (_k4 << 128) % p
    if pow(_cand_sq, (p - 1) // 2, p) == 1:
        sq_vecs.append(pow(_cand_sq, (p + 1) // 4, p)); break
_sq_hits = [0, 0, 0, 0]; _sq_drop_rej = [False, False, False, False]
_sq_w = (1 << 128, 1 << 192, 1 << 256, 1 << 128)
for _zv in sq_vecs:
    _cs, _got_p, _z2_p = sq_run_and_model(_zv)
    for _ii in range(4):
        _sq_hits[_ii] += _cs[_ii]
        if _cs[_ii]:
            _omit = (_z2_p - sum(_cs[_jj] * _sq_w[_jj] for _jj in range(4) if _jj != _ii)) % p
            if _got_p != _omit: _sq_drop_rej[_ii] = True
assert all(h_ >= 1 for h_ in _sq_hits)
nc_sq_tbl_drops_exact = all(_sq_drop_rej)
assert nc_sq_tbl_drops_exact
res_sq_fold = dict(sq_tbl_vectors=len(sq_vecs), sq_tbl_drop_hits=_sq_hits)

# 4c. Integrated builder-to-reader sparse-memory round-trip (1 Y x 24 X = 144 leaves; every consumed
#     table word is written strictly by the executed AArch64 builders, while the 4 unconsumed padding
#     words +128..+159 of Z slice 2 are poisoned with 0xdeadbeefcafebabe to verify EO_INC ignores them):
_rt_shared, _rt_sq0, _rt_sq1, _rt_sq2 = set(), set(), set(), set()
class _TraceMem(DirectHomeMem):
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None:
            fam, sub_off = dt; latch = self.latches[fam]
            kind, k, jj, idx, rb, sh = bank_row(fam, latch, sub_off)
            _rt_shared.add((fam, latch, sub_off >> rb, kind, k, jj, idx, rb, sh))
        elif SQ_T0_BASE <= a < SQ_T0_END: _rt_sq0.add((self.latch_sq0, (a - SQ_T0_BASE) >> 6))
        elif SQ_T1_BASE <= a < SQ_T1_END: _rt_sq1.add((self.latch_sq1, (a - SQ_T1_BASE) >> 6))
        elif SQ_T2_BASE <= a < SQ_T2_END: _rt_sq2.add((self.latch_sq2, (a - SQ_T2_BASE) >> 6))
        return super().__missing__(a)
_tr_res = run_leaf_pipeline(nys=1, mem_factory=_TraceMem)
assert _tr_res["matched"] == 144

_rt_route = a64.a64_load(_rt_raw[_rt_raw.index('.globl tbld\n'):_rt_raw.index('.globl tinit\n')] + "\n" + _rt_raw[_rt_raw.index('// 6-insn/fast-row'):_rt_raw.index('.globl ovf_scan0\n')] + "\n" + _rt_raw[_rt_raw.index('// Global 448-bit'):])
_RT_SLO, _RT_SP, _RT_AB = 0x800000, 0x810000, 0x814000
_M192 = (1 << 192) - 1
def _to_t192(v): return (((v % p) << 193) + p) // (2 * p) & _M192
def _put_n(m_, a_, v_, n_):
    for i_ in range(n_): m_[a_ + 8 * i_] = (v_ >> (64 * i_)) & M64
def _rt_run(prog, entry, bmem, regs, blo=None, bhi=None, drop_addr=None):
    class _BM(dict):
        def __init__(self): super().__init__(); self.min_sp = _RT_SP; self.written = set()
        def _chk_addr(self, a):
            if blo is not None and a >= (1 << 48): assert blo <= a < bhi, (hex(a), hex(blo), hex(bhi))
        def __missing__(self, a): self._chk_addr(a); return 0
        def __getitem__(self, a): self._chk_addr(a); return super().__getitem__(a)
        def instruction(self, pc, op, args, r, ev):
            assert _RT_SLO <= r['sp'] <= _RT_SP
            if r['sp'] < self.min_sp: self.min_sp = r['sp']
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
_rt_counts = dict(tbld=0, tbld_p1_dir=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq=0)
def _rt_split_2l(step192_):
    step192_ &= _M192; lo_ = step192_ & M64
    if lo_ >= (1 << 63): return (((step192_ >> 64) + 1) & M128, lo_ - (1 << 64))
    return ((step192_ >> 64) & M128, lo_)
def _rt_s64(v_): return (v_ & M64, M64 if v_ < 0 else 0)
def _rt_p1_dir(dst_blk, s0, t0, ds, dt, row_stride, n_rows, blo, bhi):
    is_pm = (dt > p // 2)
    dt_mag = (p - dt) % p if is_pm else dt
    m256 = (1 << 256) - 1
    G_s = m256 - 96 * ds if 96 * ds <= m256 else 0
    G_t = (96 * dt_mag if 96 * dt_mag <= m256 else m256) if is_pm else (m256 - 96 * dt_mag if 96 * dt_mag <= m256 else 0)
    bm = {}
    put(bm, _RT_AB+0, s0); put(bm, _RT_AB+32, t0); put(bm, _RT_AB+64, ds); put(bm, _RT_AB+96, dt_mag)
    put(bm, _RT_AB+128, G_s); put(bm, _RT_AB+160, G_t)
    put(bm, _RT_AB+192, ds); put(bm, _RT_AB+224, dt)
    fn = 'tbld_p1_dir_pm' if is_pm else 'tbld_p1_dir_pp'
    return _rt_run(_rt_route, fn, bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=row_stride, x5=row_stride), blo, bhi)
def _rt_fe1_dir(dst_blk, t0_, t1_, s0_, s1_, n_rows, blo, bhi):
    Ia_, fa_ = _rt_split_2l(s0_); Ib_, fb_ = _rt_split_2l(s1_)
    Da_l, Da_s = _rt_s64(128 * fa_); Db_l, Db_s = _rt_s64(128 * fb_)
    fa_l, fa_s = _rt_s64(fa_); fb_l, fb_s = _rt_s64(fb_)
    bm = {}
    _put_n(bm, _RT_AB+0, t0_, 3); _put_n(bm, _RT_AB+24, t1_, 3)
    _put_n(bm, _RT_AB+48, Ia_, 2); _put_n(bm, _RT_AB+64, Ib_, 2)
    bm[_RT_AB+80], bm[_RT_AB+88] = Da_l, Da_s; bm[_RT_AB+96], bm[_RT_AB+104] = Db_l, Db_s
    bm[_RT_AB+112], bm[_RT_AB+120] = fa_l, fa_s; bm[_RT_AB+128], bm[_RT_AB+136] = fb_l, fb_s
    _put_n(bm, _RT_AB+144, s0_, 3); _put_n(bm, _RT_AB+168, s1_, 3)
    return _rt_run(_rt_route, 'tbld_fe1', bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=256), blo, bhi)
def _rt_o2_dir(dst_blk, o2_0, o2_d, t0_, t1_, s0_, s1_, n_rows, blo, bhi):
    Ia_, fa_ = _rt_split_2l(s0_); Ib_, fb_ = _rt_split_2l(s1_)
    Da_l, Da_s = _rt_s64(16 * fa_); Db_l, Db_s = _rt_s64(16 * fb_)
    fa_l, fa_s = _rt_s64(fa_); fb_l, fb_s = _rt_s64(fb_)
    m256 = (1 << 256) - 1
    G_o2 = m256 - 32 * o2_d if 32 * o2_d <= m256 else 0
    bm = {}
    put(bm, _RT_AB+0, o2_0); _put_n(bm, _RT_AB+32, t0_, 3); _put_n(bm, _RT_AB+56, t1_, 3)
    put(bm, _RT_AB+80, o2_d)
    bm[_RT_AB+112] = fa_l; _put_n(bm, _RT_AB+120, Ia_, 2)
    bm[_RT_AB+136] = fb_l; _put_n(bm, _RT_AB+144, Ib_, 2)
    put(bm, _RT_AB+160, G_o2)
    bm[_RT_AB+192], bm[_RT_AB+200] = Da_l, Da_s
    bm[_RT_AB+208], bm[_RT_AB+216] = Db_l, Db_s; bm[_RT_AB+224], bm[_RT_AB+232] = fa_s, fb_s
    put(bm, _RT_AB+240, o2_d); _put_n(bm, _RT_AB+272, s0_, 3); _put_n(bm, _RT_AB+296, s1_, 3)
    return _rt_run(_rt_route, 'tbld_o2_fe1_dir', bm, dict(x0=dst_blk, x1=_RT_AB, x2=n_rows, x3=1, x4=256), blo, bhi)
for fam, latch, r_phys, kind, k, jj, idx, rb, sh in sorted(_rt_shared):
    blo = sub_base(fam); bhi = blo + _fam_bank_sz(fam)
    dst = blo + (r_phys << rb); bk = _rt_banks.setdefault((fam, latch), {})
    if kind in ('Z', 'Z2', 'ZZ2'):
        c = XCOEFFS[jj]
        if kind == 'ZZ2':
            r_blk = r_phys & ~15; dst_blk = blo + (r_blk << 8)
            dz = ((latch >> 14) & mask(50)) << 103
            dz2_0 = ((latch & mask(14)) << 102) | (r_blk << 116)
            stp2 = 1 << 116
            out_m = _rt_p1_dir(dst_blk, (c["E0_z"]*dz + c["E0_z2"]*dz2_0)%p, (c["E2_z"]*dz + c["E2_z2"]*dz2_0)%p, (c["E0_z2"]*stp2)%p, (c["E2_z2"]*stp2)%p, 256, 16, blo, bhi)
            _rt_copy_strict(out_m, dst, 64, bk); _rt_counts['tbld_p1_dir'] += 1
            out_m = _rt_p1_dir(dst_blk+64, (c["O0_z"]*dz + c["O0_z2"]*dz2_0)%p, (c["O1_z"]*dz + c["O1_z2"]*dz2_0)%p, (c["O0_z2"]*stp2)%p, (c["O1_z2"]*stp2)%p, 256, 16, blo, bhi)
            _rt_copy_strict(out_m, dst+64, 64, bk); _rt_counts['tbld_p1_dir'] += 1
            e1_0 = (c["E1_z"]*dz + c["E1_z2"]*dz2_0)%p; e1_d = (c["E1_z2"]*stp2)%p
            o2_0 = (c["O2_z2"]*dz2_0)%p; o2_d = (c["O2_z2"]*stp2)%p
            t0_ = (_to_t192((-BETA2*e1_0)%p) + (1 << 63)) & _M192
            t1_ = (_to_t192((-e1_0)%p) + (1 << 63)) & _M192
            s0_ = _to_t192((-BETA2*e1_d)%p); s1_ = _to_t192((-e1_d)%p)
            out_m = _rt_o2_dir(dst_blk+128, o2_0, o2_d, t0_, t1_, s0_, s1_, 16, blo, bhi)
            _rt_copy_strict(out_m, dst+128, 64, bk); _rt_counts['tbld_o2_fe1_dir'] += 1
        else:
            is_z2 = (kind == 'Z2')
            r_bits = 38 if is_z2 else 39
            r_blk = r_phys & ~15; dst_blk = blo + (r_blk << 8)
            if k == 0: dval = latch + (r_blk << 64); stp = 1 << 64
            else:
                sh_hi = 154 if is_z2 else 153
                dval = (latch << 192) + (((~r_blk) & mask(r_bits)) << sh_hi); stp = (-(1 << sh_hi)) % p
            c0_ = c["E0_z2"] if is_z2 else c["E0_z"]; c1_ = c["E2_z2"] if is_z2 else c["E2_z"]
            c2_ = c["O0_z2"] if is_z2 else c["O0_z"]; c3_ = c["O1_z2"] if is_z2 else c["O1_z"]
            out_m = _rt_p1_dir(dst_blk, c0_*dval%p, c1_*dval%p, c0_*stp%p, c1_*stp%p, 256, 16, blo, bhi)
            _rt_copy_strict(out_m, dst, 64, bk); _rt_counts['tbld_p1_dir'] += 1
            out_m = _rt_p1_dir(dst_blk+64, c2_*dval%p, c3_*dval%p, c2_*stp%p, c3_*stp%p, 256, 16, blo, bhi)
            _rt_copy_strict(out_m, dst+64, 64, bk); _rt_counts['tbld_p1_dir'] += 1
            if not is_z2:
                e1_0 = c["E1_z"]*dval%p; e1_d = c["E1_z"]*stp%p
                t0_ = (_to_t192((-BETA2*e1_0)%p) + (1 << 63)) & _M192
                t1_ = (_to_t192((-e1_0)%p) + (1 << 63)) & _M192
                s0_ = _to_t192((-BETA2*e1_d)%p); s1_ = _to_t192((-e1_d)%p)
                out_m = _rt_fe1_dir(dst_blk+128, t0_, t1_, s0_, s1_, 16, blo, bhi)
                _rt_copy_strict(out_m, dst+160, 32, bk); _rt_counts['tbld_fe1'] += 1
                for zi in range(4): bk[dst + 128 + 8 * zi] = 0xDEADBEEFCAFEBABE
            else:
                e1_0 = (c["E1_z2"]*dval + (c["E1_0"] if k == 0 else 0))%p; e1_d = c["E1_z2"]*stp%p
                o2_0 = c["O2_z2"]*dval%p; o2_d = c["O2_z2"]*stp%p
                t0_ = (_to_t192((-BETA2*e1_0)%p) + (1 << 63)) & _M192
                t1_ = (_to_t192((-e1_0)%p) + (1 << 63)) & _M192
                s0_ = _to_t192((-BETA2*e1_d)%p); s1_ = _to_t192((-e1_d)%p)
                out_m = _rt_o2_dir(dst_blk+128, o2_0, o2_d, t0_, t1_, s0_, s1_, 16, blo, bhi)
                _rt_copy_strict(out_m, dst+128, 64, bk); _rt_counts['tbld_o2_fe1_dir'] += 1
    elif kind == 'K6_16':  # 7-bank joint K6_16 (FAM 120..126, R=47, 512-B) built by 8x tbld_p1_dir
        _, rdeg, rsh, pdeg, pbits, psh = K6_16_SPEC[k]
        r_row = idx & mask(47); r_blk = r_row & ~15; dst_blk = sub_base(fam) + (r_blk << 9)
        d_prev = (latch & mask(pbits)) if pbits else 0
        d_blk = ((latch >> pbits) << 47) | r_blk
        for pair in range(8):
            v0, v1 = 2 * pair, 2 * pair + 1
            al0, al1 = POLY16[v0][rdeg], POLY16[v1][rdeg]
            c0_ = (POLY16[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
            c1_ = (POLY16[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
            s0 = (c0_ + al0 * (d_blk << rsh)) % p; t0 = (c1_ + al1 * (d_blk << rsh)) % p
            ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
            out_m = _rt_p1_dir(dst_blk + 64 * pair, s0, t0, ds, dt, 512, 16, blo, bhi)
            _rt_copy_strict(out_m, dst + 64 * pair, 64, bk); _rt_counts['tbld_p1_dir'] += 1
    else:  # 5-bank joint K6_4 (FAM 127..131, R=49, 128-B) built by 2x tbld_p1_dir
        _, rdeg, rsh, pdeg, pbits, psh = K6_4_SPEC[k]
        r_row = idx & mask(49); r_blk = r_row & ~15; dst_blk = sub_base(fam) + (r_blk << 7)
        d_prev = (latch & mask(pbits)) if pbits else 0
        d_blk = ((latch >> pbits) << 49) | r_blk
        for pair in range(2):
            v0, v1 = 2 * pair, 2 * pair + 1
            al0, al1 = POLY16[v0][rdeg], POLY16[v1][rdeg]
            c0_ = (POLY16[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
            c1_ = (POLY16[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
            s0 = (c0_ + al0 * (d_blk << rsh)) % p; t0 = (c1_ + al1 * (d_blk << rsh)) % p
            ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
            out_m = _rt_p1_dir(dst_blk + 64 * pair, s0, t0, ds, dt, 128, 16, blo, bhi)
            _rt_copy_strict(out_m, dst + 64 * pair, 64, bk); _rt_counts['tbld_p1_dir'] += 1

for _pts_sq, _base_sq, _end_sq, _k_const, _bias_sq, _w4_sq, _banks_sq in (
    (_rt_sq0, SQ_T0_BASE, SQ_T0_END, SQ_K0, SQ_BIAS, SQ_T1_BASE, _rt_sq0_banks),
    (_rt_sq1, SQ_T1_BASE, SQ_T1_END, SQ_K1, 0, 0, _rt_sq1_banks),
    (_rt_sq2, SQ_T2_BASE, SQ_T2_END, SQ_K2, 0, 1 << 28, _rt_sq2_banks),
):
    _stp2_sq = (2 * _k_const * pow(2, 128, p)) % p
    for _k_sq, _r_sq in sorted(_pts_sq):
        _r_blk = _r_sq & ~7; _dst_blk = _base_sq + (_r_blk << 6); _dst_row = _base_sq + (_r_sq << 6)
        _xs_ = (_r_blk << 64) | _k_sq; _bm = {}
        for _ii, _vv in enumerate(((_k_const * _xs_ * _xs_ - _bias_sq) % p, (_k_const * (2 * _xs_ * (1 << 64) + (1 << 128))) % p, _stp2_sq)):
            put(_bm, _RT_AB + 32 * _ii, _vv)
        _out_sq = _rt_run(_rt_route, 'tbld_sq', _bm, dict(x0=_dst_blk, x1=_RT_AB, x2=1, x3=64, x4=_w4_sq), _base_sq, _end_sq)
        _rt_copy_strict(_out_sq, _dst_row, 64, _banks_sq.setdefault(_k_sq, {})); _rt_counts['tbld_sq'] += 1

# Negative control: omitted true-zero store (value == 0) caught by _rt_copy_strict!
_ad0_rt = sub_base(122)
_bm_zero = {}
for v_ in range(16):
    put(_bm_zero, _RT_AB + 64 * v_, 0); put(_bm_zero, _RT_AB + 64 * v_ + 32, 0)
_ok_z = _rt_run(_rt_route, 'tbld', _bm_zero, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=16, x5=512, x6=0), sub_base(122), sub_base(122) + cert.SUB_AP_64P)
assert dict.__getitem__(_ok_z, _ad0_rt) == 0 and _ad0_rt in _ok_z.written
_dropped_w = _rt_run(_rt_route, 'tbld', _bm_zero, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=16, x5=512, x6=0), sub_base(122), sub_base(122) + cert.SUB_AP_64P, drop_addr=_ad0_rt)
try: _rt_copy_strict(_dropped_w, _ad0_rt, 512, {}); nc_strict_omitted_zero_store = False
except KeyError as _ke: nc_strict_omitted_zero_store = (_ke.args[0] == ('builder_omitted_word', hex(_ad0_rt)))
assert nc_strict_omitted_zero_store

class _StrictFabricMem(DirectHomeMem):
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None:
            fam, sub_off = dt; latch = self.latches[fam]
            assert latch is not None and fam in cert._ALL_T_FAMS and sub_off < _fam_bank_sz(fam)
            bk = _rt_banks.get((fam, latch))
            if bk is None or a not in bk: raise KeyError(('missing_word', fam, hex(latch), hex(a)))
            return bk[a]
        for lo_, hi_, nm_, l_, banks_ in (
            (SQ_T0_BASE, SQ_T0_END, 'sq0', self.latch_sq0, _rt_sq0_banks),
            (SQ_T1_BASE, SQ_T1_END, 'sq1', self.latch_sq1, _rt_sq1_banks),
            (SQ_T2_BASE, SQ_T2_END, 'sq2', self.latch_sq2, _rt_sq2_banks),
        ):
            if lo_ <= a < hi_:
                assert l_ is not None; bk = banks_.get(l_)
                if bk is None or a not in bk: raise KeyError((f'missing_{nm_}', hex(l_), hex(a)))
                return bk[a]
        return super().__missing__(a)

_res_strict = run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
assert _res_strict["matched"] == 144 and len(_res_strict["emitted"]) == 144
assert sorted(_res_strict["emitted"]) == sorted(_tr_res["emitted"])
assert all(_res_strict["mem"].latches[f_] is None for f_ in range(132, 136))
assert _res_strict["c_fwd"] == cert.fwd_count(24) and cert.bwd_count_min(24) <= _res_strict["c_bwd"] <= cert.bwd_count(24)

# Multi-slice proof-of-independence check: find a real secp256k1 point Y_alt in a DIFFERENT 54-bit slice s_alt != s_slice
# sharing the EXACT SAME low 202 bits of b^3 and low 2 bits of canonical A^2 (so it addresses the exact same shared
# FAM 120/121 rows in _rt_banks), verify 144/144 exact EC leaves with only the 512-B per-G G_FWD_CONST updated for s_alt,
# plus negative control verifying mismatched G_FWD_CONST breaks leaf matches:
_b3_0 = pow(Ys[0][0], 3, p)
_b3_lo0 = _b3_0 & ((1 << 202) - 1)
_a2_lo0 = pow((_b3_0 + 7) % p, 2, p) & 3
_s_alt = None; _Y_alt = None
for _k_alt in range(1, 4096):
    _cand_s = (s_slice ^ (_k_alt * 0x2545f4914f6cdd)) & ((1 << 54) - 1)
    if _cand_s == s_slice: continue
    _b3a = (_cand_s << 202) | _b3_lo0
    if _b3a >= p: continue
    _Aya = (_b3a + 7) % p
    if (pow(_Aya, 2, p) & 3) != _a2_lo0: continue
    if pow(_Aya, (p - 1) // 2, p) == 1 and pow(_b3a, (p - 1) // 3, p) == 1:
        _xya = pow(_b3a, CUBE_EXP, p); _yya = pow(_Aya, (p + 1) // 4, p)
        if pow(_xya, 3, p) == _b3a and pow(_yya, 2, p) == _Aya:
            _s_alt = _cand_s; _Y_alt = (_xya, _yya); break
assert _Y_alt is not None and _s_alt != s_slice
class _SharedFwdMem(DirectHomeMem):
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None and dt[0] in (120, 121):
            fam, sub_off = dt; latch = self.latches[fam]
            bk = _rt_banks.get((fam, latch))
            assert bk is not None and a in bk, ('shared_fwd_row_mismatch', fam, hex(latch), hex(a))
            return bk[a]
        return super().__missing__(a)
_res_alt_slice = run_leaf_pipeline(nys=1, mem_factory=_SharedFwdMem, y_subset=[_Y_alt], s_override=_s_alt)
assert _res_alt_slice["matched"] == 144 and len(_res_alt_slice["emitted"]) == 144
_res_wrong_slice = run_leaf_pipeline(nys=1, mem_factory=_SharedFwdMem, y_subset=[_Y_alt], s_override=s_slice)
nc_wrong_slice_const_rejected = (_res_wrong_slice["matched"] == 0)
assert nc_wrong_slice_const_rejected

# End-to-end production multi-sub-slice integration test: run actual ytransport.s:yconsume -> ychunk -> leaf.s:fwd -> secp_fe.s:fe_inv -> quartic reload -> leaf.s:bwd -> CASP
# across TWO distinct populated 12-bit sub-slices (sub_a != sub_b) under the same 42-bit owner slice in ONE single-fe_inv chunk,
# starting from 0xDEADBEEFCAFEBABE-poisoned G34_SCRATCH_K6[+2816..+3199]!
_s_hi0 = s_slice >> 12; _sub_a = s_slice & 0xfff
_sub_b = (_sub_a + 1) if _sub_a < 4095 else (_sub_a - 1)
_s_slice_b = (_s_hi0 << 12) | _sub_b
_Y_sub_b = None
for _kb in range(1, 4096):
    _b3_b = (_s_slice_b << 202) | ((_b3_lo0 ^ (_kb * 0x9e3779b97f4a7c15)) & ((1 << 202) - 1))
    if _b3_b >= p: continue
    _Ab = (_b3_b + 7) % p
    if _Ab in As: continue
    if pow(_Ab, (p - 1) // 2, p) == 1 and pow(_b3_b, (p - 1) // 3, p) == 1:
        _xb = pow(_b3_b, CUBE_EXP, p); _yb = pow(_Ab, (p + 1) // 4, p)
        if pow(_xb, 3, p) == _b3_b and pow(_yb, 2, p) == _Ab:
            _Y_sub_b = (_xb, _yb); break
assert _Y_sub_b is not None and _sub_a != _sub_b
_code_e2e, _lbl_e2e = a64.a64_load((K / "ytransport.s").read_text() + "\n" + (K / "leaf.s").read_text() + "\n" + (K / "secp_fe.s").read_text())
_G_LS64_E2E = (
    [(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (Z_AP_LO, Z_AP_HI), (cert.T_AP_LO, cert.T_AP_HI),
       (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END),
       (0x0100_0000_0000_0000, 0x0800_0000_0000_0000), (0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)],
    [(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "G34_CTRL_MMIO")]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (T_LATCH_BASE, T_LATCH_END), (SQ_T0_BASE, SQ_T0_BASE + 64)]
    + [(sub_base(f_), sub_base(f_) + 64) for f_ in range(0, 96, 2)],
)
def _run_e2e_multi_sub(corrupt_lo_quartic=False):
    _homes_e2e = {}
    _sub_frames = {}
    for _sb_, _Yp_ in ((_sub_a, Ys[0]), (_sub_b, _Y_sub_b)):
        _fm = {}
        _b_, _yY_ = _Yp_; _B_ = (_yY_ * _yY_) % p; _b2_ = (_b_ * _b_) % p; _b3lo_ = pow(_b_, 3, p) & ((1 << 202) - 1)
        for _all_off in range(0, 2048, 8): _fm[Y_VIEW + _all_off] = 0xdeadbeefcafebabe
        _B6_ = pow(_B_, 6, p)
        put(_fm, Y_VIEW + 768, _B6_); put(_fm, Y_VIEW + 896, _B6_); put(_fm, Y_VIEW + 1216, pow(_B_, 4, p))
        for _ci_, _cv_ in enumerate([_b_, BETA*_b_%p, _b2_, BETA*_b2_%p, (-_b_*_yY_)%p, BETA*_b_*_yY_%p, BETA2*_yY_%p, (-_yY_)%p, (-_b2_*_yY_)%p, BETA*_b2_*_yY_%p]):
            for _wi_, _wv_ in enumerate(ffast_words(_cv_)): _fm[Y_VIEW + FF_OFFS[_ci_] + 8 * _wi_] = _wv_
        _fm[Y_VIEW + 560], _fm[Y_VIEW + 568] = _B_ & M64, (_B_ >> 64) & M64
        _fm[Y_VIEW + 624], _fm[Y_VIEW + 632] = (_B_ >> 128) & M64, (_B_ >> 192) & M64
        _fm[Y_VIEW + 1248] = (_sb_ << 1) | 0x200
        for _a_, _v_ in yptr_words_24(_b3lo_, _B_, Y_VIEW).items(): _fm[_a_] = _v_
        _sub_frames[_sb_] = _fm
    class _E2ESubMem(DirectHomeMem):
        def __init__(self):
            super().__init__(_homes_e2e)
            self._blatch = (0, 0)
            self._rc = 0
        def __setitem__(self, a, v):
            if a == 0x0c00_0000_0000_0480: self._blatch = (v, self._blatch[1]); return
            if a == 0x0c00_0000_0000_0488: self._blatch = (self._blatch[0], v); return
            super().__setitem__(a, v)
        def __getitem__(self, a):
            if a == 0x0c00_0000_0000_04c0:
                _sb_ = (self._blatch[0] >> 10) & 0xfff
                return ((1 << 63) - (1 << 26) + (1 if _sb_ in _sub_frames else 0)) & M64
            if a == 0x0c00_0000_0000_04c8: return (1 << 63) | 17
            if Y_VIEW <= a < Y_VIEW + 2048:
                _sb_ = (self._blatch[0] >> 10) & 0xfff
                return _sub_frames[_sb_].get(a, 0)
            return super().__getitem__(a)
        def rndr(self):
            self._rc += 1
            return (0x123456789abcdef1 * self._rc) & M64
    _me = _E2ESubMem()
    assert a64.a64_run(code_pi, lbl_pi, "xframe_init", {"x0": G34_SCRATCH_K6, "x30": SNT}, _me) == cert.XFRAME_INIT
    for _q_ in range(12):
        put(_me, G34_SCRATCH_K6 + 2048 + 64 * _q_ + 16, As[2 * _q_ + 1])
        _me[G34_SCRATCH_K6 + 2048 + 64 * _q_ + 48] = (As[2 * _q_ + 1] - As[2 * _q_]) % p
    _sub_lo, _sub_hi = min(_sub_a, _sub_b), max(_sub_a, _sub_b)
    for _sb_ in (_sub_lo, _sub_hi):
        _sh_ = (((_s_hi0 << 12) | _sb_) << 202)
        for _h_ in range(4):
            _pol_ = POLY16[_h_]
            put(_me, G_SUB_CONST + 512 * _sb_ + 32 * _h_, (_pol_[0] + _pol_[1] * (_sh_ + 7)) % p)
        _sh_q = (((_s_hi0 << 12) | _sub_hi) << 202) if (corrupt_lo_quartic and _sb_ == _sub_lo) else _sh_
        for _pi_ in range(6):
            for _si_ in range(2):
                _pol_ = POLY16[4 + 2 * _pi_ + _si_]
                put(_me, G_SUB_CONST + 512 * _sb_ + 128 + 64 * _pi_ + 32 * _si_, (_pol_[0] + _pol_[1] * (_sh_q + 7)) % p)
    for _wi_ in range(48): _me[G34_SCRATCH_K6 + 2816 + 8 * _wi_] = 0xDEADBEEFCAFEBABE
    _me[ys_base + 48] = 0x1234000000000000; _me[ys_base + 56] = 0
    _me[ys_base + 64] = _lbl_e2e["fwd"][0]; _me[ys_base + 72] = _lbl_e2e["fe_inv"][0]; _me[ys_base + 80] = _lbl_e2e["bwd"][0]
    for _i_, _v_ in enumerate(limbs(cert.r)): _me[ys_base + 96 + 8 * _i_] = _v_
    _th_ = cert.DELTA_F - 2 * cert.FIX_BATCH
    _me[ys_base + 192] = 0; _me[ys_base + 200] = 0; _me[ys_base + 208] = _th_ & M64; _me[ys_base + 216] = _th_ >> 64
    a64.a64_run(_code_e2e, _lbl_e2e, "yconsume",
        {"x0": (_s_hi0 << 22) | 9, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT},
        _me, ls64=_G_LS64_E2E, limit=5000000)
    assert _me[(34 << 40) + 0x7120000] == 17
    assert _me[ys_base + 288] == 2  # both sub-slices processed in ONE single-fe_inv chunk!
    _em_ = extract_home_records(_homes_e2e)
    _exp_ = set()
    for _Yp_ in (Ys[0], _Y_sub_b):
        for _Xp_ in Xs:
            for _t_ in range(3):
                _pX_ = (pow(BETA, _t_, p) * _Xp_[0] % p, _Xp_[1])
                for _Ps_ in (ec_add(_pX_, _Yp_), ec_add(_pX_, (_Yp_[0], (-_Yp_[1]) % p))):
                    _exp_.add(class_label(_Ps_[0]))
    return sum(1 for d1, d2, p45, q38, *_ in _em_ if (d1, d2, p45, q38) in _exp_), len(_em_), _me, _sub_lo
_m_e2e, _n_e2e, _me_ok, _sub_lo_ok = _run_e2e_multi_sub(corrupt_lo_quartic=False)
assert _m_e2e == 288 and _n_e2e == 288, (_m_e2e, _n_e2e)
assert all(_me_ok[G34_SCRATCH_K6 + 2816 + 8 * _wi_] == _me_ok[G_SUB_CONST + 512 * _sub_lo_ok + 128 + 8 * _wi_] for _wi_ in range(48))
_m_e2e_bad, _n_e2e_bad, _, _ = _run_e2e_multi_sub(corrupt_lo_quartic=True)
nc_ychunk_missing_quartic_reload = (_n_e2e_bad == 288 and _m_e2e_bad == 144)
assert nc_ychunk_missing_quartic_reload, (_m_e2e_bad, _n_e2e_bad)

# Negative control: missing FWD_W0 (FAM 120) bank word fails strict reader!
_fwd0_key = next(k_ for k_ in _rt_banks if k_[0] == 120); _fwd0_a = next(iter(_rt_banks[_fwd0_key]))
_saved_priv = _rt_banks[_fwd0_key].pop(_fwd0_a)
try: run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True); nc_strict_missing_priv_word = False
except KeyError as _ke: nc_strict_missing_priv_word = (_ke.args[0][0] == 'missing_word' and _ke.args[0][1] == 120)
finally: _rt_banks[_fwd0_key][_fwd0_a] = _saved_priv
assert nc_strict_missing_priv_word

# Negative control: missing SQ_0 bank fails strict reader!
_sq_k_nc = next(iter(_rt_sq0_banks)); _saved_sq = _rt_sq0_banks.pop(_sq_k_nc)
try: run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True); nc_strict_missing_sq_bank = False
except KeyError as _ke: nc_strict_missing_sq_bank = (_ke.args[0][0] == 'missing_sq0')
finally: _rt_sq0_banks[_sq_k_nc] = _saved_sq
assert nc_strict_missing_sq_bank

# Negative control: illegal ST64B multi-latch targets rejected!
nc_st64b_illegal = True
for _bad_st64, _want_s in (
    (SQ_T0_BASE + 64, "illegal ST64B SQ"), (SQ_T1_BASE, "illegal ST64B SQ"), (SQ_T2_BASE, "illegal ST64B SQ"),
    (SQ_T0_BASE + 8, "unaligned ST64B"),
    (BETA_T0_BASE + 64, "illegal ST64B BETA"), (BETA_T1_BASE, "illegal ST64B BETA"), (BETA_T2_BASE, "illegal ST64B BETA"),
    (BETA_T0_BASE + 8, "unaligned ST64B"),
    (sub_base(1), "illegal ST64B multi-latch FAM"), (sub_base(0) + 64, "illegal ST64B multi-latch FAM"),
    (sub_base(49), "illegal ST64B multi-latch FAM"), (sub_base(48) + 64, "illegal ST64B multi-latch FAM"),
    (sub_base(96), "illegal ST64B multi-latch FAM"), (sub_base(120), "illegal ST64B multi-latch FAM"),
    (T_LATCH_BASE, "illegal ST64B T_LATCH fam"),
    (T_LATCH_BASE + 8, "unaligned ST64B"), (T_LATCH_END - 8, "unaligned ST64B"),
    (T_LATCH_END, "out-of-range store"),
):
    try: DirectHomeMem({}).st64b(_bad_st64, [1] * 8); nc_st64b_illegal = False
    except AssertionError as _ae: nc_st64b_illegal &= (_want_s in str(_ae))
assert nc_st64b_illegal
res_roundtrip = dict(shared_rows_built=len(_rt_shared), sq0_rows_built=len(_rt_sq0), sq1_rows_built=len(_rt_sq1), sq2_rows_built=len(_rt_sq2),
                     builders_executed=_rt_counts, leaves_matched=_res_strict["matched"],
                     omitted_zero_store_rejected=nc_strict_omitted_zero_store,
                     missing_priv_word_rejected=nc_strict_missing_priv_word,
                     missing_sq_bank_rejected=nc_strict_missing_sq_bank)

# 4d. Verify 4x-unrolled fwd on n=0..5 and 2x bwd on n=1..4:
_m_fwd0 = _ZM()
_c_fwd0 = a64.a64_run(code_leaf, lbl_leaf, "fwd", {"x0": 0, "x3": FWD_ACC_END, "x28": G_SUB_CONST, "sp": Y_VIEW + 0x200000, "x30": SNT}, _m_fwd0)
assert _c_fwd0 == cert.fwd_count(0)
for n_ in (1, 3, 4):
    r_ = run_leaf_pipeline(nys=n_, y_subset=[Ys[i % len(Ys)] for i in range(n_)])
    assert r_["c_fwd"] == cert.fwd_count(24 * n_) and cert.bwd_count_min(24 * n_) <= r_["c_bwd"] <= cert.bwd_count(24 * n_) and r_["matched"] == 144 * n_, n_
_r5 = run_leaf_pipeline(nys=1, y_subset=[Ys[0]]); _m5 = _r5["mem"]
for _u5 in range(1, 5):
    for _off in range(0, 2048, 8): _m5[Y_VIEW + 2048 * _u5 + _off] = _m5[Y_VIEW + _off]
_prod1 = 1
for _j5 in range(24): _prod1 = (_prod1 * (Ys[0][0] ** 3 - Xs[_j5][0] ** 3)) % p
_G_LS64_5 = (
    [(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (cert.T_AP_LO, cert.T_AP_HI), (0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
       (0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)],
    [(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "G34_CTRL_MMIO")]
    + [(Y_VIEW, Y_VIEW + (1 << 37)), (T_LATCH_BASE, T_LATCH_END)],
)
_rf5 = {"x0": 24 * 5, "x1": Y_VIEW + 768, "x3": FWD_ACC_END - 256 * 5, "x28": G_SUB_CONST, "sp": (34 << 40) + 0x7000000, "x30": SNT, "x24": 1, "x25": 0, "x26": 0, "x27": 0}
_cf5 = a64.a64_run(code_leaf, lbl_leaf, "fwd", _rf5, _m5, ls64=_G_LS64_5, out_regs=_rf5, limit=20000000)
_acc5 = sum(_rf5[f"x{24 + i}"] << (64 * i) for i in range(4)) % p
assert _cf5 == cert.fwd_count(24 * 5) and _acc5 == pow(_prod1, 5, p)

# 4e. Exact shared-T traffic census (2 Ys = 48 incidences) + proof.md table match:
_ld = res_ok["mem"].lds; _sto = res_ok["mem"].sto
assert (_ld["Z"], _ld["Z2"], _ld["ZZ2"], _ld["SQ_0"], _ld["SQ_1"], _ld["SQ_2"], _ld["K6_16"], _ld["K6_4"]) == (
    48 * 6, 48 * 6, 48 * 3, 48 * 1, 48 * 1, 48 * 1, 2 * 56, 2 * 10), _ld
assert res_ok["mem"].nloads == 48 * cert.T_LOADS_INC, (res_ok["mem"].nloads, 48 * cert.T_LOADS_INC)
_k6_lds = _ld["K6_16"] + _ld["K6_4"]
for needle in (
    f"| `Z` (`Z_0/Z_1`) | {_sto['Z']} | {_ld['Z']} |",
    f"| `Z2` (`Z2_0/Z2_1`) | {_sto['Z2']} | {_ld['Z2']} |",
    f"| `ZZ2_W2` (joint `W2`) | 0 | {_ld['ZZ2']} |",
    f"| `SQ_0`/`SQ_1`/`SQ_2` | {_sto.get('SQ_0', 0)} | {_ld['SQ_0'] + _ld['SQ_1'] + _ld['SQ_2']} |",
    f"| `K=6` (`K6_16`, `K6_4`) | {_sto.get('T_LATCH_64B', 0)} | {_k6_lds} |",
    f"| all | {sum(_sto.values())} | {sum(_ld.values())} |",
):
    assert needle in proof_txt, f"Missing {needle} in proof.md"

# 4f. Exhaustive iterative 3-color DFS topological DAG induction over all 2 x 4^288 + 2 x 4^144 CFG miss paths + 864/432 cold single-leaf hit DAGs of fused 2Y/1Y in code_leaf:
#     certifying strict acyclicity, exact BWD_BASE_2Y=34182, BWD_REM[1]=17092, 7 identical 10-insn bwd_done epilogues, coupled 2D _W2D (49/24) + _W2D_K6 (6/3),
#     PJ_BASE=1283/2592 (+1/18 odd-chunk excess absorbed in FB_FIX=56), 1D-safe H_HIT_DELTA_CROSS=2137/432 (max_u pointwise, zero 2D conditioning on B), 16 fs_bor_* & 6 shx_fix_*:
_bs0 = lbl_leaf["bwd"][0]; _br2 = lbl_leaf["bwd_r2"][0]; _br1 = lbl_leaf["bwd_r1"][0]
_be0 = next(i for i in range(_bs0, len(code_leaf)) if code_leaf[i][0] == "ret") + 1
_bdsb = next(i for i in range(_br1, _be0) if code_leaf[i][0] == "dsb")
assert (_br2 - _bs0) == 22 and (_be0 - _bdsb) == 10 and code_leaf[_br2 - 1] == ("sub", ["sp", "sp", "#2048"])
_blmap = {k: v[0] for k, v in lbl_leaf.items() if len(v) == 1}
_bl9s = sorted(lbl_leaf.get("9", []))
_epi_ref = code_leaf[_bdsb:_bdsb + 10]
assert _epi_ref[0] == ("dsb", ["sy"]) and _epi_ref[-1] == ("ret", [])
_epi_starts = {i_ for i_, ins_ in enumerate(code_leaf) if ins_ == ("dsb", ["sy"]) and code_leaf[i_:i_ + 10] == _epi_ref}
assert len(_epi_starts) == 7 and _bdsb in _epi_starts
def _bwd_dag(roots_, loop_taken=False, allow_cold=False):
    n_code_ = len(code_leaf)
    color_ = bytearray(n_code_); order_ = []; info_ = [None] * n_code_
    for e_ in _epi_starts: color_[e_] = 2
    def _succs(pc_):
        op_, args_ = code_leaf[pc_]
        if op_ == "b":
            if args_[0].startswith("fs_bor_") or args_[0].startswith("shx_fix_"): return ("none",)
            return ("step1", _blmap[args_[0]])
        if op_ in ("b.hs", "b.lo"):
            tgt_ = _blmap[args_[0]] if args_[0] in _blmap else next(v for v in _bl9s if v > pc_)
            return ("step1", tgt_)
        if op_ == "b.ne" and args_[0] == "1b":
            if loop_taken: return ("const", 1)
            return ("step1", pc_ + 1)
        if op_ == "tbz" and args_[0] == "x16" and args_[1] == "#63":
            return ("step1", pc_ + 1)
        if op_ == "cbhi":
            return ("cbhi", pc_ + 1, _blmap[args_[2]])
        if op_ == "cbhs":
            return ("cbhs", pc_ + 1, _blmap[args_[2]])
        return ("step1", pc_ + 1)
    stk_ = [(r_, False) for r_ in roots_]
    lo_min_ = roots_[0]
    while stk_:
        u_, post_ = stk_.pop()
        if post_:
            color_[u_] = 2; order_.append(u_); continue
        st_ = color_[u_]
        if st_ == 2: continue
        assert st_ == 0, f"cycle detected at PC {u_}"
        if not allow_cold:
            assert lo_min_ <= u_ <= _bdsb, f"PC out of range: {u_} not in [{lo_min_}, {_bdsb}]"
        else:
            assert lo_min_ <= u_ < n_code_, f"PC out of range: {u_}"
        color_[u_] = 1; stk_.append((u_, True))
        inf_ = _succs(u_); info_[u_] = inf_; kind_ = inf_[0]
        if kind_ == "step1":
            v_ = inf_[1]
            assert color_[v_] != 1, f"cycle edge {u_} -> {v_}"
            if color_[v_] == 0: stk_.append((v_, False))
        elif kind_ in ("cbhi", "cbhs"):
            for v_ in (inf_[2], inf_[1]):
                assert color_[v_] != 1, f"cycle edge {u_} -> {v_}"
                if color_[v_] == 0: stk_.append((v_, False))
    del color_, stk_
    dp_ = [None] * n_code_
    for e_ in _epi_starts: dp_[e_] = (0, ())
    for pc_ in order_:
        inf_ = info_[pc_]; kind_ = inf_[0]
        if kind_ == "none":
            dp_[pc_] = None
        elif kind_ == "const":
            dp_[pc_] = (inf_[1], ())
        elif kind_ == "step1":
            b_, ds_ = dp_[inf_[1]]; dp_[pc_] = (b_ + 1, ds_)
        elif kind_ == "cbhi":
            bf_, df_ = dp_[inf_[1]]; bt_, dt_ = dp_[inf_[2]]
            if df_ == dt_:
                dp_[pc_] = (bf_ + 1, ((0, bt_ - bf_),) + df_)
            else:
                assert df_[1:] == dt_[1:] and len(df_[0]) == 4 and len(dt_[0]) == 4 and isinstance(df_[0][0], int), f"cross-leaf interaction at cbhi PC {pc_}"
                dp_[pc_] = (bf_ + 1, ((df_[0], tuple((bt_ - bf_) + x for x in dt_[0])),) + df_[1:])
        elif kind_ == "cbhs":
            bf_, df_ = dp_[inf_[1]]; bt_, dt_ = dp_[inf_[2]]
            if isinstance(df_[0][0], int) and isinstance(dt_[0][0], int) and df_[1:] == dt_[1:]:
                d0_, d2a_ = df_[0]; d1_, d2b_ = dt_[0]; c0_ = bf_ + 1 + d0_
                dp_[pc_] = (c0_, ((0, (bt_ + 1 + d1_) - c0_, (bf_ + 1 + d2a_) - c0_, (bt_ + 1 + d2b_) - c0_),) + df_[1:])
            else:
                if isinstance(df_[0][0], int):
                    da_, db_ = df_[0]; f1_ = df_[1]; rest_f_ = df_[2:]
                    r0_, r2a_ = tuple(da_ + x for x in f1_), tuple(db_ + x for x in f1_)
                else:
                    r0_, r2a_ = df_[0]; rest_f_ = df_[1:]
                if isinstance(dt_[0][0], int):
                    da_, db_ = dt_[0]; f1_ = dt_[1]; rest_t_ = dt_[2:]
                    r1_, r2b_ = tuple(da_ + x for x in f1_), tuple(db_ + x for x in f1_)
                else:
                    r1_, r2b_ = dt_[0]; rest_t_ = dt_[1:]
                assert rest_f_ == rest_t_, f"cross-leaf interaction at cbhs PC {pc_}"
                c0_ = bf_ + 1 + r0_[0]
                m_ = (
                    tuple((bf_ + 1 + x) - c0_ for x in r0_),
                    tuple((bt_ + 1 + x) - c0_ for x in r1_),
                    tuple((bf_ + 1 + x) - c0_ for x in r2a_),
                    tuple((bt_ + 1 + x) - c0_ for x in r2b_),
                )
                dp_[pc_] = (c0_, (m_,) + rest_f_)
    del order_
    return dp_, info_
_W2D = ((0, 0, 0), (1, 1, 1), (0, 1, 1))
_W2D_K6 = ((0, 1, 0), (1, 1, 1), (1, 1, 1))
def _factor_stats(ds_):
    c1_ = {}; c2_ = {}; nl_ = 0; md_ = Fr(0)
    for f_ in ds_:
        if isinstance(f_[0], int):
            assert f_[2] == f_[3], f_
            c1_[f_] = c1_.get(f_, 0) + 1; nl_ += 1
            md_ += Fr(f_[0] + f_[1] + f_[2], 3)
        else:
            assert len(f_) == 4 and f_[2] == f_[3] and all(r_[2] == r_[3] for r_ in f_), f_
            w3_ = tuple(r_[:3] for r_ in f_[:3])
            c2_[w3_] = c2_.get(w3_, 0) + 1; nl_ += 2
            md_ += Fr(sum(sum(r_) for r_ in w3_), 9)
    return nl_, c1_, c2_, md_
_b2y_loop, _ds2y_loop = _bwd_dag([_br2], loop_taken=True)[0][_br2]
_b2y_exit, _ds2y_exit = _bwd_dag([_br2], loop_taken=False)[0][_br2]
_bb_loop, _dsb_loop = _bwd_dag([_br1], loop_taken=True)[0][_br1]
_bb_exit, _dsb_exit = _bwd_dag([_br1], loop_taken=False)[0][_br1]
assert 1 + _b2y_loop == cert.BWD_BASE_2Y == 34182 and _b2y_exit == cert.BWD_BASE_2Y == 34182 and 1 + _bb_loop == cert.BWD_REM[1] == 17092 and _bb_exit == cert.BWD_REM[1] == 17092
_nl2l, _c1_2l, _c2_2l, _md_2l = _factor_stats(_ds2y_loop)
_nl2e, _c1_2e, _c2_2e, _md_2e = _factor_stats(_ds2y_exit)
_nl1l, _c1_1l, _c2_1l, _md_1l = _factor_stats(_dsb_loop)
_nl1e, _c1_1e, _c2_1e, _md_1e = _factor_stats(_dsb_exit)
assert _nl2l == 288 and _c1_2l == {(0, 1, 1, 1): 154, (0, 1, 0, 0): 24} and _c2_2l == {_W2D: 49, _W2D_K6: 6}
assert _nl2e == 288 and _c1_2e == {(0, 1, 1, 1): 153, (0, 1, 0, 0): 25} and _c2_2e == {_W2D: 49, _W2D_K6: 6}
assert _nl1l == 144 and _c1_1l == {(0, 1, 1, 1): 78, (0, 1, 0, 0): 12} and _c2_1l == {_W2D: 24, _W2D_K6: 3}
assert _nl1e == 144 and _c1_1e == {(0, 1, 1, 1): 77, (0, 1, 0, 0): 13} and _c2_1e == {_W2D: 24, _W2D_K6: 3}
_pj_2l, _pj_2e, _pj_1l, _pj_1e = _md_2l / 288, _md_2e / 288, _md_1l / 144, _md_1e / 144
assert _pj_2l == Fr(1283, 2592) and _pj_2e == Fr(40, 81) < _pj_2l and _pj_1l == Fr(215, 432) and _pj_1e == Fr(107, 216)
assert _md_1e - 144 * Fr(1283, 2592) == Fr(1, 18) and (_md_1l + _md_2e) - 432 * Fr(1283, 2592) == Fr(1, 18)
# Exhaustive 1D-safe single-leaf CASP-hit topological DAG proof across all 4 passes (2Y_loop, 2Y_exit, 1Y_loop, 1Y_exit) over .text + .text.cold:
_HH_SLOTS = ("p0", "p1", "p2", "rp0", "rp1", "rp2", "ep0", "ep1", "ep2", "m0", "m1", "m2", "rm0", "rm1", "rm2", "em0", "em1", "em2")
_TAGS_2Y = [f"{p_}{i_}" for p_ in ("a", "b") for i_ in range(23, -1, -1)]
_TAGS_1Y = [f"b{i_}" for i_ in range(23, -1, -1)]
def _hit_delta_1d_safe_pass(lo_, loop_taken_, tags_):
    roots_ = [lo_] + [_blmap[f"hh{s_}_{t_}"] for t_ in tags_ for s_ in _HH_SLOTS]
    dp_, info_ = _bwd_dag(roots_, loop_taken=loop_taken_, allow_cold=True)
    hot_cbnz_ = {}; seen_ = set(); q_ = [lo_]
    while q_:
        u_ = q_.pop()
        if u_ in seen_ or u_ in _epi_starts: continue
        seen_.add(u_)
        op_, args_ = code_leaf[u_]
        if op_ == "cbnz" and args_[0] == "x16": hot_cbnz_.setdefault(args_[1], []).append(u_)
        inf_ = info_[u_]
        if inf_[0] == "step1": q_.append(inf_[1])
        elif inf_[0] in ("cbhi", "cbhs"): q_.append(inf_[1]); q_.append(inf_[2])
    tot_num_ = 0; max_d_ = 0
    for t_ in tags_:
        for s_ in _HH_SLOTS:
            h_ = f"hh{s_}_{t_}"
            assert h_ in hot_cbnz_, f"unreachable cold handler {h_}"
            bh_, dsh_ = dp_[_blmap[h_]]
            wd_ = None
            for u_ in hot_cbnz_[h_]:
                bm_, dsm_ = dp_[u_ + 1]
                assert dsh_ == dsm_, f"factor mismatch at {h_} callsite PC {u_}"
                d_ = bh_ - bm_
                wd_ = d_ if wd_ is None else max(wd_, d_)
            max_d_ = max(max_d_, wd_); tot_num_ += wd_
    del dp_, info_, hot_cbnz_, seen_; gc.collect()
    return Fr(tot_num_, 18 * len(tags_)), max_d_
_hd_2l, _md_h2l = _hit_delta_1d_safe_pass(_br2, True, _TAGS_2Y)
_hd_2e, _md_h2e = _hit_delta_1d_safe_pass(_br2, False, _TAGS_2Y)
_hd_1l, _md_h1l = _hit_delta_1d_safe_pass(_br1, True, _TAGS_1Y)
_hd_1e, _md_h1e = _hit_delta_1d_safe_pass(_br1, False, _TAGS_1Y)
assert _hd_2l == Fr(4273, 864) and _hd_2e == Fr(4273, 864) and _hd_1l == Fr(2137, 432) and _hd_1e == Fr(2137, 432), (_hd_2l, _hd_2e, _hd_1l, _hd_1e)
assert max(_hd_2l, _hd_2e, _hd_1l, _hd_1e) == cert.H_HIT_DELTA_CROSS == Fr(2137, 432)
assert max(_md_h2l, _md_h2e, _md_h1l, _md_h1e) == cert.H_HIT_DELTA == 6
# Verify every W7b cold fs_bor_* block (+3 borrow / +7 SD fixup, matching FIX_EXTRA["FS"]=7) and all 6 cold shx_fix_* blocks (+7 fixup, matching FIX_EXTRA["SHX"]=7):
_fs_bor_lbls = sorted(k for k in _blmap if k.startswith("fs_bor_"))
assert len(_fs_bor_lbls) == 16
for _fb in _fs_bor_lbls:
    _ok = "fs_ok_" + _fb[7:]; _p = _blmap[_fb]
    assert code_leaf[_p:_p + 9] == [
        ("subs", ["x22", "x22", "x4"]), ("b.hs", [_ok]),
        ("sbcs", ["x23", "x23", "xzr"]), ("sbcs", ["x24", "x24", "xzr"]), ("sbc", ["x25", "x25", "xzr"]),
        ("mov", ["x18", "#0x7000000"]), ("movk", ["x18", "#0x2200", "lsl #32"]), ("stadd", ["x4", "[x18]"]),
        ("b", [_ok]),
    ], (code_leaf[_p:_p + 9], _fb)
_shx_fix_lbls = sorted(k for k in _blmap if k.startswith("shx_fix_"))
assert len(_shx_fix_lbls) == 6
for _sf in _shx_fix_lbls:
    _ok = "shx_ok_" + _sf[8:]; _p = _blmap[_sf]
    assert code_leaf[_p:_p + 6] == [
        ("adcs", ["x2", "x2", "xzr"]), ("adcs", ["x14", "x14", "xzr"]),
        ("mov", ["x15", "#0x7000000"]), ("movk", ["x15", "#0x2200", "lsl #32"]), ("stadd", ["x4", "[x15]"]),
        ("b", [_ok]),
    ], (code_leaf[_p:_p + 6], _sf)
res_keys_cfg = dict(prologue_even=20, prologue_odd=21, epilogue=10, epilogue_copies=7, loop_2y_base=cert.BWD_BASE_2Y, exit_2y_base=_b2y_exit, loop_1y_base=1 + _bb_loop, exit_1y_base=_bb_exit,
                    loop_2y_1d=(154, 24, 0), exit_2y_1d=(153, 25, 0), loop_1y_1d=(78, 12, 0), exit_1y_1d=(77, 13, 0),
                    coupled_2d_pairs_2y=(49, 6), coupled_2d_pairs_1y=(24, 3),
                    coupled_2d_matrices=("[[0,0,0],[1,1,1],[0,1,1]]", "[[0,1,0],[1,1,1],[1,1,1]]"),
                    exact_pj_base="1283/2592", exact_hit_delta_cross=str(cert.H_HIT_DELTA_CROSS),
                    exact_linear_exp=str(cert.BWD_INC_BASE + 6 * Fr(1283, 2592)),
                    fs_bor_blocks_verified=16, shx_fix_blocks_verified=6,
                    paths_proved="2 x 4^288 + 2 x 4^144 (miss + 864/432 cold single-leaf hit DAGs, iterative 3-color DFS)")
