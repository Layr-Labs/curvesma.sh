"""Finite 312-FAM table-builder value/count checks for asymmetric 5-bank Z(103,103,50)+Z2(102,102,52) + 12-FAM joint K6_32/K6_8 (MX=60).

Tests tbld (exact 4+11*v+20*v*n), exact-run-length UDIV 2D Dirichlet-stride 4096x tbld_p1_dir_pp/pm (64x64 guard-free fast loop,
64/16/4/1 fast remainder, 1-row slow wrap, deterministic worst-case <= 160 + (20481/2048 + 720/K)*n + 1050*s), unified 4096x (32x128) 6-insn 2-limb 2D-Dirichlet st64b tbld_fe1
(<= 74 + (6193/1024)*n + 1170*s, on Z_0/Z_1/ZZ2_W2), exact-run-length UDIV 3D-Dirichlet 2-limb 2048x tbld_o2_fe1_dir (16x128=2048-row guard-free fast loop, B_ab=32, mul/umulh resync,
deterministic worst-case <= 180 + (10433/1024 + 260/K_o2)*n + 500*s, E_Z_CARRY=0), 1D-Dirichlet 1024x tbld_sq_dir/tbld_sq2_dir + 16x-unrolled tbld_sq_m0/tbld_sq_m2 (6-table middle-m SQ_TBL),
and tbld_beta448 (15 + (73/8)*n) across Z_0/1, Z2_0/1, joint ZZ2_W2, K6_32, K6_8, SQ_0..2/M0..2, and BETA_0..2 inside T's 64-KiB builder_stack.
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
        # Extract tbld, tbld_p1_dir_pp/pm, tbld_sq + tbld_fe1, tbld_o2_fe1_dir + tbld_sq_m0/m2 + tbld_beta448 (excluding ovf_scan macros)
        route_src = (rt_txt[rt_txt.index('.globl tbld\n'):rt_txt.index('.globl tinit\n')]
                     + "\n" + rt_txt[rt_txt.index('// 6-insn/fast-row'):rt_txt.index('.globl ovf_scan0\n')]
                     + "\n" + rt_txt[rt_txt.index('// Global 16x-unrolled'):])
        route = a64.a64_load(route_src)
    p, mask = cert.p, (1 << 64) - 1
    M128 = (1 << 128) - 1
    M192 = (1 << 192) - 1
    M256 = (1 << 256) - 1
    M448 = (1 << 448) - 1
    STACK_LO, SP = 0x800000, 0x810000
    AB, DST, SENT = 0x814000, 0x700000, 0x51515151
    rng = random.Random(20261204)
    max_stack = dict(tbld=0, tbld_p1_dir_pp=0, tbld_p1_dir_pm=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq_dir=0, tbld_sq2_dir=0, tbld_sq_m0=0, tbld_sq_m2=0, tbld_beta448=0, fe_mul_f=0)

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
        'tbld': [], 'tbld_p1_dir': [], 'tbld_fe1': [], 'tbld_o2_fe1_dir': [], 'tbld_sq_dir': [], 'tbld_sq2_dir': [], 'tbld_sq_m0': [], 'tbld_sq_m2': [], 'tbld_beta448': [],
    }
    controls = {}

    # 1. Exact tbld check (v=2, forward + reversed stride, exact 4 + 11*v + 20*v*n) + K6_32/K6_8 Dirichlet cert checks
    assert cert.TBLD_16_FIX == 4 + 11 * 16 and cert.TBLD_16_ROW == 20 * 16
    assert cert.TBLD_FWD_FIX == 20 * 160 and cert.TBLD_FWD_ROW == 20 * cert.TBLDP1_DIR45_ROW
    assert cert.TBLD_4_FIX == 5 * 160 and cert.TBLD_4_ROW == 5 * cert.TBLDP1_DIR47_ROW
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
        (2048, 12345, 1 << 255, p // 260, p // 260, 256, 256, (1, 1, p // 260, p // 260)),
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
        ub = cert.TBLDP1_DIR_FIX + (Fr(20481, 2048) + Fr(720, K_in)) * n_rows + 1050 * s_u
        assert cnt <= ub, (cnt, float(ub), s_u, n_rows)
        result['tbld_p1_dir'].append([n_rows, s_u, sgn_u, 'pm' if is_pm_u else 'pp', cnt])
    assert noncanon_seen and len(seen_p1_modes) == 4

    # 3. 4096x-unrolled (32x128) 2-limb 2D-Dirichlet tbld_fe1 check (exact 6193/1024 insns/fast-row, intra-block drift < 127/2710 ULP!)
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

    def _find_dir_fe1_2d(s0_, s1_, K_):
        boxes_ = {}
        for j_ in range(K_ * K_ + 1):
            f0_ = (j_ * s0_) & mask; f1_ = (j_ * s1_) & mask
            key_ = ((f0_ * K_) >> 64, (f1_ * K_) >> 64)
            if key_ in boxes_:
                s_ = j_ - boxes_[key_]
                e0_ = (s_ * s0_) & M192; e1_ = (s_ * s1_) & M192
                _, d0_ = _split_2l(e0_); _, d1_ = _split_2l(e1_)
                assert abs(d0_) * K_ < (1 << 64) and abs(d1_) * K_ < (1 << 64)
                return s_, 1, e0_, e1_
            boxes_[key_] = j_
        raise AssertionError('2D FE1 pigeonhole failed')

    def _run_fe1_dir(mem_, dst_, n_rows_, t0_, t1_, s0_, s1_, K_=64, force_=None, o2_0_=0):
        if force_ is not None:
            s_, sgn_, sa_eff_, sb_eff_ = force_
        elif n_rows_ < 128:
            s_, sgn_, sa_eff_, sb_eff_ = 1, 1, s0_ & M192, s1_ & M192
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

    for n_rows, rev, force_fe1 in ((256, False, (1, 1, None, None)), (300, False, None), (260, True, None), (4095, False, (1, 1, None, None))):
        mem = Trace()
        a0, a1 = rng.randrange(p), rng.randrange(p)
        d0, d1 = rng.randrange(p), rng.randrange(p)
        o2_c = rng.randrange(p)
        t0, t1 = to_torus192(a0), to_torus192(a1)
        s0, s1 = to_torus192(d0), to_torus192(d1)
        if rev: s0, s1 = (-s0) & M192, (-s1) & M192
        f_arg = None
        if force_fe1 is not None:
            # Force exact small fractional part to verify 128-row fast path directly
            s0 = (s0 & ~mask) | ((1 << 64) // 5000); s1 = (s1 & ~mask) | ((1 << 64) - (1 << 64) // 5000)
            f_arg = (1, 1, s0, s1)
        cnt, s_f1, sgn_f1 = _run_fe1_dir(mem, DST, n_rows, t0, t1, s0, s1, K_=4096 if force_fe1 else 32, force_=f_arg, o2_0_=o2_c)
        ub = cert.TBLDFE1_FIX + Fr(6193, 1024) * n_rows + 1170 * s_f1
        assert cnt <= ub, (cnt, float(ub), s_f1, n_rows)
        c0, c1 = t0, t1
        k_lim_ = 4096 if force_fe1 else 32
        for r_ in range(n_rows):
            assert get(mem, DST + 256 * r_) == o2_c
            got0 = (mem[DST + 256 * r_ + 32] & mask) | ((mem[DST + 256 * r_ + 40] & mask) << 64)
            got1 = (mem[DST + 256 * r_ + 48] & mask) | ((mem[DST + 256 * r_ + 56] & mask) << 64)
            # Check within exact 128/K ULP of exact 192-bit progression:
            for g_, c_ in ((got0, c0), (got1, c1)):
                diff_ = ((g_ << 64) - c_) & M192
                if diff_ >= (1 << 191): diff_ -= (1 << 192)
                assert abs(diff_) * k_lim_ <= (k_lim_ + 128) * (1 << 64), (r_, diff_ / (1 << 64))
            c0 = (c0 + s0) & M192; c1 = (c1 + s1) & M192
        result['tbld_fe1'].append([n_rows, rev, s_f1, cnt])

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
        (2048, (p + 263) // 264, (1, 1, (p + 263) // 264), 12345),
        (300, rng.randrange(p), None, None),
        (400, rng.randrange(p), None, None),
    ):
        mem = Trace()
        o2_0 = rng.randrange(p) if o2_0_ov is None else o2_0_ov
        t0, t1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        s0, s1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        if force_o2 is not None:
            s0 = (s0 & ~mask) | ((1 << 64) // 300); s1 = (s1 & ~mask) | ((1 << 64) - (1 << 64) // 300)
        Ko2_t, Kab_t = (256 if n_rows == 2048 else (1024 if o2_d <= 1 else 40), 256) if force_o2 else (16, 16)
        cnt, s_o2, sgn_o2 = _run_o2_fe1_dir(mem, DST, n_rows, o2_0, o2_d, t0, t1, s0, s1, Ko2_=Ko2_t, Kab_=Kab_t, force_=force_o2)
        seen_o2_sgn.add(sgn_o2)
        ub = cert.TBLDO2FE1_FIX + (Fr(10433, 1024) + Fr(260, Ko2_t)) * n_rows + 500 * s_o2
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
    # Explicit non-final wrap & tail excess assertions for exact-run-length UDIV tbld_o2_fe1_dir (<= 240/wrap, <= 260/coset)
    # and tbld_p1_dir_pp/pm (<= 96/wrap fast-fast, <= 160/wrap mixed, <= 160/coset) + _safe_steps_256 bit-boundary checks:
    _o2d_nf = p // 1024
    _c_o2_nw, _, _ = _run_o2_fe1_dir(Trace(), DST, 512, 10, _o2d_nf, 0, 0, 0, 0, Ko2_=1024, Kab_=256, force_=(1, 1, _o2d_nf))
    assert _c_o2_nw <= cert.TBLDO2FE1_FIX + Fr(10433, 1024) * 512
    for _ph in (0, 15, 31, 47, 63):
        _Lw = 513 + _ph
        _cw, _, _ = _run_o2_fe1_dir(Trace(), DST, _Lw, (M256 - (64 + _ph) * _o2d_nf - 1) % p, _o2d_nf, 0, 0, 0, 0, Ko2_=1024, Kab_=256, force_=(1, 1, _o2d_nf))
        assert _cw - 60 - Fr(10433, 1024) * _Lw <= 128, (_ph, _cw)
    _c_o2_t2047, _, _ = _run_o2_fe1_dir(Trace(), DST, 2047, 10, _o2d_nf, 0, 0, 0, 0, Ko2_=1024, Kab_=256, force_=(1, 1, _o2d_nf))
    assert _c_o2_t2047 <= cert.TBLDO2FE1_FIX + Fr(10433, 1024) * 2047 + 500
    for _sgn_t in (1, -1):
        _d_nf = p // 1024; _dt_nf = _sgn_t * _d_nf
        _t_safe = (p // 2) if _sgn_t < 0 else 10
        _t_wrap = (79 * _d_nf) if _sgn_t < 0 else (M256 - 79 * _d_nf)
        _cf, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_safe, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _cs, *_ = _run_p1_dir(Trace(), DST, 512, M256 - 79 * _d_nf, _t_safe, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _ct, *_ = _run_p1_dir(Trace(), DST, 512, 10, _t_wrap, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        _cb, *_ = _run_p1_dir(Trace(), DST, 512, M256 - 79 * _d_nf, _t_wrap, _d_nf, _dt_nf % p, 64, K_=1024, force_=(1, 1, _d_nf, _dt_nf))
        assert max(_cs - _cf, _ct - _cf) <= 360 and _cb - _cf <= 720, (_sgn_t, _cf, _cs, _ct, _cb)
        _cm0, *_ = _run_p1_dir(Trace(), DST, 4095, 10, _t_safe, (1 << 190) + 17, _dt_nf % p, 64, K_=1024, force_=(1, 1, (1 << 190) + 17, _dt_nf))
        _cm1, *_ = _run_p1_dir(Trace(), DST, 4095, M256 - 2000 * ((1 << 190) + 17) - 1, _t_wrap, (1 << 190) + 17, _dt_nf % p, 64, K_=1024, force_=(1, 1, (1 << 190) + 17, _dt_nf))
        assert _cm1 - _cm0 <= 720 and _cm0 <= cert.TBLDP1_DIR_FIX + Fr(20481, 2048) * 4095 + 1050, (_sgn_t, _cm0, _cm1)

    # 5. 1D-Dirichlet-stride quadratic tbld_sq_dir (SQ_0/1, negative step2, 96-B desc, x4=w6, x5=w7),
    #    tbld_sq2_dir (SQ_2, positive step2, 128-B desc, x4=w4=0), and linear 16x-unrolled tbld_sq_m0 / tbld_sq_m2 checks:
    def _run_sq_dir(mem_, dst_, v0_, d0_, s2_, L_, stride_, w6_=0, w7_=0, fn_='tbld_sq_dir'):
        if fn_ == 'tbld_sq_dir':
            for idx_, val_ in enumerate((v0_, d0_, s2_)): put(mem_, AB + 32 * idx_, val_)
            return run(route, fn_, mem_, dict(x0=dst_, x1=AB, x2=L_, x3=stride_ & mask, x4=w6_, x5=w7_))
        for idx_, val_ in enumerate((v0_, d0_, s2_, 8192 * s2_)): put(mem_, AB + 32 * idx_, val_)
        return run(route, fn_, mem_, dict(x0=dst_, x1=AB, x2=L_, x3=stride_ & mask, x4=w6_))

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

    def _run_sq_chunk(mem_, dst_, v0_, d0_, stp2_, L_chunk_, w6_, w7_, K_dir_, fn_='tbld_sq_dir'):
        # 1D Dirichlet on d0_ + vertex-split monotone runs:
        #   tbld_sq_dir  (SQ_0/1): negative step2 (-abs_s2), each run has d_t >= 0 decreasing by abs_s2 >= 0!
        #   tbld_sq2_dir (SQ_2):   positive step2 (+pos_s2), each run has d_t >= 0 increasing by pos_s2 >= 0!
        s_, _ = _find_dir_1d(d0_, K_dir_)
        neg_s2_ = (fn_ == 'tbld_sq_dir')
        s2_mod_ = (s_ * s_ * stp2_) % p
        mag_s2_ = (p - s2_mod_) % p if neg_s2_ else s2_mod_
        tot_ = 0
        for c_ in range(min(s_, L_chunk_)):
            L_c_ = (L_chunk_ - 1 - c_) // s_ + 1
            vc0_ = (v0_ + c_ * d0_ + (c_ * (c_ - 1) // 2) * stp2_) % p
            df0_ = (s_ * d0_ + (c_ * s_ + s_ * (s_ - 1) // 2) * stp2_) % p
            if df0_ > p // 2: df0_ -= p
            if neg_s2_:
                # Forward differences d_j = df0_ - j * mag_s2_ are decreasing; split at vertex j_v where d_j crosses 0:
                if df0_ <= 0:
                    vj_ = (vc0_ + (L_c_ - 1) * df0_ - ((L_c_ - 1) * (L_c_ - 2) // 2) * mag_s2_) % p
                    db_ = -(df0_ - (L_c_ - 2) * mag_s2_) if L_c_ > 1 else 0
                    assert db_ >= 0
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + (L_c_ - 1) * s_), vj_, db_, mag_s2_, L_c_, -64 * s_, w6_, w7_, fn_)
                else:
                    j_v_ = min(L_c_ - 1, df0_ // mag_s2_)
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * c_, vc0_, df0_, mag_s2_, j_v_ + 1, 64 * s_, w6_, w7_, fn_)
                    if j_v_ + 1 < L_c_:
                        L_b_ = L_c_ - (j_v_ + 1)
                        vj_ = (vc0_ + (L_c_ - 1) * df0_ - ((L_c_ - 1) * (L_c_ - 2) // 2) * mag_s2_) % p
                        db_ = -(df0_ - (L_c_ - 2) * mag_s2_) if L_b_ > 1 else 0
                        assert db_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + (L_c_ - 1) * s_), vj_, db_, mag_s2_, L_b_, -64 * s_, w6_, w7_, fn_)
            else:
                if df0_ >= 0:
                    tot_ += _run_sq_dir(mem_, dst_ + 64 * c_, vc0_, df0_, mag_s2_, L_c_, 64 * s_, w6_, w7_, fn_)
                else:
                    j_v_ = min(L_c_ - 1, (-df0_ + mag_s2_ - 1) // mag_s2_)
                    if j_v_ > 0:
                        vj_ = (vc0_ + j_v_ * df0_ + (j_v_ * (j_v_ - 1) // 2) * mag_s2_) % p
                        db_ = -(df0_ + (j_v_ - 1) * mag_s2_)
                        assert db_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j_v_ * s_), vj_, db_, mag_s2_, j_v_ + 1, -64 * s_, w6_, w7_, fn_)
                    if j_v_ + 1 < L_c_:
                        j1_ = j_v_ + 1
                        vj1_ = (vc0_ + j1_ * df0_ + (j1_ * (j1_ - 1) // 2) * mag_s2_) % p
                        df1_ = df0_ + j1_ * mag_s2_
                        assert df1_ >= 0
                        tot_ += _run_sq_dir(mem_, dst_ + 64 * (c_ + j1_ * s_), vj1_, df1_, mag_s2_, L_c_ - j1_, 64 * s_, w6_, w7_, fn_)
        return tot_, s_

    sq_noncanon_seen = False
    for name_, fn_, v0_, d0_, s2_, L_, w6_, w7_ in (
        ('sq0_hiD_wrap', 'tbld_sq_dir', (p - 150 * (1 << 240)) % p, 1 << 240, 1 << 156, 300, cert.SQ_AP_T1_LO, cert.SQ_AP_T2_LO),
        ('sq0_loD_fb', 'tbld_sq_dir', (p - 150 * (1 << 180)) % p, 1 << 180, 1 << 156, 300, 0, 0),
        ('sq0_noncanon', 'tbld_sq_dir', p - 10, 500, 10, 16, cert.SQ_AP_T1_LO, cert.SQ_AP_T2_LO),
        ('sq2_hiD_wrap', 'tbld_sq2_dir', (p - 150 * (1 << 240)) % p, (1 << 240) + 123, 1 << 106, 300, 0, 0),
        ('sq2_dcarry', 'tbld_sq2_dir', (p - 150 * (1 << 240)) % p, (1 << 240) + (1 << 128) - 5 * (1 << 106), 1 << 106, 300, 0, 0),
        ('sq2_loD_fb', 'tbld_sq2_dir', (p - 150 * (16 * 8192 * (1 << 106))) % p, 16 * 8192 * (1 << 106), 1 << 106, 300, 0, 0),
    ):
        mem = Trace()
        cnt = _run_sq_dir(mem, DST, v0_, d0_, s2_, L_, 64, w6_, w7_, fn_)
        v, d = v0_, d0_
        for r_ in range(L_):
            got_v = get(mem, DST + 64 * r_)
            assert 0 <= got_v < (1 << 256) and got_v % p == v and mem.get(DST + 64 * r_ + 32) == 0 and mem.get(DST + 64 * r_ + 40) == 0
            if fn_ == 'tbld_sq2_dir':
                assert mem.get(DST + 64 * r_ + 48) == (34 << 40) + 0x7010000 + 384 and mem.get(DST + 64 * r_ + 56) == (34 << 40) + 0x7010000 + 3712
            else:
                assert mem.get(DST + 64 * r_ + 48) == w6_ and mem.get(DST + 64 * r_ + 56) == w7_
            if got_v >= p: sq_noncanon_seen = True
            v = (v + d) % p
            d = (d - s2_) % p if fn_ == 'tbld_sq_dir' else (d + s2_) % p
        if (fn_ == 'tbld_sq_dir' and d0_ >= 16 * 8192 * s2_) or (fn_ == 'tbld_sq2_dir' and d0_ >= 16 * 8192 * s2_):
            c_nw = _run_sq_dir(Trace(), DST, 100, d0_, s2_, L_, 64, w6_, w7_, fn_)
            assert cnt - c_nw <= (380 if fn_ == 'tbld_sq2_dir' else 360), (name_, cnt - c_nw)
        result[fn_].append([name_, L_, cnt])
    assert sq_noncanon_seen
    # Verify full vertex-split 1D Dirichlet chunk driver on real middle-m SQ_0/1/2 quadratic progressions:
    sq_k0 = (pow(2, -116, p) - (1 << 25)) % p
    sq_k1 = ((1 << 166) - (1 << 25)) % p
    sq_k2 = 1 << 25
    for kind_, fn_, k_, w6_, w7_, sh_ in (
        ('SQ_0', 'tbld_sq_dir', sq_k0, cert.SQ_AP_T1_LO, cert.SQ_AP_T2_LO, 65),
        ('SQ_1', 'tbld_sq_dir', sq_k1, 0, 0, 65),
        ('SQ_2', 'tbld_sq2_dir', sq_k2, 0, 0, 0),
    ):
        stp2_c = (2 * k_ * pow(2, 2 * sh_, p)) % p
        x0_c = ((12345 << sh_) | 0x987654321) if sh_ else ((12345 << 50) | 7)
        v0_c = (k_ * x0_c * x0_c) % p
        d0_c = (k_ * (2 * x0_c * (1 << sh_) + (1 << (2 * sh_)))) % p
        mem_c = Trace()
        cnt_c, s_c = _run_sq_chunk(mem_c, DST, v0_c, d0_c, stp2_c, 64, w6_, w7_, 16, fn_)
        for r_ in range(64):
            xr_ = (((12345 + r_) << sh_) | 0x987654321) if sh_ else (x0_c + r_)
            assert get(mem_c, DST + 64 * r_) % p == (k_ * xr_ * xr_) % p and mem_c.get(DST + 64 * r_ + 32) == 0 and mem_c.get(DST + 64 * r_ + 40) == 0
            if fn_ == 'tbld_sq2_dir':
                assert mem_c.get(DST + 64 * r_ + 48) == (34 << 40) + 0x7010000 + 384 and mem_c.get(DST + 64 * r_ + 56) == (34 << 40) + 0x7010000 + 3712
            else:
                assert mem_c.get(DST + 64 * r_ + 48) == w6_ and mem_c.get(DST + 64 * r_ + 56) == w7_
        result[fn_].append([kind_ + '_dir_chunk', s_c, cnt_c])
    # Verify 16x-unrolled linear tbld_sq_m0 (SQ_M0 step=m, SQ_M1 step=m<<8) & tbld_sq_m2 (SQ_M2 step=m<<38, with H-carry):
    for nm_, init_v_, stp_v_, n_r_ in (
        ('sq_m0_wrap64', ((1 << 64) - 5 * ((1 << 26) - 1)), (1 << 26) - 1, 32),
        ('sq_m1_sh8', ((1 << 64) - 3 * (((1 << 26) - 1) << 8)) + (7 << 64), ((1 << 26) - 1) << 8, 32),
    ):
        mm0 = Trace()
        cnt_m0 = run(route, 'tbld_sq_m0', mm0, dict(x0=DST, x1=n_r_, x2=init_v_ & mask, x3=(init_v_ >> 64) & mask, x4=stp_v_))
        assert cnt_m0 == 4 + Fr(25, 8) * n_r_ and cnt_m0 <= cert.TBLDSQM0_FIX + cert.TBLDSQM0_ROW * n_r_
        for r_ in range(n_r_):
            want_ = init_v_ + r_ * stp_v_
            assert mm0.read_strict(DST + 16 * r_) == (want_ & mask) and mm0.read_strict(DST + 16 * r_ + 8) == ((want_ >> 64) & mask)
        result['tbld_sq_m0'].append([nm_, n_r_, cnt_m0])
    m_v2 = (1 << 26) - 1; p2_0 = (1 << 90) // m_v2 - 5
    mm2 = Trace(); prod0 = (m_v2 * p2_0) << 166
    mm2[AB], mm2[AB + 8], mm2[AB + 16] = (prod0 >> 256) * cert.C0, (prod0 >> 128) & mask, (prod0 >> 192) & mask
    cnt_m2 = run(route, 'tbld_sq_m2', mm2, dict(x0=DST, x1=32, x2=AB, x3=m_v2 << 38))
    assert cnt_m2 == 14 + Fr(49, 8) * 32 and cnt_m2 <= cert.TBLDSQM2_FIX + cert.TBLDSQM2_ROW * 32
    h_wraps = 0
    for r_ in range(32):
        pr_ = (m_v2 * (p2_0 + r_)) << 166
        if r_ > 0 and (pr_ >> 256) > (((m_v2 * (p2_0 + r_ - 1)) << 166) >> 256): h_wraps += 1
        assert (mm2.read_strict(DST + 64 * r_), mm2.read_strict(DST + 64 * r_ + 8), mm2.read_strict(DST + 64 * r_ + 16), mm2.read_strict(DST + 64 * r_ + 24)) == (cert.SQ_AP_T0_LO + 192, (pr_ >> 256) * cert.C0, (pr_ >> 128) & mask, (pr_ >> 192) & mask)
        assert all(mm2.read_strict(DST + 64 * r_ + 8 * k_) == 0 for k_ in range(4, 8))
    assert h_wraps > 0
    result['tbld_sq_m2'].append(['sq_m2_hcarry', 32, h_wraps, cnt_m2])

    # 5b. 16x-unrolled 448-bit torus tbld_beta448 check (exact 15 + (73/8)*n, 16 B stack, BETA_0/1/2 windows; BETA_0[7]=BETA_AP_T1_LO!)
    def to_torus448(v):
        return (((v % p) << 449) + p) // (2 * p) & M448
    for win_i, (lo_b, b_bits, sh_b) in enumerate((
        (cert.BETA_AP_T0_LO, 40, 0),
        (cert.BETA_AP_T1_LO, 39, 86),
        (cert.BETA_AP_T2_LO, 39, 171),
    )):
        hi_b = lo_b + cert.BETA_AP_BYTES
        step_v = to_torus448((cert.BETA_P * (1 << sh_b)) % p)
        w7_b = cert.BETA_AP_T1_LO if win_i == 0 else 0
        for bank_id in (0, (1 << b_bits) - 1):
            for r0, n_r in ((0, 16), ((1 << 46) - 32, 32)):
                mem = Trace(lo_b, hi_b)
                dst = lo_b + (r0 << 6)
                init_v = (to_torus448((cert.BETA_P * (bank_id << (sh_b + 46))) % p) - (3 * (1 << 45) if win_i == 0 else 0) + r0 * step_v) & M448
                put(mem, AB, init_v, 7); put(mem, AB + 64, step_v, 7)
                cnt = run(route, 'tbld_beta448', mem, dict(x0=dst, x1=n_r, x2=AB, x3=AB + 64, x4=w7_b))
                assert cnt == cert.TBLDBETA_FIX + n_r * cert.TBLDBETA_ROW == 15 + Fr(73, 8) * n_r
                cur_v = init_v
                for rr_ in range(n_r):
                    for wi_ in range(7):
                        assert mem.read_strict(dst + 64 * rr_ + 8 * wi_) == ((cur_v >> (64 * wi_)) & mask)
                    assert mem.read_strict(dst + 64 * rr_ + 56) == w7_b
                    cur_v = (cur_v + step_v) & M448
                result['tbld_beta448'].append([win_i, bank_id, r0, n_r, cnt])

    # 6. Full 312-FAM bank-bounds round-trip (when called from experiment.py with pool + bank_rows)
    if bank_rows is not None:
        xs, ys, BETA = pool['xs'], pool['ys'], pool['BETA']
        BETA2 = (BETA * BETA) % p
        Ay = [y * y % p for y in ys]
        def _pm(a_, b_):
            r_ = [0] * (len(a_) + len(b_) - 1)
            for i_, x_ in enumerate(a_):
                for j_, y_ in enumerate(b_): r_[i_ + j_] = (r_[i_ + j_] + x_ * y_) % p
            return r_
        def _pr(rts_):
            pol_ = [1]
            for rt_ in rts_: pol_ = _pm(pol_, [(-rt_) % p, 1])
            return pol_
        _Ps = [_pr([Ay[2 * q], Ay[2 * q + 1]]) for q in range(30)]
        _Qs = [_pm(_pm(_Ps[3 * h], _Ps[3 * h + 1]), _Ps[3 * h + 2]) for h in range(10)]
        POLY40 = [_Qs[1], _Qs[0], _Qs[3], _Qs[2], _Qs[5], _Qs[4], _Qs[7], _Qs[6], _Qs[9], _Qs[8]]
        for _g in range(5):
            _b = 6 * _g
            POLY40 += [_pm(_Ps[_b + 1], _Ps[_b + 2]), _pm(_Ps[_b], _Ps[_b + 2]), _pm(_Ps[_b], _Ps[_b + 1]),
                       _pm(_Ps[_b + 3], _Ps[_b + 4]), _pm(_Ps[_b + 4], _Ps[_b + 5]), _pm(_Ps[_b + 3], _Ps[_b + 5])]
        K6_32_SPEC = ((57,1,0,0,0,0),(57,1,102,2,2,0),(57,2,2,0,0,0),(57,2,104,0,0,0),(57,2,206,3,52,0),(57,3,52,0,0,0),(57,3,154,0,0,0))
        K6_8_SPEC = ((56,4,0,0,0,0),(56,4,103,0,0,0),(55,5,0,4,50,206),(55,5,52,0,0,0),(55,5,154,0,0,0))
        def sub_base(fam):
            if fam < 300: return cert.Z_AP_LO + (fam << 47)
            return cert.FAM_BASE_64P[fam] << 56
        def bank_bounds(fam):
            lo = sub_base(fam)
            sz = cert.Z_128T_BYTES if fam in cert.Z_128T_FAMS else (cert.Z_64T_BYTES if fam in cert.Z_64T_FAMS else cert.SUB_AP_64P)
            return lo, lo + sz
        def banks(bits): return sorted({0, 1, (1 << bits) - 1, 0x1F35A9 % (1 << bits)})
        bank_out = dict(rows=0, builds=0, tbld=0, tbld_p1_dir=0, tbld_fe1=0, tbld_o2_fe1_dir=0, tbld_sq_dir=0, tbld_sq2_dir=0, tbld_sq_m0=0, tbld_sq_m2=0)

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

        # 6a. 5-bank Z_0/Z_1, Z2_0/Z2_1, ZZ2_W2 for representative X indices (0, 1, 29, 59) across boundary banks!
        for jj in (0, 1, 29, 59):
            a, yX = xs[jj], ys[jj]; A = (yX * yX) % p; a2 = (a * a) % p; a3 = (a2 * a) % p; a4 = (a2 * a2) % p
            cZ  = ((3*a3 + 2*A) % p, (3*a2) % p, (2*yX) % p, (4*a*yX) % p, (3*a4 + 4*a*A) % p)
            c6_z2 = (6 * pow(2, 116, p)) % p
            cZ2 = ((c6_z2*a3*A) % p, (c6_z2*a2*A) % p, (c6_z2*a3*yX) % p, (c6_z2*a4*yX) % p, (c6_z2*a2*yX) % p, (c6_z2*a4*A) % p, a)
            for is_z2 in (False, True):
                # Asymmetric 5-bank: Z_0/Z_1 (R=39, 128 TiB) and Z2_0/Z2_1 (R=38, 64 TiB):
                for w_k in (0, 1):
                    fam = (120 if is_z2 else 0) + 2 * jj + w_k
                    lo_b, hi_b = bank_bounds(fam)
                    r_bits = 38 if is_z2 else 39
                    n_s = 15
                    for b in (0, (1 << 64) - 1):
                        for r0 in (0, (1 << r_bits) - n_s):
                            mem = Trace(lo_b, hi_b)
                            dst = sub_base(fam) + (r0 << 8)
                            if not is_z2:
                                if w_k == 0:
                                    dval = r0 | (b << 192); stp = 1
                                else:
                                    dval = ((b & ((1 << 25) - 1)) << 39) | (r0 << 64) | (((b >> 25) & ((1 << 25) - 1)) << 103) | (((b >> 50) & ((1 << 14) - 1)) << 166)
                                    stp = 1 << 64
                            else:
                                if w_k == 0:
                                    dval = (r0 << 64) | (b << 192); stp = 1 << 64
                                else:
                                    dval = b | (r0 << 128); stp = 1 << 128
                            cs = cZ2 if is_z2 else cZ
                            _run_p1_dir(mem, dst, n_s, cs[0]*dval%p, cs[1]*dval%p, cs[0]*stp%p, cs[1]*stp%p, 256, K_=64)
                            _run_p1_dir(mem, dst + 64, n_s, cs[2]*dval%p, cs[3]*dval%p, cs[2]*stp%p, cs[3]*stp%p, 256, K_=64)
                            bank_out['tbld_p1_dir'] += 2
                            if not is_z2:
                                e1_0 = (cs[4] * dval) % p; e1_d = (cs[4] * stp) % p
                                t0_ = (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192
                                t1_ = (to_torus192((-e1_0) % p) + (1 << 63)) & M192
                                s0_ = to_torus192((-BETA2 * e1_d) % p); s1_ = to_torus192((-e1_d) % p)
                                _run_fe1_dir(mem, dst + 128, n_s, t0_, t1_, s0_, s1_, K_=32)
                                bank_out['tbld_fe1'] += 1
                            else:
                                e1_0 = (cs[5] * dval + (cs[6] if w_k == 0 else 0)) % p; e1_d = (cs[5] * stp) % p
                                o2_0 = (cs[4] * dval) % p; o2_d = (cs[4] * stp) % p
                                t0_ = (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192
                                t1_ = (to_torus192((-e1_0) % p) + (1 << 63)) & M192
                                s0_ = to_torus192((-BETA2 * e1_d) % p); s1_ = to_torus192((-e1_d) % p)
                                _run_o2_fe1_dir(mem, dst + 128, n_s, o2_0, o2_d, t0_, t1_, s0_, s1_, Ko2_=4, Kab_=64)
                                bank_out['tbld_o2_fe1_dir'] += 1
                            for r_ in range(n_s):
                                ra = dst + 256 * r_
                                idx_l = (b << r_bits) + r0 + r_
                                want = bank_rows('Z2' if is_z2 else 'Z', w_k, jj, idx_l, 8, 0)
                                for off in (0, 32, 64, 96) + ((128,) if is_z2 else ()):
                                    g_ = sum(mem.read_strict(ra + off + 8 * i) << (64 * i) for i in range(4))
                                    w_ = sum(want[off + 8 * i] << (64 * i) for i in range(4))
                                    assert g_ % p == w_, (is_z2, w_k, jj, r_, off)
                                d_row = (dval + r_ * stp) % p
                                e1_row = (cs[5] * d_row + (cs[6] if w_k == 0 else 0)) % p if is_z2 else (cs[4] * d_row) % p
                                for off, ch_v in ((160, (-BETA2 * e1_row) % p), (176, (-e1_row) % p)):
                                    g_ = mem.read_strict(ra + off) | (mem.read_strict(ra + off + 8) << 64)
                                    rem_ = ((ch_v << 128) - g_ * p) % (p << 128)
                                    if 2 * rem_ > (p << 128): rem_ -= (p << 128)
                                    if is_z2:
                                        assert abs(rem_) * 64 <= (32 + 32) * p, (is_z2, w_k, jj, r_, off, rem_ / p)
                                    else:
                                        assert abs(rem_) * (1 << 25) <= ((1 << 24) + 1) * p, (is_z2, w_k, jj, r_, off, rem_ / p)
                            bank_out['rows'] += n_s; bank_out['builds'] += 1
            # Joint ZZ2_W2 (FAM 240 + jj, R=38, 64 TiB): Z 50b (38b row + 12b latch) + Z2 52b (26b + 26b in latch)!
            fam2 = 240 + jj; lo2, hi2 = bank_bounds(fam2)
            n_zz2 = 15
            for b in (0, (1 << 64) - 1):
                for r0 in (0, (1 << 38) - n_zz2):
                    mem = Trace(lo2, hi2); dst = sub_base(fam2) + (r0 << 8)
                    dz_0 = (r0 << 128) | ((b & ((1 << 12) - 1)) << 180); stp_z = 1 << 128
                    dz2_c = (((b >> 12) & ((1 << 26) - 1)) << 102) | (((b >> 38) & ((1 << 26) - 1)) << 166)
                    _run_p1_dir(mem, dst, n_zz2, (cZ[0]*dz_0 + cZ2[0]*dz2_c)%p, (cZ[1]*dz_0 + cZ2[1]*dz2_c)%p, cZ[0]*stp_z%p, cZ[1]*stp_z%p, 256)
                    _run_p1_dir(mem, dst + 64, n_zz2, (cZ[2]*dz_0 + cZ2[2]*dz2_c)%p, (cZ[3]*dz_0 + cZ2[3]*dz2_c)%p, cZ[2]*stp_z%p, cZ[3]*stp_z%p, 256)
                    bank_out['tbld_p1_dir'] += 2
                    e1_0 = (cZ[4]*dz_0 + cZ2[5]*dz2_c) % p; e1_d = (cZ[4]*stp_z) % p
                    o2_0 = (cZ2[4]*dz2_c) % p; o2_d = 0
                    t0_ = (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192
                    t1_ = (to_torus192((-e1_0) % p) + (1 << 63)) & M192
                    s0_ = to_torus192((-BETA2 * e1_d) % p); s1_ = to_torus192((-e1_d) % p)
                    _run_fe1_dir(mem, dst + 128, n_zz2, t0_, t1_, s0_, s1_, K_=32, o2_0_=o2_0)
                    bank_out['tbld_fe1'] += 1
                    for r_ in range(n_zz2):
                        ra = dst + 256 * r_
                        want = bank_rows('ZZ2', 2, jj, (b << 38) | (r0 + r_), 8, 0)
                        for off in (0, 32, 64, 96, 128):
                            g_ = sum(mem.read_strict(ra + off + 8 * i) << (64 * i) for i in range(4))
                            w_ = sum(want[off + 8 * i] << (64 * i) for i in range(4))
                            assert g_ % p == w_, ('ZZ2', jj, r_, off)
                        e1_row = (cZ[4]*(dz_0 + r_*stp_z) + cZ2[5]*dz2_c) % p
                        for off, ch_v in ((160, (-BETA2 * e1_row) % p), (176, (-e1_row) % p)):
                            g_ = mem.read_strict(ra + off) | (mem.read_strict(ra + off + 8) << 64)
                            rem_ = ((ch_v << 128) - g_ * p) % (p << 128)
                            if 2 * rem_ > (p << 128): rem_ -= (p << 128)
                            assert abs(rem_) * 64 <= (32 + 32) * p
                    bank_out['rows'] += n_zz2; bank_out['builds'] += 1

        # 6b. 12-FAM joint-packed K6: 7-bank K6_32 (FAM 300..306, R=45, 2048-B via 20x tbld_p1_dir)
        #     and 5-bank K6_8 (FAM 307..311, R=47, 512-B via 5x tbld_p1_dir):
        for k, fam in enumerate(range(300, 307)):
            lb_, rdeg, rsh, pdeg, pbits, psh = K6_32_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in banks(lb_):
                d_prev = (b & ((1 << pbits) - 1)) if pbits else 0
                for r0 in (0, (1 << 45) - n):
                    mem = Trace(lo_b, hi_b); d_row0 = ((b >> pbits) << 45) + r0; dst = sub_base(fam) + (r0 << 11)
                    for pair in range(20):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY40[v0][rdeg], POLY40[v1][rdeg]
                        c0_ = (POLY40[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
                        c1_ = (POLY40[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
                        s0 = (c0_ + al0 * (d_row0 << rsh)) % p; t0 = (c1_ + al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        _run_p1_dir(mem, dst + 64 * pair, n, s0, t0, ds, dt, 2048)
                    for r_ in range(n):
                        want = bank_rows('K6_32', k, None, (b << 45) | (r0 + r_), 11, 0)
                        for ci_ in range(40):
                            a_ = dst + 2048 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K6_32', k, r_, ci_)
                    bank_out['tbld_p1_dir'] += 20; bank_out['rows'] += n; bank_out['builds'] += 1
        for k, fam in enumerate(range(307, 312)):
            lb_, rdeg, rsh, pdeg, pbits, psh = K6_8_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in banks(lb_):
                d_prev = (b & ((1 << pbits) - 1)) if pbits else 0
                for r0 in (0, (1 << 47) - n):
                    mem = Trace(lo_b, hi_b); d_row0 = ((b >> pbits) << 47) + r0; dst = sub_base(fam) + (r0 << 9)
                    for pair in range(5):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY40[v0][rdeg], POLY40[v1][rdeg]
                        c0_ = (POLY40[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
                        c1_ = (POLY40[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
                        s0 = (c0_ + al0 * (d_row0 << rsh)) % p; t0 = (c1_ + al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        _run_p1_dir(mem, dst + 64 * pair, n, s0, t0, ds, dt, 512)
                    for r_ in range(n):
                        want = bank_rows('K6_8', k, None, (b << 47) | (r0 + r_), 9, 0)
                        for ci_ in range(10):
                            a_ = dst + 512 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K6_8', k, r_, ci_)
                    bank_out['tbld_p1_dir'] += 5; bank_out['rows'] += n; bank_out['builds'] += 1

        # 6c. Global 6-table middle-m SQ_TBL (64-PiB SQ_0/1/2/M0/M2 + 128-TiB SQ_M1; pure passive-wire 117-bit SQ_2!)
        sq0_lo, sq0_hi = cert.SQ_AP_T0_LO, cert.SQ_AP_T0_LO + cert.SQ_AP_T0_BYTES
        sq1_lo, sq1_hi = cert.SQ_AP_T1_LO, cert.SQ_AP_T1_LO + cert.SQ_AP_T1_BYTES
        sq2_lo, sq2_hi = cert.SQ_AP_T2_LO, cert.SQ_AP_T2_LO + cert.SQ_AP_T2_BYTES
        for b in (0, (1 << 65) - 1):
            for kind_, lo_, hi_, k_, w6_, w7_ in (
                ('SQ_0', sq0_lo, sq0_hi, sq_k0, sq1_lo, sq2_lo),
                ('SQ_1', sq1_lo, sq1_hi, sq_k1, 0, 0),
            ):
                stp2_ = (2 * k_ * pow(2, 130, p)) % p; abs_s2_ = (p - stp2_) % p
                for r0 in (0, (1 << 50) - 8):
                    mem = Trace(lo_, hi_)
                    x_s = (r0 << 65) | b; dst = lo_ + (r0 << 6)
                    v_s = (k_ * x_s * x_s) % p
                    d_s = (k_ * (2 * x_s * (1 << 65) + (1 << 130))) % p
                    # Negative-step2 tbld_sq_dir: run forward if d_s in [0, p/2] else run backward from r0+7!
                    if d_s <= p // 2:
                        _run_sq_dir(mem, dst, v_s, d_s, abs_s2_, 8, 64, w6_, w7_, 'tbld_sq_dir')
                    else:
                        x_e = ((r0 + 7) << 65) | b; v_e = (k_ * x_e * x_e) % p
                        d_b = (p - (k_ * (2 * x_e * (1 << 65) - (1 << 130))) % p) % p
                        _run_sq_dir(mem, dst + 64 * 7, v_e, d_b, abs_s2_, 8, -64, w6_, w7_, 'tbld_sq_dir')
                    for off_r in range(8):
                        want = bank_rows(kind_, 0, None, ((r0 + off_r) << 65) | b, 6, 0)
                        got_v = sum(mem.read_strict(dst + 64 * off_r + 8 * wi) << (64 * wi) for wi in range(4))
                        want_v = sum(want.get(8 * wi, 0) << (64 * wi) for wi in range(4))
                        assert 0 <= got_v < (1 << 256) and got_v % p == want_v
                        for off in range(32, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                    bank_out['tbld_sq_dir'] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1
        for b2 in (0, (1 << 65) - 1, (1 << 66) | ((1 << 65) - 1), (3 << 65) | 12345):
            stp2_2 = (2 * sq_k2) % p
            s_top = ((b2 >> 66) ^ ((b2 >> 65) & 1)) & 1
            hi65 = b2 & ((1 << 65) - 1)
            for r0 in (0, (1 << 50) - 8):
                mem = Trace(sq2_lo, sq2_hi); dst = sq2_lo + (r0 << 6)
                x_s = (s_top << 115) | (hi65 << 50) | r0
                v_s = (sq_k2 * x_s * x_s) % p; d_s = (sq_k2 * (2 * x_s + 1)) % p
                _run_sq_dir(mem, dst, v_s, d_s, stp2_2, 8, 64, 0, 0, 'tbld_sq2_dir')
                for off_r in range(8):
                    want = bank_rows('SQ_2', 0, None, (b2 << 50) | (r0 + off_r), 6, 0)
                    got_v = sum(mem.read_strict(dst + 64 * off_r + 8 * wi) << (64 * wi) for wi in range(4))
                    want_v = sum(want.get(8 * wi, 0) << (64 * wi) for wi in range(4))
                    assert 0 <= got_v < (1 << 256) and got_v % p == want_v
                    for off in range(32, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                bank_out['tbld_sq2_dir'] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1
        # SQ_M0 (64 PiB, 16-B rows, R=52), SQ_M1 (128 TiB, 16-B rows, R=43), SQ_M2 (64 PiB, 64-B rows, R=50):
        sqm0_hi, sqm1_hi, sqm2_hi = sq0_lo + cert.SQ_AP_M0_BYTES, sq0_lo + cert.SQ_AP_M1_BYTES, sq0_lo + cert.SQ_AP_M2_BYTES
        for b_m0 in (0, (1 << 46) - 1):
            m_ = b_m0 >> 20; p0_hi = b_m0 & ((1 << 20) - 1)
            for r0 in (0, (1 << 52) - 16):
                mem = Trace(sq0_lo, sqm0_hi); dst = sq0_lo + (r0 << 4)
                init_v = m_ * ((p0_hi << 52) | r0)
                run(route, 'tbld_sq_m0', mem, dict(x0=dst, x1=16, x2=init_v & mask, x3=(init_v >> 64) & mask, x4=m_))
                for off_r in range(16):
                    want = bank_rows('SQ_M0', 0, None, (b_m0 << 52) | (r0 + off_r), 4, 0)
                    assert mem.read_strict(dst + 16 * off_r) == want[0] and mem.read_strict(dst + 16 * off_r + 8) == want[8]
                bank_out['tbld_sq_m0'] += 1; bank_out['rows'] += 16; bank_out['builds'] += 1
        for b_m1 in (0, (1 << 51) - 1):
            m_ = b_m1 & ((1 << 26) - 1)
            for r0 in (0, (1 << 43) - 16):
                mem = Trace(sq0_lo, sqm1_hi); dst = sq0_lo + (r0 << 4)
                idx0_ = (b_m1 << 43) | r0; init_v = ((m_ * idx0_) << 8) - ((m_ * m_) << 50)
                run(route, 'tbld_sq_m0', mem, dict(x0=dst, x1=16, x2=init_v & mask, x3=(init_v >> 64) & mask, x4=m_ << 8))
                for off_r in range(16):
                    want = bank_rows('SQ_M1', 0, None, (b_m1 << 43) | (r0 + off_r), 4, 0)
                    assert mem.read_strict(dst + 16 * off_r) == want[0] and mem.read_strict(dst + 16 * off_r + 8) == want[8]
                bank_out['tbld_sq_m0'] += 1; bank_out['rows'] += 16; bank_out['builds'] += 1
        for b_m2 in (0, (1 << 66) - 1):
            m_ = b_m2 >> 40; p2_hi = b_m2 & ((1 << 40) - 1)
            for r0 in (0, (1 << 50) - 16):
                mem = Trace(sq0_lo, sqm2_hi); dst = sq0_lo + (r0 << 6)
                pr0 = (m_ * ((p2_hi << 50) | r0)) << 166
                mem[AB], mem[AB + 8], mem[AB + 16] = (pr0 >> 256) * cert.C0, (pr0 >> 128) & mask, (pr0 >> 192) & mask
                run(route, 'tbld_sq_m2', mem, dict(x0=dst, x1=16, x2=AB, x3=m_ << 38))
                for off_r in range(16):
                    want = bank_rows('SQ_M2', 0, None, (b_m2 << 50) | (r0 + off_r), 6, 0)
                    for off in range(0, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                bank_out['tbld_sq_m2'] += 1; bank_out['rows'] += 16; bank_out['builds'] += 1

        # Negative controls
        mem_sq_nc = Trace(sq0_lo, sq0_hi)
        _stp2_nc = (p - (2 * sq_k0 * pow(2, 130, p)) % p) % p
        _d0_nc = (sq_k0 * pow(2, 130, p)) % p
        _run_sq_dir(mem_sq_nc, sq0_lo + 64 * 7, (sq_k0 * ((7 << 65) ** 2)) % p, (p - (sq_k0 * (2 * (7 << 65) * (1 << 65) - (1 << 130))) % p) % p, _stp2_nc, 8, -64, sq1_lo, sq2_lo, 'tbld_sq_dir')
        want_k5 = bank_rows('SQ_0', 0, None, 5, 6, 0)
        controls['sq0_bank_start_without_k_rejected'] = any(mem_sq_nc.read_strict(sq0_lo + off) != want_k5.get(off, 0) for off in range(0, 64, 8))
        tr_nc = Trace(sub_base(300), sub_base(300) + cert.SUB_AP_64P)
        _pr_a = sub_base(300) + 2048
        assert _pr_a not in tr_nc and tr_nc[_pr_a] == 0 and _pr_a not in tr_nc.written
        try: tr_nc.read_strict(_pr_a); load_prov_rejected = False
        except KeyError: load_prov_rejected = True
        controls['missing_load_does_not_create_provenance'] = load_prov_rejected
        # Reading outside FAM=301 bank (into FAM=300) fails bounds check:
        tr_b = Trace(sub_base(301), sub_base(301) + cert.SUB_AP_64P)
        try: tr_b.read_strict(sub_base(300)); stripped_rejected = False
        except AssertionError: stripped_rejected = True
        controls['stripped_fam_read_rejected'] = stripped_rejected
        # Forgetting bank offset b*2^R in K6_32 W1 (FAM 301, shift 102) fails row equality:
        mem_nc = Trace(sub_base(301), sub_base(301) + cert.SUB_AP_64P)
        for v in range(40):
            put(mem_nc, AB + 64 * v, POLY40[v][1] * (1 << 102) % p); put(mem_nc, AB + 64 * v + 32, 0)
        run(route, 'tbld', mem_nc, dict(x0=sub_base(301), x1=AB, x2=2, x3=2, x4=40, x5=2048, x6=0))
        compare_exact(sub_base(301), 2, 11, 'K6_32', 1, None, 0, 102, mem_nc, fam=301)
        try: compare_exact(sub_base(301), 2, 11, 'K6_32', 1, None, 5 << 45, 102, mem_nc, fam=301); bank_off_rej = False
        except AssertionError: bank_off_rej = True
        controls['bank_start_without_offset_rejected'] = bank_off_rej
        # Per-bank start values cost <= T_BANK_START:
        mm = defaultdict(int); put(mm, AB, rng.randrange(p)); put(mm, AB + 32, rng.randrange(p))
        cnt_mul = run(field, 'fe_mul_f', mm, dict(x0=DST, x1=AB, x2=AB + 32, x4=cert.C0))
        assert get(mm, DST) % p == get(mm, AB) * get(mm, AB + 32) % p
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
    run(route, 'tbld_beta448', mem_b_nc, dict(x0=DST, x1=16, x2=AB, x3=AB + 64, x4=0))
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
