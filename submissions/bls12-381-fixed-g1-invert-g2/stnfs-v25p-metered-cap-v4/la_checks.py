"""Linear-algebra checks. (1) Executes the shipped la_proj.s multiply-accumulate loop instruction by instruction (a small
AArch64 subset interpreter: ldp post-index, mul, umulh, adds, adcs, adc, subs, b.ne) on
random 255-bit operands and edge cases, compares the 576-bit accumulator with exact
integer arithmetic, and counts the loop body (the charge per multiply-accumulate)."""
import os, random
_DIR = os.path.dirname(os.path.abspath(__file__))
R_ORDER = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
M64 = (1 << 64) - 1
ACC = ['x17', 'x19', 'x20', 'x21', 'x22', 'x23', 'x24', 'x25', 'x26']
def loop_body():
  lines = open(os.path.join(_DIR, "la_proj.s")).read().splitlines()
  on, body = False, []
  for ln in lines:
    s = ln.strip()
    if s == ".Lloop:":
      on = True; continue
    if s == ".Ldone:":
      break
    if on and s and not s.startswith("//"):
      op, rest = s.split(None, 1) if ' ' in s or '\t' in s else (s, '')
      body.append((op, [a.strip() for a in rest.replace('[', '').replace(']', '').split(',')]))
  return body
def run(body, xs, vs, acc0):
  mem = {}; base_x, base_v = 1 << 20, 1 << 30
  for t, (a, b) in enumerate(zip(xs, vs)):
    for k in range(4):
      mem[base_x + 32 * t + 8 * k] = (a >> (64 * k)) & M64
      mem[base_v + 32 * t + 8 * k] = (b >> (64 * k)) & M64
  reg = {'xzr': 0, 'x1': base_x, 'x2': base_v, 'x27': len(xs)}
  for k, r in enumerate(ACC):
    reg[r] = (acc0 >> (64 * k)) & M64
  C = 0; Z = 0; executed = 0
  while True:
    for op, a in body:
      executed += 1
      if op == 'ldp':
        p = reg[a[2]]; reg[a[0]] = mem[p]; reg[a[1]] = mem[p + 8]; reg[a[2]] = p + int(a[3].lstrip('#'))
      elif op == 'mul':
        reg[a[0]] = (reg[a[1]] * reg[a[2]]) & M64
      elif op == 'umulh':
        reg[a[0]] = (reg[a[1]] * reg[a[2]]) >> 64
      elif op in ('adds', 'adcs', 'adc'):
        s = reg[a[1]] + reg[a[2]] + (C if op != 'adds' else 0)
        reg[a[0]] = s & M64
        if op != 'adc':
          C = s >> 64
      elif op == 'subs':
        s = reg[a[1]] - int(a[2].lstrip('#')); reg[a[0]] = s & M64; Z = int(reg[a[0]] == 0); C = int(s >= 0)
      elif op == 'b.ne':
        break
      else:
        raise ValueError(op)
    if Z:
      break
  return sum(reg[r] << (64 * k) for k, r in enumerate(ACC)), executed
def check(seed=1, trials=200):
  body = loop_body()
  n = len(body); rng = random.Random(seed); ok = True
  cases = [([R_ORDER - 1] * 8, [R_ORDER - 1] * 8, (1 << 576) - 1 - 8 * (R_ORDER - 1) ** 2),
           ([2 ** 255 - 1] * 3, [2 ** 255 - 1] * 3, 0), ([0], [0], 0), ([1], [M64], (1 << 512) - 1)]
  for _ in range(trials):
    L = rng.randrange(1, 9)
    cases.append(([rng.randrange(R_ORDER) for _ in range(L)], [rng.randrange(R_ORDER) for _ in range(L)], rng.randrange(1 << 570)))
  for xs, vs, acc0 in cases:
    got, ex = run(body, xs, vs, acc0)
    want = acc0 + sum(a * b for a, b in zip(xs, vs))
    ok &= want < 1 << 576 and got == want and ex == n * len(xs)
  regs = {a[0] for op, a in body if op not in ('subs', 'b.ne')} | {r for op, a in body for r in a if r.startswith('x')}
  return dict(ok=ok, cases=len(cases), loop_instructions=n, branches=[op for op, a in body if op.startswith('b')],
              registers_used=len(regs - {'xzr'}), uses_x18=('x18' in regs))

