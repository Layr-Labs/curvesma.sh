"""Finite 132-FAM table-builder value/count checks for 5-bank joint ZZ2_W2 + 12-FAM joint K6 (MX=24), run in verifier Docker.

Tests tbld (exact 4+11*v+20*v*n), 1D tbld_p1 (<= 25 + (113/8)*n + 3*w0c; det <= 28 + (137/8)*n),
192-bit st64b tbld_fe1 (exact 11 + (65/8)*n), signed-stride 192-bit tbld_o2_fe1 (<= 25 + (113/8)*n + 3*w0c),
and tbld_sq (<= 36 + (57/4)*n) across Z_0/1, Z2_0/1, joint ZZ2_W2, K6_16 (8x tbld_p1), K6_4 (2x tbld_p1),
and SQ_0..2 inside T's 64-KiB builder_stack.
"""
import json, pathlib, random, sys, time
from collections import defaultdict
from fractions import Fraction as Fr


def check(root, cert, pool=None, bank_rows=None):
    started = time.monotonic()
    root = pathlib.Path(root)
    sys.path.insert(0, str(root / 'kernels'))
    import a64
    field = a64.a64_load((root / 'kernels/secp_fe.s').read_text())
    rt_txt = (root / 'kernels/route.s').read_text()
    # Extract tbld, tbld_p1, tbld_sq (between .globl tbld and .globl tinit) + tbld_fe1, tbld_o2_fe1 (at end of route.s)
    route_src = rt_txt[rt_txt.index('.globl tbld\n'):rt_txt.index('.globl tinit\n')] + "\n" + rt_txt[rt_txt.index('// 8-insn/row'):]
    route = a64.a64_load(route_src)
    p, mask = cert.p, (1 << 64) - 1
    M128 = (1 << 128) - 1
    M192 = (1 << 192) - 1
    M256 = (1 << 256) - 1
    STACK_LO, SP = 0x800000, 0x810000
    AB, DST, SENT = 0x814000, 0x700000, 0x51515151
    rng = random.Random(20261204)
    max_stack = dict(tbld=0, tbld_p1=0, tbld_fe1=0, tbld_o2_fe1=0, tbld_sq=0, fe_mul_f=0)

    def limbs(v, n=4):
        return [(v >> (64 * i)) & mask for i in range(n)]

    def put(mem, addr, v, n=4):
        for i, w in enumerate(limbs(v, n)): mem[addr + 8 * i] = w

    def get(mem, addr, n=4):
        return sum(mem[addr + 8 * i] << (64 * i) for i in range(n))

    def to_torus192(v):
        return (((v % p) << 193) + p) // (2 * p) & M192

    class Trace(dict):
        def __init__(self, bank_lo=None, bank_hi=None):
            super().__init__()
            self.min_sp = SP; self.bank_lo = bank_lo; self.bank_hi = bank_hi; self.written = set()
        def _chk_addr(self, a):
            if self.bank_lo is not None and a >= (1 << 48):
                assert self.bank_lo <= a < self.bank_hi, (hex(a), hex(self.bank_lo), hex(self.bank_hi))
        def __missing__(self, a):
            self._chk_addr(a); return 0
        def __setitem__(self, a, v):
            self._chk_addr(a); self.written.add(a); super().__setitem__(a, v)
        def __getitem__(self, a):
            self._chk_addr(a); return super().__getitem__(a)
        def read_strict(self, a):
            self._chk_addr(a)
            if a not in self.written: raise KeyError(hex(a))
            return dict.__getitem__(self, a)
        def instruction(self, pc, op, args, regs, ev):
            sp_ = regs['sp']
            assert STACK_LO <= sp_ <= SP, (hex(sp_), hex(STACK_LO), hex(SP))
            if sp_ < self.min_sp: self.min_sp = sp_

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
        'tbld': [], 'tbld_p1': [], 'tbld_fe1': [], 'tbld_o2_fe1': [], 'tbld_sq': [],
    }
    controls = {}

    # 1. Exact tbld check (v=2, forward + reversed stride, exact 4 + 11*v + 20*v*n) + K6_16/K6_4 1D tbld_p1 cert checks
    assert cert.TBLD_16_FIX == 4 + 11 * 16 and cert.TBLD_16_ROW == 20 * 16
    assert cert.TBLD_FWD_FIX == 8 * 28 and cert.TBLD_FWD_ROW == 137
    assert cert.TBLD_4_FIX == 2 * 28 and cert.TBLD_4_ROW == Fr(137, 4)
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

    # 2. tbld_p1 check (signed stride +-256 for Z_W0/1 & Z2_W0/1 Slices 0 and 1!)
    def _run_p1_det(mem_, dst_, s0_, s1_, d0_, d1_, o0_, o1_, inner16_, outer_, stride_=256):
        nrows_ = 16 * inner16_ * outer_
        if d0_ + d1_ <= p:
            put(mem_, AB + 0, s0_); put(mem_, AB + 32, s1_)
            put(mem_, AB + 64, d0_); put(mem_, AB + 96, d1_)
            put(mem_, AB + 128, o0_); put(mem_, AB + 160, o1_)
            return run(route, 'tbld_p1', mem_, dict(x0=dst_, x1=AB, x2=inner16_, x3=outer_, x4=stride_))
        nin_ = 16 * inner16_
        e0 = (s0_ + (outer_ - 1) * (nin_ * d0_ + o0_) + (nin_ - 1) * d0_) % p
        e1 = (s1_ + (outer_ - 1) * (nin_ * d1_ + o1_) + (nin_ - 1) * d1_) % p
        put(mem_, AB + 0, e0); put(mem_, AB + 32, e1)
        put(mem_, AB + 64, (-d0_) % p); put(mem_, AB + 96, (-d1_) % p)
        put(mem_, AB + 128, (-o0_) % p); put(mem_, AB + 160, (-o1_) % p)
        return run(route, 'tbld_p1', mem_, dict(x0=dst_ + stride_ * (nrows_ - 1), x1=AB, x2=inner16_, x3=outer_, x4=(-stride_) & mask))

    noncanon_seen = False
    for inner16, outer, d0, d1, s0_in, s1_in in (
        (1, 1, p - 3, (1 << 128) + 99, p - 5, (1 << 255) + 17),
        (2, 1, (1 << 120) + 5, (1 << 121) + 7, p - 5, (1 << 255) + 17),
        (1, 1, 7, 11, p - 3, p - 4),
        (64, 2, rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p)),
    ):
        mem = Trace()
        o0, o1 = (1 << 200) + 7, p - 101
        count = _run_p1_det(mem, DST, s0_in, s1_in, d0, d1, o0, o1, inner16, outer, stride_=256)
        v0, v1 = s0_in, s1_in; nrows = 16 * inner16 * outer; row_idx = 0
        for oi in range(outer):
            for _ in range(16 * inner16):
                g0, g1 = get(mem, DST + 256 * row_idx), get(mem, DST + 256 * row_idx + 32)
                assert 0 <= g0 < (1 << 256) and g0 % p == v0
                assert 0 <= g1 < (1 << 256) and g1 % p == v1
                if g0 >= p or g1 >= p: noncanon_seen = True
                v0 = (v0 + d0) % p; v1 = (v1 + d1) % p; row_idx += 1
            if oi + 1 < outer:
                v0 = (v0 + o0) % p; v1 = (v1 + o1) % p
        w0c = sum(1 for r_ in range(nrows) if (get(mem, DST + 256 * r_) & mask) < cert.C0 or (get(mem, DST + 256 * r_ + 32) & mask) < cert.C0)
        if outer == 1:
            assert count <= cert.TBLDP1_FIX + nrows * cert.TBLDP1_ROW + 3 * (w0c + 2)
            assert count <= 28 + nrows * Fr(137, 8)
        else:
            assert count <= cert.TBLDP1_FIX + 19 * (outer - 1) + nrows * cert.TBLDP1_ROW + 3 * (w0c + 2 * outer)
        result['tbld_p1'].append([inner16, outer, count])
    assert noncanon_seen

    # 3. tbld_fe1 check (192-bit torus st64b F_E1 builder: exact 11 + (65/8)*n, forward and bit-inverted -step!)
    for blocks, rev in ((1, False), (2, False), (1, True)):
        mem = Trace()
        n = 16 * blocks
        a0, a1 = rng.randrange(p), rng.randrange(p)
        d0, d1 = rng.randrange(p), rng.randrange(p)
        t0, t1 = to_torus192(a0), to_torus192(a1)
        s0, s1 = to_torus192(d0), to_torus192(d1)
        if rev:
            s0, s1 = (-s0) & M192, (-s1) & M192
        put(mem, AB + 0, t0, 3); put(mem, AB + 24, t1, 3); put(mem, AB + 48, s0, 3); put(mem, AB + 72, s1, 3)
        cnt = run(route, 'tbld_fe1', mem, dict(x0=DST, x1=AB, x2=blocks))
        assert cnt == cert.TBLDFE1_FIX + n * cert.TBLDFE1_ROW == 11 + 130 * blocks
        c0, c1 = t0, t1
        for r_ in range(n):
            got0 = (mem[DST + 256 * r_ + 32] & mask) | ((mem[DST + 256 * r_ + 40] & mask) << 64)
            got1 = (mem[DST + 256 * r_ + 48] & mask) | ((mem[DST + 256 * r_ + 56] & mask) << 64)
            assert got0 == (c0 >> 64) and got1 == (c1 >> 64)
            c0 = (c0 + s0) & M192; c1 = (c1 + s1) & M192
        result['tbld_fe1'].append([blocks, rev, cnt])

    # 4. tbld_o2_fe1 check (O_2 non-canonical mod p with signed stride d_O2<=p/2 + 2x 192-bit torus F_E1, <= 25 + (113/8)*n + 3*w0c!)
    def _run_o2_fe1_det(mem_, dst_, o2_0_, o2_d_, t0_, t1_, s0_, s1_, blocks_):
        n_ = 16 * blocks_
        if o2_d_ <= p // 2:
            put(mem_, AB + 0, o2_0_); put(mem_, AB + 32, t0_, 3); put(mem_, AB + 56, t1_, 3)
            put(mem_, AB + 80, o2_d_); put(mem_, AB + 112, s0_, 3); put(mem_, AB + 136, s1_, 3)
            return run(route, 'tbld_o2_fe1', mem_, dict(x0=dst_, x1=AB, x2=blocks_, x4=256))
        e_o2 = (o2_0_ + (n_ - 1) * o2_d_) % p
        e_t0 = (t0_ + (n_ - 1) * s0_) & M192; e_t1 = (t1_ + (n_ - 1) * s1_) & M192
        put(mem_, AB + 0, e_o2); put(mem_, AB + 32, e_t0, 3); put(mem_, AB + 56, e_t1, 3)
        put(mem_, AB + 80, (p - o2_d_) % p); put(mem_, AB + 112, (-s0_) & M192, 3); put(mem_, AB + 136, (-s1_) & M192, 3)
        return run(route, 'tbld_o2_fe1', mem_, dict(x0=dst_ + 256 * (n_ - 1), x1=AB, x2=blocks_, x4=(-256) & mask))

    for blocks, o2_d in ((1, (p // 2) - 7), (2, (1 << 200) + 19), (1, (p // 2) + 11), (2, p - 17)):
        mem = Trace()
        n = 16 * blocks
        o2_0 = rng.randrange(p)
        t0, t1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        s0, s1 = to_torus192(rng.randrange(p)), to_torus192(rng.randrange(p))
        cnt = _run_o2_fe1_det(mem, DST, o2_0, o2_d, t0, t1, s0, s1, blocks)
        w0c = sum(1 for r_ in range(n) if (get(mem, DST + 256 * r_) & mask) < cert.C0)
        assert cnt <= cert.TBLDO2FE1_FIX + n * cert.TBLDO2FE1_ROW + 3 * (w0c + 1)
        vo2, c0, c1 = o2_0, t0, t1
        for r_ in range(n):
            a_ = DST + 256 * r_
            assert get(mem, a_) % p == vo2
            got0 = (mem[a_ + 32] & mask) | ((mem[a_ + 40] & mask) << 64)
            got1 = (mem[a_ + 48] & mask) | ((mem[a_ + 56] & mask) << 64)
            assert got0 == (c0 >> 64) and got1 == (c1 >> 64)
            vo2 = (vo2 + o2_d) % p; c0 = (c0 + s0) & M192; c1 = (c1 + s1) & M192
        result['tbld_o2_fe1'].append([blocks, 256 if o2_d <= p // 2 else -256, cnt])

    # 5. tbld_sq check (<= 36 + (57/4)*n for SQ_0, SQ_1, SQ_2)
    def _run_sq_det(mem_, dst_, v0_, d0_, s2_, n8_, w4_):
        n_ = 8 * n8_
        sum_d = sum((d0_ + r_ * s2_) % p for r_ in range(n_))
        if 2 * sum_d >= (n_ - 1) * p:
            for idx_, val_ in enumerate((v0_, d0_, s2_)): put(mem_, AB + 32 * idx_, val_)
            return run(route, 'tbld_sq', mem_, dict(x0=dst_, x1=AB, x2=n8_, x3=64, x4=w4_))
        vn = (v0_ + (n_ - 1) * d0_ + ((n_ - 1) * (n_ - 2) // 2) * s2_) % p
        dn = (-(d0_ + (n_ - 2) * s2_)) % p
        for idx_, val_ in enumerate((vn, dn, s2_)): put(mem_, AB + 32 * idx_, val_)
        return run(route, 'tbld_sq', mem_, dict(x0=dst_ + 64 * (n_ - 1), x1=AB, x2=n8_, x3=(-64) & mask, x4=w4_))

    for name_, v0_, d0_, s2_, w4_ in (
        ('rand_small_s2', rng.randrange(p), rng.randrange(p), (1 << 180) + 17, 1 << 20),
        ('backward_d_lo', rng.randrange(p), 12345, (1 << 180) + 19, cert.SQ_AP_T1_LO),
        ('wrap_exact', 1234567, (p - 1234567) % p, (1 << 72) + 5, 0),
    ):
        for n8 in (1, 2):
            mem = Trace()
            cnt = _run_sq_det(mem, DST, v0_, d0_, s2_, n8, w4_)
            v, d = v0_, d0_
            for r_ in range(8 * n8):
                assert get(mem, DST + 64 * r_) == v and get(mem, DST + 64 * r_ + 32) == w4_
                v = (v + d) % p; d = (d + s2_) % p
            assert cnt <= cert.TBLDSQ_FIX + 8 * n8 * cert.TBLDSQ_ROW
            result['tbld_sq'].append([name_, n8, cnt])

    # 6. Full 132-FAM bank-bounds round-trip (when called from experiment.py with pool + bank_rows)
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
        _Ps = [_pr([Ay[2 * q], Ay[2 * q + 1]]) for q in range(12)]
        _Qs = [_pm(_pm(_Ps[3 * h], _Ps[3 * h + 1]), _Ps[3 * h + 2]) for h in range(4)]
        POLY16 = [
            _Qs[1], _Qs[0], _Qs[3], _Qs[2],
            _pm(_Ps[1], _Ps[2]), _pm(_Ps[0], _Ps[2]), _pm(_Ps[0], _Ps[1]), _pm(_Ps[3], _Ps[4]),
            _pm(_Ps[4], _Ps[5]), _pm(_Ps[3], _Ps[5]), _pm(_Ps[7], _Ps[8]), _pm(_Ps[6], _Ps[8]),
            _pm(_Ps[6], _Ps[7]), _pm(_Ps[9], _Ps[10]), _pm(_Ps[10], _Ps[11]), _pm(_Ps[9], _Ps[11]),
        ]
        K6_16_SPEC = ((57,1,0,0,0,0),(57,1,104,0,0,0),(57,2,0,1,6,208),(57,2,98,0,0,0),(57,3,0,2,54,202),(56,3,50,0,0,0),(56,3,153,0,0,0))
        K6_4_SPEC = ((54,4,0,0,0,0),(54,4,103,0,0,0),(53,5,0,4,50,206),(53,5,52,0,0,0),(53,5,154,0,0,0))
        def sub_base(fam):
            if fam < 120: return cert.Z_AP_LO + (fam << 47)
            return cert.FAM_BASE_64P[fam] << 56
        def bank_bounds(fam):
            lo = sub_base(fam)
            sz = cert.Z_128T_BYTES if fam in cert.Z_128T_FAMS else (cert.Z_64T_BYTES if fam in cert.Z_64T_FAMS else cert.SUB_AP_64P)
            return lo, lo + sz
        def banks(bits): return sorted({0, 1, (1 << bits) - 1, 0x1F35A9 % (1 << bits)})
        bank_out = dict(rows=0, builds=0, tbld=0, tbld_p1=0, tbld_fe1=0, tbld_o2_fe1=0, tbld_sq=0)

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

        # 6a. 5-bank Z_0/Z_1, Z2_0/Z2_1, ZZ2_W2 for representative X indices (0, 1, 11, 23) across boundary banks!
        for jj in (0, 1, 11, 23):
            a, yX = xs[jj], ys[jj]; A = (yX * yX) % p; a2 = (a * a) % p; a3 = (a2 * a) % p; a4 = (a2 * a2) % p
            cZ  = ((3*a3 + 2*A) % p, (3*a2) % p, (2*yX) % p, (4*a*yX) % p, (3*a4 + 4*a*A) % p)
            cZ2 = ((6*a3*A) % p, (6*a2*A) % p, (6*a3*yX) % p, (6*a4*yX) % p, (6*a2*yX) % p, (6*a4*A) % p, a)
            for is_z2 in (False, True):
                # W0 (R=39, 128 TiB) and W1 (R=38, bit-inverted, 64 TiB):
                for w_k in (0, 1):
                    fam = (48 if is_z2 else 0) + 2 * jj + w_k
                    lo_b, hi_b = bank_bounds(fam)
                    r_bits = 39 if w_k == 0 else 38
                    for b in (0, (1 << 64) - 1):
                        for r0 in (0, (1 << r_bits) - 16):
                            mem = Trace(lo_b, hi_b)
                            dst = sub_base(fam) + (r0 << 8)
                            if w_k == 0:
                                dval = b + (r0 << 64); stp = 1 << 64
                            else:
                                r_log = (~r0) & ((1 << 38) - 1)
                                dval = (b << 192) + (r_log << 154); stp = (-(1 << 154)) % p
                            cs = cZ2 if is_z2 else cZ
                            _run_p1_det(mem, dst, cs[0]*dval%p, cs[1]*dval%p, cs[0]*stp%p, cs[1]*stp%p, 0, 0, 1, 1, 256)
                            _run_p1_det(mem, dst + 64, cs[2]*dval%p, cs[3]*dval%p, cs[2]*stp%p, cs[3]*stp%p, 0, 0, 1, 1, 256)
                            bank_out['tbld_p1'] += 2
                            if not is_z2:
                                e1_0 = (cs[4] * dval) % p; e1_d = (cs[4] * stp) % p
                                put(mem, AB + 0, (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192, 3)
                                put(mem, AB + 24, (to_torus192((-e1_0) % p) + (1 << 63)) & M192, 3)
                                put(mem, AB + 48, to_torus192((-BETA2 * e1_d) % p), 3)
                                put(mem, AB + 72, to_torus192((-e1_d) % p), 3)
                                cnt = run(route, 'tbld_fe1', mem, dict(x0=dst + 128, x1=AB, x2=1))
                                assert cnt == cert.TBLDFE1_FIX + 16 * cert.TBLDFE1_ROW
                                bank_out['tbld_fe1'] += 1
                            else:
                                e1_0 = (cs[5] * dval + (cs[6] if w_k == 0 else 0)) % p; e1_d = (cs[5] * stp) % p
                                o2_0 = (cs[4] * dval) % p; o2_d = (cs[4] * stp) % p
                                t0_ = (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192
                                t1_ = (to_torus192((-e1_0) % p) + (1 << 63)) & M192
                                s0_ = to_torus192((-BETA2 * e1_d) % p); s1_ = to_torus192((-e1_d) % p)
                                cnt = _run_o2_fe1_det(mem, dst + 128, o2_0, o2_d, t0_, t1_, s0_, s1_, 1)
                                w0c_ = sum(1 for r_ in range(16) if (get(mem, dst + 256 * r_ + 128) & mask) < cert.C0)
                                assert cnt <= cert.TBLDO2FE1_FIX + 16 * cert.TBLDO2FE1_ROW + 3 * (w0c_ + 1)
                                bank_out['tbld_o2_fe1'] += 1
                            for r_ in range(16):
                                ra = dst + 256 * r_
                                idx_l = (b << 39) + r0 + r_ if w_k == 0 else (b << 38) + ((~(r0 + r_)) & ((1 << 38) - 1))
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
                                    assert abs(rem_) * (1 << 25) <= ((1 << 24) + 1) * p, (is_z2, w_k, jj, r_, off, rem_ / p)
                            bank_out['rows'] += 16; bank_out['builds'] += 1
            # Joint ZZ2_W2 (FAM 96 + jj, R=38, 64 TiB): 2x tbld_p1 + 1x tbld_o2_fe1!
            fam2 = 96 + jj; lo2, hi2 = bank_bounds(fam2)
            for b in (0, (1 << 64) - 1):
                for r0 in (0, (1 << 38) - 16):
                    mem = Trace(lo2, hi2); dst = sub_base(fam2) + (r0 << 8)
                    dz = (b & ((1 << 51) - 1)) << 103
                    dz2_0 = (((b >> 51) & ((1 << 13) - 1)) << 103) | (r0 << 116); stp2 = 1 << 116
                    _run_p1_det(mem, dst, (cZ[0]*dz + cZ2[0]*dz2_0)%p, (cZ[1]*dz + cZ2[1]*dz2_0)%p, cZ2[0]*stp2%p, cZ2[1]*stp2%p, 0, 0, 1, 1, 256)
                    _run_p1_det(mem, dst + 64, (cZ[2]*dz + cZ2[2]*dz2_0)%p, (cZ[3]*dz + cZ2[3]*dz2_0)%p, cZ2[2]*stp2%p, cZ2[3]*stp2%p, 0, 0, 1, 1, 256)
                    bank_out['tbld_p1'] += 2
                    e1_0 = (cZ[4]*dz + cZ2[5]*dz2_0) % p; e1_d = (cZ2[5]*stp2) % p
                    o2_0 = (cZ2[4]*dz2_0) % p; o2_d = (cZ2[4]*stp2) % p
                    t0_ = (to_torus192((-BETA2 * e1_0) % p) + (1 << 63)) & M192
                    t1_ = (to_torus192((-e1_0) % p) + (1 << 63)) & M192
                    s0_ = to_torus192((-BETA2 * e1_d) % p); s1_ = to_torus192((-e1_d) % p)
                    cnt = _run_o2_fe1_det(mem, dst + 128, o2_0, o2_d, t0_, t1_, s0_, s1_, 1)
                    w0c_ = sum(1 for r_ in range(16) if (get(mem, dst + 256 * r_ + 128) & mask) < cert.C0)
                    assert cnt <= cert.TBLDO2FE1_FIX + 16 * cert.TBLDO2FE1_ROW + 3 * (w0c_ + 1)
                    bank_out['tbld_o2_fe1'] += 1
                    for r_ in range(16):
                        ra = dst + 256 * r_
                        want = bank_rows('ZZ2', 2, jj, (b << 38) | (r0 + r_), 8, 0)
                        for off in (0, 32, 64, 96, 128):
                            g_ = sum(mem.read_strict(ra + off + 8 * i) << (64 * i) for i in range(4))
                            w_ = sum(want[off + 8 * i] << (64 * i) for i in range(4))
                            assert g_ % p == w_, ('ZZ2', jj, r_, off)
                        e1_row = (cZ[4]*dz + cZ2[5]*(dz2_0 + r_*stp2)) % p
                        for off, ch_v in ((160, (-BETA2 * e1_row) % p), (176, (-e1_row) % p)):
                            g_ = mem.read_strict(ra + off) | (mem.read_strict(ra + off + 8) << 64)
                            rem_ = ((ch_v << 128) - g_ * p) % (p << 128)
                            if 2 * rem_ > (p << 128): rem_ -= (p << 128)
                            assert abs(rem_) * (1 << 25) <= ((1 << 24) + 1) * p
                    bank_out['rows'] += 16; bank_out['builds'] += 1

        # 6b. 12-FAM joint-packed K6: 7-bank K6_16 (FAM 120..126, R=47, 512-B via 8x tbld_p1 +-512, det <= 224 + 137*n)
        #     and 5-bank K6_4 (FAM 127..131, R=49, 128-B via 2x tbld_p1 +-128, det <= 56 + (137/4)*n):
        for k, fam in enumerate(range(120, 127)):
            lb_, rdeg, rsh, pdeg, pbits, psh = K6_16_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in banks(lb_):
                d_prev = (b & ((1 << pbits) - 1)) if pbits else 0
                for r0 in (0, (1 << 47) - n):
                    mem = Trace(lo_b, hi_b); d_row0 = ((b >> pbits) << 47) + r0; dst = sub_base(fam) + (r0 << 9); cnt_tot = 0
                    for pair in range(8):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY16[v0][rdeg], POLY16[v1][rdeg]
                        c0_ = (POLY16[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
                        c1_ = (POLY16[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
                        s0 = (c0_ + al0 * (d_row0 << rsh)) % p; t0 = (c1_ + al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        if ds + dt <= p:
                            st_a, st_str, x0p, y0p, dsp, dtp = dst + 64 * pair, 512, s0, t0, ds, dt
                        else:
                            st_a, st_str = dst + 64 * pair + (n - 1) * 512, -512
                            x0p, y0p = (s0 + (n - 1) * ds) % p, (t0 + (n - 1) * dt) % p
                            dsp, dtp = (p - ds) % p, (p - dt) % p
                        put(mem, AB + 0, x0p); put(mem, AB + 32, y0p); put(mem, AB + 64, dsp); put(mem, AB + 96, dtp)
                        cnt_tot += run(route, 'tbld_p1', mem, dict(x0=st_a, x1=AB, x2=1, x3=1, x4=st_str & mask))
                    assert cnt_tot <= cert.TBLD_FWD_FIX + cert.TBLD_FWD_ROW * n == 224 + 137 * n
                    for r_ in range(n):
                        want = bank_rows('K6_16', k, None, (b << 47) | (r0 + r_), 9, 0)
                        for ci_ in range(16):
                            a_ = dst + 512 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K6_16', k, r_, ci_)
                    bank_out['tbld_p1'] = bank_out.get('tbld_p1', 0) + 8; bank_out['rows'] += n; bank_out['builds'] += 1
        for k, fam in enumerate(range(127, 132)):
            lb_, rdeg, rsh, pdeg, pbits, psh = K6_4_SPEC[k]
            n = 16; lo_b, hi_b = bank_bounds(fam)
            for b in banks(lb_):
                d_prev = (b & ((1 << pbits) - 1)) if pbits else 0
                for r0 in (0, (1 << 49) - n):
                    mem = Trace(lo_b, hi_b); d_row0 = ((b >> pbits) << 49) + r0; dst = sub_base(fam) + (r0 << 7); cnt_tot = 0
                    for pair in range(2):
                        v0, v1 = 2 * pair, 2 * pair + 1
                        al0, al1 = POLY16[v0][rdeg], POLY16[v1][rdeg]
                        c0_ = (POLY16[v0][pdeg] * (d_prev << psh)) % p if pbits else 0
                        c1_ = (POLY16[v1][pdeg] * (d_prev << psh)) % p if pbits else 0
                        s0 = (c0_ + al0 * (d_row0 << rsh)) % p; t0 = (c1_ + al1 * (d_row0 << rsh)) % p
                        ds = (al0 * (1 << rsh)) % p; dt = (al1 * (1 << rsh)) % p
                        if ds + dt <= p:
                            st_a, st_str, x0p, y0p, dsp, dtp = dst + 64 * pair, 128, s0, t0, ds, dt
                        else:
                            st_a, st_str = dst + 64 * pair + (n - 1) * 128, -128
                            x0p, y0p = (s0 + (n - 1) * ds) % p, (t0 + (n - 1) * dt) % p
                            dsp, dtp = (p - ds) % p, (p - dt) % p
                        put(mem, AB + 0, x0p); put(mem, AB + 32, y0p); put(mem, AB + 64, dsp); put(mem, AB + 96, dtp)
                        cnt_tot += run(route, 'tbld_p1', mem, dict(x0=st_a, x1=AB, x2=1, x3=1, x4=st_str & mask))
                    assert cnt_tot <= cert.TBLD_4_FIX + cert.TBLD_4_ROW * n == 56 + 137 * 4
                    for r_ in range(n):
                        want = bank_rows('K6_4', k, None, (b << 49) | (r0 + r_), 7, 0)
                        for ci_ in range(4):
                            a_ = dst + 128 * r_ + 32 * ci_
                            got_ = sum(mem.read_strict(a_ + 8 * i) << (64 * i) for i in range(4))
                            exp_ = sum(want[32 * ci_ + 8 * i] << (64 * i) for i in range(4))
                            assert got_ % p == exp_, ('K6_4', k, r_, ci_)
                    bank_out['tbld_p1'] = bank_out.get('tbld_p1', 0) + 2; bank_out['rows'] += n; bank_out['builds'] += 1

        # 6c. Global SQ_0, SQ_1, SQ_2
        sq_bias = ((1 << 28) * cert.C0) % p
        sq_k0 = (pow(2, 60, p) - pow(2, 173, p)) % p
        sq_k1 = (pow(2, 286, p) - pow(2, 173, p)) % p
        sq_k2 = pow(2, 173, p)
        sq0_lo, sq0_hi = cert.SQ_AP_T0_LO, cert.SQ_AP_T0_LO + cert.SQ_AP_T0_BYTES
        sq1_lo, sq1_hi = cert.SQ_AP_T1_LO, cert.SQ_AP_T1_LO + cert.SQ_AP_T1_BYTES
        sq2_lo, sq2_hi = cert.SQ_AP_T2_LO, cert.SQ_AP_T2_LO + cert.SQ_AP_T2_BYTES
        for b in (0, (1 << 64) - 1):
            for kind_, lo_, hi_, k_, bias_, stp2_, w4_, max_r_ in (
                ('SQ_0', sq0_lo, sq0_hi, sq_k0, sq_bias, (2 * sq_k0 * pow(2, 128, p)) % p, sq1_lo, 1 << 49),
                ('SQ_1', sq1_lo, sq1_hi, sq_k1, 0, (2 * sq_k1 * pow(2, 128, p)) % p, 0, 1 << 49),
                ('SQ_2', sq2_lo, sq2_hi, sq_k2, 0, (2 * sq_k2 * pow(2, 128, p)) % p, 1 << 28, 1 << 50),
            ):
                for r0 in (0, max_r_ - 8):
                    mem = Trace(lo_, hi_)
                    x_s = (r0 << 64) | b
                    v_s = (k_ * x_s * x_s - bias_) % p; d_s = (k_ * (2 * x_s * (1 << 64) + (1 << 128))) % p
                    dst = lo_ + (r0 << 6)
                    cnt = _run_sq_det(mem, dst, v_s, d_s, stp2_, 1, w4_)
                    assert cnt <= cert.TBLDSQ_FIX + 8 * cert.TBLDSQ_ROW
                    for off_r in range(8):
                        want = bank_rows(kind_, 0, None, ((r0 + off_r) << 64) | b, 6, 0)
                        for off in range(0, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                    bank_out['tbld_sq'] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1

        # Negative controls
        mem_sq_nc = Trace(sq0_lo, sq0_hi)
        for idx_, val_ in enumerate(((0 - sq_bias) % p, (sq_k0 * (1 << 128)) % p, (2 * sq_k0 * pow(2, 128, p)) % p)):
            put(mem_sq_nc, AB + 32 * idx_, val_)
        run(route, 'tbld_sq', mem_sq_nc, dict(x0=sq0_lo, x1=AB, x2=1, x3=64, x4=sq1_lo))
        want_k5 = bank_rows('SQ_0', 0, None, 5, 6, 0)
        controls['sq0_bank_start_without_k_rejected'] = any(mem_sq_nc.read_strict(sq0_lo + off) != want_k5.get(off, 0) for off in range(0, 64, 8))
        tr_nc = Trace(sub_base(120), sub_base(120) + cert.SUB_AP_64P)
        _pr_a = sub_base(120) + 1024
        assert _pr_a not in tr_nc and tr_nc[_pr_a] == 0 and _pr_a not in tr_nc.written
        try: tr_nc.read_strict(_pr_a); load_prov_rejected = False
        except KeyError: load_prov_rejected = True
        controls['missing_load_does_not_create_provenance'] = load_prov_rejected
        # Reading outside FAM=121 bank (into FAM=120) fails bounds check:
        tr_b = Trace(sub_base(121), sub_base(121) + cert.SUB_AP_64P)
        try: tr_b.read_strict(sub_base(120)); stripped_rejected = False
        except AssertionError: stripped_rejected = True
        controls['stripped_fam_read_rejected'] = stripped_rejected
        # Forgetting bank offset b*2^R in K6_16 W1 (FAM 121, shift 104) fails row equality:
        mem_nc = Trace(sub_base(121), sub_base(121) + cert.SUB_AP_64P)
        for v in range(16):
            put(mem_nc, AB + 64 * v, POLY16[v][1] * (1 << 104) % p); put(mem_nc, AB + 64 * v + 32, 0)
        run(route, 'tbld', mem_nc, dict(x0=sub_base(121), x1=AB, x2=2, x3=2, x4=16, x5=512, x6=0))
        compare_exact(sub_base(121), 2, 9, 'K6_16', 1, None, 0, 104, mem_nc, fam=121)
        try: compare_exact(sub_base(121), 2, 9, 'K6_16', 1, None, 5 << 47, 104, mem_nc, fam=121); bank_off_rej = False
        except AssertionError: bank_off_rej = True
        controls['bank_start_without_offset_rejected'] = bank_off_rej
        # Per-bank start values cost <= T_BANK_START:
        mm = defaultdict(int); put(mm, AB, rng.randrange(p)); put(mm, AB + 32, rng.randrange(p))
        cnt_mul = run(field, 'fe_mul_f', mm, dict(x0=DST, x1=AB, x2=AB + 32, x4=cert.C0))
        assert get(mm, DST) % p == get(mm, AB) * get(mm, AB + 32) % p
        assert 6 * (cnt_mul + 64) <= cert.T_BANK_START // 8
        bank_out['fe_mul_f_insns'] = cnt_mul
        result['banks'] = bank_out

    # Negative control on tbld_fe1: perturbing step breaks torus output
    mem_fe_nc = Trace()
    t0_ = to_torus192(12345); s0_ = to_torus192(67890)
    put(mem_fe_nc, AB + 0, t0_, 3); put(mem_fe_nc, AB + 24, t0_, 3); put(mem_fe_nc, AB + 48, (s0_ + (1 << 66)) & M192, 3); put(mem_fe_nc, AB + 72, s0_, 3)
    run(route, 'tbld_fe1', mem_fe_nc, dict(x0=DST, x1=AB, x2=1))
    controls['tbld_fe1_perturbed_step_rejected'] = (mem_fe_nc[DST + 256 + 32] != (((t0_ + s0_) & M192) >> 64 & mask))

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
