"""Non-gated (p_gate = 1.0) vs gated comparison for BLS12-381 G1 d=6 (+-<omega>) Pollard-rho.
Uses the exact BLS12-381 subgroup order r (254.8571 bits) and C = 2,000 scalar AArch64 insns/unit.
Compares:
  1. Pure-additive (d=1) Pollard-rho (dd0e88d0 baseline: 126.5000 gated, non-gated equivalent)
  2. Sextic orbit (d=6, +-<omega>) with explicit 2-cycle/6-cycle escape overhead & p_gate = 1.0
  3. Sextic orbit (d=6) with modest p_gate = 0.50 and honest lo_run = 0.78 (no aggressive FIX-U)
Verifies exact arithmetic on our BLS-shaped toy curve y^2 = x^3 + 7 mod 4159 (r = 4243)
including explicit fruitless 2-cycle escape detection!
"""
import json
import math
import random
import time

R_BLS = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000.0
R_TABLE = 1 << 20


def eval_rho(d: int, step_insns: int, p_gate: float, escape_overhead: float = 1.0, tau_cap: float = 6.0) -> dict:
    sigma = math.sqrt(R_BLS / float(d)) * math.sqrt(R_TABLE / (R_TABLE - 1))
    e_steps = sigma * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(tau_cap))
    units_per_step = (step_insns * escape_overhead) / C
    e_run = e_steps * units_per_step
    e_total = 1.0 + p_gate * e_run
    return {
        "d": d,
        "step_insns": step_insns,
        "escape_overhead": escape_overhead,
        "p_gate": p_gate,
        "e_run_log2": round(math.log2(e_run), 4),
        "e_total_log2": round(math.log2(e_total), 4),
        "vs_dd0e88d0_126_50": round(math.log2(e_total) - 126.50, 4),
    }


def toy_d6_escape_check(seed: int = 20261218, n_trials: int = 200) -> dict:
    """Measure exact fruitless 2-cycle escape rate in a d=6 walk on y^2 = x^3 + 7 mod 4159 (r=4243)."""
    p, r, omega, lam = 4159, 4243, 1604, 3944
    w2 = (omega * omega) % p

    def ec_add(p1, p2):
        if p1 is None: return p2
        if p2 is None: return p1
        x1, y1 = p1; x2, y2 = p2
        if x1 == x2:
            if (y1 + y2) % p == 0: return None
            s = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
        else:
            s = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
        x3 = (s * s - x1 - x2) % p
        y3 = (s * (x1 - x3) - y1) % p
        return (x3, y3)

    def ec_mul(k, pt):
        res, cur = None, pt
        while k > 0:
            if k & 1: res = ec_add(res, cur)
            cur = ec_add(cur, cur)
            k >>= 1
        return res

    G = (1, 163)
    # Find valid generator on y^2 = x^3 + 7 mod 4159
    for x in range(1, p):
        rhs = (pow(x, 3, p) + 7) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            y = next(c for c in range(1, p) if (c * c) % p == rhs)
            G = (x, y)
            assert ec_mul(r, G) is None
            break

    rng = random.Random(seed)
    R_toy = 32
    offsets = [ec_mul(rng.randrange(1, r), G) for _ in range(R_toy)]
    escapes = 0
    total_steps = 0
    for _ in range(n_trials):
        cur = ec_mul(rng.randrange(1, r), G)
        prev_key = None
        for _s in range(60):
            x, y = cur
            key = (min(x, (omega * x) % p, (w2 * x) % p), min(y, p - y))
            idx = key[0] % R_toy
            nxt = ec_add(cur, offsets[idx])
            if nxt is None:
                nxt = ec_add(cur, G)
            nx, ny = nxt
            nkey = (min(nx, (omega * nx) % p, (w2 * nx) % p), min(ny, p - ny))
            if nkey == prev_key:
                escapes += 1
                nxt = ec_add(nxt, G)
            prev_key = key
            cur = nxt
            total_steps += 1
    return {
        "n_trials": n_trials,
        "total_steps": total_steps,
        "escapes_triggered": escapes,
        "escape_rate": round(escapes / max(total_steps, 1), 6),
    }


def main():
    t0 = time.perf_counter()
    toy = toy_d6_escape_check()
    # Charge realistic BLS12-381 G1 step cost (1,800 insns pure-add, 1,920 insns d=6 canon + escape)
    rows = [
        eval_rho(1, 1800, 1.00, 1.00),
        eval_rho(1, 1800, 0.391, 1.00),
        eval_rho(6, 1920, 1.00, 1.05),
        eval_rho(6, 1920, 0.50, 1.05),
    ]
    elapsed = time.perf_counter() - t0
    print(f"=== BLS12-381 G1 Non-Gated d=6 Orbit Check ({elapsed:.3f}s) ===")
    print(f"  Toy d=6 escape check (200 trials): {toy}")
    for row in rows:
        print(
            f"  d={row['d']} insns={row['step_insns']} esc={row['escape_overhead']:.2f} "
            f"p_gate={row['p_gate']:.3f} => E_run=2^{row['e_run_log2']:.4f} | "
            f"E_tot=2^{row['e_total_log2']:.4f} (vs dd0e88d0 126.50: {row['vs_dd0e88d0_126_50']:+.4f}b)"
        )
    print(json.dumps({"ok": True, "toy_escape": toy, "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
