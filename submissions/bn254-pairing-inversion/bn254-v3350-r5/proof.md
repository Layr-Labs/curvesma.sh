# BN254 `bn254-pairing-inversion` v3350-r5 Proof

## 1. Curve, Tower, Cost Model & FIX-U

- **Curve (BN254):** `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`,
  seed `u = 4965661367192848881` (`0x44e992b44a6909f1`), embedding degree `k = 12`,
  `log2(p^12) = 3048`.
- **Target & Verification:** Target task (`bn254-pairing-inversion`): given `z in G_T` of prime order `r`, output `(P_0, [k]Q_0)` satisfying `e(P_0, [k]Q_0) = e(P_0, Q_0)^k = z` for fixed base points `P_0 in G_1`, `Q_0 in G_2` with `g_T = e(P_0, Q_0)`. Once `k = log_{g_T}(z) mod r` is recovered via the same exTNFS relation collection, linear algebra, and descent, computing `[k]Q_0` in `G_2` and verifying the pairing preimage is absorbed into `verify` (`<= 2^11.000001 u`), so all 16 ledger rows and the FIX-U bound match `bn254-gt-dlp` identically.
- **Special-exTNFS Setup (`(6,2) MONIC_M1`):**
  - Base polynomial: `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`,
    Dedekind maximal order verified, `w_K = 2`). Its Galois group is `Gal = S_3` (`D_3`,
    non-abelian order 6, fixing `Q(sqrt(-2))` via `j^3 = id`), NOT `C_6`. Factor-base and
    linear-algebra folding use only the verified order-3 automorphism `j` and negation
    (`x6` orbit action) plus rational sign symmetry.
  - Polynomial pair: `f` (deg 48, `sup_nf < 448` bits) and `g` (deg 12, `sup_ng <= 512`
    bits), verified exactly in `model_bn254_v6.py` and `verify_bn254_v6.py`.
- **Machine & Cost Model:** Scalar ARMv8.7-A + `FEAT_LS64` (`ld64b`/`st64b`) + `FEAT_LSE`
  (`staddb`/`ldadd`), `C = 20000` insns/`u`, `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc.
  Strict Flat-64 RAM (`< 2^64 B/node` per worker node, total `< 2^100 B`).
  `nonuniform_advice_log2_bytes = 0`.
- **FIX-U Claim:** `71.034958367 u` (`"71034958367"/"1000000000"`, strict outward `ceil9`,
  `exp_run = 72.393409452`). Randomized gate `gate_K = 7194244577235879602`
  (`p_gate = gate_K / 2^64 = 0.39000078`, `p_run >= 0.999998`, `p_succ > 0.39`) gives
  `E[W] = log2(1 + p_gate * 2^exp_run) <= 71.034958367 u`.
- **Preprocessing is 72.393409452 log2 u (all one-target setup included).**
- **Deltas:** `-1.857 mbit` vs `v3350-r4` (`71.036815499`), `-11.406 mbit` vs `v3350-r3`
  (`71.046364593`), `-17.508 mbit` vs `v3350-r2` (`71.052466804`), `-51.478 mbit` vs
  `v3300-slab8d` (`71.086436647`), `-302.720 mbit` vs `v2700-final` (`71.337678861`).
- **Sensitivities (live-reproducible via `audit_bn_cm.py`):**
  - `cz_minus_gamma = 71.274292 u` (`exp_run = 72.632743`)
  - `plain_dickman_rho = 71.125441 u` (`exp_run = 72.483892`)
  - `no_ls64_scalar = 71.159551 u` (`exp_run = 72.518003`)
  - `no_lse_scalar = 71.734252 u` (`exp_run = 73.092703`)
- **Leave-One-Out Ablations (live-reproducible via `audit_bn_cm.py`, all `rc=0`):**
  - `W27_SLAB8D_off = 71.068097780` (`+33.139 mbit`)
  - `W27_S4_CY_GBATCH_off = 71.043599020` (`+8.641 mbit`)
  - `W28_B2_off = 71.043452526` (`+8.494 mbit`)
  - `W27_POOL4G_off = 71.036600506` (`+1.642 mbit`)
  - `W26_CRT_off = 71.036510308` (`+1.552 mbit`)
  - `W27_L1_256_off = 71.036352824` (`+1.394 mbit`)
  - `W27_SZ_UNROLL_off = 71.035289944` (`+0.332 mbit`)
  - `W27_DEADA_2M_off = 71.034997535` (`+0.039 mbit`)
  - `ALL_W27_OFF = 71.081369415` (`+46.411 mbit`)

## 2. Smoothness (Layer 1 Unconditional `M=10000` + Layer 2 NFS Heuristic)

- **Layer 1 (UNCONDITIONAL, `fd_bounds.py::thm_a1_lb()`):** Certified float64 `math.sumprod`
  lower-bound prover (`P0 = 10.54M`, `M = 10000`, `nb = 16`, `um = 7.35`) with dynamic
  Higham summation guard `gd = max(1e-11, (i + 16) * 2^-51)` (`k4 = aq * (1 - 8 * 2^-51)`
  stride-4 partial-sum bound for `a - x4 >= M + 3`), strict `*(1 - 1e-12)` outward rounding,
  and prime-power check. Lower-bounds rational `Psi_Z(y^u, y) / y^u` via Hildebrand +
  **Buthe (2018) Thm 2 (1.6)-(1.7)** (`[1423, 1e19]`) + **Dusart (2018) Thm 4.2**
  (`(1e19, y]`). `log2_V = 84.344556`, `Ra = 309.35`, `aI = 84.29 <= log2_V - 0.05`.
- **Layer 2 (Standard NFS/TNFS Heuristic):** Replaces `rho(u)` on Murphy-alpha-adjusted
  algebraic norms with Layer 1; no degree-48/12 prime-ideal error bound is claimed.

## 3. Orthogonal Architectural Cuts (Wave 1H)

1. **`W22_G_CFGS_OPT` Rebalance (`bins 9, 11, 13`, `0` new asm macros, `0` extra bytes):**
   Rebalances 3 `3D-PolX` bins to existing macros verified in `kernels_w11_dmr.s` / `kernels_w23.s`:
   `bin 9: (4,4,4,10)->(4,4,3,10)`, `bin 11: (4,3,3,10)->(3,3,3,10)`,
   `bin 13: (3,3,3,9)->(3,3,2,8)` (`lat_lll: 0.088432 -> 0.077290`, net `-1.06 mbit` after
   full `4,160`-lat `w23_clat` regeneration `sha16=38c32a5b3c37a04e`).
   *(Rejected after live test: `bin 14: (3,3,2,8)->(2,3,2,9)` regressed `+0.52 mbit` net.)*
2. **Descent `seg_desc_sieve_hit8` Explicit 5-Op Per-Hit Owner Index (`DW._aj = 6.7725`):**
   Upgraded `K_DH` in `kernels_v32.s:447` from fixed-stride `add x2,x2,x26` to explicit
   per-hit owner indexing `lsr x3,\i,#20; add x3,x2,x3,lsl #3; ldadd x1,x0,[x3]; str \i,[x0];
   tbnz x0,#14,.L1` (`42` ops / `8` hits = `5.25` ops/hit -> `5.25*1.05 + 1.26 = 6.7725 Ir/hit`,
   zero owner-grouping assumption, `two_logs: 68.354170 -> 68.341050`, `-0.794 mbit` total).
