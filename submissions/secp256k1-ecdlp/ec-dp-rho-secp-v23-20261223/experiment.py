#!/usr/bin/env python3
"""secp256k1 DP-rho v23 checks, slices 1-11 (gate/score, kernel/canon,
walk/perturb/dx=0/cycles, Shamir, success toy, PRF, layouts/memory,
liveness, register allocation, collision, heuristics, degenerates).
Seed JSON on stdin
(argv/default fallback); one JSON object out. Routing sim is
experiment_routing.py, shipped as standalone evidence."""
import hashlib, itertools, json, math, os, random, re, sys

P = (1 << 256) - (1 << 32) - 977
R_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
C_CONST = (1 << 32) + 977; MASK64 = (1 << 64) - 1
BETA = (0xc1396c28719501ee | (0x9cf0497512f58995 << 64)
    | (0x6e64479eac3434e9 << 128) | (0x7ae96a2b657c0710 << 192))
M_MUL = S_SQR = 121; CANON = 166; CANON_WORST = 170  # parity fold
FIELD_CANON = 5*M_MUL + S_SQR + CANON  # 892 expected
UNROLL = 4; BATCH = 1 << 16  # A/C x4; B: 12-body + 4 epilogue
PHASE_A, PHASE_B, PHASE_C, EXTRAS = 36.5, 4.5, 63.5, 11
PER_STEP = FIELD_CANON + PHASE_A + PHASE_B + PHASE_C + EXTRAS  # 1007.5
GATE_G, CAP_K, WASTE = 0.390531, 4.0, 0.0012; THETA = 3*2.0**-38
PER_DP = 10048; CLAIM = 125.70; WORST_STEP = 1109.5

def gate_checks(seed):
  n_o = R_ORDER / 6.0; s_open = 1.0 - math.exp(-CAP_K**2 / 2.0)
  e_min_coeff = math.sqrt(math.pi / 2.0)*math.erf(CAP_K / math.sqrt(2.0))
  log2_e_min = 0.5*math.log2(n_o) + math.log2(e_min_coeff)
  cold_log2 = math.log2(GATE_G) + log2_e_min
  score = cold_log2 + math.log2(PER_STEP / 1000.0) + math.log2(1 + WASTE)
  assert abs(s_open - 0.99966454) < 1e-8, s_open
  assert abs(e_min_coeff - 1.25323475) < 1e-7, e_min_coeff
  assert GATE_G*s_open >= 0.39015 and abs(GATE_G*s_open - 0.390400) < 1e-6
  assert abs(log2_e_min - 127.033175) < 1e-5, log2_e_min
  assert abs(cold_log2 - 125.676684) < 1e-5, cold_log2
  assert abs(score - 125.689194) < 1e-5, score
  assert score <= CLAIM and CLAIM - score > 0.010
  assert FIELD_CANON == 892 and PER_STEP == 1007.5
  assert BATCH % UNROLL == 0 and 3*2/UNROLL == 1.5  # priced loop/step
  # break-evens: claim / account best 125.72
  for target, expect in ((CLAIM, 1015.1), (125.72, 1029.2)):
    be = 1000.0*2**(target - cold_log2) / (1 + WASTE)
    assert abs(be - expect) < 0.2, (target, be)
  assert abs(math.log2(PER_DP*THETA) - (-23.12)) < 0.01
  assert abs(math.log2(THETA) + log2_e_min - 90.618) < 0.01
  assert abs(math.log2(THETA) + math.log2(CAP_K) + 0.5*math.log2(n_o) - 92.292) < 0.01
  # M+1: +7/step (5 muls+sqr+canon mul); parity flip f=1: +4/step
  s_m1 = cold_log2 + math.log2((PER_STEP + 7) / 1000.0) + math.log2(1 + WASTE)
  assert abs(s_m1 - 125.699183) < 1e-5 and s_m1 <= CLAIM, s_m1
  s_f1 = cold_log2 + math.log2((PER_STEP + 4) / 1000.0) + math.log2(1 + WASTE)
  assert abs(s_f1 - 125.694911) < 1e-5 and s_f1 <= CLAIM, s_f1
  return {"s_open": round(s_open, 8), "cold_success": round(GATE_G * s_open, 6),
      "log2_e_min": round(log2_e_min, 6), "cold_log2_steps": round(cold_log2, 6),
      "score": round(score, 6), "per_step": PER_STEP,
      "score_m_plus_1": round(s_m1, 6),
      "score_flip_rate_1": round(s_f1, 6)}

def _parse_asm(text):
  prog, labels = [], {}
  for line in text.splitlines():
    line = line.split("//")[0].strip()
    if not line or line.startswith("."): continue
    if line.endswith(":"): labels[line[:-1]] = len(prog); continue
    prog.append([p.strip() for p in line.replace(",", " ").split()])
  for ins in prog:  # resolve branch labels to instruction indices
    if ins[0].startswith("b.") and ins[1] in labels:
      ins[1] = str(labels[ins[1]])
  return prog

def _run_asm(prog, regs, mem=None, stats=None):
  mem = {} if mem is None else mem; flags = {"C": 0, "Z": 0}
  def get(r):
    return 0 if r == "xzr" else regs[r]
  def put(r, v):
    if r != "xzr": regs[r] = v & MASK64
  def cond(cc):
    return {"eq": flags["Z"] == 1, "ne": flags["Z"] == 0,
        "cc": flags["C"] == 0, "cs": flags["C"] == 1}[cc]
  pc = 0
  while pc < len(prog):
    ins = prog[pc]; pc += 1
    if stats is not None: stats[0] += 1
    op, a = ins[0], ins[1:]
    if op == "tst":  # ands xzr, rn, #imm: Z iff rn&imm==0, C=V=0
      flags["Z"] = 1 if get(a[0]) & int(a[1].lstrip("#")) == 0 else 0
      flags["C"] = 0
    elif op in ("b.eq", "b.ne"):
      if cond(op[2:]): pc = int(a[0])
    elif op in ("cbz", "cbnz"):
      if (get(a[0]) == 0) == (op == "cbz"): pc = int(a[1])
    elif op == "mul":
      put(a[0], get(a[1])*get(a[2]))
    elif op == "umulh":
      put(a[0], (get(a[1])*get(a[2])) >> 64)
    elif op in ("adds", "adcs", "adc"):
      cin = flags["C"] if op in ("adcs", "adc") else 0
      total = get(a[1]) + get(a[2]) + cin
      put(a[0], total)
      if op in ("adds", "adcs"):
        flags["C"] = 1 if total >> 64 else 0
        flags["Z"] = 1 if (total & MASK64) == 0 else 0
    elif op in ("subs", "sbcs"):
      borrow = 0 if op == "subs" else 1 - flags["C"]
      total = get(a[1]) - get(a[2]) - borrow
      put(a[0], total)
      flags["C"] = 1 if total >= 0 else 0
      flags["Z"] = 1 if (total & MASK64) == 0 else 0
    elif op == "mov":
      put(a[0], get(a[1]))
    elif op == "csel":
      put(a[0], get(a[1]) if cond(a[3]) else get(a[2]))
    elif op in ("ldp", "stp"):
      base = get(a[2].lstrip("[")); imm = int(a[3].rstrip("]").lstrip("#"))
      if op == "ldp":
        put(a[0], mem[base + imm]); put(a[1], mem[base + imm + 8])
      else:
        mem[base + imm] = get(a[0]); mem[base + imm + 8] = get(a[1])
    else:
      raise ValueError("unmodelled op " + op)
  return regs, mem

def _poison():
  return {f"x{i}": 0xDEADBEEF00000000 + i for i in range(31)}

def _limbs(regs, base):
  return sum(regs[f"x{base+i}"] << (64*i) for i in range(4))

def _set_limbs(regs, base, v):
  for i in range(4):
    regs[f"x{base+i}"] = (v >> (64*i)) & MASK64

EDGES = [0, 1, 2, P - 1, P - 2, (P - 1) // 2, (P + 1) // 2, 1 << 255,
    C_CONST, C_CONST - 1, (1 << 64) - 1, 1 << 64, (1 << 192) - 1]

def kernel_checks(seed):
  out = {}
  for name, src, sha, sqr in (("fe_mul", FE_MUL_SRC, FE_MUL_SHA256, False),
                ("fe_sqr", FE_SQR_SRC, FE_SQR_SHA256, True)):
    assert hashlib.sha256(src.encode()).hexdigest() == sha, name
    sib = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + ".s")
    if os.path.exists(sib):
      with open(sib) as fh:
        assert hashlib.sha256(fh.read().encode()).hexdigest() == sha, sib
    prog = _parse_asm(src)
    assert len(prog) == 121, (name, len(prog))
    rng = random.Random(seed ^ (0x5EED if sqr else 0xFE11))
    cases = [(x, x) for x in EDGES]
    cases += [(x, y) for x in EDGES for y in EDGES[:6]]
    for _ in range(3000):
      a = rng.randrange(P)
      cases.append((a, a if sqr else rng.randrange(P)))
    for a, b in cases:
      regs = _poison(); _set_limbs(regs, 0, a); _set_limbs(regs, 4, b)
      regs["x19"] = C_CONST
      regs, _ = _run_asm(prog, regs)
      assert _limbs(regs, 8) == (a*b) % P, (name, hex(a), hex(b))
      assert _limbs(regs, 0) == a and _limbs(regs, 4) == b, "inputs clobbered"
    out[name] = {"instructions": len(prog), "cases": len(cases)}
  return out

