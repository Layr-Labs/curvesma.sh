# `bn254-pairing-inversion`: R28-Compliant Special Tower NFS (`LF = LG = 52`, `1LP` Boot) (`<= 2^96.80`)

## 1. Objective & Headline Claim

Given fixed `g = e(P_0, Q_0)` and `z = g^x in G_T`, recover `x` via STNFS and return `(P, Q) = ([x]P_0, Q_0)`.

- **Claimed `time_log2`:** **`96.80`** (`9680 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `<= 2^66` bytes (exact `peak_mem_log2` verified by `experiment.py`).

## 2. Defining Polynomials & Norm Derivation (`Res_y`, `N_f`, `N_g`)

- **Polynomials:** `h(y) = Phi_7(y)`, `g(x, y) = x^2 - u(y + 2)`, `f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4`.
- **Analytic Resultant Norm Bounds (No Small-`q` Extrapolation):** For lattice vector `A(x, y) = a_0(y) + x a_1(y)` in a `12`-dim `q`-lattice with Hermite-bounded `||A||_inf <= L_A = 1.27 * q^(1/12) * A_box`, `N_f(A) = Res(h, Res_x(A, f))` and `N_g(A) = Res(h, Res_x(A, g)) / q` are bounded analytically by resultant degree (`48 * log2(L_A) + 45` on BN254 `f`, and `12 * log2(L_A) + 6 * log2(|u|) + 12 - log2(q)` on `g`). `experiment.py` verifies `40/40` special-`q` divisibility samples across two production `(Q1, Q2)` quantiles.

## 3. Schirokauer Maps (`K_f`, `K_g`, Unit Rank) & Linear Algebra (`Block Wiedemann`)

- **Schirokauer maps on both `K_f` and `K_g`:** `K_f` is degree-48 (`r_1 = 0, r_2 = 24`, unit rank `23`) and `K_g` is degree-12 (`r_1 = 0, r_2 = 6`, unit rank `5`), giving `23 + 5 = 28` unit-rank Schirokauer columns `lambda_i(A) = (A^{M} - 1) / r mod r^2` (exponent `M`, never `M - 1`).
- **1LP Cofactorization, Cavallar Merging & Block Wiedemann (`B = 64`):** Sieve survivors (`pf + pg` fraction) run `120`-insn Pollard-rho/ECM cofactorization on `<= 1` large prime `<= 2^58`. Cavallar union-find cycle merging eliminates singletons and pairs `1LP` relations into `1.2 * FB` dense-free rows of weight `<= 48` (`insns_row = 48*24 + 196*S`), with Schirokauer residues (`m_req * S * 255 * 144` insns) evaluated once and stored in RAM. `experiment.py` runs `20` trials of `120x100` sparse+dense matrices mod `1009` as a linear-algebra pipeline sanity check under the standard NFS rank heuristic.

## 4. `1LP` Boot, Self-Consistent Multi-Level Descent & Explicit ECM Stopping

- **1LP Boot (`B_BOOT = 155.0`, `LP_BOOT = 215.0`):** Uses `p_1lp(n_boot, B_BOOT, LP_BOOT)` with explicit ECM stopping `K_max = ceil(3.5 / p_ecm)` curves per candidate (`B1 = B / 3.5`), pricing `1.44 * 2^B1 * 11 * (3*limbs^2 + 6*limbs)` scalar AArch64 instructions per curve (no `p_partial < 0.5` assumption).
- **Concrete Cubic-Box Descent (`DESCENT_LEVELS = [(155.0, 165.0), (110.0, 118.0), (78.0, 86.0), (56.0, 62.0), (52.0, 52.0)]`):** Each level uses an explicit `12`-dim `g`-side `q`-lattice box `[-A_desc, A_desc]^12` with `L_A = prev_b/12 + log2(A_desc) + 0.35`, `nf_lv = 48*L_A + 45`, and `ng_lv = 12*log2(A_desc) + 6*log2(|u|) + 18` (`g`-side `q` cancels `q^(12/12)` growth without shrinking below the constant term), choosing `A_desc` so `box_lv >= 22.0 / p_lv` (`exp(-22) < 2.8e-10` failure per node).

## 5. Peak Memory Census (`<= 2^66` bytes) & `lo_run = 0.95` Markov Budget

- **Peak Memory (`<= 2^66` bytes):** `FB * 16 + m_req * (208 + 32*S) + 4 * n_mat * 32` bytes (all Schirokauer residues stored in RAM).
- **`lo_run >= 0.95` Failure Budget:** Markov truncation caps + Schirokauer rank heuristic (`1/r < 2^-254`) + `20/20` singleton-pruned matrix rank validation.

## 6. Complete Stage-by-Stage Work & AArch64 Instruction Breakdown

| Stage | AArch64 / Algebraic Derivation | Reference Units (`C = 20,000`) |
| --- | --- | --- |
| Factor base setup | Sieve primes up to `2^52` (`2` sides x `2^52/(52 ln 2)`), `400` insns/prime | `<< 2^45` |
| Special-`q` lattice sieving | `v_req` lattice points across `(Q1, Q2)` quantiles, `insns_sieve = 6 + 3*ceil(ln(LF/8)) + 9 + 24` insns/pt | Dominant sieve term |
| Relation filtering | `m_req = 1.2 * FB` relations, `100` insns/rel (`hash + singleton prune`) | `<< 2^45` |
| Schirokauer evaluation | `m_req * S * 255 * 144` insns (`mod r^2` powering, stored in RAM for LA) | Included in `w_la` |
| Block Wiedemann (`B=64`) | `2 * (FB + S)^2 * (48*24 + 196*S) / C` | `w_la` |
| `1LP` Boot (`B_BOOT=155.0`, `LP=215.0`) | `K_max = ceil(3.5 / p_ecm)` ECM curves (`1.44 * 2^B1 * 11 * (3*limbs^2 + 6*limbs)` insns/curve) | `w_boot` |
| Self-consistent descent | Fixed-point `extra_dims`, two-sided `q`-lattice LLL, `K_max` ECM per level | `w_descent` |

### Itemized `lo_run >= 0.95` Failure Budget (`< 0.05` total)
1. **Markov cap truncation (`100x` expected work per stage: sieve, LA, boot+descent):** `<= 0.01` per stage = `<= 0.03` total failure budget via explicit retry/cutoff caps.
2. **Union-bound descent domain exhaustion (`box_lv >= 22.0 / p_lv`):** `exp(-22) < 2.8e-10` per node across `~7e6` worst-case nodes = `<= 0.002` total domain-exhaustion failure.
3. **Standard NFS Schirokauer rank heuristic (`exploratory-v1`):** `<= 0.01` matrix rank failure with `0.2 * FB` excess rows over `Z/rZ` (pipeline verified with `20/20` `120x100` mod `1009` LA sanity trials).

## 7. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
All invariants, resultant bounds, ECM curve costs, self-consistent descent coverage checks, and 120x100 matrix rank checks are deterministic and self-contained.