3. **`W27v2-5pat` + `W27v3-LDE` + `c16` + `W28-LUT22` (`[40.5, 45.5]`, `nb=5`, 100% affine):**
   `W27S_DIRECT_SLAB` (`_w27s_o4_strip_dispatch_asm`, `_w27s_slab_direct_t7_{ls64,nols64,v80}_asm`)
   with 5 exact affine gap patterns (`p1/p2/p11/p12/p21`), zero dead `add #64` on `*e`, and
   `clang -Werror` clean `add x12,x20,x1,lsl #4; str x4,[x12]` sentinel store (`9/9` `.s` files
   pass `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse -c -Werror -mgeneral-regs-only
   -ffixed-x18`; `stor_bound.py` enforces valid AArch64 `ldr`/`str` register-index shifts).
   Caller contract: `x4` points to a 64-byte-readable, 8-byte-aligned sentinel buffer (`ld64b`
   read) and `x20` holds capacity for `x1 + 1` descriptors; `B >= -64 * W_s` guards `.Lw27s_neg`.
   `.Lw27s_crp`/`.Lw27s_neg` fixes are verified in `SB.Em` on ALL 7 shapes
   `(8, 16, 24, 48, 88, 176, 152)` (`12,263` hits, `0` OOB, `fi_b=15.75<=16.80,
   fc_b=21.0<=22.05, sc_b=10.5<=11.55`), `Q[B%W_s]` `83.16 KiB` RAM per class.
   `affine_bijection_ok=True` executes `_w27s_o4_strip_dispatch_asm` directly in `SB.Em` across
   all 8 shells (`W_s=[8,8,16,24,48,88,176,152]`), verifying real `da=c9` shift invariance and
   both `.Lw27s_neg` and `.Lw27s_crp` negative-`B` crossing paths plus `a7,aC >= -64*W_s`.
   Fresh `1,300`-lat witness (`sha16=eaaee8572554ad8e, 7,800 B`, `Ra_live=309.0<=309.35<312.0`):
   `gm=0`, `pct_8d=80.38%`, `mu_ls64=2.95548`, `u3_ls64=2.98339<=2.9838`,
   `u3_nols64=3.46180<=3.4622`, `u3_nolse=5.24148<=5.2419` (`15`-lat default spot-check).