def canon_checks(seed):
  assert hashlib.sha256(FE_CANON_SRC.encode()).hexdigest() == FE_CANON_SHA256
  sib = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fe_canon.s")
  if os.path.exists(sib):
    with open(sib) as fh:
      assert hashlib.sha256(fh.read().encode()).hexdigest() == FE_CANON_SHA256
  assert pow(BETA, 3, P) == 1 and (1 + BETA + pow(BETA, 2, P)) % P == 0
  prog = _parse_asm(FE_CANON_SRC)
  assert len(prog) == CANON_WORST, len(prog)  # static/worst; exp. 166
  assert prog[14:135] == _parse_asm(FE_MUL_SRC), "canon mul splice != fe_mul"
  step, rec = 0x100000, 0x200000; rng = random.Random(seed ^ 0xCA10)
  cases = [(x, y) for x in EDGES for y in EDGES]
  cases += [(rng.randrange(P), rng.randrange(P)) for _ in range(3000)]
  regimes = {"min_x": 0, "min_bx": 0, "min_b2x": 0, "y_flip": 0, "y_keep": 0}
  for x, y in cases:
    regs = _poison(); _set_limbs(regs, 0, x); _set_limbs(regs, 8, y)
    regs["x19"], regs["x24"], regs["x25"] = C_CONST, step, rec
    mem = {step - 32 + 8*i: (BETA >> (64*i)) & MASK64 for i in range(4)}
    mem.update({rec + 32 + 8*i: 0xAAAAAAAAAAAAAAAA for i in range(4)})
    stats = [0]; regs, mem = _run_asm(prog, regs, mem, stats); xc = _limbs(regs, 0)
    assert stats[0] == (162 if y % 2 == 0 else 170), (y, stats)  # branch
    yc = sum(mem[rec + 32 + 8*i] << (64*i) for i in range(4))
    bx, b2x = BETA*x % P, pow(BETA, 2, P)*x % P
    assert xc == min(x, bx, b2x), (hex(x), hex(xc))
    assert yc == (y if y % 2 == 0 else P - y) and yc % 2 == 0, (hex(y), hex(yc))
    assert regs["x19"] == C_CONST and regs["x24"] == step and regs["x25"] == rec
    regimes["min_x" if xc == x else "min_bx" if xc == bx else "min_b2x"] += 1
    regimes["y_flip" if yc != y else "y_keep"] += 1
  assert all(v > 0 for v in regimes.values()), regimes
  return {"static": len(prog), "expected": CANON, "cases": len(cases),
      "regimes": regimes}

GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
LAMBDA = 0x5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72
K_PROD = 1 << 28; DP_LIMIT = 1 << 218

def ec_add(pt, qt):
  if pt is None: return qt
  if qt is None: return pt
  x1, y1 = pt; x2, y2 = qt
  if x1 == x2 and (y1 + y2) % P == 0: return None
  if pt == qt:
    lam = 3*x1*x1*pow(2*y1, P - 2, P) % P
  else:
    lam = (y2 - y1)*pow(x2 - x1, P - 2, P) % P
  x3 = (lam*lam - x1 - x2) % P; return x3, (lam*(x1 - x3) - y1) % P

def ec_mul(k, pt):
  """Jacobian double-and-add (a=0); test scaffolding only."""
  def dbl(x, y, z):
    if z == 0 or y == 0: return 0, 1, 0
    yy = y*y % P; s = 4*x*yy % P; m = 3*x*x % P
    x3 = (m*m - 2*s) % P
    return x3, (m*(s - x3) - 8*yy*yy) % P, 2*y*z % P
  def add(x1, y1, z1, x2, y2, z2):
    if z1 == 0: return x2, y2, z2
    if z2 == 0: return x1, y1, z1
    z1z1, z2z2 = z1*z1 % P, z2*z2 % P; u1, u2 = x1*z2z2 % P, x2*z1z1 % P
    s1, s2 = y1*z2*z2z2 % P, y2*z1*z1z1 % P
    if u1 == u2: return dbl(x1, y1, z1) if s1 == s2 else (0, 1, 0)
    h, r = (u2 - u1) % P, (s2 - s1) % P; hh, hhh = h*h % P, h*h*h % P
    x3 = (r*r - hhh - 2*u1*hh) % P
    return x3, (r*(u1*hh - x3) - s1*hhh) % P, h*z1*z2 % P
  acc, cur = (0, 1, 0), (pt[0], pt[1], 1)
  while k:
    if k & 1: acc = add(*acc, *cur)
    cur = dbl(*cur); k >>= 1
  if acc[2] == 0: return None
  zi = pow(acc[2], P - 2, P); return acc[0]*zi*zi % P, acc[1]*zi**3 % P

def canon(pt):
  """(min(x,beta x,beta^2 x), even{y,p-y}, i, s): c(P)=[s*lambda^i]P,
  s=+1 iff y even (y=0 -> yc=0), else -1."""
  x, y = pt; xs = [x, BETA*x % P, pow(BETA, 2, P)*x % P]
  i = min(range(3), key=lambda t: xs[t]); s = 1 if y % 2 == 0 else -1
  return xs[i], (y if s == 1 else P - y), i, s

def is_dp(xc):
  return xc < DP_LIMIT

def init_state(pt, kbits):
  """Trail start: canonical rep, offset=partition(start)<<6, no perturb."""
  xc, yc, _, _ = canon(pt); return xc, yc, (xc & ((1 << kbits) - 1)) << 6

def _dx_zero(dx):
  """Phase-A dx=0 test: cbnz dx3,proceed (1); handler orr/orr/cbz
  subst (3 more, worst total 4). False trigger (dx3=0, dx!=0) falls
  through unsubstituted. Returns (is_zero, instructions)."""
  if dx >> 192: return False, 1
  low = (dx & MASK64) | ((dx >> 64) & MASK64) | ((dx >> 128) & MASK64)
  return low == 0, 4

def walk_batch(states, table, kbits):
  """Priced walk step, lane-wise (proof A/B/C). A: dx=RX-xc, dy=RY-yc;
  dx=0 substitutes R_{j+1 mod K} once (stored offset updated), a
  second dx=0 marks the lane dead (dx=1, dy=0, discarded). B: batch
  prefix products + Fermat inversion. C: lambda=dy/dx, X3, Y3,
  canonicalise, DP test xc_new<2^218, broad perturb (partition ==
  used index -> store (used+1) mod K). Prod K=2^28; toy kbits smaller."""
  k = 1 << kbits; lanes = []
  for xc, yc, offset in states:
    assert offset % 64 == 0 and offset >> 6 < k
    j = offset >> 6; rx, ry = table[j]
    dx, dy = (rx - xc) % P, (ry - yc) % P; substituted = dead = False
    if _dx_zero(dx)[0]:
      substituted = True; j = (j + 1) % k
      rx, ry = table[j]; dx, dy = (rx - xc) % P, (ry - yc) % P
      if _dx_zero(dx)[0]: dead, dx, dy = True, 1, 0
    lanes.append([xc, yc, j, rx, ry, dx, dy, substituted, dead])
  prefix, acc = [], 1
  for lane in lanes:
    prefix.append(acc); acc = acc*lane[5] % P
  inv_acc = pow(acc, P - 2, P)  # Fermat inversion, phase B
  out = [None]*len(lanes)
  for idx in range(len(lanes) - 1, -1, -1):
    xc, yc, j, rx, ry, dx, dy, substituted, dead = lanes[idx]
    inv_dx = inv_acc*prefix[idx] % P; inv_acc = inv_acc*dx % P
    if dead:
      out[idx] = {"state": None, "used": j, "substituted": True,
            "dead": True, "dp": False, "j_new": None,
            "stored_j": None, "u": None}
      continue
    lam = dy*inv_dx % P; x3 = (lam*lam - xc - rx) % P
    y3 = (lam*(xc - x3) - yc) % P; xc_new, yc_new, i, s = canon((x3, y3))
    j_new = xc_new & (k - 1); stored_j = (j + 1) % k if j_new == j else j_new
    out[idx] = {"state": (xc_new, yc_new, stored_j << 6), "used": j,
          "substituted": substituted, "dead": False,
          "dp": is_dp(xc_new), "j_new": j_new,
          "stored_j": stored_j, "u": (i, s)}
  return out

def ref_step(state, table, kbits):
  """Affine reference: c(P)+R_used, brute-force canon; same dx=0/
  perturb spec, per-lane inverse, no batch inversion."""
  k = 1 << kbits; xc, yc, offset = state
  j = offset >> 6; substituted = False
  if table[j][0] == xc:
    substituted = True; j = (j + 1) % k
    if table[j][0] == xc:
      return {"state": None, "used": j, "substituted": True,
          "dead": True, "dp": False, "j_new": None,
          "stored_j": None, "u": None}
  xc_new, yc_new, i, s = canon(ec_add((xc, yc), table[j])); j_new = xc_new & (k - 1)
  stored_j = (j + 1) % k if j_new == j else j_new
  return {"state": (xc_new, yc_new, stored_j << 6), "used": j,
      "substituted": substituted, "dead": False,
      "dp": is_dp(xc_new), "j_new": j_new,
      "stored_j": stored_j, "u": (i, s)}

def _cycle_enumeration():
  """Fruitless-cycle identity-closure patterns under broad perturb
  (used indices never repeat adjacently, cyclically). Length-l cycle
  a_{i+1}=u_i(a_i+t[m_i]), u_i order-6, closes identically iff
  prod u_i=1 and per distinct m the coefficient roots sum to 0.
  Primitive only; deterministic, no per-lap probability."""
  zeta = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]

  def partitions(l):
    out = []
    def rec(i, assign, nblocks):
      if i == l:
        if assign[l - 1] != assign[0]: out.append(tuple(assign))
        return
      for b in range(nblocks + 1):
        if i > 0 and b == assign[i - 1]: continue
        assign.append(b); rec(i + 1, assign, max(nblocks, b + 1))
        assign.pop()
    rec(0, [], 0); return out

  def coeff_exps(uexp, l):
    acc, cexp = 0, []
    for i in range(l - 1, -1, -1):
      acc = (acc + uexp[i]) % 6; cexp.append(acc)
    return cexp[::-1]

  def closes(mpat, uexp, l):
    if sum(uexp) % 6: return False
    blocks = {}
    for pos, b in enumerate(mpat):
      blocks.setdefault(b, []).append(pos)
    cexp = coeff_exps(uexp, l)
    return all(sum(zeta[cexp[i]][0] for i in blk) == 0
         and sum(zeta[cexp[i]][1] for i in blk) == 0
         for blk in blocks.values())

  def is_repetition(mpat, uexp, l):
    for per in range(1, l):
      if l % per: continue
      if (all(mpat[i] == mpat[i % per] for i in range(l))
          and all(uexp[i] == uexp[i % per] for i in range(l))
          and closes(mpat[:per], uexp[:per], per)):
        return True
    return False

  result = {}
  for l in range(2, 7):
    valid = {}; parts = []
    for mpat in partitions(l):
      blocks = {}
      for pos, b in enumerate(mpat):
        blocks.setdefault(b, []).append(pos)
      parts.append((mpat, len(blocks), list(blocks.values())))
    for uexp in itertools.product(range(6), repeat=l):
      if sum(uexp) % 6: continue
      cval = [zeta[e] for e in coeff_exps(uexp, l)]
      for mpat, d, blocks in parts:
        if all(sum(cval[i][0] for i in blk) == 0 and sum(cval[i][1] for i in blk) == 0
           for blk in blocks):
          if not is_repetition(mpat, uexp, l): valid[d] = valid.get(d, 0) + 1
    result[l] = valid
  return result

