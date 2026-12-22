"""Iterative 2-core singleton pruning + post-pruning real [sparse | Schirokauer] rank-surplus test.
Directly follows up sieve_yield_variance_proto.py to verify how 2-core pruning eliminates
singleton prime-ideal columns before measuring exact GF(101) full-rank probability.
"""
import json
import math
import random
import time
from real_schirokauer_rank_proto import (
    hom_norm, factor_smooth, is_prime, poly_eval_mod, poly_pow_mod, gf_rank
)


def prune_2core(rows, n_sp_cols):
    """Iteratively remove sparse columns of degree 0 or 1 and their incident rows."""
    active_rows = list(range(len(rows)))
    active_cols = set(range(n_sp_cols))
    changed = True
    while changed:
        changed = False
        col_rows = {}
        for r_idx in active_rows:
            sp = rows[r_idx][0]
            for c in active_cols:
                if sp[c] != 0:
                    col_rows.setdefault(c, []).append(r_idx)
        drop_cols = {c for c in active_cols if len(col_rows.get(c, [])) <= 1}
        if drop_cols:
            changed = True
            drop_rows = set()
            for c in drop_cols:
                drop_rows.update(col_rows.get(c, []))
            active_cols -= drop_cols
            active_rows = [r for r in active_rows if r not in drop_rows]
    cols_sorted = sorted(active_cols)
    return active_rows, cols_sorted


def main():
    t0 = time.perf_counter()
    f = [1, 1, 0, 0, 1]  # x^4 + x + 1
    ell = 101
    ell2 = ell * ell
    d = 4
    eps = ell ** d - 1
    primes = [p for p in range(2, 128) if is_prime(p)]

    fb = []
    fb_index = {}
    for p in primes:
        for r in range(p):
            if poly_eval_mod(f, r, p) == 0:
                fb_index[(p, r)] = len(fb)
                fb.append((p, r))

    all_rels = []
    for b in range(1, 51):
        for a in range(-40, 41):
            if math.gcd(abs(a), b) != 1:
                continue
            nv = hom_norm(f, a, b)
            if nv == 0 or nv % ell == 0:
                continue
            fac = factor_smooth(nv, primes)
            if fac is None:
                continue
            sp = [0] * len(fb)
            ok = True
            for p, e in fac.items():
                if b % p == 0:
                    ok = False
                    break
                r = (a * pow(b, -1, p)) % p
                if (p, r) not in fb_index:
                    ok = False
                    break
                sp[fb_index[(p, r)]] = e
            if not ok:
                continue
            elem = [a % ell2, (-b) % ell2, 0, 0]
            pw = poly_pow_mod(elem, eps, f, ell2)
            pw[0] = (pw[0] - 1) % ell2
            if any(c % ell != 0 for c in pw):
                continue
            sch = [(c // ell) % ell for c in pw]
            all_rels.append((sp, sch))

    # Measure full-rank rate BEFORE vs AFTER 2-core pruning at each sub-sample size k
    rng = random.Random(20261219)
    results = {}
    for k_rows in (45, 60, 75, 90, 105, 120):
        full_raw = 0
        full_pruned = 0
        avg_p_rows = 0.0
        avg_p_cols = 0.0
        avg_surplus = 0.0
        trials = 50
        for _ in range(trials):
            sub = rng.sample(all_rels, min(k_rows, len(all_rels)))
            # Raw (active sparse cols + 1 unit-rank Sch col)
            ucols = [c for c in range(len(fb)) if any(r[0][c] != 0 for r in sub)]
            raw_mat = [[r[0][c] % ell for c in ucols] + [r[1][0]] for r in sub]
            if ucols and gf_rank(raw_mat, len(ucols) + 1, ell) == len(ucols) + 1:
                full_raw += 1

            # 2-core pruned (sparse cols of degree >= 2 + 1 unit-rank Sch col)
            arows, acols = prune_2core(sub, len(fb))
            avg_p_rows += len(arows)
            avg_p_cols += len(acols) + 1
            if acols and len(arows) >= len(acols) + 1:
                avg_surplus += len(arows) / (len(acols) + 1)
                pmat = [[sub[ri][0][c] % ell for c in acols] + [sub[ri][1][0]] for ri in arows]
                if gf_rank(pmat, len(acols) + 1, ell) == len(acols) + 1:
                    full_pruned += 1
        results[str(k_rows)] = {
            "raw_full_rank": f"{full_raw}/{trials}",
            "pruned_full_rank": f"{full_pruned}/{trials}",
            "pruned_fail_rate": round(1.0 - full_pruned / trials, 4),
            "avg_pruned_rows": round(avg_p_rows / trials, 1),
            "avg_pruned_cols": round(avg_p_cols / trials, 1),
            "avg_post_prune_surplus": round(avg_surplus / trials, 3),
        }

    elapsed = time.perf_counter() - t0
    print(f"=== Iterative 2-Core Pruning + Real [Sparse | Sch] Rank Surplus ({elapsed:.3f}s) ===")
    print(f"  Total genuine B-smooth relations: {len(all_rels)} (FB size: {len(fb)})")
    for k_rows, v in results.items():
        print(
            f"  k={int(k_rows):3d} | raw={v['raw_full_rank']:5s} | pruned={v['pruned_full_rank']:5s} "
            f"(fail={v['pruned_fail_rate']:.3f}) | core={v['avg_pruned_rows']:4.1f}x{v['avg_pruned_cols']:4.1f} "
            f"(surplus={v['avg_post_prune_surplus']:.2f}x)"
        )
    print(json.dumps({"ok": True, "elapsed_s": round(elapsed, 4), "total_rels": len(all_rels), "results": results}, indent=2))


if __name__ == "__main__":
    main()