4. **`W21-Direct-Stub`** (`kernels_w11_dmr.s` 8 macros + `kernels_w23.s:370` `DA`, `c6: 4->3`,
   `pp3i_pkt: 3->2`, `a_dl3: 23.7326->22.7299`, `b_dl3: 31.5->30.45`, `w25_a_dl3: 23.4819->22.4792`)
   + fresh `4,160`-lat `w23_clat` (`sha16=38c32a5b3c37a04e`, `gm=0, fn=0`, `aI=84.29<=84.3446-0.05`,
   `52`-lat default spot-check, `260`-lat `filtsim:ht` spot-check):
   `41.5/41/39 = 4.28452/4.27084/4.21927`; `[45.5, 66.25]` (`H6=45.5`):
   `4.39843<=4.3988`, `nols64=4.79715<=4.7975`, `nolse=7.36016<=7.3605`.
5. **`W27_S4_CY_GBATCH_ON` + Forged `P51 CRT14`/`Pack14` + `W26-CRT/PACK` + `DW.I5 kA=12`:**
   All live-emulated (`450.15<=450.20`, `15.075<=15.08`, `L<=24`, `kA=12`).
   *(Rejected after exact `stor_bound._0` check: `BQ=51 / HG=62.5` overflows Flat-64 at
   `f_node = 64.1778 > 64.0`; `nb=6 [45.5, 46.5]` yielded only `9.2%` `pct_8d`.)*
6. **Zero-`os.fork()` Single-Process Hardening & Conservativeness:**
   Removed all `os.fork()` calls; bounded `a4` caches (`512` / `128`), sequential `v32_verify.py`,
   `array('I')` primes, and `Fv(450k, 600k)` (`W22_DEAD_A_FRAC=0.0160`,
   `W22_DEAD_VOL_FRAC=0.0013` -- verified conservative vs `Fv(1350k, 2000k)`:
   `0.01661>=0.0160` and `0.00140>=0.0013`, paying `+0.014 mbit` penalty rather than taking
   optimistic bias). Verified single-process on Linux `centurion` (`/usr/bin/time -v`):
   `default` `wall <= 17.6s`, `VmHWM <= 170 MiB << 256 MiB`.

## 4. Relation Collection, Filtering, Linear Algebra, Descent & Heuristics

- **OP:** `(lf, lg) = (66.0, 66.25)`, `exc = 0.00570`, `AR = 128`, `W = 18.5`,
  `h = 0.999101`, `exc_crit = 0.005688`, `stalls = False`.
- **Filtering (L2 Heuristic):** 11-scale `U = 2^25..2^35` C++ `w27_filtsim_z6` H3 ladder
  (`174` runs, `col_lost_dyn=0, kerr=0, beta=1.348, M_nc(2^35)=6.7424e-10 <= 7.80e-10`).
  Heuristic disclosures: smoothness independence across `(f, g)` norms, filtering/merge
  scaling beyond simulated `U`, descent independence across shells, bootstrap independence,
  and Block Wiedemann full rank over `F_r` are standard NFS/exTNFS Layer-2 heuristics.
- **LA & Descent:** Block Wiedemann `F_r` + `S_3` order-3 automorphism + sign folding
  (`la=61.932019, gen=55.795463, mem_1own=59.2738<64`). `boot_dp.py` 4,096 live lattices
  (`p_node_abort=0, p_repeat_loss<1e-10, cap=112`), H5/PGF/strict-`k=1` Boole-Wald IID DP.

## 5. Ledger (`log2 u`, Strict Outward `ceil9`, Synced to `declared.json`) & Flat-64 RAM

- **Per-Cell:** `4.639476` (`lat_b2=3.037181, rep_lo=0.899749, cof=0.430546, sz=0.194710, lll=0.077290`).
- **16 Ledger Rows:** collection=72.270805466 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.489087804 two_logs=68.341049893 canon=49.868777820 sm=60.248586053 misc=61.778468075 fb=61.018961780 split=63.671603792 gtree=59.931720687 log_reconstruct=45.960873673 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Aggregate:** `exp_run = 72.393409452`, `claim = 71.034958367` (`gate_K = 7194244577235879602`,
  `success = 0.999998`).
- **Flat-64 RAM (`< 2^64 B/node`, `W27_RA_SLAB=312 > 309.35=Ra`):**
  `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`,
  `bcoord=51.4507`, `machine_total=95.7349 < 100.0`.
- **Verification Scope & Reproducibility:**
  Pure-stdlib single-process `audit_bn_cm.py` covers `default` (all 16 rows, `SB.Em` kernels,
  witness spot-checks, `affine_bijection_ok`, FIX-U), `sensitivity`, `ablation`, `kernels`,
  `filtsim` (`e8`, `ht`), `hx`, `boot_dp`, and `pt`. All 32 track files are pure ASCII with
  zero external dependencies, zero absolute host paths, and zero `os.fork()`.
  *(Legacy dict key names `clat_445_6625_*` inside `v20_lat_b2.py::Ev` compute at `PP.H6=45.5`.)*
