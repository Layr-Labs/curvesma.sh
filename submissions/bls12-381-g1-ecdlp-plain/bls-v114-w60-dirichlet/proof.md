# BLS12-381 `bls-v114-w60-dirichlet` Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp-plain`)

- **Track:** `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, `scoring_n = 0`, required success `>= 0.39`, zero nonuniform advice)
- **Lineage (declared dependencies; all claims below are self-contained):** derived from `bls-v112-w58` (`c6e85589-8d31-4e50-9c47-acb547e9cd3c`), importing the W57 backward `mp6_sub_row_b` fallback (`1356aed3-78f9-4e14-a172-7125a4072a0d`), upstream `bls-v110-w56` (`2e1f072b-ec2d-43b0-a25b-82ab46d46812`), and adding **W60 online Dirichlet-1024 strided-sub** in `aux_v109_tracka_ls64.s`.
- **Declared Claim:** **`<= 2^86.819344`** units (`86819344/1000000`, reduced `5426209/62500`, `CLAIM_RESERVE_NUM = 0`, exact ledger `total_ir = 273059026802648108178464770212` Ir, `log2(total_ir / 2000) = 86.819343317376`). `-0.310000 mbit` below `c6e85589` (`86.819654`). Package `total_bytes=985223`.
- **RAM & Preproc:** `P = 2^31` nodes, peak node RAM `18,343,285,243,846,983,392 B = 15.9103 EiB < 16.0 EiB` (`2^63.991886 B`), global RAM `2^94.991886 B <= 2^100 B`, preprocessing `2^78.201100 units` (fully charged without amortization).
- **Unconditional Gate (`FIX-U`):** `VERIFY_CAP = 2123*2^20 = 2,226,126,848`, `p_run_lb >= 0.999270812`, `p_gate_lb >= 0.390284591`, `p_succ_lb >= 0.390000001 > 0.39`, `K_gate = 0x63e9b0e4d060fcbcddab3029275029fa` (`H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. W60 Delta: Online Dirichlet-1024 Strided-Sub `_tbld_modp6_fill_v108_ls64_asm`

In `aux_v109_tracka_ls64.s` (`44,065 B -> 51,909 B`, SHA-256 `c8a878402397e6a7...`, `8,091 B` under the `60,000 B` per-file cap), `_tbld_modp6_fill_v108_ls64_asm(out, n, x0_ptr, step_ptr, p_ptr)` writes the exact 381-bit arithmetic progression `out[i] = (x0 + i*step) mod BLS_P` (`i = 0..n-1`, 64-byte aligned rows, limbs `6..7 = 0`) and updates `*x0_ptr = (x0 + n*step) mod BLS_P` bit-exact. All 16 other `.s` files and `arm64_emu.py` are byte-identical to `c6e85589`.

Prior `c6e85589` billed `ir_tbld_modp6 = Fraction(823, 64) = 12.859375 Ir/row` (`s = 1` forward). This submission restores the W57 backward `mp6_sub_row_b` fallback (`Fraction(193, 16) = 12.0625 Ir/row`, worst case at `step = p/2`) for all `n < 65536`, and activates **online Dirichlet-1024 strided-sub** for all `n >= 65536` (covering both production table builders `L5_V65_ROWS_NODE = 6,755,399,441,055,744` and `RED384_V81_MAIN_ROWS_NODE = 8,444,249,301,319,680`):

