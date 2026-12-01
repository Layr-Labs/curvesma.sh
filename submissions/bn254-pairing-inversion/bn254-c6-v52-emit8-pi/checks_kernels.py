import checks_algebra as checks_algebra
import checks_pt_aux as checks_pt_aux
import ledger
import ledger_tables
'---- from audit_bn_cm ----'
A__au = 'n_nonprim_in'
import json, math as l, sys, time
from pathlib import Path
A = Path(__file__).resolve().parent
i_au = A / 'files' if (A / 'files' / 'declared.json').is_file() else A
if str(i_au) not in sys.path:
	sys.path.insert(0, str(i_au))
import os
_M64 = (1 << 64) - 1
_S64 = 1 << 63
_STOP = 3735879680

def _ps(klines, seg, gmac=False):
	ins = []
	on = False
	macs = {}
	cm = None
	rp = None
	for ln in klines:
		st = ln.split('//', 1)[0].strip()
		if ln.strip().startswith('//@seg '):
			snm = ln.strip().split()[1]
			on = snm in seg if isinstance(seg, (tuple, list, set)) else snm == seg
			continue
		if ln.strip().startswith('//@end'):
			on = False
			continue
		if not st or st.startswith('.arch') or (not on and (not gmac)):
			continue
		if st.startswith('.macro '):
			p0 = st[7:].split(None, 1)
			cm = (p0[0], [x.strip() for x in p0[1].split(',')] if len(p0) > 1 else [], [])
			continue
		if st == '.endm':
			macs[cm[0]] = (cm[1], cm[2])
			cm = None
			continue
		if cm is not None:
			cm[2].append(st)
			continue
		if not on:
			continue
		if st.startswith('.rept '):
			rp = (int(st.split()[1]), [])
			continue
		if st == '.endr':
			ins.extend(rp[1] * rp[0])
			rp = None
			continue
		dst = rp[1] if rp is not None else ins

		def _xp(q):
			o = []
			for s0 in q:
				tk = s0.split(None, 1)
				if tk[0] in macs:
					ag, bd = macs[tk[0]]
					vs = [x.strip() for x in tk[1].split(',')] if len(tk) > 1 else []
					sb = []
					for bl in bd:
						x0 = bl
						for a0, v0 in zip(ag, vs):
							x0 = x0.replace('\\' + a0 + '\\()', v0).replace('\\' + a0, v0)
						if '#(' in x0:
							i0 = x0.index('#(')
							j0 = x0.index(')', i0)
							e0 = x0[i0 + 2:j0].split('+')
							x0 = x0[:i0] + '#' + str(int(e0[0]) + int(e0[1])) + x0[j0 + 1:]
						sb.append(x0)
					o.extend(_xp(sb))
				else:
					o.append(s0)
			return o
		dst.extend(_xp([st]))
	lb = {}
	cl = []
	nlb = {}
	for ln in ins:
		if ln.endswith(':'):
			k_ = ln[:-1]
			if k_.isdigit():
				nlb.setdefault(k_, []).append(len(cl))
			else:
				lb[k_] = len(cl)
		else:
			cl.append(ln)
	for i_, ln in enumerate(cl):
		for d_ in ('1', '2'):
			if ln.endswith(' ' + d_ + 'f') or ln.endswith(',' + d_ + 'f'):
				tgt = next((p_ for p_ in nlb[d_] if p_ > i_))
				kn = f'__n{d_}_{tgt}'
				lb[kn] = tgt
				cl[i_] = ln[:-2] + kn
	return (cl, lb)

def _ru(ins, lb, r0, mem, mx=500000, bmem=None, pc0=0, pc_ge=None, rmem=None, dec=None, ret_ok=False):
	import re
	R = [0] * 33
	R[30] = _STOP
	for k0, v0 in r0.items():
		R[k0] = v0 & _M64
	Z = N0 = C0 = 0
	pc = pc0
	ops = lops = 0
	rt_hit = False
	if dec is None:
		rxs = re.compile(',(?![^\\[]*\\])').split
		dec = [(ln.split(None, 1)[0], [x.strip() for x in rxs(ln.split(None, 1)[1])] if ' ' in ln else [], ln) for ln in ins]
	n_i = len(dec)
	rg = lambda t: 31 if t == 'sp' else 32 if t in ('xzr', 'wzr') else int(t[1:])
	gr = lambda t: 0 if t in ('xzr', 'wzr') else R[rg(t)] & 4294967295 if t[0] == 'w' else R[rg(t)]

	def sr(t, v0):
		if t not in ('xzr', 'wzr'):
			R[rg(t)] = v0 & 4294967295 if t[0] == 'w' else v0 & _M64
	im = lambda t: int(t.lstrip('#'), 0)
	rd = (lambda ad: mem[ad] if ad in mem else rmem.get(ad, 0)) if rmem is not None else lambda ad: mem.get(ad, 0)
	while pc < n_i:
		ops += 1
		if pc_ge is not None and pc >= pc_ge:
			lops += 1
		if ops > mx:
			raise RuntimeError('emu timeout')
		op, a0, ln = dec[pc]
		pc += 1
		if op == 'ret':
			tgt = R[30] if not a0 else R[rg(a0[0])]
			if tgt == _STOP:
				rt_hit = True
				break
			pc = tgt
			continue
		if op == 'mov':
			sr(a0[0], im(a0[1]) if a0[1][0] == '#' else gr(a0[1]))
		elif op == 'ld64b':
			rt = rg(a0[0])
			rn = rg(a0[1][1:-1])
			ad = R[rn]
			assert ad % 64 == 0 and rt % 2 == 0 and (rt <= 22) and (not rt <= rn < rt + 8)
			for k0 in range(8):
				R[rt + k0] = rd(ad + 8 * k0)
		elif op == 'st64b':
			rt = rg(a0[0])
			rn = rg(a0[1][1:-1])
			ad = R[rn]
			assert ad % 64 == 0 and rt % 2 == 0 and (rt <= 22) and (not rt <= rn < rt + 8)
			for k0 in range(8):
				mem[ad + 8 * k0] = R[rt + k0]
		elif op in ('ldr', 'str'):
			pi = len(a0) == 3 and a0[2][0] == '#'
			pp = [x.strip() for x in a0[1][1:-1].split(',')]
			if len(pp) == 1:
				ad = R[rg(pp[0])]
			elif len(pp) == 2:
				ad = R[rg(pp[0])] + (im(pp[1]) if pp[1][0] == '#' else R[rg(pp[1])]) & _M64
			else:
				ad = R[rg(pp[0])] + (R[rg(pp[1])] << int(pp[2].split('#')[1])) & _M64
			if op == 'ldr':
				sr(a0[0], rd(ad))
			else:
				mem[ad] = gr(a0[0])
			if pi:
				r1 = rg(pp[0])
				R[r1] = R[r1] + im(a0[2]) & _M64
		elif op in ('ldp', 'stp'):
			pi = len(a0) == 4 and a0[3][0] == '#'
			pp = [x.strip() for x in a0[2][1:-1].split(',')]
			ad = R[rg(pp[0])] + (im(pp[1]) if len(pp) > 1 else 0) & _M64
			if op == 'ldp':
				sr(a0[0], rd(ad))
				sr(a0[1], rd(ad + 8))
			else:
				mem[ad] = gr(a0[0])
				mem[ad + 8] = gr(a0[1])
			if pi:
				r1 = rg(pp[0])
				R[r1] = R[r1] + im(a0[3]) & _M64
		elif op == 'ldadd':
			ad = R[rg(a0[2][1:-1])]
			ov = rd(ad)
			mem[ad] = ov + gr(a0[0]) & _M64
			sr(a0[1], ov)
		elif op == 'bfi':
			lsb = im(a0[2])
			msk = (1 << im(a0[3])) - 1
			sr(a0[0], gr(a0[0]) & ~(msk << lsb) | (gr(a0[1]) & msk) << lsb)
		elif op == 'blr':
			R[30] = pc
			pc = R[rg(a0[0])]
		elif op in ('add', 'adds', 'sub', 'subs', 'adc', 'adcs', 'sbc', 'sbcs'):
			w32 = a0[0][0] == 'w'
			mk_ = 4294967295 if w32 else _M64
			sg_ = 1 << 31 if w32 else _S64
			x0 = gr(a0[1])
			y0 = im(a0[2]) if a0[2][0] == '#' else gr(a0[2])
			if len(a0) == 4 and a0[3].startswith('lsl'):
				y0 = y0 << int(a0[3].split('#')[1]) & mk_
			if op[0] == 'a':
				r1 = x0 + y0 + (C0 if op[1] == 'd' and op[2] == 'c' else 0)
			else:
				bw = 0 if op[1] == 'u' else 1 - C0
				r1 = x0 - y0 - bw
			res = r1 & mk_
			if op.endswith('s'):
				C0 = int(r1 > mk_) if op[0] == 'a' else int(x0 >= y0 + bw)
				Z = int(res == 0)
				N0 = int(res >= sg_)
			sr(a0[0], res)
		elif op in ('cmp', 'cmn'):
			w32 = a0[0][0] == 'w'
			mk_ = 4294967295 if w32 else _M64
			sg_ = 1 << 31 if w32 else _S64
			x0 = gr(a0[0])
			y0 = im(a0[1]) if a0[1][0] == '#' else gr(a0[1])
			if op == 'cmp':
				r1 = x0 - y0
				C0 = int(x0 >= y0)
			else:
				r1 = x0 + y0
				C0 = int(r1 > mk_)
			res = r1 & mk_
			Z = int(res == 0)
			N0 = int(res >= sg_)
		elif op == 'csel':
			cnd = a0[3]
			sr(a0[0], gr(a0[1]) if (C0 == 1 if cnd == 'hs' else C0 == 0 if cnd == 'lo' else Z == 1 if cnd == 'eq' else Z == 0) else gr(a0[2]))
		elif op == 'and':
			y0 = ~int(a0[2][2:], 0) & _M64 if a0[2].startswith('#~') else im(a0[2]) if a0[2][0] == '#' else gr(a0[2])
			sr(a0[0], gr(a0[1]) & y0)
		elif op == 'orr':
			y0 = im(a0[2]) if a0[2][0] == '#' else gr(a0[2])
			if len(a0) == 4 and a0[3].startswith('lsl'):
				y0 = y0 << int(a0[3].split('#')[1]) & _M64
			sr(a0[0], gr(a0[1]) | y0)
		elif op == 'eor':
			sr(a0[0], gr(a0[1]) ^ gr(a0[2]))
		elif op == 'lsr':
			sr(a0[0], gr(a0[1]) >> ((im(a0[2]) if a0[2][0] == '#' else gr(a0[2])) & 63))
		elif op == 'staddb':
			ad = R[rg(a0[1][1:-1])]
			bmem[ad] = bmem.get(ad, 0) + gr(a0[0]) & 255
		elif op == 'mul':
			sr(a0[0], gr(a0[1]) * gr(a0[2]) & _M64)
		elif op == 'umulh':
			sr(a0[0], gr(a0[1]) * gr(a0[2]) >> 64)
		elif op == 'b':
			pc = lb[a0[0]]
		elif op == 'cbz':
			if gr(a0[0]) == 0:
				pc = lb[a0[1]]
		elif op == 'cbnz':
			if gr(a0[0]) != 0:
				pc = lb[a0[1]]
		elif op == 'tbnz':
			if gr(a0[0]) >> im(a0[1]) & 1:
				pc = lb[a0[2]]
		elif op == 'cset':
			cnd = a0[1]
			sr(a0[0], int(C0 == 1 if cnd == 'hs' else C0 == 0 if cnd == 'lo' else Z == 1 if cnd == 'eq' else Z == 0))
		elif op.startswith('b.'):
			cc = op[2:]
			if C0 == 0 if cc == 'lo' else C0 == 1 if cc == 'hs' else C0 == 1 and Z == 0 if cc == 'hi' else Z == 1 if cc == 'eq' else Z == 0 if cc == 'ne' else N0 == 0:
				pc = lb[a0[0]]
		else:
			raise RuntimeError(f'unhandled op {ln}')
	ot = lops if pc_ge is not None else ops
	return (R, mem, ot, rt_hit) if ret_ok else (R, mem, ot)

