"""sigma_lite.py -- SIGMA-LITE (proof.md section 11): sigma-derived Band-1c lists.

In Band-1c [2^p_cut, 2^44) every degree-one ideal q of O_h with g-roots has one list: the parent's counting sort of all
b-cells by r_q(b), in the parent's layout (8 B START table per bucket per shell, buckets padded to 64 B with the
C[0] sink payload ROW_VBASE + 0), read by the parent's b1c_row / b1c_copy / b1c_flush / b1c_term and b1_page / b1_apply.
The order-3 automorphism sigma of K_h fixes w, hence g. For the orbit q, sigma(q), sigma^2(q) only the q list is
built; the other two are derived from it word for word:
  * list_sigma8 (kernels_sigma.s) maps every 64 B block of the q array (entries and sink padding) through PI_TAB,
    PI_TAB[b_off(b)] = ROW_VBASE + b_off(sigma b), PI_TAB[0] = ROW_VBASE (sink -> sink); a second pass gives sigma^2(q);
  * table_rebase8 copies the q START table, adding the derived list's base.
The bucket boundaries, padding and table format are the q list's, so the parent's row path and charges apply unchanged.

This module holds (1) the switch and the ledger hooks called from model_bn254_v6.compute_ledger and stor_bound.main
(with SIGMA_ON = False every hook returns the parent's value: factor 1.0, extra 0.0, parent shard count, 0 bytes), and
(2) the evidence check verify_sigma (default check sigma_lists_ok; part "sigma").
"""
import math

SIGMA_ON = True

# kernel-counted prices (kernels_sigma.s; verify_sigma re-counts them in emulation): 14 executed ops per 8 words
C_SIGMA = 14.0 / 8.0       # list_sigma8, Ir per derived list word (entry or padding word)
C_REBASE = 14.0 / 8.0      # table_rebase8, Ir per derived table word
PAD_MAX = 7                # padding words per bucket (64 B padded buckets; the parent's P64 = 56 B per bucket)
TABLE_EXTRA = 8            # per (derived list, shell): the end word + rounding of the table to 8-word blocks
PI_TAB_BYTES = 1 << 55     # 8 B per score offset b_off < 2^52 (stor_bound: ROW_VBASE + CB1 < 2^52)
C_BCAST_16B = 1.035        # bcast_ls64 price per 16 B (parent, KERNELS.md section 4)
PI_BUILD_IR = 4096.0       # master build of PI_TAB on E_0, per b-class (sigma b: 36 mul-add, sign rule, B_TAB lookup)
N_SHELL_TAIL = 256         # bytes per (list, shell): the in-place 4x builders' 32-entry tail

_bands = []


def _n_bclasses():
    """|E_b+| upper bound W (stor_bound: lattice-point count of the radius-padded body, sign classes)."""
    import stor_bound as SB
    return int(SB.cnt_b_up(SB.QB_MAX + SB.DELTA)) + 1


def list_factor(c_list):
    """Band-1c list build: per orbit one list at C_LIST_B1 per entry and two derived lists at C_SIGMA per entry."""
    return (c_list + 2.0 * C_SIGMA) / (3.0 * c_list) if SIGMA_ON else 1.0


def bucket_factor(dc):
    """Band-1c per-bucket work: the built list keeps the parent's DC table pass; each derived list maps <= PAD_MAX
    padding words (C_SIGMA) and rebases one table word (C_REBASE) per bucket."""
    return (dc + 2.0 * (PAD_MAX * C_SIGMA + C_REBASE)) / (3.0 * dc) if SIGMA_ON else 1.0


def extra_ir(n_lists, n_shells, n_list_nodes=float(1 << 30)):
    """Derived-table block rounding, PI_TAB master build on E_0 and its broadcast to every list node."""
    if not SIGMA_ON:
        return 0.0
    tables = 2.0 / 3.0 * n_lists * n_shells * TABLE_EXTRA * C_REBASE
    return tables + PI_BUILD_IR * _n_bclasses() + n_list_nodes * PI_TAB_BYTES / 16.0 * C_BCAST_16B


def pi_tab_bytes():
    return PI_TAB_BYTES if SIGMA_ON else 0


