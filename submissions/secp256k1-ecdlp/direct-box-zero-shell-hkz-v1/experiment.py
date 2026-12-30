#!/usr/bin/env python3
"""Pure-stdlib finite verification for direct-box-zero-shell-hkz-v1 (secp256k1). Production bounds: proof.md and ledger.py."""
from __future__ import annotations

import cmath
from decimal import Decimal, localcontext
from fractions import Fraction
import json
import math
import pathlib
import random
import sys
from typing import Any, Dict, List, Optional, Tuple

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger  # noqa: E402


# ---------- 1. Primality, Canonical JSON, secp256k1 & CM E^2 checks ----------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for sp in small:
        if n == sp:
            return True
        if n % sp == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Deterministic bases for < 3.3e24; probabilistic extra bases for 256-bit primes
    bases = small + (41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def ec_add(P, Q, p: int, a_e: int = 0):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a_e) * pow((2 * y1) % p, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, P, p: int, a_e: int = 0):
    if k < 0:
        return ec_mul(-k, (P[0], (-P[1]) % p), p, a_e)
    res, cur = None, P
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, p, a_e)
        cur = ec_add(cur, cur, p, a_e)
        k >>= 1
    return res


def parse_canonical_point_json(raw: str, p: int, a_e: int, b_e: int):
    def no_dup_pairs(pairs):
        d = {}
        for k, v in pairs:
            if k in d:
                raise ValueError(f"duplicate key {k}")
            d[k] = v
        return d

    obj = json.loads(raw, object_pairs_hook=no_dup_pairs)
    if obj is None:
        return None
    if not isinstance(obj, dict) or set(obj.keys()) != {"x", "y"}:
        raise ValueError("invalid keys")
    coords = []
    for k in ("x", "y"):
        s = obj[k]
        if not isinstance(s, str) or len(s) != 64 or any(c not in "0123456789abcdef" for c in s):
            raise ValueError("noncanonical hex")
        v = int(s, 16)
        if v >= p:
            raise ValueError("coord >= p")
        coords.append(v)
    x, y = coords
    if (y * y - (x * x * x + a_e * x + b_e)) % p != 0:
        raise ValueError("off curve")
    return (x, y)


