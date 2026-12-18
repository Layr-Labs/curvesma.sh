"""Toy-scale experiments for the ball-region special-q descent (DESCENT.md). Toy
tower: production h, g_toy = x^2 + 4 y, f_toy = x^4 + y x^2 + y^2 (degree 4 so
that toy norms can be enumerated and factored completely). Node structure as"""
import math, functools
from random import Random
from fractions import Fraction as F
H = [1, 1, 1, 1, 1, 1, 1]
TOY_U = 4
F_TERMS = [(4, [1]), (2, [0, 1]), (0, [0, 0, 1])]          # x^4 + y x^2 + y^2
F_DEG = 4
H_NZ = [(j, H[j]) for j in range(6) if H[j]]  # nonzero low coefficients of h
def hmul(a, b):
  c = [0] * (len(a) + len(b) - 1)
  for i, x in enumerate(a):
    if x:
      for j, y in enumerate(b):
        c[i + j] += x * y
  for i in range(len(c) - 1, 5, -1):
    t = c[i]
    if t:
      for j, hj in H_NZ:
        c[i - 6 + j] -= t * hj
  return (c + [0] * 6)[:6]
def hnorm(a):
  cols = [hmul(a, [1])]
  for _ in range(5):
    c = [0] + cols[-1]
    cols.append([c[j] - c[6] * H[j] for j in range(6)])
  m = [[cols[j][i] for j in range(6)] for i in range(6)]
  prev, sign = 1, 1
  for k in range(5):
    if m[k][k] == 0:
      row = next((j for j in range(k + 1, 6) if m[j][k]), None)
      if row is None:
        return 0
      m[k], m[row] = m[row], m[k]; sign = -sign
    for i in range(k + 1, 6):
      for j in range(k + 1, 6):
        v = m[i][j] * m[k][k] - m[i][k] * m[k][j]
        assert v % prev == 0
        m[i][j] = v // prev
    prev = m[k][k]
  return abs(sign * m[-1][-1])
def toy_norms(a, b):
  ap, bp = [[1]], [[1]]
  for _ in range(F_DEG):
    ap.append(hmul(ap[-1], a)); bp.append(hmul(bp[-1], b))
  fs = [0] * 6
  for d, c in F_TERMS:
    term = hmul(c, hmul(ap[d], bp[F_DEG - d]))
    fs = [x + y for x, y in zip(fs, term)]
  gs = [x + y for x, y in zip(ap[2], hmul([0, TOY_U], bp[2]))]
  return hnorm(fs), hnorm(gs)
def mr_prime(n):
  if n < 2:
    return False
  for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    if n % a == 0:
      return n == a
  d = n - 1; s = 0
  while d % 2 == 0:
    d //= 2; s += 1
  for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    x = pow(a, d, n)
    if x in (1, n - 1):
      continue
    for _ in range(s - 1):
      x = x * x % n
      if x == n - 1:
        break
    else:
      return False
  return True
def primes_upto(n):
  s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
  for i in range(2, int(n ** .5) + 1):
    if s[i]:
      s[i * i::i] = bytearray(len(s[i * i::i]))
  return [i for i in range(n + 1) if s[i]]
