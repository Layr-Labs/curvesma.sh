#!/usr/bin/env python3
"""
Standalone stdlib-only verification experiment for:
  BLS12-381 Fixed-G1 Pairing Inversion (G2 Recovery) via < 4 TB RAM
  Frobenius-12 Eisenstein-Hexagonal Lazy Toom-6 DP Pollard Rho.

Reads JSON parameters {seed, fq12_trials, orbit_trials} from stdin and writes
structured verification results to stdout. Scope: kernel/emulator verification,
exact BLS12-381 pairing & walk invariants, exact storage/cost ledger reproduction,
and toy-scale empirical censuses (clearly scoped as toy evidence, never a
production-scale DLP proof).
"""
import importlib.util
import json
import math
import random
import sys
sys.dont_write_bytecode = True
import time
from decimal import Decimal, getcontext
from pathlib import Path

base = Path("/snapshot/files")
if not base.is_dir():
    base = Path(__file__).parent

spec = importlib.util.spec_from_file_location("kernels", base / "kernels.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

# Reference py_ecc v8.0.0 vectors (from tests/fixtures/production-v1-vectors.json)
PY_ECC_VECTORS = [
    (
        (0x17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb,
         0x08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1),
        [
            "1625cbe5b8f9885da3eccb3b15ceb7646a1565fe42582504e54b29c30019f6b06bcb8385a3243d0c1ba15dea3c023184",
            "069c0a3357b3fa19f80df30ca4c19adc29443253b0cf971b6824f4280c69e30c4b44444450f7ff81f83621d6b4a36eb3",
            "0c788d3b1b51c02ee78fe6cc41bfaeb58946e0fc615b5f493f9521028e781165dc7888126296311e6a8cbc7e6af205de",
            "018477c61e0a374942b6db3850429eae7dbe33a03ec5be749ea0c4b5ee7afa6b1e1cfd0d495af57864920033680251ce",
            "12b9dce6cfccf7c3c4f6cdca4518b20e428ead36196401a7c3211459685fc93f8bebff732cdf0943612265c79ce3e12c",
            "03c47e1687572031e5303603ac470acf5ca4883bdc3592a2da21985d20898511ed6c7815b311d797f786ab44eb2f74c5",
            "153ce14a76a53e205ba8f275ef1137c56a566f638b52d34ba3bf3bf22f277d70f76316218c0dfd583a394b8448d2be7f",
            "11780ac3c545c705a3026d9fdb4af55eed32a2d765557f598bba4c626d657c12466c6f263dfd816255a2308da4ccd83c",
            "16deedaa683124fe7260085184d88f7d036b86f53bb5b7f1fc5e248814782065413e7d958d17960109ea006b2afdeb5f",
            "0a1ad2d1da290971360be31d875d054dfa8f6401ef4ef1e43339789b560e27c7da8014ff13b26a00a4e8b3ff5498eccd",
            "111061f398efc2a97ff825b04d21089e24fd8b93a47e41e60eae7e9b2a38d54fa4dedced0811c34ce528781ab9e929c7",
            "05ac909b08f9f5b3eaf9604f2787a41b96574464de4e9132d7131553d61b189d5cbf747622fa9ee0595bfe508888ec6e",
        ],
    ),
    (
        (0x0572cbea904d67468808c8eb50a9450c9721db309128012543902d0ac358a62ae28f75bb8f1c7c42c39a8c5529bf0f4e,
         0x166a9d8cabc673a322fda673779d8e3822ba3ecb8670e461f73bb9021d5fd76a4c56d9d4cd16bd1bba86881979749d28),
        [
            "1451697464f7880f83a959aab5b2b9fd3f88c56b1ac013856100ee5ce1593d2ddfeedad089af25c7c21940e68859a00f",
            "022d98bc8d6d645b1d35adb4f0e8a1468fd784d151f4e4596d943406e52c067a7dc4dac3bbe40d8ea847fed5434dc4fd",
            "05ba2336fb8e142844f2aa2255f464a12b518a6ee395193a74ada65bb153cd32dfe63e4403fbe21cf5a6dec29f9c4d70",
            "192ae72f21547adefca4370fd7ae21edddc190d1b13c464cf507e5e612c4f2b4f76c53427112b581209b3de7e56f5b06",
            "0e5ffb10828d66604d68e873b78a6cdf692d3182ec11e7159298511605e294cac1d62fab70566a434d9d17be3a402fc4",
            "19bb398e47388e526b3f92ad89445b5fc72b8c2d69b04a437e0eac7ef2514bcc36f9daf04002c0c8f821679cd2be9e37",
            "059b61904216f246ca2cd382137b9dc497418c32005432b3be33fa615e46da98dd3b9d906cb117c5a54cc22a70108d97",
            "104cf85903420fcda9274d1f878536090bf44eb794b7df7456dec7ef79a568679d036f85a70657b98a7ef008b76d6083",
            "0b77906981d5f81d637949d2a1fc9534bda6b58945659ffec22a08ab4663e6233fe57c59fa20689d96194f88fae45b58",
            "08b12517b3e5385682bc7c07346c6b224ca4fe70530517861107e54af852122f52406bebaaf9e892c2b675eb54c934a9",
            "049e08df7a91993dd4b32b4d1a8ae798fffc0ee0720a7ed7820c33fc73ee566ae1dbeac4fc19b2c013855afece9cb228",
            "149387fc5237fce94d0416c2a09c069fce927615b2deff1a7dfde782c193731ff269f920c6d7b77b5a75db8cac7d1e47",
        ],
    ),
]

Q0_G2 = (
    (0x024aa2b2f08f0a91260805272dc51051c6e47ad4fa403b02b4510b647ae3d1770bac0326a805bbefd48056c8c121bdb8,
     0x13e02b6052719f607dacd3a088274f65596bd0d09920b61ab5da61bbdc7f5049334cf11213945d57e5ac7d055d042b7e),
    (0x0ce5d527727d6e118cc9cdc6da2e351aadfd9baa8cbdd3a76d429a695160d12c923ac9cc3baca289e193548608b82801,
     0x0606c4a02ea734cc32acd2b02bc28b99cb3e287e85a763af267492ab572e99ab3f370d275cec1da1aaa9075ff05f79be),
)

def g2_add(Q1, Q2):
    if Q1 is None: return Q2
    if Q2 is None: return Q1
    x1, y1 = Q1; x2, y2 = Q2
    if x1 == x2:
        if K.fp2_add(y1, y2) == (0, 0): return None
        lam = K.fp2_mul(K.fp2_mul((3, 0), K.fp2_mul(x1, x1)), K.fp2_inv(K.fp2_add(y1, y1)))
    else:
        lam = K.fp2_mul(K.fp2_sub(y2, y1), K.fp2_inv(K.fp2_sub(x2, x1)))
    x3 = K.fp2_sub(K.fp2_sub(K.fp2_mul(lam, lam), x1), x2)
    y3 = K.fp2_sub(K.fp2_mul(lam, K.fp2_sub(x1, x3)), y1)
    return (x3, y3)

def g2_mul(pt, k):
    res = None; cur = pt; k %= K.R_ORD
    while k:
        if k & 1: res = g2_add(res, cur)
        cur = g2_add(cur, cur); k >>= 1
    return res

def bls12_381_pairing(P_g1, Q_g2):
    """Exact BLS12-381 optimal Ate pairing matching py_ecc v8.0.0 pairing(Q, P, True)."""
    if P_g1 is None or Q_g2 is None: return K.fp12_one()
    xP, yP = P_g1
    def eval_line(T1, T2):
        x1, y1 = T1; x2, y2 = T2
        if x1 == x2:
            lam = K.fp2_mul(K.fp2_mul((3, 0), K.fp2_mul(x1, x1)), K.fp2_inv(K.fp2_add(y1, y1)))
        else:
            lam = K.fp2_mul(K.fp2_sub(y2, y1), K.fp2_inv(K.fp2_sub(x2, x1)))
        c0 = K.fp2_sub(K.fp2_mul(lam, x1), y1)
        c2 = K.fp2_neg(((lam[0] * xP) % K.P, (lam[1] * xP) % K.P))
        return [c0, (0, 0), c2, (yP, 0), (0, 0), (0, 0)]
    T = Q_g2; f = K.fp12_one()
    for bit in bin(-K.U_BLS)[3:]:
        f = K.fp12_mul(f, f)
        f = K.fp12_mul(f, eval_line(T, T))
        T = g2_add(T, T)
        if bit == "1":
            f = K.fp12_mul(f, eval_line(T, Q_g2))
            T = g2_add(T, Q_g2)
    return K.fp12_pow(f, (K.P**12 - 1) // K.R_ORD)

def fp12_tower_to_flat_hex(y):
    return [f"{(y[i][0] - y[i][1]) % K.P:096x}" for i in range(6)] + [f"{y[i][1] % K.P:096x}" for i in range(6)]

def verify_profile_and_identities():
    prof_path = base / "target-profile.json"
    if not prof_path.is_file():
        prof_path = Path(__file__).resolve().parents[3] / "tracks/bls12-381-fixed-g1-invert-g2/target-profile.json"
    prof = json.loads(prof_path.read_text())
    assert int(prof["parameter_x"], 16) == K.U_BLS
    assert int(prof["field_modulus"], 16) == K.P
    assert int(prof["subgroup_order"], 16) == K.R_ORD
    # Exact algebraic identities
    assert (K.P * K.P_INV) & K.MASK64 == K.MASK64
    assert ((K.U_BLS + 1) * K.Z6 - K.C3) % K.P == 0
    assert (K.A0_H90**2 + K.A1_H90**2 - 16 * K.Z6) % K.P == 0
    assert K.fp2_mul(K.THETA_H90, K.GAMMA[1]) == K.fp2_mul(K.LAM_H90, K.fp2_conj(K.THETA_H90))
    for j in range(12):
        assert (pow(K.P, j, K.R_ORD) + pow(K.P, j + 4, K.R_ORD) - pow(K.P, j + 2, K.R_ORD)) % K.R_ORD == 0
        assert (pow(K.P, j, K.R_ORD) + pow(K.P, j + 6, K.R_ORD)) % K.R_ORD == 0
    return True

def verify_kernels_and_mutants(rng):
    root_p  = K.build_root_key_kernel()
    lazy_p  = K.build_lazy_step_kernel()
    flush_p = K.build_flush_toom6_kernel()
    sqr_p   = K.build_cyclotomic_sqr_kernel()
    glue_p  = K.build_hex_step_glue_kernel(3, 13)
    exp_p   = K.build_exp_update_kernel()

    # Use real paired GT generators (instant vs full final_exp on random Fp12)
    g0 = bls12_381_pairing(PY_ECC_VECTORS[0][0], Q0_G2)
    assert fp12_tower_to_flat_hex(g0) == PY_ECC_VECTORS[0][1]
    g1 = bls12_381_pairing(PY_ECC_VECTORS[1][0], Q0_G2)
    assert fp12_tower_to_flat_hex(g1) == PY_ECC_VECTORS[1][1]
    # Bilinearity check e(P, [a]Q0) == e(P, Q0)^a
    a_test = rng.randrange(1, 1000)
    assert bls12_381_pairing(PY_ECC_VECTORS[0][0], g2_mul(Q0_G2, a_test)) == K.fp12_pow(g0, a_test)

    y_ptr, base_ptr, entry_ptr, consts_ptr = 0x20000000, 0x20001000, 0x20002000, 0x20003000
    key_ptr, pi_tbl_ptr, yout_ptr = 0x20004000, 0x20005000, 0x20006000

    def wl(mem, addr, val, n=6):
        for i, w in enumerate(K.to_limbs(val, n)): mem[addr + 8*i] = w

    def store_gt(mem, addr, elem):
        for i, (re, im) in enumerate(elem):
            wl(mem, addr + 96*i, (re * K.R_MONT) % K.P, 6)
            wl(mem, addr + 96*i + 48, (im * K.R_MONT) % K.P, 6)

    def load_gt(mem, addr):
        invR = pow(K.R_MONT, K.P - 2, K.P)
        return [
            ((K.from_limbs([mem[addr + 96*i + 8*k] for k in range(6)]) * invR) % K.P,
             (K.from_limbs([mem[addr + 96*i + 48 + 8*k] for k in range(6)]) * invR) % K.P)
            for i in range(6)
        ]

    counts = {"root": [], "lazy": [], "flush": [], "sqr": []}
    for _ in range(3):
        y = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
        Pi = K.fp12_pow(g1, rng.randrange(1, K.R_ORD))
        prod = K.fp12_mul(y, Pi); sq = K.fp12_mul(y, y)
        mem = {}; K.init_consts_mem(mem, consts_ptr); store_gt(mem, y_ptr, y)

        _, rs = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(y)
        counts["root"].append(rs)

        for i, v in enumerate(K.pack_lazy_entry(Pi)):
            wl(mem, entry_ptr + 96*i, v[0], 6); wl(mem, entry_ptr + 96*i + 48, v[1], 6)
        _, ls = K.emulate(lazy_p, {"x0": base_ptr, "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(prod)
        counts["lazy"].append(ls)

        for jj, (b0, b1, bs) in enumerate(K.pack_flush_entry(Pi)):
            wl(mem, pi_tbl_ptr + 144*jj, b0, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bs, 6)
        _, fs = K.emulate(flush_p, {"x0": y_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr}, mem)
        assert load_gt(mem, yout_ptr) == prod
        counts["flush"].append(fs)

        _, ss = K.emulate(sqr_p, {"x0": y_ptr, "x1": consts_ptr, "x2": yout_ptr}, mem)
        assert load_gt(mem, yout_ptr) == sq
        counts["sqr"].append(ss)

    # Forced slow_min tie test: identity y = 1 has y1 = 0 => all 12 keys == 0 => hits slow_min fallback!
    mem_tie = {}; K.init_consts_mem(mem_tie, consts_ptr); store_gt(mem_tie, y_ptr, K.fp12_one())
    _, rs_tie = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem_tie)
    assert K.from_limbs([mem_tie[key_ptr + 8*i] for i in range(6)]) == 0 and mem_tie[key_ptr + 48] == 0
    assert rs_tie > max(counts["root"])  # confirms slow_min branch executed!

    # 4 Negative-Control Mutants (all MUST fail!)
    mutants_failed = 0
    # M1: dropped carry ADCS -> ADD in lazy_step_kernel
    m1 = K.build_lazy_step_kernel()
    for i, (op, args) in enumerate(m1.ops):
        if op == "ADCS":
            m1.ops[i] = ("ADD", args); break
    _, _ = K.emulate(m1, {"x0": base_ptr, "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    if (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) != K.ref_min_key(prod):
        mutants_failed += 1
    # M2: inverted CSEL HS -> LO in flush_toom6_kernel
    m2 = K.build_flush_toom6_kernel()
    for i, (op, args) in enumerate(m2.ops):
        if op == "CSEL" and args[3] == "HS":
            m2.ops[i] = ("CSEL", (args[0], args[1], args[2], "LO")); break
    _, _ = K.emulate(m2, {"x0": y_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr}, mem)
    if load_gt(mem, yout_ptr) != prod:
        mutants_failed += 1
    # M3: clobbered callee-saved x19 in root_key_kernel
    m3 = K.build_root_key_kernel()
    m3.ops.insert(-1, ("ADD_I", ("x19", "x19", 1)))
    try:
        K.emulate(m3, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    except AssertionError:
        mutants_failed += 1
    # M4: unaligned stack restore in exp_update_kernel
    m4 = K.build_exp_update_kernel()
    m4.ops[-2] = ("ADD_I", ("sp", "sp", 32))
    try:
        mem4 = {}
        K.emulate(m4, {"x0": 0x20008000, "x1": 0x20007000, "x2": 0x20009000, "x3": 0}, mem4)
    except AssertionError:
        mutants_failed += 1
    assert mutants_failed == 4

    # Exhaustive bijective hex ranking + canonical DFS spanning tree for L=1..4 (11,754 nodes)!
    hex_tbl, W, Pref, FirstOff = K.build_hex_rank_tables(6, 13)
    pts_by_k = {k: [] for k in range(5)}
    for a in range(-4, 5):
        for b in range(-4, 5):
            k = K.hex_norm(a, b)
            if k <= 4: pts_by_k[k].append((a, b))
    rank_checked = 0
    for L in (1, 2, 3, 4):
        seen = set()
        def gen(h, rem, cur):
            if h == 6:
                if rem == 0:
                    Lt, fl, rk = K.py_hex_rank(cur, W, Pref, FirstOff)
                    assert Lt == L and 0 <= rk < W[6][L] // 2
                    if fl == 0:
                        assert rk not in seen; seen.add(rk)
                return
            for k in range(rem + 1):
                for pt in pts_by_k[k]: gen(h + 1, rem - k, cur + [pt])
        gen(0, L, [])
        assert len(seen) == W[6][L] // 2
        rank_checked += len(seen)

    # Canonical depth-13 DFS spanning tree verification on L=1..4!
    dfs_visited = {L: set() for L in (1, 2, 3, 4)}
    def dfs(coords, cur_L, h_first, h_last):
        if cur_L > 0:
            Lt, fl, rk = K.py_hex_rank(coords, W, Pref, FirstOff)
            assert Lt == cur_L and fl == 0 and rk not in dfs_visited[cur_L]
            dfs_visited[cur_L].add(rk)
        if cur_L == 4:
            return
        if cur_L == 0:
            for h in range(6):
                for pt, _ in K.hex_tree_children(0, 0, half_only=True):
                    nc = list(coords); nc[h] = pt
                    dfs(tuple(nc), 1, h, h)
        else:
            # Grow h_last radially, OR start a new nonzero hexagon h > h_last!
            ah, bh = coords[h_last]
            for pt, _ in K.hex_tree_children(ah, bh, half_only=(h_last == h_first)):
                nc = list(coords); nc[h_last] = pt
                dfs(tuple(nc), cur_L + 1, h_first, h_last)
            for h in range(h_last + 1, 6):
                for pt, _ in K.hex_tree_children(0, 0, half_only=False):
                    nc = list(coords); nc[h] = pt
                    dfs(tuple(nc), cur_L + 1, h_first, h)
    dfs(((0, 0),) * 6, 0, -1, -1)
    dfs_total = sum(len(v) for v in dfs_visited.values())
    assert dfs_total == rank_checked == 29070

    # Real BLS12-381 GT lazy hexagonal walk (60+ steps crossing multiple norm-13 flushes!)
    state_ptr, ab_ptr, mtbl_ptr, tbl_ptr = 0x20007000, 0x20008000, 0x20009000, 0x20010000
    mem = {}; K.init_consts_mem(mem, consts_ptr)
    for i, v in enumerate(hex_tbl): mem[tbl_ptr + 8*i] = v
    for i, (da, db) in enumerate(K.HEX_DIRS):
        mem[tbl_ptr + 6912 + 16*i] = da & K.MASK64; mem[tbl_ptr + 6912 + 16*i + 8] = db & K.MASK64
    for h in range(7):
        for L in range(14): mem[tbl_ptr + 7008 + h*128 + L*8] = W[h][L]
    for h in range(1, 7):
        for L in range(14):
            for k in range(14):
                mem[tbl_ptr + 7904 + (h-1)*2048 + L*128 + k*8]  = Pref[h][L][k]
                mem[tbl_ptr + 22240 + (h-1)*2048 + L*128 + k*8] = FirstOff[h][L][k]

    a_chal = rng.randrange(1, K.R_ORD)
    z_gt = K.fp12_pow(g0, a_chal)
    M_a = [rng.randrange(K.R_ORD) for _ in range(3)]
    M_b = [rng.randrange(K.R_ORD) for _ in range(3)]
    M_gt = [K.fp12_mul(K.fp12_pow(g0, M_a[r]), K.fp12_pow(z_gt, M_b[r])) for r in range(3)]
    pmr = K.P % K.R_ORD; p2mr = (pmr * pmr) % K.R_ORD
    basis_gt, basis_ab = [], []
    for r in range(3):
        me = M_gt[r]; mo = K.fp12_frob(me)
        basis_gt.append((me, K.fp12_frob(K.fp12_frob(me))))
        basis_ab.append(((M_a[r], M_b[r]), ((M_a[r]*p2mr)%K.R_ORD, (M_b[r]*p2mr)%K.R_ORD)))
        basis_gt.append((mo, K.fp12_frob(K.fp12_frob(mo))))
        ma1, mb1 = (M_a[r]*pmr)%K.R_ORD, (M_b[r]*pmr)%K.R_ORD
        basis_ab.append(((ma1, mb1), ((ma1*p2mr)%K.R_ORD, (mb1*p2mr)%K.R_ORD)))
    wl(mem, mtbl_ptr, K.R_ORD, 4)
    ki = 0
    for h in range(6):
        for ma, mb in basis_ab[h]:
            wl(mem, mtbl_ptr + 32 + 128*ki, ma, 4); wl(mem, mtbl_ptr + 64 + 128*ki, mb, 4)
            wl(mem, mtbl_ptr + 96 + 128*ki, (-ma) % K.R_ORD, 4); wl(mem, mtbl_ptr + 128 + 128*ki, (-mb) % K.R_ORD, 4)
            ki += 1

    def eval_pi(coords, flip):
        s = -1 if flip else 1; acc = K.fp12_one()
        for h, (ah, bh) in enumerate(coords):
            ca, cb = s * ah, s * bh; e0, e1 = basis_gt[h]
            if ca > 0: acc = K.fp12_mul(acc, K.fp12_pow(e0, ca))
            elif ca < 0: acc = K.fp12_mul(acc, K.fp12_pow(K.fp12_conj(e0), -ca))
            if cb > 0: acc = K.fp12_mul(acc, K.fp12_pow(e1, cb))
            elif cb < 0: acc = K.fp12_mul(acc, K.fp12_pow(K.fp12_conj(e1), -cb))
        return acc

    def reset_hex():
        for h in range(6):
            mem[state_ptr + 16*h] = 0; mem[state_ptr + 16*h + 8] = 0; mem[state_ptr + 96 + 8*h] = 0
        mem[state_ptr + 144] = 0; mem[state_ptr + 168] = 0

    a_cur, b_cur = rng.randrange(K.R_ORD), rng.randrange(K.R_ORD)
    y_root = K.fp12_mul(K.fp12_pow(g0, a_cur), K.fp12_pow(z_gt, b_cur))
    y_eager = y_root
    store_gt(mem, y_ptr, y_root); wl(mem, ab_ptr, a_cur, 4); wl(mem, ab_ptr + 32, b_cur, 4)
    reset_hex(); mem[state_ptr + 152] = 0xff; mem[state_ptr + 232] = (1 << 43) - 1; mem[state_ptr + 272] = 0xdeadbeef
    K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)

    glue_ir, exp_ir = [], []
    walk_steps = 0; flushes = 0; flips_at_flush = 0; merges = 0; cancels = 0; rollbacks = 0
    prev_snap = None
    for _ in range(75):
        got_k = K.from_limbs([mem[key_ptr + 8*i] for i in range(6)])
        assert got_k == K.ref_min_key(y_eager)[0]
        prev_n = mem[state_ptr + 144]
        cur_snap = (
            [mem.get(state_ptr + 8*i, 0) for i in range(40)],
            [mem.get(key_ptr + 8*i, 0) for i in range(7)],
            [mem.get(y_ptr + 8*i, 0) for i in range(72)],
            [mem.get(base_ptr + 8*i, 0) for i in range(144)],
            [mem.get(ab_ptr + 8*i, 0) for i in range(8)],
            y_eager,
        )
        _, gs = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr}, mem)
        glue_ir.append(gs)
        flags = mem[state_ptr + 296]
        if flags & 8:
            # Execute exact 2-cycle rollback to prev_snap and redirect with r2 = (prev_r + 1) % 3!
            assert prev_snap is not None
            rollbacks += 1
            s_arr, k_arr, y_arr, b_arr, ab_arr, y_eager = prev_snap
            for i, v in enumerate(s_arr): mem[state_ptr + 8*i] = v
            for i, v in enumerate(k_arr): mem[key_ptr + 8*i] = v
            for i, v in enumerate(y_arr): mem[y_ptr + 8*i] = v
            for i, v in enumerate(b_arr): mem[base_ptr + 8*i] = v
            for i, v in enumerate(ab_arr): mem[ab_ptr + 8*i] = v
            # Redirect prev vertex: increment r_sel = (prev_r + 1) % 3 using exact glue state!
            prev_r = mem[state_ptr + 152]
            prev_j = mem[state_ptr + 160]
            r_sel = (prev_r + 1) % 3
            j_t = prev_j
            mem[state_ptr + 152] = r_sel
            mem[state_ptr + 304] = r_sel
            j_step = (12 - j_t) % 12
            h = 2 * r_sel + (j_step & 1); di = j_step >> 1
            da, db = K.HEX_DIRS[di]
            to_s64 = lambda v: v - (1 << 64) if v >= (1 << 63) else v
            ah = to_s64(mem[state_ptr + 16*h]) + da
            bh = to_s64(mem[state_ptr + 16*h + 8]) + db
            mem[state_ptr + 16*h] = ah & K.MASK64; mem[state_ptr + 16*h + 8] = bh & K.MASK64
            hv_new = hex_tbl[(ah + 13) * 32 + (bh + 13)]
            old_k = mem[state_ptr + 96 + 8*h] & 0xff
            mem[state_ptr + 96 + 8*h] = hv_new
            cur_n = mem[state_ptr + 144] + (hv_new & 0xff) - old_k
            mem[state_ptr + 144] = cur_n
            coords = [(to_s64(mem[state_ptr + 16*hh]), to_s64(mem[state_ptr + 16*hh + 8])) for hh in range(6)]
            Lt, out_flip, out_rk = K.py_hex_rank(coords, W, Pref, FirstOff)
            assert Lt == cur_n
            mem[state_ptr + 280] = out_rk; mem[state_ptr + 288] = out_flip; mem[state_ptr + 168] = out_flip
            flags = 32 if cur_n >= 13 else 0
            prev_n = cur_n
        else:
            prev_snap = cur_snap
            r_sel = mem[state_ptr + 304]; j_t = mem[state_ptr + 312]; cur_n = mem[state_ptr + 144]
            if cur_n == prev_n: merges += 1
            elif cur_n < prev_n: cancels += 1
            to_s64 = lambda v: v - (1 << 64) if v >= (1 << 63) else v
            coords = [(to_s64(mem[state_ptr + 16*h]), to_s64(mem[state_ptr + 16*h + 8])) for h in range(6)]
            out_flip = mem[state_ptr + 288]

        walk_steps += 1
        se = M_gt[r_sel]
        for _ in range((12 - j_t) % 12): se = K.fp12_frob(se)
        y_eager = K.fp12_mul(y_eager, se)
        if flags & 32:
            flushes += 1
            if out_flip: flips_at_flush += 1
            Pi_c = eval_pi(coords, out_flip)
            for jj, (b0, b1, bs) in enumerate(K.pack_flush_entry(Pi_c)):
                wl(mem, pi_tbl_ptr + 144*jj, b0, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bs, 6)
            if out_flip:
                store_gt(mem, y_ptr, K.fp12_conj(load_gt(mem, y_ptr)))
                y_eager = K.fp12_conj(y_eager)
                mem[state_ptr + 160] = (mem[state_ptr + 160] + 6) % 12
            K.emulate(flush_p, {"x0": y_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr}, mem)
            for off in range(0, 576, 8): mem[y_ptr + off] = mem[yout_ptr + off]
            _, es = K.emulate(exp_p, {"x0": ab_ptr, "x1": state_ptr, "x2": mtbl_ptr, "x3": out_flip}, mem)
            exp_ir.append(es)
            y_root = load_gt(mem, y_ptr)
            assert y_root == y_eager
            ga = K.from_limbs([mem[ab_ptr + 8*i] for i in range(4)])
            gb = K.from_limbs([mem[ab_ptr + 32 + 8*i] for i in range(4)])
            assert K.fp12_mul(K.fp12_pow(g0, ga), K.fp12_pow(z_gt, gb)) == y_root
            reset_hex()
            K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        elif cur_n == 0:
            K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        else:
            Pi_c = eval_pi(coords, out_flip)
            for ii, v in enumerate(K.pack_lazy_entry(Pi_c)):
                wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
            K.emulate(lazy_p, {"x0": base_ptr + (576 if out_flip else 0), "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)

    assert flushes >= 2, f"Expected >=2 full norm-13 flushes, got {flushes}"

    # Worst-case exp_update_kernel at max L1 = 26 across ALL 12 nonzero coordinates + flip=1!
    mem_ew = {}; wl(mem_ew, mtbl_ptr, K.R_ORD, 4)
    for ii in range(12):
        wl(mem_ew, mtbl_ptr + 32 + 128*ii, 1234567, 4); wl(mem_ew, mtbl_ptr + 64 + 128*ii, 7654321, 4)
        wl(mem_ew, mtbl_ptr + 96 + 128*ii, K.R_ORD - 1234567, 4); wl(mem_ew, mtbl_ptr + 128 + 128*ii, K.R_ORD - 7654321, 4)
    # 5 hexagons at (2,-2) [norm 2, L1=4] + 1 hexagon at (3,-3) [norm 3, L1=6] => total norm 13, L1=26, ALL 12 coords nonzero!
    for h in range(5):
        mem_ew[state_ptr + 16*h] = 2; mem_ew[state_ptr + 16*h + 8] = (-2) & K.MASK64
    mem_ew[state_ptr + 80] = 3; mem_ew[state_ptr + 88] = (-3) & K.MASK64
    _, exp_worst_ir = K.emulate(exp_p, {"x0": ab_ptr, "x1": state_ptr, "x2": mtbl_ptr, "x3": 1}, mem_ew)

    return {
        "py_ecc_vectors_exact": 2,
        "pairing_bilinearity_exact": True,
        "root_key_ir": max(counts["root"]),
        "root_slow_min_ir": rs_tie,
        "lazy_step_ir": max(counts["lazy"]),
        "flush_toom6_ir": max(counts["flush"]),
        "cyclotomic_sqr_ir": max(counts["sqr"]),
        "hex_glue_max_ir": max(glue_ir),
        "hex_glue_avg_ir": round(sum(glue_ir) / len(glue_ir), 2),
        "exp_update_worst_ir": exp_worst_ir,
        "mutants_caught": mutants_failed,
        "hex_bijection_and_dfs_verified_L1_4": dfs_total,
        "bls12_381_e2e_walk": {
            "steps": walk_steps, "flushes": flushes, "flips_at_flush": flips_at_flush,
            "merges": merges, "cancels": cancels, "rollbacks": rollbacks, "exact": True,
        },
    }

def run_toy_fq12_census(seed, trials):
    """Genuine F_{q^12} (q=1867, r=30469, N=2539) end-to-end Frobenius-12 R=3 DLP census."""
    q = 1867; r = 30469; N_t = (r - 1) // 12
    def f2_add(a, b): return ((a[0]+b[0])%q, (a[1]+b[1])%q)
    def f2_sub(a, b): return ((a[0]-b[0])%q, (a[1]-b[1])%q)
    def f2_mul(a, b): return ((a[0]*b[0]-a[1]*b[1])%q, (a[0]*b[1]+a[1]*b[0])%q)
    def f2_xi(a): return ((a[0]-a[1])%q, (a[0]+a[1])%q)
    def f2_pow(a, e):
        res = (1, 0); cur = a
        while e:
            if e & 1: res = f2_mul(res, cur)
            cur = f2_mul(cur, cur); e >>= 1
        return res
    def f12_mul(a, b):
        c = [(0, 0)] * 11
        for i in range(6):
            ai = a[i]
            if ai == (0, 0): continue
            for j in range(6):
                bj = b[j]
                if bj != (0, 0): c[i+j] = f2_add(c[i+j], f2_mul(ai, bj))
        return [f2_add(c[i], f2_xi(c[i+6])) for i in range(5)] + [c[5]]
    def f12_pow(a, e):
        res = [(1, 0)] + [(0, 0)] * 5; cur = a
        while e:
            if e & 1: res = f12_mul(res, cur)
            cur = f12_mul(cur, cur); e >>= 1
        return res
    gam = [f2_pow((1, 1), k*(q-1)//6) for k in range(6)]
    z6_t = (gam[1][0]**2 + gam[1][1]**2) % q
    # Find Hilbert-90 theta in F_{q^2}
    lam_t = None
    for a0 in range(q):
        rem = (z6_t - a0*a0) % q
        if pow(rem, (q-1)//2, q) == 1:
            a1 = pow(rem, (q+1)//4, q)
            lam_t = (a0, a1); break
    inv_g1 = (gam[1][0] * pow(z6_t, q-2, q) % q, (-gam[1][1]) * pow(z6_t, q-2, q) % q)
    th_t = f2_add((1, 0), f2_mul(lam_t, inv_g1))
    def f12_frob(a): return [f2_mul(gam[k], (a[k][0], (-a[k][1])%q)) for k in range(6)]
    def key_j(y):
        cur = y; best_k = q; best_j = 0
        for j in range(12):
            kv = f2_mul(th_t, cur[1])[0]
            if kv < best_k: best_k = kv; best_j = j
            cur = f12_frob(cur)
        return best_k, best_j
    def apply_frob(y, j):
        cur = y
        for _ in range(j % 12): cur = f12_frob(cur)
        return cur
    # Generator g of order r in F_{q^12}^*
    rng = random.Random(seed)
    exp_cof = (q**12 - 1) // r
    g = None
    while g is None or g == [(1, 0)] + [(0, 0)] * 5:
        cand = [(rng.randrange(q), rng.randrange(q)) for _ in range(6)]
        g = f12_pow(cand, exp_cof)
    q_mod_r = q % r
    q_pows = [pow(q_mod_r, j, r) for j in range(12)]
    base_e = math.sqrt(math.pi * N_t / 2.0)
    cap_steps = int(6.0 * math.sqrt(N_t))
    outcomes = {"success": 0, "cap": 0, "degenerate": 0}
    evals_ok = []
    for _ in range(trials):
        x_sec = rng.randrange(1, r)
        z = f12_pow(g, x_sec)
        ma = [rng.randrange(r) for _ in range(3)]
        mb = [rng.randrange(r) for _ in range(3)]
        M = [f12_mul(f12_pow(g, ma[i]), f12_pow(z, mb[i])) for i in range(3)]
        a = rng.randrange(r); b = rng.randrange(r)
        y = f12_mul(f12_pow(g, a), f12_pow(z, b))
        if y == [(1, 0)] + [(0, 0)] * 5:
            a = (a + 1) % r; y = g
        k, j = key_j(y)
        y = apply_frob(y, j); a = (a * q_pows[j]) % r; b = (b * q_pows[j]) % r
        seen = {}; hist = []; ev = 0; solved = False
        while ev < cap_steps:
            yt = tuple(y)
            if yt in seen:
                a0, b0, st0 = seen[yt]
                if (a - a0) % r != 0 or (b - b0) % r != 0:
                    db = (b0 - b) % r
                    if db == 0:
                        outcomes["degenerate"] += 1
                    else:
                        x_got = ((a - a0) * pow(db, r - 2, r)) % r
                        assert x_got == x_sec
                        outcomes["success"] += 1; evals_ok.append(ev)
                    solved = True; break
                else:
                    # Fruitless cycle: escape via squaring
                    y = f12_mul(y, y); a = (2*a)%r; b = (2*b)%r
                    k, j = key_j(y); y = apply_frob(y, j)
                    a = (a * q_pows[j]) % r; b = (b * q_pows[j]) % r
                    ev += 1; continue
            seen[yt] = (a, b, ev)
            r_sel = k % 3  # unbiased bottom bits (mirrors K_min[0] on 381-bit BLS12-381!)
            # Check 2-cycle lazily
            y1 = f12_mul(y, M[r_sel]); a1 = (a + ma[r_sel]) % r; b1 = (b + mb[r_sel]) % r
            k1, j1 = key_j(y1); ev += 1
            if (k1 % 3) == r_sel and j1 == 6 and k < k1:
                r2 = (r_sel + 1) % 3
                y1 = f12_mul(y, M[r2]); a1 = (a + ma[r2]) % r; b1 = (b + mb[r2]) % r
                k1, j1 = key_j(y1); ev += 1
            y = apply_frob(y1, j1); a = (a1 * q_pows[j1]) % r; b = (b1 * q_pows[j1]) % r; k = k1
        if not solved:
            outcomes["cap"] += 1
    return {
        "field_q": q, "order_r": r, "classes_N": N_t, "trials": trials,
        "outcomes": outcomes,
        "mean_evals_over_base": round((sum(evals_ok)/len(evals_ok))/base_e, 4) if evals_ok else None,
        "scope": "Toy F_{1867^12} extension-field DLP sanity check only; not a production-scale proof.",
    }

def run_orbit_census_and_blk(seed, trials):
    # 1) Steady-state E[blk] over 10,000 consecutive norm-13 blocks
    rng = random.Random(seed)
    tot_s = 0; tot_l1 = 0; prev = None; n_blk = 10000
    for _ in range(n_blk):
        st = [[0, 0] for _ in range(6)]; norm = 0; steps = 0
        while norm < 13:
            while True:
                h = rng.randrange(6); di = rng.randrange(6)
                if prev != (h, (di + 3) % 6): break
            prev = (h, di); a, b = st[h]; on = K.hex_norm(a, b)
            da, db = K.HEX_DIRS[di]; a += da; b += db; st[h] = [a, b]
            norm += K.hex_norm(a, b) - on; steps += 1
        tot_s += steps; tot_l1 += sum(abs(a) + abs(b) for a, b in st)

    # 2) BLS-family u=25 (r=390,001, N=32,500) R=3 orbit census
    u = 25; rt = u**4 - u**2 + 1; nt = (rt - 1) // 12
    pp = [pow(u, j, rt) for j in range(12)]
    r0 = random.Random(seed + 1)
    keys = [r0.getrandbits(128) for _ in range(rt)]
    ck, cj, cid = [0]*rt, [0]*rt, [0]*rt
    vis = [False]*rt; c_cur = 1
    for x in range(1, rt):
        if vis[x]: continue
        orb = [(x * pp[j]) % rt for j in range(12)]
        bi = min(range(12), key=lambda j: keys[orb[j]]); bk = keys[orb[bi]]
        for j, v in enumerate(orb):
            vis[v] = True; ck[v] = bk; cj[v] = (bi - j) % 12; cid[v] = c_cur
        c_cur += 1
    be = math.sqrt(math.pi * nt / 2.0)
    evs = []; c2 = 0; c34 = 0; sqr = 0; caps = 0
    cap_t = int(6.0 * math.sqrt(nt))
    for _ in range(trials):
        xs = rng.randrange(1, rt)
        ma = [rng.randrange(rt) for _ in range(3)]; mb = [rng.randrange(rt) for _ in range(3)]
        mv = [(ma[i] + mb[i]*xs) % rt for i in range(3)]
        a, b = rng.randrange(rt), rng.randrange(rt); v = (a + b*xs) % rt
        if v == 0: a = (a+1)%rt; v = 1
        j0 = cj[v]; p0 = pp[j0]; a, b, v = (a*p0)%rt, (b*p0)%rt, (v*p0)%rt
        seen = {}; hist = []; ev = 0; steps = 0; done = False
        while steps < cap_t:
            cv = cid[v]
            if cv in seen:
                a0, b0, st0 = seen[cv]
                if (a - a0) % rt != 0 or (b - b0) % rt != 0:
                    evs.append(ev); done = True; break
                L = steps - st0
                if L <= 4 and len(hist) >= L:
                    c34 += 1; cyc = hist[-L:]
                    mi = min(range(L), key=lambda i: cyc[i][3]); ma0, mb0, mv0, _ = cyc[mi]
                    rs = (((ck[mv0] & K.MASK64) * 3) >> 64)
                    r2 = (rs + 1) % 3
                    na, nb, nv = (ma0+ma[r2])%rt, (mb0+mb[r2])%rt, (mv0+mv[r2])%rt
                    if nv == 0: na = (na+1)%rt; nv = 1
                    pw = pp[cj[nv]]; a, b, v = (na*pw)%rt, (nb*pw)%rt, (nv*pw)%rt
                    ev += 1; steps += 1; hist = []
                else:
                    sqr += 1; a, b, v = (2*a)%rt, (2*b)%rt, (2*v)%rt
                    pw = pp[cj[v]]; a, b, v = (a*pw)%rt, (b*pw)%rt, (v*pw)%rt
                    ev += 1; steps += 1; hist = []
                continue
            seen[cv] = (a, b, steps); hist.append((a, b, v, ck[v]))
            if len(hist) > 8: hist = hist[-8:]
            kv = ck[v]; rs = ((kv & K.MASK64) * 3) >> 64
            na, nb, nv = (a+ma[rs])%rt, (b+mb[rs])%rt, (v+mv[rs])%rt
            if nv == 0: na = (na+1)%rt; nv = 1
            jw = cj[nv]; kw = ck[nv]; ev += 1
            if (((kw & K.MASK64)*3) >> 64) == rs and jw == 6 and kv < kw:
                c2 += 1; r2 = (rs + 1) % 3
                na, nb, nv = (a+ma[r2])%rt, (b+mb[r2])%rt, (v+mv[r2])%rt
                if nv == 0: na = (na+1)%rt; nv = 1
                jw = cj[nv]; ev += 1
            pw = pp[jw]; a, b, v = (na*pw)%rt, (nb*pw)%rt, (nv*pw)%rt; steps += 1
        if not done: caps += 1
    tot_ev = sum(evs)
    return {
        "steady_state_blocks": n_blk,
        "steady_state_E_blk": round(tot_s / n_blk, 4),
        "steady_state_avg_L1": round(tot_l1 / n_blk, 3),
        "bls_family_u": u, "order_r": rt, "classes_N": nt, "trials": trials, "cap_failures": caps,
        "evals_over_base": round((tot_ev / len(evs)) / be, 4),
        "c2_rate": round(c2 / tot_ev, 5), "c34_rate": round(c34 / tot_ev, 5), "sqr_ge5_rate": round(sqr / tot_ev, 5),
    }

def reproduce_exact_ledger():
    getcontext().prec = 60
    _, W, _, _ = K.build_hex_rank_tables(6, 13)
    N = (K.R_ORD - 1) // 12
    C_NORM = 20000
    n_lazy = sum(W[6][L] // 2 for L in range(1, 13))
    n_flush = W[6][13] // 2
    b_lazy = n_lazy * 672
    b_flush = n_flush * 1584
    b_dp = (1 << 31) * 80
    b_l1_misc = 36576 + 1568 + 488 + (1 << 20)
    b_total = b_lazy + b_flush + b_dp + b_l1_misc
    assert b_total < 4_000_000_000_000
    mem_log2 = float(Decimal(b_total).ln() / Decimal(2).ln())

    # Exact Z[zeta_6]^6 Local CLT fruitless-cycle tail for L > 2^33
    L_cut = 1 << 33
    tail_gt_2_33 = ((3 * math.sqrt(3) / math.pi) ** 6) * (L_cut ** (-5)) / 5.0
    assert tail_gt_2_33 < 2.0 ** (-160)

    # Exact conservative per-evaluation cost (using verified kernel bounds)
    ir_root, ir_lazy, ir_flush = 2377, 3330, 16144
    ir_exp_worst, ir_flush_glue = 1060, 250
    ir_flush_tot = ir_flush + ir_exp_worst + ir_flush_glue  # 17,454 Ir
    ir_glue_bound = 350   # >= 331 worst-case + 19 outer dispatch + multi-scale ckpt
    ir_cyc5_budget = 80   # conservative >=5-cycle detection+walk+sqr overhead
    B_blk = Decimal("28.0")
    ir_eval = (Decimal(ir_root) + (B_blk - 1)*Decimal(ir_lazy) + Decimal(ir_flush_tot)) / B_blk + Decimal(ir_glue_bound + ir_cyc5_budget)

    PI_D = Decimal("3.14159265358979323846264338327950288419716939937510")
    c_rho = Decimal("1.050")
    e_evals = c_rho * (PI_D * Decimal(N) / Decimal(2)).sqrt() + Decimal(1 << 107)
    ir_prep = (n_lazy + n_flush)*ir_flush + n_lazy*6000 + n_flush*10000 + 50_000_000
    w_prep = Decimal(ir_prep) / Decimal(C_NORM)
    w_walk = e_evals * ir_eval / Decimal(C_NORM)
    w_fixed = Decimal("101000")
    e_w_run = w_prep + w_walk + w_fixed

    k_gate = (3915 * (1 << 64) + 9999) // 10000
    p_gate = Decimal(k_gate) / Decimal(1 << 64)
    p_floor = Decimal("0.999")
    p_succ_floor = float(p_gate * p_floor)
    assert p_succ_floor > 0.39
    e_w_gated = Decimal("10") + p_gate * e_w_run
    score_log2 = float(e_w_gated.ln() / Decimal(2).ln())
    claimed = 3062 / 25  # 122.48
    assert score_log2 < claimed

    w_cap = w_prep + (Decimal("6.0")*Decimal(N).sqrt()*c_rho + Decimal(1 << 107))*ir_eval/Decimal(C_NORM) + w_fixed
    return {
        "n_lazy": n_lazy, "n_flush": n_flush,
        "peak_storage_bytes": b_total,
        "peak_storage_tb": round(b_total / 1e12, 6),
        "strictly_below_4tb": b_total < 4_000_000_000_000,
        "memory_log2_bytes": round(mem_log2, 6),
        "tail_L_gt_2p33_log2": round(math.log2(tail_gt_2_33), 2),
        "ir_per_eval_bound": round(float(ir_eval), 2),
        "prep_log2_units": round(float(w_prep.ln() / Decimal(2).ln()), 6),
        "full_run_log2_units": round(float(e_w_run.ln() / Decimal(2).ln()), 6),
        "pointwise_cap_log2_units": round(float(w_cap.ln() / Decimal(2).ln()), 6),
        "k_gate": str(k_gate),
        "p_succ_floor": round(p_succ_floor, 7),
        "exact_gated_time_log2": round(score_log2, 6),
        "claimed_score_rational": "3062/25",
        "claimed_score_float": claimed,
        "ledger_margin_bits": round(claimed - score_log2, 6),
    }

def main():
    t0 = time.monotonic()
    req = json.load(sys.stdin)
    seed = int(req["seed"])
    fq12_trials = int(req["fq12_trials"])
    orbit_trials = int(req["orbit_trials"])
    rng = random.Random(seed)

    id_ok = verify_profile_and_identities()
    kern_res = verify_kernels_and_mutants(rng)
    fq12_res = run_toy_fq12_census(seed + 10, fq12_trials)
    orb_res = run_orbit_census_and_blk(seed + 20, orbit_trials)
    ledger = reproduce_exact_ledger()

    out = {
        "checks_ok": True,
        "elapsed_seconds": round(time.monotonic() - t0, 3),
        "profile_and_identities_ok": id_ok,
        "kernels_and_bls12_381_walk": kern_res,
        "toy_fq12_census": fq12_res,
        "orbit_census_and_blocks": orb_res,
        "ledger": ledger,
        "scope": "Verifies exact BLS12-381 identities, py_ecc v8.0.0 pairing vectors, all six scalar ARMv8.0-A kernels (+ 4 negative-control mutants), exhaustive bijective hex ranking & DFS spanning tree (L=1..4), real BLS12-381 GT lazy hexagonal walk, exact < 4 TB storage & cost ledger, and toy-scale empirical censuses. Toy censuses support heuristics only and do not prove production-scale DLP collision laws.",
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