def walk_checks(seed):
  rng = random.Random(seed ^ 0x9A17); g = GX, GY
  assert (GY*GY - GX**3 - 7) % P == 0; assert ec_mul(R_ORDER, g) is None
  assert ec_mul(R_ORDER - 1, g) == (GX, P - GY)
  assert (LAMBDA*LAMBDA + LAMBDA + 1) % R_ORDER == 0
  assert ec_mul(LAMBDA, g) == (BETA*GX % P, GY)
  for x in (0, DP_LIMIT - 1, DP_LIMIT, DP_LIMIT + 1, P - 1):
    assert is_dp(x) == (((x >> 192) & 0xfffffffffc000000) == 0)
  assert K_PROD == 1 << 28 and DP_LIMIT == 1 << 218

  kbits, k = 4, 16  # toy K=16, production rules
  table = [ec_mul(rng.randrange(1, R_ORDER), g) for _ in range(k)]
  for rx, ry in table:  # plain stored entries, on curve
    assert (ry*ry - rx**3 - 7) % P == 0
  states = [init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits) for _ in range(16)]
  for xc, yc, offset in states:  # trail-start offset, no perturb
    assert offset == (xc & (k - 1)) << 6; assert canon((xc, yc))[:2] == (xc, yc)
  prev_used = [None]*len(states); perturb = dp_hits = steps = flips = 0
  for _ in range(64):
    got = walk_batch(states, table, kbits)
    for idx, (state, res) in enumerate(zip(states, got)):
      assert res == ref_step(state, table, kbits), (idx, res)
      assert not res["dead"] and not res["substituted"]
      assert res["used"] != prev_used[idx]  # never repeat adjacently
      prev_used[idx] = res["used"]; perturb += res["stored_j"] != res["j_new"]
      flips += res["u"][1] == -1  # parity flip: pre-canon y odd
      dp_hits += res["dp"]; steps += 1
    states = [res["state"] for res in got]
  assert perturb > 0, "toy run never exercised broad perturb"
  assert 0.35 < flips/steps < 0.65, flips/steps  # parity flip ~1/2

  pt = ec_mul(rng.randrange(1, R_ORDER), g)
  variants = [(pow(BETA, i, P) * pt[0] % P, pt[1] if s == 1 else P - pt[1])
        for i in range(3) for s in (1, -1)]
  merged = [init_state(v, kbits) for v in variants]
  assert len(set(merged)) == 1
  for _ in range(32):
    res = walk_batch(merged, table, kbits)
    assert len({r["state"] for r in res}) == 1; assert len({r["used"] for r in res}) == 1
    merged = [r["state"] for r in res]

  def scenario(table_mod, state):
    tab = list(table)  # generic entries reused
    table_mod(tab, state)
    got = walk_batch([state], tab, kbits)[0]
    assert got == ref_step(state, tab, kbits), got
    return got

  # dx handler: top-limb test, false trigger proceeds unsubstituted
  assert _dx_zero(0) == (True, 4) and _dx_zero(1) == (False, 4)
  assert _dx_zero((1 << 192) - 1) == (False, 4)
  assert _dx_zero(1 << 192) == (False, 1) and _dx_zero(P - 1) == (False, 1)
  st0 = init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits); j0 = st0[2] >> 6
  for delta in (1, (1 << 192) - 1, 1 << 192):
    got = scenario(lambda tab, st, d=delta: tab.__setitem__(
        j0, ((st[0] + d) % P, st[1])), st0)
    assert not got["substituted"] and not got["dead"] and got["used"] == j0
  # dx=0 once: R_j=-c(P); perturb compares vs substituted j+1
  seen = {"j_new_eq_original": 0, "j_new_eq_substituted": 0}
  for _ in range(4000):
    if all(seen.values()): break
    state = init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits)
    j = state[2] >> 6
    if j > k - 3: continue
    got = scenario(lambda tab, st, j=j: tab.__setitem__( j, (st[0], P - st[1])), state)
    assert got["substituted"] and not got["dead"] and got["used"] == j + 1
    if got["j_new"] == j:
      assert got["stored_j"] == j  # no perturb vs original index
      seen["j_new_eq_original"] += 1
    if got["j_new"] == j + 1:
      assert got["stored_j"] == j + 2  # perturb vs substituted index
      seen["j_new_eq_substituted"] += 1
  assert all(seen.values()), seen

  # dx=0 twice: dead lane, no third substitution, batch unpoisoned
  state = init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits); j = state[2] >> 6
  if j > k - 3: state = state[0], state[1], 0; j = 0
  tab = [ec_mul(rng.randrange(1, R_ORDER), g) for _ in range(k)]
  tab[j] = state[0], state[1]
  tab[j + 1] = state[0], P - state[1]
  other = init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits)
  got, got_other = walk_batch([state, other], tab, kbits)
  assert got["dead"] and got["state"] is None and got["used"] == j + 1
  assert got_other == ref_step(other, tab, kbits) and not got_other["dead"]

  # R_j in the orbit of P via beta (RX=beta*xc != xc) is not dx=0
  got = scenario(lambda tab, st, j=j: tab.__setitem__( j, (BETA*st[0] % P, st[1])), state)
  assert not got["substituted"] and not got["dead"] and got["used"] == j

  # wraps: perturb K-1->0 stored; dx=0 substitution K-1->0 used
  base = init_state(ec_mul(rng.randrange(1, R_ORDER), g), kbits)
  state = base[0], base[1], (k - 1) << 6
  for _ in range(4000):
    entry = ec_mul(rng.randrange(1, R_ORDER), g)
    got = scenario(lambda tab, st, e=entry: tab.__setitem__(k - 1, e), state)
    if got["j_new"] == k - 1:
      assert got["used"] == k - 1 and got["stored_j"] == 0
      break
  else:
    raise AssertionError("perturb wrap case not found")
  got = scenario(lambda tab, st: tab.__setitem__(k - 1, (st[0], st[1])), state)
  assert got["substituted"] and got["used"] == 0 and not got["dead"]

  cycles = _cycle_enumeration()
  assert cycles[2] == cycles[3] == cycles[5] == {}, cycles
  assert cycles[4] == {2: 6} and cycles[6] == {2: 24, 3: 144}, cycles
  coeff4 = cycles[4][2] / 6**4  # entry rate coeff4 / K^2
  assert abs(coeff4 - 0.00462963) < 1e-8 and coeff4 < 0.1
  return {"toy_k": k, "walk_steps_compared": steps,
      "perturb_triggers": perturb, "dp_hits": dp_hits,
      "merged_orbit_variants": 6, "dx0_cases": seen,
      "parity_flip_rate": round(flips/steps, 4), "dx_handler_cases": 5,
      "cycle_patterns": {str(l): cycles[l] for l in cycles},
      "length4_entry_coeff_over_k2": round(coeff4, 8)}

# --- Slice 3: Shamir preprocessing (proof Algorithm/Cost ledger).
# (emulated below), canonical out. Counts incl. load/store allowance
#     Needs one operand canonical, other <2^256 (no 4-limb overflow).
#   canonical sub 16: proof 10-insn sequence +6. canonicalise 12:
MASK256 = (1 << 256) - 1

def _lazy_add(a, b, cnt):
  assert 0 <= a <= MASK256 and 0 <= b <= MASK256 and min(a, b) < P
  s, carry = (a + b) & MASK256, (a + b) >> 256; r = s + (C_CONST if carry else 0)
  assert r <= MASK256 and r % P == (a + b) % P
  cnt[0] += 16; return r

def _canon_sub(a, b, cnt):
  assert 0 <= a < P and 0 <= b < P
  cnt[0] += 16; return (a - b) % P

def _canonicalise(r, cnt):
  assert 0 <= r <= MASK256
  cnt[0] += 12; return r - P if r >= P else r

def _small_mul(k, a, cnt):
  assert 0 <= a < P and 1 < k <= 5292
  carry, out = 0, 0
  for i in range(4):
    total = k*((a >> (64*i)) & MASK64) + carry
    out |= (total & MASK64) << (64*i)
    carry = total >> 64
  r = out + carry*C_CONST
  if r > MASK256: r = r - (1 << 256) + C_CONST
  assert r <= MASK256 and r % P == (k*a) % P
  cnt[0] += 31; return r

def _fmul(a, b, cnt):
  assert 0 <= a <= MASK256 and 0 <= b <= MASK256
  cnt[0] += 145; return (a*b) % P

def _hom_dbl(pt, cnt):
  """4M+4S: X3=2XY(Y^2-63Z^2), Y3=(Y^2+63Z^2)^2-5292Z^4, Z3=8Y^3Z.
  Identity (0:Y:0)->(0:Y^4:0); else Y,Z!=0 so Z3!=0. X lazy out."""
  x, y, z = pt; yy, zz = _fmul(y, y, cnt), _fmul(z, z, cnt)
  s63 = _canonicalise(_small_mul(63, zz, cnt), cnt); t = _canon_sub(yy, s63, cnt)
  u = _lazy_add(yy, s63, cnt); xy_t = _fmul(_fmul(x, y, cnt), t, cnt)
  x3 = _lazy_add(xy_t, xy_t, cnt)
  y3 = _canon_sub(_fmul(u, u, cnt), _canonicalise(_small_mul(5292, _fmul(zz, zz, cnt),
                      cnt), cnt), cnt)
  z3 = _canonicalise(_small_mul(8, _fmul(_fmul(yy, y, cnt), z, cnt), cnt), cnt)
  return x3, y3, z3

