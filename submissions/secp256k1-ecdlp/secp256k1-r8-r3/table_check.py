"""Finite 337-FAM table-builder value/count checks for 320-FAM Q_TBL_TOOM3 (MX=64) + 17-FAM joint K8_01/K8_15 + 32 X3B.

Tests tbld (exact 4+11*v+20*v*n), exact-run-length UDIV 2D Dirichlet-stride 4096x Duff's-device tbld_p1_dir_pp/pm (64x64 guard-free fast loop,
computed-entry remainder, 1-row slow wrap, deterministic worst-case <= 160 + (20481/2048 + 160/K)*n + 530*s), 4096x (32x128) Duff's-device 6-insn 2-limb 2D-Dirichlet st64b tbld_fe1
(<= 74 + (12385/2048)*n + 64*s), exact-run-length UDIV 3D-Dirichlet 2-limb 2048x Duff's-device tbld_o2_fe1_dir (16x128=2048-row guard-free fast loop, B_ab=32, mul/umulh resync,
deterministic worst-case <= 180 + (10433/1024 + 160/K_o2)*n + 320*s, E_Z_CARRY=0), 1D-Dirichlet 1024x Duff's-device tbld_sq_dir/tbld_sq2_dir (dynamic U=d+8192*step2_s), tbld_beta448
(15 + (73/8)*n), and Q_TBL_TOOM3 builders tbld_qt_el / tbld_qt_fe1 across Z_0/1, Z2_0/1, ZZ2_W2, K8_01, K8_15, SQ_0..2, and BETA_0..2 inside T's 64-KiB builder_stack.
"""
import json, pathlib, random, sys, time
from collections import defaultdict
from fractions import Fraction as Fr