# ---- explicit prime-count bounds (Dusart 2010): pi(x) <= x/ln x (1 + 1/ln x + 2.51/ln^2 x) for x >= 355991,
# pi(x) >= x/ln x (1 + 1/ln x + 2/ln^2 x) for x >= 88783. Interval count = upper(hi) - lower(lo), outward-rounded.
def pi_upper(x):
    assert x >= 355991
    l = math.log(x)
    return x / l * (1.0 + 1.0 / l + 2.51 / (l * l)) * (1.0 + 1e-12)


def pi_lower(x):
    assert x >= 88783
    l = math.log(x)
    return x / l * (1.0 + 1.0 / l + 2.0 / (l * l)) * (1.0 - 1e-12)


def band1c_unit_and_bytes(lo, hi, n_shells, density=1.001 * 0.5):
    """Rigorous layout inputs for one Band-1c sub-band [2^lo, 2^hi):
    * cells per list <= W = |E_b+| upper bound (each list holds every b-class of its shell once, shells partition E_b+);
    * per (list, shell): 8 B per entry, 8 B START word per bucket + 1 end word, <= 56 B padding per bucket
      (p <= 2^hi buckets), <= N_SHELL_TAIL B builder tail;
    * lists in the band <= density * (pi_upper(2^hi) - pi_lower(2^lo)), density = the parent's per-prime list count
      1.001 * 0.5 (degree-one ideals with g-roots per prime, the same factor as the parent's lists row and shard count).
    Unit = the three lists of one sigma-orbit for one (sub-band, shell), co-located on one list node."""
    W = _n_bclasses()
    p_max = 2.0 ** hi
    n_lists = density * (pi_upper(2.0 ** hi) - pi_lower(2.0 ** lo))
    per_list = 8.0 * W + n_shells * (8.0 * (p_max + 1.0) + 56.0 * p_max + N_SHELL_TAIL)
    max_unit = 3.0 * (8.0 * W + 8.0 * (p_max + 1.0) + 56.0 * p_max + N_SHELL_TAIL)
    return n_lists * per_list, max_unit, n_lists


def band_shards(lo, hi, parent_shards, cap, n_shells, p_cut):
    """Shards of one Band-1 sub-band. Band-1a/1b (and every band with SIGMA_ON = False): the parent's count.
    Band-1c: units packed next-fit into shards of capacity cap (a new shard opens when the next unit does not fit), so
    every shard holds <= cap pointwise and every closed shard holds > cap - max_unit:
    shards <= ceil(bytes / (cap - max_unit)) + 1."""
    if not SIGMA_ON or lo < p_cut:
        return parent_shards
    by, mu, nl = band1c_unit_and_bytes(lo, hi, n_shells)
    assert mu < cap
    sh = int(math.ceil(by / (cap - mu))) + 1
    _bands.append(dict(lo=lo, hi=hi, band=[round(lo, 4), round(hi, 4)], lists_ub=round(nl), bytes_log2=round(math.log2(by), 4),
                       max_unit_log2=round(math.log2(mu), 4), shards=sh, parent_shards=parent_shards))
    return sh


def last_bands():
    out = list(_bands)
    _bands.clear()
    return out


# ======================================================================================================================
# Evidence (default check sigma_lists_ok; part "sigma"). Candidate kernels run in v25_verify's AArch64 emulator
# (_B1CPU, the one b1c_e2e uses): 1 Ir per executed instruction, ret excluded, ld64b/st64b alignment asserted.
# ======================================================================================================================
import os
import random
from fractions import Fraction

_HERE = os.path.dirname(os.path.abspath(__file__))
M64 = (1 << 64) - 1
ROW_VBASE = 1 << 48
SEG_WRITES = {'sigma_list8': {f'x{i}' for i in range(16)} | {'x19', 'x20'},
              'sigma_rebase8': {f'x{i}' for i in range(16)} | {'x19', 'x20'}}


def _segments(path, prefix):
    import v25_verify as V
    prog, lab, segs = V.AC(path, prefix)
    return prog, lab, segs, V._b1_decode(prog, dict(lab))


def reg_scan(path):
    """Registers written by each new segment (decoded destinations, ld64b ranges, post-index bases) and x18 use."""
    prog, lab, segs, dec = _segments(path, 'sigma_')
    out = {}
    for name, allowed in SEG_WRITES.items():
        w, x18 = set(), False
        for txt, d, s in zip(prog, dec, segs):
            if s != name:
                continue
            x18 |= 'x18' in txt.replace(',', ' ').split() or 'w18' in txt
            op = d[0]
            if op == 'ld64b':
                w |= {f'x{d[1] + k}' for k in range(8)}
            elif op in ('ldr_lsl3', 'add_reg', 'add_imm'):
                w.add(f'x{d[1]}')
            elif op in ('st64b', 'cmp', 'bcc', 'ret'):
                pass
            else:
                w.add('unknown:' + op)
        out[name] = dict(writes=sorted(w, key=lambda r: (len(r), r)), uses_x18=x18, writes_x30='x30' in w,
                         ok=not x18 and w <= allowed)
    return out