def _hom_add(p1, p2, cnt):
  """RCB complete addition a=0, 12M+0S; w=21*t2, u=t1-w, v=t1+w;
  X3=t3*u-21*t4*t5, Y3=u*v+63*t0*t5, Z3=t4*v+3*t0*t3. No branch
  for identity/equal/negation. Out: X/Z canonical, Y lazy."""
  x1, y1, z1 = p1; x2, y2, z2 = p2
  t0 = _fmul(x1, x2, cnt); t1 = _fmul(y1, y2, cnt)
  t2 = _fmul(z1, z2, cnt)
  t3 = _canon_sub(_canon_sub( _fmul(_lazy_add(x1, y1, cnt), _lazy_add(x2, y2, cnt), cnt),
    t0, cnt), t1, cnt)
  t4 = _canon_sub(_canon_sub( _fmul(_lazy_add(y1, z1, cnt), _lazy_add(y2, z2, cnt), cnt),
    t1, cnt), t2, cnt)
  t5 = _canon_sub(_canon_sub( _fmul(_lazy_add(x1, z1, cnt), _lazy_add(x2, z2, cnt), cnt),
    t0, cnt), t2, cnt)
  w = _canonicalise(_small_mul(21, t2, cnt), cnt)
  u = _canon_sub(t1, w, cnt); v = _lazy_add(t1, w, cnt)
  x3 = _canon_sub(_fmul(t3, u, cnt), _canonicalise(_small_mul(21, _fmul(t4, t5, cnt),
                      cnt), cnt), cnt)
  y3 = _lazy_add(_fmul(u, v, cnt), _small_mul(63, _fmul(t0, t5, cnt), cnt), cnt)
  t0t3 = _fmul(t0, t3, cnt); c3 = _lazy_add(_lazy_add(t0t3, t0t3, cnt), t0t3, cnt)
  z3 = _canonicalise(_lazy_add(_fmul(t4, v, cnt), c3, cnt), cnt); return x3, y3, z3

def _shamir(alpha, beta, q, cnt):
  """256 MSB-first iters: dbl + complete add of addend selected by
  (alpha,beta) bits from {identity,G,Q,G+Q}; select/loop 32/iter.
  Identity iff Z=0 (then X=0, Y!=0), via Z-limb OR + cbz (8)."""
  assert q is not None and q[0] != 0, "Q identity: input check"
  g = (GX, GY, 1); qq = (q[0], q[1], 1)
  gq = _hom_add(g, qq, cnt)  # once/run, <2^13; kept projective
  tab = [(0, 1, 0), g, qq, gq]; acc = (0, 1, 0)
  for i in range(255, -1, -1):
    before = cnt[0]; acc = _hom_dbl(acc, cnt)
    acc = _hom_add(acc, tab[((alpha >> i) & 1) | (((beta >> i) & 1) << 1)], cnt)
    cnt[0] += 32  # addend select 24 + loop 8
    assert cnt[0] - before == 3558, cnt[0] - before
    assert all(0 <= v <= MASK256 for v in acc)
    if acc[2] == 0: assert acc[0] == 0 and acc[1] % P != 0, acc
  return acc

def _hom_affine(pt):
  x, y, z = pt
  if z == 0:
    assert x == 0 and y % P != 0
    return None
  zi = pow(z, P - 2, P); return x*zi % P, y % P*zi % P  # 2M, inside 6M allowance

def preproc_checks(seed):
  rng = random.Random(seed ^ 0x51A1); g = (GX, GY)
  # mul exact on non-canonical 4-limb inputs
  prog = _parse_asm(FE_MUL_SRC)
  nc_cases = [(a, b) for a in (P, P + 1, MASK256, MASK256 - 1) for b in (0, 1, P - 1, MASK256)]
  nc_cases += [(rng.randrange(1 << 256), rng.randrange(1 << 256)) for _ in range(200)]
  for a, b in nc_cases:
    regs = _poison(); _set_limbs(regs, 0, a); _set_limbs(regs, 4, b)
    regs["x19"] = C_CONST
    regs, _ = _run_asm(prog, regs)
    assert _limbs(regs, 8) == (a*b) % P
  cnt = [0]
  for a in EDGES + [P - 1]:
    for k in (3, 8, 21, 63, 5292):
      assert _small_mul(k, a, cnt) % P == (k*a) % P
    assert _canonicalise(a, cnt) == a % P
    assert _lazy_add(a, P - 1, cnt) % P == (a + P - 1) % P
    assert _canon_sub(a, P - 1, cnt) == (a - P + 1) % P
  pts = [None, g, (GX, P - GY), ec_mul(2, g), ec_mul(12345, g)]
  pairs = [(p, q) for p in pts for q in pts]
  pairs += [(ec_mul(rng.randrange(1, R_ORDER), g),
       ec_mul(rng.randrange(1, R_ORDER), g)) for _ in range(40)]
  for p, q in pairs:
    def hom(pt):
      if pt is None: return (0, rng.randrange(1, P), 0)
      s = rng.randrange(1, P); return tuple(v*s % P for v in (pt[0], pt[1], 1))
    c = [0]
    assert _hom_affine(_hom_add(hom(p), hom(q), c)) == ec_add(p, q)
    assert _hom_affine(_hom_dbl(hom(p), c)) == ec_add(p, p)
  cases = []
  for q in (g, (GX, P - GY), ec_mul(777, g)):
    cases += [(0, 0, q), (0, 1, q), (1, 0, q), (1, 1, q),
         (0, R_ORDER - 1, q), (R_ORDER - 1, 0, q),
         (R_ORDER - 1, R_ORDER - 1, q),
         (1 << 255, 1 << 255, q),
         (rng.randrange(R_ORDER), rng.randrange(R_ORDER), q)]
  cases += [(5, 5, (GX, P - GY)), ((1 << 128) + 1, (1 << 128) + 1, (GX, P - GY))]
  for alpha, beta, q in cases:
    c = [0]; acc = _shamir(alpha, beta, q, c)
    expect = ec_add(ec_mul(alpha, g), ec_mul(beta, q))
    assert _hom_affine(acc) == expect, (alpha, beta)
    assert (acc[2] == 0) == (expect is None)
  # per-iter: 20x145 + select/loop 32 + field/mem 626 = 3558 <=
  per_iter = 20*145 + 32 + 626; assert per_iter == 3558 and per_iter <= 3657
  assert (1 << 22) - 3888326 == 305978; assert 305978 // (4*256) == 298
  assert per_iter <= 3657 + 298
  attempt = 8448 + 64 + 8192 + 256*per_iter + 8
  entry_worst = 4*attempt + 76710  # + Fermat/affine/store
  # restart: attempt + conversion 76710 + full canon worst 170 +
  # offset/stores 4 + counter/ID/retire 128 (proof Cost ledger)
  restart = attempt + 76710 + CANON_WORST + 4 + 128
  priced = 952904 + 76710 + CANON_WORST + 4 + 128  # at 3657/iter
  assert attempt == 927560 and entry_worst == 3786950
  assert entry_worst < 3888326 < (1 << 22)
  assert restart == 1004572 and priced == 1029916
  assert restart < priced < (1 << 20) and (1 << 20) - priced == 18660
  assert 256*(145 + 145 + 6) == 75776  # Fermat inversion
  assert 2*145 <= 6*145  # affine x=X/Z,y=Y/Z
  c = [0]; _hom_add((GX, GY, 1), (GX, P - GY, 1), c)
  assert c[0] + 64 < 8192  # G+Q precompute + consts
  return {"shamir_cases": len(cases), "add_dbl_cases": len(pairs),
      "noncanonical_mul_cases": len(nc_cases),
      "per_iteration_instr": per_iter, "priced_instr": 3657,
      "absorption_per_iter": 298, "attempt_instr": attempt,
      "entry_worst_instr": entry_worst,
      "restart_expected_instr": restart}

# Toy Z_R_TOY (prime =1 mod 6), multipliers {+-LAM^i}, canon=orbit min.
# Walk c->canon(c+t_j), j from mixing partition (c mod K correlates
# with canon min, not used), broad perturb, DP iff c<theta*N_o.
R_TOY, LAM_TOY = 240007, 93894

def _toy_part(c, k):
  x = (c + 0x9E3779B9) & 0xFFFFFFFF; x = ((x ^ (x >> 16))*0x21F0AAAD) & 0xFFFFFFFF
  return (x ^ (x >> 15)) & (k - 1)