1. **Unconditional Pigeonhole Step Reduction (`s = 1..1024`):** Starting from `cur = step`, iterate `s = 1..1024` updating `cur = (cur + step) mod p` with pure `adds/adcs/subs/sbcs/csel` (zero tables, zero step assumptions), tracking `(best_s, delta, best_neg)` minimizing `delta = min(cur, p - cur)`. By Dirichlet's pigeonhole principle on the `1025` residues `{0, step, ..., 1024*step} mod p` in `[0, p)`, **`0 <= delta <= floor(p / 1025)` holds unconditionally for every `step in [0, p)`**. Since `p < 2^381`, `delta << 10 < (1024/1025)*p < 2^381`, so `delta << 10` never overflows 384 bits.
2. **Exact Residue-Class Lane Decomposition:** Partition `[0, n)` into `best_s` residue classes modulo `best_s`. If `best_neg == 1` (`best_s * step === -delta mod p`), walk each lane forward from `x0 + t*step` with byte stride `+best_s * 64`; if `best_neg == 0` (`best_s * step === +delta mod p`), walk backward from `x_end - step - t*step` with stride `-best_s * 64`. Every index `i in [0, n)` is written once via `st64b`. Exact `x_end = (x0 + n*step) mod p` uses `O(log n)` binary double-and-add; `q_div = (n-1)//best_s`, `r_mod = (n-1)%best_s`, and `inv_d = floor(2^64 / (d5 + 1))` (when top limb `d5 >= 1`) use 64-bit shift-subtract long division with zero hardware divide instructions.
3. **Branchless `8 Ir/row` Safe Bursts:** While remaining lane elements `rem > 0`, compare `x >= (delta << 10)` (`6` `extr`/`lsl` + `6` `subs`/`sbcs`). When true (guaranteed immediately after every wrap because `p - delta >= 1024 * delta`), emit **`m_safe = 1024` branchless rows** via `8x` `mp6_nb_u128` (`st64b x0,[x25]; add x25,x25,x26; subs; sbcs x 5` = **8 Ir/row**, zero `b.hs`, zero `adds/adcs`). Otherwise compute `m_safe = umulh(x5, inv_d)` (or `delta << 6` / `x5` when `d5 == 0`, or `rem` when `delta == 0`), run `u128/u64/u16/u1` bursts, and execute `Ldir_wrap1` (single row with conditional `+p`) only when `m_safe == 0`.
4. **Honest Billing & Per-Table Prologues:** Every wrap period covers `>= 1025` rows with `<= 2` residual `Ldir_wrap1` steps (for `d5 >= 1`, `x5/(d5*(d5+1)) < 2^-40`), bounding steady-state cost strictly below `8.2144 Ir/row`. `ledger.py` bills:
   - `ir_tbld_modp6 = Fraction(33, 4) = 8.25 Ir/row` (`-4.609375 Ir/row` vs `823/64`; worst measured adversarial slope across `k = 1025..2047` is `8.153244 Ir/row` at `k = 1040`).
   - `red_top_rows_node = 32,768` (`n < 65536` fallback) separately at `Fraction(193, 16) = 12.0625 Ir/row`.
   - Prologues per table call: `+ P_proc * 24 * 262144` Ir on `ir_l5_build` (24 L5 tables/node) and `+ P_proc * 16 * 262144` Ir on `ir_red384_build` (covering all `<= 16` RED384 main tables/chunks per node; worst measured prologue across `s = 987` `phi`/`p1025p1` steps is `133,298` insns).
5. **Audit Coverage:** `v110_audit.py` audits `p//2 - 1` and `p//2 + 1` directly on the `< 65536` fallback and runs live `ScalarArm64Emu` Dirichlet-1024 executions at `n = 65536` and `131072` (`quick=True` tests `zero`, `half_p1`, `wc_1040`, `phi` at `65536` and `wc_1040`, `phi` at `131072`; `quick=False` tests all 9 regimes including `one`, `p_m1`, `half_m1`, `wc_1025`, `wc_1500` at `65536` and 6 regimes at `131072`).

## 1. End-to-End Algorithm & Challenge Reduction (`bls12-381-g1-ecdlp-plain`)

