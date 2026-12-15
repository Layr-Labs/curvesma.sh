#!/usr/bin/env python3
"""Key-distribution evidence for the Cheon powers-of-tau package.

Our own code, Python stdlib only, deterministic seed.  Production
leaves are [e]P0 (baby) and [sigma]A_d (giant) with e, sigma uniform
in H = (F_r^*)^d, d = 2^20; since s^d in H, the giant marginal is
also [e']P0 with e' uniform in H.  This script samples that exact
marginal: k uniform mod m = (r-1)/d, e = a^k mod r with a = 7^d a
generator of H, point [e]P0 by fixed-base comb scalar multiplication,
and measures the low bits of the exact production canonical key
    key = min{xR, beta xR, beta^2 xR}   (R = 2^384, canonical reps),
including the GLV minimum (not measured in the generic package).
Statistics: chi-square of low 8/12/16 bits, worst per-bit bias over
the low 64 bits and over the shard bits 58..120 of the 121-bit table
index (including the top index bit 120, which selects the routing
half), chi-square of 16-bit windows starting at bits 58/74/90/105
(the last covering bits 105..120), maximum load over 2^16 shards,
truncated-key
(low 32/40 bit) collision pairs, and scaled linear probing with the
real keys (2^17 slots, index = low 17 bits) at loads 0.25 and 0.5
against theory.  Writes key_distribution_results.json next to this
script.  Runtime is a few minutes; it is evidence, not the scored
experiment (experiment.py does not run it).
"""
import json
import math
import os
import random
from collections import Counter

P_FIELD = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R_ORDER = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
G = (0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,
     0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1)
BETA = 0x5F19672FDF76CE51BA69C6076A0F77EADDB3A93BE6F89688DE17D813620A00022E01FFFFFFFEFFFE
D = 1 << 20
M = (R_ORDER - 1) // D
N_SAMPLES = 65536
SEED = 2026121511


def jac_double(X, Y, Z, p):
    yy = Y * Y % p
    S = 4 * X * yy % p
    Mv = 3 * X * X % p
    X2 = (Mv * Mv - 2 * S) % p
    Y2 = (Mv * (S - X2) - 8 * yy * yy) % p
    Z2 = 2 * Y * Z % p
    return X2, Y2, Z2


def jac_add_affine(X, Y, Z, ax, ay, p):
    if Z == 0:
        return ax, ay, 1
    zz = Z * Z % p
    U = ax * zz % p
    S = ay * Z * zz % p
    H = (U - X) % p
    rv = (S - Y) % p
    if H == 0:
        if rv == 0:
            return jac_double(X, Y, Z, p)
        return 0, 1, 0
    HH = H * H % p
    HHH = H * HH % p
    V = X * HH % p
    X2 = (rv * rv - HHH - 2 * V) % p
    Y2 = (rv * (V - X2) - Y * HHH) % p
    Z2 = Z * H % p
    return X2, Y2, Z2


def build_comb(p, G, nbytes=32):
    bases = []
    X, Y, Z = G[0], G[1], 1
    for _ in range(nbytes):
        bases.append((X, Y, Z))
        for _ in range(8):
            X, Y, Z = jac_double(X, Y, Z, p)
    pts, meta = [], []
    for i, (bx, by, bz) in enumerate(bases):
        zi = pow(bz, p - 2, p)
        zi2 = zi * zi % p
        ax, ay = bx * zi2 % p, by * zi2 * zi % p
        X, Y, Z = 0, 1, 0
        for j in range(256):
            pts.append((X, Y, Z))
            meta.append((i, j))
            X, Y, Z = jac_add_affine(X, Y, Z, ax, ay, p)
    zs = [pt[2] if pt[2] else 1 for pt in pts]
    pref, acc = [], 1
    for z in zs:
        acc = acc * z % p
        pref.append(acc)
    inv = pow(acc, p - 2, p)
    zinvs = [0] * len(zs)
    for i in range(len(zs) - 1, -1, -1):
        prev = pref[i - 1] if i else 1
        zinvs[i] = inv * prev % p
        inv = inv * zs[i] % p
    table = [[None] * 256 for _ in range(nbytes)]
    for (X, Y, Z), (i, j), zi in zip(pts, meta, zinvs):
        if j:
            zi2 = zi * zi % p
            table[i][j] = (X * zi2 % p, Y * zi2 * zi % p)
    return table


def comb_mul_x(k, p, table):
    X, Y, Z = 0, 1, 0
    i = 0
    while k:
        j = k & 255
        k >>= 8
        if j:
            ax, ay = table[i][j]
            X, Y, Z = jac_add_affine(X, Y, Z, ax, ay, p)
        i += 1
    assert Z != 0
    zi = pow(Z, p - 2, p)
    return X * zi * zi % p