def success_checks(seed):
  assert (LAM_TOY*LAM_TOY + LAM_TOY + 1) % R_TOY == 0
  assert pow(LAM_TOY, 3, R_TOY) == 1 and LAM_TOY != 1
  assert all(pow(a, R_TOY-1, R_TOY) == 1 for a in (2, 3, 5, 7))
  units = [1, LAM_TOY, LAM_TOY**2 % R_TOY, R_TOY - 1, R_TOY - LAM_TOY, R_TOY - LAM_TOY**2 % R_TOY]
  canon = [-1]*R_TOY; canon[0] = 0
  for a in range(1, R_TOY):
    if canon[a] < 0:
      orb = [u*a % R_TOY for u in units]
      for o in orb:
        canon[o] = min(orb)
  n_o = (R_TOY - 1) // 6 + 1  # orbits incl. identity
  reps = set(canon)
  assert len(reps) == n_o and all(canon[c] == c for c in reps)
  rng = random.Random(seed ^ 0x51CE4); k_main, theta, trials = 512, 0.05, 4000
  sq = math.sqrt(n_o); cap = int(CAP_K*sq); dp_lim = theta*n_o
  opened = starts = self_merge = cold_succ = 0
  cdf_at = {int(sq): 0, int(2*sq): 0, cap: 0}
  emin = emin2 = cold_work = 0.0; delays = []
  for _ in range(trials):
    if rng.random() >= GATE_G:  # independent gate coin
      continue
    opened += 1; table = [rng.randrange(R_TOY) for _ in range(k_main)]
    visited, visits, trail, t_merge, merge_trail = {}, 0, 0, 0, 0
    while visits < cap:
      trail += 1; starts += 1
      c = canon[rng.randrange(R_TOY)]; j = _toy_part(c, k_main)
      while True:
        visits += 1
        if c in visited: t_merge, merge_trail = visits, visited[c]; break
        visited[c] = trail
        if c < dp_lim or visits >= cap: break
        c = canon[(c + table[j]) % R_TOY]; jn = _toy_part(c, k_main)
        j = (j + 1) % k_main if jn == j else jn
      if t_merge or visits >= cap: break
    w = min(t_merge or cap, cap); emin += w; emin2 += w*w; cold_work += w
    if t_merge:
      cold_succ += 1
      for lim in cdf_at:
        cdf_at[lim] += t_merge <= lim
      if merge_trail == trail:
        self_merge += 1
      else:  # detection delay to next DP
        d, cc, jj = 0, c, j
        while cc >= dp_lim and d < 1000:
          cc = canon[(cc + table[jj]) % R_TOY]; jn = _toy_part(cc, k_main)
          jj = (jj + 1) % k_main if jn == jj else jn; d += 1
        delays.append(d)
  surv = lambda lim: math.exp(sum(math.log1p(-i/n_o) for i in range(lim)))
  out_cdf = {}
  for lim, cnt in cdf_at.items():
    p, emp = 1 - surv(lim), cnt / opened; se = math.sqrt(p*(1 - p) / opened)
    assert abs(emp - p) <= 4.5*se, (lim, emp, p, se)
    out_cdf[str(lim)] = [round(p,4), round(emp,4), round((emp-p)/se,2)]
  e_model = sum(surv(t) for t in range(cap)); e_emp = emin / opened
  e_se = math.sqrt(emin2 / opened - e_emp**2) / math.sqrt(opened)
  assert abs(e_emp - e_model) <= 4.5*e_se, (e_emp, e_model, e_se)
  cs_p, cs_emp = GATE_G*(1 - surv(cap)), cold_succ / trials
  cs_se = math.sqrt(cs_p*(1 - cs_p) / trials)
  assert abs(cs_emp - cs_p) <= 4.5*cs_se, (cs_emp, cs_p, cs_se)
  cw_model, cw_emp = GATE_G*e_model, cold_work / trials
  cw_se = math.sqrt(GATE_G*emin2/opened - cw_model**2)/math.sqrt(trials)
  assert abs(cw_emp - cw_model) <= 4.5*cw_se, (cw_emp, cw_model)
  delay = sum(delays) / len(delays)
  assert 0.55/theta < delay < 1.3/theta, delay
  waste = 2**36.415 / 2**46.7 + 0.1*2**46.7 / (2*2**56)
  assert abs(waste - 0.000881) < 2e-6 and waste < WASTE, waste
  # Cycle-entry coeff: fresh table/trail, restart on (c,j) repeat
  # or 512 cap (measurement restart; prod E/K^2=2^-9.3 vs toy
  cyc = {}
  for k_cyc in (8, 32):
    steps = e4 = bg = 0
    while steps < 500000:
      table = [rng.randrange(R_TOY) for _ in range(k_cyc)]
      c = canon[rng.randrange(R_TOY)]; j = _toy_part(c, k_cyc)
      seen = {}
      for t in range(512):
        if (c, j) in seen:
          per = t - seen[(c, j)]; e4 += per == 4; bg += per in (3, 5); break
        seen[(c, j)] = t
        c = canon[(c + table[j]) % R_TOY]; jn = _toy_part(c, k_cyc)
        j = (j + 1) % k_cyc if jn == j else jn; steps += 1
    coeff = (e4 - bg / 2) / steps*k_cyc**2; cyc[k_cyc] = (coeff, e4, steps)
  coeff8, e4_8, _ = cyc[8]
  assert 0.03 < coeff8 and coeff8 + 4*coeff8 / math.sqrt(e4_8) <= 0.1
  assert 0.35 < cyc[32][0]/coeff8 < 2.2, cyc  # 1/K^2 scaling
  r1 = lambda v: round(v, 1)
  return {"toy_n_o": n_o, "toy_k": k_main, "toy_theta": theta,
      "cap": cap, "trials": trials, "opened": opened,
      "cdf_model_emp_z": out_cdf, "e_min_model": r1(e_model),
      "e_min_emp": r1(e_emp), "e_min_z": round((e_emp-e_model)/e_se, 2),
      "cold_success": [round(cs_p, 4), round(cs_emp, 4)],
      "cold_work": [r1(cw_model), r1(cw_emp)],
      "starts_per_opened": round(starts/opened, 2),
      "self_merge_frac": round(self_merge/opened, 3),
      "detect_delay_mean": r1(delay), "waste_bound": round(waste, 6),
      "cycle_coeff": [round(coeff8, 4), round(cyc[32][0], 4)],
      "cycle_e4": [e4_8, cyc[32][1]]}

def prf_checks(seed):
  sd=hashlib.shake_256(b"v20-prf"+(seed&MASK64).to_bytes(8,"little")).digest(32)
  s0,s1,k=bytes(32),bytes([1])*32,1<<28
  def enc_step(s,j,u):
    assert len(s)==32 and 0<=j<k and 0<=u<=3
    return s+b"\x01"+j.to_bytes(4,"little")+bytes([u])
  def enc_trail(s,t,v):
    assert len(s)==32 and 0<=v<=3 and t>>127==1
    assert (t>>96)&((1<<31)-1)==0  # bits 96..126 zero
    return s+b"\x02"+t.to_bytes(16,"little")+bytes([v])
  def pack(n,w,c):
    assert 0<=n<1<<40 and 0<=w<1<<16 and 0<=c<1<<40
    return n|(w<<40)|(c<<56)|(1<<127)
  def unpack(t): return t&((1<<40)-1),(t>>40)&0xFFFF,(t>>56)&((1<<40)-1)
  def coeffs(inp):
    out=hashlib.shake_256(inp).digest(128); assert len(out)==128
    a=int.from_bytes(out[:64],"little"); b=int.from_bytes(out[64:],"little")
    assert 0<=a<1<<512 and 0<=b<1<<512; return a%R_ORDER,b%R_ORDER,out
  def rejects(fn):
    try: fn()
    except AssertionError: return True
    return False
  e0,e1=enc_step(s0,0,0),enc_step(sd,k-1,3)  # extremes, exact positions
  assert len(e0)==len(e1)==38 and e0[:32]==s0 and e0[32]==1 and e0[37]==0
  assert e0[33:37]==bytes(4) and e1[:32]==sd and e1[32]==1 and e1[37]==3
  assert int.from_bytes(e1[33:37],"little")==k-1==(1<<28)-1
  tmax,t0=pack((1<<40)-1,(1<<16)-1,(1<<40)-1),pack(0,0,0)
  f0,f1=enc_trail(s0,t0,0),enc_trail(sd,tmax,3)
  assert len(f0)==len(f1)==50 and f0[32]==f1[32]==2 and f1[49]==3
  assert int.from_bytes(f1[33:49],"little")==tmax and tmax>>127==1
  assert (tmax>>96)==1<<31 and unpack(tmax)==((1<<40)-1,65535,(1<<40)-1)
  assert unpack(t0)==(0,0,0) and t0==1<<127
  for n,w,c in [(1,2,3),((1<<40)-1,0,0),(0,65535,1<<39),(12345,678,987654321)]:
    t=pack(n,w,c); assert unpack(t)==(n,w,c) and (t>>96)==1<<31
    assert int.from_bytes(enc_trail(s0,t,1)[33:49],"little")==t
  bad=[lambda:enc_step(s0,k,0),lambda:enc_step(s0,(1<<32)-1,0),  # no wrap/alias
      lambda:enc_step(s0,k+(1<<32),0),lambda:enc_step(s0,-1,0),
      lambda:enc_step(s0,0,4),lambda:enc_trail(s0,t0,4),
      lambda:enc_trail(s0,t0|(1<<96),0),lambda:enc_trail(s0,t0&~(1<<127),0),
      lambda:pack(1<<40,0,0),lambda:pack(0,1<<16,0),lambda:pack(0,0,1<<40),
      lambda:pack(0,0,-1),lambda:enc_step(s0[:31],0,0)]
  assert all(rejects(f) for f in bad)
  x=(12345).to_bytes(4,"little")+b"\x02"  # domain sep., same counter bytes
  d1,d2=s0+b"\x01"+x,s0+b"\x02"+x
  assert d1!=d2 and d1[:32]==d2[:32] and d1[33:]==d2[33:] and coeffs(d1)!=coeffs(d2)
  su=[enc_step(sd,7,u) for u in range(4)]; tv=[enc_trail(sd,t0,v) for v in range(4)]
  assert len(set(su))==len(set(tv))==4  # attempt separation
  assert len({coeffs(e)[:2] for e in su})==len({coeffs(e)[:2] for e in tv})==4
  assert coeffs(su[0])==coeffs(enc_step(sd,7,0))  # deterministic replay
  assert coeffs(enc_step(s0,7,0))[:2]!=coeffs(enc_step(s1,7,0))[:2]
  assert coeffs(enc_trail(s0,t0,0))[:2]!=coeffs(enc_trail(s1,t0,0))[:2]
  for e in su+tv+[e0,e1,f0,f1]:
    a,b,out=coeffs(e); assert 0<=a<R_ORDER and 0<=b<R_ORDER
    assert a==int.from_bytes(out[:64],"little")%R_ORDER
    assert b==int.from_bytes(out[64:],"little")%R_ORDER
  q,rem=divmod(1<<512,R_ORDER)  # residue counts q/q+1 differ <=1
  assert q*R_ORDER+rem==1<<512 and 0<rem<R_ORDER and (q+1)-q==1
  assert (1<<256)<q<(1<<256)+(1<<130) and abs(math.log2(q)-256)<1e-9  # bias ~2^-256
  assert max(38,50)<136 and 128<=136 and 8192+256==8448  # 1 perm., priced
  seq,c,retired=[],(1<<40)-3,False  # retire-not-reuse, no wrap
  while not retired:
    seq.append(c)
    if c==(1<<40)-1: retired=True
    else: c+=1
  assert seq==[(1<<40)-3,(1<<40)-2,(1<<40)-1] and retired and 0 not in seq
  assert len({pack(1,2,i) for i in range(1000)})==1000
  assert [pack(1,2,i) for i in range(4)]==sorted(pack(1,2,i) for i in range(4))
  assert 4*k==1<<30  # step calls <=4K
  log_l=2+0.5*(math.log2(R_ORDER)-math.log2(6))
  dp,disc=(math.log2(3)-38)+log_l,56+(log_l-56)-46.7
  assert abs(dp-92.292)<0.001 and disc<82.1,(dp,disc)
  cap=math.log2(2**dp+2**disc)  # log2 cap trails
  assert cap<92.294<92.4 and 2+cap<94.4,cap
  assert 2*94.4-513==-324.2<=-324 and 2*(2+cap)-513<-324.4  # q^2/2^513
  assert (1<<256)-R_ORDER<1<<129 and R_ORDER<1<<256
  assert R_ORDER**4<1<<1024 and k*(1<<996)==1<<1024>R_ORDER**4
  id_cap=cap-4*256; assert -931.71<id_cap<-931.70 and id_cap>-932,id_cap
  def redraw(get,is_id):  # stubbed identity predicate, real SHAKE coeffs
    for att in range(4):
      cf=get(att)
      if not is_id(att,cf): return att,cf
    return None
  acc=redraw(lambda v:coeffs(enc_trail(sd,tmax,v))[:2],lambda v,cf:v<2)
  assert acc[0]==2 and acc[1]==coeffs(enc_trail(sd,tmax,2))[:2]
  assert redraw(lambda v:coeffs(enc_trail(sd,tmax,v))[:2],lambda v,cf:v<2)==acc
  assert redraw(lambda v:coeffs(enc_trail(sd,t0,v))[:2],lambda v,cf:True) is None
  acc_s=redraw(lambda u:coeffs(enc_step(sd,9,u))[:2],lambda u,cf:u<1)
  assert acc_s[0]==1 and acc_s[1]==coeffs(enc_step(sd,9,1))[:2]
  assert redraw(lambda u:coeffs(enc_step(sd,9,u))[:2],lambda u,cf:True) is None
  assert redraw(lambda v:coeffs(enc_trail(sd,t0,v))[:2],lambda v,cf:False)[0]==0
  return {"step_in":38,"trail_in":50,"out":128,"perm_cost":8448,"step_calls_log2":30,
      "trail_calls_log2":round(2+cap,3),"capacity_log2":-324.2,
      "identity_cap_log2":round(id_cap,3),"accepted_v":acc[0],"accepted_u":acc_s[0]}

