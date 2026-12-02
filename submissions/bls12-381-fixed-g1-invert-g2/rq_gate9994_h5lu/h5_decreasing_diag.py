"""Decreasing-child (production PLAN16 rule) calibration of the H5 smoothness model, exact deg-(72,24) u=-5 toy.

Scope: finite-scale exploratory diagnostic only. It answers one specific gap of the narrow-q cohort in
q15_exact_h5_diag.py: that cohort counts relations whose large primes may exceed the parent q (B_A=2^20,
B_B=2^32 with q < 2^13). Production descent requires every child prime to be smaller than the parent.
Here every counted relation has ALL large primes < q (strictly decreasing), parents q in [2^20, 2^21),
FB bound 2^10, kA=6 primes <= 2^20, kB=1 prime in (2^20, q), same exact polynomials, same 17,056-point
full-16D ball B_16(2) (primitive {-1,0,1} vectors with <=4 nonzeros, half-ball), same Q_CM-LLL lattice,
same co-primality test and same real 2-core retained FB as q15_exact_h5_diag.py. The model mean mu_dec is the
package's own ss_lower2_tau smoothness lower model evaluated with the decreasing bounds (n = log2(q-1),
A-window cells floor((20-10)/h), mesh 32, no early-abort cap).

Input {} : verify the archived 2,080-ideal campaign (ideal validity, disjointness, recorded large primes prime
and < q) and recompute the pooled statistics.  Input {"replay": k} : additionally rescan archived ideal k
live (about 10 s) and assert its recorded (M_dec, M_dec_2core, mu_dec).
"""
import base64
import json
import lzma
import math
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import q15_descent16 as DS  # noqa: E402
import verify_q15_descent as V  # noqa: E402
import q15_exact_h5_diag as H  # noqa: E402

MESH = 32
B4 = ([((i, 1),) for i in range(16)]
      + [((i, 1), (j, s)) for i in range(16) for j in range(i + 1, 16) for s in (1, -1)]
      + [((i, 1), (j, sj), (k, sk)) for i in range(16) for j in range(i + 1, 16) for k in range(j + 1, 16)
         for sj in (1, -1) for sk in (1, -1)]
      + [((i, 1), (j, sj), (k, sk), (l, sl)) for i in range(16) for j in range(i + 1, 16) for k in range(j + 1, 16)
         for l in range(k + 1, 16) for sj in (1, -1) for sk in (1, -1) for sl in (1, -1)])
assert len(B4) == 17056


def _set_bounds(q):
    ba, bb = 1 << 20, q - 1
    H.B_NA, H.B_NB, H.B_SQ, H.B_NB2 = ba, bb, ba * ba, bb * bb
    H.T_G = H.T_F = 1 << 400
    H._MAX_Q2W_BITS = H.KA_T * ba.bit_length() + H.KB_T * bb.bit_length()
    if getattr(H, "_dec_ps", None) is None:
        H._dec_ps = H._primes(ba)
    H._PS_NA = H._dec_ps
    H._PW1 = H._prod([p for p in H._PS_NA if H.B_FB < p <= 8192])
    H._PW2 = H._prod([p for p in H._PS_NA if 8192 < p <= ba])


def _miss_tables():
    data = json.loads(lzma.decompress(base64.b85decode("".join(H._EMBEDDED_H5_DATA_B85.split()))).decode())
    mf, mg = defaultdict(set), defaultdict(set)
    for p, s, t in data["miss_f_ideals"]:
        mf[p].add((s, t))
    for p, s, t in data["miss_g_ideals"]:
        mg[p].add((s, t))
    return mf, mg


def scan_decreasing(side_int, q0, s0, t0, mf, mg):
    _set_bounds(q0)
    mul_z, isp = V._mul_z, V._is_prime
    norm_q15 = lambda v: H._fast_norm_q15(v, mul_z)
    W, W2, WP1 = V._W, V._W2, V._WP1
    R = V._lll_16d_qcm(V._sq_hnf(q0, s0, t0))[0]
    Ra, Rb = [r[:8] for r in R], [r[8:] for r in R]
    n = math.log2(q0 - 1)
    h = (n - H.LB_T) / MESH
    iA = int(math.floor((20.0 - H.LB_T) / h))
    ss = lambda m, al: DS.ss_lower2_tau(m, float(H.LB_T), n, iA, H.KA_T, H.KB_T, MESH, al, 1e9)
    seen, mu, cnt, cnt2, lps = set(), 0.0, 0, 0, []
    for sp in B4:
        aa, bb = [0] * 8, [0] * 8
        for i, sg in sp:
            for c in range(8):
                aa[c] += sg * Ra[i][c]
                bb[c] += sg * Rb[i][c]
        if not any(aa) or not any(bb):
            continue
        a3 = mul_z(mul_z(aa, aa), aa)
        b3 = mul_z(mul_z(bb, bb), bb)
        w2b3 = mul_z(W2, b3)
        ng = abs(norm_q15([a3[i] - H.U_T * w2b3[i] for i in range(8)]))
        a6, b6 = mul_z(a3, a3), mul_z(b3, b3)
        a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
        t1, t2, t3 = mul_z(WP1, mul_z(a6, b3)), mul_z(a3, b6), mul_z(W, b9)
        nf = abs(norm_q15([a9[i] + t1[i] + t2[i] - t3[i] for i in range(8)]))
        if side_int == 0:
            if ng % q0:
                continue
            ng //= q0
        else:
            if nf % q0:
                continue
            nf //= q0
        if ng <= 0 or nf <= 0 or (nf, ng) in seen:
            continue
        seen.add((nf, ng))
        if not H._is_oh_coprime(aa, bb, mul_z, norm_q15):
            continue
        mu += ss(math.ceil(2.0 * math.log2(nf)) * 0.5, H.ALPHA_F_PROD) * ss(math.ceil(2.0 * math.log2(ng)) * 0.5, H.ALPHA_G_PROD)
        ok_g, rem_g, lpg_a = H._q2w_precheck(H._strip_fb(ng), isp)
        if not ok_g:
            continue
        ok_f, rem_f, lpf_a = H._q2w_precheck(H._strip_fb(nf), isp)
        if not ok_f:
            continue
        ok_g2, lpg = H._q2w_finish(rem_g, lpg_a, isp)
        if not ok_g2:
            continue
        ok_f2, lpf = H._q2w_finish(rem_f, lpf_a, isp)
        if not ok_f2:
            continue
        if any(p >= q0 for p in lpf + lpg):
            continue
        cnt += 1
        lps.append(sorted(lpf) + sorted(lpg))
        if not H._hits_missing_fb(aa, bb, nf, ng, mf, mg):
            cnt2 += 1
    return cnt, cnt2, mu, lps