def chi2_z(keys, bits):
    bins = Counter(k & ((1 << bits) - 1) for k in keys)
    exp = len(keys) / (1 << bits)
    chi2 = sum((bins.get(i, 0) - exp) ** 2 / exp for i in range(1 << bits))
    df = (1 << bits) - 1
    z = (chi2 - df) / math.sqrt(2 * df)
    # Wilson-Hilferty normal approximation to the upper tail
    wh = ((chi2 / df) ** (1 / 3) - (1 - 2 / (9 * df))) / math.sqrt(2 / (9 * df))
    pval = 0.5 * math.erfc(wh / math.sqrt(2))
    return {"bits": bits, "chi2": chi2, "df": df, "z": z, "p_wh": pval}


def window_chi2_z(keys, start, bits=16):
    bins = Counter((k >> start) & ((1 << bits) - 1) for k in keys)
    exp = len(keys) / (1 << bits)
    chi2 = sum((bins.get(i, 0) - exp) ** 2 / exp for i in range(1 << bits))
    df = (1 << bits) - 1
    z = (chi2 - df) / math.sqrt(2 * df)
    wh = ((chi2 / df) ** (1 / 3) - (1 - 2 / (9 * df))) / math.sqrt(2 / (9 * df))
    return {"start_bit": start, "bits": bits, "chi2": chi2, "df": df,
            "z": z, "p_wh": 0.5 * math.erfc(wh / math.sqrt(2))}


def per_bit_z(keys, bit):
    ones = sum((k >> bit) & 1 for k in keys)
    return {"bit": bit, "ones": ones,
            "z": (ones - len(keys) / 2) / math.sqrt(len(keys) / 4)}


def probing(keys, slots, count):
    table = bytearray(slots)
    total = 0
    worst = 0
    mask = slots - 1
    for key in keys[:count]:
        idx = key & mask
        probes = 1
        while table[idx]:
            idx = (idx + 1) & mask
            probes += 1
        table[idx] = 1
        total += probes
        worst = max(worst, probes)
    return {"slots": slots, "inserted": count, "load": count / slots,
            "mean_probes": total / count, "max_probes": worst}


def main():
    p, r = P_FIELD, R_ORDER
    assert (G[1] * G[1] - G[0] ** 3 - 4) % p == 0
    assert pow(BETA, 3, p) == 1 and BETA != 1
    a = pow(7, D, r)
    assert pow(a, M, r) == 1
    table = build_comb(p, G)
    assert comb_mul_x(1, p, table) == G[0]
    R = (1 << 384) % p
    beta2 = BETA * BETA % p
    rng = random.Random(SEED)
    keys = []
    xkeys = []
    for _ in range(N_SAMPLES):
        k = rng.randrange(M)
        e = pow(a, k, r)
        x = comb_mul_x(e, p, table)
        xR = x * R % p
        xkeys.append(xR)
        keys.append(min(xR, BETA * xR % p, beta2 * xR % p))
    out = {"n": N_SAMPLES, "seed": SEED,
           "sample": "e = a^k, k uniform mod m=(r-1)/2^20, a=7^(2^20); "
                     "key = min{xR,beta xR,beta^2 xR}, R=2^384",
           "glv_min_key": {}, "x_key_for_comparison": {}}
    for name, ks in (("glv_min_key", keys), ("x_key_for_comparison", xkeys)):
        entry = {"chi2": [chi2_z(ks, b) for b in (8, 12, 16)]}
        worst_bit, worst_z = None, 0.0
        for bit in range(64):
            ones = sum((k >> bit) & 1 for k in ks)
            z = (ones - len(ks) / 2) / math.sqrt(len(ks) / 4)
            if abs(z) > abs(worst_z):
                worst_bit, worst_z = bit, z
        entry["worst_low64_bit"] = {"bit": worst_bit, "z": worst_z}
        # Shard field of the production table index: bits 58..120
        # (top 63 of the 121-bit index); bit 120 selects the
        # level-2 routing half, so its marginal is measured directly.
        shard_bits = [per_bit_z(ks, b) for b in range(58, 121)]
        entry["shard_bits_58_120_worst"] = max(
            shard_bits, key=lambda d: abs(d["z"]))
        entry["top_index_bit_120"] = shard_bits[-1]
        entry["shard_bit_58"] = shard_bits[0]
        entry["index_window_chi2"] = [
            window_chi2_z(ks, start) for start in (58, 74, 90, 105)]
        shard = Counter(k & 0xFFFF for k in ks)
        entry["shard_2^16_max_load"] = max(shard.values())
        entry["shard_2^16_mean_load"] = len(ks) / 65536
        for bits in (32, 40):
            c = Counter(k & ((1 << bits) - 1) for k in ks)
            pairs = sum(v * (v - 1) // 2 for v in c.values())
            entry[f"truncated_{bits}bit_pairs"] = pairs
            entry[f"truncated_{bits}bit_expected"] = len(ks) * (len(ks) - 1) / 2 / (1 << bits)
        entry["probing"] = [probing(ks, 1 << 17, 32768),
                            probing(ks, 1 << 17, 65536)]
        out[name] = entry
    out["probing_theory"] = {"load_0.25_mean": 1.1666666666666667,
                             "load_0.5_mean": 1.5}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "key_distribution_results.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
