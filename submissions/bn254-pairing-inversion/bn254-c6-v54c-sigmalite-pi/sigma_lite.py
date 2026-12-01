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


# ======================================================================================================================
# Boot 2-gate miniature audit (part="boot_evidence"; proof.md section 6, scope of H-EB1 / H-EB2). Moved verbatim from
# boot_2gate_audit.py of bn254-c6-v53c (package file cap); no logic change. Original module docstring:
# Miniature audit of the shipped 2-gate boot event and of joint usability (part="boot_evidence").
#
# Production boot events are too rare to observe directly. The ledger charges about 7e-14 usable kept vectors and
# 2.8e-6 Rung-1 survivors per production lattice, so 256 production lattices would show 0 events. This module
# therefore runs the u = -3 miniature tower of boot_dp.joint_ea_mini_audit (same lattice construction, Bareiss LLL,
# kept-vector rule and band layout: LB = 14, x_EA = 15, L_mid = 18.5, L_top = 20, kA = 4, tau1 = 64). It adds the
# second gate in the same shape as production (b_mid = 146, tau2 = 500 allow at most three primes above b_mid):
# the miniature uses B_MID = 17, TAU2 = 36, which allows at most two primes above 2^17 with total size <= 2^36.
#
# The lattices use fresh seeded uniform exponents e in [1, r-1], not consecutive ones. With consecutive=True,
# run() uses e = 1..n_lat and reproduces the counts of boot_dp.joint_ea_mini_audit exactly (2293/2621.9 survivors,
# 22/24.5 usable for n_lat = 80).
#
# Reported, all as observed counts vs model sums over the same kept vectors:
#   surv1  : Rung-1 survivors, (part of N over primes > 2^15) <= 2^64           vs surv_model(15, 64)
#   surv2  : surv1 and (part of N over primes > 2^17) <= 2^36                  vs surv_model(17, 36)
#            (the ledger charges Rung-2 survivors with this single-gate model, times D2 = 2)
#   use1   : usable under gate 1 only (boot_dp.joint_ea_mini_audit rule)       vs usable_model(gate2=False)
#   use2   : use1 and the gate-2 condition (the shipped 2-gate usable event)  vs usable_model(gate2=True)
#   pairs  : for each event, the number of same-lattice pairs in which both vectors have the event, compared with
#            the independence expectation from per-vector probabilities (model probabilities scaled to the observed
#            total); 95% percentile interval from a lattice bootstrap that re-fits the scale in every resample. The shared-rough-divisor count (pairs of kept norms of one lattice
#            sharing a prime > 2^20) is reported as well.
# ======================================================================================================================
import math
import random
from math import log2, log1p, floor, ceil

import model_bn254_v6 as M
import descent_bn254_v6 as DESC
import boot_dp as BD

LB, L_TOP, X_EA, L_MID, KA, TAU1 = 14.0, 20.0, 15.0, 18.5, 4, 64.0
B_MID, TAU2 = 17.0, 36.0
NBIN = 96
P = (L_TOP - LB) / NBIN              # bin width 0.0625 bit
IDX_X_EA, IDX_MID, IDX_BMID = 16, 72, 48
SEED = 20261201


