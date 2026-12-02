#!/usr/bin/env python3
"""Self-contained verification experiment for triple-bank-casp-v2 (NIST P-256 ECDLP).
Python 3.12 stdlib only, Docker /snapshot/entrypoint.py + /snapshot/files safe, < 2s runtime."""
from __future__ import annotations
from fractions import Fraction
import hashlib, json, os, random, sys, time

_HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import a64_sim
import ledger

P = ledger.P
R = ledger.R
A_CURVE = P - 3
B_CURVE = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1
MASK44 = (1 << 44) - 1
R256 = 1 << 256
EPS = R256 - P
R_INV = pow(R256, -1, P)

def to_limbs(v: int, n: int = 4) -> list[int]:
    return [(v >> (64 * k)) & MASK64 for k in range(n)]

def from_limbs(w: list[int]) -> int:
    return sum((w[k] & MASK64) << (64 * k) for k in range(len(w)))

def to_mont(v: int) -> int:
    return (v * R256) % P

def write_limbs(mem: a64_sim.BankedMemory, addr: int, v: int, n: int = 4) -> None:
    for k, limb in enumerate(to_limbs(v, n)):
        mem.store64(addr + 8 * k, limb)

def read_limbs(mem: a64_sim.BankedMemory, addr: int, n: int = 4) -> int:
    return from_limbs([mem.load64(addr + 8 * k) for k in range(n)])

def ec_add(P1, P2, p=P, a=A_CURVE):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % p == 0: return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)

def ec_mul(k: int, pt, p=P, a=A_CURVE):
    res, cur = None, pt
    while k:
        if k & 1: res = ec_add(res, cur, p, a)
        cur = ec_add(cur, cur, p, a)
        k >>= 1
    return res

def rcb_alg4_add(P1, P2, p=P, b=B_CURVE):
    X1, Y1, Z1 = P1; X2, Y2, Z2 = P2
    t0 = (X1 * X2) % p; t1 = (Y1 * Y2) % p; t2 = (Z1 * Z2) % p
    t3 = (X1 + Y1) % p; t4 = (X2 + Y2) % p; t3 = (t3 * t4) % p
    t4 = (t0 + t1) % p; t3 = (t3 - t4) % p; t4 = (Y1 + Z1) % p
    X3 = (Y2 + Z2) % p; t4 = (t4 * X3) % p; X3 = (t1 + t2) % p
    t4 = (t4 - X3) % p; X3 = (X1 + Z1) % p; Y3 = (X2 + Z2) % p
    X3 = (X3 * Y3) % p; Y3 = (t0 + t2) % p; Y3 = (X3 - Y3) % p
    Z3 = (b * t2) % p; X3 = (Y3 - Z3) % p; Z3 = (X3 + X3) % p
    X3 = (X3 + Z3) % p; Z3 = (t1 - X3) % p; X3 = (t1 + X3) % p
    Y3 = (b * Y3) % p; t1 = (t2 + t2) % p; t2 = (t1 + t2) % p
    Y3 = (Y3 - t2) % p; Y3 = (Y3 - t0) % p; t1 = (Y3 + Y3) % p
    Y3 = (t1 + Y3) % p; t1 = (t0 + t0) % p; t0 = (t1 + t0) % p
    t0 = (t0 - t2) % p; t1 = (t4 * Y3) % p; t2 = (t0 * Y3) % p
    Y3 = (X3 * Z3) % p; Y3 = (Y3 + t2) % p; X3 = (t3 * X3) % p
    X3 = (X3 - t1) % p; Z3 = (t4 * Z3) % p; t1 = (t3 * t0) % p
    Z3 = (Z3 + t1) % p
    return (X3, Y3, Z3)

def rcb_alg6_dbl(P1, p=P, b=B_CURVE):
    X, Y, Z = P1
    t0 = (X * X) % p; t1 = (Y * Y) % p; t2 = (Z * Z) % p
    t3 = (X * Y) % p; t3 = (t3 + t3) % p; Z3 = (X * Z) % p
    Z3 = (Z3 + Z3) % p; Y3 = (b * t2) % p; Y3 = (Y3 - Z3) % p
    X3 = (Y3 + Y3) % p; Y3 = (X3 + Y3) % p; X3 = (t1 - Y3) % p
    Y3 = (t1 + Y3) % p; Y3 = (X3 * Y3) % p; X3 = (X3 * t3) % p
    t3 = (t2 + t2) % p; t2 = (t2 + t3) % p; Z3 = (b * Z3) % p
    Z3 = (Z3 - t2) % p; Z3 = (Z3 - t0) % p; t3 = (Z3 + Z3) % p
    Z3 = (Z3 + t3) % p; t3 = (t0 + t0) % p; t0 = (t3 + t0) % p
    t0 = (t0 - t2) % p; t0 = (t0 * Z3) % p; Y3 = (Y3 + t0) % p
    t0 = (Y * Z) % p; t0 = (t0 + t0) % p; Z3 = (t0 * Z3) % p
    X3 = (X3 - Z3) % p; Z3 = (t0 * t1) % p; Z3 = (Z3 + Z3) % p
    Z3 = (Z3 + Z3) % p
    return (X3, Y3, Z3)

def proj_to_aff(pt, p=P):
    X, Y, Z = pt
    if Z % p == 0: return None
    zi = pow(Z, -1, p)
    return ((X * zi) % p, (Y * zi) % p)

def win_val_64_96_96(w: int, row_lo: int, latch_val: int) -> tuple[int, int]:
    if w == 0: return (row_lo | ((latch_val >> 32) << 32), 0)
    if w == 1: return (latch_val | (row_lo << 64), 64)
    return (row_lo | (latch_val << 32), 160)

