# BN254 `bn254-pairing-inversion` v3350-r7 Proof

## 1. Curve, Tower, Cost Model & FIX-U

- **Curve (BN254):** `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`,
  seed `u = 4965661367192848881` (`0x44e992b44a6909f1`), `k = 12`, `log2(p^12) = 3048`.
- **Target & Verification:** Target task (`bn254-pairing-inversion`): given `z in G_T` of prime
  order `r`, output `(P_0, [k]Q_0)` satisfying `e(P_0, [k]Q_0) = e(P_0, Q_0)^k = z` for fixed
  base points `P_0 in G_1`, `Q_0 in G_2` with `g_T = e(P_0, Q_0)`. Once `k = log_{g_T}(z) mod r`
  is recovered, `[k]Q_0` and pairing check fit in `verify` (`<= 2^11.000001 u`).
- **Special-exTNFS Setup (`(6,2) MONIC_M1`):**
  - Base polynomial: `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`, Dedekind maximal
    order verified, `w_K = 2`). Galois group is `Gal = S_3` (`D_3`, order 6, fixing `Q(sqrt(-2))`
    via `j^3 = id`), NOT `C_6`. Factor-base and LA folding use only order-3 `j` and negation.
  - Pair: `f` (deg 48, `sup_nf < 448` bits) and `g` (deg 12, `sup_ng <= 512` bits).
- **Machine & Cost Model:** Scalar ARMv8.7-A + `FEAT_LS64` (`ld64b`/`st64b`) + `FEAT_LSE`
  (`staddb`/`ldadd`), `C = 20000` insns/`u`, `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc. Strict Flat-64
  RAM (`< 2^64 B/node`, total `< 2^100 B`). `nonuniform_advice_log2_bytes = 0`.
- **FIX-U Claim:** `71.030182048 u` (`"71030182048"/"1000000000"`, strict outward `ceil9`,
  `exp_run = 72.388633133`). Randomized gate `gate_K = 7194244577235879602`
  (`p_gate = gate_K / 2^64 = 0.39000078`, `p_run >= 0.999998`, `p_succ > 0.39`) gives
  `E[W] = log2(1 + p_gate * 2^exp_run) <= 71.030182048 u`.
- **Preprocessing is 72.388633133 log2 u (all one-target setup included).**
- **Deltas:** `-3.192 mbit` vs `v3350-r6` (`71.033373918`), `-4.776 mbit` vs `v3350-r5`
  (`71.034958367`), `-22.285 mbit` vs `v3350-r2` (`71.052466804`), `-56.255 mbit` vs `v3300-slab8d`.
- **Sensitivities (live-reproducible via `audit_bn_cm.py`):**
  - `cz_minus_gamma = 71.271592 u` (`exp_run = 72.630043`)
  - `plain_dickman_rho = 71.122447 u` (`exp_run = 72.480898`)
  - `no_ls64_scalar = 71.155034 u` (`exp_run = 72.513485`)
  - `no_lse_scalar = 71.731130 u` (`exp_run = 73.089581`)
- **Leave-One-Out Ablations (live-reproducible via `audit_bn_cm.py`, all `rc=0`):**
  - `W27_SLAB8D_off = 71.063401263` (`+33.219 mbit`)
  - `W27_S4_CY_GBATCH_off = 71.039129611` (`+8.948 mbit`)
  - `W28_B2_off = 71.038694010` (`+8.512 mbit`)
  - `W27_POOL4G_off = 71.031843627` (`+1.662 mbit`)
  - `W26_CRT_off = 71.031737100` (`+1.555 mbit`)
  - `W27_L1_256_off = 71.031579434` (`+1.397 mbit`)
  - `W27_SZ_UNROLL_off = 71.030514321` (`+0.332 mbit`)
  - `W27_DEADA_2M_off = 71.030221304` (`+0.039 mbit`)
  - `ALL_W27_OFF = 71.076997165` (`+46.815 mbit`)

## 2. Smoothness (Layer 1 Unconditional `M=12000` + Layer 2 NFS Heuristic)

- **Layer 1 (UNCONDITIONAL, `fd_bounds.py::thm_a1_lb()`):** Certified float64 `math.sumprod`
  lower-bound prover (`P0 = 10.54M`, `M = 12000`, `nb = 8`, `um = (6.0, 7.2)` for `66.0`/`66.25`,
  observed max queried `u = 5.999833` / `7.199667` (`idx 71998/72000`, `86396/86400`, `oob=0`)) with dynamic
  Higham guard `gd = max(1e-11, (i + 16) * 2^-51)` and stride-4 bound `k4 = aq * (1 - 8 * 2^-51)`
  for `a - x4 >= M + 3`, strict `*(1 - 1e-12)` outward rounding, and prime-power check. Verified
  `0` entries above exact `stride=1` across `66.0` (`72,001` pts) and `66.25` (`86,401` pts).
  Lower-bounds rational `Psi_Z(y^u, y) / y^u` via Hildebrand + **Buthe (2018) Thm 2 (1.6)-(1.7)**
  (`[1423, 1e19]`) + **Dusart (2018) Thm 4.2** (`(1e19, y]`). `log2_V = 84.342809`, `Ra = 309.35`,
  `aI = 84.29 <= log2_V - 0.05`.
- **Layer 2 (Standard NFS/TNFS Heuristic):** Replaces `rho(u)` on Murphy-alpha-adjusted norms
  with Layer 1; no degree-48/12 prime-ideal error bound is claimed.

## 3. Orthogonal Architectural Cuts (Wave 1L)

1. **`K_DH_17` Fused 4-Op Per-Hit Owner Index (`kernels_v32.s:447`, `DW._aj = 5.7225`, `-3.042 mbit`):**
   Replaces `lsr x3,\i,#20; add x3,x2,x3,lsl #3` with single-instruction `add x3,x2,\i,lsr #17`
   followed by `ldadd x1,x0,[x3]; str \i,[x0]; tbnz x0,#14,.L1` (`34` ops / `8` hits = `4.25` ->
   `4.25*1.05 + 1.26 = 5.7225 Ir/hit`, `two_logs: 68.341050 -> 68.287217`).
   **Producer contract:** `\i = (owner_id << 20) | offset` with `0 <= offset < 2^17` (`128 KiB`
   sub-block, `(\i & 0xE0000) == 0`); `str \i,[x0]` stores full `\i` unmodified; deterministic
   `tbnz x0,#14,.L1` overflow guard retained. `audit_bn_cm.py` dynamically parses expanded
   `kernels_v32.s::seg_desc_sieve_hit8` and enforces `len(_kops)==34`, `add ,lsr #17 == 8`,
   exact 8-lane `add/ldadd/str/tbnz`, live `SB.Em`, and `DW._aj >= len(_kops)/8*1.05+1.26`.