def verify_s3a_c6_and_sectors(kpath):
	import random, re, math
	from fractions import Fraction as Fr
	pass
	M64 = _M64
	STOP_PC = _STOP
	kraw = checks_pt_aux.ko(kpath).read()
	klines = kraw.splitlines()
	ps = lambda p, s: _ps(klines, s)
	ru = _ru
	rng = random.Random(20261129)
	errs = 0
	pv = 1009
	r0v = 373
	pr = 17
	Nc = 128
	i1, l1 = ps(kpath, 'list_p1')
	i2, l2 = ps(kpath, 'list_b1_p2')
	CB, TB, BB, PB, OB = (65536, 131072, 196608, 262144, 1048576)
	mm = {}
	_, mm, o1 = ru(i1, l1, {7: pr, 12: CB, 13: TB, 14: TB + 8 * Nc, 20: r0v, 21: pv, 22: 1}, mm)
	er = []
	ec = {}
	cu = pr
	for k0 in range(Nc):
		cu = (cu + r0v) % pv
		er.append(cu)
		ec[cu] = ec.get(cu, 0) + 1
	for k0 in range(Nc):
		errs += mm.get(TB + 8 * k0) != er[k0]
	for rv, cv in ec.items():
		errs += mm.get(CB + 8 * rv) != cv
	bo = [rng.randrange(1, 1 << 52) for _ in range(Nc)]
	bo[0] = (1 << 49) - 1
	bo[1] = (1 << 52) - 1
	for k0, v0 in enumerate(bo):
		mm[BB + 8 * k0] = v0
	co = OB
	st = {}
	for rv in range(pv):
		st[rv] = co
		mm[PB + 8 * rv] = co
		co += 8 * mm.get(CB + 8 * rv, 0)
	_, mm, o2 = ru(i2, l2, {19: TB, 20: BB, 21: TB + 8 * Nc, 22: 8, 25: PB}, mm)
	eb = {}
	for rv, bv in zip(er, bo):
		eb.setdefault(rv, []).append(bv)
	for rv, ls in eb.items():
		errs += [mm.get(st[rv] + 8 * k0) for k0 in range(len(ls))] != ls
	b2_rates = {}
	b2_e2e_ok = True
	r_b2_max = 0.0
	i4, l4 = ps(kpath, 'bcast_ls64')
	SB0, DB0 = (6291456, 7340032)
	for k0 in range(128):
		mm[SB0 + 8 * k0] = rng.randrange(1 << 64)
	_, mm, o4 = ru(i4, l4, {19: SB0, 20: DB0, 21: SB0 + 1024}, mm)
	for k0 in range(128):
		errs += mm.get(DB0 + 8 * k0) != mm.get(SB0 + 8 * k0)
	i5, l5 = ps(kpath, ('b1_row_sec', 'delta_b1_copy'))
	cpc = l5['delta_b1_copy']
	epc = l5['seg_b1_row_sec']
	DTB, RBASE, OBUF = (8388608, 9437184, 10485760)
	nr5 = 16
	m5 = {}
	ex5 = []
	for k0 in range(nr5):
		so = k0 * 1024
		nb = rng.randrange(1, 4) * 256
		eo = so + nb
		m5[DTB + 16 * k0] = so
		m5[DTB + 16 * k0 + 8] = eo
		for w0 in range(0, nb, 8):
			v5 = rng.randrange(1 << 64)
			m5[RBASE + so + w0] = v5
			ex5.append(v5)
	R5, m5, o5 = ru(i5, l5, {19: DTB, 24: RBASE, 21: nr5, 22: cpc, 25: OBUF}, m5, pc0=epc, pc_ge=epc)
	got5 = [m5.get(OBUF + 8 * k0) for k0 in range(len(ex5))]
	clob_ok = True
	for sgn_ in ('b1_copy', 'b1_flush', 'delta_b1_copy'):
		m_ = re.search(f'//@seg {sgn_}\\n(.*?)//@end', kraw, re.S)
		regs_ = {int(t_) for t_ in re.findall('\\b[xw](\\d+)\\b', m_.group(1))}
		clob_ok &= regs_.isdisjoint({19, 21, 22, 23, 24})
	i5_bad = ['ret' if ln == 'ret x23' else ln for ln in i5]
	neg_caught = False
	try:
		ru(i5_bad, l5, {19: DTB, 24: RBASE, 21: nr5, 22: cpc, 25: OBUF}, dict(m5), mx=20000, pc0=epc)
	except RuntimeError:
		neg_caught = True
	brs_ok = got5 == ex5 and R5[21] == 0 and (R5[30] == l5['.Lbrs'] + 4) and (R5[30] != STOP_PC) and (R5[23] == STOP_PC) and (o5 == 6 * nr5 + 2) and clob_ok and neg_caught
	errs += not brs_ok
	r_brs = (o5 - 2) / nr5
	i_iv, l_iv = ps(kpath, 'inv64_odd')
	iv_err = 0
	iv_x3 = 0
	for x0_ in [1, 3, 5, 7, (1 << 64) - 1] + [rng.randrange(1 << 64) | 1 for _ in range(32)]:
		Riv, _, oiv = ru(i_iv, l_iv, {0: x0_}, {})
		iv_err += (x0_ * Riv[1] & M64 != 1) + (oiv != 21)
		if x0_ == 3:
			iv_x3 = Riv[1]
	errs += iv_err + (iv_x3 != 12297829382473034411)
	i7, l7 = ps(kpath, 'emit9_step1')
	errs += len(i7) != 7
	AT, B0, B1, B2, PT0, EP0, RVB = (1048576, 2097152, 2162688, 2228224, 3145728, 4194304, 1 << 48)
	m7 = {}
	for s0 in range(8):
		m7[PT0 + 8 * s0] = EP0 + s0 * 32768 + 24
	am = [(1, B0), (2, B1), (3, B2), (1, B0), (0, B0)]
	for k0, (sn0, bp0) in enumerate(am):
		m7[AT + 16 * k0] = PT0 + 8 * sn0
		m7[AT + 16 * k0 + 8] = bp0
	bm = [11, 22, 0, 44, 55]
	for k0 in range(5):
		m7[B0 + 8 * k0] = RVB + bm[k0]
		m7[B1 + 8 * k0] = RVB + bm[(k0 + 1) % 5]
		m7[B2 + 8 * k0] = RVB + bm[(k0 + 2) % 5]
	R7 = {1: 8, 2: AT, 5: 0, 26: 16, 27: 1}
	ex7 = {s0: [] for s0 in range(8)}
	for k0 in range(5):
		sn0, bp0 = am[k0]
		bv0 = m7[bp0 + 8 * k0]
		ex7[sn0].append(bv0)
		R7, m7, o7 = ru(i7, l7, {1: 8, 2: R7[2], 5: R7[5], 26: 16, 27: 1}, m7)
		errs += o7 != 7
	for s0 in range(8):
		stp = EP0 + s0 * 32768 + 24
		cn = (m7[PT0 + 8 * s0] - stp) // 8
		errs += [m7[stp + 8 * k0] for k0 in range(cn)] != ex7[s0]
	dat = ledger.load_data()
	t4 = dat['t4_geom']
	ez = t4['EMB_ZK']
	U6 = []
	for um in t4['UMATS']:
		v0 = [um[r0][0] for r0 in range(6)]
		U6.append([sum((v0[k0] * ez[pl][k0][0] for k0 in range(6))) ** 2 + sum((v0[k0] * ez[pl][k0][1] for k0 in range(6))) ** 2 for pl in range(3)])
	Cf = [[Fr(x).limit_denominator(10 ** 9) - 1 for x in u] for u in U6]
	Cflt = [[float(x) for x in row] for row in Cf]

	def cl(P0, g0):
		o0 = []
		n0 = len(P0)
		fv = [g0[0] * p0[0] + g0[1] * p0[1] + g0[2] * p0[2] for p0 in P0]
		for i0 in range(n0):
			p1, p2, a1, b1 = (P0[i0], P0[(i0 + 1) % n0], fv[i0], fv[(i0 + 1) % n0])
			if a1 >= 0:
				o0.append(p1)
			if a1 * b1 < 0:
				s0 = a1 / (a1 - b1)
				o0.append((p1[0] + s0 * (p2[0] - p1[0]), p1[1] + s0 * (p2[1] - p1[1]), p1[2] + s0 * (p2[2] - p1[2])))
		return o0

	def ar(P0):
		return abs(sum((P0[i0][0] * P0[i0 - 1][1] - P0[i0 - 1][0] * P0[i0][1] for i0 in range(len(P0))))) if len(P0) > 2 else Fr(0)
	T0 = [(Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(0), Fr(1))]

	def frot(ui, sh):
		tg = [U6[ui][(j0 - sh) % 3] for j0 in (0, 1, 2)]
		return min(range(6), key=lambda vi: max((abs(U6[vi][j0] - tg[j0]) for j0 in (0, 1, 2))))

	def bsec(cuts):
		iv = [(None, cuts[0])] + [(cuts[i0], cuts[i0 + 1]) for i0 in range(len(cuts) - 1)] + [(cuts[-1], None)]
		secs = []
		tot = Fr(0)
		for cr in range(3):
			c1, c2 = ((cr + 1) % 3, (cr + 2) % 3)
			g1 = [0, 0, 0]
			g1[cr] = 1
			g1[c1] = -1
			g2 = [0, 0, 0]
			g2[cr] = 1
			g2[c2] = -1
			Fc = cl(cl(T0, g1), g2)
			u3, u5 = (frot(3, cr), frot(5, cr))
			for l3, h3 in iv:
				P3 = Fc
				if l3 is not None:
					P3 = cl(P3, [Cf[u3][m0] - l3 for m0 in (0, 1, 2)])
				if h3 is not None:
					P3 = cl(P3, [h3 - Cf[u3][m0] for m0 in (0, 1, 2)])
				if len(P3) < 3:
					continue
				for l5, h5 in iv:
					P0 = P3
					if l5 is not None:
						P0 = cl(P0, [Cf[u5][m0] - l5 for m0 in (0, 1, 2)])
					if h5 is not None:
						P0 = cl(P0, [h5 - Cf[u5][m0] for m0 in (0, 1, 2)])
					a2 = ar(P0)
					if a2 > 0:
						tot += a2
						Mk = [float(max((Cf[k0][0] * v[0] + Cf[k0][1] * v[1] + Cf[k0][2] * v[2] for v in P0))) + 1e-09 for k0 in range(6)]
						secs.append((float(a2), Mk, cr, float(l3) if l3 is not None else -1000000000.0, float(h3) if h3 is not None else 1000000000.0, float(l5) if l5 is not None else -1000000000.0, float(h5) if h5 is not None else 1000000000.0))
		return (secs, tot)
	cuts8 = [Fr(c_, 100) for c_ in (-56, -46, -36, -27, -18, -9, 0, 12, 26, 45, 70)]
	cuts2 = [Fr(-15, 100)]
	secs8, tot8 = bsec(cuts8)
	secs2, tot2 = bsec(cuts2)
	nsec8 = len(secs8)
	nsec2 = len(secs2)
	QA, SH = (ledger.QA_MAX, 0.455)
	SH0, SH1, sh3 = (SH, QA - SH, SH ** 3)
	Fq = lambda q: q ** 3 / 3.0 - 0.75 * q ** 4 + 0.6 * q ** 5 - q ** 6 / 6.0
	inv_I = 1.0 / (0.15 ** 3 + 3.0 / QA ** 3 * (Fq(QA) - Fq(0.15)))
	f8 = [(s[0], s[1][0], s[1][1], s[1][2], s[1][3], s[1][4], s[1][5]) for s in secs8]
	f2 = [(s[0], s[1][0], s[1][1], s[1][2], s[1][3], s[1][4], s[1][5]) for s in secs2]

	def mk_bn(fs):
		pms = [sum((1 << k for k in range(6) if q[1 + k] > 0.0)) for q in fs]
		out = []
		for m in range(64):
			row = []
			for q, pm in zip(fs, pms):
				if m & ~pm:
					continue
				lq = [(k, -1.0 / q[1 + k]) for k in range(6) if m >> k & 1]
				hq = [(k, -1.0 / q[1 + k]) for k in range(6) if not m >> k & 1 and q[1 + k] < 0.0]
				row.append((q[0], len(lq), lq[0][0] if lq else 0, lq[0][1] if lq else 0.0, lq[1][0] if len(lq) > 1 else 0, lq[1][1] if len(lq) > 1 else 0.0, lq[2:] if len(lq) > 2 else (), len(hq), hq[0][0] if hq else 0, hq[0][1] if hq else 0.0, hq[1][0] if len(hq) > 1 else 0, hq[1][1] if len(hq) > 1 else 0.0, hq[2:] if len(hq) > 2 else ()))
			out.append(row)
		return out
	b8 = mk_bn(f8)
	b2 = mk_bn(f2)
	C00, C01, C02 = Cflt[0]
	C10, C11, C12 = Cflt[1]
	C20, C21, C22 = Cflt[2]
	C30, C31, C32 = Cflt[3]
	C40, C41, C42 = Cflt[4]
	C50, C51, C52 = Cflt[5]
	_ceil = math.ceil
	_floor = math.floor

	def evs(cs, m, qc, bn, i0, d0, i1, d1, sc):
		vp = vs = 0.0
		rp = 0
		for ar, nl, lk0, lm0, lk1, lm1, lr, nh, hk0, hm0, hk1, hm1, hr in bn[m]:
			lo = 0.0
			hi = qc
			if nl:
				t = cs[lk0] * lm0
				if t > lo:
					lo = t
				if nl > 1:
					t = cs[lk1] * lm1
					if t > lo:
						lo = t
					if lr:
						for k, im in lr:
							t = cs[k] * im
							if t > lo:
								lo = t
				if lo > hi:
					continue
			if nh:
				t = cs[hk0] * hm0
				if t < hi:
					hi = t
					if lo > hi:
						continue
				if nh > 1:
					t = cs[hk1] * hm1
					if t < hi:
						hi = t
						if lo > hi:
							continue
					if hr:
						for k, im in hr:
							t = cs[k] * im
							if t < hi:
								hi = t
						if lo > hi:
							continue
			if lo <= SH:
				if hi >= SH:
					h0 = SH
				else:
					u = hi * i0
					n = int(u)
					h0 = (n + 1 if u > n else n) * d0
					h0 = SH if h0 > SH else h0
				h3 = h0 * h0 * h0
				rp += 1
				vp += ar * h3
				if sc:
					l0 = 0.0 if lo <= 0.0 else int(lo * i0) * d0
					vs += ar * (h3 - l0 * l0 * l0)
			if hi > SH:
				if hi >= QA:
					h1 = QA
				else:
					u = (hi - SH) * i1
					n = int(u)
					h1 = SH + (n + 1 if u > n else n) * d1
					h1 = QA if h1 > QA else h1
				h3 = h1 * h1 * h1
				rp += 1
				vp += ar * (h3 - sh3)
				if sc:
					l1 = SH if lo <= SH else SH + int((lo - SH) * i1) * d1
					vs += ar * (h3 - l1 * l1 * l1)
		return (vp * inv_I, rp, vs * inv_I)
	NQ, NG, NS = (32, 4, 4)
	tris = []
	for ix in range(NG):
		for iy in range(NG):
			x0, x1 = (ix / NG, (ix + 1) / NG)
			y0, y1 = (iy / NG, (iy + 1) / NG)
			tris.append(((x0, y0), (x1, y0), (x0, y1)))
			tris.append(((x1, y1), (x1, y0), (x0, y1)))
	_i0a = ledger.K_RAD_B1A / SH0
	_d0a = SH0 / ledger.K_RAD_B1A
	_i1a = ledger.K_RAD_B1A / SH1
	_d1a = SH1 / ledger.K_RAD_B1A
	_i0b = ledger.K_RAD_B1B / SH0
	_d0b = SH0 / ledger.K_RAD_B1B
	_i1b = ledger.K_RAD_B1B / SH1
	_d1b = SH1 / ledger.K_RAD_B1B
	Hst = NQ * len(tris)
	sums = [0.0] * 5
	vars_ = [0.0] * 5
	_rmc = random.Random(20261129)
	_rnd = _rmc.random
	du = 1.0 / NQ
	for iq in range(NQ):
		u0 = iq / NQ
		for p0, p1, p2 in tris:
			p00, p01 = p0
			dx1, dy1 = (p1[0] - p00, p1[1] - p01)
			dx2, dy2 = (p2[0] - p00, p2[1] - p01)
			v0 = []
			v1 = []
			v2 = []
			v3 = []
			v4 = []
			for _ in range(NS):
				qa = QA * (u0 + du * _rnd()) ** (1.0 / 3.0)
				r1 = _rnd()
				r2 = _rnd()
				if r1 + r2 > 1.0:
					r1 = 1.0 - r1
					r2 = 1.0 - r2
				ux = p00 + r1 * dx1 + r2 * dx2
				vy = p01 + r1 * dy1 + r2 * dy2
				if ux + vy > 1.0:
					ux = 1.0 - ux
					vy = 1.0 - vy
				e2 = 1.0 - ux - vy
				c0 = qa * (C00 * ux + C01 * vy + C02 * e2)
				c1 = qa * (C10 * ux + C11 * vy + C12 * e2)
				c2 = qa * (C20 * ux + C21 * vy + C22 * e2)
				c3 = qa * (C30 * ux + C31 * vy + C32 * e2)
				c4 = qa * (C40 * ux + C41 * vy + C42 * e2)
				c5 = qa * (C50 * ux + C51 * vy + C52 * e2)
				cs = (c0, c1, c2, c3, c4, c5)
				m_ = (c0 < 0) | (c1 < 0) << 1 | (c2 < 0) << 2 | (c3 < 0) << 3 | (c4 < 0) << 4 | (c5 < 0) << 5
				qc = QA if 1.0 - qa > QA else 1.0 - qa
				s1a, r1a, ssc = evs(cs, m_, qc, b8, _i0a, _d0a, _i1a, _d1a, True)
				s1b, r1b, _ = evs(cs, m_, qc, b2, _i0b, _d0b, _i1b, _d1b, False)
				v0.append(s1a)
				v1.append(r1a)
				v2.append(ssc)
				v3.append(s1b)
				v4.append(r1b)
			for idx, vl in enumerate((v0, v1, v2, v3, v4)):
				mu = sum(vl) / NS
				sums[idx] += mu
				vars_[idx] += sum(((x - mu) ** 2 for x in vl)) / (NS - 1) / NS
	mc_m = [sums[k0] / Hst for k0 in range(5)]
	mc_se = [math.sqrt(vars_[k0]) / Hst for k0 in range(5)]
	mc_ub = [mc_m[k0] + 3.78 * mc_se[k0] for k0 in range(5)]
	xG, yG, _, _, _, AR = checks_algebra.build_exact_int_geom(t4)
	Pq = dat['pool_quad']
	wa, wb, ra0, rb0 = (Pq['wa'], Pq['wb'], Pq['ra0'], Pq['rb0_ga'])
	nn = wa * int(round(ra0 * ra0)) * AR
	GA = t4['GA']
	Lc = [[0.0] * 6 for _ in range(6)]
	for i0 in range(6):
		for j0 in range(i0 + 1):
			sv = GA[i0][j0] - sum((Lc[i0][k0] * Lc[j0][k0] for k0 in range(j0)))
			Lc[i0][j0] = math.sqrt(sv) if i0 == j0 else sv / Lc[j0][j0]
	Li = [[0.0] * 6 for _ in range(6)]
	for i0 in range(6):
		Li[i0][i0] = 1.0 / Lc[i0][i0]
		for j0 in range(i0):
			Li[i0][j0] = -sum((Lc[i0][k0] * Li[k0][j0] for k0 in range(j0, i0))) / Lc[i0][i0]
	s8c = [[s for s in secs8 if s[2] == c0] for c0 in range(3)]
	s2c = [[s for s in secs2 if s[2] == c0] for c0 in range(3)]
	u35 = [(frot(3, c0), frot(5, c0)) for c0 in range(3)]
	_sp = math.sumprod
	qf = lambda mat, v: v[0] * _sp(mat[0], v) + v[1] * _sp(mat[1], v) + v[2] * _sp(mat[2], v) + v[3] * _sp(mat[3], v) + v[4] * _sp(mat[4], v) + v[5] * _sp(mat[5], v)

	def embe(v):
		sq = [sum((v[k0] * ez[pl][k0][0] for k0 in range(6))) ** 2 + sum((v[k0] * ez[pl][k0][1] for k0 in range(6))) ** 2 for pl in range(3)]
		ts = sq[0] + sq[1] + sq[2]
		return (sq[0] / ts, sq[1] / ts, sq[2] / ts)

	def fsec(eb, sc_by_c):
		cr = 0 if eb[0] >= eb[1] and eb[0] >= eb[2] else 1 if eb[1] >= eb[2] else 2
		u3, u5 = u35[cr]
		c3 = Cflt[u3][0] * eb[0] + Cflt[u3][1] * eb[1] + Cflt[u3][2] * eb[2]
		c5 = Cflt[u5][0] * eb[0] + Cflt[u5][1] * eb[1] + Cflt[u5][2] * eb[2]
		for s in sc_by_c[cr]:
			if s[3] - 1e-12 <= c3 <= s[4] + 1e-12 and s[5] - 1e-12 <= c5 <= s[6] + 1e-12:
				return s[1]
		return None
	fn_b1a = fn_b1b = fn_sc = chk = 0
	_g = _rmc.gauss
	while chk < 2000:
		gs = [_g(0, 1) for _ in range(12)]
		rad = _rnd() ** (1.0 / 12.0) / math.sqrt(sum((g * g for g in gs)))
		av = [int(round(sum((Li[k0][j0] * gs[k0] * rad * ra0 for k0 in range(j0, 6))))) for j0 in range(6)]
		bv = [int(round(sum((Li[k0][j0] * gs[6 + k0] * rad * rb0 for k0 in range(j0, 6))))) for j0 in range(6)]
		if not any(av) or not any(bv):
			continue
		qai = wa * qf(xG, av)
		qbi = wb * qf(xG, bv)
		if qai + qbi > nn or 20 * qai > 17 * nn or 20 * qbi > 17 * nn:
			continue
		if any((wa * qf(yG[k0], av) + wb * qf(yG[k0], bv) < 0 for k0 in range(6))):
			continue
		chk += 1
		qa = qai / nn
		qb = qbi / nn
		ea = embe(av)
		eb = embe(bv)
		ck = [Cflt[k0][0] * ea[0] + Cflt[k0][1] * ea[1] + Cflt[k0][2] * ea[2] for k0 in range(6)]
		for md, sc_by_c, K_rad in (('8', s8c, ledger.K_RAD_B1A), ('2', s2c, ledger.K_RAD_B1B)):
			Mk = fsec(eb, sc_by_c)
			if Mk is None:
				if md == '8':
					fn_b1a += 1
					fn_sc += 1
				else:
					fn_b1b += 1
				continue
			qlo = 0.0
			qhi = min(QA, 1.0 - qa)
			ok = True
			for k0 in range(6):
				ca = qa * ck[k0]
				mk = Mk[k0]
				if ca < 0.0:
					if mk <= 0.0:
						ok = False
						break
					lb = -ca / mk
					if lb > qlo:
						qlo = lb
				elif mk < 0.0:
					ub = ca / -mk
					if ub < qhi:
						qhi = ub
			if not ok or qlo > qhi:
				if md == '8':
					fn_b1a += 1
					fn_sc += 1
				else:
					fn_b1b += 1
				continue
			if qb <= SH:
				hi0 = min(SH, _ceil(min(SH, qhi) * K_rad / SH0) * (SH0 / K_rad))
				lo0 = 0.0 if qlo <= 0.0 else _floor(qlo * K_rad / SH0) * (SH0 / K_rad)
				if not (qlo <= SH and qb <= hi0 + 1e-12):
					if md == '8':
						fn_b1a += 1
					else:
						fn_b1b += 1
				if md == '8' and (not (qlo <= SH and lo0 - 1e-12 <= qb <= hi0 + 1e-12)):
					fn_sc += 1
			else:
				hi1 = min(QA, SH + _ceil((min(QA, qhi) - SH) * K_rad / SH1) * (SH1 / K_rad))
				lo1 = SH if qlo <= SH else SH + _floor((qlo - SH) * K_rad / SH1) * (SH1 / K_rad)
				if not (qhi > SH and qb <= hi1 + 1e-12):
					if md == '8':
						fn_b1a += 1
					else:
						fn_b1b += 1
				if md == '8' and (not (qhi > SH and lo1 - 1e-12 <= qb <= hi1 + 1e-12)):
					fn_sc += 1
	r_p1 = (o1 - 1) / Nc
	r_b1 = (o2 - 1) / Nc
	r_bc = (o4 - 1) / 128.0
	mc_ok = mc_ub[0] <= ledger.S_B1A_SEC and mc_ub[1] <= ledger.RUNS_B1A_SEC and (mc_ub[2] <= ledger.S_SC_SEC) and (mc_ub[3] <= ledger.S_B1B_SEC) and (mc_ub[4] <= ledger.RUNS_B1B_SEC)
	ok_all = errs == 0 and b2_e2e_ok and (r_p1 <= 5.3751) and (r_p1 + r_b1 <= ledger.C_LIST_B1) and (r_p1 + ledger.B2_PREFIX_MULT * r_b2_max <= ledger.C_LIST_B2) and (r_bc * 2.0 <= 1.035) and (r_brs <= ledger.C_B1_ROW_RUN) and (nsec8 == ledger_tables.N_SEC == ledger.N_SEC_B1A) and (nsec2 == ledger.N_SEC_B1B) and (tot8 == ar(T0)) and (tot2 == ar(T0)) and (ledger_tables.SEC_PAD == 1 + nsec8 * 128) and mc_ok and (chk == 2000) and (fn_b1a == 0) and (fn_b1b == 0) and (fn_sc == 0)
	return dict(ok=ok_all, errs=errs, list_p1_ir=round(r_p1, 4), list_b1_total_ir=round(r_p1 + r_b1, 4), list_b2_rates=b2_rates, list_b2_total_ir=round(r_p1 + ledger.B2_PREFIX_MULT * r_b2_max, 4), list_b2_e2e_consumer_ok=b2_e2e_ok, bcast_ir_per_16b=round(r_bc * 2.0, 5), b1_row_sec_ir=round(r_brs, 4), b1_row_sec_e2e_ok=brs_ok, inv64_odd_ops=len(i_iv), inv64_odd_x3_hex=hex(iv_x3), inv64_odd_errs=iv_err, ebody_ops=len(i7), delta2_12x12_sectors=nsec8, delta2_2x2_sectors=nsec2, delta2_areas_exact=[str(tot8), str(tot2)], mc_samples=Hst * NS, mc_strata=Hst, mc_z=3.78, mc_s_b1a=dict(mean=round(mc_m[0], 5), se=round(mc_se[0], 5), ub=round(mc_ub[0], 5), cap=ledger.S_B1A_SEC), mc_runs_b1a=dict(mean=round(mc_m[1], 3), se=round(mc_se[1], 3), ub=round(mc_ub[1], 3), cap=ledger.RUNS_B1A_SEC), mc_s_sc=dict(mean=round(mc_m[2], 5), se=round(mc_se[2], 5), ub=round(mc_ub[2], 5), cap=ledger.S_SC_SEC), mc_s_b1b=dict(mean=round(mc_m[3], 5), se=round(mc_se[3], 5), ub=round(mc_ub[3], 5), cap=ledger.S_B1B_SEC), mc_runs_b1b=dict(mean=round(mc_m[4], 3), se=round(mc_se[4], 3), ub=round(mc_ub[4], 3), cap=ledger.RUNS_B1B_SEC), jointvor_lattice_pairs=chk, fn_b1a=fn_b1a, fn_b1b=fn_b1b, fn_sc=fn_sc)

