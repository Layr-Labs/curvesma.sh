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
    PB, SP, AB, DST, SENT = 0x600000, 0x500000, 0x300000, 0x700000, 0x51515151
    rng = random.Random(20261123)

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

    def run(prog, entry, mem, regs):
        rr = dict(sp=SP, x30=SENT); rr.update(regs)
        count = a64.a64_run(*prog, entry, rr, mem, out_regs=rr, limit=200000)
        assert rr['sp'] == SP and rr['x30'] == SENT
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
    result = {'scope':'Actual expanded assembly on finite full-field rows; no production table allocation.',
              'static_tbldk_row_without_eisr3':static_row, 'tbldk':[], 'tbldf':[], 'tbld':[]}
    controls = {}

    class Trace(defaultdict):
        def __init__(self):
            super().__init__(int); self.calls=0; self.in_row=0; self.krows=0
        def instruction(self, pc, op, args, regs, ev):
            self.calls += (pc == labels['eisr3'][0])
            self.krows += (pc == rowpc)
            self.in_row += (rowpc <= pc < rowtail)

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
                    addr=DST+256*row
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
    # P1 window 4 is stored reversed: the builder starts at the top row with stride -64; same count.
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
    if bank_rows is not None:
        # SHARED-T: every shared table is built bank by bank by the UNCHANGED builders (tbldk: E, G, F; tbld: P1 and fwd;
        # tbldf: BT), each bank by its own endpoint from its own start values start_j = alpha_j ((b 2^R + r0) 2^sh) mod p
        # and step_j = alpha_j 2^sh mod p (the row of digit d is alpha_j (d 2^sh) mod p, gamma = 0 for every shared
        # window). The produced rows must equal the experiment's row function at production digit widths (banks b up to
        # 2^41, shifts up to 171), including the seed/link words, which hold the row's aperture address.
        xs, ys, BETA = pool['xs'], pool['ys'], pool['BETA']
        Ay = [y * y % p for y in ys]; sA = [(Ay[2 * q] + Ay[2 * q + 1]) % p for q in range(3)]
        TLO, SH3, W3, SHF, WF = cert.T_AP_LO, cert.SH3, cert.W3, cert.SHF, cert.WF
        bank_out = dict(rows=0, builds=0, tbldk=0, tbld=0, tbldf=0, banks_tested=[], endpoint_reads=0)
        def fam_id(kind, k, j):
            # FAM id of a window (certificate.py T_FAMIDS): E 0..2, G 3..5, P1 6+3j+k, BT 24..26, F 27,28, fwd 29,30
            ids = cert.T_FAMIDS
            return ids['E'][k] if kind == 'E' else ids['G'][k] if kind == 'G' else ids['BT'][k] if kind == 'BT' \
                else ids['F'][k - 1] if kind == 'F' else ids['FWD'][k - 1] if kind == 'FWD' else ids['P1'][3 * j + k]
        def endpoint_read(a, latch, poolreg):
            """The declared decode of fabric.md Section 2.4, as an explicit function: a load at aperture address
            a = 2^62 + (slot << 56) + off captures latch slot (a >> 56) & 63 and becomes a read request with
            destination tag 2^58 + (poolreg << 48 | latch[47:0]) and the TRANSLATED bank address 2^62 | (off mod 2^56):
            the six slot bits are the slot select the decode consumes; the bank is read where its builder wrote."""
            o = a - TLO
            assert 0 <= o < 1 << 62 and latch < 1 << 48 and 0 <= poolreg < cert.N_POOLS
            return (1 << 58) | (poolreg << 48) | latch, TLO + (o & ((1 << 56) - 1))
        def compare(base, n, rb, kind, k, j, R, b, r0, sh, mem):
            latch = (fam_id(kind, k, j) << 42) | b
            for r in range(n):
                want = bank_rows(kind, k, j, (b << R) + r0 + r, rb, sh)
                for off in range(0, 1 << rb, 8):
                    assert mem.get(base + (r << rb) + off, 0) == want.get(off, 0), (kind, k, j, b, r0, r, off)
                # read the INITIALIZED BANK STORAGE through the declared endpoint/address mapping: every slot alias
                # 2^62 + (s << 56) + row translates to the bank address 2^62 + row the builder wrote; without the
                # translation the slot-1/2/63 address is outside the populated interval [2^62, 2^62 + 2^56) (control)
                for s in (0, 1, 2, 63):
                    for off in range(0, 1 << rb, 8):
                        a = TLO + (s << 56) + ((r0 + r) << rb) + off
                        tag, t = endpoint_read(a, latch, 0)
                        assert t == base + (r << rb) + off and tag == (1 << 58) | latch, (kind, k, j, b, r0, r, s, off)
                        assert mem.get(t, 0) == want.get(off, 0), ('endpoint read', kind, k, j, b, r0, r, s, off)
                        if s:
                            assert a >= TLO + (1 << 56) and mem.get(a, 0) == 0, ('untranslated', kind, s, off)
                        bank_out['endpoint_reads'] += 1
                bank_out['rows'] += 1
            bank_out['builds'] += 1
        def banks(bits): return sorted({0, 1, (1 << bits) - 1, 0x1F35A9 % (1 << bits)})
        def tbldk_once(kind, k, alpha, w, sh, b, r0, n, with_offset=True):
            R = 48; mem = Trace(); cl = cert.KCL_USED[kind][k]; c = cert.EIS[cl]
            for i, v in enumerate(descriptor(c)): mem[PB + 8 * i] = v
            for i, v in enumerate(cert.ksel_ext(cl)): mem[PB - 192 + 8 * i] = v
            d0 = ((b << R) if with_offset else 0) + r0
            for j in range(6):
                put(mem, AB + 64 * j, alpha[j] * (1 << sh) % p); put(mem, AB + 64 * j + 32, alpha[j] * (d0 << sh) % p)
            dst = TLO + (r0 << 8)
            cnt = run(field, 'tbldk', mem, dict(x0=dst, x1=AB, x2=n, x3=PB))
            assert cnt == 4268 + n * (487 + 6 * 43) and cnt <= cert.tbldk_count(n, cl)
            return mem, dst
        def tbldk_bank(kind, k, alpha, w, sh):
            R = 48; n = 2; bs = banks(w - R); hi = (1 << R) - n
            # first and last bank at their first and last rows, and one other bank at its first rows
            for b, r0 in ((bs[0], 0), (bs[0], hi), (bs[-1], 0), (bs[-1], hi), (bs[2], 0)):
                mem, dst = tbldk_once(kind, k, alpha, w, sh, b, r0, n)
                compare(dst, n, 8, kind, k, None, R, b, r0, sh, mem); bank_out['tbldk'] += 1
                bank_out['banks_tested'].append((kind, k, b))
        for k in range(3):
            tbldk_bank('E', k, [2 * pow(a, 3, p) % p for a in xs], W3[k], SH3[k])
            tbldk_bank('G', k, [pow(BETA, 2, p) * a * a % p for a in xs], W3[k], SH3[k])
        for k in (1, 2):
            tbldk_bank('F', k, [(-2 * a) % p for a in xs], WF[k], SHF[k])
        # P1: variants (2 y^2, 2 y) of point j, 64-B rows (tbld, 2 variants, stride 64); fwd: variants (v1, v0, 0, v2), 128-B rows
        for jj in range(6):
            for k in range(3):
                R = 50; n = 2
                for b in banks(W3[k] - R):
                    for r0 in (0, (1 << R) - n):
                        mem = defaultdict(int); d0 = (b << R) + r0; sh = SH3[k]
                        al = [2 * ys[jj] * ys[jj] % p, 2 * ys[jj] % p]
                        for v in range(2):
                            put(mem, AB + 64 * v, al[v] * (1 << sh) % p); put(mem, AB + 64 * v + 32, al[v] * (d0 << sh) % p)
                        dst = TLO + (r0 << 6)
                        cnt = run(route, 'tbld', mem, dict(x0=dst, x1=AB, x2=n, x3=n, x4=2, x5=64, x6=0))
                        assert cnt == 4 + 11 * 2 + 20 * 2 * n
                        compare(dst, n, 6, 'P1', k, jj, R, b, r0, sh, mem); bank_out['tbld'] += 1
        for k in (1, 2):
            R = 49; n = 2
            for b in banks(WF[k] - R):
                for r0 in (0, (1 << R) - n):
                    mem = defaultdict(int); d0 = (b << R) + r0; sh = SHF[k]
                    al = [(-sA[1]) % p, (-sA[0]) % p, 0, (-sA[2]) % p]
                    for v in range(4):
                        put(mem, AB + 64 * v, al[v] * (1 << sh) % p); put(mem, AB + 64 * v + 32, al[v] * (d0 << sh) % p)
                    dst = TLO + (r0 << 7)
                    cnt = run(route, 'tbld', mem, dict(x0=dst, x1=AB, x2=n, x3=n, x4=4, x5=128, x6=0))
                    assert cnt == 4 + 11 * 4 + 20 * 4 * n and cnt <= 400 * n + 52
                    compare(dst, n, 7, 'FWD', k, None, R, b, r0, sh, mem); bank_out['tbld'] += 1
        # BT: tbldf, one variant, 64-B rows, value frac_e(beta d 2^sh mod p)
        for k in range(3):
            R = 50; n = 2
            for b in banks(W3[k] - R):
                for r0 in (0, (1 << R) - n):
                    mem = defaultdict(int); d0 = (b << R) + r0; sh = SH3[k]
                    put(mem, AB, BETA * (1 << sh) % p); put(mem, AB + 32, BETA * (d0 << sh) % p)
                    dst = TLO + (r0 << 6)
                    cnt = run(field, 'tbldf', mem, dict(x0=dst, x1=AB, x2=n, x3=1, x26=64))
                    assert cnt == 4 + n * (6 + 46) == cert.tbldf_count(n, 1)
                    compare(dst, n, 6, 'BT', k, None, R, b, r0, sh, mem); bank_out['tbldf'] += 1
        # the per-bank start values cost six fe_mul_f (measured) plus the reduction of the shifted digit: well inside T_BANK_START
        mm = defaultdict(int); put(mm, AB, rng.randrange(p)); put(mm, AB + 32, rng.randrange(p))
        cnt_mul = run(field, 'fe_mul_f', mm, dict(x0=DST, x1=AB, x2=AB + 32, x4=cert.C0))
        assert get(mm, DST) == get(mm, AB) * get(mm, AB + 32) % p or get(mm, DST) == (get(mm, AB) * get(mm, AB + 32) % p) + p
        assert 6 * (cnt_mul + 64) <= cert.T_BANK_START // 8
        bank_out['fe_mul_f_insns'] = cnt_mul
        # negative control: a bank start that forgets the bank offset b 2^R yields rows that differ from the row function
        mem, dst = tbldk_once('E', 0, [2 * pow(a, 3, p) % p for a in xs], W3[0], SH3[0], 5, 0, 2, with_offset=False)
        try: compare(dst, 2, 8, 'E', 0, None, 54, 5, 0, SH3[0], mem); rejected = False
        except AssertionError: rejected = True
        controls['bank_start_without_offset_rejected'] = rejected
        # CROSS-POOL ROUTING/SETUP (fabric.md 2.4, callbacks.md "Table banks" steps 1-2): a bank's endpoint index is
        # 2^58 + (pool << 48 | FAM << 42 | bank) -- pool (14 bits), FAM (6) and bank (< 2^42) in disjoint fields -- and
        # its rows are functions of its own pool's sextuple (the controller sends each bank its pool's six points; the
        # builders' alphas and starts come from them). The 144-leaf run uses one pool; this check builds the same
        # (FAM, bank) from two pools' setups with the UNCHANGED builders and reads both through the declared endpoint
        # decode (endpoint_read), expecting each pool's rows from this file's own reduction()/field formulas -- not the
        # aperture model's row function. BT's rows do not depend on the pool (alpha = BETA), so its per-pool copies are
        # identical; every pool-dependent family differs between the two setups.
        xs2 = [(x + 17 * (i + 1)) % p for i, x in enumerate(xs)]
        ys2 = [(y + 19 * (i + 1)) % p for i, y in enumerate(ys)]
        Ay2 = [y * y % p for y in ys2]; sA2 = [(Ay2[2 * q] + Ay2[2 * q + 1]) % p for q in range(3)]
        KO = (0, 40, 80, 128, 168, 208)
        def xp_rows(kind, k, j, d, sh, P, sA_):
            w = {}
            def pw(o, v, n=4):
                for i in range(n): w[o + 8 * i] = (v >> (64 * i)) & mask
            if kind in ('E', 'G', 'F'):
                c = cert.EIS[cert.KCL_USED[kind][k]]
                for jj in range(6):
                    a = P['xs'][jj]
                    val = ((2 * a * a * a) if kind == 'E' else (pow(BETA, 2, p) * a * a) if kind == 'G' else (-2 * a)) * (d << sh) % p
                    c1, c2 = reduction(c, val)
                    pw(KO[jj], c1 & ((1 << 192) - 1), 3); pw(KO[jj] + 24, c2, 2)
                ad = TLO | ((d & ((1 << 48) - 1)) << 8); w[120] = ad; w[248] = ad + 128
            elif kind == 'P1':
                pw(0, 2 * P['ys'][j] * P['ys'][j] * (d << sh) % p); pw(32, 2 * P['ys'][j] * (d << sh) % p)
            elif kind == 'FWD':
                v = [(-sA_[q] * (d << sh)) % p for q in range(3)]
                pw(0, v[1]); pw(32, v[0]); pw(96, v[2])
            else:
                v = BETA * (d << sh) % p; pw(0, v + ((v * cert.C0 + (1 << 255)) >> 256))
            return w
        cross = dict(pools=(0, 1), rows=0, reads=0, builds=0, pool_dependent_rows_differ=0, pool_independent_rows=0)
        XP = (('E', 0, None, 48, 8, SH3[0], W3[0]), ('G', 1, None, 48, 8, SH3[1], W3[1]), ('F', 1, None, 48, 8, SHF[1], WF[1]),
              ('P1', 0, 0, 50, 6, SH3[0], W3[0]), ('FWD', 1, None, 49, 7, SHF[1], WF[1]), ('BT', 0, None, 50, 6, SH3[0], W3[0]))
        pool_rows = {}
        for q, P, sA_ in ((0, dict(xs=xs, ys=ys), sA), (1, dict(xs=xs2, ys=ys2), sA2)):
            for kind, k, j, R, rb, sh, w_ in XP:
                fam = fam_id(kind, k, j)
                for b in banks(w_ - R):
                    if kind in ('E', 'G', 'F'):
                        al = [2 * pow(a, 3, p) % p for a in P['xs']] if kind == 'E' else \
                             ([pow(BETA, 2, p) * a * a % p for a in P['xs']] if kind == 'G' else [(-2 * a) % p for a in P['xs']])
                        mem, dst = tbldk_once(kind, k, al, w_, sh, b, 0, 2)
                    else:
                        mem = defaultdict(int); d0 = b << R
                        if kind == 'P1':
                            al = [2 * P['ys'][j] * P['ys'][j] % p, 2 * P['ys'][j] % p]
                            for v_ in range(2):
                                put(mem, AB + 64 * v_, al[v_] * (1 << sh) % p); put(mem, AB + 64 * v_ + 32, al[v_] * (d0 << sh) % p)
                            dst = TLO; cnt = run(route, 'tbld', mem, dict(x0=dst, x1=AB, x2=2, x3=2, x4=2, x5=64, x6=0))
                            assert cnt == 4 + 11 * 2 + 20 * 2 * 2
                        elif kind == 'FWD':
                            al = [(-sA_[1]) % p, (-sA_[0]) % p, 0, (-sA_[2]) % p]
                            for v_ in range(4):
                                put(mem, AB + 64 * v_, al[v_] * (1 << sh) % p); put(mem, AB + 64 * v_ + 32, al[v_] * (d0 << sh) % p)
                            dst = TLO; cnt = run(route, 'tbld', mem, dict(x0=dst, x1=AB, x2=2, x3=2, x4=4, x5=128, x6=0))
                            assert cnt == 4 + 11 * 4 + 20 * 4 * 2 and cnt <= 400 * 2 + 52
                        else:
                            put(mem, AB, BETA * (1 << sh) % p); put(mem, AB + 32, BETA * (d0 << sh) % p)
                            dst = TLO; cnt = run(field, 'tbldf', mem, dict(x0=dst, x1=AB, x2=2, x3=1, x26=64))
                            assert cnt == 4 + 2 * (6 + 46)
                    cross['builds'] += 1
                    for r_ in range(2):
                        want = xp_rows(kind, k, j, (b << R) + r_, sh, P, sA_)
                        for off in range(0, 1 << rb, 8):
                            assert mem.get(dst + (r_ << rb) + off, 0) == want.get(off, 0), ('cross-pool build', q, kind, b, r_, off)
                        a0 = TLO + (2 << 56) + (r_ << rb)
                        tag, _t = endpoint_read(a0, (fam << 42) | b, q)
                        assert tag == (1 << 58) | (q << 48) | (fam << 42) | b
                        for off in range(0, 1 << rb, 8):
                            _tag, t = endpoint_read(a0 + off, (fam << 42) | b, q)
                            assert t == dst + (r_ << rb) + off and mem.get(t, 0) == want.get(off, 0), ('cross-pool read', q, kind, b, r_, off)
                            cross['reads'] += 1
                        cross['rows'] += 1
                        pool_rows[(q, kind, b, r_)] = {off: mem.get(dst + (r_ << rb) + off, 0) for off in range(0, 1 << rb, 8)}
        for kind, k, j, R, rb, sh, w_ in XP:
            for b in banks(w_ - R):
                for r_ in range(2):
                    w0, w1 = pool_rows[(0, kind, b, r_)], pool_rows[(1, kind, b, r_)]
                    if kind == 'BT' or (b == 0 and r_ == 0):
                        # pool-independent rows: BT (alpha = BETA) and digit 0 (the zero row every alpha maps to 0)
                        assert w0 == w1, (kind, b, r_); cross['pool_independent_rows'] += 1
                    else:
                        assert any(w0.get(o_, 0) != w1.get(o_, 0) for o_ in range(0, 1 << rb, 8)), (kind, b, r_)
                        cross['pool_dependent_rows_differ'] += 1
        # the endpoint encoding itself: distinct triples name distinct tags below 2^63; the retired
        # pool << 42 | FAM << 36 | bank of the parent round named its (1,0,0) and this encoding's (0,1,0)
        # identically (2^58 + 2^42, its bank field below 2^42 overlapping FAM << 36) and is rejected
        tn = lambda q, f, b_: (1 << 58) | (q << 48) | (f << 42) | b_
        to = lambda q, f, b_: (1 << 58) | (q << 42) | (f << 36) | b_
        assert len({tn(q, f, b_) for q in (0, 1, cert.N_POOLS - 1) for f in (0, 6, 30, 63) for b_ in (0, 1, (1 << 42) - 1)}) == 36
        assert all(tn(q, f, b_) < 1 << 63 for q in (0, cert.N_POOLS - 1) for f in (0, 63) for b_ in (0, (1 << 42) - 1))
        controls['retired_endpoint_encoding_alias_rejected'] = (to(1, 0, 0) == tn(0, 1, 0) and tn(1, 0, 0) != tn(0, 1, 0))
        controls['untranslated_slot_outside_built_interval'] = bank_out['endpoint_reads'] > 0
        cross['ok'] = True
        bank_out['cross_pool'] = cross
        result['banks'] = bank_out
    result['negative_controls']=controls
    result['ok']=True
    result['seconds']=round(time.monotonic()-started, 3)
    return result


if __name__ == '__main__':
    root=next(p for p in (pathlib.Path(__file__).resolve().parent,pathlib.Path('/snapshot/files'),pathlib.Path.cwd()) if (p/'kernels/a64.py').is_file())
    sys.path.insert(0,str(root))
    import certificate
    print(json.dumps(check(root,certificate),sort_keys=True))
