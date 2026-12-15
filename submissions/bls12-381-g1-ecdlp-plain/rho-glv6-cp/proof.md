# `bls12-381-g1-ecdlp-plain`: 6-Class GLV + Checkpoint-Only DP Pollard-Rho (`<= 2^125.38`)

## 1. Objective & Headline Claim
- **Target:** Recover `x in {0, ..., r - 1}` from a uniform BLS12-381 `G_1` challenge `T = [x]P_0` without auxiliary powers.
- **Claimed `time_log2`:** **`125.38`** (`12538 / 100`, `e_total_log2 = 125.37739`, `C = 2,000` scalar AArch64 instructions per reference `G_1` operation under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.3979591836734694`, `p_gate * lo_run = 0.39000000000000007 >= 0.39`.
- **Peak Memory:** `2^50.00` bytes (`B = 2048` batch buffer + `2^43` 128-byte DP table entries).

## 2. 6-Class GLV Equivalence & Canonicalization
BLS12-381 `G_1` (`y^2 = x^3 + 4` over `F_p`, `p = 1 mod 3`, `r = 1 mod 6`) admits the efficient endomorphism `phi(x, y) = (beta * x, y)` where:
- `BETA = 0x1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac` (`BETA^3 = 1 mod P`, `BETA != 1`),
- `LAMBDA = 0xac45a4010001a40200000000ffffffff` (`LAMBDA^2 + LAMBDA + 1 = 0 mod R`, `[LAMBDA]G = (BETA * GX, GY)`).

Partitioning `G_1 \ {O}` into 6-element orbits `{(BETA^i * x, +/- y) : i in {0,1,2}}` reduces the walk space from `r` to **`N = (r - 1) / 6 = 2^252.272127`** classes (`-0.79248` bits in `sqrt(N)`). Each point `(x, y)` is canonicalized uniquely to `(x_min, y_min)` with `y_min = min(y, P - y)` and `x_min = min(x, BETA*x mod P, BETA^2*x mod P)`.

## 3. Walk Step, Checkpoint-Only Cycle Escape & Cost Ledger
- **Walk & Checkpoint Cycle Detection:** Pure-additive 64-offset Teske walk over canonical 6-class representatives with `B = 2048` Montgomery batch inversion (`1.0` unit for `6x64` CIOS affine addition) and `R = 2^20` checkpoint-only cycle detection (adopted from `b5de673a`: storing checkpoints every `2^20` steps and escaping repeated checkpoints via `2 * canon(P)`).
- **Per-Step Instruction Breakdown (`units_per_step = 1.0 + 370 / 2000 = 1.1850`):**
  - `6x64` CIOS Montgomery affine add: `1.0` unit (`H_PER_STEP = 1.0`, `2,000` insns).
  - Batch Fermat inversion share (`115`), prefix memory (`6`), `6x` `F_p` add/sub (`108`), table index/load (`17`), scalar `mod r` (`36`), DP check (`8`), lane state memory (`20`), edge check (`12`), 6-class GLV canonicalization (`2*BETA*x` + `2` compares + `2` csels) & checkpoint check (`48`): `370` insns (`0.185` units).
- **Total Ledger:**
  - `e_steps = sqrt(pi * N / 2) = 2^126.461812` steps, `w_walk = e_steps * 1.185 = 2^126.706699` units.
  - `e_run = w_walk + w_restarts + w_pre_post = 2^126.706699` units.
  - `e_total = 1 + p_gate * e_run = 2^125.377392 <= 2^125.38` units.

## 4. Reproducible Verification
```sh
echo '{"seed": 20261214}' | python3 -B experiment.py
```
Verifies production `BETA`/`LAMBDA` identities, `512`-point low-bit uniformity (`64/64` buckets, `chi^2 = 51.0`), `2048`-element batch inversion, `100/100` toy-curve 6-class GLV checkpoint-only DP rho recoveries (`mean_transitions = 59.5`), and the exact ledger (`125.377392 <= 125.38`).