def _run(dec, lab, entry, regs, mem):
    """Run one segment from its label until ret (x30 = 0); returns (registers, executed ops excluding ret)."""
    import v25_verify as V
    cpu = V._B1CPU(dec, mem, {})
    for r, v in regs.items():
        cpu.x[r] = v & M64
    cpu.x[30] = 0
    tally = {}
    cpu.run(lab[entry], set(), {}, tally)
    n_ret = sum(c for pc, c in tally.items() if dec[pc][0] == 'ret')
    return cpu.x, sum(tally.values()) - n_ret


def sigma_matrix():
    """Integer matrix of sigma on the O_h basis e_i = ZK_NUM[i](y)/3 (row i = sigma(e_i) in e-coordinates), computed from
    sigma(y) = SIGMA_NUM(y)/3 modulo h."""
    import model_bn254_v6 as M
    H = M.H_COEFFS

    def mulmod(a, b):
        r = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] += x * y
        for k in range(len(r) - 1, 5, -1):
            c = r[k]
            if c:
                for j in range(7):
                    r[k - 6 + j] -= c * H[j]
        return (r + [Fraction(0)] * 6)[:6]

    ZK = [[Fraction(c, 3) for c in row] for row in M.ZK_NUM]
    n = 6
    A = [row[:] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(ZK)]
    for c in range(n):   # Gauss-Jordan inverse of the basis matrix (rows = e_i in powers of y)
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
    Zinv = [row[n:] for row in A]
    sig = [Fraction(c, 3) for c in M.SIGMA_NUM]
    rows = []
    for i in range(6):
        acc, pw = [Fraction(0)] * 6, [Fraction(1)] + [Fraction(0)] * 5
        for c in ZK[i]:
            acc = [x + c * y for x, y in zip(acc, pw)]
            pw = mulmod(pw, sig)
        rows.append([sum(acc[k] * Zinv[k][j] for k in range(6)) for j in range(6)])
    assert all(x.denominator == 1 for r in rows for x in r)
    return [[int(x) for x in r] for r in rows]


def _canon(b):
    """Production sign rule of the score address map (v20_lat_b2._canon_cone_ref): first nonzero coordinate in the
    order EK = (0, 5, 1, 2, 3, 4) is positive."""
    import v20_lat_b2 as Z
    I6 = [[int(i == j) for j in range(6)] for i in range(6)]
    return tuple(Z._canon_cone_ref((0, 0, 0, 1, 0, 0), tuple(b), I6, I6)[1])


EK = (0, 5, 1, 2, 3, 4)


def _canon_fast(b):
    for j in EK:
        if b[j]:
            return tuple(b) if b[j] > 0 else tuple(-x for x in b)
    return tuple(b)


def _ball(G, T):
    """All integer b with b^T G b <= T (exact integer test), by Fincke-Pohst enumeration on the float LDL^T of G with a
    widened (+1) range per coordinate, so no point is missed."""
    n = len(G)
    Lm = [[0.0] * n for _ in range(n)]
    Dg = [0.0] * n
    for i in range(n):
        Dg[i] = G[i][i] - sum(Lm[i][k] ** 2 * Dg[k] for k in range(i))
        for j in range(i + 1, n):
            Lm[j][i] = (G[j][i] - sum(Lm[j][k] * Lm[i][k] * Dg[k] for k in range(i))) / Dg[i]
    # b^T G b = sum_i Dg[i] (b_i + sum_{j>i} Lm[j][i] b_j)^2
    out, b = [], [0] * n

    def rec(i, rem):
        c = sum(Lm[j][i] * b[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0.0) / Dg[i])
        for v in range(math.floor(-c - r) - 1, math.ceil(-c + r) + 2):
            t = rem - Dg[i] * (v + c) ** 2
            if t < -1e-6 * T:
                continue
            b[i] = v
            if i == 0:
                if sum(b[x] * G[x][y] * b[y] for x in range(n) for y in range(n)) <= T and any(b):
                    out.append(tuple(b))
            else:
                rec(i - 1, t)
        b[i] = 0
    rec(n - 1, float(T))
    return out


