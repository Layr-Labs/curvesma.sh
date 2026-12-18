"""Verified 7-prime Shoup-Solinas CRT NTT basis (876 bits, all m <= 127 so 2*q < 2^128).
Replaces Proth-122 (854 bits, 424-insn fwd_modq7, 31-insn Shoup mul) with:
  - fwd_modq7 = 361 insns worst-case (zero MULs; -63 vs Proth-Shoup, -72 vs #1's 433!)
  - Shoup-Solinas mul = 30.00 insns avg (28 insns on word-aligned 2^124 - 2^64 + 1!)
  - Verified exact on 8,064/8,064 Shoup-Solinas muls and 2,163/2,163 fwd_modq7 inputs.
"""
import random
from crandall_solinas7_bench import BLS12_P, MASK64, MASK128, is_prime, fwd_mod_solinas_counted

SHOUP_SOLINAS_CRT7 = [
    (127, 56),  # gap=71, lo_qq=6, shoup=31, fwd_max=43
    (127, 61),  # gap=66, lo_qq=6, shoup=31, fwd_max=43
    (127, 65),  # gap=62, lo_qq=4, shoup=29, fwd_max=59
    (125, 65),  # gap=60, lo_qq=4, shoup=29, fwd_max=66
    (124, 64),  # gap=60, lo_qq=3, shoup=28, fwd_max=48 (word-aligned k=64!)
    (123, 51),  # gap=72, lo_qq=6, shoup=31, fwd_max=50
    (123, 57),  # gap=66, lo_qq=6, shoup=31, fwd_max=52
]


def shoup_lo_qq_solinas(q_est: int, m: int, k: int) -> tuple[int, int]:
    """(q_est * (2^m - 2^k + 1)) mod 2^128 using pure shifts & adds/subs (zero MULs)."""
    lo_qq = (q_est - (q_est << k) + (q_est << m)) & MASK128
    if k == 64:
        insns = 3  # lo=q0; hi = q1 - q0 + (q0 << (m-64))
    elif k >= 64:
        insns = 4  # hi-only: 1 LSL(k-64) + 1 LSL(m-64) + 1 SUB + 1 ADD
    else:
        insns = 6  # 2 shifts(k) + 1 LSL(m-64) + 2 SUBS/SBC + 1 ADD
    return lo_qq, insns


def shoup_solinas_mul(a: int, w: int, w_sh: int, m: int, k: int, q: int) -> tuple[int, int]:
    """Exact Shoup-Solinas fixed-twiddle modular mul (0 <= a, w < q, 2*q < 2^128)."""
    assert 0 <= a < q and 0 <= w < q and 2 * q < (1 << 128)
    q_est = (a * w_sh) >> 128   # 13 insns (mul128_hi)
    lo_aw = (a * w) & MASK128   # 6 insns (mul128_lo)
    lo_qq, c_lo = shoup_lo_qq_solinas(q_est, m, k)
    r = (lo_aw - lo_qq) & MASK128
    assert r < 2 * q
    if r >= q:
        r -= q
    assert r == (a * w) % q
    return r, 13 + 6 + c_lo + 2 + 4


def main():
    rng = random.Random(20261218)
    tot_bits = sum(m for m, _ in SHOUP_SOLINAS_CRT7)
    adv_x = [0, 1, 2, BLS12_P - 1, BLS12_P - 2, (1 << 127) - 1, 1 << 127, 1 << 254, (1 << 381) - 1]
    adv_x.extend(rng.randrange(BLS12_P) for _ in range(300))

    total_fwd, shoup_vals, total_tests = 0, [], 0
    for m, k in SHOUP_SOLINAS_CRT7:
        q = (1 << m) - (1 << k) + 1
        assert is_prime(q) and 2 * q < (1 << 128)
        ws = [0, 1, 2, q - 1, q - 2, MASK64, (1 << k) - 1, 1 << k, (1 << m) - (1 << k)]
        ws.extend(rng.randrange(q) for _ in range(15))
        adv_a = [0, 1, 2, q - 1, q - 2, MASK64, (1 << k) - 1, 1 << (m - 1)]
        adv_a.extend(rng.randrange(q) for _ in range(40))
        mul_c = 0
        for w in ws:
            w_sh = (w << 128) // q
            for a in adv_a:
                _, mul_c = shoup_solinas_mul(a, w, w_sh, m, k, q)
                total_tests += 1
        shoup_vals.append(mul_c)
        fmax = max(fwd_mod_solinas_counted(x, m, k, q)[1] for x in adv_x)
        total_fwd += fmax

    print({
        "ok": True,
        "crt_bits": tot_bits,
        "fwd_modq7_worst_insns": total_fwd,
        "vs_proth122_fwd": total_fwd - 424,
        "vs_rank1_fwd": total_fwd - 433,
        "shoup_solinas_avg_insns": round(sum(shoup_vals) / 7, 2),
        "shoup_solinas_min_insns": min(shoup_vals),
        "shoup_tests_passed": total_tests,
    })


if __name__ == "__main__":
    main()