def check(root, cert, pool=None, bank_rows=None, field=None, route=None):
    started = time.monotonic()
    root = pathlib.Path(root)
    sys.path.insert(0, str(root / 'kernels'))
    import a64
    if field is None:
        ys_txt = (root / 'kernels/ystage.s').read_text()
        yalloc_src = ys_txt[ys_txt.index('.globl yalloc_b\n'):ys_txt.index('yfatal:\n')]
        field = a64.a64_load((root / 'kernels/secp_fe.s').read_text() + '\n' + yalloc_src)
    if route is None:
        rt_txt = (root / 'kernels/route.s').read_text()
        # Extract tbld, tbld_p1_dir_pp/pm, tbld_sq + tbld_fe1, tbld_o2_fe1_dir + tbld_beta448 (excluding ovf_scan macros)
        route_src = (rt_txt[rt_txt.index('.globl tbld\n'):rt_txt.index('.globl tinit\n')]
                     + "\n" + rt_txt[rt_txt.index('// 6-insn/fast-row'):rt_txt.index('.globl ovf_scan0\n')]
                     + "\n" + rt_txt[rt_txt.index('// Global 448-bit'):])
        route = a64.a64_load(route_src)
    p, mask = cert.p, (1 << 64) - 1
    M128 = (1 << 128) - 1
    M192 = (1 << 192) - 1
    M256 = (1 << 256) - 1
    M448 = (1 << 448) - 1
    STACK_LO, SP = 0x800000, 0x810000
    AB, DST, SENT = 0x814000, 0x700000, 0x51515151
    rng = random.Random(20261204)
    max_stack = dict(tbld=0, tbld_p1_dir_pp=0, tbld_p1_dir_pm=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq_dir=0, tbld_sq2_dir=0, tbld_beta448=0, fe_mul_f=0, tbld_qt_el_pair=0, tbld_qt_el16=0, tbld_qt_fe1_256=0)

    def limbs(v, n=4):
        return [(v >> (64 * i)) & mask for i in range(n)]

    def put(mem, addr, v, n=4):
        for i, w in enumerate(limbs(v, n)): mem[addr + 8 * i] = w

    def get(mem, addr, n=4):
        return sum(mem[addr + 8 * i] << (64 * i) for i in range(n))

    def to_torus192(v):
        return (((v % p) << 193) + p) // (2 * p) & M192

    class Trace(dict):
        sp_bounds = (STACK_LO, SP)
        def __init__(self, bank_lo=None, bank_hi=None):
            super().__init__()
            self.min_sp = SP; self.bank_lo = bank_lo; self.bank_hi = bank_hi; self.written = set()
        def _chk_addr(self, a):
            if self.bank_lo is not None and a >= (1 << 48):
                assert self.bank_lo <= a < self.bank_hi, (hex(a), hex(self.bank_lo), hex(self.bank_hi))
        def __missing__(self, a):
            self._chk_addr(a); return 0
        def __setitem__(self, a, v, _ds=dict.__setitem__):
            blo = self.bank_lo
            if blo is not None and a >= 281474976710656:
                assert blo <= a < self.bank_hi, (hex(a), hex(blo), hex(self.bank_hi))
            self.written.add(a); _ds(self, a, v)
        def __getitem__(self, a, _dg=dict.__getitem__):
            blo = self.bank_lo
            if blo is not None and a >= 281474976710656:
                assert blo <= a < self.bank_hi, (hex(a), hex(blo), hex(self.bank_hi))
            return _dg(self, a)
        def st64b(self, a, ws, _ds=dict.__setitem__):
            blo = self.bank_lo
            if blo is not None and a >= 281474976710656:
                assert blo <= a and a + 56 < self.bank_hi, (hex(a), hex(blo), hex(self.bank_hi))
            w = self.written; w.update((a, a+8, a+16, a+24, a+32, a+40, a+48, a+56))
            _ds(self, a, ws[0]); _ds(self, a+8, ws[1]); _ds(self, a+16, ws[2]); _ds(self, a+24, ws[3])
            _ds(self, a+32, ws[4]); _ds(self, a+40, ws[5]); _ds(self, a+48, ws[6]); _ds(self, a+56, ws[7])
        def ld64b(self, a, _dg=dict.get):
            blo = self.bank_lo
            if blo is not None and a >= 281474976710656:
                assert blo <= a and a + 56 < self.bank_hi, (hex(a), hex(blo), hex(self.bank_hi))
            return (_dg(self,a,0),_dg(self,a+8,0),_dg(self,a+16,0),_dg(self,a+24,0),_dg(self,a+32,0),_dg(self,a+40,0),_dg(self,a+48,0),_dg(self,a+56,0))
        def read_strict(self, a):
            self._chk_addr(a)
            if a not in self.written: raise KeyError(hex(a))
            return dict.__getitem__(self, a)

    def run(prog, entry, mem, regs):
        rr = dict(sp=SP, x30=SENT); rr.update(regs)
        if not isinstance(mem, Trace):
            tr = Trace(); tr.update(mem); mem_run = tr
        else:
            mem_run = mem
        ls64_ = ([(0, 1 << 64)], [(0, 1 << 64)])
        count = a64.a64_run(*prog, entry, rr, mem_run, ls64=ls64_, out_regs=rr, limit=250000)
        assert rr['sp'] == SP and rr['x30'] == SENT
        used = SP - mem_run.min_sp
        assert 0 <= used <= SP - STACK_LO
        if entry in max_stack and used > max_stack[entry]: max_stack[entry] = used
        if mem_run is not mem: mem.clear(); mem.update(mem_run)
        return count

    result = {
        'scope': 'Actual expanded AArch64 builders on finite full-field rows inside T builder_stack [0x800000,0x810000) and bounded per-FAM bank intervals; no production table allocation.',
        'tbld': [], 'tbld_p1_dir': [], 'tbld_fe1': [], 'tbld_o2_fe1_dir': [], 'tbld_sq_dir': [], 'tbld_sq2_dir': [], 'tbld_beta448': [],
    }
    controls = {}

    # 1. Exact tbld check (v=2, forward + reversed stride, exact 4 + 11*v + 20*v*n) + K8_01/K8_15 Dirichlet cert checks
    assert cert.TBLD_16_FIX == 4 + 11 * 16 and cert.TBLD_16_ROW == 20 * 16
    assert cert.TBLD_K8_01_FIX == 24 * 160 and cert.TBLD_K8_01_ROW == 24 * cert.TBLDP1_DIR45_ROW
    assert cert.TBLD_K8_15_FIX == 4 * 160 and cert.TBLD_K8_15_ROW == 4 * cert.TBLDP1_DIR48_ROW
    for normal, alternate, bitmap in [(n, n, 0) for n in (1, 2, 3)] + [(1, 3, m) for m in range(4)]:
        mem = defaultdict(int); variants = 2
        starts = [p - 1, 1]; steps = [p - 2, p - 1]; sentinel = 0xDEADBEEFCAFEF00D
        for j in range(variants):
            put(mem, AB + 64 * j, steps[j]); put(mem, AB + 64 * j + 32, starts[j])
            for row in range(4):
                for w in range(4): mem[DST + 64 * row + 32 * j + 8 * w] = sentinel
        count = run(route, 'tbld', mem, dict(x0=DST, x1=AB, x2=normal, x3=alternate, x4=variants, x5=64, x6=bitmap))
        lengths = [alternate if bitmap >> j & 1 else normal for j in range(variants)]
        for j, n in enumerate(lengths):
            for row in range(n): assert get(mem, DST + 64 * row + 32 * j) == (starts[j] + row * steps[j]) % p
            for row in range(n, 4): assert all(mem[DST + 64 * row + 32 * j + 8 * w] == sentinel for w in range(4))
        assert count == 4 + 11 * variants + 20 * sum(lengths)
        result['tbld'].append([normal, alternate, bitmap, count])
    for rows in (1, 2):
        mem = defaultdict(int); variants = 2; starts = [p - 1, 1]; steps = [p - 2, p - 1]; top = DST + 64 * 3
        for j in range(variants):
            put(mem, AB + 64 * j, steps[j]); put(mem, AB + 64 * j + 32, starts[j])
        count = run(route, 'tbld', mem, dict(x0=top, x1=AB, x2=rows, x3=rows, x4=variants, x5=(1 << 64) - 64, x6=0))
        for j in range(variants):
            for row in range(rows): assert get(mem, top - 64 * row + 32 * j) == (starts[j] + row * steps[j]) % p
        assert count == 4 + 11 * variants + 20 * variants * rows
        result['tbld'].append(['reversed', rows, count])

    # 2. Exact-run-length UDIV 2D Dirichlet-stride tbld_p1_dir_pp & tbld_p1_dir_pm check (B=64 guard-free fast loop, 16/4/1 remainder, 1-row slow wrap!)
    def _find_dir_2d(ds_, dt_, K_):
        boxes_ = {}
        for j_ in range(K_ * K_ + 1):
            key_ = (((j_ * ds_) % p) * K_ // p, ((j_ * dt_) % p) * K_ // p)
            if key_ in boxes_:
                s_ = j_ - boxes_[key_]
                sds_ = (s_ * ds_) % p; sdt_ = (s_ * dt_) % p
                if sds_ > p // 2: sds_ -= p
                if sdt_ > p // 2: sdt_ -= p
                assert abs(sds_) < (p + K_ - 1) // K_ and abs(sdt_) < (p + K_ - 1) // K_
                return (s_, -1, -sds_, -sdt_) if sds_ < 0 else (s_, 1, sds_, sdt_)
            boxes_[key_] = j_
        raise AssertionError('2D pigeonhole failed')

    def _run_p1_dir(mem_, dst_, n_rows_, s0_, t0_, ds_, dt_, row_stride_, K_=64, force_=None):
        if force_ is not None:
            s_, sgn_, ds_eff_, dt_eff_ = force_
        elif n_rows_ < 64:
            # Short finite slice (< 64 rows): exercises exact pp/pm wrap logic without Dirichlet search
            is_pm_ = (dt_ > p // 2)
            s_, sgn_, ds_eff_, dt_eff_ = 1, 1, ds_, (dt_ - p if is_pm_ else dt_)
        else:
            s_, sgn_, ds_eff_, dt_eff_ = _find_dir_2d(ds_, dt_, K_)
        is_pm_ = (dt_eff_ < 0)
        dt_mag_ = -dt_eff_ if is_pm_ else dt_eff_
        q_, rem_ = divmod(n_rows_, s_)
        groups_ = []
        if rem_ > 0: groups_.append((0, rem_, q_ + 1))
        if q_ > 0 and s_ - rem_ > 0: groups_.append((rem_, s_ - rem_, q_))
        G_s_ = 0
        G_t_ = 0
        fn_ = 'tbld_p1_dir_pm' if is_pm_ else 'tbld_p1_dir_pp'
        tot_ = 0
        for r_st_, n_cos_, L_ in groups_:
            idx0_ = r_st_ if sgn_ == 1 else r_st_ + (L_ - 1) * s_
            intra_ = (s_ * row_stride_) if sgn_ == 1 else ((-s_ * row_stride_) & mask)
            put(mem_, AB + 0, (s0_ + idx0_ * ds_) % p); put(mem_, AB + 32, (t0_ + idx0_ * dt_) % p)
            put(mem_, AB + 64, ds_eff_); put(mem_, AB + 96, dt_mag_)
            put(mem_, AB + 128, G_s_); put(mem_, AB + 160, G_t_)
            put(mem_, AB + 192, ds_); put(mem_, AB + 224, dt_)
            tot_ += run(route, fn_, mem_, dict(x0=dst_ + idx0_ * row_stride_, x1=AB, x2=L_, x3=n_cos_, x4=intra_, x5=row_stride_))
        return tot_, s_, sgn_, is_pm_

    noncanon_seen = False
    seen_p1_modes = set()
    for n_rows, s0_in, t0_in, ds_in, dt_in, stride_in, K_in, force_in in (
        (260, p - 5, 3, 0, p - 17, 256, 64, (1, 1, 0, -17)),
        (260, p - 5, p - 7, 13, 19, 256, 64, (1, 1, 13, 19)),
        (260, 10, 10, p - 13, 19, 256, 64, (1, -1, 13, -19)),
        (260, 10, 10, p - 13, p - 19, 256, 64, (1, -1, 13, 19)),
        (320, p - 5, 3, p // 100, p - (p // 100), 256, 96, (1, 1, p // 100, -(p // 100))),
        (320, p - 5, p - 7, p // 100, p // 100, 512, 96, (1, 1, p // 100, p // 100)),
        # Adversarial small-step near p-1 and 2^190 + generic multi-wrap (proves zero false positives):
        (640, p - 1, 1000, 0, 1, 256, 4096, (1, 1, 0, 1)),
        (640, p - 10**6, 1000, 1, 1, 256, 4096, (1, 1, 1, 1)),
        (640, 1000, 1 << 190, 1, p - 1, 256, 4096, (1, 1, 1, -1)),
        (512, 12345, 1 << 255, p // 260, p // 260, 256, 256, (1, 1, p // 260, p // 260)),
        (300, rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p), 256, 64, None),
        (300, rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p), 512, 64, None),
        (300, rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p), 128, 64, None),
    ):
        mem = Trace()
        cnt, s_u, sgn_u, is_pm_u = _run_p1_dir(mem, DST, n_rows, s0_in, t0_in, ds_in, dt_in, stride_in, K_=K_in, force_=force_in)
        seen_p1_modes.add((sgn_u, is_pm_u))
        v0, v1 = s0_in, t0_in
        for r_ in range(n_rows):
            g0, g1 = get(mem, DST + stride_in * r_), get(mem, DST + stride_in * r_ + 32)
            assert 0 <= g0 < (1 << 256) and g0 % p == v0
            assert 0 <= g1 < (1 << 256) and g1 % p == v1
            if g0 >= p or g1 >= p: noncanon_seen = True
            v0 = (v0 + ds_in) % p; v1 = (v1 + dt_in) % p
        ub = cert.TBLDP1_DIR_FIX + (Fr(20481, 2048) + Fr(160, K_in)) * n_rows + 530 * s_u
        assert cnt <= ub, (cnt, float(ub), s_u, n_rows)
        result['tbld_p1_dir'].append([n_rows, s_u, sgn_u, 'pm' if is_pm_u else 'pp', cnt])
    assert noncanon_seen and len(seen_p1_modes) == 4
    # Worst-case L%4096==4095 remainder (fast udiv & _safe_steps_256) and staggered-wrap stress tests for tbld_p1_dir_pp/pm:
    for _sgn_t, _d_wc in ((1, 1 << 225), (-1, (1 << 140) + 1)):
        _t_wc = (p - 1) if _sgn_t < 0 else 0
        _c_wc, *_ = _run_p1_dir(Trace(), DST, 4095, 0, _t_wc, _d_wc, (_sgn_t * _d_wc) % p, 256, K_=1024, force_=(1, 1, _d_wc, _sgn_t * _d_wc))
        assert _c_wc <= cert.TBLDP1_DIR_FIX + (Fr(20481, 2048) + Fr(160, 1024)) * 4095 + 530
        _K_st = 512; _d_st = (p - 1) // _K_st
        _t_st = (4095 * _d_st) if _sgn_t < 0 else (p - 4095 * _d_st)
        _c_st, *_ = _run_p1_dir(Trace(), DST, 3 * _K_st, 0, _t_st, _d_st, (_sgn_t * _d_st) % p, 256, K_=_K_st, force_=(1, 1, _d_st, _sgn_t * _d_st))
        assert _c_st <= cert.TBLDP1_DIR_FIX + (Fr(20481, 2048) + Fr(160, _K_st)) * (3 * _K_st) + 530

    # 3. 4096x-unrolled (32x128) 2-limb 2D-Dirichlet tbld_fe1 check (exact 6193/1024 insns/fast-row, intra-block drift < 127/2710 ULP, constant o2_0 in x8..x11!)
    def _split_2l(step192_):
        step192_ &= M192
        lo_ = step192_ & mask
        if lo_ >= (1 << 63):
            I_ = ((step192_ >> 64) + 1) & M128
            f_ = lo_ - (1 << 64)  # negative in [-2^63, 0)
        else:
            I_ = (step192_ >> 64) & M128
            f_ = lo_              # non-negative in [0, 2^63)
        return I_, f_

    def _signed64_pair(v_):
        return (v_ & mask, mask if v_ < 0 else 0)

    _dirfe1_cache = {}
    def _find_dir_fe1_2d(s0_, s1_, K_):
        ck_ = (s0_, s1_, K_)
        if ck_ in _dirfe1_cache: return _dirfe1_cache[ck_]
        boxes_ = {}
        for j_ in range(K_ * K_ + 1):
            f0_ = (j_ * s0_) & mask; f1_ = (j_ * s1_) & mask
            key_ = ((f0_ * K_) >> 64, (f1_ * K_) >> 64)
            if key_ in boxes_:
                s_ = j_ - boxes_[key_]
                e0_ = (s_ * s0_) & M192; e1_ = (s_ * s1_) & M192
                _, d0_ = _split_2l(e0_); _, d1_ = _split_2l(e1_)
                assert abs(d0_) * K_ < (1 << 64) and abs(d1_) * K_ < (1 << 64)
                res_ = (s_, 1, e0_, e1_)
                _dirfe1_cache[ck_] = res_
                return res_
            boxes_[key_] = j_
        raise AssertionError('2D FE1 pigeonhole failed')

    def _run_fe1_dir(mem_, dst_, n_rows_, t0_, t1_, s0_, s1_, K_=64, force_=None, o2_0_=0):
        if force_ is not None:
            s_, sgn_, sa_eff_, sb_eff_ = force_
        else:
            s_, sgn_, sa_eff_, sb_eff_ = _find_dir_fe1_2d(s0_, s1_, K_)
        Ia_, fa_ = _split_2l(sa_eff_); Ib_, fb_ = _split_2l(sb_eff_)
        Da_lo_, Da_sg_ = _signed64_pair(128 * fa_); Db_lo_, Db_sg_ = _signed64_pair(128 * fb_)
        fa_lo_, fa_sg_ = _signed64_pair(fa_); fb_lo_, fb_sg_ = _signed64_pair(fb_)
        q_, rem_ = divmod(n_rows_, s_)
        groups_ = []
        if rem_ > 0: groups_.append((0, rem_, q_ + 1))
        if q_ > 0 and s_ - rem_ > 0: groups_.append((rem_, s_ - rem_, q_))
        tot_ = 0
        for r_st_, n_cos_, L_ in groups_:
            idx0_ = r_st_ if sgn_ == 1 else r_st_ + (L_ - 1) * s_
            intra_ = (s_ * 256) if sgn_ == 1 else ((-s_ * 256) & mask)
            put(mem_, AB + 0, (t0_ + idx0_ * s0_) & M192, 3)
            put(mem_, AB + 24, (t1_ + idx0_ * s1_) & M192, 3)
            put(mem_, AB + 48, Ia_, 2); put(mem_, AB + 64, Ib_, 2)
            mem_[AB + 80] = Da_lo_; mem_[AB + 88] = Da_sg_
            mem_[AB + 96] = Db_lo_; mem_[AB + 104] = Db_sg_
            mem_[AB + 112] = fa_lo_; mem_[AB + 120] = fa_sg_
            mem_[AB + 128] = fb_lo_; mem_[AB + 136] = fb_sg_
            put(mem_, AB + 144, s0_ & M192, 3); put(mem_, AB + 168, s1_ & M192, 3)
            put(mem_, AB + 192, o2_0_, 4)
            tot_ += run(route, 'tbld_fe1', mem_, dict(x0=dst_ + idx0_ * 256, x1=AB, x2=L_, x3=n_cos_, x4=intra_))
        return tot_, s_, sgn_

    for n_rows, rev, force_fe1, o2_const in ((256, False, (1, 1, None, None), 0), (300, False, None, rng.randrange(p)), (260, True, None, rng.randrange(p))):
        mem = Trace()
        a0, a1 = rng.randrange(p), rng.randrange(p)
        d0, d1 = rng.randrange(p), rng.randrange(p)
        t0, t1 = to_torus192(a0), to_torus192(a1)
        s0, s1 = to_torus192(d0), to_torus192(d1)
        if rev: s0, s1 = (-s0) & M192, (-s1) & M192
        f_arg = None
        if force_fe1 is not None:
            # Force exact small fractional part to verify 128-row fast path directly
            s0 = (s0 & ~mask) | ((1 << 64) // 5000); s1 = (s1 & ~mask) | ((1 << 64) - (1 << 64) // 5000)
            f_arg = (1, 1, s0, s1)
        cnt, s_f1, sgn_f1 = _run_fe1_dir(mem, DST, n_rows, t0, t1, s0, s1, K_=4096 if force_fe1 else 32, force_=f_arg, o2_0_=o2_const)
        ub = cert.TBLDFE1_FIX + Fr(12385, 2048) * n_rows + 64 * s_f1
        assert cnt <= ub, (cnt, float(ub), s_f1, n_rows)
        c0, c1 = t0, t1
        k_lim_ = 4096 if force_fe1 else 32
        for r_ in range(n_rows):
            assert get(mem, DST + 256 * r_) == o2_const
            got0 = (mem[DST + 256 * r_ + 32] & mask) | ((mem[DST + 256 * r_ + 40] & mask) << 64)
            got1 = (mem[DST + 256 * r_ + 48] & mask) | ((mem[DST + 256 * r_ + 56] & mask) << 64)
            # Check within exact 128/K ULP of exact 192-bit progression:
            for g_, c_ in ((got0, c0), (got1, c1)):
                diff_ = ((g_ << 64) - c_) & M192
                if diff_ >= (1 << 191): diff_ -= (1 << 192)
                assert abs(diff_) * k_lim_ <= (k_lim_ + 128) * (1 << 64), (r_, diff_ / (1 << 64))
            c0 = (c0 + s0) & M192; c1 = (c1 + s1) & M192
        result['tbld_fe1'].append([n_rows, rev, s_f1, cnt])
    # Worst-case L%4096==4095 coset stress test for Duff's-device tbld_fe1 (<= 64/coset):
    _c_f1_wc, _, _ = _run_fe1_dir(Trace(), DST, 4095, 0, 0, 1 << 64, 1 << 64, K_=5334, force_=(1, 1, 1 << 64, 1 << 64), o2_0_=12345)
    assert _c_f1_wc <= cert.TBLDFE1_FIX + Fr(12385, 2048) * 4095 + 64

    # 4. Exact-run-length UDIV weighted 3D-Dirichlet tbld_o2_fe1_dir check (16x128=2048-row fast loop, B_ab=32, 10433/1024 insns/fast-row, E_Z_CARRY=0!)
    _dir3d_cache = {}
    def _find_dir_3d(do2_, s0_, s1_, Ko2_, Kab_):
        ck_ = (do2_, s0_, s1_, Ko2_, Kab_)
        if ck_ in _dir3d_cache: return _dir3d_cache[ck_]
        boxes_ = {}
        for j_ in range(Ko2_ * Kab_ * Kab_ + 1):
            ko_ = (((j_ * do2_) % p) * Ko2_) // p
            ka_ = (((j_ * s0_) & mask) * Kab_) >> 64
            kb_ = (((j_ * s1_) & mask) * Kab_) >> 64
            key_ = (ko_, ka_, kb_)
            if key_ in boxes_:
                s_ = j_ - boxes_[key_]
                sd_ = (s_ * do2_) % p
                if sd_ > p // 2: sd_ -= p
                sgn_ = -1 if sd_ < 0 else 1
                do2_e_ = -sd_ if sd_ < 0 else sd_
                sa_e_ = (sgn_ * s_ * s0_) & M192; sb_e_ = (sgn_ * s_ * s1_) & M192
                _, fa_ = _split_2l(sa_e_); _, fb_ = _split_2l(sb_e_)
                assert do2_e_ < (p + Ko2_ - 1) // Ko2_ and abs(fa_) * Kab_ < (1 << 64) and abs(fb_) * Kab_ < (1 << 64)
                res_ = (s_, sgn_, do2_e_, sa_e_, sb_e_)
                _dir3d_cache[ck_] = res_
                return res_
            boxes_[key_] = j_
        raise AssertionError('3D pigeonhole failed')

    def _run_o2_fe1_dir(mem_, dst_, n_rows_, o2_0_, o2_d_, t0_, t1_, s0_, s1_, Ko2_=32, Kab_=16, force_=None):
        if force_ is not None:
            s_, sgn_, do2_eff_ = force_
            sa_eff_ = (sgn_ * s_ * s0_) & M192; sb_eff_ = (sgn_ * s_ * s1_) & M192
        else:
            s_, sgn_, do2_eff_, sa_eff_, sb_eff_ = _find_dir_3d(o2_d_, s0_, s1_, Ko2_, Kab_)
        Ia_, fa_ = _split_2l(sa_eff_); Ib_, fb_ = _split_2l(sb_eff_)
        Da_lo_, Da_sg_ = _signed64_pair(32 * fa_); Db_lo_, Db_sg_ = _signed64_pair(32 * fb_)
        fa_lo_, fa_sg_ = _signed64_pair(fa_); fb_lo_, fb_sg_ = _signed64_pair(fb_)
        q_, rem_ = divmod(n_rows_, s_)
        groups_ = []
        if rem_ > 0: groups_.append((0, rem_, q_ + 1))
        if q_ > 0 and s_ - rem_ > 0: groups_.append((rem_, s_ - rem_, q_))
        G_o2_ = 0
        tot_ = 0
        for r_st_, n_cos_, L_ in groups_:
            idx0_ = r_st_ if sgn_ == 1 else r_st_ + (L_ - 1) * s_
            intra_ = (s_ * 256) if sgn_ == 1 else ((-s_ * 256) & mask)
            put(mem_, AB + 0, (o2_0_ + idx0_ * o2_d_) % p)
            put(mem_, AB + 32, (t0_ + idx0_ * s0_) & M192, 3); put(mem_, AB + 56, (t1_ + idx0_ * s1_) & M192, 3)
            put(mem_, AB + 80, do2_eff_)
            mem_[AB + 112] = fa_lo_; put(mem_, AB + 120, Ia_, 2)
            mem_[AB + 136] = fb_lo_; put(mem_, AB + 144, Ib_, 2)
            put(mem_, AB + 160, G_o2_)
            mem_[AB + 192] = Da_lo_; mem_[AB + 200] = Da_sg_
            mem_[AB + 208] = Db_lo_; mem_[AB + 216] = Db_sg_
            mem_[AB + 224] = fa_sg_; mem_[AB + 232] = fb_sg_
            put(mem_, AB + 240, o2_d_)
            put(mem_, AB + 272, s0_ & M192, 3); put(mem_, AB + 296, s1_ & M192, 3)
            tot_ += run(route, 'tbld_o2_fe1_dir', mem_, dict(x0=dst_ + idx0_ * 256, x1=AB, x2=L_, x3=n_cos_, x4=intra_))
        return tot_, s_, sgn_

    seen_o2_sgn = set()
    for n_rows, o2_d, force_o2, o2_0_ov in (
        (320, p // 40, (1, 1, p // 40), None),
        (320, p - (p // 40), (1, -1, p // 40), None),
        (300, 0, (1, 1, 0), p - 1),
        (640, 1, (1, 1, 1), p - 1000),
        (512, (p + 263) // 264, (1, 1, (p + 263) // 264), 12345),
        (300, rng.randrange(p), None, None),
        (400, rng.randrange(p), None, None),
    ):
        mem = Trace()
        o2_0 = rng.randrange(p) if o2_0_ov is None else o2_0_ov
        t0, t1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        s0, s1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        if force_o2 is not None:
            s0 = (s0 & ~mask) | ((1 << 64) // 300); s1 = (s1 & ~mask) | ((1 << 64) - (1 << 64) // 300)
        Ko2_t, Kab_t = (256 if n_rows == 512 else (1024 if o2_d <= 1 else 40), 256) if force_o2 else (16, 16)
        cnt, s_o2, sgn_o2 = _run_o2_fe1_dir(mem, DST, n_rows, o2_0, o2_d, t0, t1, s0, s1, Ko2_=Ko2_t, Kab_=Kab_t, force_=force_o2)
        seen_o2_sgn.add(sgn_o2)
        ub = cert.TBLDO2FE1_FIX + (Fr(10433, 1024) + Fr(160, Ko2_t)) * n_rows + 320 * s_o2
        assert cnt <= ub, (cnt, float(ub), s_o2, n_rows)
        vo2, c0, c1 = o2_0, t0, t1
        for r_ in range(n_rows):
            a_ = DST + 256 * r_
            assert get(mem, a_) % p == vo2
            got0 = (mem[a_ + 32] & mask) | ((mem[a_ + 40] & mask) << 64)
            got1 = (mem[a_ + 48] & mask) | ((mem[a_ + 56] & mask) << 64)
            for g_, c_ in ((got0, c0), (got1, c1)):
                diff_ = ((g_ << 64) - c_) & M192
                if diff_ >= (1 << 191): diff_ -= (1 << 192)
                assert abs(diff_) * Kab_t <= (Kab_t + 32) * (1 << 64), (r_, diff_ / (1 << 64))
            vo2 = (vo2 + o2_d) % p; c0 = (c0 + s0) & M192; c1 = (c1 + s1) & M192
        result['tbld_o2_fe1_dir'].append([n_rows, s_o2, sgn_o2, cnt])
    assert seen_o2_sgn == {1, -1}
    # Explicit non-final wrap & tail excess assertions for exact-run-length UDIV Duff's-device tbld_o2_fe1_dir (<= 160/wrap, <= 320/coset)
    # and tbld_p1_dir_pp/pm (<= 160/K wraps, <= 530/coset) + worst-case L=2047/K_O2=2557 & _safe_steps_256 bit-boundary checks:
    _o2d_nf = p // 1024
    _c_o2_nw, _, _ = _run_o2_fe1_dir(Trace(), DST, 512, 10, _o2d_nf, 0, 0, 0, 0, Ko2_=1024, Kab_=256, force_=(1, 1, _o2d_nf))
    assert _c_o2_nw <= cert.TBLDO2FE1_FIX + Fr(10433, 1024) * 512
    for _ph in (0, 15, 31, 47, 63):
        _Lw = 513 + _ph
        _cw, _, _ = _run_o2_fe1_dir(Trace(), DST, _Lw, (M256 - (64 + _ph) * _o2d_nf - 1) % p, _o2d_nf, 0, 0, 0, 0, Ko2_=1024, Kab_=256, force_=(1, 1, _o2d_nf))
        assert _cw - 60 - Fr(10433, 1024) * _Lw <= 160, (_ph, _cw)
    _c_o2_t2047, _, _ = _run_o2_fe1_dir(Trace(), DST, 2047, 0, (1 << 140) + 1, 0, 0, 0, 0, Ko2_=2557, Kab_=145, force_=(1, 1, (1 << 140) + 1))
    assert _c_o2_t2047 <= cert.TBLDO2FE1_FIX + (Fr(10433, 1024) + Fr(160, 2557)) * 2047 + 320
    _o2d_w2 = (p - 1) // 511
    _c_o2_w2, _, _ = _run_o2_fe1_dir(Trace(), DST, 3 * 511, 0, _o2d_w2, 0, 0, 0, 0, Ko2_=511, Kab_=145, force_=(1, 1, _o2d_w2))
    assert _c_o2_w2 <= cert.TBLDO2FE1_FIX + (Fr(10433, 1024) + Fr(160, 511)) * (3 * 511) + 320
    for _sgn_t in (1, -1):
        _d_nf = p // 1024; _dt_nf = _sgn_t * _d_nf
        _t_safe = (p // 2) if _sgn_t < 0 else 10
        _t_wrap = (79 * _d_nf) if _sgn_t < 0 else (M256 - 79 * _d_nf)
        _cf, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_safe, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _cs, *_ = _run_p1_dir(Trace(), DST, 512, M256 - 79 * _d_nf, _t_safe, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _ct, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_wrap, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _cb, *_ = _run_p1_dir(Trace(), DST, 512, M256 - 79 * _d_nf, _t_wrap, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        assert max(_cs - _cf, _ct - _cf) <= 80 and _cb - _cf <= 160, (_sgn_t, _cf, _cs, _ct, _cb)
        _cm0, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_safe, (1 << 190) + 17, _dt_nf % p, 64, K_=1024, force_=(1, 1, (1 << 190) + 17, _dt_nf))
        _cm1, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_wrap, (1 << 190) + 17, _dt_nf % p, 64, K_=1024, force_=(1, 1, (1 << 190) + 17, _dt_nf))
        assert _cm1 - _cm0 <= 160, (_sgn_t, _cm0, _cm1)
        _c63, *_ = _run_p1_dir(Trace(), DST, 63, 10, _t_safe, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        assert _c63 <= cert.TBLDP1_DIR_FIX + Fr(20481, 2048) * 63 + 530, (_sgn_t, _c63)

    # 5. 1D-Dirichlet-stride quadratic tbld_sq_dir (SQ_0/1, negative step2_s, U=d_t) & tbld_sq2_dir (SQ_2, positive step2_s, U=d_t+8192*step2_s)
    def _run_sq_dir(mem_, dst_, v0_, d0_, s2_, L_, stride_, w4_, fn_='tbld_sq_dir', w7_=0):
        vals_ = (v0_, d0_, s2_, 8192 * s2_) if fn_ == 'tbld_sq2_dir' else (v0_, d0_, s2_)
        for idx_, val_ in enumerate(vals_): put(mem_, AB + 32 * idx_, val_)
        regs_ = dict(x0=dst_, x1=AB, x2=L_, x3=stride_ & mask, x4=w4_)
        if fn_ == 'tbld_sq_dir': regs_['x5'] = w7_
        return run(route, fn_, mem_, regs_)

    def _find_dir_1d(dl_, K_):
        boxes_ = {}
        for j_ in range(K_ + 1):
            key_ = (((j_ * dl_) % p) * K_) // p
            if key_ in boxes_:
                s_ = j_ - boxes_[key_]
                sd_ = (s_ * dl_) % p
                if sd_ > p // 2: sd_ -= p
                return s_, sd_
            boxes_[key_] = j_
        raise AssertionError('1D pigeonhole failed')

    def _run_sq_chunk(mem_, dst_, v0_, d0_, stp2_signed_, L_chunk_, w4_, K_dir_, fn_='tbld_sq_dir', w7_=0):
        # 1D Dirichlet on d0_ + vertex-split monotone runs:
        #   fn_=='tbld_sq2_dir': stp2_signed_ > 0 (d_t increases by +step2_s)
        #   fn_=='tbld_sq_dir':  stp2_signed_ < 0 (d_t decreases by -step2_s_mag; both forward pre-vertex and backward post-vertex runs have d_t >= 0 decreasing!)
        s_, _ = _find_dir_1d(d0_, K_dir_)
        s2_s_ = s_ * s_ * abs(stp2_signed_)
        assert s2_s_ < p // 4
        stp2_mod_ = stp2_signed_ % p
        tot_ = 0
        for c_ in range(min(s_, L_chunk_)):
            L_c_ = (L_chunk_ - 1 - c_) // s_ + 1
            vc0_ = (v0_ + c_ * d0_ + (c_ * (c_ - 1) // 2) * stp2_mod_) % p
            df0_ = (s_ * d0_ + (c_ * s_ + s_ * (s_ - 1) // 2) * stp2_mod_) % p
            if df0_ > p // 2: df0_ -= p
            if stp2_signed_ > 0:
                if df0_ >= 0:
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * c_, vc0_, df0_, s2_s_, L_c_, 64 * s_, w4_, fn_, w7_)
                else:
                    j_v_ = min(L_c_ - 1, (-df0_ + s2_s_ - 1) // s2_s_)
                    if j_v_ > 0:
                        vj_ = (vc0_ + j_v_ * df0_ + (j_v_ * (j_v_ - 1) // 2) * s2_s_) % p
                        db_ = -(df0_ + (j_v_ - 1) * s2_s_)
                        assert db_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j_v_ * s_), vj_, db_, s2_s_, j_v_ + 1, -64 * s_, w4_, fn_, w7_)
                    if j_v_ + 1 < L_c_:
                        j1_ = j_v_ + 1
                        vj1_ = (vc0_ + j1_ * df0_ + (j1_ * (j1_ - 1) // 2) * s2_s_) % p
                        df1_ = df0_ + j1_ * s2_s_
                        assert df1_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j1_ * s_), vj1_, df1_, s2_s_, L_c_ - j1_, 64 * s_, w4_, fn_, w7_)
            else:
                if df0_ < 0:
                    j_e_ = L_c_ - 1
                    ve_ = (vc0_ + j_e_ * df0_ - (j_e_ * (j_e_ - 1) // 2) * s2_s_) % p
                    db_ = -(df0_ - (j_e_ - 1) * s2_s_) if j_e_ > 0 else 0
                    assert db_ >= 0
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j_e_ * s_), ve_, db_, s2_s_, L_c_, -64 * s_, w4_, fn_, w7_)
                else:
                    j_v_ = min(L_c_ - 1, df0_ // s2_s_)
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * c_, vc0_, df0_, s2_s_, j_v_ + 1, 64 * s_, w4_, fn_, w7_)
                    if j_v_ + 1 < L_c_:
                        j_e_ = L_c_ - 1
                        ve_ = (vc0_ + j_e_ * df0_ - (j_e_ * (j_e_ - 1) // 2) * s2_s_) % p
                        db_ = -(df0_ - (j_e_ - 1) * s2_s_)
                        assert db_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j_e_ * s_), ve_, db_, s2_s_, L_c_ - 1 - j_v_, -64 * s_, w4_, fn_, w7_)
        return tot_, s_

    sq_noncanon_seen = False
    for name_, fn_, v0_, d0_, s2_, L_, w4_, w7_ in (
        ('sq0_hiD_wrap', 'tbld_sq_dir', (p - 150 * (1 << 240)) % p, 1 << 240, 1 << 160, 300, 0, 0),
        ('sq0_loD_fb', 'tbld_sq_dir', (p - 150 * (16 * 8192 * (1 << 160))) % p, 16 * 8192 * (1 << 160), 1 << 160, 300, 0, 0),
        ('sq0_noncanon', 'tbld_sq_dir', p - 10, 500, 10, 16, 0, 0),
        ('sq2_hiD_wrap', 'tbld_sq2_dir', (p - 150 * (1 << 240)) % p, (1 << 240) + 123, 1 << 106, 300, 0, 0),
        ('sq2_dcarry', 'tbld_sq2_dir', (p - 150 * (1 << 240)) % p, (1 << 240) + (1 << 128) - 5 * (1 << 106), 1 << 106, 300, 0, 0),
        ('sq2_loD_fb', 'tbld_sq2_dir', (p - 150 * (16 * 8192 * (1 << 106))) % p, 16 * 8192 * (1 << 106), 1 << 106, 300, 0, 0),
    ):
        mem = Trace()
        cnt = _run_sq_dir(mem, DST, v0_, d0_, s2_, L_, 64, w4_, fn_, w7_)
        v, d = v0_, d0_
        for r_ in range(L_):
            if fn_ == 'tbld_sq_dir':
                got_v = get(mem, DST + 64 * r_)
                _exp_hi = (w4_ << 128) | (w7_ << 192)
                assert 0 <= got_v < (1 << 256) and got_v % p == v and get(mem, DST + 64 * r_ + 32) == _exp_hi
            else:
                got_v = get(mem, DST + 64 * r_ + 16)
                assert 0 <= got_v < (1 << 256) and got_v % p == v
                assert (mem.read_strict(DST + 64 * r_), mem.read_strict(DST + 64 * r_ + 8),
                        mem.read_strict(DST + 64 * r_ + 48), mem.read_strict(DST + 64 * r_ + 56)) == (
                    cert.SQ_AP_T0_LO + 128, 1 << 36, 34 * (1 << 40) + 0x7010000 + 320, 34 * (1 << 40) + 0x7010000 + 64)
            if got_v >= p: sq_noncanon_seen = True
            v = (v + d) % p; d = (d + s2_) % p if fn_ == 'tbld_sq2_dir' else (d - s2_) % p
        if d0_ >= 16 * 8192 * s2_:
            c_nw = _run_sq_dir(Trace(), DST, 100, d0_, s2_, L_, 64, w4_, fn_, w7_)
            assert cnt - c_nw <= (240 if fn_ == 'tbld_sq2_dir' else 200), (name_, cnt - c_nw)
        result[fn_].append([name_, L_, cnt])
    assert sq_noncanon_seen
    # Verify full vertex-split 1D Dirichlet chunk driver on real Middle-m SQ_0/1/2 quadratic progressions:
    _inv116_tc = pow(1 << 116, -1, p)
    _sqk0_tc, _sqk1_tc, _sqk2_tc = (_inv116_tc - (1 << 25)) % p, ((1 << 166) - (1 << 25)) % p, 1 << 25
    for kind_, fn_, k_, stp2_s_, w4_, w7_, is_sq2_ in (
        ('SQ_0', 'tbld_sq_dir', _sqk0_tc, -((-2 * _sqk0_tc * pow(2, 130, p)) % p), 0, 0, False),
        ('SQ_1', 'tbld_sq_dir', _sqk1_tc, -((-2 * _sqk1_tc * pow(2, 130, p)) % p), 0, 0, False),
        ('SQ_2', 'tbld_sq2_dir', _sqk2_tc, 2 * _sqk2_tc, 0, 0, True),
    ):
        x0_c = ((0x987654321 << 50) | 12345) if is_sq2_ else ((12345 << 65) | 0x987654321)
        v0_c = (k_ * x0_c * x0_c) % p
        d0_c = (k_ * (2 * x0_c + 1)) % p if is_sq2_ else (k_ * (2 * x0_c * (1 << 65) + (1 << 130))) % p
        mem_c = Trace()
        cnt_c, s_c = _run_sq_chunk(mem_c, DST, v0_c, d0_c, stp2_s_, 64, w4_, 16, fn_, w7_)
        for r_ in range(64):
            xr_ = ((0x987654321 << 50) | (12345 + r_)) if is_sq2_ else (((12345 + r_) << 65) | 0x987654321)
            if not is_sq2_:
                assert get(mem_c, DST + 64 * r_) % p == (k_ * xr_ * xr_) % p and get(mem_c, DST + 64 * r_ + 32) == 0
            else:
                assert get(mem_c, DST + 64 * r_ + 16) % p == (k_ * xr_ * xr_) % p
                assert (mem_c.read_strict(DST + 64 * r_), mem_c.read_strict(DST + 64 * r_ + 8),
                        mem_c.read_strict(DST + 64 * r_ + 48), mem_c.read_strict(DST + 64 * r_ + 56)) == (
                    cert.SQ_AP_T0_LO + 128, 1 << 36, 34 * (1 << 40) + 0x7010000 + 320, 34 * (1 << 40) + 0x7010000 + 64)
        result[fn_].append([kind_ + '_dir_chunk', s_c, cnt_c])

    # 5b. 16x-unrolled 448-bit torus tbld_beta448 check (exact 15 + (73/8)*n, 16 B stack, BETA_0/1/2 windows!)
    def to_torus448(v):
        return (((v % p) << 449) + p) // (2 * p) & M448
    for win_i, (lo_b, b_bits, sh_b) in enumerate((
        (cert.BETA_AP_T0_LO, 40, 0),
        (cert.BETA_AP_T1_LO, 39, 86),
        (cert.BETA_AP_T2_LO, 39, 171),
    )):
        hi_b = lo_b + cert.BETA_AP_BYTES
        step_v = to_torus448((cert.BETA_P * (1 << sh_b)) % p)
        for bank_id in (0, (1 << b_bits) - 1):
            for r0, n_r in ((0, 16), ((1 << 46) - 32, 32)):
                mem = Trace(lo_b, hi_b)
                dst = lo_b + (r0 << 6)
                init_v = (to_torus448((cert.BETA_P * (bank_id << (sh_b + 46))) % p) - (3 * (1 << 45) if win_i == 0 else 0) + r0 * step_v) & M448
                put(mem, AB, init_v, 7); put(mem, AB + 64, step_v, 7)
                cnt = run(route, 'tbld_beta448', mem, dict(x0=dst, x1=n_r, x2=AB, x3=AB + 64))
                assert cnt == cert.TBLDBETA_FIX + n_r * cert.TBLDBETA_ROW == 15 + Fr(73, 8) * n_r
                cur_v = init_v
                for rr_ in range(n_r):
                    for wi_ in range(7):
                        assert mem.read_strict(dst + 64 * rr_ + 8 * wi_) == ((cur_v >> (64 * wi_)) & mask)
                    assert mem.read_strict(dst + 64 * rr_ + 56) == 0
                    cur_v = (cur_v + step_v) & M448
                result['tbld_beta448'].append([win_i, bank_id, r0, n_r, cnt])

    # 6. Full 337-FAM bank-bounds round-trip (when called from experiment.py with pool + bank_rows)
    if bank_rows is not None:
        xs, ys, BETA = pool['xs'], pool['ys'], pool['BETA']
        BETA2 = (BETA * BETA) % p
        Ay = [y * y % p for y in ys]
        _k_sq_tc = (4 * _inv116_tc) % p
        _k_sq_inv_tc = pow(_k_sq_tc, -1, p)
        _k_sq3_inv_tc = pow(_k_sq_tc, -3, p)
        def _pm(a_, b_):
            r_ = [0] * (len(a_) + len(b_) - 1)
            for i_, x_ in enumerate(a_):
                for j_, y_ in enumerate(b_): r_[i_ + j_] = (r_[i_ + j_] + x_ * y_) % p
            return r_
        def _pr(rts_):
            pol_ = [1]
            for rt_ in rts_: pol_ = _pm(pol_, [(-rt_) % p, 1])
            return pol_
        _Ps = [_pr([Ay[2 * q], Ay[2 * q + 1]]) for q in range(32)]
        _Qs = [_pm(_pm(_Ps[4 * h], _Ps[4 * h + 1]), _pm(_Ps[4 * h + 2], _Ps[4 * h + 3])) for h in range(8)]
        _s_oct = [(Ay[8 * h] + Ay[8 * h + 1]) % p for h in range(8)]
        _c_oct = [[(Ay[8 * h + 2 * m] * Ay[8 * h + 2 * m + 1]) % p for m in range(4)] for h in range(8)]
        _c3_oct = [_c_oct[h][3] for h in range(8)]
        _kd_tc = _inv116_tc; _kd4_tc = pow(_kd_tc, 4, p); _kd7_tc = pow(_kd_tc, 7, p); _kk_tc = (_k_sq_tc * _kd_tc) % p
        _kd_scl_tc = (1, 1, _kd_tc, (2*_kd_tc*_kd_tc)%p, pow(_kd_tc,3,p), (2*pow(_kd_tc,4,p))%p, (4*pow(_kd_tc,5,p))%p, (4*pow(_kd_tc,6,p))%p)
        _kd_qfac_tc = tuple((_kd7_tc * pow(_kd_scl_tc[d_], -1, p)) % p for d_ in range(8))
        _x3b_cs_tc = []
        for _h in range(8):
            _c0, _c1, _c2, _c3 = _c_oct[_h]
            _C2 = ((_c0 - _c1) * pow((_c0 - _c2) % p, -1, p)) % p
            _C3 = pow((pow(_kk_tc, 3, p) * (_c0 - _c3) * (_c1 - _c3) * (_c2 - _c3)) % p, -1, p)
            _x3b_cs_tc.append((1, 1, _C2, _C3))
        _l_slope = [(_k_sq_inv_tc * pow((Ay[2 * q + 1] - Ay[2 * q]) % p, -1, p)) % p for q in range(32)]
        _l_const = [((-Ay[2 * q + 1]) * _l_slope[q]) % p for q in range(32)]
        def _sq_tc(q_): return [(q_[d_] * _kd_qfac_tc[d_]) % p for d_ in range(8)]
        POLY48 = [_sq_tc(_Qs[1]), _sq_tc(_Qs[0]), _sq_tc(_Qs[3]), _sq_tc(_Qs[2]), _sq_tc(_Qs[5]), _sq_tc(_Qs[4]), _sq_tc(_Qs[7]), _sq_tc(_Qs[6])]
        for _hi_h, _lo_h in ((7, 6), (5, 4), (3, 2), (1, 0)):
            POLY48 += [[(_kd_tc * _c3_oct[_hi_h]) % p, (-_kd_tc * _s_oct[_hi_h]) % p], [(_kd_tc * _c3_oct[_lo_h]) % p, (-_kd_tc * _s_oct[_lo_h]) % p]]
        for _k in range(16):
            POLY48 += [[_l_const[2 * _k + 1], _l_slope[2 * _k + 1]], [_l_const[2 * _k], _l_slope[2 * _k]]]
        K8_01_SPEC = ((57, 1, 0), (56, 1, 102))
        # Each 5-bank group (p_idx=0,1,2) for (de=2+2*p_idx, do=3+2*p_idx):
        #   (latch_bits, row_deg, row_sh, prev_deg, prev_bits, prev_sh, next_deg, next_bits, next_sh)
        K8_15_SPEC = []
        for _pi in range(3):
            _de, _do = 2 + 2 * _pi, 3 + 2 * _pi
            K8_15_SPEC += [
                (54, _de, 0,   0, 0, 0, 0, 0, 0),
                (54, _de, 102, 0, 0, 0, 0, 0, 0),
                (54, _de, 204, _do, 50, 0, 4, 0, 0),  # latch = even[255:252] | (odd[49:0]<<4)
                (55, _do, 50,  0, 0, 0, 0, 0, 0),
                (55, _do, 153, 0, 0, 0, 0, 0, 0),
            ]
        def sub_base(fam):
            if fam < 320: return cert.Z_AP_LO + (fam << 47)
            return cert.FAM_BASE_64P[fam] << 56
        def bank_bounds(fam):
            lo = sub_base(fam)
            sz = cert.Z_128T_BYTES if fam in cert.Z_128T_FAMS else (cert.Z_64T_BYTES if fam in cert.Z_64T_FAMS else cert.SUB_AP_64P)
            return lo, lo + sz
        def banks(bits): return sorted({0, 1, (1 << bits) - 1, 0x1F35A9 % (1 << bits)})
        bank_out = dict(rows=0, builds=0, tbld=0, tbld_p1_dir=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq_dir=0, tbld_sq2_dir=0)

        def compare_exact(base, n, rb, kind, k, j, idx0, sh, mem, fam):
            lo_b, hi_b = bank_bounds(fam)
            for r_ in range(n):
                row_a = base + (r_ << rb)
                assert lo_b <= row_a and row_a + (1 << rb) <= hi_b
                want = bank_rows(kind, k, j, idx0 + r_, rb, sh)
                for off in range(0, 1 << rb, 8):
                    if off in want:
                        assert mem.read_strict(row_a + off) == want[off], (kind, k, j, r_, off)
                bank_out['rows'] += 1
            bank_out['builds'] += 1

        # 6a. Q_TBL_TOOM3 5-bank Z_0(96), Z_1(100), ZZ2_W2(100), Z2_0(100), Z2_1(68) via 16x-unrolled tbld_qt_el_pair + tbld_qt_el16 + tbld_qt_fe1_256!
        _qB = (1 << 96) % p; _qB2 = (_qB * _qB) % p; _qB3 = (_qB2 * _qB) % p; _qB4 = (_qB2 * _qB2) % p
        _qi2 = pow(2, -1, p); _qi6 = pow(6, -1, p)
        _QT_W = ((1 - _qB2 + 3*_qi6*_qB3 - 3*_qi6*_qB) % p, (_qi2*_qB2 - 3*_qi6*_qB3 + 6*_qi6*_qB) % p,
                 (_qi2*_qB2 - _qi6*_qB3 - 2*_qi6*_qB) % p, (_qi6*_qB3 - _qi6*_qB) % p,
                 (_qB4 - _qB2 - 12*_qi6*_qB3 + 12*_qi6*_qB) % p)
        _QT_L = (1, (1 << 95) % p, (-(1 << 95)) % p, 0, (1 << 192) % p)
        def _to_t256(v_): return (((v_ % p) << 257) + p) // (2 * p) & M256
        bank_out['tbld_qt_el_pair'] = 0; bank_out['tbld_qt_el16'] = 0; bank_out['tbld_qt_fe1_256'] = 0
        for jj in (0, 63):
            q_j = jj // 2; h_j, m_j = divmod(q_j, 4); dq_j = (Ay[2 * q_j + 1] - Ay[2 * q_j]) % p
            _fm_inv_j = (pow(_x3b_cs_tc[h_j][m_j], -1, p) * _kd4_tc) % p
            sc_j = (dq_j * _k_sq3_inv_tc * _fm_inv_j) % p; sc2_j = (sc_j * sc_j) % p
            a, yX = xs[jj], ys[jj]; A = (yX * yX) % p; a2 = (a * a) % p; a3 = (a2 * a) % p; a4 = (a2 * a2) % p
            c_e0z, c_e0z2 = ((3*a3 + 2*A) * sc_j) % p, (6*a3*A * sc2_j) % p
            c_e2z, c_e2z2 = (3*a2 * sc_j) % p, (6*a2*A * sc2_j) % p
            c_o0z, c_o0z2 = (2*yX * sc_j) % p, (6*a3*yX * sc2_j) % p
            c_o1z, c_o1z2 = (4*a*yX * sc_j) % p, (6*a4*yX * sc2_j) % p
            c_o2z2 = (6*a2*yX * sc2_j) % p
            c_e1z, c_e1z2, c_e10 = ((3*a4 + 4*a*A) * sc_j) % p, (6*a4*A * sc2_j) % p, a
            for bi, (kind_, wk_, fam_, r_bits_, w_bits_) in enumerate((
                ('Z', 0, 2*jj, 39, 96), ('Z', 1, 2*jj+1, 39, 100), ('ZZ2', 2, 256+jj, 38, 100),
                ('Z2', 0, 128+2*jj, 38, 100), ('Z2', 1, 128+2*jj+1, 38, 68),
            )):
                lo_b, hi_b = bank_bounds(fam_); n_s = 16; b_max = (1 << (w_bits_ - r_bits_)) - 1
                b_list = sorted({0, b_max // 2, b_max})
                for b in b_list:
                    for r0 in (0, (1 << r_bits_) - n_s):
                        mem = Trace(lo_b, hi_b); dst = sub_base(fam_) + (r0 << 8)
                        idx0 = (b << r_bits_) | r0
                        if bi == 0: vk0 = idx0
                        elif bi in (1, 2):
                            _g2_0 = idx0 >> 98; _vr0 = ((idx0 & ((1 << 98) - 1)) - (_g2_0 << 96)) & ((1 << 98) - 1)
                            vk0 = _vr0 - (1 << 98) if ((bi == 1 and _vr0 >= (3 << 96)) or (bi == 2 and (_vr0 & (1 << 97)))) else _vr0
                        elif bi == 3:
                            _g2_0 = idx0 >> 98; _vr0 = ((idx0 & ((1 << 98) - 1)) + (_g2_0 << 96)) & ((1 << 98) - 1)
                            vk0 = _vr0 - (1 << 98) if _vr0 >= (1 << 95) else _vr0
                        else: vk0 = idx0 - (1 << 68) if (idx0 & (1 << 67)) else idx0
                        def _qtp(c1_, c2_, c0_=0):
                            v0_ = (c1_*_QT_L[bi]*vk0 + c2_*_QT_W[bi]*vk0*vk0 + c0_) % p
                            d0_ = (c1_*_QT_L[bi] + c2_*_QT_W[bi]*(2*vk0 + 1)) % p
                            s2_ = (2*c2_*_QT_W[bi]) % p
                            return v0_, d0_, s2_
                        _e0p, _e2p = _qtp(c_e0z, c_e0z2), _qtp(c_e2z, c_e2z2)
                        _o0p, _o1p = _qtp(c_o0z, c_o0z2), _qtp(c_o1z, c_o1z2)
                        _o2p = _qtp(0, c_o2z2)
                        c_tot_qt = 0
                        for off_, pa_, pb_ in ((0, _e2p, _o2p), (64, _o0p, _e0p)):
                            put(mem, AB+0, pa_[0]); put(mem, AB+32, pb_[0]); put(mem, AB+64, pa_[1]); put(mem, AB+96, pb_[1]); put(mem, AB+128, pa_[2]); put(mem, AB+160, pb_[2])
                            c_p = run(route, 'tbld_qt_el_pair', mem, dict(x0=dst+off_, x1=n_s, x2=256, x3=AB))
                            assert c_p == 41 + Fr(674, 16) * n_s, c_p
                            c_tot_qt += c_p; bank_out['tbld_qt_el_pair'] += 1
                        put(mem, AB+0, _o1p[0]); put(mem, AB+32, _o1p[1]); put(mem, AB+64, _o1p[2])
                        c_o2 = run(route, 'tbld_qt_el16', mem, dict(x0=dst+128, x1=n_s, x2=256, x3=AB))
                        assert c_o2 == 19 + Fr(370, 16) * n_s, c_o2
                        c_tot_qt += c_o2; bank_out['tbld_qt_el16'] += 1
                        _e1c0 = c_e10 if bi == 0 else 0
                        fa_ = _qtp(((-BETA2)*c_e1z)%p, ((-BETA2)*c_e1z2)%p, ((-BETA2)*_e1c0)%p)
                        fb_ = _qtp((-c_e1z)%p, (-c_e1z2)%p, (-_e1c0)%p)
                        put(mem, AB+0, (_to_t256(fa_[0]) + (1 << 127)) & M256); put(mem, AB+32, _to_t256(fa_[1])); put(mem, AB+64, _to_t256(fa_[2]))
                        put(mem, AB+96, (_to_t256(fb_[0]) + (1 << 127)) & M256); put(mem, AB+128, _to_t256(fb_[1])); put(mem, AB+160, _to_t256(fb_[2]))
                        c_f = run(route, 'tbld_qt_fe1_256', mem, dict(x0=dst+160, x1=n_s, x2=256, x3=AB))
                        assert c_f == 37 + Fr(306, 16) * n_s, c_f
                        c_tot_qt += c_f; bank_out['tbld_qt_fe1_256'] += 1
                        assert c_tot_qt == 138 + Fr(253, 2) * n_s
                        for r_ in range(n_s):
                            ra = dst + 256 * r_
                            want = bank_rows(kind_, wk_, jj, idx0 + r_, 8, 0)
                            for off in (0, 32, 64, 96, 128):
                                g_ = sum(mem.read_strict(ra + off + 8 * i) << (64 * i) for i in range(4))
                                w_ = sum(want[off + 8 * i] << (64 * i) for i in range(4))
                                assert g_ % p == w_, (kind_, bi, jj, r_, off)
                            vk_r = vk0 + r_
                            e1_row = (c_e1z*_QT_L[bi]*vk_r + c_e1z2*_QT_W[bi]*vk_r*vk_r + _e1c0) % p
                            for off, ch_v in ((160, (-BETA2 * e1_row) % p), (176, (-e1_row) % p)):
                                g_ = mem.read_strict(ra + off) | (mem.read_strict(ra + off + 8) << 64)
                                rem_ = ((ch_v << 128) - g_ * p) % (p << 128)
                                if 2 * rem_ > (p << 128): rem_ -= (p << 128)
                                assert abs(rem_) * 64 <= (32 + 1) * p, (kind_, bi, jj, r_, off, rem_ / p)
                        bank_out['rows'] += n_s; bank_out['builds'] += 1

        # 6a-bis. R6 2D-Dirichlet R-lagged Q_TBL_TOOM3: execute all 7 charged kernels + real FAM round-trip vs bank_rows().
        _R, _N = 8, 128; _i2R = pow(2 * _R, p - 2, p); _M192 = (1 << 192) - 1
        _t192 = lambda v_: ((v_ % p) << 192) // p
        def _p192(m_, a_, v_):
            for _i in range(3): m_[a_ + 8 * _i] = (v_ >> (64 * _i)) & ((1 << 64) - 1)
        _lc = {}; _cpM = _coM = _cfR = 0; _dS = p // 4096
        for _sa, _sb in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            _kp = 'tbld_qt_lag_pair_' + ('p' if _sa > 0 else 'm') + ('p' if _sb > 0 else 'm')
            _m = Trace(0x1000000, 0x1020000); _d = 0x1000000
            _Aa, _Ab = ((_sa * _dS) * _i2R) % p, ((_sb * _dS) * _i2R) % p
            _Ba, _Bb, _Ca, _Cb = (rng.randrange(p) for _ in range(4))
            _fa = lambda r_, a=_Aa, b=_Ba, c=_Ca: (a * r_ * r_ + b * r_ + c) % p
            _fb = lambda r_, a=_Ab, b=_Bb, c=_Cb: (a * r_ * r_ + b * r_ + c) % p
            for _r in range(_R): put(_m, _d + 256 * _r, _fa(_r)); put(_m, _d + 256 * _r + 32, _fb(_r))
            put(_m, AB, (_fa(_R) - _fa(0)) % p); put(_m, AB + 32, (_fb(_R) - _fb(0)) % p); put(_m, AB + 64, _dS); put(_m, AB + 96, _dS)
            _cpM = max(_cpM, run(route, _kp, _m, dict(x0=_d + 256 * _R, x1=_d, x2=_N, x3=AB))); _lc[_kp] = _lc.get(_kp, 0) + 1
            for _r in range(_R, _R + _N):
                assert sum(_m.read_strict(_d + 256 * _r + 8 * i) << (64 * i) for i in range(4)) % p == _fa(_r)
                assert sum(_m.read_strict(_d + 256 * _r + 32 + 8 * i) << (64 * i) for i in range(4)) % p == _fb(_r)
        for _so in (1, -1):
            _ko = 'tbld_qt_lag_o2_' + ('p' if _so > 0 else 'm')
            _m = Trace(0x1000000, 0x1020000); _d = 0x1000000; _Ao = ((_so * _dS) * _i2R) % p; _Bo, _Co = rng.randrange(p), rng.randrange(p)
            _fo = lambda r_, a=_Ao, b=_Bo, c=_Co: (a * r_ * r_ + b * r_ + c) % p
            for _r in range(_R): put(_m, _d + 256 * _r + 128, _fo(_r))
            put(_m, AB, (_fo(_R) - _fo(0)) % p); put(_m, AB + 32, _dS)
            _coM = max(_coM, run(route, _ko, _m, dict(x0=_d + 256 * _R + 128, x1=_d + 128, x2=_N, x3=AB))); _lc[_ko] = _lc.get(_ko, 0) + 1
            for _r in range(_R, _R + _N):
                assert sum(_m.read_strict(_d + 256 * _r + 128 + 8 * i) << (64 * i) for i in range(4)) % p == _fo(_r)
            if _so == 1:
                for _o in (0, 72): _p192(_m, AB + _o, (_t192(_Co) + (1 << 63)) & _M192); _p192(_m, AB + _o + 24, _t192((_Ao + _Bo) % p)); _p192(_m, AB + _o + 48, _t192((2 * _Ao) % p))
                _cfR = run(route, 'tbld_qt_fe1_192', _m, dict(x0=_d + 160, x1=_N, x2=AB)); _lc['tbld_qt_fe1_192'] = _lc.get('tbld_qt_fe1_192', 0) + 1
                for _r in range(_N):
                    _g1 = _m.read_strict(_d + 256 * _r + 160) | (_m.read_strict(_d + 256 * _r + 168) << 64)
                    _e1 = ((_fo(_r) << 128) - _g1 * p) % (p << 128)
                    assert abs(_e1 - (p << 128 if 2 * _e1 > (p << 128) else 0)) * 64 <= 33 * p
        assert 2 * _cpM + _coM + _cfR <= cert.TBLD_QT_FIX + cert.TBLD_QT_ROW * _N
        for jj in (0, 63):
            q_j = jj // 2; h_j, m_j = divmod(q_j, 4); dq_j = (Ay[2 * q_j + 1] - Ay[2 * q_j]) % p
            sc_j = (dq_j * _k_sq3_inv_tc * pow(_x3b_cs_tc[h_j][m_j], -1, p) * _kd4_tc) % p; sc2_j = (sc_j * sc_j) % p
            a, yX = xs[jj], ys[jj]; A = (yX * yX) % p; a2 = (a * a) % p; a3 = (a2 * a) % p; a4 = (a2 * a2) % p
            _fc = (((3*a2*sc_j)%p,(6*a2*A*sc2_j)%p),(0,(6*a2*yX*sc2_j)%p),((2*yX*sc_j)%p,(6*a3*yX*sc2_j)%p),(((3*a3+2*A)*sc_j)%p,(6*a3*A*sc2_j)%p),((4*a*yX*sc_j)%p,(6*a4*yX*sc2_j)%p))
            c1z, c1z2 = ((3*a4 + 4*a*A) * sc_j) % p, (6*a4*A * sc2_j) % p
            fam_ = 2 * jj; mem = Trace(*bank_bounds(fam_)); dst = sub_base(fam_); _rR, _rN = 2, 16
            _ev = lambda c1_, c2_, r_: (c1_ * _QT_L[0] * r_ + c2_ * _QT_W[0] * r_ * r_) % p
            for _r in range(_rR):
                for _ci, (_c1, _c2) in enumerate(_fc): put(mem, dst + 256 * _r + 32 * _ci, _ev(_c1, _c2, _r))
            _ss = lambda c2_: ('p', (2*_rR*c2_*_QT_W[0])%p) if (2*_rR*c2_*_QT_W[0])%p < (p>>1) else ('m', (p - (2*_rR*c2_*_QT_W[0])%p)%p)
            for _off, _i0, _i1 in ((0, 0, 1), (64, 2, 3)):
                _s0, _d0 = _ss(_fc[_i0][1]); _s1, _d1 = _ss(_fc[_i1][1]); _kn = 'tbld_qt_lag_pair_' + _s0 + _s1
                put(mem, AB, (_ev(*_fc[_i0], _rR) - _ev(*_fc[_i0], 0)) % p); put(mem, AB + 32, (_ev(*_fc[_i1], _rR) - _ev(*_fc[_i1], 0)) % p); put(mem, AB + 64, _d0); put(mem, AB + 96, _d1)
                run(route, _kn, mem, dict(x0=dst + 256 * _rR + _off, x1=dst + _off, x2=_rN, x3=AB)); _lc[_kn] = _lc.get(_kn, 0) + 1
            _s4, _d4 = _ss(_fc[4][1]); _ko = 'tbld_qt_lag_o2_' + _s4
            put(mem, AB, (_ev(*_fc[4], _rR) - _ev(*_fc[4], 0)) % p); put(mem, AB + 32, _d4)
            run(route, _ko, mem, dict(x0=dst + 256 * _rR + 128, x1=dst + 128, x2=_rN, x3=AB)); _lc[_ko] = _lc.get(_ko, 0) + 1
            for _o, _m in ((0, -BETA2), (72, -1)):
                _p192(mem, AB + _o, (_t192((_m * a) % p) + (1 << 63)) & _M192); _p192(mem, AB + _o + 24, _t192((_m * (c1z * _QT_L[0] + c1z2 * _QT_W[0])) % p)); _p192(mem, AB + _o + 48, _t192((_m * 2 * c1z2 * _QT_W[0]) % p))
            run(route, 'tbld_qt_fe1_192', mem, dict(x0=dst + 160, x1=_rR + _rN, x2=AB)); _lc['tbld_qt_fe1_192'] += 1
            for _r in range(_rR, _rR + _rN):
                ra = dst + 256 * _r; want = bank_rows('Z', 0, jj, _r, 8, 0)
                for off in (0, 32, 64, 96, 128): assert sum(mem.read_strict(ra + off + 8 * i) << (64 * i) for i in range(4)) % p == sum(want[off + 8 * i] << (64 * i) for i in range(4))
                e1_r = (c1z * _QT_L[0] * _r + c1z2 * _QT_W[0] * _r * _r + a) % p
                for off, cv in ((160, (-BETA2 * e1_r) % p), (176, (-e1_r) % p)):
                    g_ = mem.read_strict(ra + off) | (mem.read_strict(ra + off + 8) << 64); rm_ = ((cv << 128) - g_ * p) % (p << 128)
                    assert abs(rm_ - (p << 128 if 2 * rm_ > (p << 128) else 0)) * 64 <= 33 * p
        assert len(_lc) == 7; bank_out['r6_qt_lag_kernels'] = _lc; bank_out['r6_qt_lag_verified'] = True

        # 6b. 17-FAM joint-packed K8: 2-bank K8_01 (FAM 320..321, R=45, 2048-B, 48 cols = 24x tbld_p1_dir)
        #     and 15-bank K8_15 (FAM 322..336, R=48, 256-B, 8 cols = 4x tbld_p1_dir):
        for k, fam in enumerate(range(320, 322)):
            lb_, rdeg, rsh = K8_01_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in banks(lb_):
                for r0 in (0, (1 << 45) - n):
                    mem = Trace(lo_b, hi_b); d_row0 = (b << 45) + r0; dst = sub_base(fam) + (r0 << 11)
                    for pair in range(24):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY48[v0][rdeg], POLY48[v1][rdeg]
                        s0 = (al0 * (d_row0 << rsh)) % p; t0 = (al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        _run_p1_dir(mem, dst + 64 * pair, n, s0, t0, ds, dt, 2048)
                    for r_ in range(n):
                        want = bank_rows('K8_01', k, None, (b << 45) | (r0 + r_), 11, 0)
                        for ci_ in range(48):
                            a_ = dst + 2048 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K8_01', k, r_, ci_)
                    bank_out['tbld_p1_dir'] += 24; bank_out['rows'] += n; bank_out['builds'] += 1
        for k, fam in enumerate(range(322, 337)):
            lb_, rdeg, rsh, odeg, obits, osh, ebits, _, _ = K8_15_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in (0, (1 << lb_) - 1):
                if obits:
                    d_hi_e = b & ((1 << ebits) - 1)
                    d_odd = b >> ebits
                for r0 in (0, (1 << 48) - n):
                    mem = Trace(lo_b, hi_b); dst = sub_base(fam) + (r0 << 8)
                    d_row0 = ((d_hi_e << 48) + r0) if obits else ((b << 48) + r0)
                    for pair in range(4):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY48[v0][rdeg], POLY48[v1][rdeg]
                        c0_ = (POLY48[v0][odeg] * (d_odd << osh)) % p if obits else 0
                        c1_ = (POLY48[v1][odeg] * (d_odd << osh)) % p if obits else 0
                        s0 = (c0_ + al0 * (d_row0 << rsh)) % p; t0 = (c1_ + al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        _run_p1_dir(mem, dst + 64 * pair, n, s0, t0, ds, dt, 256)
                    for r_ in range(n):
                        want = bank_rows('K8_15', k, None, (b << 48) | (r0 + r_), 8, 0)
                        for ci_ in range(8):
                            a_ = dst + 256 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K8_15', k, r_, ci_)
                    bank_out['tbld_p1_dir'] += 4; bank_out['rows'] += n; bank_out['builds'] += 1

        # 6c. Global Middle-m SQ_0, SQ_1, SQ_2 (all three 64 PiB, R = 50)
        sq_k0, sq_k1, sq_k2 = _sqk0_tc, _sqk1_tc, _sqk2_tc
        sq0_lo, sq0_hi = cert.SQ_AP_T0_LO, cert.SQ_AP_T0_LO + cert.SQ_AP_T0_BYTES
        sq1_lo, sq1_hi = cert.SQ_AP_T1_LO, cert.SQ_AP_T1_LO + cert.SQ_AP_T1_BYTES
        sq2_lo, sq2_hi = cert.SQ_AP_T2_LO, cert.SQ_AP_T2_LO + cert.SQ_AP_T2_BYTES
        for kind_, lo_, hi_, k_, stp2_, w4_, w7_, b_bits_, fn_, is_sq2_ in (
            ('SQ_0', sq0_lo, sq0_hi, sq_k0, (-2 * sq_k0 * pow(2, 130, p)) % p, 0, 0, 65, 'tbld_sq_dir', False),
            ('SQ_1', sq1_lo, sq1_hi, sq_k1, (-2 * sq_k1 * pow(2, 130, p)) % p, 0, 0, 65, 'tbld_sq_dir', False),
            ('SQ_2', sq2_lo, sq2_hi, sq_k2, (2 * sq_k2) % p, 0, 0, 67, 'tbld_sq2_dir', True),
        ):
            _bs_list = (0, (1 << 66) - 1, 1 << 66, (1 << 67) - 1) if is_sq2_ else (0, (1 << b_bits_) - 1)
            for b in _bs_list:
                for r0 in (0, (1 << 50) - 8):
                    mem = Trace(lo_, hi_)
                    s2_hi = ((b & ((1 << 66) - 1)) ^ ((b >> 66) << 65)) if is_sq2_ else 0
                    x_s = ((s2_hi << 50) | r0) if is_sq2_ else ((r0 << 65) | b)
                    v_s = (k_ * x_s * x_s) % p
                    d_s = (k_ * (2 * x_s + 1)) % p if is_sq2_ else (k_ * (2 * x_s * (1 << 65) + (1 << 130))) % p
                    dst = lo_ + (r0 << 6)
                    cnt = _run_sq_dir(mem, dst, v_s, d_s, stp2_, 8, 64, w4_, fn_, w7_)
                    for off_r in range(8):
                        idx_r = ((b << 50) | (r0 + off_r)) if is_sq2_ else (((r0 + off_r) << 65) | b)
                        want = bank_rows(kind_, 0, None, idx_r, 6, 0)
                        _vo = 16 if is_sq2_ else 0
                        got_v = sum(mem.read_strict(dst + 64 * off_r + _vo + 8 * wi) << (64 * wi) for wi in range(4))
                        want_v = sum(want.get(_vo + 8 * wi, 0) << (64 * wi) for wi in range(4))
                        assert 0 <= got_v < (1 << 256) and got_v % p == want_v
                        _coffs = (0, 8, 48, 56) if is_sq2_ else (32, 40, 48, 56)
                        for off in _coffs: assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                    bank_out[fn_] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1
        # 6d. Verify 3-sign (sgn in {+1, -1}) SQ_1 and SQ_2 via tbld_sq_dir / tbld_sq2_dir!
        _inv116_tc = pow(1 << 116, -1, p)
        for _sk_i, _sgn_v in ((1, 1), (2, -1)):
            for _k_nm, _lo_, _hi_, _k_c, _stp2_, _fn_, _is2 in (
                ('SQ_1', sq1_lo, sq1_hi, sq_k1, (-2 * sq_k1 * pow(2, 130, p)) % p, 'tbld_sq_dir', False),
                ('SQ_2', sq2_lo, sq2_hi, sq_k2, (2 * sq_k2) % p, 'tbld_sq2_dir', True),
            ):
                _b_t = 12345; _r0_t = 64; _m_t = Trace(_lo_, _hi_)
                _x0 = ((_b_t << 50) | _r0_t) if _is2 else ((_r0_t << 65) | _b_t)
                _lin = (_inv116_tc * 2 * _sgn_v * cert.C0) % p if _is2 else (_inv116_tc * 2 * _sgn_v * cert.C0 * ((1 << 141) - 1)) % p
                _cst = 0 if _is2 else (_inv116_tc * _sgn_v * _sgn_v * cert.C0 * cert.C0 - ((1 << 60) if _sgn_v == -1 else 0)) % p
                _v_s = (_k_c * _x0 * _x0 + _lin * _x0 + _cst) % p
                _step = 1 if _is2 else (1 << 65)
                _d_s = (_k_c * (2 * _x0 * _step + _step * _step) + _lin * _step) % p
                _dst = _lo_ + (_r0_t << 6)
                _run_sq_dir(_m_t, _dst, _v_s, _d_s, _stp2_, 8, 64, 0, _fn_, 0)
                for _or in range(8):
                    _ir = ((_b_t << 50) | (_r0_t + _or)) if _is2 else (((_r0_t + _or) << 65) | _b_t)
                    _want = bank_rows(_k_nm, _sk_i, None, _ir, 6, 0)
                    _vo = 16 if _is2 else 0
                    _gv = sum(_m_t.read_strict(_dst + 64 * _or + _vo + 8 * wi) << (64 * wi) for wi in range(4))
                    _wv = sum(_want.get(_vo + 8 * wi, 0) << (64 * wi) for wi in range(4))
                    assert 0 <= _gv < (1 << 256) and _gv % p == _wv
                bank_out[_fn_] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1

        # Negative controls
        mem_sq_nc = Trace(sq0_lo, sq0_hi)
        _stp2_nc = (-2 * sq_k0 * pow(2, 130, p)) % p
        _run_sq_dir(mem_sq_nc, sq0_lo, 0, (sq_k0 * (1 << 130)) % p, _stp2_nc, 8, 64, 0, 'tbld_sq_dir', 0)
        want_k5 = bank_rows('SQ_0', 0, None, 5, 6, 0)
        controls['sq0_bank_start_without_k_rejected'] = any(mem_sq_nc.read_strict(sq0_lo + off) != want_k5.get(off, 0) for off in range(0, 64, 8))
        tr_nc = Trace(sub_base(320), sub_base(320) + cert.SUB_AP_64P)
        _pr_a = sub_base(320) + 2048
        assert _pr_a not in tr_nc and tr_nc[_pr_a] == 0 and _pr_a not in tr_nc.written
        try: tr_nc.read_strict(_pr_a); load_prov_rejected = False
        except KeyError: load_prov_rejected = True
        controls['missing_load_does_not_create_provenance'] = load_prov_rejected
        # Reading outside FAM=321 bank (into FAM=320) fails bounds check:
        tr_b = Trace(sub_base(321), sub_base(321) + cert.SUB_AP_64P)
        try: tr_b.read_strict(sub_base(320)); stripped_rejected = False
        except AssertionError: stripped_rejected = True
        controls['stripped_fam_read_rejected'] = stripped_rejected
        # Forgetting bank offset b*2^R in K8_01 W1 (FAM 321, shift 102) fails row equality:
        mem_nc = Trace(sub_base(321), sub_base(321) + cert.SUB_AP_64P)
        for v in range(48):
            put(mem_nc, AB + 64 * v, POLY48[v][1] * (1 << 102) % p); put(mem_nc, AB + 64 * v + 32, 0)
        run(route, 'tbld', mem_nc, dict(x0=sub_base(321), x1=AB, x2=2, x3=2, x4=48, x5=2048, x6=0))
        compare_exact(sub_base(321), 2, 11, 'K8_01', 1, None, 0, 102, mem_nc, fam=321)
        try: compare_exact(sub_base(321), 2, 11, 'K8_01', 1, None, 5 << 45, 102, mem_nc, fam=321); bank_off_rej = False
        except AssertionError: bank_off_rej = True
        controls['bank_start_without_offset_rejected'] = bank_off_rej
        # Per-bank start values cost <= T_BANK_START:
        mm = defaultdict(int); put(mm, AB, rng.randrange(p)); put(mm, AB + 32, rng.randrange(p))
        cnt_mul = run(field, 'fe_mul_f', mm, dict(x0=DST, x1=AB, x2=AB + 32, x4=cert.C0))
        assert get(mm, DST) % p == get(mm, AB) * get(mm, AB + 32) % p and cnt_mul == 99
        assert 6 * (cnt_mul + 64) <= cert.T_BANK_START // 8
        bank_out['fe_mul_f_insns'] = cnt_mul
        result['banks'] = bank_out

    # Negative control on tbld_fe1 + tbld_beta448: perturbing step breaks torus output
    mem_fe_nc = Trace()
    t0_ = to_torus192(12345); s0_ = to_torus192(67890)
    _run_fe1_dir(mem_fe_nc, DST, 4, t0_, t0_, (s0_ + (1 << 66)) & M192, s0_, force_=(1, 1, (s0_ + (1 << 66)) & M192, s0_))
    controls['tbld_fe1_perturbed_step_rejected'] = (mem_fe_nc[DST + 256 + 32] != (((t0_ + s0_) & M192) >> 64 & mask))
    mem_b_nc = Trace()
    bi_ = to_torus448(cert.BETA_P); bs_ = to_torus448((cert.BETA_P * 2) % p)
    put(mem_b_nc, AB, bi_, 7); put(mem_b_nc, AB + 64, (bs_ + (1 << 66)) & M448, 7)
    run(route, 'tbld_beta448', mem_b_nc, dict(x0=DST, x1=16, x2=AB, x3=AB + 64))
    controls['tbld_beta448_perturbed_step_rejected'] = (mem_b_nc[DST + 64 + 8] != (((bi_ + bs_) & M448) >> 64 & mask))

    assert all(v <= SP - STACK_LO for v in max_stack.values()), max_stack
    result['builder_stack'] = dict(interval=[hex(STACK_LO), hex(SP)], size_bytes=SP - STACK_LO, max_used_bytes=max_stack)
    assert all(controls.values()), controls
    result['negative_controls'] = controls
    result['ok'] = True
    result['seconds'] = round(time.monotonic() - started, 3)
    return result


if __name__ == '__main__':
    root = next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path('/snapshot/files'), pathlib.Path.cwd()) if (p / 'kernels/a64.py').is_file())
    sys.path.insert(0, str(root))
    import certificate
    print(json.dumps(check(root, certificate), sort_keys=True))