def make_bank_oracle(triples, latch_base: int, latch_fwd: int):
    def bank_oracle(addr: int, latches: dict[int, int]) -> list[int] | None:
        if not (0x4000_0000_0000_0000 <= addr < 0x8000_0000_0000_0000):
            return None
        fam = (addr >> 56) & 0x3F
        idx = (addr >> 38) & 0x3FF
        row_lo = (addr >> 6) & MASK32
        if fam < 6:
            w = fam % 3
            v, sh = win_val_64_96_96(w, row_lo, latches[latch_fwd + 8 * fam])
            res = []
            for sub in (0, 1):
                X1, X2, X3 = triples[2 * idx + sub]
                x1, x2, x3 = X1[0], X2[0], X3[0]
                s1 = (x1 + x2 + x3) % P
                s2 = (x1 * x2 + x1 * x3 + x2 * x3) % P
                s3 = (x1 * x2 * x3) % P
                val = ((s2 * R256 * (v << sh) - (s3 * R256 if w == 0 else 0)) % P) if fam < 3 else (((-s1) * R256 * (v << sh)) % P)
                res += to_limbs(val, 4)
            return res
        X1, X2, X3 = triples[idx]
        xs, ys = (X1[0], X2[0], X3[0]), (X1[1], X2[1], X3[1])
        if 6 <= fam <= 14:
            w = (fam - 6) % 3
            v, sh = win_val_64_96_96(w, row_lo, latches[latch_base + 8 * w])
            coeff = (xs[2] - xs[1]) % P if fam < 9 else ((xs[1] - xs[0]) % P if fam < 12 else (xs[2] - xs[0]) % P)
            return to_limbs((coeff * (v << sh)) % P, 4) + [0, 0, 0, 0]
        if 15 <= fam <= 23:
            m_i, w = (fam - 15) // 3, (fam - 15) % 3
            v, sh = win_val_64_96_96(w, row_lo, latches[latch_base + 8 * w])
            c1 = (3 * xs[m_i] * xs[m_i] + A_CURVE) % P
            q = (((c1 * R_INV * (v << sh)) % P) << 192) // P
            return to_limbs(q, 3) + [0, 0, 0, 0, 0]
        if 24 <= fam <= 32:
            m_i, w = (fam - 24) // 3, (fam - 24) % 3
            v, sh = win_val_64_96_96(w, row_lo, latches[latch_base + 8 * w])
            yX = ys[m_i]; c2 = (2 * yX * yX) % P
            canon = (yX * R_INV * (v << sh)) % P
            b_val = (c2 * R_INV * (v << sh) + (xs[m_i] if w == 0 else 0)) % P
            return to_limbs(canon, 4) + to_limbs((b_val << 192) // P, 3) + [0]
        raise ValueError(f"bad fam {fam}")
    return bank_oracle

def check_encoding_audit() -> dict:
    audit = json.load(open(os.path.join(BASE_DIR, "encoding_audit.json")))
    checked = []
    for u in audit["units"]:
        data = open(os.path.join(BASE_DIR, u["file"]), "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        sim = a64_sim.AArch64Sim(data.decode())
        assert sha == u["sha256"] and len(data) == u["bytes"] <= 65536
        assert len(sim.insns) == u["static_insns"] and u["text_bytes"] == 4 * len(sim.insns)
        assert u["clang_rc"] == 0
        checked.append({"file": u["file"], "bytes": len(data), "insns": len(sim.insns)})
    return {"units_verified": len(checked), "total_insns": audit["total_static_insns"], "units": checked}

def check_protected_track_files() -> dict:
    tracks_dir = os.path.normpath(os.path.join(BASE_DIR, "..", "..", "..", "tracks"))
    tp = os.path.join(tracks_dir, "p256-ecdlp", "target-profile.json")
    cm = os.path.join(tracks_dir, "classical-group-work-v2.json")
    if not (os.path.isfile(tp) and os.path.isfile(cm)):
        return {"repo_mounted": False}
    tp_j, cm_j = json.load(open(tp)), json.load(open(cm))
    assert int(tp_j["field_modulus"], 16) == P and int(tp_j["subgroup_order"], 16) == R
    assert int(tp_j["coefficient_a"], 16) == A_CURVE and int(tp_j["coefficient_b"], 16) == B_CURVE
    assert int(tp_j["generator_P"]["x"], 16) == GX and int(tp_j["generator_P"]["y"], 16) == GY
    assert cm_j["reference_operation_costs"]["p256-ecdlp"] == ledger.C_UNIT
    return {
        "repo_mounted": True,
        "target_profile_sha256": hashlib.sha256(open(tp, "rb").read()).hexdigest(),
        "cost_model_sha256": hashlib.sha256(open(cm, "rb").read()).hexdigest(),
    }

def check_manifest_matches_ledger(cert: dict) -> dict:
    sub_path = os.path.join(BASE_DIR, "submission.json")
    if not os.path.isfile(sub_path):
        return {"present": False}
    sc = json.load(open(sub_path))["claims"][0]["score"]
    f_sub = Fraction(int(sc["numerator"]), int(sc["denominator"]))
    assert f_sub == cert["claim_frac"], f"manifest score {f_sub} != ledger {cert['claim_frac']}"
    return {"present": True, "exact_match": True, "score_decimal": ledger.fmt_frac_ceil(f_sub, 15)}

def check_prime_strides(rng: random.Random) -> dict:
    primes = ledger.generate_pool_primes()
    assert len(primes) == ledger.N_POOLS and primes[0] == 6151 and primes[0] > 2 * ledger.M_X
    assert len(set(primes)) == ledger.N_POOLS and ledger.M_X * primes[-1] < R // 2
    for _ in range(500):
        p1, p2 = rng.sample(range(ledger.N_POOLS), 2)
        c1, c2 = rng.randrange(1, 2 * ledger.M_X + 1), rng.randrange(1, 2 * ledger.M_X + 1)
        assert (c1 * primes[p1] - c2 * primes[p2]) % R != 0
    return {"n_pools": len(primes), "q_min": primes[0], "q_max": primes[-1], "max_scalar": ledger.M_X * primes[-1]}

def check_integrated_kernels_and_e2e_casp_ovf(rng: random.Random, cert: dict) -> dict:
    fwd_sim = a64_sim.AArch64Sim(open(os.path.join(BASE_DIR, "fwd_p256.s")).read())
    bwd_sim = a64_sim.AArch64Sim(open(os.path.join(BASE_DIR, "bwd_p256.s")).read())
    home_sim = a64_sim.AArch64Sim(open(os.path.join(BASE_DIR, "home_p256.s")).read())
    G_pt = (GX, GY)
    K_REC = ((1 << 512) // P) - R256
    LATCH_BASE = 0xC000_0000_0000_0000
    LATCH_FWD  = 0xC000_0000_0000_0100
    HOME_INL   = 0x8000_0000_0000_0000
    HOME_OVF_C = 0x9000_0000_0000_0000
    HOME_OVF_B = 0x9000_0000_0001_0000

    # 1. Field primitives + extreme boundaries + yprep_frac256
    mem = a64_sim.BankedMemory()
    for a in [0, 1, EPS, P - 2, P - 1, R256 - 1] + [rng.randrange(1, P) for _ in range(8)]:
        b = rng.randrange(1, R256) if a == R256 - 1 else rng.randrange(1, P)
        r = fwd_sim.run("gfp_mul_p256", {f"x{k}": l for k, l in enumerate(to_limbs(a) + to_limbs(b))}, mem)
        got = from_limbs([r["regs"][f"x{k}"] for k in range(4)])
        assert got < R256 and (got % P) == (a * b * R_INV) % P
        rs = fwd_sim.run("gfp_sqr_p256", {f"x{k}": l for k, l in enumerate(to_limbs(a))}, mem)
        gots = from_limbs([rs["regs"][f"x{k}"] for k in range(4)])
        assert gots < R256 and (gots % P) == (a * a * R_INV) % P
        if a < P:
            ry = fwd_sim.run("yprep_frac256_p256", {f"x{k}": l for k, l in enumerate(to_limbs(a) + to_limbs(K_REC))}, mem)
            assert from_limbs([ry["regs"][f"x{k}"] for k in range(4)]) == (a << 256) // P
    a_inv = rng.randrange(1, P)
    ri = fwd_sim.run("gfp_inv_p256", {f"x{k}": l for k, l in enumerate(to_limbs(to_mont(a_inv)))}, mem)
    assert from_limbs([ri["regs"][f"x{k}"] for k in range(4)]) % P == to_mont(pow(a_inv, -1, P))
    assert ri["steps"] <= cert["counts"]["gfp_inv_wc"]

    # 2. Zero-synthesis ychain_batch -> yprep -> fwd -> gfp_inv -> bwd -> R2_OVERFLOW -> ovf_scan_p256 -> dlog recovery!
    # Plant a REAL cross-pool NIST P-256 collision between Pool 0 (q0=6151) and Pool 1 (q1=6163) at a genuine
    # non-zero home_id with (H mod 2^20) != 0, proving bwd_p256.s's ubfx x10,#0,#44 feeds EXACT 44-bit bkt into ovf_scan_p256!
    n_pairs, T_X = 1, 2
    M_X = 3 * T_X
    primes = ledger.generate_pool_primes(2)
    q0, q1 = primes[0], primes[1]
    X_p0 = [ec_mul((j + 1) * q0, G_pt) for j in range(M_X)]
    X_p1 = [ec_mul((j + 1) * q1, G_pt) for j in range(M_X)]
    tr0 = [(X_p0[3 * j], X_p0[3 * j + 1], X_p0[3 * j + 2]) for j in range(T_X)]
    tr1 = [(X_p1[3 * j], X_p1[3 * j + 1], X_p1[3 * j + 2]) for j in range(T_X)]

    x_secret = rng.randrange(1 << 200, R - 1)
    Q_pt = ec_mul(x_secret, G_pt)
    # Pick r0, c0, r1 != +-r0 so Z* = X_{0,1} + Y_0 is in E_good AND (home_id mod 2^20) != 0!
    while True:
        r0 = rng.randrange(1, R); c0 = rng.randrange(0, R)
        r1 = rng.randrange(1, R)
        if r1 == r0 or (r1 + r0) % R == 0:
            continue
        # Want X_{0,1} + Y_0 == X_{1,2} + Y_1 => Y_1 = Y_0 + X_{0,1} - X_{1,2}
        # So c1 = (r0 - r1)*x_secret + c0 + 2*q0 - 3*q1 mod R
        c1 = ((r0 - r1) * x_secret + c0 + 2 * q0 - 3 * q1) % R
        Y0 = ec_add(ec_mul(r0, Q_pt), ec_mul(c0, G_pt))
        Y1 = ec_add(ec_mul(r1, Q_pt), ec_mul(c1, G_pt))
        if Y0 is None or Y1 is None:
            continue
        Z_star = ec_add(X_p0[1], Y0)
        assert Z_star == ec_add(X_p1[2], Y1)
        E_star = (Z_star[0] << 192) // P
        guard_res = E_star & 0xFFFF
        H_star = E_star >> 105
        bkt_star = (E_star >> 61) & MASK44
        if 20 <= guard_res <= 65515 and (H_star & 0xFFFFF) != 0 and bkt_star != 0:
            break

    # Step Y0 via ychain_batch_p256 from (Y0 - S0) + S0 to test ychain_batch_p256 live in the pipeline!
    S0 = ec_mul(rng.randrange(1 << 100, R - 1), G_pt)
    Y0_prev = ec_add(Y0, (S0[0], (P - S0[1]) % P))
    mem_yc = a64_sim.BankedMemory()
    Y_ARR, S_ARR, P_BUF, YC_CTX = 0x10000, 0x20000, 0x30000, 0x40000
    write_limbs(mem_yc, Y_ARR, to_mont(Y0_prev[0]), 4); write_limbs(mem_yc, Y_ARR + 32, to_mont(Y0_prev[1]), 4)
    write_limbs(mem_yc, S_ARR, to_mont(S0[0]), 4); write_limbs(mem_yc, S_ARR + 32, to_mont(S0[1]), 4)
    mem_yc.store64(YC_CTX + 0, 1); mem_yc.store64(YC_CTX + 8, Y_ARR)
    mem_yc.store64(YC_CTX + 16, S_ARR); mem_yc.store64(YC_CTX + 24, P_BUF)
    fwd_sim.run("ychain_batch_p256", {"x0": YC_CTX}, mem_yc)
    assert mem_yc.load64(YC_CTX + 32) == 0
    assert read_limbs(mem_yc, Y_ARR, 4) == to_mont(Y0[0]) and read_limbs(mem_yc, Y_ARR + 32, 4) == to_mont(Y0[1])

    # Shared per-home simulated DRAM across BOTH Pool 0 and Pool 1 backward runs (stores real words at real offsets!)
    home_inline_mem: dict[int, dict[int, int]] = {}  # hid -> {byte_off: word}
    home_ovf_mem: dict[int, dict[int, int]] = {}     # hid -> {byte_off: word}
    home_ovf_cur: dict[int, int] = {}                # hid -> cur_va
    emitted_check = []

    def run_gen_pass(triples_cur, Y_cur, pool_id: int, gen_low: int, eps2: int, ovf_limit_bytes: int = 0x10000):
        mem = a64_sim.BankedMemory()
        mem.bank_resolver = make_bank_oracle(triples_cur, LATCH_BASE, LATCH_FWD)
        for k in range(6): mem.latches[LATCH_FWD + 8 * k] = 0
        for k in range(3): mem.latches[LATCH_BASE + 8 * k] = 0
        mem.home_latch_addr = LATCH_BASE + 32
        mem.home_inline_base, mem.home_inline_end = HOME_INL, HOME_INL + (1 << 49)
        mem.home_ovf_cur_addr, mem.home_ovf_base, mem.home_ovf_end = HOME_OVF_C, HOME_OVF_B, HOME_OVF_B + ovf_limit_bytes + 0x10000

        def home_oracle(l2, l1, op, addr, vals):
            hid = (l2 << 23) | (l1 >> 41)
            inl = home_inline_mem.setdefault(hid, {})
            ovf = home_ovf_mem.setdefault(hid, {})
            if op == "casp":
                off = addr - HOME_INL
                c0, c1 = inl.get(off, 0), inl.get(off + 8, 0)
                if c0 == vals[0] and c1 == vals[1]:
                    inl[off], inl[off + 8] = vals[2], vals[3]
                return [c0, c1]
            if op == "store64":
                if HOME_INL <= addr < HOME_INL + (1 << 49):
                    off = addr - HOME_INL
                    inl[off] = vals[0]
                    if (off & 31) == 16:
                        emitted_check.append((hid, off >> 5, vals[0]))
                    return []
                ovf[addr - HOME_OVF_B] = vals[0]
                return []
            if op == "ldadd":
                old = home_ovf_cur.get(hid, HOME_OVF_B)
                home_ovf_cur[hid] = (old + vals[0]) & MASK64
                return [old]
            raise ValueError(f"bad op {op}")

        mem.home_resolver = home_oracle
        EPS_TAB, Y_IN, Y_CTX, P_OUT, CNST = 0x10000, 0x18000, 0x20000, 0x28000, 0x2C000
        FWD_CTX, BATCH_BUF, XDESC_BUF, BWD_CTX = 0x30000, 0x40000, 0x50000, 0x60000
        for c in range(8): write_limbs(mem, EPS_TAB + 64 * c, (c * EPS) % R256, 4)
        write_limbs(mem, Y_IN, to_mont(Y_cur[0]), 4); write_limbs(mem, Y_IN + 32, to_mont(Y_cur[1]), 4)
        write_limbs(mem, CNST, K_REC, 4); write_limbs(mem, CNST + 32, (R256 << 64) % P, 4)
        ryp = fwd_sim.run("yprep_p256", {"x0": Y_IN, "x1": Y_CTX, "x2": LATCH_FWD, "x3": P_OUT, "x4": CNST}, mem)
        assert ryp["steps"] <= cert["counts"]["yprep_wc"]

        r1_val = rng.randrange(1, P)
        mem.store64(FWD_CTX + 0, n_pairs); mem.store64(FWD_CTX + 8, BATCH_BUF)
        for off in range(0, 32, 8): mem.store64(FWD_CTX + 16 + off, mem.load64(Y_CTX + 352 + off))
        write_limbs(mem, FWD_CTX + 48, to_mont(r1_val), 4)
        mem.store64(FWD_CTX + 88, EPS_TAB)
        for k in range(6): mem.store64(FWD_CTX + 96 + 8 * k, mem.load64(P_OUT + 8 * k))
        mem.store64(FWD_CTX + 144, 1 << 38)
        rf = fwd_sim.run("fwd_triple_p256", {"x0": FWD_CTX}, mem)
        assert mem.load64(FWD_CTX + 152) == 0
        A_out = read_limbs(mem, FWD_CTX + 48, 4) % P
        ri2 = fwd_sim.run("gfp_inv_p256", {f"x{k}": l for k, l in enumerate(to_limbs(A_out))}, mem)
        B_in = from_limbs([ri2["regs"][f"x{k}"] for k in range(4)]) % P
        if eps2: B_in = (P - B_in) % P

        for j, (X1, X2, X3) in enumerate(triples_cur):
            write_limbs(mem, XDESC_BUF + 64 * j, to_mont(X2[0]), 4)
            write_limbs(mem, XDESC_BUF + 64 * j + 32, to_mont(X3[0]), 4)
        meta0 = 1 | (pool_id << 53) | (gen_low << 1)
        meta1_base = 0x55AA << 10
        mem.store64(BWD_CTX + 0, T_X)
        mem.store64(BWD_CTX + 8, BATCH_BUF + 64 * (T_X - 1))
        mem.store64(BWD_CTX + 16, XDESC_BUF + 64 * (T_X - 1))
        mem.store64(BWD_CTX + 24, Y_CTX)
        write_limbs(mem, BWD_CTX + 32, B_in, 4)
        mem.store64(BWD_CTX + 64, eps2)
        mem.store64(BWD_CTX + 72, EPS_TAB)
        mem.store64(BWD_CTX + 80, LATCH_BASE)
        mem.store64(BWD_CTX + 88, HOME_INL)
        mem.store64(BWD_CTX + 96, HOME_OVF_C)
        mem.store64(BWD_CTX + 104, HOME_OVF_B + ovf_limit_bytes)
        mem.store64(BWD_CTX + 112, meta0)
        mem.store64(BWD_CTX + 120, meta1_base)
        mem.store64(BWD_CTX + 128, 1 << 38)
        rb = bwd_sim.run("bwd_triple_p256", {"x0": BWD_CTX}, mem)
        B_out = read_limbs(mem, BWD_CTX + 32, 4) % P
        exp_B = ((-pow(r1_val, -1, P)) % P) if eps2 else pow(r1_val, -1, P)
        assert B_out == to_mont(exp_B)
        return ryp["steps"], rf["steps"], rb["steps"], meta0, meta1_base

    # Run Pool 0 (eps2=0) -> writes inline slot at (H_star, bkt_star), then Pool 1 (eps2=1) -> collides and writes R2_OVERFLOW[H_star]!
    yprep_st, fwd_st, bwd_st, m0_p0, m1b_p0 = run_gen_pass(tr0, Y0, pool_id=0, gen_low=0x11, eps2=0)
    _, _, _, m0_p1, m1b_p1 = run_gen_pass(tr1, Y1, pool_id=1, gen_low=0x22, eps2=1)

    # Verify ACTUAL overflow record written at H_star has strictly 44-bit masked bkt == bkt_star (ZERO H contamination)!
    assert H_star in home_ovf_cur and home_ovf_cur[H_star] == HOME_OVF_B + 32
    ovf_h = home_ovf_mem[H_star]
    stored_bkt = ovf_h[24]
    assert stored_bkt == bkt_star and (stored_bkt >> 44) == 0, f"unmasked bkt {stored_bkt:#x} != {bkt_star:#x}"

    # Now run REAL ovf_scan_p256 directly on the ACTUAL memory words written by bwd_triple_p256 for H_star!
    # Map H_star's sparse HH_INLINE at base 0x1000_0000_0000_0000 (so add x4, x22, x3, lsl #5 hits EXACT real offset bkt_star<<5!)
    mem_scan = a64_sim.BankedMemory()
    INL_BASE = 0x1000_0000_0000_0000
    REC_BASE = 0x2000_0000_0000_0000
    OVF_HEAD = 0x3000_0000_0000_0000
    OVF_NEXT = 0x4000_0000_0000_0000
    CAND_BUF = 0x5000_0000_0000_0000
    CAND_CNT = 0x6000_0000_0000_0000
    OS_CTX   = 0x7000_0000_0000_0000
    for off, w in home_inline_mem[H_star].items():
        mem_scan.store64(INL_BASE + off, w)
    for off, w in home_ovf_mem[H_star].items():
        mem_scan.store64(REC_BASE + off, w)
    n_ovf_recs = (home_ovf_cur[H_star] - HOME_OVF_B) // 32
    mem_scan.store64(OS_CTX + 0, REC_BASE); mem_scan.store64(OS_CTX + 8, 0); mem_scan.store64(OS_CTX + 16, n_ovf_recs)
    mem_scan.store64(OS_CTX + 24, INL_BASE); mem_scan.store64(OS_CTX + 32, OVF_HEAD); mem_scan.store64(OS_CTX + 40, OVF_NEXT)
    mem_scan.store64(OS_CTX + 48, (1 << 10) - 1); mem_scan.store64(OS_CTX + 56, CAND_BUF); mem_scan.store64(OS_CTX + 64, CAND_CNT)
    mem_scan.store64(OS_CTX + 72, 64)
    home_sim.run("ovf_scan_p256", {"x0": OS_CTX}, mem_scan)
    assert mem_scan.load64(CAND_CNT) == 1, "end-to-end bwd -> ovf_scan missed real P-256 cross-pool collision!"
    cm0_a, cm1_a = mem_scan.load64(CAND_BUF + 0), mem_scan.load64(CAND_BUF + 8)
    cm0_b, cm1_b = mem_scan.load64(CAND_BUF + 16), mem_scan.load64(CAND_BUF + 24)
    assert (cm0_a, cm1_a) == (m0_p1, m1b_p1 | 0) and (cm0_b, cm1_b) == (m0_p0, m1b_p0 | 0)
    # Disambiguate triple 0 of Pool 1 vs triple 0 of Pool 0 and recover exact x_secret!
    rec_x = None
    for mA in range(3):
        for sA in (1, -1):
            for mB in range(3):
                for sB in (1, -1):
                    for out_s in (1, -1):
                        aA, aB = (mA + 1) * q1, (mB + 1) * q0
                        lhs = (sA * r1 - out_s * sB * r0) % R
                        rhs = (out_s * (aB + sB * c0) - (aA + sA * c1)) % R
                        if lhs != 0:
                            cand = (rhs * pow(lhs, -1, R)) % R
                            if ec_mul(cand, G_pt) == Q_pt:
                                rec_x = cand
    assert rec_x == x_secret, "end-to-end P-256 dlog recovery failed!"

    # 3. Cold CAP_H STADD #-32 bounce-back test: cap H_star at 64B (2 records), re-emit 12 occupied leaves -> bounces back!
    home_ovf_cur[H_star] = HOME_OVF_B
    home_ovf_mem[H_star].clear()
    run_gen_pass(tr0, Y0, pool_id=0, gen_low=0x33, eps2=0, ovf_limit_bytes=32)  # room for 1 rec at H_star
    assert home_ovf_cur[H_star] == HOME_OVF_B + 32
    assert all(off < 32 for off in home_ovf_mem[H_star])

    # 4. Planted zero-product detection in fwd_triple_p256 (Y == X_{0, 4} => zero_flag_out == 1)
    mem_z = a64_sim.BankedMemory()
    mem_z.bank_resolver = make_bank_oracle(tr0, LATCH_BASE, LATCH_FWD)
    for k in range(6): mem_z.latches[LATCH_FWD + 8 * k] = 0
    write_limbs(mem_z, 0x18000, to_mont(X_p0[4][0]), 4); write_limbs(mem_z, 0x18020, to_mont(X_p0[4][1]), 4)
    write_limbs(mem_z, 0x2C000, K_REC, 4); write_limbs(mem_z, 0x2C020, (R256 << 64) % P, 4)
    fwd_sim.run("yprep_p256", {"x0": 0x18000, "x1": 0x20000, "x2": LATCH_FWD, "x3": 0x28000, "x4": 0x2C000}, mem_z)
    for c in range(8): write_limbs(mem_z, 0x10000 + 64 * c, (c * EPS) % R256, 4)
    mem_z.store64(0x30000, n_pairs); mem_z.store64(0x30008, 0x40000)
    for off in range(0, 32, 8): mem_z.store64(0x30010 + off, mem_z.load64(0x20000 + 352 + off))
    write_limbs(mem_z, 0x30030, to_mont(rng.randrange(1, P)), 4)
    mem_z.store64(0x30058, 0x10000)
    for k in range(6): mem_z.store64(0x30060 + 8 * k, mem_z.load64(0x28000 + 8 * k))
    mem_z.store64(0x30090, 1 << 38)
    fwd_sim.run("fwd_triple_p256", {"x0": 0x30000}, mem_z)
    assert mem_z.load64(0x30098) == 1

    # 5. Builder-to-reader zero-synthesis round-trip + zero_zva_256
    mem_b = a64_sim.BankedMemory()
    X1, X2, X3 = tr0[0]
    yX = X1[1]; c2 = (2 * yX * yX) % P; step_a = (yX * R_INV) % P; step_b = (c2 * R_INV) % P
    write_limbs(mem_b, 0x3000, step_a, 4); write_limbs(mem_b, 0x3020, 0, 4)
    sq, sr = divmod(step_b << 192, P); iq, ir = divmod((X1[0] % P) << 192, P)
    write_limbs(mem_b, 0x3040, sq, 3); write_limbs(mem_b, 0x3060, sr, 4)
    write_limbs(mem_b, 0x3080, iq, 3); write_limbs(mem_b, 0x30A0, ir, 4)
    home_sim.run("tbld_comb_row", {"x0": 0x20000, "x1": 10, "x2": 0x3000}, mem_b)
    bo0 = make_bank_oracle(tr0, LATCH_BASE, LATCH_FWD)
    for v in range(10):
        assert [mem_b.load64(0x20000 + 64 * v + 8 * k) for k in range(8)] == bo0((0x5800 << 48) | (v << 6), {LATCH_BASE: 0})
    home_sim.run("tbld_label_row", {"x0": 0x30000, "x1": 10, "x2": 0x3000}, mem_b)
    for v in range(10):
        assert read_limbs(mem_b, 0x30000 + 64 * v, 3) == (((X1[0] + v * step_b) % P) << 192) // P
    write_limbs(mem_b, 0x4000, (X2[0] - X1[0]) % P, 4); write_limbs(mem_b, 0x4020, 0, 4)
    home_sim.run("tbld_canon_row", {"x0": 0x40000, "x1": 10, "x2": 0x4000, "x3": 0x4020}, mem_b)
    for v in range(10):
        assert [mem_b.load64(0x40000 + 64 * v + 8 * k) for k in range(8)] == bo0((0x4900 << 48) | (v << 6), {LATCH_BASE: 0})
    write_limbs(mem_b, 0x5000, step_a, 4); write_limbs(mem_b, 0x5020, 0, 4)
    write_limbs(mem_b, 0x5040, step_b, 4); write_limbs(mem_b, 0x5060, X1[0], 4)
    home_sim.run("tbld_canon_pair_row", {"x0": 0x50000, "x1": 8, "x2": 0x5000}, mem_b)
    for v in range(8):
        assert read_limbs(mem_b, 0x50000 + 64 * v, 4) == (v * step_a) % P
        assert read_limbs(mem_b, 0x50000 + 64 * v + 32, 4) == (X1[0] + v * step_b) % P
    mem_b.store64(0x60000, 0x12345678); mem_b.store64(0x63FF8, 0x87654321)
    rz = home_sim.run("zero_zva_256", {"x0": 0x60000, "x1": 1}, mem_b)
    assert mem_b.load64(0x60000) == 0 and mem_b.load64(0x63FF8) == 0 and rz["steps"] == 132

    # 6. gate_p256 bounded T_REJ=16 test (K-1 -> 1, K -> 0, 16x None exhaustion -> 0 in <= gate_wc!)
    mem_g = a64_sim.BankedMemory()
    K = cert["K_gate"]
    k_lo, k_hi = K & MASK64, K >> 64
    mem_g.rndr_queue = [None, (K - 1) & MASK64, None, (K - 1) >> 64]
    assert home_sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g)["regs"]["x0"] == 1
    mem_g.rndr_queue = [k_lo, k_hi]
    rg2 = home_sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g)
    assert rg2["regs"]["x0"] == 0 and rg2["steps"] == 10
    mem_g.rndr_queue = [None] * 16
    rg_ex = home_sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g)
    assert rg_ex["regs"]["x0"] == 0 and rg_ex["steps"] <= cert["counts"]["gate_wc"]

    # 7. ovf_scan_p256 OVF_WALK_CAP=64 truncation test (70-node chain -> walks exactly 64, never visits rec 0!)
    mem_w = a64_sim.BankedMemory()
    RB, IB, OH, ON, CB, CC, OC = 0x10000, 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x70000
    # Put matching target at rec 0 (pool 1, bkt 5), followed by 65 non-matching recs in same ovf bucket (bkt 5 + 256*k),
    # then rec 66 (pool 2, bkt 5, matching rec 0's key): at depth 66 > 64, OVF_WALK_CAP=64 stops before rec 0!
    mem_w.store64(IB + 5 * 32 + 16, (0x99999 << 16))
    mem_w.store64(RB + 0, 1 | (1 << 53)); mem_w.store64(RB + 16, (0xABCDE << 16)); mem_w.store64(RB + 24, 5)
    for i in range(1, 66):
        mem_w.store64(RB + 32 * i, 1 | (3 << 53))
        mem_w.store64(RB + 32 * i + 16, (i << 16))
        mem_w.store64(RB + 32 * i + 24, 5 + 256 * i)  # same bkt & 0xFF == 5, different full bkt
    mem_w.store64(RB + 32 * 66, 1 | (2 << 53))
    mem_w.store64(RB + 32 * 66 + 16, (0xABCDE << 16))
    mem_w.store64(RB + 32 * 66 + 24, 5)
    mem_w.store64(OC + 0, RB); mem_w.store64(OC + 8, 0); mem_w.store64(OC + 16, 67)
    mem_w.store64(OC + 24, IB); mem_w.store64(OC + 32, OH); mem_w.store64(OC + 40, ON)
    mem_w.store64(OC + 48, 0xFF); mem_w.store64(OC + 56, CB); mem_w.store64(OC + 64, CC)
    mem_w.store64(OC + 72, 64)
    home_sim.run("ovf_scan_p256", {"x0": OC}, mem_w)
    assert mem_w.load64(CC) == 0, "OVF_WALK_CAP=64 failed to truncate chain at 64!"

    return {
        "yprep_steps": yprep_st,
        "fwd_steps_6inc": fwd_st,
        "bwd_steps_6inc": bwd_st,
        "e2e_bwd_to_ovf_scan_p256_recovery_ok": True,
        "e2e_nonzero_home_lo20": hex(H_star & 0xFFFFF),
        "stored_bkt_44b_exact": True,
        "cold_cap_h_bounceback_ok": True,
        "planted_zero_prod_ok": True,
        "builder_to_reader_exact": True,
        "gate_p256_bounded_16_ok": True,
        "ovf_walk_cap_64_ok": True,
    }