# ---------------------------------------------------------------------------------------------
# (2) Scalar Wiedemann kernel method over the production field F_r, exactly as in proof.md
# section 4: square operator with sparse small-coefficient part plus dense full-size columns
# (the Schirokauer columns), uniform random u and y, b = A y, sequence u^T A^i b (i < 2n),
# Berlekamp-Massey, f(l) = l^k g(l), w = g(A) y, then w, A w, A^2 w, ... until the next is 0.
def _bm(seq, p):
  C = [1]; B = [1]; L = 0; m = 1; bb = 1
  for nidx in range(len(seq)):
    d = seq[nidx]
    for i in range(1, L + 1):
      d = (d + C[i] * seq[nidx - i]) % p
    if d == 0:
      m += 1; continue
    coef = d * pow(bb, -1, p) % p
    T = C[:]
    C = C + [0] * max(0, len(B) + m - len(C))
    for i, x in enumerate(B):
      C[i + m] = (C[i + m] - coef * x) % p
    if 2 * L <= nidx:
      L = nidx + 1 - L; B = T; bb = d; m = 1
    else:
      m += 1
  C = (C + [0] * (L + 1))[:L + 1]
  return C, L          # connection polynomial: sum_{i=0}^{L} C[i] s_{j-i} = 0
def _toy_matrix(n, dense, weight, rng, p):
  rows = []; perm = list(range(n - dense)); rng.shuffle(perm)
  for i in range(n):
    cols = rng.sample(range(n - dense), weight)
    if i < n - dense and perm[i] not in cols:     # every sparse column occurs at least once
      cols[0] = perm[i]
    rows.append([(c, rng.choice([-3, -2, -1, 1, 2, 3])) for c in cols] + [(n - dense + j, rng.randrange(p)) for j in range(dense)])
  v = [rng.randrange(1, p) for _ in range(n)]
  last = n - 1      # plant a kernel vector: fix the last dense column so that A v = 0
  for r_ in rows:
    s = sum(c * v[j] for j, c in r_ if j != last) % p
    for k, (j, c) in enumerate(r_):
      if j == last:
        r_[k] = (j, (-s) * pow(v[last], -1, p) % p)
  return rows, v
def _apply(rows, x, p):
  return [sum(c * x[j] for j, c in r_) % p for r_ in rows]
def wiedemann_kernel(rows, n, rng, p):
  prods = 0
  u = [rng.randrange(p) for _ in range(n)]; y = [rng.randrange(p) for _ in range(n)]
  cur = _apply(rows, y, p); prods += 1          # b = A y
  seq = []
  for i in range(2 * n):
    seq.append(sum(a * b for a, b in zip(u, cur)) % p)
    if i < 2 * n - 1:
      cur = _apply(rows, cur, p); prods += 1
  C, L = _bm(seq, p)
  f = C[::-1]                                     # minimal polynomial, low degree first: f(l) = sum f[i] l^i
  k = 0
  while k < len(f) and f[k] == 0:
    k += 1
  g = f[k:]
  w = [0] * n                                     # Horner: w = g(A) y
  for c in reversed(g):
    w = _apply(rows, w, p) if any(w) else w
    prods += 1
    w = [(a + c * b) % p for a, b in zip(w, y)]
  z = w; steps = 0
  while any(z) and steps <= k + 2:
    nz = _apply(rows, z, p); prods += 1; steps += 1
    if not any(nz):
      return z, prods, L
    z = nz
  return None, prods, L
def _rank(rows, n, p):
  M = [[0] * n for _ in range(n)]
  for i, r_ in enumerate(rows):
    for j, c in r_:
      M[i][j] = (M[i][j] + c) % p
  rk = 0
  for col in range(n):
    piv = next((i for i in range(rk, n) if M[i][col]), None)
    if piv is None:
      continue
    M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][col], -1, p)
    for i in range(rk + 1, n):
      if M[i][col]:
        f = M[i][col] * inv % p; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
    rk += 1
  return rk
def wiedemann_toys(seed=1, sizes=((40, 4, 6), (80, 6, 8), (160, 8, 8)), trials=10):
  """per size: runs, nonzero kernel vectors returned (A z = 0, z != 0: the method's guarantee), toys whose
  exact rank is n - 1, and among those the runs returning a multiple of the planted kernel vector."""
  rng = random.Random(seed); out = []
  for n, dense, weight in sizes:
    ker = 0; corank1 = 0; planted = 0; maxprods = 0
    for _ in range(trials):
      rows, v = _toy_matrix(n, dense, weight, rng, R_ORDER)
      z, prods, L = wiedemann_kernel(rows, n, rng, R_ORDER)
      maxprods = max(maxprods, prods)
      good = z is not None and any(z) and not any(_apply(rows, z, R_ORDER))
      ker += good
      if _rank(rows, n, R_ORDER) == n - 1:
        corank1 += 1
        if good:
          j = next(i for i in range(n) if v[i]); s = z[j] * pow(v[j], -1, R_ORDER) % R_ORDER
          planted += all((s * v[i] - z[i]) % R_ORDER == 0 for i in range(n))
    out.append(dict(n=n, dense=dense, weight=weight, trials=trials, kernel_vector=ker, corank_one=corank1,
                    planted_recovered=planted, max_products=maxprods, bound_3n_plus_3=3 * n + 3))
  return out