2. **`W20_CB[429]` `K:1->2, R:53->73` (`desc_w2.py:15`, `-0.095 mbit` at `r7`, `-0.150 mbit` at `r6`):**
   `W20_CB[429] = (2,128,56,4,1,60,0,0,0,73,60,0,96)`, `CE >= 500` verified live, updated `sha256`
   pin `37df842d608f680d2b5c5a7be594973087e6ce72dae6970d44c357e7bcd0564c` in `audit_bn_cm.py`.
   *Memory-safety note:* `B4` `2^(k/8)` grid refinement (`-0.313 mbit`) was intentionally NOT
   shipped because it expanded `descent_bn254_v6` caches to `322.62 MiB` `VmHWM` (`268.14 MiB`
   even with caps), exceeding the `256 MiB` verifier limit; `B4` `2^(k/2)` keeps `VmHWM ~176 MiB`.
3. **`thm_a1_lb` Grid `M=12000, nb=8, um=(6.0, 7.2)` + `O(1)` Prefix Sums (`-1.584 mbit` vs `r5`):**
   Unconditional math tightening paired with `descent_bn254_v6.py::_C3p`, GC-safe `desc_w2.py::_lp`
   (cleared post-`M8`), bit-exact inlined `pt_pop.py::Fv`, and bounded caches (`aE=256, a4=256, BG=256`).
4. **`W22_G_CFGS_OPT` (`bins 9, 11, 13`):** `(4,4,3,10)`, `(3,3,3,10)`, `(3,3,2,8)` with fresh
   `4,160`-lat `w23_clat` (`sha16=38c32a5b3c37a04e`, `gm=0, fn=0`, `aI=84.29 <= 84.3428 - 0.05`).
5. **`W27v2-5pat` + `W27v3-LDE` + `c16` + `W28-LUT22` (`[40.5, 45.5]`, `nb=5`):**
   `W27S_DIRECT_SLAB` with 5 affine gap patterns (`p1/p2/p11/p12/p21`), zero dead `add #64` on `*e`,
   `clang -Werror` clean `add x12,x20,x1,lsl #4; str x4,[x12]` sentinel store (`x4` 64B-readable
   8B-aligned, `B >= -64*W_s`). `.Lw27s_crp`/`.Lw27s_neg` verified on all 7 shapes
   `(8,16,24,48,88,176,152)` (`12,263` hits, `0` OOB, `fi_b=15.75<=16.80, fc_b=21.0<=22.05,
   sc_b=10.5<=11.55`), `Q[B%W_s]` `83.16 KiB` RAM/class. `affine_bijection_ok=True` executes
   `_w27s_o4_strip_dispatch_asm` across all 8 shells (`_B0=(2*_Ws-1 if _da<0 else _Ws) if _NS>1 else 0`).
   Witness `sha16=eaaee8572554ad8e` (`7,800 B`, `Ra_live=309.0<=309.35<312.0`): `gm=0`,
   `pct_8d=80.38%`, `u3_ls64=2.98339<=2.9838`, `u3_nols64=3.46180<=3.4622`, `u3_nolse=5.24148<=5.2419`.
   *Inherited layout disclosure:* inherited unchanged from `v3300-slab8d` (`a930b947`),
   `stor_bound.py:69` (`Gk()`) builds 2D `(a_0, a_1)` slab nodes fixing `(a_2..a_5)` per node
   (`node_log2=63.9785`), while `v20_lat_b2.py::Fj` projects only 1D `a_0 // W_s` inside each node.