def chain_test(n_primes=2, n_cells=500, n_rows=6, p_lo=100, seed=1):
    """One emulated chain per completely split prime p (-c a square mod p), with the real K_h, O_h basis and sigma:
    (1) the q list in the parent's Band-1c layout (8 B START table, buckets padded to 64 B with the sink ROW_VBASE),
    (2) sigma(q), sigma^2(q) lists and tables derived by the emulated sigma_list8 / sigma_rebase8, compared word for word
        (entries, padding, table) with the lists built directly for sigma^j(q) from their own roots with
        representatives sigma^j(b),
    (3) the parent's UNCHANGED b1c_row / b1c_copy / b1c_flush / b1c_term + b1_page / b1_apply (b1c_e2e harness) on all
        three lists, two lines per ideal (bucket multipliers -1/s and 1/s, s^2 = -c), one score node per row; per
        (row, offset) the score bytes must equal the literal ground truth
        #{Q in {(q, t - s), (q, t + s)} : a + b t in Q} = [r(a) + s r(b) = 0] + [r(a) - s r(b) = 0] (mod sigma^j q),
        and the sink must receive exactly the padding words of the buckets read."""
    import model_bn254_v6 as M
    import stor_bound as SB
    import v20_lat_b2 as Z
    import v25_verify as V
    rng = random.Random(seed)
    Sig = sigma_matrix()
    sv = lambda b: tuple(sum(b[i] * Sig[i][j] for i in range(6)) for j in range(6))
    neg = lambda b: tuple(-x for x in b)
    G = SB.G                                                  # integer Gram of the production b-region (stor_bound)
    SigT = [list(r) for r in zip(*Sig)]
    mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    gram_inv = mm(Sig, mm(G, SigT)) == G                      # Q_G(sigma b) = Q_G(b) for every b, exactly
    smat_eq = SigT == SB.S                                    # stor_bound.S is the transpose of sigma's matrix (proof.md section 11.2)
    Q = lambda b: sum(b[i] * G[i][j] * b[j] for i in range(6) for j in range(6))
    # cell set: all classes {b, -b} with Q_G(b) <= T (a ball, hence sigma-stable by gram_inv), T grown until >= n_cells
    T = 4 * 10 ** 6
    while True:
        cells = [b for b in _ball(G, T) if _canon_fast(b) == b]
        if len(cells) >= n_cells:
            break
        T = int(T * 1.25)
    cset = set(cells)
    stable = all(_canon_fast(sv(b)) in cset for b in cells)
    canon_ref_ok = all(_canon(v) == _canon_fast(v) for b in cells[:200] for v in (b, neg(b), sv(b), neg(sv(b))))
    offs = rng.sample(range(1, 1 << 51), len(cells))
    enc = {b: ROW_VBASE + o for b, o in zip(cells, offs)}
    encv = lambda v: enc[_canon_fast(v)]                           # score address of the class of v
    SINK = ROW_VBASE                                          # C[0] sink payload ROW_VBASE + 0 (parent's padding)
    PI_BASE = 1 << 58
    PI_BIAS = (PI_BASE - 8 * ROW_VBASE) & M64
    pi_mem = {PI_BASE + 8 * (enc[b] - ROW_VBASE): encv(sv(b)) for b in cells}
    pi_mem[PI_BASE] = SINK
    bias_ok = all((PI_BIAS + 8 * (ROW_VBASE + o)) & M64 == PI_BASE + 8 * o for o in (0, 1, (1 << 52) - 1))
    kpath = os.path.join(_HERE, 'kernels_sigma.s')
    _, klab, _, kdec = _segments(kpath, 'sigma_')
    vpath = os.path.join(_HERE, 'kernels_v32.s')
    w, AE, _ = V.AC(vpath, 'b1c_')
    x, AG, _ = V.AC(vpath, 'b1_page')
    AI, AJ, _ = V.AC(vpath, 'b1_apply')
    Gl = dict(AE)
    Gl.update({k: len(w) + v for k, v in AG.items()})
    Gl.update({k: len(w) + len(x) + v for k, v in AJ.items()})
    rdec = V._b1_decode(w + x + AI, Gl)
    ev = lambda co, y, p: sum(c * pow(y, i, p) for i, c in enumerate(co)) % p
    cpoly = [(M.U_BN254 + 1) * c + (2 if i == 0 else 0) for i, c in enumerate(M.W_COEFFS)]
    inv3 = lambda p: pow(3, -1, p)
    zk = lambda y, p: [ev(M.ZK_NUM[i], y, p) * inv3(p) % p for i in range(6)]
    rr = lambda v, rz, p: sum(v[i] * rz[i] for i in range(6)) % p
    unit = [tuple(int(k == i) for k in range(6)) for i in range(6)]
    order = list(cells)
    rng.shuffle(order)                                        # enumeration order of the cells (any fixed order)
    st = dict(primes=0, s1_errs=0, word_mism=0, table_mism=0, score_errs=0, sink_errs=0, foreign_addr=0, applied=0,
              logical=0, pad_read=0, align_faults=0, flips=0, rows=0, block_rows=0, max_span_blocks=0, qr_agree=True,
              rets_ok=True, ops_list=set(), ops_table=set(), primes_used=[])
    p = p_lo
    while st['primes'] < n_primes and p < 100000:
        p += 1
        if not M._isp(p):
            continue
        roots = [y for y in range(p) if ev(M.H_COEFFS, y, p) == 0]   # p < 10^5: direct scan
        if len(roots) != 6:
            continue
        def sigma_root(rz):
            c = [y for y in roots if all(rr(sv(unit[i]), zk(y, p), p) == rz[i] for i in range(6))]
            return c[0] if len(c) == 1 else None
        y0 = roots[0]
        y1 = sigma_root(zk(y0, p))
        y2 = sigma_root(zk(y1, p)) if y1 is not None else None
        if y2 is None:
            continue
        rzs = [zk(y, p) for y in (y0, y1, y2)]
        ss = [Z._sqrt_mod(-ev(cpoly, y, p) % p, p) for y in (y0, y1, y2)]
        st['qr_agree'] &= len({s > 0 for s in ss}) == 1      # -c is a square mod q iff mod sigma(q), sigma^2(q)
        if min(ss) <= 0:
            continue
        reps = [order, [sv(b) for b in order], [sv(sv(b)) for b in order]]
        st['s1_errs'] += sum(rr(reps[j][i], rzs[j], p) != rr(order[i], rzs[0], p) for j in (1, 2) for i in range(len(order)))
        st['flips'] += sum(_canon_fast(v) != v for v in reps[1] + reps[2])
        mem = dict(pi_mem)
        LB = [1 << 40, (1 << 40) + (1 << 36), (1 << 40) + (2 << 36)]
        TB = [1 << 37, (1 << 37) + (1 << 33), (1 << 37) + (2 << 33)]
        tw = -(-(p + 1) // 8) * 8                             # table words incl. the end word, in 8-word blocks

        def build(dst, j, lb, tb):
            """Parent layout, built directly for sigma^j(q) with representatives reps[j] (as b1c_e2e builds lists)."""
            bk = {}
            for v in reps[j]:
                bk.setdefault(rr(v, rzs[j], p), []).append(encv(v))
            a = lb
            for k in range(p):
                dst[tb + 8 * k] = a
                for e in bk.get(k, ()):
                    dst[a] = e
                    a += 8
                for _ in range(-len(bk.get(k, ())) & 7):
                    dst[a] = SINK
                    a += 8
            dst[tb + 8 * p] = a
            for k in range(p + 1, tw):
                dst[tb + 8 * k] = 0
            return (a - lb) // 8
        nwords = build(mem, 0, LB[0], TB[0])
        try:
            for j in (1, 2):
                _, o1 = _run(kdec, klab, 'sigma_list8', {19: LB[j - 1], 20: LB[j], 21: LB[j - 1] + 8 * nwords, 25: PI_BIAS}, mem)
                _, o2 = _run(kdec, klab, 'sigma_rebase8', {19: TB[0], 20: TB[j], 21: TB[0] + 8 * tw, 25: (LB[j] - LB[0]) & M64}, mem)
                st['ops_list'].add(o1 / (nwords / 8))
                st['ops_table'].add(o2 / (tw / 8))
        except ValueError:
            st['align_faults'] += 1
            continue
        for j in (1, 2):
            dmem = {}
            dn = build(dmem, j, LB[j], TB[j])
            st['word_mism'] += (dn != nwords) + sum(mem.get(LB[j] + 8 * i) != dmem.get(LB[j] + 8 * i) for i in range(nwords))
            st['table_mism'] += sum(mem.get(TB[j] + 8 * k) != dmem.get(TB[j] + 8 * k) for k in range(p + 1))
        # (3) the parent's row path on all three lists (b1c_e2e harness: pages P, stream slots U, row arrays AP)
        P, U, AP = 1 << 44, 1 << 30, 1 << 34
        n_str = 3 * n_rows
        got = [{} for _ in range(n_str)]
        want = [{} for _ in range(n_str)]
        pad_want = [0] * n_str

        def page(cpu):
            A = cpu.x[28]
            C = mem[A]
            E = (A - P) >> 14
            if mem[A + 16] != 0 or C & 7 or 64 + 8 * C > 16384:
                raise ValueError('bad b1c page')
            D = V._B1CPU(rdec, mem, got[E])
            D.x[28] = A
            D.run(Gl['b1_page'], set(), {}, {})
            if D.x[4] != A + 64 + 8 * C:
                raise ValueError('b1c rx')

        def handoff(cpu):
            if cpu.x[15] & 63:
                raise ValueError('b1c align')
            page(cpu)
        hooks = {Gl['b1c_handoff']: handoff, Gl['b1c_term_handoff']: page}
        for L in range(n_str):
            mem[U + 16 * L] = P + (L << 14) + 64
            mem[U + 16 * L + 8] = P + (L << 14) + 14336
        a0 = tuple(rng.randint(-60, 60) for _ in range(6))
        dv = tuple(rng.randint(-9, 9) for _ in range(6))
        rows_a = [tuple(a0[k] + i * dv[k] for k in range(6)) for i in range(n_rows)]
        cpu = V._B1CPU(rdec, mem, got[0])
        D = cpu.x
        D[29] = 1
        D[19] = U
        D[25], D[26] = mem[U], mem[U + 8]
        line = 0
        try:
            for j in range(3):
                rz, s = rzs[j], ss[j]
                si = pow(s, -1, p)
                for m in (p - si, si):                        # bucket multipliers -1/s (root s) and 1/s (root -s)
                    v = AP + 4096 * line
                    line += 1
                    for i, a in enumerate(rows_a):
                        mem[v + 8 * i] = U + 16 * (j * n_rows + i)
                    k0, kd = m * rr(rows_a[0], rz, p) % p, m * rr(dv, rz, p) % p
                    for i, a in enumerate(rows_a):
                        k = m * rr(a, rz, p) % p
                        span = (mem[TB[j] + 8 * k + 8] - mem[TB[j] + 8 * k]) // 8
                        st['block_rows'] += span > 8
                        st['max_span_blocks'] = max(st['max_span_blocks'], span // 8)
                        st['rows'] += 1
                    D[20], D[27] = v, v + 8 * n_rows
                    D[21], D[22], D[23], D[24] = 8 * ((k0 - kd) % p), 8 * kd, 8 * p, TB[j]
                    cpu.run(Gl['b1c_row'], set(), hooks, {})
                # literal ground truth per row and class for ideal sigma^j(q)
                for i, a in enumerate(rows_a):
                    ra = rr(a, rz, p)
                    wd = want[j * n_rows + i]
                    for b in cells:
                        rb = rr(b, rz, p)
                        c = ((ra + s * rb) % p == 0) + ((ra - s * rb) % p == 0)
                        if c:
                            wd[enc[b]] = wd.get(enc[b], 0) + c
                    for m in (p - pow(s, -1, p), pow(s, -1, p)):
                        k = m * ra % p
                        span = (mem[TB[j] + 8 * k + 8] - mem[TB[j] + 8 * k]) // 8
                        nreal = sum(1 for v_ in reps[j] if rr(v_, rz, p) == k)
                        pad_want[j * n_rows + i] += span - nreal
            mem[D[19]], mem[D[19] + 8] = D[25], D[26]
            for L in range(n_str):
                Zs = U + 16 * L
                if mem[Zs] != P + (L << 14) + 64:
                    D[25], D[26] = mem[Zs], mem[Zs + 8]
                    cpu.run(Gl['b1c_term'], set(), hooks, {})
                    mem[Zs], mem[Zs + 8] = D[25], D[26]
        except (ValueError, KeyError, IndexError):
            st['align_faults'] += 1
            continue
        for L in range(n_str):
            g = dict(got[L])
            sink = g.pop(SINK, 0)
            st['sink_errs'] += sink != (pad_want[L] & 255)
            st['foreign_addr'] += sum(1 for ad in g if ad not in want[L])
            st['score_errs'] += sum(g.get(ad, 0) != (c & 255) for ad, c in want[L].items()) + sum(1 for ad in g if ad not in want[L])
            st['logical'] += sum(want[L].values())
            st['applied'] += sum(g.values())
            st['pad_read'] += pad_want[L]
        st['primes'] += 1
        st['primes_used'].append(p)
    ok = (gram_inv and smat_eq and stable and canon_ref_ok and bias_ok and st['qr_agree'] and st['primes'] == n_primes and st['s1_errs'] == 0
          and st['word_mism'] == 0 and st['table_mism'] == 0 and st['score_errs'] == 0 and st['sink_errs'] == 0
          and st['foreign_addr'] == 0 and st['align_faults'] == 0 and st['applied'] == st['logical'] > 0 and st['flips'] > 0
          and st['pad_read'] > 0)
    return dict(ok=ok, sigma_matrix_matches_stor_bound_S=smat_eq, gram_G_sigma_invariant_exact=gram_inv, cells=len(cells),
                cell_set_sigma_stable=stable, sign_rule_matches_canon_cone_ref=canon_ref_ok, pi_bias_hex=hex(PI_BIAS), pi_bias_ok=bias_ok, qr_of_minus_c_agrees_on_orbit=st['qr_agree'],
                primes_used=st['primes_used'], ideals_per_prime=3, rows_per_line=n_rows, row_reads=st['rows'],
                lemma_s1_residue_errors=st['s1_errs'], reps_flipped_by_sign_rule=st['flips'],
                derived_word_mismatches=st['word_mism'], derived_table_mismatches=st['table_mism'],
                score_byte_errors=st['score_errs'], foreign_addresses=st['foreign_addr'], sink_count_errors=st['sink_errs'],
                logical_hits=st['logical'], applied_hits=st['applied'], padding_words_read=st['pad_read'],
                rows_reading_multiblock_buckets=st['block_rows'], max_bucket_blocks=st['max_span_blocks'],
                faults=st['align_faults'], sigma_list8_ops_per_8_words=sorted(st['ops_list']),
                sigma_rebase8_ops_per_8_words=sorted(st['ops_table']))


def layout_check(g):
    """Band-1c list pool under SIGMA-LITE, recomputed from the layout with rigorous inputs (band1c_unit_and_bytes):
    every Band-1c sub-band's shard count equals ceil(bytes / (cap - max_unit)) + 1 with max_unit < cap, the per-band
    bytes use W = |E_b+| (stor_bound padded lattice count) and Dusart prime bounds, and the total over all Band-1
    sub-bands (Band-1a/1b: the parent's counts) is <= N_L = 2^30."""
    import model_bn254_v6 as M
    import stor_bound as SB
    cap = 23.0 * 2.0 ** 59
    bands = g.get('sigma_band1c') or []
    errs = 0
    for b in bands:
        by, mu, nl = band1c_unit_and_bytes(b['lo'], b['hi'], float(M.B_A_SHELLS))
        errs += not (mu < cap and b['shards'] == int(math.ceil(by / (cap - mu))) + 1)
    W = _n_bclasses()
    tot = g['b1_band_shards_total']
    li_ratio = [round((pi_upper(2.0 ** b['hi']) - pi_lower(2.0 ** b['lo'])) / (2.0 ** M.log2_li(b['hi']) - 2.0 ** M.log2_li(b['lo'])), 6)
                for b in bands]
    # pointwise list-node maximum: a next-fit shard may be filled up to the full pool cap, so the per-node bound is the
    # stor_bound L[k] figure (pool cap 23*2^59 B + scratch + staging + metadata + PI_TAB), not the mean pool load
    import json
    decl = json.load(open(os.path.join(_HERE, 'declared.json')))
    node = g['stor_bound']['list_node_log2']
    node_ok = node <= float(decl['list_node_log2']) < 64.0 and g['list_1node_ram_log2'] <= node and SB.z == 23 * (1 << 59)
    return dict(ok=errs == 0 and len(bands) == 2 and tot <= 1 << 30 and cap == float(SB.z) and node_ok, band1c=bands, mismatches=errs,
                list_node_pointwise_log2=round(node, 6), list_node_declared_log2=decl['list_node_log2'], list_node_ok=node_ok,
                W_bclasses_log2=round(math.log2(W), 6), dusart_over_li_ratio=li_ratio, shards_total=tot,
                shards_le_2_30=tot <= 1 << 30, cap_log2=round(math.log2(cap), 6),
                placement='three lists of one sigma-orbit per (sub-band, shell) on one list node; units next-fit into shards')


def verify_sigma(geometry=None, n_primes=2, n_cells=1500, n_rows=6, p_lo=60, big=False):
    """Default check: 2 split primes > 60, >= 1500 classes, 6 rows per line. Part "sigma" (big=True): 4 primes > 200 with
    >= 3000 classes and 8 rows, plus one prime > 30 with >= 6000 classes (multi-block bucket copies)."""
    kpath = os.path.join(_HERE, 'kernels_sigma.s')
    if big:
        runs = [chain_test(n_primes=4, n_cells=3000, n_rows=8, p_lo=200, seed=2), chain_test(n_primes=1, n_cells=6000, n_rows=8, p_lo=30, seed=3)]
    else:
        runs = [chain_test(n_primes=n_primes, n_cells=n_cells, n_rows=n_rows, p_lo=p_lo, seed=1)]
    lo = sorted({x for r in runs for x in r['sigma_list8_ops_per_8_words']})
    to = sorted({x for r in runs for x in r['sigma_rebase8_ops_per_8_words']})
    prices_ok = lo == [8.0 * C_SIGMA] and to == [8.0 * C_REBASE]
    regs = reg_scan(kpath)
    regs_ok = all(r['ok'] for r in regs.values())
    lay = layout_check(geometry) if geometry is not None else dict(ok=True, note='not run (no ledger geometry passed)')
    ok = prices_ok and regs_ok and all(r['ok'] for r in runs) and lay['ok'] and (not big or runs[1]['max_bucket_blocks'] >= 2)
    return dict(ok=ok, sigma_on=SIGMA_ON, prices_from_emulation=dict(sigma_list8_per_word=lo[0] / 8 if len(lo) == 1 else lo,
                sigma_rebase8_per_word=to[0] / 8 if len(to) == 1 else to), prices_match_ledger=prices_ok,
                c_sigma=C_SIGMA, c_rebase=C_REBASE, register_scan=regs, register_scan_ok=regs_ok, layout=lay, chain=runs)


# declared.json of the live-accepted parent bn254-c6-v53-inpl9-boot2gate-pi (cbfc03c9); declared rows are 9-decimal ceilings
PARENT_V53 = dict(claim='81.640317547', exp_run=82.9987686324, rows=dict(
    collection=82.860083356, chi_setup=65.712288, la=77.50001718, gen=73.067883787, lists=78.256733129,
    two_logs=77.042541552, canon=75.695310068, sm=74.465933015, misc=75.516108272, fb=65.526295825, split=71.727340089,
    gtree=59.403265391, cert=50.000001, verify=11.000001, wrapper=53.712288, output=11.761902224))


def parent_check(M, track):
    """Ablation SIGMA_off: with the switch off the ledger must give the parent's claim string and every declared row
    (0 <= declared - computed < 1.1e-9, i.e. the same 9-decimal ceiling)."""
    global SIGMA_ON
    saved = SIGMA_ON
    SIGMA_ON = False
    M._DESC_CACHE.clear(); M.Am.clear()
    try:
        L = M.compute_ledger(track=track, use_db=True, c_tail_z6=364.)
    finally:
        SIGMA_ON = saved
        M._DESC_CACHE.clear(); M.Am.clear()
    rows = {k: (v, round(L['rows'][k], 9)) for k, v in PARENT_V53['rows'].items()}
    rows_ok = all(k in L['rows'] and 0.0 <= v - L['rows'][k] < 1.1e-9 for k, v in PARENT_V53['rows'].items()) and len(L['rows']) == len(PARENT_V53['rows'])
    exp_ok = 0.0 <= PARENT_V53['exp_run'] - L['exp_run'] < 1e-9   # declared exp_run >= log2 of the sum of the declared rows
    return dict(ok=rows_ok and exp_ok and L['claim_decl'] == PARENT_V53['claim'], claim_decl=L['claim_decl'],
                parent_claim=PARENT_V53['claim'], exp_run=round(L['exp_run'], 10), rows_declared_vs_computed=rows,
                shards=L['geometry']['b1_band_shards_total'], list_node_log2=L['geometry']['list_1node_ram_log2'])