def _bareiss_det(M):
    A = [list(r) for r in M]; n = len(A); sgn = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if sw is None:
                return 0
            A[k], A[sw] = A[sw], A[k]; sgn = -sgn
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sgn * A[n - 1][n - 1]


def index_check(recs, n_chk):
    """Local-uniformity premise of ADAPTIVE.md 2(H): the reduced special-q basis has |det| = q, i.e. L_q has index q
    in Z^16, hence L_q -> (Z/p^e)^16 is onto for every prime p != q."""
    out = []
    for side, q, s, t, *_ in recs[:n_chk]:
        R = V._lll_16d_qcm(V._sq_hnf(q, s, t))[0]
        d = abs(_bareiss_det(R))
        assert d == q, f"index {d} != q {q}"
        out.append(q)
    return out


def _poisson_ci(k, z=1.959964):
    lo = 0.0 if k == 0 else k * (1 - 1 / (9 * k) - z / (3 * math.sqrt(k))) ** 3
    k1 = k + 1
    hi = k1 * (1 - 1 / (9 * k1) + z / (3 * math.sqrt(k1))) ** 3
    return lo, hi


def main(inp):
    data = json.loads(lzma.decompress(base64.b85decode("".join((HERE / "h5dec_data.b85").read_text().split()))).decode())
    recs = [[int(v) for v in row.split()] for row in data["recs"].split(";")]
    assert len(recs) == 1902
    isp = V._is_prime
    orbs = set()
    for side, q, s, t, m, m2, _ in recs:
        assert (1 << 20) <= q < (1 << 21) and 0 <= m2 <= m
        H._verify_ideal(side, q, s, t, isp)
        orbs.add((side, min((q, pow(s, e, q), (t * pow(pow(s, e, q), 5 * k, q)) % q) for e in (1, 7, 4, 13) for k in range(3))))
    assert len(orbs) == 1902, "ideals must be distinct C_12 orbits"
    rel_by = defaultdict(list)
    for side, q, s, t, lps in data["rels"]:
        assert all(isp(p) and p < q for rel in lps for p in rel), "every recorded large prime must be prime and < parent q"
        rel_by[(side, q, s, t)] = lps
    for side, q, s, t, m, m2, _ in recs:
        assert len(rel_by.get((side, q, s, t), [])) == m
    out = {}
    for nm, sel in (("g_side", 0), ("f_side", 1), ("pooled", None)):
        rs = [r for r in recs if sel is None or r[0] == sel]
        obs, obs2 = sum(r[4] for r in rs), sum(r[5] for r in rs)
        mu = sum(r[6] for r in rs) * 1e-5
        lo, hi = _poisson_ci(obs)
        nz = sum(1 for r in rs if r[4] > 0)
        exp_nz = sum(1 - math.exp(-r[6] * 1e-5) for r in rs)
        out[nm] = dict(ideals=len(rs), log2_q_mean=round(sum(math.log2(r[1]) for r in rs) / len(rs), 3),
                       obs_dec=obs, obs_dec_2core=obs2, mu_dec_model=round(mu, 3), obs_over_mu=round(obs / mu, 4),
                       obs_over_mu_ci95=[round(lo / mu, 3), round(hi / mu, 3)],
                       ideals_nonzero=nz, poisson_expected_nonzero=round(exp_nz, 2), max_count=max(r[4] for r in rs))
    p = out["pooled"]
    assert 0.80 <= p["obs_over_mu"] <= 1.25 and p["obs_over_mu_ci95"][0] <= 1.0 <= p["obs_over_mu_ci95"][1]
    idx_ok = index_check(recs, 200) if "replay" not in inp else index_check([recs[int(inp["replay"])]], 1)
    res = dict(diag="h5_decreasing_child_calibration", lattice_index_eq_q=len(idx_ok), rule="all large primes < parent q", ball_pts=17056,
               fb_bound=1024, kA=6, kB=1, archived=out, replay=None)
    if "replay" in inp:
        k = int(inp["replay"])
        side, q, s, t, m, m2, mu5 = recs[k]
        mf, mg = _miss_tables()
        c, c2, mu, lps = scan_decreasing(side, q, s, t, mf, mg)
        assert (c, c2) == (m, m2) and abs(round(mu * 1e5) - mu5) <= 1 and sorted(lps) == sorted(rel_by.get((side, q, s, t), []))
        res["replay"] = dict(index=k, side=side, q=q, m_dec=c, m_dec_2core=c2, mu_dec=round(mu, 6), lps=lps, match=True)
    res["checks_ok"] = True
    return res


if __name__ == "__main__":
    raw = sys.stdin.read().strip()
    print(json.dumps(main(json.loads(raw) if raw else {}), separators=(",", ":")))