6. **`W21-Direct-Stub` + `W27_S4_CY_GBATCH_ON` + Forged `P51 CRT14`/`Pack14` + `W26-CRT` + `DW.I5 kA=12`:**
   `c6: 4->3`, `pp3i_pkt: 3->2`, `w25_a_dl3: 23.4819->22.4792`, `450.15<=450.20`, `15.075<=15.08`,
   `L<=24`, `kA=12`, zero `os.fork()`, conservative `Fv(450k, 600k)`.

## 4. Relation Collection, Filtering, Linear Algebra, Descent & Heuristics

- **OP:** `(lf, lg) = (66.0, 66.25)`, `exc = 0.00570`, `AR = 128`, `W = 18.5`, `h = 0.999101`,
  `exc_crit = 0.005688`, `stalls = False`.
- **Filtering (L2 Heuristic):** 11-scale `U = 2^25..2^35` C++ `w27_filtsim_z6` H3 ladder (`174` runs,
  `col_lost_dyn=0, kerr=0, beta=1.348, M_nc(2^35)=6.7424e-10 <= 7.80e-10`). Heuristic disclosures:
  smoothness independence across `(f, g)` norms, filtering/merge scaling beyond simulated `U`,
  descent independence across shells, bootstrap independence, and Block Wiedemann full rank over
  `F_r` are standard NFS/exTNFS Layer-2 heuristics.
- **LA & Descent:** Block Wiedemann `F_r` + `S_3` order-3 automorphism + sign folding
  (`la=61.932019, gen=55.795463, mem_1own=59.2738<64`). `boot_dp.py` 4,096 live lattices
  (`p_node_abort=0, p_repeat_loss<1e-10, cap=112`), H5/PGF/strict-`k=1` Boole-Wald IID DP.

## 5. Ledger (`log2 u`, Strict Outward `ceil9`, Synced to `declared.json`) & Flat-64 RAM

- **Per-Cell:** `4.639591` (`lat_b2=3.037181, rep_lo=0.899772, cof=0.430547, sz=0.194710, lll=0.077380`).
- **16 Ledger Rows:** collection=72.269094594 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.488359214 two_logs=68.287217393 canon=49.868777206 sm=60.248586051 misc=61.777081637 fb=61.018961780 split=63.671603791 gtree=59.931720687 log_reconstruct=45.960873672 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Aggregate:** `exp_run = 72.388633133`, `claim = 71.030182048` (`gate_K = 7194244577235879602`,
  `success = 0.999998`).
- **Flat-64 RAM (`< 2^64 B/node`, `W27_RA_SLAB=312 > 309.35=Ra`):**
  `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`, `bcoord=51.4507`,
  `machine_total=95.7349 < 100.0`.
- **Verification Scope & Reproducibility:**
  Pure-stdlib single-process `audit_bn_cm.py` covers `default` (all 16 rows, `SB.Em` kernels,
  witness spot-checks, `affine_bijection_ok`, FIX-U), `sensitivity`, `ablation`, `kernels`,
  `filtsim` (`e8`, `ht`), `hx`, `boot_dp`, and `pt`. All 32 track files are pure ASCII with
  zero external dependencies, zero absolute host paths, and zero `os.fork()`. All 9 `.s` files
  pass `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse -c -Werror -mgeneral-regs-only
  -ffixed-x18` (`desc=51528, pt=35908, v32=39788, boot=58097, cof=12382, dmr=45712, s4=55907,
  w23=30446, w27=22696 B`; `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc hits).
  `K_DH_17` is live-verified in `SB.Em` across 8 owners and offsets `{0, 64, 0x1fff8}` (exact
  `x2 + 8*owner_id` addressing and unmodified `str \i,[x0]` store), with deterministic overflow
  branching when cursor bit 14 (`0x4000`) is set, and bit-17 violation (`\i = 1<<17`) diverging
  to `x2 + 1`. Option `1b` (dropping `tbnz x0,#14,.L1`) is intentionally NOT claimed in `v3350-r7`
  because `stor_bound.py` does not declare a per-owner descent slab `n_owners` cap; deterministic
  `tbnz` preserves exact overflow safety.
  Single-process Linux x86 runs stay well below the `256 MiB` memory ceiling (`VmHWM ~175 MiB`).
  *(Legacy dict key names `clat_445_6625_*` inside `v20_lat_b2.py::Ev` compute at `PP.H6=45.5`.)*
