"""Miniature audit of the shipped 2-gate boot event and of joint usability (part="boot_evidence").

Production boot events are too rare to observe directly. The ledger charges about 7e-14 usable kept vectors and
2.8e-6 Rung-1 survivors per production lattice, so 256 production lattices would show 0 events. This module
therefore runs the u = -3 miniature tower of boot_dp.joint_ea_mini_audit (same lattice construction, Bareiss LLL,
kept-vector rule and band layout: LB = 14, x_EA = 15, L_mid = 18.5, L_top = 20, kA = 4, tau1 = 64). It adds the
second gate in the same shape as production (b_mid = 146, tau2 = 500 allow at most three primes above b_mid):
the miniature uses B_MID = 17, TAU2 = 36, which allows at most two primes above 2^17 with total size <= 2^36.

The lattices use fresh seeded uniform exponents e in [1, r-1], not consecutive ones. With consecutive=True,
run() uses e = 1..n_lat and reproduces the counts of boot_dp.joint_ea_mini_audit exactly (2293/2621.9 survivors,
22/24.5 usable for n_lat = 80).

Reported, all as observed counts vs model sums over the same kept vectors:
  surv1  : Rung-1 survivors, (part of N over primes > 2^15) <= 2^64           vs surv_model(15, 64)
  surv2  : surv1 and (part of N over primes > 2^17) <= 2^36                  vs surv_model(17, 36)
           (the ledger charges Rung-2 survivors with this single-gate model, times D2 = 2)
  use1   : usable under gate 1 only (boot_dp.joint_ea_mini_audit rule)       vs usable_model(gate2=False)
  use2   : use1 and the gate-2 condition (the shipped 2-gate usable event)  vs usable_model(gate2=True)
  pairs  : for each event, the number of same-lattice pairs in which both vectors have the event, compared with
           the independence expectation from per-vector probabilities (model probabilities scaled to the observed
           total); 95% percentile interval from a lattice bootstrap that re-fits the scale in every resample. The shared-rough-divisor count (pairs of kept norms of one lattice
           sharing a prime > 2^20) is reported as well.
"""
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