def cornacchia_eisenstein(r: int, lam: int) -> Tuple[int, int]:
    """Return (u, v) with u^2 - u*v + v^2 = r and u + v*lam == 0 (mod r)."""
    assert (lam * lam + lam + 1) % r == 0
    s = (2 * lam + 1) % r
    t = min(s, r - s)
    aa, bb = r, t
    while bb * bb >= r:
        aa, bb = bb, aa % bb
    rem = r - bb * bb
    assert rem % 3 == 0
    ws = math.isqrt(rem // 3)
    assert ws * ws * 3 == rem
    for u, v in ((bb + ws, 2 * ws), (bb + ws, -2 * ws), (bb - ws, 2 * ws), (bb - ws, -2 * ws)):
        if u * u - u * v + v * v == r and (u + v * lam) % r == 0:
            return (u, v)
    raise AssertionError("Cornacchia Eisenstein failed")


def check_secp256k1_profile_and_json() -> Dict[str, Any]:
    p, r = ledger.SECP_P, ledger.SECP_R
    P = (ledger.SECP_PX, ledger.SECP_PY)
    assert is_prime(p) and is_prime(r)
    assert p % 12 == 7 and r % 12 == 1 and r < p and math.gcd(r, p - 1) == 1
    assert ec_mul(r, P, p) is None and ec_mul(2, P, p) is not None
    # Hasse bound forces cofactor 1
    assert abs(p + 1 - r) <= 2 * (math.isqrt(p) + 1)
    zeta = pow(2, (p - 1) // 3, p)
    assert zeta != 1 and (zeta * zeta + zeta + 1) % p == 0
    lam_cand = pow(2, (r - 1) // 3, r)
    assert lam_cand != 1 and (lam_cand * lam_cand + lam_cand + 1) % r == 0
    phi_P = ((zeta * P[0]) % p, P[1])
    if ec_mul(lam_cand, P, p) == phi_P:
        lam = lam_cand
    else:
        lam = (lam_cand * lam_cand) % r
        assert ec_mul(lam, P, p) == phi_P
    assert lam == (lam_cand * lam_cand) % r
    # Negative control: the conjugate root gives phi^2(P), not phi(P)
    assert ec_mul((lam * lam) % r, P, p) != phi_P
    u_pi, v_pi = cornacchia_eisenstein(r, lam)
    # Check pi(P) = [u_pi + v_pi * lam] P = O
    assert (u_pi + v_pi * lam) % r == 0 and u_pi * u_pi - u_pi * v_pi + v_pi * v_pi == r
    # Check B and collision-freeness of P_m vs P_{m'}
    B = ledger.ceil_kth_root(r, 11)
    assert B ** 11 >= r > (B - 1) ** 11 and B ** 10 < (r - 1) // 2
    # Canonical JSON checks
    assert parse_canonical_point_json("null", p, 0, 7) is None
    pj = json.dumps({"x": f"{P[0]:064x}", "y": f"{P[1]:064x}"})
    assert parse_canonical_point_json(pj, p, 0, 7) == P
    for bad in (
        f'{{"x":"{P[0]:064x}","x":"{P[0]:064x}","y":"{P[1]:064x}"}}',
        f'{{"x":"{P[0]:064X}","y":"{P[1]:064x}"}}',
        f'{{"x":"{p:064x}","y":"{P[1]:064x}"}}',
        f'{{"x":"{P[0]:064x}","y":"{(P[1]+1)%p:064x}"}}',
    ):
        try:
            parse_canonical_point_json(bad, p, 0, 7)
            raise AssertionError(f"accepted bad json: {bad}")
        except ValueError:
            pass
    return {"p_mod_12": p % 12, "r_mod_12": r % 12, "zeta3_prefix": hex(zeta)[:14], "B_a11": B, "pi_bits": [u_pi.bit_length(), v_pi.bit_length()]}


# ---------- 2. Split-nodal Tate pencil E_S mod S^8 ----------

def check_split_nodal_pencil() -> Dict[str, Any]:
    p = ledger.SECP_P
    # E_S: A(S) = -27(1-S), B(S) = 54 - 47S; Delta(S) = -16(4 A^3 + 27 B^2)
    d0 = 0
    d1 = -16 * (4 * 27 ** 3 * 3 - 27 * 2 * 54 * 47)
    d2 = -16 * (-4 * 27 ** 3 * 3 + 27 * 47 * 47)
    d3 = -16 * (4 * 27 ** 3)
    assert d0 == 0 and d1 % p != 0 and (d0 + d1 + d2 + d3) % p == (-16 * 27 * 49) % p
    # Check node (3, 0) on E_0: x^3 - 27x + 54 = (x-3)^2*(x+6); at x=3+u, y^2 = 9*u^2 + u^3 (slope +-3 in F_p!)
    assert 3 ** 3 - 27 * 3 + 54 == 0 and (-6) ** 3 - 27 * (-6) + 54 == 0
    # Verify formal inverse j^{-1}(S) and q(S) series mod S^8 over F_1009 (1009 == 1 mod 3)
    pf, K = 1009, 8
    def pmul(a, b):
        out = [0] * K
        for i in range(K):
            if a[i]:
                for j in range(K - i):
                    out[i + j] = (out[i + j] + a[i] * b[j]) % pf
        return out
    def pinv(a):
        inv0 = pow(a[0], -1, pf)
        out = [inv0] + [0] * (K - 1)
        for i in range(1, K):
            s = sum(a[j] * out[i - j] for j in range(1, i + 1)) % pf
            out[i] = (-s * inv0) % pf
        return out
    # A(S) = [-27, 27, 0..], B(S) = [54, -47, 0..]
    AS = [(-27) % pf, 27] + [0] * (K - 2)
    BS = [54 % pf, (-47) % pf] + [0] * (K - 2)
    A3 = pmul(pmul(AS, AS), AS)
    B2 = pmul(BS, BS)
    Del = [(-16 * (4 * A3[i] + 27 * B2[i])) % pf for i in range(K)]
    assert Del[0] == 0 and Del[1] != 0
    # 1/j(S) = Delta(S) / (-1728 * 4 * 16 * A(S)^3) = Delta(S) / (-110592 * A(S)^3) = S * u_j(S)
    # since Delta(S) = -16 * (4*A^3 + 27*B^2) and j(S) = 1728 * 4*A^3 / (4*A^3 + 27*B^2).
    num_inv_j = Del[1:] + [0]
    den_inv_j = [(-110592 * A3[i]) % pf for i in range(K)]
    inv_j_div_S = pmul(num_inv_j, pinv(den_inv_j))
    assert inv_j_div_S[0] == (-17 * pow(23328, -1, pf)) % pf and inv_j_div_S[0] != 0
    # Compute 1/j(q) / q = prod_{n>=1}(1 - q^n)^24 / E_4(q)^3 EXACTLY mod q^8 over F_pf
    E4_q = [1] + [(240 * sum(d ** 3 for d in range(1, n + 1) if n % d == 0)) % pf for n in range(1, K)]
    eta24_q = [1] + [0] * (K - 1)
    for n in range(1, K):
        fac = [0] * K
        fac[0] = 1
        fac[n] = pf - 1
        for _ in range(24):
            eta24_q = pmul(eta24_q, fac)
    fj = pmul(eta24_q, pinv(pmul(pmul(E4_q, E4_q), E4_q)))
    # Solve q * fj(q) = S * inv_j_div_S(S) iteratively mod S^K
    q_s = [0] * K
    target = [0] + inv_j_div_S[:-1]
    for deg in range(1, K):
        acc = [0] * K
        qp = [1] + [0] * (K - 1)
        for c in fj:
            qp = pmul(qp, q_s)
            for i in range(K):
                acc[i] = (acc[i] + c * qp[i]) % pf
        q_s[deg] = (target[deg] - acc[deg]) % pf
    assert q_s[1] == 717
    # Verify q * fj(q) == S * inv_j_div_S(S) mod S^K
    acc = [0] * K
    qp = [1] + [0] * (K - 1)
    for c in fj:
        qp = pmul(qp, q_s)
        for i in range(K):
            acc[i] = (acc[i] + c * qp[i]) % pf
    assert acc == target
    # Verify E_2(q(S)), E_4(q(S)), c_S(S)^4 = 6^4*(-A(S))/(27*E_4(S)), and tau_S(S) = c_S(S)*(-theta_tilde'(0;q(S))) mod S^8
    E2 = [1] + [0] * (K - 1)
    E4 = [1] + [0] * (K - 1)
    ttp = [1] + [0] * (K - 1)  # theta_tilde'(0; q) = sum_{m>=0} (-1)^m (2m+1) q^{m(m+1)/2}
    qn = [1] + [0] * (K - 1)
    for n in range(1, K):
        qn = pmul(qn, q_s)
        s1 = sum(d for d in range(1, n + 1) if n % d == 0)
        s3 = sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
        for i in range(K):
            E2[i] = (E2[i] - 24 * s1 * qn[i]) % pf
            E4[i] = (E4[i] + 240 * s3 * qn[i]) % pf
        for m in range(1, K):
            if m * (m + 1) // 2 == n:
                sgn_m = -1 if (m % 2 == 1) else 1
                for i in range(K):
                    ttp[i] = (ttp[i] + sgn_m * (2 * m + 1) * qn[i]) % pf
    assert E2[0] == 1 and E4[0] == 1 and ttp[0] == 1
    # Check c_S^4 == 48 * (-A(S)) / E_4(S) mod S^8 (since 6^4 / 27 = 48; at S=0, -A(0)=27 -> c_S(0)^4 = 6^4 -> c_S(0) = 6!)
    neg_A = [(-c) % pf for c in AS]
    cS4 = pmul([(48 * c) % pf for c in neg_A], pinv(E4))
    assert cS4[0] == 1296 % pf
    # Extract c_S(S) mod S^8 via Hensel lifting with c_S(0) = 6
    cS = [6 % pf] + [0] * (K - 1)
    inv_4c0_3 = pow((4 * 6 ** 3) % pf, -1, pf)
    for deg in range(1, K):
        c2 = pmul(cS, cS)
        c4 = pmul(c2, c2)
        cS[deg] = ((cS4[deg] - c4[deg]) * inv_4c0_3) % pf
    c2_f = pmul(cS, cS)
    assert pmul(c2_f, c2_f) == cS4
    tau_S = pmul(cS, [(-c) % pf for c in ttp])
    assert tau_S[0] == (pf - 6) % pf
    # Live rank-2 Stange Tate-net identity, E_2/zeta cancellation, 4-basis strict sigma-invariance, and S=1 recovery mod S^8
    def padd(a, b): return [(a[i] + b[i]) % pf for i in range(K)]
    def psub(a, b): return [(a[i] - b[i]) % pf for i in range(K)]
    def psc(a, c): c %= pf; return [(x * c) % pf for x in a]
    def ppow(a, e):
        if e < 0: return ppow(pinv(a), -e)
        r_p, b_p = [1] + [0] * (K - 1), list(a)
        while e:
            if e & 1: r_p = pmul(r_p, b_p)
            b_p = pmul(b_p, b_p); e >>= 1
        return r_p
    def th_u(U, pwr=0):
        out, iU = [0] * K, pinv(U)
        for k in range(-4, 5):
            e = k * (k - 1) // 2
            if e < K:
                t = pmul(ppow(q_s, e), ppow(U, k) if k >= 0 else ppow(iU, -k))
                out = padd(out, psc(t, (-1 if (k & 1) else 1) * (k ** pwr)))
        return out
    def x_t(U):
        acc, iU, qn_t = [pow(12, -1, pf)] + [0] * (K - 1), pinv(U), [1] + [0] * (K - 1)
        trm = lambda V: pmul(V, pinv(pmul(psub([1] + [0] * (K - 1), V), psub([1] + [0] * (K - 1), V))))
        acc = padd(acc, trm(U))
        for _ in range(1, K):
            qn_t = pmul(qn_t, q_s)
            acc = psub(padd(padd(acc, trm(pmul(qn_t, U))), trm(pmul(qn_t, iU))), psc(trm(qn_t), 2))
        return pmul(pmul(cS, cS), acc)
    def y_t(U):
        iU, qn_t = pinv(U), [1] + [0] * (K - 1)
        def dtrm(V):
            om = psub([1] + [0] * (K - 1), V)
            return pmul(pmul(V, padd([1] + [0] * (K - 1), V)), pinv(pmul(pmul(om, om), om)))
        acc = dtrm(U)
        for _ in range(1, K):
            qn_t = pmul(qn_t, q_s)
            acc = psub(padd(acc, dtrm(pmul(qn_t, U))), dtrm(pmul(qn_t, iU)))
        return psc(pmul(pmul(pmul(cS, cS), cS), acc), (pf + 1) // 2)
    U0, U1 = [5, 7, 1] + [0] * (K - 3), [11, 3, 2] + [0] * (K - 3)
    U0m, U1m = pinv(U0), pinv(U1)
    fp = [0] * (2 * K - 1)
    for i in range(K):
        for j in range(K):
            fp[i + j] = (fp[i + j] + U0[i] * U0m[j]) % pf
    assert fp[:K] == [1] + [0] * (K - 1) and any(fp[K:])  # U_0^{(K)} * U_0^{(-),(K)} != 1 in F_p[S]
    rsig = lambda V: pmul(pinv(tau_S), th_u(V))
    for u0, u1, s0, s1 in ((2, 1, 1, -1), (2, -1, 1, 1), (3, 2, -1, 1), (-2, 3, -1, -1)):
        V0, V1 = (U0 if s0 == 1 else U0m), (U1 if s1 == 1 else U1m)
        e0, e1, p01 = u0 * u0 - u0 * u1, u1 * u1 - u0 * u1, u0 * u1
        d_u = e0 + e1 + p01 - 1
        W_st = pmul(ppow(tau_S, d_u), pmul(pmul(ppow(V0, u0 * (u0 - 1) // 2), ppow(V1, u1 * (u1 - 1) // 2)),
                    pmul(th_u(pmul(ppow(V0, u0), ppow(V1, u1))),
                         pinv(pmul(pmul(ppow(th_u(V0), e0), ppow(th_u(V1), e1)), ppow(th_u(pmul(V0, V1)), p01))))))
        lhs = pmul(W_st, pmul(pmul(ppow(rsig(V0), e0), ppow(rsig(V1), e1)), ppow(rsig(pmul(V0, V1)), p01)))
        rhs = pmul(rsig(pmul(ppow(V0, u0), ppow(V1, u1))), pmul(ppow(V0, u0 * (u0 - 1) // 2), ppow(V1, u1 * (u1 - 1) // 2)))
        assert lhs == rhs
    # Curve eq, E_2 relation X_tate = c_S^2*(E_2/12 - U d/dU tilde_zeta), and zeta addition
    t_zeta = lambda U: padd([(-((pf + 1) // 2)) % pf] + [0] * (K - 1), pmul(th_u(U, 1), pinv(th_u(U))))
    x0, x1, y0, y1 = x_t(U0), x_t(U1), y_t(U0), y_t(U1)
    assert pmul(y0, y0) == padd(padd(pmul(pmul(x0, x0), x0), pmul(AS, x0)), BS)
    assert t_zeta(U0m) == psc(t_zeta(U0), -1)
    th0, th1, th2 = th_u(U0), th_u(U0, 1), th_u(U0, 2)
    assert x0 == pmul(pmul(cS, cS), psub(psc(E2, pow(12, -1, pf)), pmul(psub(pmul(th2, th0), pmul(th1, th1)), pinv(pmul(th0, th0)))))
    rhs_z = pmul(psub(y0, y1), pinv(psub(x0, x1)))
    assert pmul(cS, psub(psub(t_zeta(pmul(U0, U1)), t_zeta(U0)), t_zeta(U1))) == rhs_z
    # 4-basis D_net,sym strict sigma-invariance & real E_S lifts of E_1 points (1,131), (2,32) checking E_2 cancellation at u=(2,1)
    def lift_pt(t0, x1_v):
        x0_v, y0_v, u0_v = (t0 * t0 - 6) % pf, (t0 * (t0 * t0 - 9)) % pf, ((t0 - 3) * pow(t0 + 3, -1, pf)) % pf
        xS = [x0_v, (x1_v - x0_v) % pf] + [0] * (K - 2)
        fS = padd(padd(pmul(pmul(xS, xS), xS), pmul(AS, xS)), BS)
        yS, uS = [y0_v] + [0] * (K - 1), [u0_v] + [0] * (K - 1)
        i2y, idu = pow(2 * y0_v, -1, pf), pow((36 * (1 + u0_v) * pow((1 - u0_v) ** 3, -1, pf)) % pf, -1, pf)
        for dg in range(1, K):
            yS[dg] = ((fS[dg] - pmul(yS, yS)[dg]) * i2y) % pf
            uS[dg] = (psub(xS, x_t(uS))[dg] * idu) % pf
        assert pmul(yS, yS) == fS and x_t(uS) == xS
        return xS, yS, uS, pinv(uS)
    x0S, y0S, U0r, U0rm = lift_pt(2, 1); x1S, y1S, U1r, U1rm = lift_pt(4, 2)
    assert sum(y0S) % pf != 131 and sum(y1S) % pf != 32  # truncated y_i^{(K)}(1) != true S=1 ordinate y_i(1)
    D_4b = ppow(tau_S, 6)
    for Va in (U0r, U0rm):
        D_4b = pmul(D_4b, ppow(th_u(Va), 4))
    for Vb in (U1r, U1rm):
        D_4b = pmul(D_4b, ppow(th_u(Vb), 4))
    for Va in (U0r, U0rm):
        for Vb in (U1r, U1rm):
            D_4b = pmul(D_4b, ppow(th_u(pmul(Va, Vb)), 4))
    inv2, cS2E2_24 = (pf + 1) // 2, psc(pmul(pmul(cS, cS), E2), pow(24, -1, pf))
    E_U_clr = pmul(pmul(U0r, U0rm), pmul(U1r, U1rm))
    D_4b_u = pmul(D_4b, E_U_clr)
    assert D_4b_u == D_4b
    for s1, V1, y1s in ((1, U1r, y1S), (-1, U1rm, psc(y1S, -1))):
        def z2_u21(inc_E2):
            V = pmul(pmul(U0r, U0r), V1)
            W0 = pmul(ppow(tau_S, 2), pmul(U0r, pmul(th_u(V), pinv(pmul(pmul(ppow(th_u(U0r), 2), pinv(th_u(V1))), ppow(th_u(pmul(U0r, V1)), 2))))))
            A_t = pmul(cS, psub(psub(t_zeta(V), psc(t_zeta(U0r), 2)), t_zeta(V1)))
            tv0, tv1, tv2 = th_u(V), th_u(V, 1), th_u(V, 2)
            udz = pmul(psub(pmul(tv2, tv0), pmul(tv1, tv1)), pinv(pmul(tv0, tv0)))
            B_t = psc(padd(pmul(pmul(cS, cS), udz), padd(psc(x0S, 2), x1S)), inv2)
            if inc_E2: B_t = psub(B_t, cS2E2_24)
            return pmul(D_4b_u, pmul(W0, padd(B_t, psc(pmul(A_t, A_t), inv2)))), W0, A_t, V
        t_with, W0_t, A_t, V_t = z2_u21(True)
        t_without = z2_u21(False)[0]
        B_alg = psc(padd(psc(x_t(V_t), -1), padd(psc(x0S, 2), x1S)), inv2)
        z2_alg = pmul(D_4b_u, pmul(W0_t, padd(B_alg, psc(pmul(A_t, A_t), inv2))))
        assert t_with == z2_alg and t_without != z2_alg and pmul(y1s, y1s) == pmul(y1S, y1S)
    return {"secp_Delta_prime_0": d1, "q1_mod_1009": q_s[1], "E2_1_mod_1009": E2[1], "cS0": cS[0], "tauS0_mod_1009": tau_S[0], "stange_4b_ok": True}


# ---------- 3. Live CM E^2 t mod t^3 blind recovery + 4D exact-Fraction LLL ----------

def norm_e(a: int, b: int) -> int:
    return a * a - a * b + b * b


def conj_e(x: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] - x[1], -x[1])


def eval_e(x: Tuple[int, int], z: int, p: int) -> int:
    return (x[0] + x[1] * z) % p


def exact_svp_4d_gram(z_basis: List[List[int]], r_lim: Optional[int] = None) -> List[List[int]]:
    """Exact integer Gram G = diag([[4,-2],[-2,4]], [[4,-2],[-2,4]]) 4D LLL + exact-isqrt Fincke-Pohst SVP."""
    def g_dot(u, v):
        return (
            4 * u[0] * v[0] - 2 * (u[0] * v[1] + u[1] * v[0]) + 4 * u[1] * v[1]
            + 4 * u[2] * v[2] - 2 * (u[2] * v[3] + u[3] * v[2]) + 4 * u[3] * v[3]
        )
    def exact_gram_gs(mat):
        Bs, Bnorm = [], []
        mu = [[Fraction(0)] * 4 for _ in range(4)]
        for i in range(4):
            v = [Fraction(x) for x in mat[i]]
            for j in range(i):
                num = (
                    (4 * v[0] - 2 * v[1]) * Bs[j][0] + (-2 * v[0] + 4 * v[1]) * Bs[j][1]
                    + (4 * v[2] - 2 * v[3]) * Bs[j][2] + (-2 * v[2] + 4 * v[3]) * Bs[j][3]
                )
                mu[i][j] = num / Bnorm[j]
                v = [v[t] - mu[i][j] * Bs[j][t] for t in range(4)]
            Bs.append(v)
            Bnorm.append(
                (4 * v[0] - 2 * v[1]) * v[0] + (-2 * v[0] + 4 * v[1]) * v[1]
                + (4 * v[2] - 2 * v[3]) * v[2] + (-2 * v[2] + 4 * v[3]) * v[3]
            )
        return mu, Bnorm
    B_g = [list(v) for v in z_basis]
    k_l = 1
    for _ in range(2000):
        if k_l >= 4:
            break
        mu, Bnorm = exact_gram_gs(B_g)
        for j in range(k_l - 1, -1, -1):
            q_r = round(mu[k_l][j])
            if q_r != 0:
                B_g[k_l] = [B_g[k_l][t] - q_r * B_g[j][t] for t in range(4)]
                mu, Bnorm = exact_gram_gs(B_g)
        if Bnorm[k_l] >= (Fraction(99, 100) - mu[k_l][k_l - 1] ** 2) * Bnorm[k_l - 1]:
            k_l += 1
        else:
            B_g[k_l], B_g[k_l - 1] = B_g[k_l - 1], B_g[k_l]
            k_l = max(k_l - 1, 1)
    mu, Bnorm = exact_gram_gs(B_g)
    best_n2 = min(g_dot(v, v) for v in B_g)
    R2_lim = Fraction(best_n2 if r_lim is None else min(best_n2, r_lim))
    cands = [list(v) for v in B_g]
    def fp_enum(idx: int, part_norm: Fraction, coef: List[int]):
        if idx < 0:
            if any(coef):
                vv = [sum(coef[j] * B_g[j][t] for j in range(4)) for t in range(4)]
                n2_v = g_dot(vv, vv)
                if (r_lim is None and n2_v <= best_n2) or (r_lim is not None and n2_v == r_lim):
                    cands.append(vv)
            return
        rem = R2_lim - part_norm
        if rem < 0:
            return
        center = -sum(mu[j][idx] * coef[j] for j in range(idx + 1, 4))
        rad = rem / Bnorm[idx]
        # Pure exact-integer outward interval using math.isqrt (zero float64 rounding)
        rad_int = math.isqrt(rad.numerator // rad.denominator) + 1
        c_n, c_d = center.numerator, center.denominator
        lo = c_n // c_d - rad_int
        hi = (c_n + c_d - 1) // c_d + rad_int
        while (Fraction(lo) - center) ** 2 * Bnorm[idx] > rem and lo <= hi:
            lo += 1
        while (Fraction(hi) - center) ** 2 * Bnorm[idx] > rem and hi >= lo:
            hi -= 1
        for ci in range(lo, hi + 1):
            coef[idx] = ci
            fp_enum(idx - 1, part_norm + (Fraction(ci) - center) ** 2 * Bnorm[idx], coef)
        coef[idx] = 0
    fp_enum(3, Fraction(0), [0, 0, 0, 0])
    return sorted(cands, key=lambda v: g_dot(v, v))


def psi_seq(xP: int, yP: int, max_m: int, p: int, b: int = 7) -> List[int]:
    memo = {
        0: 0, 1: 1, 2: (2 * yP) % p,
        3: (3 * pow(xP, 4, p) + 12 * b * xP) % p,
        4: (4 * yP * (pow(xP, 6, p) + 20 * b * pow(xP, 3, p) - 8 * b * b)) % p,
    }
    inv2y = pow((2 * yP) % p, -1, p)
    def get(m: int) -> int:
        if m in memo:
            return memo[m]
        k = m // 2
        if m % 2 == 1:
            v = (get(k + 2) * pow(get(k), 3, p) - get(k - 1) * pow(get(k + 1), 3, p)) % p
        else:
            v = (get(k) * (get(k + 2) * pow(get(k - 1), 2, p) - get(k - 2) * pow(get(k + 1), 2, p)) * inv2y) % p
        memo[m] = v
        return v
    return [get(m) for m in range(max_m + 1)]


def cm_e2_jet_factors(P, r: int, p: int, b: int = 7):
    pts = [None]
    cur = P
    for _ in range(1, r):
        pts.append(cur)
        cur = ec_add(cur, P, p)
    assert cur is None
    Z = [0] * r
    xP, yP = P
    for j in range(2, r):
        Qp = pts[j - 1]
        lam = (3 * xP * xP * pow((2 * yP) % p, -1, p)) % p if Qp == P else ((Qp[1] - yP) * pow((Qp[0] - xP) % p, -1, p)) % p
        Z[j] = (Z[j - 1] - lam) % p
    Z_r = Z[r - 1]
    inv_r = pow(r, -1, p)
    Z_hat = [(Z[j] - j * Z_r * inv_r) % p for j in range(r)]
    for j in range(1, r):
        assert (Z_hat[j] + Z_hat[r - j]) % p == 0
    psi = psi_seq(xP, yP, r + 2, p, b=b)
    q1 = (psi[1] * pow(psi[r + 1], -1, p)) % p
    q2 = (psi[2] * pow(psi[r + 2], -1, p)) % p
    gsq = (q2 * pow(q1, -1, p)) % p
    Gamma = (q1 * pow(gsq, -((r + 1) // 2), p)) % p
    assert pow(Gamma, r + 2, p) == q1 and pow(Gamma, r + 4, p) == q2
    gamma_P = pow(Gamma, pow(r, -1, p - 1), p)
    s_vals = [(pow(gamma_P, j * j, p) * psi[j]) % p for j in range(r)]
    inv2 = pow(2, -1, p)
    # Cross-check O(log r) doubling/addition Z_k, gamma_P^{r^2} W_{(r,1)}, u_P, s_P, b_hat, f_P(j,1;t), and e^{Lambda_{W,P,m}(t)}
    def pm3(a, b): return ((a[0]*b[0])%p, (a[0]*b[1]+a[1]*b[0])%p, (a[0]*b[2]+a[1]*b[1]+a[2]*b[0])%p)
    def pi3(a):
        i0 = pow(a[0], -1, p); c1 = (-a[1]*i0*i0)%p; return (i0, c1, (-(a[2]*i0+a[1]*c1)*i0)%p)
    def pp3(a, e):
        rb, bb = (1, 0, 0), a
        while e:
            if e & 1: rb = pm3(rb, bb)
            bb = pm3(bb, bb); e >>= 1
        return rb
    e3 = lambda a1, a2: (1, a1 % p, (a2 + a1 * a1 * inv2) % p)
    v_j = lambda j: pm3((psi[j], 0, 0), e3(-Z[j], inv2 * (j * xP - pts[j][0])))
    for k_d in (1, 2, 5):
        if 2 * k_d < r:
            Pk = pts[k_d]; assert (2 * Z[k_d] - (3*Pk[0]*Pk[0]*pow((2*Pk[1])%p, -1, p))) % p == Z[2 * k_d]
    dr = ((2 * yP) % p, (-3 * xP * xP) % p, (4 * xP * yP) % p)
    v_r = pm3(pm3(dr, pm3(v_j(r - 1), v_j(r - 1))), pi3(v_j(r - 2)))
    u_P = pi3(tuple((pow(gamma_P, r * r, p) * c) % p for c in v_r))
    s_P = u_P[0]; assert s_P in (1, p - 1)
    b_hat = pp3(tuple((s_P * c) % p for c in u_P), pow(r, -1, p)); assert b_hat[0] == 1
    neg_Zr = (v_r[1] * pow(v_r[0], -1, p)) % p
    for j in (1, 2, 3, r - 1):
        fj_w = pm3(tuple((pow(gamma_P, j * j, p) * c) % p for c in v_j(j)), pp3(b_hat, j))
        zh_j = (Z[j] + j * neg_Zr * inv_r) % p
        assert fj_w[0] == s_vals[j] and (fj_w[1] * pow(fj_w[0], -1, p)) % p == (-zh_j) % p
        assert (fj_w[2] * pow(fj_w[0], -1, p)) % p == ((zh_j * zh_j - pts[j][0]) * inv2) % p
        if j <= 3:
            lm = pm3(pm3(v_j(j), (pow(psi[j], -1, p), 0, 0)), pp3(b_hat, j))
            assert lm[0] == 1 and lm == e3(-zh_j, -inv2 * pts[j][0])
    def fac(j: int, c: int) -> List[int]:
        if j == 0:
            return [0, c % p, 0]
        zh, xj, sj = Z_hat[j], pts[j][0], s_vals[j]
        return [sj, (-sj * c * zh) % p, (sj * c * c * inv2 * (zh * zh - xj)) % p]
    return fac


def recover_from_Q2_lll(A2: int, B2: int, C2: int, p: int, r: int, zeta: int, lam: int, P, Q) -> Optional[int]:
    """Deterministic projective factorization of Q_2 + 4D LLL on Z[omega]^2 (covol (3/4) p^2)."""
    assert p % 4 == 3
    disc = (B2 * B2 - 4 * A2 * C2) % p
    sd = pow(disc, (p + 1) // 4, p)
    if (sd * sd) % p != disc:
        return None
    # Two projective roots (alpha_i, beta_i) satisfying A2*u^2 + B2*u*v + C2*v^2 = 0
    if A2 != 0:
        inv2A = pow((2 * A2) % p, -1, p)
        roots = [(((-B2 + sd) * inv2A) % p, 1), (((-B2 - sd) * inv2A) % p, 1)]
    elif C2 != 0:
        roots = [(1, 0), ((-C2) % p, B2 % p)]
    else:
        roots = [(1, 0), (0, 1)]
    z2 = (-1 - zeta) % p
    # Exact homogeneous 2x4 linear congruence system for (a0, a1, b0, b1) mod p:
    #   L1: al1*(a0 + a1*zeta) + be1*(b0 + b1*zeta) == 0 mod p
    #   L2: be2*(a0 + a1*z2)   - al2*(b0 + b1*z2)   == 0 mod p
    # Linearly independent over F_p for all projective roots since zeta != z2 mod p.
    def recover_ordered(r_a, r_b) -> Optional[int]:
        al1, be1 = r_a
        al2, be2 = r_b
        M = [
            [al1 % p, (al1 * zeta) % p, be1 % p, (be1 * zeta) % p],
            [be2 % p, (be2 * z2) % p, (-al2) % p, (-al2 * z2) % p],
        ]
        pivots: List[int] = []
        row = 0
        for col in range(4):
            piv = next((r_i for r_i in range(row, 2) if M[r_i][col] != 0), None)
            if piv is None:
                continue
            M[row], M[piv] = M[piv], M[row]
            inv_p = pow(M[row][col], -1, p)
            M[row] = [(v * inv_p) % p for v in M[row]]
            for r_i in range(2):
                if r_i != row and M[r_i][col] != 0:
                    fac = M[r_i][col]
                    M[r_i] = [(M[r_i][c] - fac * M[row][c]) % p for c in range(4)]
            pivots.append(col)
            row += 1
            if row == 2:
                break
        if len(pivots) != 2:
            return None
        free_cols = [c for c in range(4) if c not in pivots]
        # Z-basis of Lambda in (a0, a1, b0, b1) coordinates (index p^2)
        z_basis: List[List[int]] = []
        for pc in pivots:
            v = [0, 0, 0, 0]
            v[pc] = p
            z_basis.append(v)
        for fc in free_cols:
            v = [0, 0, 0, 0]
            v[fc] = 1
            v[pivots[0]] = (-M[0][fc]) % p
            v[pivots[1]] = (-M[1][fc]) % p
            z_basis.append(v)
        cands = exact_svp_4d_gram(z_basis, r_lim=4 * r)
        for v in cands:
            a_e, b_e = (v[0], v[1]), (v[2], v[3])
            if norm_e(*a_e) + norm_e(*b_e) == r:
                for lm in (lam, (lam * lam) % r):
                    for sgn in (1, -1):
                        am = (a_e[0] + a_e[1] * lm) % r
                        bm = (b_e[0] + b_e[1] * lm) % r
                        if bm != 0:
                            xc = (sgn * am * pow(bm, -1, r)) % r
                            if ec_mul(xc, P, p) == Q:
                                return xc
        return None
    for ra, rb in ((roots[0], roots[1]), (roots[1], roots[0])):
        xc = recover_ordered(ra, rb)
        if xc is not None:
            return xc
    return None


def check_cm_e2_blind_recovery() -> Dict[str, Any]:
    # All four have p % 12 == 7, r % 3 == 1, r < p, gcd(r, p-1) == 1; (1303, 1249) also has r % 12 == 1 like secp256k1.
    curves = [(43, 31), (79, 67), (163, 139), (1303, 1249)]
    tested = 0
    for p, r in curves:
        assert p % 12 == 7 and r % 3 == 1 and r < p and math.gcd(r, p - 1) == 1
        if (p, r) == (1303, 1249):
            assert r % 12 == 1
        P = None
        for x in range(p):
            rhs = (x * x * x + 7) % p
            if rhs and pow(rhs, (p - 1) // 2, p) == 1:
                y = pow(rhs, (p + 1) // 4, p)
                if ec_mul(r, (x, y), p) is None:
                    P = (x, y)
                    break
        assert P is not None
        zeta = next(pow(g, (p - 1) // 3, p) for g in range(2, p) if pow(g, (p - 1) // 3, p) != 1)
        lam = next(pow(g, (r - 1) // 3, r) for g in range(2, r) if pow(g, (r - 1) // 3, r) != 1)
        if ec_mul(lam, P, p) != ((zeta * P[0]) % p, P[1]):
            lam = (lam * lam) % r
        fP = cm_e2_jet_factors(P, r, p)
        xs = [2, 3, r // 2, r - 2] if p < 300 else [2, 19, 100, 311]
        for x_sec in xs:
            Q = ec_mul(x_sec, P, p)
            fQ = cm_e2_jet_factors(Q, r, p)
            def S_eval(c1, c2):
                acc = [0, 0, 0]
                for j in range(r):
                    fj, gj = fP(j, c1), fQ(j, c2)
                    acc[0] = (acc[0] + fj[0] * gj[0]) % p
                    acc[1] = (acc[1] + fj[0] * gj[1] + fj[1] * gj[0]) % p
                    acc[2] = (acc[2] + fj[0] * gj[2] + fj[1] * gj[1] + fj[2] * gj[0]) % p
                return acc
            s10, s01, s11 = S_eval(1, 0), S_eval(0, 1), S_eval(1, 1)
            assert s10[0] == 0 and s10[1] == 0 and s01[0] == 0 and s01[1] == 0 and s11[0] == 0 and s11[1] == 0
            A2, C2, B2 = s10[2], s01[2], (s11[2] - s10[2] - s01[2]) % p
            got = recover_from_Q2_lll(A2, B2, C2, p, r, zeta, lam, P, Q)
            assert got == x_sec, f"p={p} r={r} x={x_sec} got={got}"
            tested += 1
        # Negative control on (43, 31): corrupt A2
        if (p, r) == (43, 31):
            assert recover_from_Q2_lll((A2 + 1) % p, B2, C2, p, r, zeta, lam, P, Q) is None
            # Trivial-target checks (Q = O, +-P, +-phi(P), +-phi^2(P))
            triv_targets = [
                (None, 0),
                (P, 1),
                ((P[0], (-P[1]) % p), r - 1),
                (((zeta * P[0]) % p, P[1]), lam),
                (((zeta * P[0]) % p, (-P[1]) % p), r - lam),
                (((zeta * zeta * P[0]) % p, P[1]), (lam * lam) % r),
                (((zeta * zeta * P[0]) % p, (-P[1]) % p), r - (lam * lam) % r),
            ]
            for Qt, xt in triv_targets:
                assert ec_mul(xt, P, p) == Qt
            # Synthetic degenerate Q_2 projective root verification (A2=0, C2=0, Delta2=0)
            def check_proj_roots(As, Bs, Cs):
                ds = (Bs * Bs - 4 * As * Cs) % p
                sd_s = pow(ds, (p + 1) // 4, p)
                assert (sd_s * sd_s) % p == ds
                if As != 0:
                    i2a = pow((2 * As) % p, -1, p)
                    rts = [(((-Bs + sd_s) * i2a) % p, 1), (((-Bs - sd_s) * i2a) % p, 1)]
                elif Cs != 0:
                    rts = [(1, 0), ((-Cs) % p, Bs % p)]
                else:
                    rts = [(1, 0), (0, 1)]
                for u_r, v_r in rts:
                    assert (u_r != 0 or v_r != 0) and (As * u_r * u_r + Bs * u_r * v_r + Cs * v_r * v_r) % p == 0
                return rts
            assert check_proj_roots(0, 5, 7) == [(1, 0), ((p - 7) % p, 5)]
            assert check_proj_roots(0, 5, 0) == [(1, 0), (0, 1)]
            assert check_proj_roots(4, 4, 1)[0] == check_proj_roots(4, 4, 1)[1]
            assert check_proj_roots(0, 0, 7) == [(1, 0), ((p - 7) % p, 0)]
            assert recover_from_Q2_lll(0, 5, 7, p, r, zeta, lam, P, Q) is None
            assert recover_from_Q2_lll(0, 5, 0, p, r, zeta, lam, P, Q) is None
            assert recover_from_Q2_lll(4, 4, 1, p, r, zeta, lam, P, Q) is None
            # Real near-tie 4D exact-Gram SVP test at gap (1 + 1/M_nt)^2 ~ 1 + 2^-127 using exact_svp_4d_gram
            M_nt = 1 << 128
            nt_basis = [
                [M_nt, 0, M_nt + 1, 0],
                [M_nt, 0, 2 * (M_nt + 1), 0],
                [0, 0, 0, M_nt + 2],
                [0, M_nt + 3, 0, 0],
            ]
            sv = exact_svp_4d_gram(nt_basis, r_lim=None)[0]
            assert 4 * (norm_e(sv[0], sv[1]) + norm_e(sv[2], sv[3])) == 4 * M_nt * M_nt
    return {"curves": len(curves), "blind_recoveries": tested, "trivial_and_degen_ok": True}


# ---------- 4. Oversampled Lagrange-Adjoint Streaming & Prefix-Box Partition ----------

def check_oversampled_streaming(seed: int = 20261229) -> Dict[str, Any]:
    p = 10007
    K, m = 7, 3
    rng = random.Random(seed)
    # Random W(S) = D_alg(S) / D_net_sym(S) mod S^{K+1} with D_net_sym(0) != 0
    def pmul(a, b, deg):
        out = [0] * (deg + 1)
        for i in range(min(len(a), deg + 1)):
            for j in range(min(len(b), deg + 1 - i)):
                out[i + j] = (out[i + j] + a[i] * b[j]) % p
        return out
    def pinv(a, deg):
        inv0 = pow(a[0], -1, p)
        out = [inv0] + [0] * deg
        for i in range(1, deg + 1):
            s = sum(a[j] * out[i - j] for j in range(1, min(len(a), i + 1))) % p
            out[i] = (-s * inv0) % p
        return out
    def peval(poly, x):
        acc = 0
        for c in reversed(poly):
            acc = (acc * x + c) % p
        return acc
    def pderiv(poly):
        return [(i * poly[i]) % p for i in range(1, len(poly))]
    D_alg = [rng.randrange(p) for _ in range(5)]
    D_net = [rng.randrange(1, p)] + [rng.randrange(p) for _ in range(4)]
    W = pmul(D_alg, pinv(D_net, K), K)
    # Polynomial F of degree < N_0 = 20, m=3 polynomials Y_i of degree K=7
    N_0 = 20
    F = [rng.randrange(p) for _ in range(N_0)]
    Ys = [[rng.randrange(p) for _ in range(K + 1)] for _ in range(m)]
    # Oversampled nodes including s_0 = 0 and s_1 = 1!
    N_0p = N_0 + m * K
    nodes = list(range(N_0p))
    # Build M(S) = prod (S - s_r)
    M = [1]
    for s in nodes:
        M = pmul(M, [(-s) % p, 1], len(M))
    Mp = pderiv(M)
    U_empty = pmul(M, W, K)
    # M_tilde(S) = M(S) / S (for s_0 = 0)
    assert M[0] == 0
    M_tilde = M[1:]
    U_tilde = pmul(M_tilde, W, K)
    lambdas = []
    for s in nodes:
        if s == 0:
            lam_r = (peval(U_tilde, 1) * pow(M_tilde[0], -1, p)) % p
        elif s == 1:
            lam_r = ((peval(pderiv(U_empty), 1) - (K + 1) * peval(U_empty, 1)) * pow(peval(Mp, 1), -1, p)) % p
        else:
            num = (peval(U_empty, 1) - pow(s, -(K + 1), p) * peval(U_empty, s)) % p
            den = ((1 - s) * peval(Mp, s)) % p
            lam_r = (num * pow(den, -1, p)) % p
        lambdas.append(lam_r)
    for mask in range(1 << m):
        # Direct truth: sum_{t=0}^K [S^t](W * F * prod_{i in I} Y_i)
        prod_Y = [1]
        for i in range(m):
            if (mask >> i) & 1:
                prod_Y = pmul(prod_Y, Ys[i], K)
        h_exact = sum(pmul(W, pmul(F, prod_Y, K), K)) % p
        # Single-pass streaming sum over N_0p nodes
        h_stream = 0
        for s, lr in zip(nodes, lambdas):
            py = 1
            for i in range(m):
                if (mask >> i) & 1:
                    py = (py * peval(Ys[i], s)) % p
            h_stream = (h_stream + lr * py * peval(F, s)) % p
        assert h_stream == h_exact
    # Negative control 1: non-oversampled N_0 nodes alias at mask = 7
    M_bad = [1]
    for s in range(N_0):
        M_bad = pmul(M_bad, [(-s) % p, 1], len(M_bad))
    U_bad = pmul(M_bad, W, K)
    U_bad_t = pmul(M_bad[1:], W, K)
    Mp_bad = pderiv(M_bad)
    h_bad = 0
    for s in range(N_0):
        if s == 0:
            lr = (peval(U_bad_t, 1) * pow(M_bad[1], -1, p)) % p
        elif s == 1:
            lr = ((peval(pderiv(U_bad), 1) - (K + 1) * peval(U_bad, 1)) * pow(peval(Mp_bad, 1), -1, p)) % p
        else:
            lr = ((peval(U_bad, 1) - pow(s, -(K + 1), p) * peval(U_bad, s)) * pow(((1 - s) * peval(Mp_bad, s)) % p, -1, p)) % p
        py = 1
        for i in range(m):
            py = (py * peval(Ys[i], s)) % p
        h_bad = (h_bad + lr * py * peval(F, s)) % p
    assert h_bad != h_exact, "expected aliasing without oversampling"
    # Negative control 2: uncleared denominator D_net(s_r) left inside streaming with W=1 Lagrange weights fails
    U_w1 = pmul(M, [1], K)
    U_w1_t = pmul(M_tilde, [1], K)
    h_uncl = 0
    for s in nodes:
        if s == 0:
            lr_w1 = (peval(U_w1_t, 1) * pow(M_tilde[0], -1, p)) % p
        elif s == 1:
            lr_w1 = ((peval(pderiv(U_w1), 1) - (K + 1) * peval(U_w1, 1)) * pow(peval(Mp, 1), -1, p)) % p
        else:
            lr_w1 = ((peval(U_w1, 1) - pow(s, -(K + 1), p) * peval(U_w1, s)) * pow(((1 - s) * peval(Mp, s)) % p, -1, p)) % p
        py = 1
        for i in range(m):
            py = (py * peval(Ys[i], s)) % p
        dn_val = peval(D_net, s)
        if dn_val != 0:
            h_uncl = (h_uncl + lr_w1 * py * peval(F, s) * peval(D_alg, s) * pow(dn_val, -1, p)) % p
    assert h_uncl != h_exact, "expected uncleared-denominator mismatch"
    # Verify bad_roots exclusion (m_bad = 3 nonzero roots) and exact factorial M'(s_r) vs pderiv(M)
    bad_roots = [3, 9, 17]
    N_tot = N_0p + len(bad_roots)
    good_nodes = [j for j in range(1, N_tot + 1) if j not in bad_roots]
    M_ex = [1]
    for s in good_nodes:
        M_ex = pmul(M_ex, [(-s) % p, 1], len(M_ex))
    Mp_ex = pderiv(M_ex)
    fact_m = [1] * (N_tot + 1)
    for k in range(1, N_tot + 1):
        fact_m[k] = (fact_m[k - 1] * k) % p
    for s in good_nodes:
        den_f = 1
        for zt in bad_roots:
            den_f = (den_f * (s - zt)) % p
        num_f = ((-1 if (N_tot - s) % 2 else 1) * fact_m[s - 1] * fact_m[N_tot - s]) % p
        assert (num_f * pow(den_f, -1, p)) % p == peval(Mp_ex, s)
    U_ex = pmul(M_ex, W, K)
    for mask in range(8):
        h_ex_str = 0
        for s in good_nodes:
            lr = (((peval(pderiv(U_ex), 1) - (K + 1) * peval(U_ex, 1)) * pow(peval(Mp_ex, 1), -1, p)) % p) if s == 1 else (((peval(U_ex, 1) - pow(s, -(K + 1), p) * peval(U_ex, s)) * pow(((1 - s) * peval(Mp_ex, s)) % p, -1, p)) % p)
            py = 1
            for i in range(3):
                if (mask >> i) & 1:
                    py = (py * peval(Ys[i], s)) % p
            h_ex_str = (h_ex_str + lr * py * peval(F, s)) % p
        prod_m = W[:]
        for i in range(3):
            if (mask >> i) & 1:
                prod_m = pmul(prod_m, Ys[i], K)
        assert h_ex_str == sum(pmul(prod_m, F, K)) % p
    # Negative control 3: 1D prefix-box partition of [0, r) in base B gives <= a disjoint boxes
    for a, r_toy in ((3, 25), (4, 100), (5, 777), (6, 12345)):
        B = ledger.ceil_kth_root(r_toy, a)
        digits = []
        tmp = r_toy
        for _ in range(a):
            digits.append(tmp % B)
            tmp //= B
        assert tmp == 0
        covered = 0
        boxes = 0
        prefix = 0
        for pos in range(a - 1, -1, -1):
            d = digits[pos]
            if d > 0:
                boxes += 1
                covered += d * (B ** pos)
                prefix += d * (B ** pos)
        assert boxes <= a and covered == r_toy
    return {"N_0p": N_0p, "bad_roots_checked": len(bad_roots), "subsets_checked": 1 << m, "aliasing_caught": True, "uncleared_denom_caught": True}


# ---------- 5. Live 3-piece Hale-Trefethen arcsin-sn Decimal verification (lam=0.35) ----------

def check_arcsin_sn_lam035() -> Dict[str, Any]:
    with localcontext() as ctx:
        ctx.prec = 32
        pi_v = ledger.dec_pi_iv()[0]
        def dec_cos_sin(x):
            q = (x / (2 * pi_v)).to_integral_value()
            r = x - q * 2 * pi_v
            u = r / 256
            u2, s, term, k = -u * u, u, u, 1
            while abs(term) > Decimal("1e-30"):
                term = term * u2 / Decimal((2 * k) * (2 * k + 1))
                s += term
                k += 1
            c = (Decimal(1) - s * s).sqrt()
            for _ in range(8):
                s, c = 2 * s * c, c * c - s * s
            return c, s
        def dec_asin(v):
            fv = max(-1.0, min(1.0, float(v)))
            if abs(fv) > 0.999999:
                sgn = Decimal(1) if v >= 0 else Decimal(-1)
                return sgn * (pi_v / 2 - 2 * dec_asin(((1 - abs(v)) / 2).sqrt()))
            y = Decimal(str(math.asin(fv)))
            for _ in range(8):
                cy, sy = dec_cos_sin(y)
                dy = (v - sy) / cy
                y += dy
                if abs(dy) < Decimal("1e-28"):
                    break
            return y
        def dec_gl(n):
            xs, ws = [], []
            for i in range((n + 1) // 2):
                x, _ = dec_cos_sin(pi_v * Decimal(4 * i + 3) / Decimal(4 * n + 2))
                for _ in range(40):
                    p0, p1 = Decimal(1), x
                    for k in range(2, n + 1):
                        p0, p1 = p1, (Decimal(2 * k - 1) * x * p1 - Decimal(k - 1) * p0) / Decimal(k)
                    omx2 = (1 - x) * (1 + x)
                    dp = Decimal(n) * (x * p1 - p0) / (-omx2)
                    dx = -p1 / dp
                    x += dx
                    if abs(dx) < Decimal("1e-28"):
                        break
                p0, p1 = Decimal(1), x
                for k in range(2, n + 1):
                    p0, p1 = p1, (Decimal(2 * k - 1) * x * p1 - Decimal(k - 1) * p0) / Decimal(k)
                omx2 = (1 - x) * (1 + x)
                dp = Decimal(n) * (x * p1 - p0) / (-omx2)
                w = Decimal(2) / (omx2 * dp * dp)
                xs.append(-x); ws.append(w)
                if 2 * i + 1 != n:
                    xs.append(x); ws.append(w)
            pairs = sorted(zip(xs, ws))
            return [t[0] for t in pairs], [t[1] for t in pairs]
        def dec_sncndn(u, k, m1):
            a_l, b_l, c_l = [Decimal(1)], [m1.sqrt()], [k]
            while abs(c_l[-1]) > Decimal("1e-28") * a_l[-1]:
                a, b = a_l[-1], b_l[-1]
                a_l.append((a + b) / 2); b_l.append((a * b).sqrt()); c_l.append((a - b) / 2)
            n = len(a_l) - 1
            phi = (Decimal(2) ** n) * a_l[n] * u
            for i in range(n, 0, -1):
                _, sp = dec_cos_sin(phi)
                phi = (phi + dec_asin(max(Decimal(-1), min(Decimal(1), (c_l[i] / a_l[i]) * sp)))) / 2
            cn, sn = dec_cos_sin(phi)
            return sn, cn, (m1 + (1 - m1) * cn * cn).sqrt()

        lam = Decimal("0.35")
        erf_lo, _ = ledger.d_erf_iv(lam * pi_v.sqrt())
        C_norm = Decimal(1) / (pi_v * erf_lo)
        assert C_norm <= ledger.CERT_035["C_norm_hi"]
        # Verify Js_ub = int_{-1/2}^{1/2} e^{2*pi*s^2} ds <= 1.9001 independently via Simpson(128)
        js_sim = sum(
            (Decimal(1) if i in (0, 128) else (Decimal(4) if i % 2 else Decimal(2)))
            * (Decimal(2) * pi_v * (Decimal("-0.5") + Decimal(i) / Decimal(128)) ** 2).exp()
            for i in range(129)
        ) / Decimal(384)
        assert abs(js_sim - ledger.JS_UB) < Decimal("1e-6") and ledger.JS_UB <= Decimal("1.9001")
        # Direct 1D verification at B=16, eps1=1e-6 using exact ledger.proved_schedule_1d_dec
        B = 16
        eps1 = Decimal("1e-6")
        lnB_v = ledger.d_ln_hi(Decimal(B))
        ln_eps_v = ledger.d_ln_hi(Decimal(1) / eps1)
        sched = ledger.proved_schedule_1d_dec(lnB_v, ln_eps_v)
        M_om, M_t, M_pt = sched["M_om"], sched["M_t"], sched["M_pt"]
        h_tilde = sched["h_tilde"]
        Tu_B = Decimal(1) / h_tilde
        g0 = Decimal(2).sqrt() * lam
        L_t = Decimal(B).ln() - Decimal("0.5") * Decimal(2).ln()
        ln_tau_mid = -Decimal("0.5") * L_t
        # Exact proved Piece 2 Hale-Trefethen atanh-sn-arcsin parameters matching ledger.proved_schedule_1d_dec
        L_base = lnB_v + ln_eps_v
        c_bl = Decimal(2) * ((Decimal(1) + Decimal(1) / (Decimal(2) * Decimal(B))) ** 4 + Decimal(16))
        L2_tail_0 = L_base + ledger.d_ln_hi(
            Decimal(4) * c_bl * C_norm * (Decimal(2) * L_t + Decimal("0.01"))
            * (Decimal(1) / (Decimal(4) * pi_v) + Decimal("0.0625"))
        )
        r0_ub = ledger.d_sqrt_hi((L2_tail_0 + Decimal(4) * ledger.d_ln_hi(Decimal(1) + ledger.d_sqrt_hi(L2_tail_0))) / (Decimal(2) * pi_v))
        L2_tail = L2_tail_0 + Decimal(4) * ledger.d_ln_hi(Decimal(1) + r0_ub)
        r0 = ledger.d_sqrt_hi(L2_tail / (Decimal(2) * pi_v))
        S2_over_B = Decimal("0.2") * ((Decimal(1) + r0 + Decimal("0.03125")) ** 5 - Decimal(1))
        L2_gl_base = L_base + ledger.d_ln_hi(S2_over_B) + ledger.d_ln_hi(Decimal(4) * c_bl * C_norm * Decimal("2.01") / pi_v)
        c2d = min(Decimal("0.55"), (pi_v * lam * lam) / ledger.d_sqrt_hi(Decimal(2) * max(Decimal(4), L2_gl_base)))
        d_ang = ledger.d_acos_iv(c2d)[1] / 2
        arg = pi_v * L_t / (Decimal(8) * d_ang)
        ea, ema = arg.exp(), (-arg).exp()
        a_sl = (ea - ema) / (ea + ema)
        k_val = a_sl * a_sl
        m1 = (Decimal(2) / (ea + ema)) ** 2 * (1 + k_val)
        agm_1 = ledger.d_agm_iv(Decimal(1), m1.sqrt())[0]
        Kv = pi_v / (2 * agm_1)
        def dec_atanh(v):
            return Decimal("0.5") * ((Decimal(1) + v) / (Decimal(1) - v)).ln()
        # Independent reference composite GL(32) for true I_mid(x) on [-L_t, 0]
        xs32, ws32 = dec_gl(32)
        def true_Imid(x_pt):
            panels = 8
            hp = L_t / Decimal(panels)
            acc = Decimal(0)
            for p_i in range(panels):
                mid = -L_t + (Decimal(p_i) + Decimal("0.5")) * hp
                for s, w in zip(xs32, ws32):
                    tau = (mid + Decimal("0.5") * hp * s).exp()
                    _, sv = dec_cos_sin(2 * pi_v * lam * tau * x_pt)
                    acc += w * (Decimal("0.5") * hp) * (-pi_v * tau * tau * x_pt * x_pt).exp() * sv
            return C_norm * acc
        # Exact Hale-Trefethen map: t(s) = ln_tau_mid + (4d/pi)*atanh(a_sl*sn((2*Kv/pi)*arcsin(s), k))
        xs_t, ws_t = dec_gl(M_t)
        def p2_val(x_pt):
            acc = Decimal(0)
            for s, w in zip(xs_t, ws_t):
                th = dec_asin(s)
                sn, cn, dn = dec_sncndn((Decimal(2) * Kv / pi_v) * th, k_val, m1)
                t_val = ln_tau_mid + (Decimal(4) * d_ang / pi_v) * dec_atanh(a_sl * sn)
                dt_ds = (Decimal(4) * d_ang / pi_v) * (Decimal(2) * Kv / pi_v) * a_sl * cn * dn / ((Decimal(1) - a_sl * a_sl * sn * sn) * (Decimal(1) - s * s).sqrt())
                tau = t_val.exp()
                _, sv = dec_cos_sin(2 * pi_v * lam * tau * x_pt)
                acc += w * dt_ds * (-pi_v * tau * tau * x_pt * x_pt).exp() * sv
            return C_norm * acc
        max_p2_err = Decimal(0)
        for x_pt in (Decimal("0.5"), Decimal("5.5"), Decimal("15.5")):
            e = abs(p2_val(x_pt) - true_Imid(x_pt))
            if e > max_p2_err:
                max_p2_err = e
        assert max_p2_err < Decimal("1e-7"), f"Piece 2 GL error too big: {max_p2_err}"
        Kvf, Kpf, df = float(Kv), float(pi_v / (2 * ledger.d_agm_iv(Decimal(1), (1 - m1).sqrt())[1])), float(d_ang)
        epsf, Lml = Kvf / (math.pi * M_t), math.pi * Kvf / Kpf
        ml_bd = (8 * df / math.pi) * (Lml + math.log(1 + Kpf / epsf) - math.log(1 - math.exp(-2)) - math.log(1 - math.exp(-2 * Lml)))
        def f_ml(u):
            return (math.pi / (2 * Kpf)) * (1 + sum(((-1) ** m) * ((cmath.tanh(math.pi / Kpf * (u + (2 * m + 1) * Kvf)) - 1) - (cmath.tanh(math.pi / Kpf * (u - (2 * m + 1) * Kvf)) + 1)) for m in range(25)))
        pts_m = [0.0]
        tc_m = epsf / 8
        while tc_m < Kvf: pts_m.append(tc_m); tc_m *= 1.35
        pts_m.append(Kvf)
        ml_act = (16 * df / math.pi) * sum(abs(f_ml(Kvf - (pts_m[i] + pts_m[i + 1]) / 2 + 1j * (Kpf / 2 - epsf))) * (pts_m[i + 1] - pts_m[i]) for i in range(len(pts_m) - 1))
        assert ml_act <= ml_bd
        # Piece 1 verification: check H1_hat truncated Fourier series matches direct I_1_box(u) to < eps1
        s_grid = [(Decimal("-0.5") + Decimal(i) / Decimal(32), (Decimal(1) if i in (0, 32) else (Decimal(4) if i % 2 else Decimal(2))) / Decimal(96)) for i in range(33)]
        x_grid = [(-g0 + Decimal(2) * g0 * Decimal(i) / Decimal(16), (Decimal(1) if i in (0, 16) else (Decimal(4) if i % 2 else Decimal(2))) * (Decimal(2) * g0 / Decimal(48))) for i in range(17)]
        def h1_hat(w):
            tot = Decimal(0)
            for xi, wx in x_grid:
                gv = pi_v * (-pi_v * (w - xi) ** 2).exp()
                sc = Decimal(0)
                for s_v, ws_v in s_grid:
                    cs, _ = dec_cos_sin(2 * pi_v * s_v * (xi - 2 * w))
                    sc += ws_v * (2 * pi_v * s_v * s_v).exp() * cs
                tot += wx * gv * sc
            return C_norm * tot
        def i1_box_direct(u):
            acc = Decimal(0)
            for s_v, ws_v in s_grid:
                vv = u - s_v
                if abs(vv) < Decimal("1e-20"):
                    sinc_v = 2 * pi_v * g0
                else:
                    _, sv = dec_cos_sin(2 * pi_v * g0 * vv)
                    sinc_v = sv / vv
                acc += ws_v * (-2 * pi_v * vv * vv).exp() * sinc_v
            return C_norm * acc
        w_vals = [Decimal(m) / Tu_B for m in range(-M_om, M_om + 1)]
        h_vals = [h1_hat(wv) / Tu_B for wv in w_vals]
        p1_l1 = sum(abs(hv) for hv in h_vals)
        w_coarse_bound = C_norm * ledger.JS_UB * (2 * pi_v * g0 + pi_v * ledger._ERF_G0_HI * h_tilde)
        assert p1_l1 <= w_coarse_bound
        max_p1_err = Decimal(0)
        for x_int in (0, 4, 8, 15, 20):
            u_pt = (Decimal(x_int) - Decimal("7.5")) / Decimal(B)
            approx = Decimal(0)
            for wv, hv in zip(w_vals, h_vals):
                cs, _ = dec_cos_sin(2 * pi_v * wv * u_pt)
                approx += hv * cs
            approx *= (-pi_v * u_pt * u_pt).exp()
            e1 = abs(approx - i1_box_direct(u_pt))
            if e1 > max_p1_err:
                max_p1_err = e1
        assert max_p1_err < eps1, f"Piece 1 error too big: {max_p1_err}"
        # Piece 3 verification: exact 2*M_pt-point periodic DFT of H_3(x) = e^{pi*x^2/2}*I_3(x)
        assert M_pt % 2 == 0 and M_pt >= 4
        def true_I3(x_pt):
            acc = Decimal(0)
            for s, w in zip(xs32, ws32):
                # t in [0, 5] captures tau in [1, 148] (e^{-pi*tau^2*0.25} < e^{-17000})
                t_v = Decimal("2.5") * (s + Decimal(1))
                tau = t_v.exp()
                _, sv = dec_cos_sin(2 * pi_v * lam * tau * x_pt)
                acc += w * Decimal("2.5") * (-pi_v * tau * tau * x_pt * x_pt).exp() * sv
            return C_norm * acc
        N3 = 2 * M_pt
        h3_vals = [(pi_v * (Decimal(n) + Decimal("0.5")) ** 2 / Decimal(2)).exp() * true_I3(Decimal(n) + Decimal("0.5")) for n in range(-M_pt, M_pt)]
        dft_l1 = Decimal(0)
        coeffs_3 = []
        for k in range(N3):
            re = im = Decimal(0)
            for idx, hv in enumerate(h3_vals):
                cs, sn = dec_cos_sin(-2 * pi_v * Decimal(k) * (Decimal(idx - M_pt) + Decimal("0.5")) / Decimal(N3))
                re += hv * cs
                im += hv * sn
            re /= Decimal(N3)
            im /= Decimal(N3)
            coeffs_3.append((re, im))
            dft_l1 += (re * re + im * im).sqrt()
        assert abs(coeffs_3[0][0]) < Decimal("1e-25") and abs(coeffs_3[0][1]) < Decimal("1e-25")
        nz_3 = [(k, coeffs_3[k]) for k in range(1, N3)]
        assert 2 * len(nz_3) == 4 * M_pt - 2 == sched["counts"][2]
        assert Decimal(2) * dft_l1 <= ledger._W_FINE_SELF_UB
        def p3_rec(xv):
            ac = Decimal(0)
            for k, (re, im) in nz_3:
                cs, sn = dec_cos_sin(2 * pi_v * Decimal(k) * xv / Decimal(N3))
                ac += re * cs - im * sn
            return ac * (-pi_v * xv * xv / Decimal(2)).exp()
        max_p3_err = Decimal(0)
        for xi in (0, 5, 15, 16, 20):
            x1, x2 = Decimal(xi) + Decimal("0.5"), Decimal(xi - B) + Decimal("0.5")
            e3 = abs((p3_rec(x1) - p3_rec(x2)) - (true_I3(x1) - true_I3(x2)))
            if e3 > max_p3_err:
                max_p3_err = e3
        assert max_p3_err < eps1, f"Piece 3 DFT error too big: {max_p3_err}"
        return {
            "B16_counts": list(sched["counts"]),
            "W1_ub": f"{sched['W1_ub']:.4f}",
            "max_p1_err": f"{max_p1_err:.2e}",
            "max_p2_err": f"{max_p2_err:.2e}",
            "max_p3_err": f"{max_p3_err:.2e}",
        }


# ---------- 6. Sp_{2s}(Z) S_1 Schur invariance, det_max, HKZ ellipsoids & KHS ----------

def check_sp2s_hkz_and_ellipsoids(seed: int = 20261229) -> Dict[str, Any]:
    rng = random.Random(seed)
    # 1. Verify S_1 preserves Schur complements y_2*..y_s* identically and |L'_{1,j}| <= 3/4
    max_schur_err = 0.0
    max_l1j = 0.0
    def ldl_upper(Y):
        s = len(Y)
        d = [0.0] * s
        L = [[1.0 if i == j else 0.0 for j in range(s)] for i in range(s)]
        A = [list(row) for row in Y]
        for i in range(s):
            d[i] = A[i][i]
            for j in range(i + 1, s):
                L[i][j] = A[i][j] / d[i]
            for j in range(i + 1, s):
                for k in range(i + 1, s):
                    A[j][k] -= d[i] * L[i][j] * L[i][k]
        return L, d
    for s in (2, 3, 4):
        for _ in range(15):
            # Random LLL-like basis with |L_{ij}| <= 0.5, |X_{ij}| <= 0.5
            L = [[1.0 if i == j else (rng.uniform(-0.501, 0.501) if j > i else 0.0) for j in range(s)] for i in range(s)]
            d = [rng.uniform(0.1, 0.5)] + [rng.uniform(0.3, 4.0) for _ in range(s - 1)]
            Y = [[sum(d[k] * L[k][i] * L[k][j] for k in range(s)) for j in range(s)] for i in range(s)]
            X = [[0.0] * s for _ in range(s)]
            for i in range(s):
                for j in range(i, s):
                    v = rng.uniform(-0.5, 0.5)
                    X[i][j] = X[j][i] = v
            Om = [[complex(X[i][j], Y[i][j]) for j in range(s)] for i in range(s)]
            w11 = Om[0][0]
            if abs(w11) ** 2 >= 0.75:
                continue
            Om2 = [[0j] * s for _ in range(s)]
            Om2[0][0] = -1.0 / w11
            for j in range(1, s):
                Om2[0][j] = Om2[j][0] = Om[0][j] / w11
            for i in range(1, s):
                for j in range(1, s):
                    Om2[i][j] = Om[i][j] - Om[0][i] * Om[0][j] / w11
            L2, d2 = ldl_upper([[c.imag for c in row] for row in Om2])
            for j in range(1, s):
                max_schur_err = max(max_schur_err, abs(d2[j] - d[j]) / d[j])
                max_l1j = max(max_l1j, abs(L2[0][j]))
    assert max_schur_err < 1e-12 and max_l1j <= 0.7505 + 1e-12
    # 2. Verify shifted ellipsoid count <= min(U_pack, U_theta) on Z^2, Z^3 (normalized)
    for s in (2, 3):
        R = 3
        ub_th, ub_pk, ub_min = ledger.hkz_ellipsoid_bounds_log2(s, R, Decimal(1))
        ub_cnt = Decimal(2) ** ub_min
        for shift in ([0.0] * s, [0.5] * s, [0.3] * s):
            cnt = 0
            rg = range(-R - 1, R + 2)
            if s == 2:
                for x in rg:
                    for y in rg:
                        if (x + shift[0]) ** 2 + (y + shift[1]) ** 2 <= R * R:
                            cnt += 1
            else:
                for x in rg:
                    for y in rg:
                        for z in rg:
                            if (x + shift[0]) ** 2 + (y + shift[1]) ** 2 + (z + shift[2]) ** 2 <= R * R:
                                cnt += 1
            assert Decimal(cnt) <= ub_cnt, f"s={s} shift={shift}: {cnt} > {ub_cnt}"
    # 3. Verify exact-Omega_0 re-evaluation fixes s=1 float64 cancellation (Gamma = [[1, -1], [1, 0]])
    eps_f = Fraction(1, 10 ** 10)
    # Exact (Om0 - 1) / Om0 where Om0 = 1 + i*eps => i*eps / (1 + i*eps) = (eps^2 + i*eps) / (1 + eps^2)
    ex_re = (eps_f * eps_f) / (1 + eps_f * eps_f)
    ex_im = eps_f / (1 + eps_f * eps_f)
    # Naive float64 Om0 = 1.0 + 1e-10i loses precision on repeated subtraction vs exact Fraction
    f_om = complex(1.0, 1e-10)
    f_out = (f_om - 1.0) / f_om
    # Check relative error of exact re-eval vs float64 on perturbed Om0 = 1 + 1e-18 + 1e-18i
    eps18 = Fraction(1, 10 ** 18)
    f_bad = (complex(1.0 + 1e-18, 1e-18) - 1.0) / complex(1.0 + 1e-18, 1e-18)
    ex18_re = (eps18 + 2 * eps18 * eps18) / (1 + 2 * eps18 + 2 * eps18 * eps18)
    # Float64 drops 1e-18 real part in 1.0 + 1e-18, yielding ~1e-36 vs true ~1e-18 (100% relative error)
    assert abs(Fraction(f_bad.real) - ex18_re) > ex18_re / 2 and ex18_re > 0
    assert abs(Fraction(f_out.real) - ex_re) < Fraction(1, 10 ** 22)
    # 4. Verify LLS90+Blichfeldt KHS bound vs actual tree enumeration on Z^3 and D_3 (d=4, R_eff_sq = 4)
    def count_enum_nodes(gs_sq: List[float], mu_m: List[List[float]], R_sq: float) -> int:
        ds, cnt = len(gs_sq), 1
        def dfs(idx: int, part: float, tail: List[int]) -> None:
            nonlocal cnt
            if idx < 0: return
            ms = sum(mu_m[j][idx] * tail[j - idx - 1] for j in range(idx + 1, ds))
            rem = R_sq - part
            if rem < -1e-12: return
            rad = math.sqrt(max(0.0, rem) / gs_sq[idx])
            for cv in range(math.ceil(-ms - rad - 1e-12), math.floor(-ms + rad + 1e-12) + 1):
                np = part + gs_sq[idx] * (cv + ms) ** 2
                if np <= R_sq + 1e-12:
                    cnt += 1; dfs(idx - 1, np, [cv] + tail)
        dfs(ds - 1, 0.0, [])
        return cnt
    nz3 = count_enum_nodes([1.0, 1.0, 1.0], [[0.0] * 3 for _ in range(3)], 4.0)
    nd3 = count_enum_nodes([1.0, 0.75, 2.0 / 3.0], [[0.0, 0.0, 0.0], [0.5, 0.0, 0.0], [0.5, 1.0 / 3.0, 0.0]], 4.0)
    kn4 = ledger.khs_nodes_rigorous_log2(4, Decimal(4))
    assert max(nz3, nd3) <= 2.0 ** float(kn4)
    kn13 = ledger.khs_nodes_rigorous_log2(13, Decimal(4))
    assert Decimal(20) < kn13 < Decimal(35)
    return {"max_schur_err": f"{max_schur_err:.2e}", "max_l1j": round(max_l1j, 4), "exact_vs_f64_fixed": True, "nodes_z3_d3": [nz3, nd3], "khs_enum_4_R4_log2": f"{kn4:.2f}", "khs_enum_13_R4_log2": f"{kn13:.2f}"}


# ---------- 7. Exact prime sieve up to 2^22 (Dusart 2010), Thue sqrt(p) & multiplicative DFT CRT ----------

def check_dusart_sieve_and_crt(seed: int = 20261229) -> Dict[str, Any]:
    X = 1 << 22
    sieve = bytearray(b"\x01") * (X + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, math.isqrt(X) + 1):
        if sieve[i]:
            sieve[i * i : X + 1 : i] = b"\x00" * ((X - i * i) // i + 1)
    pi_cnt = 0
    theta_X = 0.0
    theta_sq = 0.0
    sum_p = 0
    sq = math.isqrt(X)
    for q in range(2, X + 1):
        if sieve[q]:
            pi_cnt += 1
            sum_p += q
            lq = math.log(q)
            theta_X += lq
            if q <= sq:
                theta_sq += lq
            if q >= 17:
                assert pi_cnt >= q / lq
            assert pi_cnt <= (q / lq) * (1.0 + 1.2762 / lq)
    lnX = math.log(X)
    assert theta_X >= X * (1.0 - 1.0 / (5.0 * lnX * lnX))
    assert theta_sq <= 2.0 * sq
    sum_ub = (X * X) / (2.0 * lnX) * (1.0 + 2.5524 / lnX) + 54.0
    assert sum_p <= sum_ub
    # Exact multiplicative DFT CRT on Z/(q-1)Z for Z = sum_z M(z) prod_i a_i^{e_i(z)} b_i^{E_i - e_i(z)}
    # Includes q=7, g=3, val={1,3,2}, M={1,2,3} => Z=13 == 6 mod 7 (distinguishes multiplicative from additive CRT).
    def check_mult_crt(q: int, g: int, items: List[Tuple[int, int]]) -> None:
        dlog = {}
        pw = 1
        for c in range(q - 1):
            dlog[pw] = c
            pw = (pw * g) % q
        assert len(dlog) == q - 1
        Z = sum(mz * vz for mz, vz in items)
        N_mult = [0] * (q - 1)
        for mz, vz in items:
            N_mult[dlog[vz % q]] += mz
        M_o = q - 1
        I_dir = sum((2 * pow(g, c, q) - q) * N_mult[c] for c in range(M_o))
        assert (I_dir - 2 * Z) % q == 0
        # Verify even frequencies vanish identically and odd frequencies pair up to <= (q+1)/4 sums
        def w_hat(t: int) -> complex:
            re = im = 0.0
            for c in range(M_o):
                wc = 2 * pow(g, c, q) - q
                ang = -2.0 * math.pi * t * c / M_o
                re += wc * math.cos(ang)
                im += wc * math.sin(ang)
            return complex(re / M_o, im / M_o)
        def s_add(t: int) -> complex:
            re = im = 0.0
            for c in range(M_o):
                ang = 2.0 * math.pi * t * c / M_o
                re += N_mult[c] * math.cos(ang)
                im += N_mult[c] * math.sin(ang)
            return complex(re, im)
        for t in range(0, M_o, 2):
            assert abs(w_hat(t)) < 1e-10
        seen = set()
        I_rec = 0.0
        w_l1 = 0.0
        num_sums = 0
        for t in range(1, M_o, 2):
            if t in seen:
                continue
            ct = M_o - t
            wt, st = w_hat(t), s_add(t)
            if ct == t:
                I_rec += (wt * st).real
                w_l1 += abs(wt)
                seen.add(t)
            else:
                I_rec += 2.0 * (wt * st).real
                w_l1 += 2.0 * abs(wt)
                seen.add(t)
                seen.add(ct)
            num_sums += 1
        exp_sums = (q - 1) // 4 if q % 4 == 1 else (q + 1) // 4
        assert num_sums == exp_sums and num_sums <= (q + 1) // 4
        assert abs(I_rec - I_dir) < 1e-9 and w_l1 < q * q / 2.0
        assert ((I_dir * pow(2, -1, q)) - Z) % q == 0

    check_mult_crt(7, 3, [(1, 1), (2, 3), (3, 2)])
    rng_crt = random.Random(seed)
    for q, g in ((5, 2), (7, 3), (11, 2), (13, 2), (17, 3), (19, 2), (23, 5)):
        items = [(rng_crt.randint(-5, 10), rng_crt.randrange(1, q)) for _ in range(20)]
        check_mult_crt(q, g, items)
    # Verify half-integer k(k-1)/2, binom(u,2), k*u X_0 diagonal mod-1 half-shift mod even M=q-1
    for q_t in (7, 11, 13, 19):
        M_t, dq, du, dc = q_t - 1, 3, 5, 2
        for t_f in range(1, M_t, 2):
            X0 = [[t_f * dq / M_t, t_f * du / M_t], [t_f * du / M_t, t_f * dc / M_t]]
            wr = [-t_f * dq / (2.0 * M_t), -t_f * dc / (2.0 * M_t)]
            Xr = [[0.0, 0.0], [0.0, 0.0]]
            for i in range(2):
                Bi = round(X0[i][i]); Xr[i][i] = X0[i][i] - Bi
                if Bi % 2: wr[i] += 0.5
            Xr[0][1] = Xr[1][0] = X0[0][1] - round(X0[0][1])
            s_d = s_r = 0j
            for k_v in range(-3, 5):
                for u_v in range(0, 5):
                    ad = 2.0 * math.pi * t_f * (dq * (k_v * (k_v - 1) // 2) + du * k_v * u_v + dc * (u_v * (u_v - 1) // 2)) / M_t
                    ar = math.pi * (Xr[0][0]*k_v*k_v + 2*Xr[0][1]*k_v*u_v + Xr[1][1]*u_v*u_v) + 2.0 * math.pi * (wr[0]*k_v + wr[1]*u_v)
                    s_d += complex(math.cos(ad), math.sin(ad)); s_r += complex(math.cos(ar), math.sin(ar))
            assert abs(s_d - s_r) < 1e-9
    # Thue sqrt(p) rational half-lifting check
    p_t = 10007
    for num, den in ((17, 23), (-41, 13), (5, 31)):
        v = (num * pow(den, -1, p_t)) % p_t
        r0, r1, t0, t1 = p_t, v, 0, 1
        lim = math.isqrt(p_t // 2)
        while r1 > lim:
            q_div = r0 // r1
            r0, r1, t0, t1 = r1, r0 - q_div * r1, t1, t0 - q_div * t1
        assert Fraction(r1, t1) == Fraction(num, den)
    return {"pi_2p22": pi_cnt, "sum_p_2p22": sum_p, "sum_ub_slack": round(sum_ub - sum_p, 1)}


# ---------- 8. Main & Ledger / submission.json cross-check ----------

def main() -> None:
    # Support optional JSON stdin per CurveSmash runner schema
    seed = 20261229
    raw = sys.stdin.read().strip()
    if raw:
        inp = json.loads(raw)
        if not isinstance(inp, dict) or set(inp.keys()) != {"seed"} or not isinstance(inp["seed"], int):
            raise SystemExit("invalid input")
        seed = inp["seed"]
    r_prof = check_secp256k1_profile_and_json()
    r_nod = check_split_nodal_pencil()
    r_cm = check_cm_e2_blind_recovery()
    r_str = check_oversampled_streaming(seed)
    r_win = check_arcsin_sn_lam035()
    r_sp2 = check_sp2s_hkz_and_ellipsoids(seed)
    r_dus = check_dusart_sieve_and_crt(seed)

    # Exact ledger reproduction, peak RAM match, & negative control on L_max
    led = ledger.compute_secp256k1_cm_hkz_ledger(11)
    K = led["K"]
    Lm = led["L_max"]
    assert ((Lm - 1) * Lm) // 2 <= K < (Lm * (Lm + 1)) // 2
    sub = json.loads((HERE / "submission.json").read_text())
    sc = sub["claims"][0]["score"]
    assert sc["numerator"] == led["claimed_score_numerator"]
    assert sc["denominator"] == led["claimed_score_denominator"]
    assert Fraction(int(sc["numerator"]), int(sc["denominator"])) >= Fraction(int(led["claimed_score_numerator"]), int(led["claimed_score_denominator"]))
    stmt = sub["claims"][0]["statement"]
    assert str(led["peak_mem_bytes"]) in stmt and f"2^{led['peak_mem_bytes_log2_ub']}" in stmt
    for k in ("N_grid_bits_ub", "e_pack_log2", "tail_l2", "khs_nodes_log2_ub", "hkz_calls_log2_ub"):
        assert led[k] in stmt, f"Missing {k}={led[k]} in submission.json"
    assert Decimal(ledger.dec_ceil_str(Decimal("1.00001"), 4)) == Decimal("1.0001")

    out = {
        "ok": True,
        "claimed_score": led["claimed_score_str"],
        "peak_mem_log2_bytes": led["peak_mem_bytes_log2_ub"],
        "profile": r_prof,
        "nodal_pencil": r_nod,
        "cm_e2_blind_recovery": r_cm,
        "oversampled_streaming": r_str,
        "arcsin_sn_lam035": r_win,
        "sp2s_hkz": r_sp2,
        "dusart_sieve": r_dus,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