def verify_spmv_pair2_and_pm(L, f, c, m, Y, seed, asm_path=None):
	import math, random, re
	F = random.Random(seed)
	B = L.R_BN254
	C = range
	D = len
	G = sum
	E = max
	ap = Path(asm_path) if asm_path is not None else Path(__file__).resolve().parent / 'kernels_v32.s'
	ins, lb = _ps(ap.read_text().splitlines(), 'spmv_ls64_pair2', gmac=True)
	nx = bool(ins) and (not any(('x18' in s or 'w18' in s for s in ins)))
	rxs = re.compile(',(?![^\\[]*\\])').split
	dec = [(ln.split(None, 1)[0], [x.strip() for x in rxs(ln.split(None, 1)[1])] if ' ' in ln else [], ln) for ln in ins]
	bv, bcp, bcn, bo, bp, sp0 = (1048576, 2097152, 2359296, 2621440, 2686976, 3145728)
	bm = {}
	for pk in C(8):
		pb = bv + (pk << 14)
		bm[bp + 8 * pk] = pb
		for ci in C(Y):
			a0 = pb + (ci << 6)
			for li in C(4):
				bm[a0 + 8 * li] = c[ci][2 * pk][li]
				bm[a0 + 32 + 8 * li] = c[ci][2 * pk + 1][li]
	sn = [1229782938247303441 * (k + 1) for k in C(11)] + [_STOP]

	def ep(pc0, nc0, np=8):
		me = {bcp + 8 * i: v for i, v in enumerate(pc0)}
		me.update({bcn + 8 * i: v for i, v in enumerate(nc0)})
		r0 = {0: bcp, 1: D(pc0), 2: bcn, 3: D(nc0), 4: bo, 5: bp, 6: np, 31: sp0}
		for k in C(12):
			r0[19 + k] = sn[k]
		rg, me, ct, rt = _ru(ins, lb, r0, me, rmem=bm, dec=dec, ret_ok=True)
		return ([u - (1 << 320) if u >= 1 << 319 else u for u in (G((me[bo + 8 * (5 * vi + li)] << 64 * li for li in C(5))) for vi in C(2 * np))], ct, rt and rg[31] == sp0 and (rg[19:31] == sn))
	cb = 12
	rb = 16

	def cmode(np, c5, nu):
		ym = 0
		op = []
		on = []
		ao = True
		nv = 2 * np
		for ag in C(46):
			zp = [0] * ag if ag in (0, 15, 30) else [F.randrange(Y) for _ in C(ag)]
			ac, ct, ak = ep(zp, [], np)
			op.append(ct)
			ao &= ak
			ym += ac != [G((m[q][j] for q in zp)) for j in C(nv)]
			ac, ct, ak = ep([], zp, np)
			on.append(ct)
			ao &= ak
			ym += ac != [-G((m[q][j] for q in zp)) for j in C(nv)]
		_, c11, ak = ep([0], [0], np)
		ao &= ak
		bf = op[1] + on[1] - c11
		sp = True
		for vp in (1, 5, 14, 15, 29, 30):
			for vn in (1, 5, 14, 15, 29, 30):
				zp = [F.randrange(Y) for _ in C(vp)]
				zn = [F.randrange(Y) for _ in C(vn)]
				ac, c3, ak = ep(zp, zn, np)
				ao &= ak
				ym += ac != [G((m[q][j] for q in zp)) - G((m[q][j] for q in zn)) for j in C(nv)]
				sp &= c3 == op[vp] + on[vn] - bf
		a20, c20, ak = ep([0] * 200, [0] * 5, np)
		ao &= ak
		ym += a20 != [G((m[q][j] for q in [0] * 200)) - G((m[q][j] for q in [0] * 5)) for j in C(nv)]
		a0 = op[30] - op[15]
		lo = a0 // np
		pm = a0 / (15.0 * nu)
		ad = a0 == 167 * np and all((op[15 + k] - op[k] == a0 and on[15 + k] - on[k] == a0 for k in C(15, 31))) and (c20 - (op[5] + on[5] - bf) == 13 * a0)
		p2 = lambda vp, vn: op[0] if vp == 0 == vn else (op[vp] if vp < 46 else op[15 + vp % 15] + a0 * ((vp - 15 - vp % 15) // 15)) if vn == 0 else (on[vn] if vn < 46 else on[15 + vn % 15] + a0 * ((vn - 15 - vn % 15) // 15)) if vp == 0 else (op[vp] if vp < 46 else op[15 + vp % 15] + a0 * ((vp - 15 - vp % 15) // 15)) + (on[vn] if vn < 46 else on[15 + vn % 15] + a0 * ((vn - 15 - vn % 15) // 15)) - bf
		ae = E((p2(vp, vn) + cb - c5 * nu * (vp + vn) for vp in C(30) for vn in C(30)))
		rm = math.ceil(3.0 * ae / nu * 100.0) / 100.0
		sm = 323.0 + rb + rm
		so = nx and ao and sp and (ym == 0) and ad and (lo == 167)
		a1 = 0
		for ri in C(64):
			a3 = [[] for _ in C(6)]
			for _ in C(100):
				a3[F.randrange(6)].append(F.randrange(Y))
			for k in (0, 1, 2):
				zp, zn = (a3[2 * k], a3[2 * k + 1])
				if ri < 4:
					ac, ag, ak = ep(zp, zn, np)
					ao &= ak
					ym += ac != [G((m[q][j] for q in zp)) - G((m[q][j] for q in zn)) for j in C(nv)]
				else:
					ag = p2(D(zp), D(zn))
				a1 += ag + cb
		a5 = a1 / (64.0 * nu) + rb
		return dict(ok=so and ao and (ym == 0) and (pm <= c5) and (a5 <= 100.0 * c5 + rb + rm), so=so and ao, p=pm, r=rm, s=sm, A5=a5, lo=lo, z0=op[0], p14=p2(14, 14), y=ym)
	m8 = cmode(8, L.C_UNIT_5, 16)
	m1 = cmode(1, 2.0 * L.C_UNIT_5, 1)
	chi = pow(L.P_BN254, 10, B)
	mx = True
	for np in (8, 1):
		for _ in C(4):
			rw0 = [(F.randrange(Y), j, k) for j, k in ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, 1), (1, -1), (2, 0), (-3, 0), (0, 4), (-2, 2), (3, -3), (4, -4), (7, -11), (-255, 255))]
			bk = [[] for _ in C(6)]
			gn = []
			for ci, j, k in rw0:
				u = (0 if j > 0 else 1, abs(j)) if k == 0 and 1 <= abs(j) <= 4 else (2 if k > 0 else 3, abs(k)) if j == 0 and 1 <= abs(k) <= 4 else (4 if k > 0 else 5, abs(k)) if j == -k and 1 <= abs(k) <= 4 else None
				if u:
					bk[u[0]].extend([ci] * u[1])
				else:
					gn.append((ci, j, k))
			s0, _, a0 = ep(bk[0], bk[1], np)
			s1, _, a1 = ep(bk[2], bk[3], np)
			s2, _, a2 = ep(bk[4], bk[5], np)
			mx &= a0 and a1 and a2
			for vi in C(2 * np):
				mx &= (f(s0[vi] - s2[vi] + G((j * m[ci][vi] for ci, j, k in gn)))[0] + chi * f(s1[vi] + s2[vi] + G((k * m[ci][vi] for ci, j, k in gn)))[0]) % B == G(((j + k * chi) * m[ci][vi] for ci, j, k in rw0)) % B
	c256 = (1 << 256) % B
	mu8 = (1 << 512) // B
	r9 = True
	for x9 in [(1 << 547) - 1] + [F.randrange(1 << 547) for _ in C(50)]:
		y8 = f(x9 >> 256)[0] * c256 + (x9 & (1 << 256) - 1)
		r8 = y8 - ((y8 >> 252) * mu8 >> 260) * B
		r8 -= B * (r8 >= B)
		r8 -= B * (r8 >= B)
		r9 &= r8 == x9 % B
	lu = L.log2_U_z6(L.OP['lf'], L.OP['lg'])
	lc = (1.0 + 1.0 / 128.0) * (2.0 ** (lu + math.log2(L.NC27 + L.TEXC_LA / 2.0 ** lu)) + 5.0) * (1.0 / 768.0 + 1.0 / 32.0) + 6.0
	pc0 = 4.0 * 800 ** 3 * math.ceil(math.log2(lc)) * (L.fft_F(18.0 * lc) + 640.0 * lc)
	nd = {math.ceil(lc): 1}
	pi = 0.0
	pl = 0
	while nd:
		nx2 = {}
		for d, ct in nd.items():
			if d <= 1:
				pl += ct
				continue
			pi += ct * (768 * 640000 + 512000000) * (L.fft_F(18.0 * d) + 2800.0 * d)
			d1 = d // 2
			nx2[d1] = nx2.get(d1, 0) + ct
			nx2[d - d1] = nx2.get(d - d1, 0) + ct
		nd = nx2
	pt = pi + pl * (768 * (640000 * 1000.0 + 150000.0))
	ps = pc0 / pt
	po = r9 and pt < pc0 and (ps > 3.0)
	return dict(ok=m8['ok'] and m1['ok'] and mx and (m8['s'] <= L.OP['c_tail_z6']) and (m1['s'] <= L.C_TAIL_REC) and po, p=m8['p'], r=m8['r'], s=m8['s'], rbuf=rb, A5=m8['A5'], so=m8['so'] and mx, lo=m8['lo'], z0=m8['z0'], p14=m8['p14'], cb=cb, y=m8['y'] + m1['y'], ok1=m1['ok'] and mx and (m1['s'] <= L.C_TAIL_REC), p1=m1['p'], r1=m1['r'], s1=m1['s'], z01=m1['z0'], p14_1=m1['p14'], mxok=mx, po=po, pt=pt, pc=pc0, ps=ps)