def check_theorems_and_rcb(rng: random.Random) -> dict:
    p_inv_neg = (-pow(P, -1, R256)) % R256
    def mont_red_raw(T: int) -> int:
        q = ((T & (R256 - 1)) * p_inv_neg) & (R256 - 1)
        return (T + q * P) >> 256
    max_pair_carries = 0
    for i in range(400):
        u = rng.randrange(EPS, P - EPS)
        v = rng.randrange(P, R256) if i < 100 else rng.randrange(1, P)
        c1 = int(mont_red_raw(u * v) >= R256)
        c2 = int(mont_red_raw((P - u) * v) >= R256)
        assert c1 + c2 <= 1
        max_pair_carries = max(max_pair_carries, c1 + c2)

    for _ in range(400):
        S = rng.randrange(1, P)
        for k in (1, 2, 3, 4):
            def fold_carries(val, kk):
                c_hi, lo = divmod(val + kk * P, R256)
                return int(lo + c_hi * EPS >= R256)
            assert fold_carries(S, k) == int(EPS <= S < k * EPS)
            assert fold_carries(S, k) + fold_carries(P - S, k) <= 1

    G_aff = (GX, GY); G_p = (GX, GY, 1); negG_p = (GX, (P - GY) % P, 1); O_p = (0, 1, 0)
    Q_aff = ec_mul(1234567, G_aff); Q_p = (Q_aff[0], Q_aff[1], 1)
    assert proj_to_aff(rcb_alg4_add(O_p, O_p)) is None
    assert proj_to_aff(rcb_alg4_add(O_p, G_p)) == G_aff
    assert proj_to_aff(rcb_alg4_add(G_p, O_p)) == G_aff
    assert proj_to_aff(rcb_alg4_add(G_p, negG_p)) is None
    assert proj_to_aff(rcb_alg4_add(G_p, G_p)) == ec_add(G_aff, G_aff)
    assert proj_to_aff(rcb_alg6_dbl(G_p)) == ec_add(G_aff, G_aff)
    assert proj_to_aff(rcb_alg4_add(G_p, Q_p)) == ec_add(G_aff, Q_aff)
    assert proj_to_aff(rcb_alg6_dbl(O_p)) is None
    return {"thm1_max_pair_carries": max_pair_carries, "thm2_fold_k1_to_4_exact": True, "rcb_8_cases_ok": True}

