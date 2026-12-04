"""Finite table-builder value/count checks, only run in verifier Docker.

The independent formulas use descriptor integers and modular recurrence.
Expanded instruction counts include call, row, tail and setup work. These small
fixtures do not claim to allocate or execute production-size tables.
"""
import json, pathlib, random, sys, time
from collections import defaultdict


def check(root, cert, pool=None, bank_rows=None):
    started=time.monotonic()
    root = pathlib.Path(root)
    sys.path.insert(0, str(root/'kernels'))
    import a64
    field = a64.a64_load((root/'kernels/secp_fe.s').read_text())
    route = (root/'kernels/route.s').read_text()
    route = a64.a64_load(route[route.index('.globl tbld\n'):route.index('.globl tinit\n')])
    p, mask = cert.p, (1 << 64)-1
    STACK_LO, SP = 0x800000, 0x810000  # T's bound 64-KiB builder_stack inside T_CTRL_CODE
    PB, AB, DST, SENT = 0x810200, 0x814000, 0x700000, 0x51515151
    rng = random.Random(20261123)
    max_stack = dict(tbldk=0, tbld=0, tbld_p1=0, tbld_sq01=0, tbld_sq2=0, tbldf=0, tbldf_bt1=0, fe_mul_f=0)

    def limbs(v, n=4):
        return [(v >> (64*i)) & mask for i in range(n)]

    def put(mem, addr, v, n=4):
        for i, w in enumerate(limbs(v, n)): mem[addr+8*i] = w

    def get(mem, addr, n=4):
        return sum(mem[addr+8*i] << (64*i) for i in range(n))

    def descriptor(c):
        # Explicit ABI: four field residues, the 192-bit modular inverse,
        # lattice vectors, offsets, bounds, then all candidate translations.
        result = limbs(c['W'][1])+limbs(p-c['U'][1])+limbs(c['kS'])+limbs(c['kT'])
        result += limbs(pow(p, -1, 1 << 192), 3)
        result += limbs(c['U'][0], 3)+limbs(c['W'][0], 3)
        result += limbs(c['U'][1], 2)+limbs(c['W'][1], 2)
        result += limbs(c['o'][0], 3)+limbs(c['o'][1], 2)
        result += limbs(c['C'], 3)+limbs(c['X2'], 2)+[len(c['c'])]
        for a, b in c['c']: result += limbs(a, 3)+limbs(b, 2)
        return result

    def reduction(c, v):
        # Direct integer definition, separate from certificate.eis_red.
        U, W, o = c['U'], c['W'], c['o']
        s = (W[1]*v+c['kS']) % p
        t = (-U[1]*v+c['kT']) % p
        a = o[0]+(s*U[0]+t*W[0])//p
        b = o[1]+(s*U[1]+t*W[1])//p
        for da, db in c['c']:
            if abs(a+da) <= c['C'] and 0 <= b+db < c['X2']:
                return (a+da) % (1 << 192), b+db
        return a % (1 << 192), b

    class Trace(dict):
        def __init__(self, bank_lo=None, bank_hi=None):
            super().__init__(); self.calls=0; self.in_row=0; self.krows=0
            self.min_sp=SP; self.bank_lo=bank_lo; self.bank_hi=bank_hi; self.written=set()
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
            if self.calls is not None:
                self.calls += (pc == labels['eisr3'][0])
                self.krows += (pc == rowpc)
                self.in_row += (rowpc <= pc < rowtail)

    def run(prog, entry, mem, regs):
        rr = dict(sp=SP, x30=SENT); rr.update(regs)
        if not isinstance(mem, Trace):
            tr = Trace(); tr.calls = None; tr.update(mem); mem_run = tr
        else:
            mem_run = mem
        ls64_ = ([(0, 1 << 64)], [(0, 1 << 64)])
        count = a64.a64_run(*prog, entry, rr, mem_run, ls64=ls64_, out_regs=rr, limit=200000)
        assert rr['sp'] == SP and rr['x30'] == SENT
        used = SP - mem_run.min_sp
        assert 0 <= used <= SP - STACK_LO
        if entry in max_stack and used > max_stack[entry]: max_stack[entry] = used
        if mem_run is not mem: mem.clear(); mem.update(mem_run)
        return count

    code, labels = field
    kstart, kend = labels['tbldk'][0], labels['tbldf'][0]
    rowpc = next(i for i in range(kstart, kend-1)
                 if code[i] == ('ldr', ['x0','[sp,#2032]'])
                 and code[i+1] == ('add', ['x1','x29','#128']))
    # The static row consists of its linear body and five additional passes
    # through the six-way update loop. Calls are counted separately below.
    rowtail = next(i for i in range(rowpc, kend)
                   if code[i] == ('add', ['sp','sp','#2016']))
    inner = next(i for i in range(rowpc, rowtail)
                 if code[i] == ('ldp', ['x10','x11','[x1,#0]']))
    inner_end = next(i for i in range(inner, rowtail)
                     if code[i] == ('b.ne', ['2b']))+1
    static_row = rowtail-rowpc+5*(inner_end-inner)
    assert inner_end-inner == 74 and static_row == 487
    result = {'scope':'Actual expanded assembly on finite full-field rows inside T builder_stack [0x800000,0x810000) and bounded per-FAM bank intervals; no production table allocation.',
              'static_tbldk_row_without_eisr3':static_row, 'tbldk':[], 'tbldf':[], 'tbld':[]}
    controls = {}

    starts_all = [[0,1,p-1,p-2,p//2,1 << 255], [rng.randrange(p) for _ in range(6)]]
    steps_all = [[p-1,p-1,1,p-2,p//2,1 << 255], [rng.randrange(p) for _ in range(6)]]
    for cl, c in cert.EIS.items():
        series=[]
        eis = cert.EISR3[cl]
        assert eis == 43
        for fixture, (starts, steps) in enumerate(zip(starts_all, steps_all)):
            counts=[]
            for rows in (1,2,3):
                mem=Trace()
                for i, w in enumerate(descriptor(c)): mem[PB+8*i]=w
                # ksel: the 24 words below the descriptor (band thresholds, column thresholds, candidate table)
                for i, w in enumerate(cert.ksel_ext(cl)): mem[PB-192+8*i]=w
                for j in range(6):
                    put(mem, AB+64*j, steps[j]); put(mem, AB+64*j+32, starts[j])
                count=run(field, 'tbldk', mem, dict(x0=DST,x1=AB,x2=rows,x3=PB))
                for row in range(rows):
                    addr=DST+512*row
                    assert mem[addr+120] == addr and mem[addr+248] == addr+128
                    for j, off in enumerate((0,40,80,128,168,208)):
                        want=reduction(c,(starts[j]+row*steps[j]) % p)
                        assert (get(mem,addr+off,3),get(mem,addr+off+24,2)) == want
                assert mem.krows == rows and mem.calls == 6*rows
                assert mem.in_row == 487*rows
                assert count == 4268+rows*(487+6*eis), (cl,rows,count)
                legacy=4268+rows*(486+6*eis)
                assert count-legacy == rows
                assert cert.tbldk_count(rows, cl) >= count
                counts.append(count)
            slope=counts[1]-counts[0]
            assert counts[2]-counts[1] == slope and counts[0]-slope == 4268
            series.append(counts)
        result['tbldk'].append(dict(class_name=cl,counts_by_fixture=series,
            intercept=4268,slope=slope,eisr3=eis,legacy_undercharge_per_row=1))
        # EISR3 at both corners of every ksel cell: the first valid candidate, in 43 instructions.
        corners=0
        for a, b in cert.KSEL[cl]['pts']:
            mem=defaultdict(int)
            for i, w in enumerate(descriptor(c)): mem[PB+8*i]=w
            for i, w in enumerate(cert.ksel_ext(cl)): mem[PB-192+8*i]=w
            put(mem, AB, a % (1 << 192), 3); put(mem, AB+24, b, 2)
            count=run(field, 'eisr3', mem, dict(x0=DST, x1=AB, x2=PB))
            w=cert.eis_first(c, a, b)
            assert count == 43 and (get(mem,DST,3), get(mem,DST+24,2)) == (w[0] % (1 << 192), w[1]), (cl, a, b)
            corners+=1
        result['tbldk'][-1]['eisr3_cell_corners']=corners
    # The pricing assertion really rejects the old expression on executed rows.
    observed=result['tbldk'][0]['counts_by_fixture'][0][0]
    oldprice=4268+486+6*result['tbldk'][0]['eisr3']
    rejected=False
    try: assert oldprice >= observed
    except AssertionError: rejected=True
    assert rejected
    controls['old_486_price_rejected']=rejected

    for variants in (1,4):
        for rows in (1,2,3):
            mem=defaultdict(int); starts=starts_all[0][:variants]; steps=steps_all[0][:variants]
            for j in range(variants):
                put(mem,AB+64*j,steps[j]); put(mem,AB+64*j+32,starts[j])
            count=run(field,'tbldf',mem,dict(x0=DST,x1=AB,x2=rows,x3=variants,x26=256))
            for row in range(rows):
                for j in range(variants):
                    v=(starts[j]+row*steps[j]) % p
                    want=v+((v*cert.C0+(1 << 255)) >> 256)
                    assert get(mem,DST+256*row+32*j) == want
            for j in range(variants): assert get(mem,AB+64*j+32) == (starts[j]+rows*steps[j]) % p
            assert count == 4+rows*(6+46*variants) == cert.tbldf_count(rows,variants)
            result['tbldf'].append([variants,rows,count])

    # Normal/alternate per-variant row selection is tested in both mask bits,
    # including unequal lengths and sentinels beyond each logical table.
    for normal, alternate, bitmap in [(n,n,0) for n in (1,2,3)]+[(1,3,m) for m in range(4)]:
        mem=defaultdict(int); variants=2
        starts=[p-1,1];steps=[p-2,p-1];sentinel=0xDEADBEEFCAFEF00D
        for j in range(variants):
            put(mem,AB+64*j,steps[j]);put(mem,AB+64*j+32,starts[j])
            for row in range(4):
                for w in range(4):mem[DST+64*row+32*j+8*w]=sentinel
        count=run(route,'tbld',mem,dict(x0=DST,x1=AB,x2=normal,x3=alternate,x4=variants,x5=64,x6=bitmap))
        lengths=[alternate if bitmap>>j&1 else normal for j in range(variants)]
        for j,n in enumerate(lengths):
            for row in range(n): assert get(mem,DST+64*row+32*j) == (starts[j]+row*steps[j]) % p
            for row in range(n,4):
                assert all(mem[DST+64*row+32*j+8*w] == sentinel for w in range(4))
        assert count == 4+11*variants+20*sum(lengths)
        result['tbld'].append([normal,alternate,bitmap,count])
    # Reversed-stride tbld check: negative stride -64 writes rows downward with the same instruction count.
    for rows in (1,2,3):
        mem=defaultdict(int); variants=2; starts=[p-1,1]; steps=[p-2,p-1]; top=DST+64*3
        for j in range(variants):
            put(mem,AB+64*j,steps[j]); put(mem,AB+64*j+32,starts[j])
        count=run(route,'tbld',mem,dict(x0=top,x1=AB,x2=rows,x3=rows,x4=variants,x5=(1<<64)-64,x6=0))
        for j in range(variants):
            for row in range(rows): assert get(mem,top-64*row+32*j) == (starts[j]+row*steps[j]) % p
        assert all(mem[top-64*rows+8*w] == 0 for w in range(8))
        assert count == 4+11*variants+20*variants*rows
        result['tbld'].append(['reversed',rows,count])
    # Non-canonical [0, 2^256) branch-on-carry 16x-unrolled st64b dual-residue mod-p builder tbld_p1 (1D and 2D, forward & backward):
    # With signed stride (+64 when d0+d1 <= p, else -64 from last row with negated steps), deterministic telescoping
    # guarantees k_s + k_t <= n_inner + 2 wraps/inner-loop, giving <= 24 + (7247/512)*nrows + 3*word0_carries
    # whenever outer == 1 or inner16 >= 64 (production P1_W0 uses inner16 = 64 -> n_inner = 1,024).
    def _run_p1_det(mem_, dst_, s0_, s1_, d0_, d1_, o0_, o1_, inner16_, outer_):
        nrows_ = 16 * inner16_ * outer_
        if d0_ + d1_ <= p:
            put(mem_, AB + 0, s0_); put(mem_, AB + 32, s1_)
            put(mem_, AB + 64, d0_); put(mem_, AB + 96, d1_)
            put(mem_, AB + 128, o0_); put(mem_, AB + 160, o1_)
            return run(route, 'tbld_p1', mem_, dict(x0=dst_, x1=AB, x2=inner16_, x3=outer_, x4=64))
        # Backward: start at last row (outer-1, 16*inner16-1) with negated steps!
        nin_ = 16 * inner16_
        e0 = (s0_ + (outer_ - 1) * (nin_ * d0_ + o0_) + (nin_ - 1) * d0_) % p
        e1 = (s1_ + (outer_ - 1) * (nin_ * d1_ + o1_) + (nin_ - 1) * d1_) % p
        put(mem_, AB + 0, e0); put(mem_, AB + 32, e1)
        put(mem_, AB + 64, (-d0_) % p); put(mem_, AB + 96, (-d1_) % p)
        put(mem_, AB + 128, (-o0_) % p); put(mem_, AB + 160, (-o1_) % p)
        return run(route, 'tbld_p1', mem_, dict(x0=dst_ + 64 * (nrows_ - 1), x1=AB, x2=inner16_, x3=outer_, x4=(-64) & ((1 << 64) - 1)))
    result['tbld_p1'] = []
    noncanon_seen = False
    for inner16, outer, d0, d1, s0_in, s1_in in (
        (1, 1, p - 3, (1 << 128) + 99, p - 5, (1 << 255) + 17),   # d0 + d1 > p -> backward -64 path!
        (2, 1, (1 << 120) + 5, (1 << 121) + 7, p - 5, (1 << 255) + 17),  # d0 + d1 <= p -> forward +64!
        (1, 1, 7, 11, p - 3, p - 4),                              # forces non-canonical [p, 2^256) rows!
        (2, 1, p - 3, (1 << 128) + 99, p - 5, (1 << 255) + 17),   # adversarial word-0 carry stress (100% carries)!
        (64, 2, rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p)),  # random production inner16=64 2D (0 word-0 carries)!
    ):
        mem = Trace(); mem.calls = None
        o0, o1 = (1 << 200) + 7, p - 101
        count = _run_p1_det(mem, DST, s0_in, s1_in, d0, d1, o0, o1, inner16, outer)
        v0, v1 = s0_in, s1_in; nrows = 16 * inner16 * outer
        row_idx = 0
        for oi in range(outer):
            for _ in range(16 * inner16):
                g0, g1 = get(mem, DST + 64 * row_idx), get(mem, DST + 64 * row_idx + 32)
                assert 0 <= g0 < (1 << 256) and g0 % p == v0
                assert 0 <= g1 < (1 << 256) and g1 % p == v1
                if g0 >= p or g1 >= p: noncanon_seen = True
                v0 = (v0 + d0) % p; v1 = (v1 + d1) % p; row_idx += 1
            if oi + 1 < outer:
                v0 = (v0 + o0) % p; v1 = (v1 + o1) % p
        if outer == 1 or inner16 >= 64:
            # Allow rare word-0 carry propagations (+3 each) on crafted non-canonical test:
            w0c = sum(1 for r_ in range(nrows) if (get(mem, DST + 64 * r_) & mask) < cert.C0 or (get(mem, DST + 64 * r_ + 32) & mask) < cert.C0)
            assert count <= cert.TBLDP1_FIX + nrows * cert.TBLDP1_ROW + 3 * (w0c + 2), (inner16, outer, count, cert.TBLDP1_FIX + nrows * cert.TBLDP1_ROW, w0c)
        result['tbld_p1'].append([inner16, outer, count])
    assert noncanon_seen, "tbld_p1 test must genuinely exercise non-canonical [p, 2^256) rows!"
    # Deterministic branch-on-carry 8x-unrolled 2nd-order finite-difference builders tbld_sq2 (<= 36+(57/4)*n) and tbld_sq01 (<= 52+(105/4)*n):
    def _run_sq2_det(mem_, dst_, v0_, d0_, s2_, n8_):
        n_ = 8 * n8_
        sum_d = sum((d0_ + r_ * s2_) % p for r_ in range(n_))
        if 2 * sum_d >= (n_ - 1) * p:
            for idx_, val_ in enumerate((v0_, d0_, s2_)): put(mem_, AB + 32 * idx_, val_)
            return run(route, 'tbld_sq2', mem_, dict(x0=dst_, x1=AB, x2=n8_, x3=64))
        vn = (v0_ + (n_ - 1) * d0_ + ((n_ - 1) * (n_ - 2) // 2) * s2_) % p
        dn = (-(d0_ + (n_ - 2) * s2_)) % p
        for idx_, val_ in enumerate((vn, dn, s2_)): put(mem_, AB + 32 * idx_, val_)
        return run(route, 'tbld_sq2', mem_, dict(x0=dst_ + 64 * (n_ - 1), x1=AB, x2=n8_, x3=(-64) & ((1 << 64) - 1)))
    def _run_sq01_det(mem_, dst_, v0_, v1_, d0_, d1_, s20_, s21_, n8_):
        n_ = 8 * n8_
        sum_d = sum(((d0_ + r_ * s20_) % p) + ((d1_ + r_ * s21_) % p) for r_ in range(n_))
        if sum_d >= (n_ - 1) * p:
            for idx_, val_ in enumerate((v0_, v1_, d0_, d1_, s20_, s21_)): put(mem_, AB + 32 * idx_, val_)
            return run(route, 'tbld_sq01', mem_, dict(x0=dst_, x1=AB, x2=n8_, x3=64))
        v0n = (v0_ + (n_ - 1) * d0_ + ((n_ - 1) * (n_ - 2) // 2) * s20_) % p
        v1n = (v1_ + (n_ - 1) * d1_ + ((n_ - 1) * (n_ - 2) // 2) * s21_) % p
        d0n = (-(d0_ + (n_ - 2) * s20_)) % p; d1n = (-(d1_ + (n_ - 2) * s21_)) % p
        for idx_, val_ in enumerate((v0n, v1n, d0n, d1n, s20_, s21_)): put(mem_, AB + 32 * idx_, val_)
        return run(route, 'tbld_sq01', mem_, dict(x0=dst_ + 64 * (n_ - 1), x1=AB, x2=n8_, x3=(-64) & ((1 << 64) - 1)))
    result['tbld_sq2'] = []; result['tbld_sq01'] = []
    for name_, v0_, d0_, s2_ in (
        ('rand_small_s2', rng.randrange(p), rng.randrange(p), (1 << 180) + 17),
        ('backward_d_lo', rng.randrange(p), 12345, (1 << 180) + 19),
        ('wrap_exact', 1234567, (p - 1234567) % p, (1 << 72) + 5),
        ('d_plus_s2_exact', 987654321, (p - ((1 << 72) + 5)) % p, (1 << 72) + 5),
    ):
        for n8 in (1, 2):
            mem = Trace(); mem.calls = None
            cnt2 = _run_sq2_det(mem, DST, v0_, d0_, s2_, n8)
            v, d = v0_, d0_
            for r_ in range(8 * n8):
                assert get(mem, DST + 64 * r_) == v and get(mem, DST + 64 * r_ + 32) == (1 << 20)
                v = (v + d) % p; d = (d + s2_) % p
            assert cnt2 <= cert.TBLDSQ2_FIX + 8 * n8 * cert.TBLDSQ2_ROW, (name_, n8, cnt2)
            result['tbld_sq2'].append([name_, n8, cnt2])
            v1_, d1_, s21_ = (v0_ + 17) % p, (d0_ + 31) % p, (s2_ + 53) % p
            if name_ == 'wrap_exact':
                v1_, d1_, s21_ = 7654321, (p - 7654321) % p, (1 << 185) + 7
            elif name_ == 'd_plus_s2_exact':
                s21_ = (1 << 185) + 7; v1_, d1_ = 135792468, (p - s21_) % p
            mem1 = Trace(); mem1.calls = None
            cnt1 = _run_sq01_det(mem1, DST, v0_, v1_, d0_, d1_, s2_, s21_, n8)
            va, da, vb, db = v0_, d0_, v1_, d1_
            for r_ in range(8 * n8):
                assert get(mem1, DST + 64 * r_) == va and get(mem1, DST + 64 * r_ + 32) == vb
                va = (va + da) % p; da = (da + s2_) % p
                vb = (vb + db) % p; db = (db + s21_) % p
            assert cnt1 <= cert.TBLDSQ01_FIX + 8 * n8 * cert.TBLDSQ01_ROW, (name_, n8, cnt1)
            result['tbld_sq01'].append([name_, n8, cnt1])
    if bank_rows is not None:
        # SHARED-T (36-FAM decode map): every shared table and private BT2_26_PRIV is built bank/sub-block
        # by the AArch64 builders (2*tbldk: E, G, F; tbld_p1: P1 (101,101,54); tbld(x4=6): fwd; tbldf/tbldf_bt1: BT FAM=34,35)
        # at production digit widths (banks up to 2^64 - 1), including seed/link words holding the row's sub-aperture address.
        xs, ys, BETA = pool['xs'], pool['ys'], pool['BETA']
        Ay = [y * y % p for y in ys]; sA = [(Ay[2 * q] + Ay[2 * q + 1]) % p for q in range(6)]
        TLO, SH3, W3, SHF, WF = cert.T_AP_LO, cert.SH3, cert.W3, cert.SHF, cert.WF
        def sub_base(fam):
            if fam < 24: return cert.P1_W01_AP_LO + (fam << 43)
            if fam < 34: return TLO + ((fam - 24) << 56)
            return 0xfc00_0000_0000_0000 + ((fam - 34) << 57)
        def bank_bounds(fam):
            lo = sub_base(fam)
            sz = (cert.P1_W0_BANK_BYTES if fam < 24 else cert.SUB_AP_64P if fam < 34 else cert.SUB_AP_BYTES)
            return lo, lo + sz
        bank_out = dict(rows=0, builds=0, tbldk=0, tbld=0, tbld_p1=0, tbld_sq01=0, tbld_sq2=0, tbldf=0, tbldf_bt1=0, banks_tested=[], seed_derefs=0)
        def compare(base, n, rb, kind, k, j, idx0, sh, mem, fam=None, inv_bits=0, lo_hi=None):
            for r in range(n):
                row_a = base + (r << rb)
                d_arg = idx0 + r
                if inv_bits:
                    b_hi = idx0 >> inv_bits; r_phys = (idx0 & ((1 << inv_bits) - 1)) + r
                    d_arg = (b_hi << inv_bits) | ((~r_phys) & ((1 << inv_bits) - 1))
                want = bank_rows(kind, k, j, d_arg, rb, sh)
                if lo_hi is not None:
                    lo_b, hi_b = lo_hi
                    assert lo_b <= row_a and row_a + (1 << rb) <= hi_b
                elif fam is not None:
                    lo_b, hi_b = bank_bounds(fam)
                    assert lo_b <= row_a and row_a + (1 << rb) <= hi_b
                lim_off = 192 if kind == 'FWD' else (1 << rb)
                for off in range(0, lim_off, 8):
                    if kind == 'BT' and off >= (40 if k == 1 else 32): continue
                    assert mem.read_strict(row_a + off) == want.get(off, 0), (kind, k, j, idx0, r, off)
                if kind in ('E', 'G', 'F'):
                    for h_ in (0, 256):
                        p0, p1 = mem.read_strict(row_a + h_ + 120), mem.read_strict(row_a + h_ + 248)
                        assert p0 == row_a + h_ and p1 == row_a + h_ + 128
                        for off in range(0, 128, 8):
                            assert mem.read_strict(p0 + off) == want.get(h_ + off, 0)
                            assert mem.read_strict(p1 + off) == want.get(h_ + 128 + off, 0)
                        bank_out['seed_derefs'] += 2
                bank_out['rows'] += 1
            bank_out['builds'] += 1
        def banks(bits): return sorted({0, 1, (1 << bits) - 1, 0x1F35A9 % (1 << bits)})
        def tbldk_once(kind, k, fam, alpha, w, sh, b, r0, n, with_offset=True):
            R = 47; lo_b, hi_b = bank_bounds(fam); mem = Trace(lo_b, hi_b); cl = cert.KCL_USED[kind][k]; c = cert.EIS[cl]
            d0 = ((b << R) if with_offset else 0) + r0
            dst = sub_base(fam) + (r0 << 9)
            for half_i in (0, 1):
                for i, v in enumerate(descriptor(c)): mem[PB + 8 * i] = v
                for i, v in enumerate(cert.ksel_ext(cl)): mem[PB - 192 + 8 * i] = v
                for j in range(6):
                    aj = alpha[6 * half_i + j]
                    put(mem, AB + 64 * j, aj * (1 << sh) % p); put(mem, AB + 64 * j + 32, aj * (d0 << sh) % p)
                cnt = run(field, 'tbldk', mem, dict(x0=dst + 256 * half_i, x1=AB, x2=n, x3=PB))
                assert cnt == 4268 + n * (487 + 6 * 43) and cnt <= cert.tbldk_count(n, cl)
            return mem, dst
        def tbldk_bank(kind, k, fam, alpha, w, sh):
            R = 47; n = 2; bs = banks(w - R); hi = (1 << R) - n
            for b, r0 in ((bs[0], 0), (bs[0], hi), (bs[-1], 0), (bs[-1], hi), (bs[2], 0)):
                mem, dst = tbldk_once(kind, k, fam, alpha, w, sh, b, r0, n)
                compare(dst, n, 9, kind, k, None, (b << R) + r0, sh, mem, fam=fam); bank_out['tbldk'] += 2
                bank_out['banks_tested'].append((kind, k, b))
        for k in range(3):
            tbldk_bank('E', k, 24 + k, [2 * pow(a, 3, p) % p for a in xs], W3[k], SH3[k])
            tbldk_bank('G', k, 27 + k, [pow(BETA, 2, p) * a * a % p for a in xs], W3[k], SH3[k])
        for k in (1, 2):
            tbldk_bank('F', k, 29 + k, [(-2 * a) % p for a in xs], WF[k], SHF[k])
        # P1: per-pool (101, 101, 54), 12 X's, 64-B rows built by non-canonical [0, 2^256) branch-on-carry 16x-unrolled tbld_p1!
        def compare_p1_nc(dst_, n_, k_, jj_, idx0_, mem_, fam_=None, inv_bits_=0, lo_hi_=None):
            lo_, hi_ = lo_hi_ if lo_hi_ is not None else bank_bounds(fam_)
            for r_ in range(n_):
                a_ = dst_ + 64 * r_
                assert lo_ <= a_ and a_ + 64 <= hi_
                idx_ = idx0_ + r_
                if inv_bits_:
                    idx_ = (idx_ & ~((1 << inv_bits_) - 1)) | ((~idx_) & ((1 << inv_bits_) - 1))
                want = bank_rows('P1', k_, jj_, idx_, 6, 0)
                w0_want = sum(want.get(8 * i_, 0) << (64 * i_) for i_ in range(4))
                w1_want = sum(want.get(32 + 8 * i_, 0) << (64 * i_) for i_ in range(4))
                w0_got = sum(mem_.read_strict(a_ + 8 * i_) << (64 * i_) for i_ in range(4))
                w1_got = sum(mem_.read_strict(a_ + 32 + 8 * i_) << (64 * i_) for i_ in range(4))
                assert 0 <= w0_got < (1 << 256) and w0_got % p == w0_want
                assert 0 <= w1_got < (1 << 256) and w1_got % p == w1_want
            bank_out['rows'] += n_; bank_out['builds'] += 1
        for jj in range(12):
            al = [2 * ys[jj] * ys[jj] % p, 2 * ys[jj] % p]
            fam0 = 2 * jj; lo0, hi0 = bank_bounds(fam0)
            for b in banks(64):
                for hi27, lo10 in ((0, 0), ((1 << 27) - 1, (1 << 10) - 16)):
                    r0 = (hi27 << 10) | lo10
                    mem = Trace(lo0, hi0); mem.calls = None
                    dval = (b << 64) + (hi27 << 128) + (lo10 << 54); stp = 1 << 54
                    dst = sub_base(fam0) + (r0 << 6)
                    cnt = _run_p1_det(mem, dst, al[0] * dval % p, al[1] * dval % p, al[0] * stp % p, al[1] * stp % p, 0, 0, 1, 1)
                    assert cnt <= cert.TBLDP1_FIX + 16 * cert.TBLDP1_ROW
                    compare_p1_nc(dst, 16, 0, jj, (b << 37) + r0, mem, fam_=fam0); bank_out['tbld_p1'] += 1
            fam1 = 2 * jj + 1; lo1, hi1 = bank_bounds(fam1)
            for b in banks(64):
                for r0 in (0, (1 << 37) - 16):
                    mem = Trace(lo1, hi1); mem.calls = None
                    dval = (b << 192) + (((~r0) & ((1 << 37) - 1)) << 155); stp = (-(1 << 155)) % p
                    dst = sub_base(fam1) + (r0 << 6)
                    cnt = _run_p1_det(mem, dst, al[0] * dval % p, al[1] * dval % p, al[0] * stp % p, al[1] * stp % p, 0, 0, 1, 1)
                    assert cnt <= cert.TBLDP1_FIX + 16 * cert.TBLDP1_ROW
                    compare_p1_nc(dst, 16, 1, jj, (b << 37) + r0, mem, fam_=fam1, inv_bits_=37); bank_out['tbld_p1'] += 1
            lo2 = cert.P1_W2_AP_LO[jj]; hi2 = lo2 + cert.P1_W2_BANK_BYTES
            for r0 in (0, (1 << 54) - 16):
                mem = Trace(lo2, hi2); mem.calls = None
                dst = lo2 + (r0 << 6)
                cnt = _run_p1_det(mem, dst, al[0] * r0 % p, al[1] * r0 % p, al[0] % p, al[1] % p, 0, 0, 1, 1)
                assert cnt <= cert.TBLDP1_FIX + 16 * cert.TBLDP1_ROW
                compare_p1_nc(dst, 16, 2, jj, r0, mem, lo_hi_=(lo2, hi2)); bank_out['tbld_p1'] += 1
        # FWD: shared windows 1 and 2, R = 48, 256-B rows (tbld, 6 variants, stride 256)
        for k in (1, 2):
            R = 48; n = 2; fam = 31 + k; lo_b, hi_b = bank_bounds(fam)
            for b in banks(WF[k] - R):
                for r0 in (0, (1 << R) - n):
                    mem = Trace(lo_b, hi_b); mem.calls = None; d0 = (b << R) + r0; sh = SHF[k]
                    al = [(-sA[1]) % p, (-sA[0]) % p, (-sA[3]) % p, (-sA[2]) % p, (-sA[5]) % p, (-sA[4]) % p]
                    for v in range(6):
                        put(mem, AB + 64 * v, al[v] * (1 << sh) % p); put(mem, AB + 64 * v + 32, al[v] * (d0 << sh) % p)
                    dst = sub_base(fam) + (r0 << 8)
                    cnt = run(route, 'tbld', mem, dict(x0=dst, x1=AB, x2=n, x3=n, x4=6, x5=256, x6=0))
                    assert cnt == 4 + 11 * 6 + 20 * 6 * n and cnt <= 120 * n + 72
                    compare(dst, n, 8, 'FWD', k, None, d0, sh, mem, fam=fam); bank_out['tbld'] += 1
        # BT: global (115, 115) in FAM 34 (tbldf), FAM 35 (bit-inverted + word 4 via tbldf_bt1!) + private BT2_26_PRIV
        for k, fam_bt in ((0, 34), (1, 35)):
            R = 51; n = 2; lo_b, hi_b = bank_bounds(fam_bt)
            for b in banks(64):
                for r0 in (0, (1 << R) - n):
                    mem = Trace(lo_b, hi_b); mem.calls = None
                    dst = sub_base(fam_bt) + (r0 << 6)
                    if k == 0:
                        dval, stp = (b << 64) + r0, 1
                        put(mem, AB, BETA * stp % p); put(mem, AB + 32, BETA * dval % p)
                        cnt = run(field, 'tbldf', mem, dict(x0=dst, x1=AB, x2=n, x3=1, x26=64))
                        assert cnt == 4 + n * (6 + 46) == cert.tbldf_count(n, 1)
                        compare(dst, n, 6, 'BT', k, None, (b << R) + r0, 0, mem, fam=fam_bt, inv_bits=0); bank_out['tbldf'] += 1
                    else:
                        r_log = (~r0) & ((1 << 51) - 1)
                        dval, stp = (b << 128) + (r_log << 205), (-(1 << 205)) % p
                        put(mem, AB, BETA * stp % p); put(mem, AB + 32, BETA * dval % p)
                        cnt = run(field, 'tbldf_bt1', mem, dict(x0=dst, x1=AB, x2=n, x3=r_log << 13))
                        assert cnt == cert.TBLDF_BT1_FIX + n * cert.TBLDF_BT1_ROW == 10 + 42 * n, cnt
                        compare(dst, n, 6, 'BT', k, None, (b << R) + r0, 0, mem, fam=fam_bt, inv_bits=51); bank_out['tbldf_bt1'] += 1
        for sb in (0, 1, (1 << 13) - 1):
            n = 2
            for r0 in (0, (1 << 13) - n):
                mem = Trace(); mem.calls = None; idx26 = (sb << 13) + r0
                dval = (sb << 192) + (r0 << 51); stp = 1 << 51
                put(mem, AB, BETA * stp % p); put(mem, AB + 32, BETA * dval % p)
                dst = (idx26 << 6)
                cnt = run(field, 'tbldf', mem, dict(x0=dst, x1=AB, x2=n, x3=1, x26=64))
                assert cnt == 4 + n * (6 + 46) == cert.tbldf_count(n, 1)
                compare(dst, n, 6, 'BT', 2, None, idx26, 0, mem); bank_out['tbldf'] += 1
        # Global SQ_01 ([0x8000..., 0x8200...), 2^64 banks x 2^51 rows) and SQ_2 ([0x8400..., 0x8800...), 2^64 banks x 2^52 rows):
        sq_bias = ((1 << 20) * cert.C0) % p
        sq_k0 = (pow(2, 52, p) - pow(2, 167, p)) % p
        sq_k1 = (pow(2, 282, p) - pow(2, 167, p)) % p
        sq_k2 = pow(2, 167, p)
        sq01_lo, sq01_hi = cert.SQ_AP_T01_LO, cert.SQ_AP_T01_LO + cert.SQ_AP_T01_BYTES
        sq2_lo, sq2_hi = cert.SQ_AP_T2_LO, cert.SQ_AP_T2_LO + cert.SQ_AP_T2_BYTES
        stp2_0 = (2 * sq_k0 * pow(2, 128, p)) % p
        stp2_1 = (2 * sq_k1 * pow(2, 128, p)) % p
        stp2_2 = (2 * sq_k2 * pow(2, 128, p)) % p
        for b in banks(64):
            for r0 in (0, (1 << 51) - 8):
                mem = Trace(sq01_lo, sq01_hi); mem.calls = None
                x_s = (r0 << 64) | b
                v0_s = (sq_k0 * x_s * x_s - sq_bias) % p; d0_s = (sq_k0 * (2 * x_s * (1 << 64) + (1 << 128))) % p
                v1_s = (sq_k1 * x_s * x_s) % p;           d1_s = (sq_k1 * (2 * x_s * (1 << 64) + (1 << 128))) % p
                dst = sq01_lo + (r0 << 6)
                cnt = _run_sq01_det(mem, dst, v0_s, v1_s, d0_s, d1_s, stp2_0, stp2_1, 1)
                assert cnt <= cert.TBLDSQ01_FIX + 8 * cert.TBLDSQ01_ROW, (b, r0, cnt)
                for off_r in range(8):
                    want = bank_rows('SQ_01', 0, None, ((r0 + off_r) << 64) | b, 6, 0)
                    for off in range(0, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                bank_out['tbld_sq01'] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1
            for r0 in (0, (1 << 52) - 8):
                mem = Trace(sq2_lo, sq2_hi); mem.calls = None
                x_s = (r0 << 64) | b
                v2_s = (sq_k2 * x_s * x_s) % p; d2_s = (sq_k2 * (2 * x_s * (1 << 64) + (1 << 128))) % p
                dst = sq2_lo + (r0 << 6)
                cnt = _run_sq2_det(mem, dst, v2_s, d2_s, stp2_2, 1)
                assert cnt <= cert.TBLDSQ2_FIX + 8 * cert.TBLDSQ2_ROW, (b, r0, cnt)
                for off_r in range(8):
                    want = bank_rows('SQ_2', 0, None, ((r0 + off_r) << 64) | b, 6, 0)
                    for off in range(0, 64, 8): assert mem.read_strict(dst + 64 * off_r + off) == want.get(off, 0)
                bank_out['tbld_sq2'] += 1; bank_out['rows'] += 8; bank_out['builds'] += 1
        # Negative control: forgetting bank ID k in SQ_01 start values breaks row equality!
        mem_sq_nc = Trace(sq01_lo, sq01_hi); mem_sq_nc.calls = None
        for idx_, val_ in enumerate(((0 - sq_bias) % p, 0, (sq_k0 * (1 << 128)) % p, (sq_k1 * (1 << 128)) % p, stp2_0, stp2_1)):
            put(mem_sq_nc, AB + 32 * idx_, val_)
        run(route, 'tbld_sq01', mem_sq_nc, dict(x0=sq01_lo, x1=AB, x2=1, x3=64))
        want_k5 = bank_rows('SQ_01', 0, None, 5, 6, 0)
        controls['sq01_bank_start_without_k_rejected'] = any(mem_sq_nc.read_strict(sq01_lo + off) != want_k5.get(off, 0) for off in range(0, 64, 8))
        # Negative control: ordinary missing load on Trace returns 0 without inserting into dict or creating write provenance!
        tr_nc = Trace(sub_base(24), sub_base(24) + cert.SUB_AP_64P)
        _pr_a = sub_base(24) + 1024
        assert _pr_a not in tr_nc and _pr_a not in tr_nc.written
        assert tr_nc[_pr_a] == 0 and _pr_a not in tr_nc and _pr_a not in tr_nc.written
        try: tr_nc.read_strict(_pr_a); load_prov_rejected = False
        except KeyError: load_prov_rejected = True
        controls['missing_load_does_not_create_provenance'] = load_prov_rejected
        # Negative control: reading outside a bounded FAM=25 bank (e.g., TLO = FAM 24) fails with bounds AssertionError!
        mem_nc, _ = tbldk_once('E', 1, 25, [2 * pow(a, 3, p) % p for a in xs], W3[1], SH3[1], 0, 0, 1)
        stripped_rejected = False
        try: mem_nc.read_strict(TLO)
        except AssertionError as _ae:
            stripped_rejected = (_ae.args == ((hex(TLO), hex(sub_base(25)), hex(sub_base(25) + cert.SUB_AP_64P)),))
        controls['stripped_fam_read_rejected'] = stripped_rejected
        # Negative control: a bank start that forgets the bank offset b 2^R yields rows that differ from the row function
        mem, dst = tbldk_once('E', 0, 24, [2 * pow(a, 3, p) % p for a in xs], W3[0], SH3[0], 5, 0, 2, with_offset=False)
        try: compare(dst, 2, 9, 'E', 0, None, 5 << 47, SH3[0], mem, fam=24); rejected = False
        except AssertionError: rejected = True
        controls['bank_start_without_offset_rejected'] = rejected
        # Per-bank start values cost six fe_mul_f (measured) plus reduction: well inside T_BANK_START
        mm = defaultdict(int); put(mm, AB, rng.randrange(p)); put(mm, AB + 32, rng.randrange(p))
        cnt_mul = run(field, 'fe_mul_f', mm, dict(x0=DST, x1=AB, x2=AB + 32, x4=cert.C0))
        assert get(mm, DST) == get(mm, AB) * get(mm, AB + 32) % p or get(mm, DST) == (get(mm, AB) * get(mm, AB + 32) % p) + p
        assert 6 * (cnt_mul + 64) <= cert.T_BANK_START // 8
        bank_out['fe_mul_f_insns'] = cnt_mul
        result['banks'] = bank_out
    assert max_stack['tbldk'] >= 2176 and all(v <= SP - STACK_LO for v in max_stack.values()), max_stack
    result['builder_stack'] = dict(interval=[hex(STACK_LO), hex(SP)], size_bytes=SP - STACK_LO, max_used_bytes=max_stack)
    assert all(controls.values()), controls
    result['negative_controls']=controls
    result['ok']=True
    result['seconds']=round(time.monotonic()-started, 3)
    return result


if __name__ == '__main__':
    root=next(p for p in (pathlib.Path(__file__).resolve().parent,pathlib.Path('/snapshot/files'),pathlib.Path.cwd()) if (p/'kernels/a64.py').is_file())
    sys.path.insert(0,str(root))
    import certificate
    print(json.dumps(check(root,certificate),sort_keys=True))