def _conv(a, b):
    out = [0.0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def _powers(weights, kmax):
    """Exponential generating polynomials: pw[k][s] = sum over multisets of k bins with index sum s of prod w / k!."""
    pw = [[1.0]]
    for k in range(1, kmax + 1):
        pw.append([x / k for x in _conv(pw[-1], weights)])
    return pw


def _rho(u):
    return 1.0 if u <= 1.0 else M.rho(u)


def surv_model(x, tau):
    """Probability that an m-bit integer has part over primes > 2^x at most 2^tau (port of the boot_dp closure AR)."""
    nb = 96
    w = (tau - x) / nb
    wts = [log1p(w / (x + k * w)) for k in range(nb)]
    poly, levels = [1.0], []
    for k in range(1, int(tau // x) + 1):
        poly = [y / k for y in _conv(poly, wts)]
        levels.append([(s, c) for s, c in enumerate(poly) if c and k * x + s * w <= tau + 1e-9])
    cache = {}

    def f(m):
        if m in cache:
            return cache[m]
        acc = M.rho(m / x) if m > 0 else 1.0
        for k, lev in enumerate(levels, 1):
            for s, c in lev:
                d = max(m - k * x - (s + k) * w, 0.0) / x
                acc += c * _rho(d)
        cache[m] = min(1.0, acc)
        return cache[m]
    return f


def usable_model(gate2):
    """Probability that an m-bit kept norm is usable (port of boot_dp closure AP), optionally with gate 2.

    Bands by bin index (bin k covers bits (LB + kP, LB + (k+1)P]): s = [0,16) (14..15], E = [16,72) (15..18.5],
    T = [72,96) (18.5..20]. Rule: f + n_E <= KA primes in (14, 18.5], n_T <= 1, and the index sum of the primes
    above x_EA fits gate 1 (tau1 = 64). Gate 2 uses the upper bin edges of the primes in bins >= 48 (> 2^17):
    their total size must be <= TAU2.
    """
    r = [log1p(P / (LB + k * P)) for k in range(NBIN)]
    ws = [r[k] if k < IDX_X_EA else 0.0 for k in range(NBIN)]
    wlo = [r[k] if IDX_X_EA <= k < IDX_BMID else 0.0 for k in range(NBIN)]
    whi = [r[k] if IDX_BMID <= k < IDX_MID else 0.0 for k in range(NBIN)]
    wt = [r[k] if k >= IDX_MID else 0.0 for k in range(NBIN)]
    S, ELO, EHI, TB = _powers(ws, KA + 1), _powers(wlo, KA), _powers(whi, KA), _powers(wt, 1)
    table = {}
    for nt in (0, 1):
        for n2 in range(KA + 1):
            hi = _conv(EHI[n2], TB[nt])
            k = n2 + nt
            if gate2 and k:
                hi = [c if k * LB + (s + k) * P <= TAU2 + 1e-9 else 0.0 for s, c in enumerate(hi)]
            for n1 in range(KA + 1 - n2):
                n_up = n1 + n2 + nt
                tmax = floor((TAU1 + 1e-9 - n_up * LB) / P - n_up)
                if tmax < 0:
                    continue
                up = _conv(ELO[n1], hi)[:tmax + 1]
                if not any(up):
                    continue
                for f in range(KA - n1 - n2 + 1):
                    poly = _conv(S[f], up)
                    acc = table.setdefault(f + n_up, [])
                    if len(acc) < len(poly):
                        acc.extend([0.0] * (len(poly) - len(acc)))
                    for s, c in enumerate(poly):
                        acc[s] += c
    cache = {}

    def f(m):
        if m in cache:
            return cache[m]
        e = 0.0
        for d, poly in table.items():
            top = min(len(poly) - 1, floor((m - d * P - d * LB) / P)) + 1
            for s in range(max(top, 0)):
                arg = m - d * LB - s * P + DESC.ALPHA_G
                e += poly[s] * (M.rho(arg / LB) if arg > 0 else 1.0)
        cache[m] = e
        return e
    return f


def _primes_upto(n):
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[:2] = b'\x00\x00'
    for i in range(2, int(n ** .5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def _kept_norms(c, e):
    """Distinct O_K-primitive kept norms of the boot lattice of exponent e (boot_dp.joint_ea_mini_audit rule)."""
    seen, out = set(), []
    for v in BD.cands(BD.lattice_e(c, e)):
        if max(abs(a) for a in v[:6]).bit_length() >= 128 or max(abs(a) for a in v[6:]).bit_length() >= 160:
            continue
        n = BD.ng(c, v)
        if n == 0 or n in seen:
            continue
        seen.add(n)
        if M.is_ideal_primitive_oh(v[:6], v[6:]):
            out.append(n)
    return out


def _small_factors(nums, chunks):
    """Primes <= 2^20 dividing the product of nums (batched gcd as in boot_dp)."""
    prod = 1
    for n in nums:
        prod *= n
    found = []
    for q, ps in chunks:
        g = math.gcd(prod, q)
        if g > 1:
            found += [p for p in ps if g % p == 0]
    return found


def _events(n, primes):
    """Exact events for one kept norm, using its prime factors <= 2^20 (integer comparisons only)."""
    rest = n
    part15 = part17 = 1           # products of the found prime factors > 2^15 and > 2^17 (with multiplicity)
    n_a = n_t = 0                 # found prime factors in (2^14, 2^18.5] and (2^18.5, 2^20]
    for p in primes:
        while rest % p == 0:
            rest //= p
            if p > 1 << 14:
                if p * p <= 1 << 37:
                    n_a += 1
                else:
                    n_t += 1
            if p > 1 << 15:
                part15 *= p
            if p > 1 << 17:
                part17 *= p
    smooth = rest == 1            # all prime factors <= 2^20; otherwise rest is the part over primes > 2^20
    part15 *= rest                # part of n over primes > 2^15
    part17 *= rest                # part of n over primes > 2^17
    s1 = part15 <= 1 << int(TAU1)
    s2 = s1 and part17 <= 1 << int(TAU2)
    u1 = s1 and smooth and n_a <= KA and n_t <= 1
    u2 = u1 and part17 <= 1 << int(TAU2)
    return dict(surv1=s1, surv2=s2, use1=u1, use2=u2, smooth20=smooth)


def _expected_pairs(lats, scale):
    """Independence expectation of same-lattice event pairs with q_i = min(1, scale * p_i)."""
    exp = 0.0
    for k, s1, s2, pmax, ps in lats:
        if scale * pmax <= 1.0:
            exp += scale * scale * (s1 * s1 - s2) / 2
        else:
            q = [min(1.0, scale * x) for x in ps]
            exp += (sum(q) ** 2 - sum(x * x for x in q)) / 2
    return exp


def _ratio(lats):
    obs_tot = sum(L[0] for L in lats)
    mod_tot = sum(L[1] for L in lats)
    if mod_tot <= 0:
        return None, None, None
    scale = obs_tot / mod_tot
    obs = sum(L[0] * (L[0] - 1) / 2 for L in lats)
    exp = _expected_pairs(lats, scale)
    return obs, exp, (obs / exp if exp > 0 else None)


def _pair_stat(lat_ev, lat_p, key, rng, nboot=2000):
    """Observed same-lattice pairs with the event vs the independence expectation.

    Per-vector probabilities are the model probabilities times one scale fitted to the observed event total. The 95%
    interval is a percentile lattice bootstrap: each resample draws 80 lattices with replacement and re-fits the scale,
    the clipped q_i, the expectation and the ratio.
    """
    lats = []
    for L, Lp in zip(lat_ev, lat_p):
        ps = [p[key] for p in Lp]
        lats.append((sum(ev[key] for ev in L), sum(ps), sum(x * x for x in ps), max(ps) if ps else 0.0, ps))
    obs, exp, ratio = _ratio(lats)
    ratios = []
    n = len(lats)
    for _ in range(nboot):
        r = _ratio([lats[rng.randrange(n)] for _ in range(n)])[2]
        if r is not None:
            ratios.append(r)
    ratios.sort()
    ci = None
    if len(ratios) >= 100:
        ci = [round(ratios[int(0.025 * len(ratios))], 4), round(ratios[int(0.975 * len(ratios)) - 1], 4)]
    return dict(events=sum(L[0] for L in lats), pairs_obs=round(obs, 1), pairs_exp=round(exp, 2),
                ratio=round(ratio, 4) if ratio is not None else None, ratio_ci95=ci,
                bootstrap_resamples_used=len(ratios))


def run(n_lat=80, seed=SEED, consecutive=False):
    c = BD.ctx(-3)
    rng = random.Random(seed)
    primes = _primes_upto(1 << 20)
    chunks = []
    for i in range(0, len(primes), 256):
        ps = primes[i:i + 256]
        q = 1
        for p in ps:
            q *= p
        chunks.append((q, ps))
    m1, m2 = surv_model(X_EA, TAU1), surv_model(B_MID, TAU2)
    u1m, u2m = usable_model(False), usable_model(True)
    lat_ev, lat_p, shared, kept, exps = [], [], 0, 0, []
    for _ in range(n_lat):
        e = len(exps) + 1 if consecutive else rng.randrange(1, c['r'])
        exps.append(e)
        norms = _kept_norms(c, e)
        kept += len(norms)
        found = _small_factors(norms, chunks)
        ev, pr = [], []
        for n in norms:
            ev.append(_events(n, found))
            lo, hi = floor(log2(n)), ceil(log2(n))
            pr.append(dict(surv1=m1(lo), surv2=m2(lo), use1=u1m(hi), use2=u2m(hi),
                           smooth20=_rho(log2(n) / L_TOP)))
        pf = 1
        for p in found:
            pf *= p
        for i in range(len(norms)):
            for j in range(i + 1, len(norms)):
                g = math.gcd(norms[i], norms[j])
                d = math.gcd(pf, g)
                while d > 1:
                    while g % d == 0:
                        g //= d
                    d = math.gcd(d, g)
                if g > 1:
                    shared += 1
        lat_ev.append(ev)
        lat_p.append(pr)
    out = dict(u=-3, lattices=n_lat, exponents=('consecutive e = 1..%d' % n_lat) if consecutive else
               'fresh seeded uniform e in [1, r-1] (random.Random(%d))' % seed,
               first_exponents=exps[:3], kept=kept, b_mid=B_MID, tau2=TAU2, x_ea=X_EA, tau1=TAU1)
    for key in ('surv1', 'surv2', 'use1', 'use2'):
        obs = sum(sum(ev[key] for ev in L) for L in lat_ev)
        mod = sum(sum(p[key] for p in L) for L in lat_p)
        out[key] = dict(obs=obs, mod=round(mod, 2), obs_over_mod=round(obs / mod, 4) if mod else None)
    prng = random.Random(seed + 1)
    out['pairs'] = {k: _pair_stat(lat_ev, lat_p, k, prng) for k in ('smooth20', 'surv1', 'surv2', 'use1', 'use2')}
    out['shared_rough_pairs_gt_2_20'] = shared
    # compatibility with the shipped allowances: usable >= model/2 (BA = 2), survivors <= 2 x model (D2 = 2)
    out['ok'] = (all(out[k]['mod'] > 0 for k in ('surv1', 'surv2', 'use1', 'use2'))
                 and out['use1']['obs'] >= out['use1']['mod'] / 2 and out['use2']['obs'] >= out['use2']['mod'] / 2
                 and out['surv1']['obs'] <= 2 * out['surv1']['mod'] and out['surv2']['obs'] <= 2 * out['surv2']['mod'])
    return out