def roots_modp(poly, p, rng):
  poly = [c % p for c in poly]
  while poly and poly[-1] == 0:
    poly.pop()
  if len(poly) <= 1:
    return []
  def pmod(a, m):
    a = a[:]
    inv = pow(m[-1], -1, p)
    while len(a) >= len(m):
      if a[-1]:
        z = a[-1] * inv % p; s = len(a) - len(m)
        for j, v in enumerate(m):
          a[s + j] = (a[s + j] - z * v) % p
      a.pop()
      while a and a[-1] == 0:
        a.pop()
    return a
  def pmul(a, b, m):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
      if x:
        for j, y in enumerate(b):
          r[i + j] = (r[i + j] + x * y) % p
    return pmod(r, m)
  def powmod(a, e, m):
    r = [1]
    while e:
      if e & 1:
        r = pmul(r, a, m)
      a = pmul(a, a, m); e >>= 1
    return r
  xp = powmod([0, 1], p, poly)
  xp = xp + [0] * max(0, 2 - len(xp)); xp[1] = (xp[1] - 1) % p
  a, b = poly, pmod(xp, poly)
  while b and any(b):
    a, b = b, pmod(a, b)
  if not a or not any(a):
    return []
  inv = pow(a[-1], -1, p); g = [x * inv % p for x in a]
  def split(g):
    if len(g) <= 1:
      return []
    if len(g) == 2:
      return [(-g[0] * pow(g[1], -1, p)) % p]
    while True:
      c = [rng.randrange(p) for _ in range(len(g) - 2)] + [rng.randrange(1, p), 1]
      t = powmod(c, (p - 1) // 2, g)
      t = t + [0] * max(0, 1 - len(t)); t = [(t[0] - 1) % p] + t[1:]
      h = pmod(t, g) if len(t) >= len(g) else t
      aa, bb = g, h
      while bb and any(bb):
        aa, bb = bb, pmod(aa, bb)
      if aa and 1 < len(aa) < len(g):
        iv = pow(aa[-1], -1, p); hh = [x * iv % p for x in aa]
        qq = g[:]; v = [0] * (len(g) - len(hh) + 1)
        for k in range(len(v) - 1, -1, -1):
          v[k] = qq[k + len(hh) - 1]
          for j, x in enumerate(hh):
            qq[k + j] = (qq[k + j] - v[k] * x) % p
        assert not any(qq)
        return split(hh) + split(v)
  return sorted(split(g))
def factorize_window(n, small, lb, nbits, k):
  """exact relation decision for one side: n (special-q already divided out) is trial-divided by the primes <= 2..."""
  fs = []
  for p in small:
    if p * p > n:
      break
    while n % p == 0:
      fs.append(p); n //= p
  if n == 1:
    return True, fs
  LB = 1 << lb
  if n <= LB:
    fs.append(n); return True, fs
  if n >> (k * nbits):
    return False, None
  if mr_prime(n):
    if n <= (1 << nbits):
      fs.append(n); return True, fs
    return False, None
  win = 0
  for p in WINDOW_PRIMES(nbits):
    if p <= LB:
      continue
    if p * p > n:
      break
    while n % p == 0:
      fs.append(p); n //= p; win += 1
      if win > k:
        return False, None
  if n > 1:
    if n > (1 << nbits) or not mr_prime(n):
      return False, None
    fs.append(n); win += 1
  if win > k:
    return False, None
  return True, sorted(fs)
_WP = {}
def WINDOW_PRIMES(nbits):
  if nbits not in _WP:
    _WP[nbits] = primes_upto(1 << nbits)
  return _WP[nbits]
def lll(B, prec=120):
  from decimal import Decimal as D, localcontext
  B = [v[:] for v in B]; n = len(B)
  with localcontext() as ctx:
    ctx.prec = prec
    mu = []; norm = []; star = []
    for v in B:
      s = list(map(D, v)); row = []
      for j, b in enumerate(star):
        x = sum(D(a) * c for a, c in zip(v, b)) / norm[j]; row.append(x)
        s = [a - x * c for a, c in zip(s, b)]
      star.append(s); mu.append(row); norm.append(sum(x * x for x in s))
    k = 1
    while k < n:
      for j in range(k - 1, -1, -1):
        q = int(mu[k][j].to_integral_value(rounding='ROUND_HALF_EVEN'))
        if q:
          B[k] = [x - q * y for x, y in zip(B[k], B[j])]
          for i in range(j):
            mu[k][i] -= q * mu[j][i]
          mu[k][j] -= q
      m = mu[k][k - 1]
      if norm[k] >= (D('0.99') - m * m) * norm[k - 1]:
        k += 1; continue
      A = norm[k] + m * m * norm[k - 1]; newm = m * norm[k - 1] / A
      norm[k] = norm[k] * norm[k - 1] / A; norm[k - 1] = A; mu[k][k - 1] = newm
      B[k], B[k - 1] = B[k - 1], B[k]
      for j in range(k - 1):
        mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
      for i in range(k + 1, n):
        t = mu[i][k]; mu[i][k] = mu[i][k - 1] - m * t; mu[i][k - 1] = t + newm * mu[i][k]
      k = max(1, k - 1)
  return B
def gs_exact(B):
  stars = []; norm = []
  for v in B:
    s = list(map(F, v))
    for j, b in enumerate(stars):
      m = sum(x * y for x, y in zip(v, b)) / norm[j]
      s = [x - m * y for x, y in zip(s, b)]
    stars.append(s); norm.append(sum(x * x for x in s))
  return norm
def random_ideal(rng, bits, side):
  while True:
    q = rng.randrange(1 << (bits - 1), 1 << bits) | 1
    if not mr_prime(q):
      continue
    opts = []
    for s in roots_modp(H, q, rng):
      if side == 'g':
        poly = [TOY_U * s % q, 0, 1]
      else:
        poly = [s * s % q, 0, s, 0, 1]
      opts.extend((s, t) for t in roots_modp(poly, q, rng))
    if opts:
      s, t = rng.choice(opts)
      return q, s, t
def ideal_lattice(q, s, t):
  w = [pow(s, j, q) for j in range(6)] + [(-t * pow(s, j, q)) % q for j in range(6)]
  B0 = [[q] + [0] * 11] + [[(-w[j]) % q] + [int(k == j) for k in range(1, 12)] for j in range(1, 12)]
  B = lll(B0)
  assert all(sum(a * b for a, b in zip(v, w)) % q == 0 for v in B)
  assert math.prod(gs_exact(B)) == q * q
  return B
def ball_cells(R):
  """all integer c in Z^12 with 0 < ||c||^2 <= R^2 and last nonzero coordinate positive (one representative of e..."""
  out = []
  c = [0] * 12
  def rec(d, s, positive):
    if d < 0:
      if positive:
        out.append(tuple(c))
      return
    r = int(math.isqrt(s))
    lo = 0 if not positive else -r
    for x in range(lo, r + 1):
      if not positive and x == 0:
        c[d] = 0; rec(d - 1, s, False)
      else:
        if not positive and x < 0:
          continue
        c[d] = x; rec(d - 1, s - x * x, True)
  rec(11, R * R, False)
  return out
def side_poly(s, q, side):
  return [TOY_U * s % q, 0, 1] if side == 'g' else [s * s % q, 0, s, 0, 1]
def child_ideals(a, b, q, side):
  """the degree-one prime ideals (q, y - s, x - t) on `side` containing a - b x: a(s) - t b(s) = 0 mod q (the ex..."""
  rng = Random(q)
  ev = lambda p, z: sum(c * pow(z, j, q) for j, c in enumerate(p)) % q
  out = []
  for s in sorted(set(roots_modp(H, q, rng))):
    for t in sorted(set(roots_modp(side_poly(s, q, side), q, rng))):
      if (ev(a, s) - t * ev(b, s)) % q == 0:
        out.append((q, s, t))
  return out
def node_relations(q, s, t, side, B, cells, lb, n, k, small, with_model=None):
  """returns dict: cells, raw relations, distinct relations (keyed by both factorisations), children per relatio..."""
  LB = 1 << lb; NB = 1 << n
  raw = 0; distinct = {}; junk = 0
  model_sum = 0.0
  for c in cells:
    v = [sum(c[i] * B[i][j] for i in range(12)) for j in range(12)]
    nf, ng = toy_norms(v[:6], v[6:])
    if nf == 0 or ng == 0:
      continue
    if side == 'f':
      assert nf % q == 0; nf //= q
    else:
      assert ng % q == 0; ng //= q
    if with_model is not None:
      model_sum += with_model(nf, ng)
    okf, fs = factorize_window(nf, small, lb, n, k)
    if not okf:
      junk += 1; continue
    okg, gs = factorize_window(ng, small, lb, n, k)
    if not okg:
      junk += 1; continue
    wf = [x for x in fs if x > LB]; wg = [x for x in gs if x > LB]
    raw += 1
    key = (tuple(fs), tuple(gs))
    if key not in distinct:
      cf = [i for x in sorted(set(wf)) for i in child_ideals(v[:6], v[6:], x, 'f')]
      cg = [i for x in sorted(set(wg)) for i in child_ideals(v[:6], v[6:], x, 'g')]
      if len(cf) != len(set(wf)) or len(cg) != len(set(wg)):
        junk += 1; continue      # not one degree-one ideal per window prime
      distinct[key] = dict(children_f=cf, children_g=cg, cell=c)
  return dict(cells=len(cells), raw=raw, distinct=len(distinct), duplicates=raw - len(distinct),
        junk=junk, model_mean=model_sum, relations=distinct)
def fixed_balls(seed, bits, side, R, lb, n, k, ideals, model=None):
  """replicated fixed balls: one list per ideal with the distinct relation count and the model mean (quadrature..."""
  rng = Random(seed)
  small = primes_upto(1 << lb)
  cells = ball_cells(R)
  rows = []
  for i in range(ideals):
    q, s, t = random_ideal(rng, bits, side)
    B = ideal_lattice(q, s, t)
    r = node_relations(q, s, t, side, B, cells, lb, n, k, small, model)
    rows.append(dict(q=q, s=s, t=t, cells=r['cells'], raw=r['raw'], distinct=r['distinct'],
             duplicates=r['duplicates'], junk=r['junk'], model_mean=r['model_mean']))
  return rows

def recursive_descent_audit(seed, bits, side, R, lb, n, k, ideals):
  """Measure pairwise child-ideal overlap, recursive failure, and conditional retries in the toy tower."""
  rng = Random(seed)
  small = primes_upto(1 << lb)
  cells = ball_cells(R)
  memo = {}
  def solve_node(q, s, t, sd, depth):
    key = (q, s, t, sd)
    if key in memo:
      return False if memo[key] == 'visiting' else memo[key]
    if depth > 4:
      memo[key] = False
      return False
    memo[key] = 'visiting'
    B = ideal_lattice(q, s, t)
    nr = node_relations(q, s, t, sd, B, cells, lb, n, k, small)
    rels = list(nr['relations'].values())
    for rel in rels:
      ch = [(id_, 'f') for id_ in rel['children_f']] + [(id_, 'g') for id_ in rel['children_g']]
      if any(cq >= q for (cq, _, _), _ in ch):
        continue  # enforce strictly decreasing prime norms
      if all(solve_node(cq, cs, ct, csd, depth + 1) for (cq, cs, ct), csd in ch):
        memo[key] = True
        return True
    memo[key] = False
    return False

  overlap_pairs = 0; total_pairs = 0
  roots_ok = 0; retries = []
  for _ in range(ideals):
    q, s, t = random_ideal(rng, bits, side)
    B = ideal_lattice(q, s, t)
    nr = node_relations(q, s, t, side, B, cells, lb, n, k, small)
    rels = list(nr['relations'].values())
    for i in range(len(rels)):
      si = set(rels[i]['children_f']) | set(rels[i]['children_g'])
      for j in range(i + 1, len(rels)):
        sj = set(rels[j]['children_f']) | set(rels[j]['children_g'])
        total_pairs += 1
        if si & sj:
          overlap_pairs += 1
    ok = False
    for idx, rel in enumerate(rels, 1):
      ch = [(id_, 'f') for id_ in rel['children_f']] + [(id_, 'g') for id_ in rel['children_g']]
      if all(solve_node(cq, cs, ct, csd, 1) for (cq, cs, ct), csd in ch):
        ok = True; retries.append(idx); break
    if ok:
      roots_ok += 1
  return dict(ideals=ideals, roots_ok=roots_ok, fail_rate=1.0 - roots_ok / ideals,
        overlap_pairs=overlap_pairs, total_pairs=total_pairs,
        overlap_frac=(overlap_pairs / total_pairs if total_pairs else 0.0),
        mean_retries=(sum(retries) / len(retries) if retries else float('inf')))

def ball_cells_sq(R2):
  out = []
  c = [0] * 12
  def rec(d, s, positive):
    if d < 0:
      if positive:
        out.append(tuple(c))
      return
    r = math.isqrt(s)
    lo = 0 if not positive else -r
    for x in range(lo, r + 1):
      if not positive and x == 0:
        c[d] = 0; rec(d - 1, s, False)
      else:
        if not positive and x < 0:
          continue
        c[d] = x; rec(d - 1, s - x * x, True)
  rec(11, R2, False)
  return out

def recursive_descent_retry_audit(seed, bits, side, R2, lb, n, k, ideals):
  """Measure prime-disjoint attempt-level conditional failure rates p1, p2=P(fail2|fail1) on failing toy regime."""
  rng = Random(seed)
  small = primes_upto(1 << lb)
  cells = ball_cells_sq(R2)
  memo = {}
  def solve_node(q, s, t, sd, depth):
    key = (q, s, t, sd)
    if key in memo:
      return False if memo[key] == 'visiting' else memo[key]
    if depth > 4:
      memo[key] = False
      return False
    memo[key] = 'visiting'
    B = ideal_lattice(q, s, t)
    nr = node_relations(q, s, t, sd, B, cells, lb, n, k, small)
    rels = list(nr['relations'].values())
    used = set()
    for rel in rels:
      ch = [(id_, 'f') for id_ in rel['children_f']] + [(id_, 'g') for id_ in rel['children_g']]
      if any(cq >= q for (cq, _, _), _ in ch):
        continue
      ch_set = set(ch)
      if ch_set & used:
        continue
      used |= ch_set
      if all(solve_node(cq, cs, ct, csd, depth + 1) for (cq, cs, ct), csd in ch):
        memo[key] = True
        return True
    memo[key] = False
    return False

  a1 = f1 = a2 = f2 = a3 = f3 = roots_ok = 0
  overlap_pairs = total_pairs = 0
  for _ in range(ideals):
    q, s, t = random_ideal(rng, bits, side)
    B = ideal_lattice(q, s, t)
    nr = node_relations(q, s, t, side, B, cells, lb, n, k, small)
    rels = list(nr['relations'].values())
    for i in range(len(rels)):
      si = set(rels[i]['children_f']) | set(rels[i]['children_g'])
      for j in range(i + 1, len(rels)):
        sj = set(rels[j]['children_f']) | set(rels[j]['children_g'])
        total_pairs += 1
        if si & sj:
          overlap_pairs += 1
    disj_rels = []
    used = set()
    for rel in rels:
      ch = [(id_, 'f') for id_ in rel['children_f']] + [(id_, 'g') for id_ in rel['children_g']]
      if any(cq >= q for (cq, _, _), _ in ch):
        continue
      ch_set = set(ch)
      if ch_set & used:
        continue
      used |= ch_set
      disj_rels.append(ch)
    if not disj_rels:
      continue
    a1 += 1
    if all(solve_node(cq, cs, ct, csd, 1) for (cq, cs, ct), csd in disj_rels[0]):
      roots_ok += 1; continue
    f1 += 1
    if len(disj_rels) < 2:
      continue
    a2 += 1
    if all(solve_node(cq, cs, ct, csd, 1) for (cq, cs, ct), csd in disj_rels[1]):
      roots_ok += 1; continue
    f2 += 1
    if len(disj_rels) < 3:
      continue
    a3 += 1
    if all(solve_node(cq, cs, ct, csd, 1) for (cq, cs, ct), csd in disj_rels[2]):
      roots_ok += 1; continue
    f3 += 1
  return dict(ideals=ideals, roots_ok=roots_ok, a1=a1, f1=f1, p1=f1/max(1, a1),
        a2=a2, f2=f2, p2=f2/max(1, a2), a3=a3, f3=f3, p3=f3/max(1, a3),
        overlap_frac=(overlap_pairs / total_pairs if total_pairs else 0.0))