def run_small_curve_trials(rng: random.Random, n_trials: int) -> dict:
    ps, bs, rs, Gs = 2003, 1, 2039, (2, 1618)
    pools = [[ec_mul((j + 1) * 7, Gs, ps, ps - 3) for j in range(3)], [ec_mul((j + 1) * 11, Gs, ps, ps - 3) for j in range(3)]]
    pool_scalars = [[(j + 1) * 7 for j in range(3)], [(j + 1) * 11 for j in range(3)]]
    solved = 0
    for _ in range(n_trials):
        x_secret = rng.randrange(1, rs)
        Q_s = ec_mul(x_secret, Gs, ps, ps - 3)
        inline: dict[int, tuple] = {}
        ovf: list[tuple] = []
        recovered = None
        for _step in range(400):
            if recovered is not None: break
            for pid in (0, 1):
                rc = rng.randrange(1, rs); cc = rng.randrange(0, rs)
                Y = ec_add(ec_mul(rc, Q_s, ps, ps - 3), ec_mul(cc, Gs, ps, ps - 3), ps, ps - 3)
                if Y is None: continue
                xs = [pt[0] for pt in pools[pid]]
                d1, d2, d3 = (Y[0] - xs[0]) % ps, (Y[0] - xs[1]) % ps, (Y[0] - xs[2]) % ps
                prod = (d1 * d2 * d3) % ps
                if prod == 0:
                    for m_i in range(3):
                        if Y[0] == xs[m_i]:
                            for sgn in (1, -1):
                                cand = ((sgn * pool_scalars[pid][m_i] - cc) * pow(rc, -1, rs)) % rs
                                if ec_mul(cand, Gs, ps, ps - 3) == Q_s: recovered = cand
                    continue
                I123 = pow(prod, -1, ps); I12 = (d3 * I123) % ps; I13 = (I12 + (xs[2] - xs[1]) * I123) % ps
                i1 = (d2 * I12) % ps; i2 = (i1 + (xs[1] - xs[0]) * I12) % ps; i3 = (i1 + (xs[2] - xs[0]) * I13) % ps
                for m_i, inv_d in enumerate((i1, i2, i3)):
                    X_pt = pools[pid][m_i]; w = (inv_d * inv_d) % ps
                    c1 = (3 * X_pt[0] * X_pt[0] - 3) % ps; c2 = (2 * X_pt[1] * X_pt[1]) % ps
                    base_x = (X_pt[0] + c1 * inv_d + c2 * w) % ps; delta_x = (2 * Y[1] * X_pt[1] * w) % ps
                    for x_leaf in ((base_x - delta_x) % ps, (base_x + delta_x) % ps):
                        meta = (pid, rc, cc)
                        if x_leaf not in inline: inline[x_leaf] = meta
                        else: ovf.append((x_leaf, meta))
            for x_leaf, m_cur in ovf:
                partners = [inline[x_leaf]] + [m for xl, m in ovf if xl == x_leaf and m is not m_cur]
                for m_old in partners:
                    if m_old[0] == m_cur[0]: continue
                    pA, rA, cA = m_cur; pB, rB, cB = m_old
                    for mA in range(3):
                        for sA in (1, -1):
                            for mB in range(3):
                                for sB in (1, -1):
                                    for outer in (1, -1):
                                        aA, aB = pool_scalars[pA][mA], pool_scalars[pB][mB]
                                        lhs = (sA * rA - outer * sB * rB) % rs
                                        rhs = (outer * (aB + sB * cB) - (aA + sA * cA)) % rs
                                        if lhs != 0:
                                            cand = (rhs * pow(lhs, -1, rs)) % rs
                                            if ec_mul(cand, Gs, ps, ps - 3) == Q_s: recovered = cand
                                    if recovered is not None: break
                                if recovered is not None: break
                            if recovered is not None: break
                        if recovered is not None: break
                    if recovered is not None: break
                if recovered is not None: break
            ovf.clear()
        assert recovered == x_secret
        solved += 1
    return {"curve": "y^2=x^3-3x+1 over F_2003 (r=2039)", "trials": n_trials, "solved": solved}