'---- from v32_verify ----'
import operator as _op, itertools as _it
A__v32 = '.endr'
h = zip
import math as AH, random, re
from fractions import Fraction as Fr
from math import log, log2, exp, sqrt, ceil, floor
i_v32 = {}

def verify_exact_w2d_default(M):
	Aj = ledger.OP['slack']
	DO = 478.0
	B_ = int(floor(0.35 * (DO - Aj) + 0.5))
	DP = 128 - B_
	F5 = max((int(floor(0.35 * (24.0 + k * 0.01) + 0.5)) / (24.0 + k * 0.01) for k in range(3751)))
	DQ = int(ceil(128.0 + 0.35 * Aj + 0.5 + (F5 - 0.35) * DO + 0.02))
	Ew = ledger_tables.get_ret2d_exact_w(pmin=ledger.OP['p_min'], B=ledger.OP['lg'], odd=2, scale=0.35, bstep=0.5)
	re_ = abs(Ew['sv_rg_sum_350'] - Ew['sv_rg_ref_350']) / max(Ew['sv_rg_ref_350'], 1e-30)
	se_ = abs(Ew['sv_sf_sum_350'] - Ew['sv_sf_ref_350']) / max(Ew['sv_sf_ref_350'], 1e-30)
	s4, s04 = Ew['get_sf_bin'](468.25, Aj, 0.0)
	# suffix_sf (used by get_sf_wt) against a naive fsum of the weight tail, every bin, at w = 0 and at the threshold of sf_468
	th468 = int(floor(0.35 * (468.25 - Aj) + 0.5))
	sx_err = max((abs(Ew['suffix_sf'][b][w] - AH.fsum(Ew['tab_sf'][b][w:Ew['W_MAX'] + 1])) / max(Ew['suffix_sf'][b][0], 1e-300) for b in range(len(Ew['tab_sf'])) for w in (0, th468)))
	r4 = Ew['get_rg_bin'](468.25, Aj, 0.0)
	we = sum((1 for k in range(3751) if not (8 <= int(floor(0.35 * (24.0 + k * 0.01) + 0.5)) <= 22 and abs(int(floor(0.35 * (24.0 + k * 0.01) + 0.5)) - 0.35 * (24.0 + k * 0.01)) <= 0.5 + 1e-12)))
	Bz = sorted({ab[1] for ab in ledger.load_data()['pool_quad']['bins'] if ab[2]})
	jb = sum((1 for bv in Bz if len(Ew['segs'](bv, Aj, 0.25, 0.016)) == 2))
	c1 = all((1 <= len(Ew['segs'](bv, Aj, 0.25, 0.016)) <= 2 for bv in Bz)) and jb >= 18
	return dict(ok=B_ <= 128 and DP >= 0 and (DQ <= 255) and (re_ < 0.0005) and (se_ < 0.0005) and (we == 0) and (0.9 < r4 < 1.0) and (s04 <= s4) and (sx_err < 1e-12) and s4 > 0 and c1, suffix_sf_vs_naive_rel_err=sx_err, slack=Aj, bstep=Ew['bstep'], W_max=Ew['W_MAX'], pad_bits=round(Ew['pad'], 4), u8_thr_max=B_, u8_init_min=DP, u8_max_val=DQ, rg_marg_err=round(re_, 8), sf_marg_err=round(se_, 8), wp_errs=we, rg_468=round(r4, 6), sf_468=round(s4, 10), jump_bins_split=jb, n_ng_bins=len(Bz), cm1_eps_b_segs_ok=c1)