# Slice 6: layouts/counters/memory/worst (proof Memory, routing layouts).
def layout_checks(seed):
  rng=random.Random(seed^0x1a7007)
  # Walker record 80B: xc|yc|offset u64LE|zero pad; dx/dy/prefix 32B each.
  for xc,yc,off in [(0,0,0),(P-1,P-1,(1<<34)-1)]+[
      (rng.randrange(P),rng.randrange(P),rng.randrange(1<<34)) for _ in range(64)]:
    rec=xc.to_bytes(32,"little")+yc.to_bytes(32,"little")+off.to_bytes(8,"little")+bytes(8)
    assert len(rec)==80 and rec[72:]==bytes(8)
    assert int.from_bytes(rec[:32],"little")==xc
    assert int.from_bytes(rec[32:64],"little")==yc
    assert int.from_bytes(rec[64:72],"little")==off<1<<34
  assert ((1<<28)-1)<<6<(1<<34) and 80+3*32==176  # partition<<6, per walker
  for x,tid in [(0,1<<127),((1<<218)-1,(1<<127)|((1<<96)-1))]+[
      (rng.randrange(1<<218),(1<<127)|rng.getrandbits(96)) for _ in range(64)]:
    slot=x.to_bytes(32,"little")+tid.to_bytes(16,"little")+bytes(16)
    assert len(slot)==64 and slot[48:]==bytes(16)
    assert int.from_bytes(slot[:32],"little")==x<1<<218  # DP: xc<2^218
    got=int.from_bytes(slot[32:48],"little"); assert got==tid and got>>127==1
  assert int.from_bytes(bytes(64)[32:48],"little")==0  # sentinel distinct
  # Descriptor 64B: X|ID|hash128 lo|hi; dest40|slot55|spare33.
  # hash128=TurboSHAKE256(D=0x1F, X 32B LE, no prefix, 16B out)
  assert 12*320+512+256==4608 and 4608+32+40*128+32+256==PER_DP
  assert 40+55+33==128 and 32+16+8+8==64
  cases=[0,(1<<128)-1,(1<<33)-1,1<<33,(1<<88)-1,1<<88]+[rng.getrandbits(128)
      for _ in range(2000)]
  for h in cases:
    w6,w7=h&MASK64,h>>64; dest=w7>>24
    slot=((w7&0xffffff)<<31)|(w6>>33); spare=w6&((1<<33)-1)
    assert dest<1<<40 and slot<1<<55 and spare<1<<33
    assert (dest<<88)|(slot<<33)|spare==h  # no truncation/overlap
    h2=h^((1<<33)-1)  # spare-only flip cannot move dest/slot
    assert h2>>88==dest and ((h2>>33)&((1<<55)-1))==slot
  assert 256*64==16384 and 256*8==2048 and 40+40+1==81
  fields=[0,8,16,24,32,40,48,56,64,72,80,88]
  assert fields==sorted(fields) and fields[-1]+8<=128
  assert all(b-a==8 for a,b in zip(fields,fields[1:]))
  inflight=40+math.log2(81)+8  # nodes x rings x descriptors/ring
  assert 54.3<inflight<54.34, inflight  # routing bound corrected 2^54.340
  assert 41<256 and 6==math.ceil(math.log2(41))  # waiter identities 0..40
  terms=[95+6,40+28+6,40+math.log2(81)+8+6,40+18,40+24]
  assert terms[0]==101 and terms[1]==74 and abs(terms[2]-60.340)<0.001
  assert terms[3]==58 and terms[4]==64
  peak=math.log2(sum(2.0**t for t in terms))
  assert abs(peak-101.00000001)<1e-7 and peak<101.01, peak
  walker_node=16+math.log2(176); assert abs(walker_node-23.459)<0.001<24
  per_node=math.log2(2.0**61+2.0**34+81*256*64+2.0**18+2.0**24)
  assert 61<per_node<62, per_node  # local addresses fit 64 bits
  loads=(2.0**(90.618-95),2.0**(92.292-95))
  assert abs(loads[0]-0.048)<0.001 and abs(loads[1]-0.153)<0.001, loads
  inv=[(36.292,40),(55,55),(34,64),(28,32),(2,8),(46.7,64),(26.008,32),
      (10,11),(8,9),(8,9),(2,3)]
  assert all(m<=b for m,b in inv)
  trails=math.log2(2.0**36.29+2.0**26.01)  # DP trails + epoch discards
  assert trails<36.30<37<40, trails  # retire guard 2^40-1 never reached
  assert abs((72.708-46.7)-26.008)<1e-9  # epochs/walker at cap
  assert 1024<1<<11 and 256<1<<9 and 4<1<<3  # probe/occupancy/chunk caps
  # Worst opened work, equivalents C=1000: cap steps + aux, aux >=24 below.
  cap=128.708+math.log2(WORST_STEP/1000); assert abs(cap-128.858)<0.001
  # itemised worst: canon +4, dx handler +3, perturb 8, subst 32, dead 16
  assert PER_STEP+4+3+8+32+16==1070.5<=WORST_STEP
  aux=[92.292+math.log2(26176/1000),92.294+21.891-math.log2(1000),86.2,
      56+math.log2(WORST_STEP/1000),47,37,54]
  assert abs(aux[0]-97.003)<0.001 and abs(aux[1]-104.219)<0.001, aux[:2]
  assert cap-max(aux)>=24, (cap,max(aux))
  worst=math.log2(2.0**cap+sum(2.0**a for a in aux))
  assert worst<128.87, worst
  return {"walker_B":80,"slot_B":64,"descriptor_B":64,"inflight_log2":
      round(inflight,3),"peak_log2":round(peak,8),"per_node_log2":
      round(per_node,6),"loads":[round(x,3) for x in loads],
      "trails_per_walker_log2":round(trails,3),"worst_log2":round(worst,6),
      "aux_gap_bits":round(cap-max(aux),3)}

def liveness_checks(seed):
  kids=[0]*4096
  for n in range(4096):
    d,c=0,n
    while c:
      par=c&(c-1); assert par<c; kids[par]+=d==0; c=par; d+=1
    assert d==bin(n).count("1")<=12
  assert kids[0]==12==max(kids) and sum(kids)==4095
  assert all((1<<k)&((1<<k)-1)==0 for k in range(40))  # root children
  rng=random.Random(seed^0x11FE)  # dim-order: link strictly increases
  for _ in range(2000):
    cur,dest=rng.getrandbits(40),rng.getrandbits(40); links=[]
    while cur!=dest:
      low=(cur^dest)&-(cur^dest); links.append(low.bit_length()-1); cur^=low
    assert links==sorted(set(links)) and len(links)<=40
  det=56-math.log2(THETA)  # m/theta detection, m=2^56
  assert abs(det-92.415)<0.001 and abs(127.033175-det-34.618)<0.001
  assert CLAIM-(det+math.log2(PER_STEP/1000))>33  # 33.3 below claim
  flood=40+math.log2(128/1000)  # (2^40-1) edges x128 instr, equiv
  batch=56+math.log2(WORST_STEP/1000); assert abs(batch-56.150)<0.001; inflight=40+math.log2(81)+8
  assert abs(flood-37.034)<0.001 and abs(batch-56.150)<0.001
  over=math.log2(2.0**flood+2.0**46+2.0**batch+2.0**inflight)
  assert over<56.53 and CLAIM-over>69 and 3/65536<5e-5
  return {"det_log2":round(det,3),"overshoot_log2":round(over,3),
      "flood_equiv_log2":round(flood,3),"batch_equiv_log2":round(batch,3),
      "tree_depth_max":40,"routes":2000}