def run_negative_controls(cert: dict) -> dict:
    assert Fraction(cert["K_gate"] - 1, 1 << 128) * cert["lo_run"] < ledger.SUCCESS_TARGET
    overlap_caught = False
    try:
        a64_sim.AArch64Sim("bad:\n ld64b x8, [x12]\n ret\n").run("bad", {"x12": 0x1000}, a64_sim.BankedMemory())
    except AssertionError:
        overlap_caught = True
    assert overlap_caught
    mem = a64_sim.BankedMemory()
    mem.store64(0x1000, 0x1111); mem.store64(0x1008, 0x2222)
    o0, o1 = mem.casp128(0x1000, 0, 0, 0x3333, 0x4444)
    assert (o0, o1) == (0x1111, 0x2222) and mem.load64(0x1000) == 0x1111
    assert not (ledger.ERR_LO <= 15 <= ledger.ERR_HI)
    assert cert["claim_frac"] - Fraction(1, 10**15) < cert["log2_hi"]
    return {"controls_passed": 5, "all_negative_controls_ok": True}

def main() -> None:
    t0 = time.monotonic()
    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    seed = int(inp.get("seed", 20261202))
    small_trials = int(inp.get("small_trials", 6))
    assert 0 <= seed <= (1 << 31) - 1 and 1 <= small_trials <= 20
    rng = random.Random(seed)

    enc = check_encoding_audit()
    prot = check_protected_track_files()
    cert = ledger.compute_certificate(BASE_DIR)
    man = check_manifest_matches_ledger(cert)
    primes = check_prime_strides(rng)
    kern = check_integrated_kernels_and_e2e_casp_ovf(rng, cert)
    thms = check_theorems_and_rcb(rng)
    small = run_small_curve_trials(rng, small_trials)
    neg = run_negative_controls(cert)

    out = {
        "all_checks_pass": True,
        "seed": seed,
        "elapsed_sec": round(time.monotonic() - t0, 3),
        "exact_claim_rational": f"{cert['claim_frac'].numerator}/{cert['claim_frac'].denominator}",
        "exact_claim_decimal": ledger.fmt_frac_ceil(cert["claim_frac"], 15),
        "log2_enclosure": [ledger.fmt_frac_floor(cert["log2_lo"], 18), ledger.fmt_frac_ceil(cert["log2_hi"], 18)],
        "no_ls64_claim_decimal": ledger.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15),
        "K_gate": str(cert["K_gate"]),
        "p_gate_ub": ledger.fmt_frac_ceil(cert["p_gate"], 15),
        "lo_run_lb": ledger.fmt_frac_floor(cert["lo_run"], 15),
        "hot_insts_per_inc_ub": ledger.fmt_frac_ceil(cert["inst_per_inc_hot"], 6),
        "effective_insts_per_inc_ub": ledger.fmt_frac_ceil(cert["eff_inst_per_inc"], 6),
        "peak_memory_bytes": str(cert["memory"]["peak_total"]),
        "peak_memory_log2_ub": ledger.fmt_frac_ceil(cert["memory"]["peak_log2_hi"], 6),
        "all_path_wc_log2_ub": ledger.fmt_frac_ceil(cert["wc_log2_hi"], 6),
        "encoding_audit": enc,
        "protected_track_files": prot,
        "manifest_match": man,
        "prime_strides": primes,
        "kernels": kern,
        "theorems_and_rcb": thms,
        "small_curve_e2e": small,
        "negative_controls": neg,
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