def verify_ls64_kernels(kernels_path, full=False):
	S9 = ('lat_apply', 'b1_copy', 'b1_apply', 'delta_b1_copy', 'delta_b1_copy_tail', 'delta_b1_apply', 'delta_b1_apply_tail', 'x16_bfi_copy', 'x16_nobfi_pos', 'init8_u8', 'scan8_u8')
	sg = {}
	cu = None
	rp = None
	rn = 0
	rb = []
	iv = None
	il = []
	ao = False
	ib = 0
	for rw in checks_pt_aux.ko(kernels_path):
		s0 = rw.strip()
		if s0 == '.arch armv8.7-a+ls64':
			ao = True
			continue
		if s0.startswith('//@seg'):
			cu = s0.split()[1]
			sg.setdefault(cu, [])
			continue
		if s0.startswith('//@end'):
			cu = None
			continue
		if cu not in S9:
			continue
		ln = rw.split('//', 1)[0].strip()
		if not ln:
			continue
		if ln.startswith('.rept '):
			rp = 'r'
			rn = int(ln.split()[1])
			rb = []
			continue
		if ln.startswith('.irp '):
			rp = 'i'
			p0 = ln[5:].split(',')
			iv = p0[0].strip()
			il = [z.strip() for z in p0[1:]]
			rb = []
			continue
		if ln == A__v32:
			if rp == 'r':
				sg[cu].extend(rb * rn)
			elif rp == 'i':
				for v0 in il:
					sg[cu].extend((x0.replace('\\' + iv, v0) for x0 in rb))
			rp = None
			continue
		(rb if rp else sg[cu]).append(ln)
	for sn in S9:
		for ln in sg.get(sn, []):
			if not ln.endswith(':') and (ln.split()[0] in ('bl', 'blr') or any((k in ln for k in ('x18', 'w18', ' v0', ' v1', ' q0', ' d0', ' z0')))):
				ib += 1
	sg_t = {sn: ([[z for z in ln.replace('[', ' ').replace(']', ' ').replace(',', ' ').split() if z] if not ln.endswith(':') else None for ln in il], {il[k][:-1]: k for k in range(len(il)) if il[k].endswith(':')}) for sn, il in sg.items()}

	def rs(sn, rg, mb, so=None, pc0=0):
		ins = sg[sn]
		toks, lb = sg_t[sn]
		x = [0] * 32
		n_i = len(ins)
		for k, v0 in rg.items():
			x[k] = v0 & ledger_tables.U64_MASK
		Z0 = Cv = False
		pc = pc0
		ic = 0
		while pc < n_i:
			if so and ins[pc] == so:
				break
			t = toks[pc]
			pc += 1
			if t is None:
				continue
			ic += 1
			op = t[0]
			if op == 'ld64b':
				rt, rn0 = (int(t[1][1:]), int(t[2][1:]))
				ea = x[rn0]
				if ea & 63 or rt & 1 or rt > 22 or (rn0 in range(rt, rt + 8)):
					raise ValueError('bad ld64b')
				for k in range(8):
					x[rt + k] = int.from_bytes(mb[ea + 8 * k:ea + 8 * k + 8], 'little')
			elif op == 'st64b':
				rt, rn0 = (int(t[1][1:]), int(t[2][1:]))
				ea = x[rn0]
				if ea & 63 or rt & 1 or rt > 22 or (rn0 in range(rt, rt + 8)):
					raise ValueError('bad st64b')
				for k in range(8):
					mb[ea + 8 * k:ea + 8 * k + 8] = x[rt + k].to_bytes(8, 'little')
			elif op == 'staddb':
				ea = x[int(t[2][1:])]
				mb[ea] = mb[ea] + (x[int(t[1][1:])] & 255) & 255
			elif op == 'ldp' and len(t) == 5:
				ea = x[int(t[3][1:])]
				x[int(t[1][1:])] = int.from_bytes(mb[ea:ea + 8], 'little')
				x[int(t[2][1:])] = int.from_bytes(mb[ea + 8:ea + 16], 'little')
				x[int(t[3][1:])] = ea + int(t[4][1:]) & ledger_tables.U64_MASK
			elif op == 'stp' and len(t) == 5:
				ea = x[int(t[3][1:])]
				mb[ea:ea + 8] = x[int(t[1][1:])].to_bytes(8, 'little')
				mb[ea + 8:ea + 16] = x[int(t[2][1:])].to_bytes(8, 'little')
				x[int(t[3][1:])] = ea + int(t[4][1:]) & ledger_tables.U64_MASK
			elif op == 'ldr' and len(t) == 4:
				nb = 4 if t[1][0] == 'w' else 8
				ea = x[int(t[2][1:])]
				x[int(t[1][1:])] = int.from_bytes(mb[ea:ea + nb], 'little')
				x[int(t[2][1:])] = ea + int(t[3][1:]) & ledger_tables.U64_MASK
			elif op == 'str' and len(t) == 4:
				nb = 4 if t[1][0] == 'w' else 8
				ea = x[int(t[2][1:])]
				mb[ea:ea + nb] = (x[int(t[1][1:])] & (1 << 8 * nb) - 1).to_bytes(nb, 'little')
				x[int(t[2][1:])] = ea + int(t[3][1:]) & ledger_tables.U64_MASK
			elif op == 'add':
				rd, rn0 = (int(t[1][1:]), int(t[2][1:]))
				x[rd] = x[rn0] + (int(t[3][1:]) if t[3].startswith('#') else x[int(t[3][1:])] & 4294967295 if len(t) == 5 and t[4] == 'uxtw' else x[int(t[3][1:])] >> int(t[5][1:]) if len(t) == 6 and t[4] == 'lsr' else x[int(t[3][1:])]) & ledger_tables.U64_MASK
			elif op == 'sub':
				x[int(t[1][1:])] = x[int(t[2][1:])] - x[int(t[3][1:])] & ledger_tables.U64_MASK
			elif op == 'orr':
				x[int(t[1][1:])] = x[int(t[2][1:])] | x[int(t[3][1:])]
			elif op == 'tst':
				Z0 = x[int(t[1][1:])] & x[int(t[2][1:])] == 0
			elif op == 'cmp':
				a0, a1 = (x[int(t[1][1:])], x[int(t[2][1:])])
				Z0 = a0 == a1
				Cv = a0 >= a1
			elif op == 'tbz':
				if not x[int(t[1][1:])] >> int(t[2][1:]) & 1:
					pc = lb[t[3][:-1] if t[3].endswith('f') else t[3]]
			elif op == 'b.lo':
				if not Cv:
					pc = lb[t[1]]
			elif op == 'b.hs':
				if Cv:
					pc = lb[t[1]]
			elif op == 'b.hi':
				if Cv and (not Z0):
					pc = lb[t[1]]
			elif op == 'b.ne':
				if not Z0:
					pc = lb[t[1]]
			elif op == 'ret':
				break
			else:
				raise ValueError(ln)
		return (ic, x, Z0)
	rg = random.Random(20261128)
	mb = bytearray(131072)
	rt = {}
	er = 0
	N = 256
	bo, so, wl = (4096, 16384, 17)
	mb[bo:bo + 2048] = bytes((rg.getrandbits(8) for _ in range(2048)))
	rf = bytearray(mb[bo:bo + 2048])
	for k in range(N):
		o0 = rg.randrange(2048)
		mb[so + 8 * k:so + 8 * k + 8] = (bo + o0).to_bytes(8, 'little')
		rf[o0] = rf[o0] + wl & 255
	ic, _, _ = rs('lat_apply', {19: so, 12: so + 8 * N, 20: so + 8 * N, 21: wl}, mb, 'cmp x19, x20')
	er += mb[bo:bo + 2048] != rf
	rt['lat_apply'] = round(ic / N, 6)
	N2 = 256
	s1, d1 = (16384, 32768)
	e1 = []
	for k in range(N2):
		o0 = rg.randrange(2048)
		mb[s1 + 8 * k:s1 + 8 * k + 8] = (bo + o0).to_bytes(8, 'little')
		e1.append(bo + o0)
	ic, _, _ = rs('b1_copy', {15: s1, 13: s1 + 8 * N2, 25: d1, 26: d1 + 8 * N2 + 64}, mb, 'tbz x17, #5, .Lb1_s2')
	er += [int.from_bytes(mb[d1 + 8 * k:d1 + 8 * k + 8], 'little') for k in range(N2)] != e1
	rt['b1_copy'] = round(ic / N2, 6)
	rf = bytearray(mb[bo:bo + 2048])
	for a0 in e1:
		rf[a0 - bo] = rf[a0 - bo] + wl & 255
	ic, _, _ = rs('b1_apply', {19: d1, 20: d1 + 8 * N2, 21: wl}, mb, 'add x10, x28, #4, lsl #12')
	er += mb[bo:bo + 2048] != rf
	rt['b1_apply'] = round(ic / N2, 6)
	b2 = 65536
	for Nd in (23, 31, N + 7):
		Na = Nd >> 4 << 4
		nr = Nd - Na
		dl = [rg.randint(1, 7) for _ in range(Nd)]
		for k, dv in enumerate(dl):
			mb[s1 + 4 * k:s1 + 4 * k + 4] = dv.to_bytes(4, 'little')
		mb[d1:d1 + 4 * Nd] = bytes(4 * Nd)
		dc0 = 4 - (Na >> 4 & 3) & 3
		ic0, x0, _ = rs('delta_b1_copy', {15: s1, 16: s1 + 4 * Na, 25: d1}, mb, pc0=1 + dc0 * 4)
		ic1, _, _ = rs('delta_b1_copy_tail', {15: x0[15], 9: s1 + 4 * Nd, 25: x0[25]}, mb)
		if Nd == N + 7:
			rt['delta_b1_copy'] = round((ic0 - 1) / Na, 6)
		er += mb[d1:d1 + 4 * Nd] != mb[s1:s1 + 4 * Nd]
		mb[b2:b2 + 32768] = bytes((rg.getrandbits(8) for _ in range(32768)))
		r2 = bytearray(mb[b2:b2 + 32768])
		cp = 0
		for dv in dl:
			cp += dv
			r2[cp] = r2[cp] + wl & 255
		ic2, x2, _ = rs('delta_b1_apply', {19: d1, 20: d1 + 4 * Na, 22: b2, 21: wl}, mb, pc0=1 + dc0 * 34)
		ic3, _, _ = rs('delta_b1_apply_tail', {19: x2[19], 9: d1 + 4 * Nd, 22: x2[22], 21: wl}, mb)
		if Nd == N + 7:
			rt['delta_b1_apply'] = round((ic2 - 1) / Na, 6)
		er += mb[b2:b2 + 32768] != r2
		if Nd <= 31:
			er += ic1 + ic3 - nr * (18.0 / 64.0 + 138.0 / 64.0) > 80.0 - 16.0
	for k in range(N):
		mb[s1 + 8 * k:s1 + 8 * k + 8] = rg.randrange(2048).to_bytes(8, 'little')
	ic, _, _ = rs('x16_bfi_copy', {15: s1, 16: s1 + 8 * N, 25: d1}, mb, 'tbz x11, #2, .Lcp_s2')
	er += mb[d1:d1 + 8 * N] != mb[s1:s1 + 8 * N]
	rt['x16_bfi_copy'] = round(ic / N, 6)
	rf = bytearray(mb[bo:bo + 2048])
	for k in range(N):
		o0 = int.from_bytes(mb[d1 + 8 * k:d1 + 8 * k + 8], 'little')
		rf[o0] = rf[o0] + wl & 255
	ic, _, _ = rs('x16_nobfi_pos', {22: d1, 23: d1 + 8 * N, 10: bo, 19: wl}, mb)
	er += mb[bo:bo + 2048] != rf
	rt['x16_nobfi_pos'] = round(ic / N, 6)
	rl = 2048 if full else 1024
	ro0 = 8192
	ci = 37
	w64 = ci * 72340172838076673
	r8 = {20: ro0, 28: ro0 + rl, **{k: w64 for k in range(8)}}
	ic, _, _ = rs('init8_u8', r8, mb)
	er += mb[ro0:ro0 + rl] != bytes([ci]) * rl
	rt['init8_u8'] = round((ic - 1) / rl, 6)
	r9 = {20: ro0, 28: ro0 + rl, 19: 9259542123273814144}
	ic, x, Z0 = rs('scan8_u8', r9, mb)
	er += x[20] != ro0 + rl or not Z0
	rt['scan8_u8'] = round((ic - 1) / rl, 6)
	for of in (0, 63, 64, 127, 511, 1023, 1024, rl - 1) if full else (0, 64, 511, 1023):
		sv = mb[ro0 + of]
		mb[ro0 + of] = 128
		_, xh, Zh = rs('scan8_u8', r9, mb)
		er += Zh or xh[20] != ro0 + (of // 1024 + 1) * 1024
		mb[ro0 + of] = sv
	return dict(ok=ao and ib == 0 and (er == 0) and (rt['lat_apply'] <= 1.281251) and (rt['b1_copy'] <= 0.531251) and (rt['b1_apply'] <= 1.265626) and (rt['delta_b1_copy'] <= 0.281251) and (rt['delta_b1_apply'] <= 2.156251) and (rt['x16_bfi_copy'] <= 0.531251) and (rt['x16_nobfi_pos'] <= 2.281251) and (rt['init8_u8'] + rt['scan8_u8'] <= 197.0 / 1024.0 + 1e-06), arch_ls64=ao, isa_violations=ib, errs=er, align_64b_enforced=True, overlap_checked=True, rates=rt)