def alloc_checks(seed):
  # x26-x29, offset x30, c x19; canon writes x0-x18 only.
  def regs(src,ren={}):
    out,wr,mem=set(),set(),[]
    for ins in _parse_asm(src):
      ts=[t.strip("[]#") for t in ins[1:]]
      out.update(ren.get(int(t[1:]),int(t[1:])) for t in ts
          if re.fullmatch(r"x\d+",t))
      if ins[0] in ("ldp","stp","ldr","str"): mem.append(ins[0])
      elif ts and re.fullmatch(r"x\d+",ts[0]):
        wr.add(ren.get(int(ts[0][1:]),int(ts[0][1:])))
    return out,wr,mem
  mul,mwr,mm=regs(FE_MUL_SRC); sqr,swr,sm=regs(FE_SQR_SRC)
  can,cwr,cm=regs(FE_CANON_SRC); ren,_,_=regs(FE_SQR_SRC,{4:0,5:1,6:2,7:3})
  assert mul==sqr==set(range(20)) and can==set(range(20))|{24,25}
  assert ren==set(range(4))|set(range(8,20)) and len(ren)==16
  assert mwr==swr==set(range(8,19)) and not cwr&{19,24,25}
  assert mm==sm==[] and cm==["stp"]*2+["ldp"]*2
  ptr,acc,off=set(range(20,26)),set(range(26,30)),{30}
  R=lambda a,b:set(range(a,b))
  assert cwr|{4,5,6,7}==set(range(19))  # +beta ldp dests x4-x7
  # phase-C instances (a,b,out,scratch,live-across); sqr a==b
  inst=[(acc,R(0,4),R(4,8),R(8,15),off),
    (acc,R(0,4),R(12,16),R(8,12)|R(16,19),R(4,8)|off),
    (R(0,4),R(4,8),R(8,12),R(12,19),acc|off),
    (R(8,12),R(8,12),R(12,16),R(0,4)|R(16,19),acc|off),
    (R(8,12),R(0,4),R(12,16),R(4,8)|R(16,19),acc|off)]
  live=[]
  for a,b,o,sc,la in inst:
    parts=[a,o,sc,la,ptr,{19}]+([] if a==b else [b])
    assert len(sc)==7 and sum(map(len,parts))==len(set().union(*parts))
    live.append(len(set().union(*parts)))
  assert live==[27,31,31,27,31] and len(can|ptr|acc|off)==31
  banks=[R(0,4),R(4,8),R(8,12)]  # phase-B period-3 rotation
  assert all(not banks[i]&banks[j] for i in range(3) for j in range(i))
  # A loads9+addr2+subs20+dx cbnz1+stores4+loop2/U; B 2+2+2/U;
  # C loads14+subs40+DP2+part1+stores5+recdec1+loop2/U; U=4 (A/C);
  # B loop priced 2/U, actual 2/12 (12-body) + 0 epilogue: diff margin
  assert PHASE_A==9+2+20+1+4+2/UNROLL and PHASE_B==2+2+2/UNROLL
  assert PHASE_C==14+40+2+1+5+1+2/UNROLL and EXTRAS==1+4+4+1+1
  assert BATCH==12*5461+4 and 65532%3==0 and BATCH%3==1
  seq=[(i%3,(i+2)%3,(i+1)%3) for i in range(12)]  # a,b,out banks
  assert seq[0][0]==0 and seq[-1][2]==0  # 12-body entry/exit bank 0
  assert all(seq[i][2]==seq[i+1][0] for i in range(11))
  epi=[(i%3,(i+2)%3,(i+1)%3) for i in range(65532,BATCH)]
  assert [e[0] for e in epi]==[0,1,2,0] and epi[-1][2]==1  # final bank
  assert 2/12<2/UNROLL and PER_STEP==1007.5
  assert ((1<<38)-1)<<26==0xfffffffffc000000  # DP mask, bits 26..63
  for lo,hi in ((26,63),(0,27),(6,33)):  # contiguous bitmask imms
    assert bin(((1<<(hi-lo+1))-1)<<lo).count("1")==hi-lo+1
  return {"live":live,"max_live":31,"renamed_sqr_regs":16}

def collision_checks(seed):
  def tree(g):
    sn,q,fw,sp,rt=[0]*256,[(n,n) for n in g],0,0,[]
    for n,s in q:
      if sn[n]: sp+=1; continue
      sn[n]=1
      if n==0: rt.append(s)
      else: fw+=1; q.append((n&(n-1),s))
    return fw,sp,rt
  assert tree([255])==(8,0,[255]) and tree(range(255,0,-1))==(255,254,[128])
  assert 16+32+40*128+32==5200<8192
  n,lam=R_TOY,LAM_TOY; us=[s*pow(lam,i,n)%n for i in range(3) for s in (1,-1)]
  assert len(set(us))==6
  def cf(d,c):
    r=random.Random((seed&MASK64)^d<<40^c); return r.randrange(n),r.randrange(n)
  x=cf(3,0)[0]%(n-1)+1; tb=[cf(1,j) for j in range(16)]
  assert (8+5*x)%n!=(7+5*x)%n  # B-diff 0 inconsistent
  def tr(i):
    a,b=cf(2,i); u=min(us,key=lambda u:u*(a+b*x)%n); a,b=u*a%n,u*b%n
    c=(a+b*x)%n; j=_toy_part(c,16)
    for s in range(1,513):
      a,b=(a+tb[j][0])%n,(b+tb[j][1])%n; u=min(us,key=lambda u:u*(a+b*x)%n)
      a,b=u*a%n,u*b%n; c=(a+b*x)%n
      if c<n//64: return c,a,b,s
      jn=_toy_part(c,16); j=(j+1)%16 if jn==j else jn
  sn,dg,dc={},0,0
  for tid in range(4000):
    r=tr(tid)
    if r is None: dc+=1; continue
    c,a,b,_=r; assert (a+b*x)%n==c
    if c not in sn: sn[c]=tid; continue
    c1,a1,b1,s1=tr(sn[c]); c2,a2,b2,s2=tr(tid); assert c1==c2==c
    if b1==b2: dg+=1; assert a1==a2; continue
    assert (a2-a1)*pow(b1-b2,-1,n)%n==x; break
  else: raise AssertionError
  return {"fwd":255,"trails":tid+1,"steps":[s1,s2],"dg":dg,"dc":dc}