# ---------------------------------------------------------------------------------------------
# (3) Signatures of K_f and K_g (number of Schirokauer columns = unit ranks): exact integer
# norm polynomials N(s)(X) = Res_y(h, s(X, y)) by signed Bareiss determinants and exact
# interpolation, and Sturm counts of their real roots (stdlib, exact rationals).
def _signed_det(m):
  m = [row[:] for row in m]; n = len(m); sign = 1; prev = 1
  for k in range(n - 1):
    if m[k][k] == 0:
      r_ = next((j for j in range(k + 1, n) if m[j][k]), None)
      if r_ is None:
        return 0
      m[k], m[r_] = m[r_], m[k]; sign = -sign
    for i in range(k + 1, n):
      for j in range(k + 1, n):
        m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
    prev = m[k][k]
  return sign * m[-1][-1]
def norm_poly_exact(terms, deg):
  import common12 as C
  from fractions import Fraction as Fr
  def elt(xv):
    s = [0] * 6
    for d, c in terms:
      for i, ci in enumerate(c):
        s[i] += ci * xv ** d
    return s
  def nrm(a):
    cols = [C.mul(a, [0] * i + [1]) for i in range(6)]
    return _signed_det([[cols[j][i] for j in range(6)] for i in range(6)])
  n = 6 * deg + 1; xs = list(range(n)); ys = [Fr(nrm(elt(x))) for x in xs]
  for j in range(1, n):
    for i in range(n - 1, j - 1, -1):
      ys[i] = (ys[i] - ys[i - 1]) / (xs[i] - xs[i - j])
  poly = [ys[-1]]
  for i in range(n - 2, -1, -1):
    poly = [-xs[i] * poly[0] + ys[i]] + [poly[k - 1] - xs[i] * poly[k] for k in range(1, len(poly))] + [poly[-1]]
  assert all(c.denominator == 1 for c in poly)
  return [int(c) for c in poly]
def _prim(a):
  from math import gcd
  g = 0
  for c in a:
    g = gcd(g, c)
  return [c // g for c in a] if g > 1 else a
def _rem(a, b):
  from fractions import Fraction as Fr
  a = [Fr(c) for c in a]
  while len(a) >= len(b) and any(a):
    q = a[-1] / b[-1]; s = len(a) - len(b)
    for i, c in enumerate(b):
      a[s + i] -= q * c
    a.pop()
    while a and a[-1] == 0:
      a.pop()
  from math import lcm
  den = 1
  for c in a:
    den = lcm(den, c.denominator)
  return _prim([int(c * den) for c in a]) if a else []
def real_roots(poly):
  d = [i * c for i, c in enumerate(poly)][1:]
  seq = [_prim(poly), _prim(d)]
  while len(seq[-1]) > 1:
    r_ = _rem(seq[-2], seq[-1])
    if not r_:
      break
    seq.append([-c for c in r_])
  def changes(vals):
    vals = [v for v in vals if v != 0]
    return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))
  at_neg = [c[-1] * (-1) ** (len(c) - 1) for c in seq]; at_pos = [c[-1] for c in seq]
  return changes(at_neg) - changes(at_pos), len(seq[-1]) == 1
def signatures():
  import common12 as C
  g_terms = [(2, [1]), (0, [0, C.U])]
  out = {}
  for name, terms, deg in (('f', C.TERMS, 12), ('g', g_terms, 2)):
    P = norm_poly_exact(terms, deg)
    r1, squarefree = real_roots(P)
    n = 6 * deg; r2 = (n - r1) // 2
    out[name] = dict(degree=n, r1=r1, r2=r2, unit_rank=r1 + r2 - 1, squarefree_over_Q=squarefree)
  out['schirokauer_columns'] = out['f']['unit_rank'] + out['g']['unit_rank']
  return out
if __name__ == "__main__":
  print(check()); print(wiedemann_toys()); print(signatures())