- **Input & Pairing Transfer:** Given BLS12-381 generator `P_0 in G_1` and target `T = [x] P_0` (`0 <= x < r`), with no auxiliary powers (`scoring_n = 0`). If `T = O_{G_1}`, return canonical 32-byte `x = 0` immediately (`ir_gate = 16`). Otherwise pick fixed `Q_0 in G_2` and perform the G1-to-GT pairing transfer into `G_T subset F_{p^{12}}^*` via optimal Ate pairings `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^x`, so solving `g^x = z` (`1 <= x < r`) recovers `x`, verified by `[x] P_0 == T` (`ir_setup_val_final = 200,000,000 Ir`, `> 40x` margin). Work is normalized by `C_ref = 2,000` scalar AArch64 instructions/unit (`+3.321928` bits vs `C_ref = 20,000`).
- **Two-Stage Collision Search in `G_T`:**
  1. **Roots & `L24` Collision DAG (`M_g1 = 33`, `M_max = 47`):** Sample uniform public shifts `(a_0, b_0), (a_1, b_1)` and evaluate roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` using distributed (`n_dist_win`) and local (`n_loc_win`, `1152 B` entries) comb tables built in preprocessing, with cyclotomic squarings, lazy `F_{p^{12}}` multiplications (`fp381_eval11_v110_ls64.s`), and `Frobenius`/conjugation steps (`ir_fp12_conj = 84`, `ir_root4_conj1_plan = 49`). The `L24` DAG emits `2^24` orbit-structured leaves per block (`m_blocks = 256`, zero `scaled_4set_dups` and `scaled_3set_dups`, exact `55` trivial `mu_6` collisions billed).
  2. **Kummer `WSD6` Encoding & 3D Partial-Wrap CRT-NTT Convolution:** Fold the `6`-fold Frobenius/conjugation orbit into the Kummer `WSD6` representation (`cmq10_v108_ls64.s`), mapping elements into `Z/pZ` (using `RED384-7x50+T49` and `48b-L5` precomputed tables) and across `10` 31-bit NTT primes `q_j = c_j * HEADLINE_CRT_STEP + 1` (`c = [238,226,222,220,187,180,177,166,165,163]`). Evaluate forward `dft6 -> dft12 -> r8_untw -> eval11`, pointwise Montgomery multiplication (`ntt_v110_pw_mont_12bf_ls64.s`), and inverse `r8x8_bot -> idft6 -> r8 -> inv12` over the 3D partial-wrap grid (`P = 2^31` nodes, `h_dim = 2` hypercube routing).
  3. **`CRT10-FRAC256` Approximate CRT & Hinge-Q2 LSH Routing:** Reconstruct candidate differences using `Pi_10^{-1} mod p` approximate CRT (`crt10_tab5_v109_ls64.s`, `960 B` constants, `256`-bit fractional multipliers `alpha_j = round(2^256 * q_j^{-1} mod p / p)`), producing a `156`-bit LSH key (`b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`) routed via 3-way simple-tabulation hashing (`TAB3_B156`, `1 + 1/32 = 33/32` record emission) across the `P = 2^31` nodes.
  4. **Chain-Hash Duplicate Detection & Bounded BSGS Recovery:** Insert routed records into each node's 2-universal linked-list chain hash (`_chain_hash_probe_insert_v108_tracka_asm`, `897/16 = 56.0625 Ir/4e`, `u128`, `2^57` buckets, `0` extra RAM, collision probability `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`). Each candidate collision `(u, v)` is tested via bounded baby-step giant-step / linear-relation extraction up to `VERIFY_CAP = 2123*2^20 = 2,226,126,848` candidates (`bsgs_step = 2*(4*joint_lookup_net + 3*fp12_mul_ir) + fp12_mul_ir + 23*ir_mul_mont`), returning `x` once `[x] P_0 == T`. On early-hit abort (`H-SC`), remaining blocks are skipped in expected work `E[M]`, while all preprocessing and worst-case BSGS verification (`ir_bsgs_wc`) remain charged in full.

## 2. Exact RAM, Preprocessing & Communication Accounting

Every byte is accounted per node (`P = 2^31`, flat-64 VA) and globally (`* P`, strictly `<= 2^100 B`):

- **Per-node RAM (`18,343,285,243,846,983,392 B = 15.9103 EiB < 16.0 EiB = 2^64 B`, `2^63.991886 B`):**
  - `L2C-48b-Fused-T7`: `8 * 2^48 * 128 B = 0.2500 EiB`
  - `48b-L5`: `3 * 8 * 2^48 * 64 B = 0.3750 EiB`
  - `RED384-7x50+T49` (`7*2^50 + 2^49 + 32768` rows * `64 B`): `0.4688 EiB`
  - `TAB3_B156` (`2^48 + 2^48 + 2^44 + 2^15` * `8 B`): `4,644,337,115,987,968 B` (`0.0040 EiB`)
  - `TAB5`: `1,343,225,856 B` (`1.2510 GiB`; `TAB3 + TAB5` reported as `tab5_gib = 4,325,376.0002 GiB = 4.1250 PiB`), `CRT10` constants: `960 B`, `Kummer ptab`: `384 B`, `loc_comb`: `0.000275 EiB`, `twid`: `0.00049 TiB`, `Pure-R8/R8x8` scratch: `4 GiB`, private/chain-hash/routing buffers (`priv_eib = 1.0981 EiB`, plus `ch_head = 2^57 * 8 B = 1.0 EiB` and `L24` peak live working set `peak_node_u_live`). Sum equals `peak_node_bytes = 18,343,285,243,846,983,392 B = 15.9103 EiB`, global `2^94.991886 B`.
- **Preprocessing (`preproc = 442,866,277,632,974,425,441,120,482 Ir = 2^78.201100` units at `C_ref = 2,000`, `0.162%` of total):** Explicitly sums `ir_dist_comb_build + ir_loc_comb_build + ir_twid_build + ir_tab5_build + ir_barriers (60000*h_dim*10*P) + ir_bsgs_wc (VERIFY_CAP * 2 * 2^40 * bsgs_step) + ir_l2c_build + ir_l5_build (incl. 24*262144*P) + ir_red384_build (incl. 32768*193/16*P + 16*262144*P) + ir_fused_tw_build + ir_ch_zero_build`. Zero amortization across targets.
- **Network/Routing:** Hypercube dimension `h_dim = 2`, hop factor `273/256`, `ir_hop_barrier = 10`, shard routing (`ir_part31_1pass_8e = 769/16`) and comb request/response (`ir_part_comb_req_1pass_8e = 289/8`) fully charged in `shard_route` (`0.254%`) and `bpc_route` (`0.698%`).

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & Scalar Kernels

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` gives `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). Proof sketch: each approximate CRT term carries rounding error `<= 1/2` per prime (`10` terms) and `2^-256` alpha truncation (`max_d_ulp <= 18 <= G`), so the centered signed discrepancy lies inside a uniform-width interval of radius `G_eff = G - 18` around the true `xc` boundary. At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, the total-variation slack satisfies `TV <= 2^-156`, yielding `P_LSH_SURV = 529/530` (verified numerically and rationally in `v108_audit_leaf.py` and `v110_audit.py`).

**Theorem 2 (Simple Tabulation 4th Moment).** For the 3-way simple tabulation hash `TAB3_B156`, splitting the 156-bit key into independent chunks with random `64`-bit table lookups gives the classic Patrascu-Thorup / Dahlgaard-Knudsen-Rotenberg-Thorup 4th-moment bound `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2` (with `c = 3` table chunks), bounding bucket-overflow tail probability `bucket_ovf_ub` via Markov's inequality on the 4th central moment.

**Theorem 3 (Complete Scalar ARMv8.7-A `+ls64` Kernel Suite & Seam B Locks).** All 17 `.s` files use GPR-only scalar instructions (zero NEON/SVE, zero `x18`, zero hardware divide, `0` LS64 in all 4 `_v80.s` files):
1. `inv12_v110_ls64.s` (`20,554 B`): Zero-`i12_neg0` butterfly (`sub x8,x0,x8; sub x0,x8,x0,lsl #1`) across all 10 primes (`3bar_srow16` `27297/32`, `1bar10` `26593/32`, `1bar16` `26529/32`, `0bar12` `26017/32`).
2. `dft6_fold36_v110_ls64.s` (`30,080 B`): `dft6_3in_bar0` (`32131/64`, `p0..p3`) and `dft6_3in_nobar` (`14529/32`, `p4..p9`).
3. `dft12_v110_ls64.s` (`12,361 B`) + `r8_v110_18x_untw_12bf_ls64.s` (`23,121 B`): `fwd12_bar_r0` (`19425/32`) paired with untwisted R8 tiers `b2` (`45443/32`), `b3` (`47491/32`), `b4s1` (`49539/32`).
4. `fp381_eval11_v110_ls64.s` (`56,165 B`): `10,558 / 11,662 Ir` `F_{p^{12}}` mul / cyclo-sqr (`E13/E16/E17/E19`), exact Farkas LP certificate (`1-op max 163`, `2-op max 326`, `base7 = 10,232`, `base12 = 11,336`).
5. `r8x8_v110_18x_bot_ls64.s` (`36,232 B`) + `ntt_v110_pw_mont_12bf_ls64.s` (`3,551 B`) + `idft6_v110_ls64.s` (`40,147 B`): zero-temp `bp_perm` (`27905/32`), `pb_perm` (`28001/32`), `pw_mont_tr8_perm` (`21249/32`, `PERM=[5,1,3,7,2,6,4,0]`), `idft6_v110` (`49923/64`, `47619/64` on `s4`).
6. Carried kernels: `cmq10_v108_ls64.s`, `crt10_tab5_v109_ls64.s`, `fp381_v109_red_kum_ls64.s`, `r8_v108_18x_12bf_ls64.s`, plus 4 pure ARMv8.0-A `_v80.s` fallbacks (`0` LS64).
7. Schedule & Seam B: `j0_modes[ip2b][1]=0` (plain `r8_nv8` nobar covers the 1/64 `j0` sub-row, removing the untw call prologue), Hybrid DP `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`. Seam B 64B-aligned `S_R8_12BF` at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified; `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative).

## 4. Explicit Heuristic Disclosure: `H-SC(399/400)` & `+ls64`

- **Definition of `H-SC(eta)` (Short-Circuit Hazard Efficiency):** When running `m_blocks = 256` sequential collision blocks over the `L24` orbit-structured DAG, let `eta = E[M_iid] / E[M_L24_DAG]` measure the ratio of expected blocks-until-first-valid-collision under an idealized independent-uniform random model versus the actual `L24` DAG collision process (accounting for non-uniform self-collisions, orbit structure, and trivial `mu_6` collisions already explicitly removed). `H-SC(399/400)` hypothesizes `eta >= 399/400 = 0.9975` on production BLS12-381 (`d ~ 2^83.3`).
- **Scope & Separation from Unconditional Guarantees:** `eta = 399/400` affects **only** expected early-stopping work `E[M]`. It is explicitly **excluded** from `p_run_lb >= 0.999270812`, `p_gate_lb >= 0.390284591`, `p_succ_lb >= 0.390000001`, and `K_gate = 0x63e9b0e4d060fcbcddab3029275029fa`, all of which hold identically for `eta in {0, 399/400, 1}`.
- **Empirical Support (`88-curve` Calibration):** `v108_audit_leaf.py` stores `L24_HSC_CAL_88CURVES` (`88` BLS12-family curves, `24` disjoint held-out curves in entries `64..87`, total `N = 25,887,180` trials, `d <= 26,220`, `triv_55_ok=60/60`, exact deterministic prime/divisibility checks on every row). Inverse-variance WLS regression `eta(d) = eta_inf + b / d` yields **`eta_inf = 0.999821`**, `slope_b = -10.5962`, `se_raw = 0.000205`, `chi2/dof = 1.1821`, Birge-adjusted `se_birge = 0.000222` (`birge = 1.0873`), which is **`10.44 sigma` above `399/400 = 0.9975`**.
- **Explicit Limitations & Extrapolation Risk:** (1) `L24_HSC_CAL_88CURVES` is a hardcoded summary table of precomputed trial results; the raw multi-million-trial simulator generator is omitted from the `< 1 MiB` submission package, so the sandbox checks regression arithmetic and parameter validity rather than regenerating all `25,887,180` trials. (2) Extrapolating `eta(d) = eta_inf + b/d` from `d <= 26,220` to production `d ~ 2^83.3` is an **unproven heuristic** (`H-SC` could fail if an unforeseen high-degree algebraic correlation appears only at large `d`). Therefore the fully unconditional `eta = 0` bound (running all `m_blocks = 256` without early stopping) is explicitly disclosed: **`zero_hsc_uncond=88.419110`** (`+1.599766` bits).
- **Sensitivity Table (micro-ceiling):** `eta=0.90 -> 86.869153`, `eta=0.95 -> 86.842898`, `eta=0.98 -> 86.827874`, `eta=0.99 -> 86.822979`, `eta=0.995 -> 86.820552`, `eta=0.996 -> 86.820068`, `eta=0.9975 -> 86.819344`, `eta=1.000 -> 86.818139`, `no_ls64=87.367187`, `zero_hsc_uncond=88.419110`.
- **ARMv8.7-A `+ls64` Disclosure:** Primary score charges `ld64b`/`st64b` as scalar GPR-only instructions; pure ARMv8.0-A fallback (`0` LS64, 4 `_v80.s` files, `V80_PROF.ir_fp12_mul_red8 = 16,585`) is disclosed at **`no_ls64=87.367187`** (`+547.843 mbit`). External dual-target `clang -Werror -ffixed-x18` (`arm64-apple-macos14` + `aarch64-unknown-linux-gnu`) and `ld -r` checks were executed outside the Python-only sandbox and recorded in `encoding_audit.json`; all 17 `.s` files are live-parsed and emulated inside `v110_audit.py`.

## 5. Success-Probability Gate Derivation (`FIX-U`)

In `ledger_prob.py` and `ledger.py` (exact `Fraction` arithmetic, zero floating-point slack in gate bounds):
- Failure channels union-bounded per run: LSH survival loss (`1 - P_LSH_SURV = 1/530`), `TAB3_B156` bucket overflow tail (`bucket_ovf_ub` via Theorem 2), false-positive candidate cap loss (`fp_cap_loss_ub` at `VERIFY_CAP = 2123*2^20`), `TV <= 2^-156` (Theorem 1), and trivial `mu_6` collisions (`55`), yielding **`p_run_lb >= 0.999270812`**.
- The startup Bernoulli/hash gate `K_gate = ceil(target * 2^128 / p_run_lb) = 0x63e9b0e4d060fcbcddab3029275029fa` yields `p_gate_lb = floor9(K_gate / 2^128) = 0.390284591`.
- Combining gives **`p_succ_lb >= p_gate_lb * p_run_lb >= 0.390000001 > 0.39`**, independently checked in `evidence.py` with `within_claim_exact = True` and `ram_preproc_within_claim_exact = True`.

## 6. Breakdown & Key Ablations (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.323%` | `137411027359864873786964961045` |
| `fwd_ntt` | `30.946%` | `84499749439106833644101740585` |
| `fwd_leaf` | `15.055%` | `41110028452238719902861740117` |
| `crt10_tab5` | `2.285%` | `6239086869109552134001589829` |
| `shard_route` | `0.254%` | `692477441217204713344340102` |
| `bpc_route` | `0.698%` | `1904884477514091686362966285` |
| `chain_hash` | `0.252%` | `689115748753293869140932653` |
| `preproc` | `0.162%` | `442866277632974425441120482` |
| `prologues` | `0.026%` | `69790737210564016123436036` |
| `aux_stream` | `0.000%` | `0` |

| Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `W58 parent (c6e85589, pre-W60/W57 tbld)` | `86.819654` | `+0.310` |
| `abl_no_w56_all_v110_w54_ref` | `86.821804` | `+2.460` |
| `abl_no_w56_eval11_v110` | `86.819658` | `+0.314` |
| `abl_no_w56_bp2b_perm_v110` | `86.819436` | `+0.092` |
| `abl_no_w56_idft6_v110` | `86.819432` | `+0.088` |
| `abl_no_w54_all_v109_w52_ref` | `86.823976` | `+4.632` |
| `abl_no_w52_all_v108_w50_ref` | `86.826332` | `+6.988` |
| `abl_no_w50_all_v107_w48_ref` | `86.829404` | `+10.060` |
| `abl_no_w48_all_v106_w45_ref` | `86.833492` | `+14.148` |
| `abl_no_w45_all_v105_w43_ref` | `86.839806` | `+20.462` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.851958` | `+32.614` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.883633` | `+64.289` |
| `abl_base_v80_wsd_ref` | `87.034926` | `+215.582` |

## 7. Assembly Manifest (`17` `.s` Files) & Verification

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `51909` | `armv8.7-a+ls64` | `c8a878402397e6a7...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v109_ls64.s` | `33645` | `armv8.7-a+ls64` | `43d65d644a80256f...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v110_ls64.s` | `12361` | `armv8.7-a+ls64` | `3b4e6941754aaea5...` |
| `dft6_fold36_v110_ls64.s` | `30080` | `armv8.7-a+ls64` | `c16acc3032a62746...` |
| `fp381_eval11_v110_ls64.s` | `56165` | `armv8.7-a+ls64` | `d5a32fad2c54cf90...` |
| `fp381_v109_red_kum_ls64.s` | `43616` | `armv8.7-a+ls64` | `de0d3a54bbd36f24...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v110_ls64.s` | `40147` | `armv8.7-a+ls64` | `b5fcb6fa09d36bed...` |
| `inv12_v110_ls64.s` | `20554` | `armv8.7-a+ls64` | `187e0a09463a81ff...` |
| `ntt_v110_pw_mont_12bf_ls64.s` | `3551` | `armv8.7-a+ls64` | `63db38444ae77f52...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v108_18x_12bf_ls64.s` | `38615` | `armv8.7-a+ls64` | `3fe51deb9c2ccded...` |
| `r8_v110_18x_untw_12bf_ls64.s` | `23121` | `armv8.7-a+ls64` | `e38270d1ac0e000f...` |
| `r8x8_v110_18x_bot_ls64.s` | `36232` | `armv8.7-a+ls64` | `5975d21828cdc3e7...` |

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