def heuristic_checks(seed):
  n=1<<17; rng=random.Random((seed&MASK64)^0x48455552)
  a,s=rng.randrange(1,R_ORDER),rng.randrange(1,R_ORDER)
  st=ec_mul(a,(GX,GY)); sx,sy=ec_mul(s,(GX,GY)); X,Y,Z=st[0],st[1],1
  def addm(X,Y,Z):
    z2=Z*Z%P; u=sx*z2%P; v=sy*Z%P*z2%P; h=(u-X)%P; i=4*h*h%P
    j=h*i%P; r=2*(v-Y)%P; w=X*i%P; x3=(r*r-j-2*w)%P
    return x3,(r*(w-x3)-2*Y*j)%P,2*Z*h%P
  x3,y3,z3=X,Y,Z
  for _ in range(3): x3,y3,z3=addm(x3,y3,z3)
  zi=pow(z3,-1,P)
  assert (x3*zi*zi%P,y3*zi**3%P)==ec_mul((a+3*s)%R_ORDER,(GX,GY))
  low,cls,hist,dp=[0]*n,[0]*6,[0]*256,[0]*4; xsum=done=0
  while done<n:
    m=min(4096,n-done); pts=[]
    for _ in range(m): pts.append((X,Y,Z)); X,Y,Z=addm(X,Y,Z)
    pref=[1]*(m+1)
    for i in range(m): pref[i+1]=pref[i]*pts[i][2]%P
    assert pref[m]!=0; inv=pow(pref[m],-1,P); zin=[0]*m
    for i in range(m-1,-1,-1):
      zin[i]=inv*pref[i]%P; inv=inv*pts[i][2]%P
    for i in range(m):
      zi=zin[i]; x=pts[i][0]*zi%P*zi%P; y=pts[i][1]*zi%P*zi%P*zi%P
      if (done+i)%16384==0: assert (y*y-(x**3+7))%P==0
      bx=BETA*x%P; xs=(x,bx,(-x-bx)%P)
      ii=min(range(3),key=lambda t:xs[t]); xc=xs[ii]
      cls[ii+3*(y&1)]+=1; xsum+=xc; low[done+i]=xc&((1<<20)-1)  # parity class
      hist[xc&255]+=1
      for t in range(4):
        if xc<1<<(252-2*t): dp[t]+=1  # scaled DP t=4,6,8,10
    done+=m
  assert all(abs(c-n/6)<600 for c in cls),cls
  chi=sum((c-n/256)**2/(n/256) for c in hist); assert 150<chi<360,chi
  mean=xsum/n/2**256; assert abs(mean-0.25)<0.0025,mean
  keff={}
  for k in (16,20):
    cnt={}
    for v in low: cnt[v&((1<<k)-1)]=cnt.get(v&((1<<k)-1),0)+1
    pairs=sum(c*(c-1)//2 for c in cnt.values()); e=n*(n-1)/2/(1<<k)
    assert abs(pairs-e)<4.5*math.sqrt(e),(k,pairs,e)
    keff[k]=round(e/pairs,4)
  ratios=[]
  for t,c in zip((4,6,8,10),dp):
    q=2.0**-t; e=n*(3*q-3*q*q+q**3)  # overlap model
    assert abs(c-e)<4.5*math.sqrt(e),(t,c,e); ratios.append(round(c/e,3))
  def excess(tot): return math.log2((1+tot)/1.0012)  # vs priced waste
  assert excess(0.000802+16*0.000079)<0.010806  # K_eff=2^26 inside margin
  assert 0.028<excess(0.000802+256*0.000079)<0.029  # 2^24 -> 125.717
  assert excess(2*0.000802+0.000079)<0.001  # theta halved
  flip=sum(cls[3:])/n; assert abs(flip-0.5)<0.01,flip
  return {"n":n,"cls":cls,"parity_flip_rate":round(flip,4),"hist_chi2":round(chi,1),
      "mean_xc":round(mean,5),"keff_ratio":keff,"dp_ratios":ratios}

def degenerate_checks(seed):
  us=[s*pow(LAMBDA,i,R_ORDER)%R_ORDER for i in range(3) for s in (1,-1)]
  assert len(set(us))==6 and pow(LAMBDA,3,R_ORDER)==1
  rng=random.Random((seed&MASK64)^0x44454745); g=(GX,GY)
  x,a1,b1,d=(rng.randrange(1,R_ORDER) for _ in range(4))
  q=ec_mul(x,g); xc,yc,i,s=canon(ec_mul((a1+b1*x)%R_ORDER,g))
  m=s*pow(LAMBDA,i,R_ORDER)%R_ORDER; assert m in us
  a1,b1=m*a1%R_ORDER,m*b1%R_ORDER
  assert ec_mul((a1+b1*x)%R_ORDER,g)==(xc,yc)
  for u in us: assert canon(ec_mul(u*(a1+b1*x)%R_ORDER,g))[:2]==(xc,yc)
  a2,b2=(a1-d*x)%R_ORDER,(b1+d)%R_ORDER
  assert ec_mul((a2+b2*x)%R_ORDER,g)==(xc,yc)
  sol=(a2-a1)*pow(b1-b2,-1,R_ORDER)%R_ORDER
  assert sol==x and ec_mul(sol,g)==q
  assert ec_mul((a1+1+b1*x)%R_ORDER,g)!=(xc,yc) and ec_mul(0,g) is None
  lo=math.log2(R_ORDER/6); same,dup=2*92.294-1-lo,55-lo
  assert abs(same+69.8)<0.05 and abs(dup+198.4)<0.05
  assert -math.log2(R_ORDER)<math.log2(2.5e-4)-200
  rec=1-math.log2(THETA)+math.log2(PER_STEP/1000); cap=rec+46.7+math.log2(THETA)
  assert abs(rec-37.426)<0.001 and abs(cap-47.711)<0.001 and cap<54
  assert 1+46.7+math.log2(WORST_STEP/1000)<47.86<54  # cap at worst/step
  assert 5200+256*290+256*3657==1015632<1<<20
  return {"same_start_log2":round(same,3),"dup_log2":round(dup,3),
      "recovery_log2":round(rec,3),"epoch_cap_log2":round(cap,3)}

def checks(seed):
  return {"ok": True, "seed": seed, "version": "v23-slice11",
      "checks": {"gate_score_arithmetic": gate_checks(seed),
           "kernel_asm_transliteration": kernel_checks(seed),
           "canon_asm_transliteration": canon_checks(seed),
           "walk_perturb_dx0_cycles": walk_checks(seed),
           "shamir_preprocessing": preproc_checks(seed),
           "success_toy_finite_model": success_checks(seed),
           "prf_encodings_counters": prf_checks(seed),
           "layouts_counters_memory_worst": layout_checks(seed),
           "liveness_early_stop": liveness_checks(seed),
           "register_allocation": alloc_checks(seed),
           "collision_notice_recovery": collision_checks(seed),
           "heuristics_real_points": heuristic_checks(seed),
           "degenerates_real_secp": degenerate_checks(seed)},
      "claim": CLAIM, "per_step": PER_STEP}

def read_seed():
  try:
    return int(json.loads(sys.stdin.read())["seed"])
  except Exception:
    try:
      return int(sys.argv[1])
    except Exception:
      return 20261223

FE_MUL_SRC = '// secp256k1 field mul, normal form, inlined instance\n// a=x0-x3 b=x4-x7 c=x19 (hoisted const); out x8-x11\n\t.text\n\t.globl fe_mul_inlined\nfe_mul_inlined:\n\tmul x8, x0, x4\n\tumulh x9, x0, x4\n\tmul x16, x1, x4\n\tumulh x17, x1, x4\n\tadds x9, x9, x16\n\tadc x10, x17, xzr\n\tmul x16, x2, x4\n\tumulh x17, x2, x4\n\tadds x10, x10, x16\n\tadc x11, x17, xzr\n\tmul x16, x3, x4\n\tumulh x17, x3, x4\n\tadds x11, x11, x16\n\tadc x12, x17, xzr\n\tmul x16, x0, x5\n\tumulh x17, x0, x5\n\tadds x9, x9, x16\n\tadc x18, x17, xzr\n\tmul x16, x1, x5\n\tumulh x17, x1, x5\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x10, x10, x16\n\tadc x18, x17, xzr\n\tmul x16, x2, x5\n\tumulh x17, x2, x5\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x11, x11, x16\n\tadc x18, x17, xzr\n\tmul x16, x3, x5\n\tumulh x17, x3, x5\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x12, x12, x16\n\tadc x18, x17, xzr\n\tmov x13, x18\n\tmul x16, x0, x6\n\tumulh x17, x0, x6\n\tadds x10, x10, x16\n\tadc x18, x17, xzr\n\tmul x16, x1, x6\n\tumulh x17, x1, x6\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x11, x11, x16\n\tadc x18, x17, xzr\n\tmul x16, x2, x6\n\tumulh x17, x2, x6\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x12, x12, x16\n\tadc x18, x17, xzr\n\tmul x16, x3, x6\n\tumulh x17, x3, x6\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x13, x13, x16\n\tadc x18, x17, xzr\n\tmov x14, x18\n\tmul x16, x0, x7\n\tumulh x17, x0, x7\n\tadds x11, x11, x16\n\tadc x18, x17, xzr\n\tmul x16, x1, x7\n\tumulh x17, x1, x7\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x12, x12, x16\n\tadc x18, x17, xzr\n\tmul x16, x2, x7\n\tumulh x17, x2, x7\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x13, x13, x16\n\tadc x18, x17, xzr\n\tmul x16, x3, x7\n\tumulh x17, x3, x7\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x14, x14, x16\n\tadc x18, x17, xzr\n\tmov x15, x18\n\tmul x16, x12, x19\n\tumulh x17, x12, x19\n\tadds x8, x8, x16\n\tadc x18, x17, xzr\n\tmul x16, x13, x19\n\tumulh x17, x13, x19\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x9, x9, x16\n\tadc x18, x17, xzr\n\tmul x16, x14, x19\n\tumulh x17, x14, x19\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x10, x10, x16\n\tadc x18, x17, xzr\n\tmul x16, x15, x19\n\tumulh x17, x15, x19\n\tadds x16, x16, x18\n\tadcs x17, x17, xzr\n\tadds x11, x11, x16\n\tadc x18, x17, xzr\n\tmul x16, x18, x19\n\tumulh x17, x18, x19\n\tadds x8, x8, x16\n\tadcs x9, x9, x17\n\tadcs x10, x10, xzr\n\tadcs x11, x11, xzr\n\tadc x12, xzr, xzr\n\tadds x13, x8, x19\n\tadcs x14, x9, xzr\n\tadcs x15, x10, xzr\n\tadcs x16, x11, xzr\n\tadcs x17, x12, xzr\n\tcsel x8, x13, x8, ne\n\tcsel x9, x14, x9, ne\n\tcsel x10, x15, x10, ne\n\tcsel x11, x16, x11, ne\n// output limbs: x8 x9 x10 x11 (canonical, in [0,p))\n'
FE_MUL_SHA256 = '4a4ca35f77c30b44822733739a19bc3c2b63f46249161eb68b4172b78b8d82f3'
# derived, not duplicated. Hash + sibling asserts in kernel_checks pin it.
FE_SQR_SRC = FE_MUL_SRC.replace("field mul", "field sqr").replace(
    "fe_mul_inlined", "fe_sqr_inlined")
FE_SQR_SHA256 = '356e052a59eec1a356fd05c9936884037424fadcb3b211aa65b416ca9bf2b41c'
# Canon asm = 30-line prefix + mul instruction body (mul text after its
# 5-line header, minus trailing output comment) + suffix; derived splice,
# hash + sibling asserts in canon_checks pin the reconstruction byte-exact.
FE_CANON_SRC = ('// secp256k1 6-class canonicalisation, normal form, inlined instance\n// in x=x0-x3 y=x8-x11 c=x19 x24=step base (beta at -32) x25=record\n// out xc=x0-x3, yc even member of {y,p-y} stored [x25+32];\n// 166 instructions expected, 170 worst (parity fold branch)\n\t.text\n\t.globl fe_canon_inlined\nfe_canon_inlined:\n// parity fold (expected 6, worst 10): keep y if even, else\n// negate p-y = -(y+c) into x8-x11; y=0 even, kept as 0\n\ttst x8, #1\n\tb.eq yc_store\n\tadds x8, x8, x19\n\tadcs x9, x9, xzr\n\tadcs x10, x10, xzr\n\tadcs x11, x11, xzr\n\tsubs x8, xzr, x8\n\tsbcs x9, xzr, x9\n\tsbcs x10, xzr, x10\n\tsbcs x11, xzr, x11\nyc_store:\n// yc store (2) to walker record Y slot\n\tstp x8, x9, [x25, #32]\n\tstp x10, x11, [x25, #48]\n// beta load (2) into mul b registers x4-x7\n\tldp x4, x5, [x24, #-32]\n\tldp x6, x7, [x24, #-16]\n// beta*x (121): exact fe_mul.s instruction text, bx -> x8-x11\n'
    + FE_MUL_SRC.split("\n", 5)[5].rsplit(
        "// output limbs: x8 x9 x10 x11 (canonical, in [0,p))\n", 1)[0]
    + "// beta^2 x (19): s=x+bx -> x12-x15, d=s+c -> [x17,x18,x12,x13],\n// kc=c iff S>=p, e=d+kc, b2x'=-e -> [x14,x15,x16,x17]\n\tadds x12, x0, x8\n\tadcs x13, x1, x9\n\tadcs x14, x2, x10\n\tadcs x15, x3, x11\n\tadc x16, xzr, xzr\n\tadds x17, x12, x19\n\tadcs x18, x13, xzr\n\tadcs x12, x14, xzr\n\tadcs x13, x15, xzr\n\tadcs x14, x16, xzr\n\tcsel x16, x19, xzr, ne\n\tadds x17, x17, x16\n\tadcs x18, x18, xzr\n\tadcs x12, x12, xzr\n\tadcs x13, x13, xzr\n\tsubs x14, xzr, x17\n\tsbcs x15, xzr, x18\n\tsbcs x16, xzr, x12\n\tsbcs x17, xzr, x13\n// min-of-three (16): m=min(x,bx) -> x0-x3, then min(m,b2x')\n\tsubs xzr, x8, x0\n\tsbcs xzr, x9, x1\n\tsbcs xzr, x10, x2\n\tsbcs xzr, x11, x3\n\tcsel x0, x8, x0, cc\n\tcsel x1, x9, x1, cc\n\tcsel x2, x10, x2, cc\n\tcsel x3, x11, x3, cc\n\tsubs xzr, x14, x0\n\tsbcs xzr, x15, x1\n\tsbcs xzr, x16, x2\n\tsbcs xzr, x17, x3\n\tcsel x0, x14, x0, cc\n\tcsel x1, x15, x1, cc\n\tcsel x2, x16, x2, cc\n\tcsel x3, x17, x3, cc\n// output: xc in x0 x1 x2 x3, yc in record Y slot\n")
FE_CANON_SHA256 = '5d571fa954126d5f294457483671c480027ddbb579c2e60aebc728e2f4c71d44'

if __name__ == "__main__": print(json.dumps(checks(read_seed())))
