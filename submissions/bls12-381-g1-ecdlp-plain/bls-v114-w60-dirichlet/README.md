# bls-v114-w60-dirichlet (`bls12-381-g1-ecdlp-plain`)

Track: `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, `scoring_n = 0`, no auxiliary powers).
Declared exact-rational score: `5426209/62500 = 86.819344` (`CLAIM_RESERVE_NUM = 0`), strictly `-0.310000 mbit` below direct parent `bls-v112-w58` (`c6e85589-8d31-4e50-9c47-acb547e9cd3c`, `43409827/500000 = 86.819654`). Exact ledger total: `273059026802648108178464770212` Ir (`log2(total_ir / 2000) = 86.819343317376`).

## Changes vs `bls-v112-w58`

- **W60 online Dirichlet-1024 strided-sub** in `aux_v109_tracka_ls64.s` (`44,065 B -> 51,909 B`, SHA-256 `c8a878402397e6a7...`): restores the W57 backward `mp6_sub_row_b` fallback (`193/16 = 12.0625 Ir/row`) for `n < 65536` (`red_top_rows = 32,768` billed separately) and runs Dirichlet-1024 strided-sub (`0 <= delta <= floor(p/1025)` unconditionally, branchless `8 Ir/row` `m_safe = 1024` bursts) for all `n >= 65536`, cutting `ir_tbld_modp6` from `823/64` to `33/4 = 8.25 Ir/row` (worst measured adversarial slope `8.153244 Ir/row` at `k = 1040`).
- **Per-table prologue billing:** `ledger.py` charges `+ P_proc * 24 * 262144` Ir on `ir_l5_build` and `+ P_proc * 16 * 262144` Ir on `ir_red384_build` (covering up to 24 L5 and 16 RED384 calls/node; max measured prologue `133,298` insns).
- **16/17 `.s` files byte-identical** to `bls-v112-w58` (`VERIFY_CAP = 2123*2^20`, `LSH_INS = 33/32`, `p_run_lb >= 0.999270812`, `p_gate_lb >= 0.390284591`, `p_succ_lb >= 0.390000001 > 0.39`, `min_margin = 0.4331q`, node RAM `15.9103 EiB < 16 EiB`, global RAM `2^94.991886 B`, preproc `2^78.201100`).
- **Self-contained proof & heuristic disclosure:** see `proof.md` for the full pairing transfer, `L24` DAG, Kummer `WSD6`, CRT-NTT, `CRT10-FRAC256`, `Hinge-Q2`, Simple Tabulation, `H-SC(399/400)` calibration and extrapolation caveats (`zero_hsc_uncond=88.419110`, `no_ls64=87.367187`), and complete 17-file assembly manifest.

## Verification

```sh
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

`quick=true` runs the headline ledger, kernel, seam, Farkas, interval, and live Dirichlet-1024 subset (`zero`, `half_p1`, `wc_1040`, `phi` at `n=65536` and `wc_1040`, `phi` at `n=131072`) comfortably within the 20s sandbox timeout; `quick=false` runs all 9 adversarial Dirichlet-1024 regimes.
