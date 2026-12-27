# BN254 `bn254-pairing-inversion` `bn254-v2111-orb128` Proof & Reconciled Ledger

- Curve: `MONIC_M1`, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`
- Claim (`FIX-U`, `use_db=True`): `71.415155751` (`71415155751/1000000000`), `claim_exact=71.415155749`, reserve `1.52 nbit`
- `exp_run=72.773606834` (declared `72.773606835`), `gate_K=7194244577235879602`, `p_succ=p_open*p_run>0.39` (`success=0.999998`)
- Delta vs prior best `[review]` `v2110-br-stack` (`71.415619284`): `-0.464 mbit`

## 1. Live Band-2 Calibration & Timeout Fix (vs `3cc56e31` / `bcf2c7da`)
- Reconfigured `v20_lat_b2.verify_w20_b2_live` defaults from `(24, 40, 24)` (`1,040` lattices, timed out at `20.13s`) to **`(24, 10, 128)`** (`260` lattices x `128` nodes/orb = **`33,280` live node samples**, `216-df` stratified SE, `grand_miss=0`).
- Set `pt_pop.py` `W21_CLAT_*` bounds strictly `>=` the measured live `u3` values (eliminating the false inequality in `v2104-se40`):
  - `[41.5, 66.5]`: `mu=4.40131 +- 0.01421 -> u3=4.44394 <= 4.44395` (`ok=True`)
  - `[41.0, 66.5]`: `mu=4.38621 +- 0.01387 -> u3=4.42783 <= 4.42784` (`ok=True`)
  - `[39.0, 66.5]`: `mu=4.33337 +- 0.01272 -> u3=4.37151 <= 4.37152` (`ok=True`)
- `W21_B15_BLD=1.5173` (`W21_B15_BLD_NOLS64=2.36`), `W21_B15_A3=39.0`, `W21_B15_PLAT=41.5`.

## 2. Exact / Declared Ledger Rows (`log2`, `use_db=True`)
`collection`:72.645956994/72.645956995 | `chi_setup`:35.712287620/35.712287621 | `la`:65.687808559/65.687808560 | `gen`:60.482086209/60.482086210 | `lists`:67.287177774/67.287177775 | `two_logs`:68.491631564/68.491631564 | `canon`:49.993460901/49.993460901 | `sm`:60.373263664/60.373263664 | `misc`:61.964452509/61.964452510 | `fb`:61.263527894/61.263527894 | `split`:63.920480558/63.920480559 | `gtree`:60.146938103/60.146938104 | `log_reconstruct`:46.085551284/46.085551285 | `cert`:50.000001000/50.000001000 | `verify`:11.000001000/11.000001000 | `wrapper`:53.712288000/53.712288000 | `output`:11.761902223/11.761902224

## 3. Compliance & Reproducibility
- All numbers in `declared.json`, `submission.json`, `ADAPTIVE.md`, and `proof.md` were generated programmatically from the live `model_bn254_v6.compute_ledger(use_db=True)` and `v20_lat_b2.verify_w20_b2_live` outputs with zero stale predecessor values.
- Every file is strictly `<= 65,536 B`; pure ASCII across `proof.md` and `ADAPTIVE.md`; integer `version=1` and integer `score_numerator` with JSON-string `claims[0].score.numerator`/`denominator`.
- Exploratory `plausible_not_refuted` status inherited unchanged.
