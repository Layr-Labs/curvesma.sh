# BN254 `bn254-pairing-inversion` v3350-r8 Proof

## 1. Curve, Tower, Cost Model & FIX-U

- **Curve (BN254):** `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`,
  seed `u = 4965661367192848881` (`0x44e992b44a6909f1`), `k = 12`, `log2(p^12) = 3048`.
- **Target & Verification:** Target task (`bn254-pairing-inversion`): given `z in G_T` of prime
  order `r`, output `(P_0, [k]Q_0)` with `e(P_0, [k]Q_0) = e(P_0, Q_0)^k = z` for fixed
  `P_0 in G_1`, `Q_0 in G_2`, `g_T = e(P_0, Q_0)`. Check fits in `verify <= 2^11.000001 u`.
- **Special-exTNFS Setup (`(6,2) MONIC_M1`):**
  - Base polynomial: `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`, Dedekind maximal
    order verified, `w_K = 2`). Galois group is `Gal = S_3` (`D_3`, order 6, fixing `Q(sqrt(-2))`
    via `j^3 = id`), NOT `C_6`. Factor-base and LA folding use only order-3 `j` and negation.
  - Pair: `f` (deg 48, `sup_nf < 448` bits) and `g` (deg 12, `sup_ng <= 512` bits).
- **Machine & Cost Model:** Scalar ARMv8.7-A + `FEAT_LS64` (`ld64b`/`st64b`) + `FEAT_LSE`
  (`staddb`/`ldadd`), `C = 20000` insns/`u`, `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc. Flat-64 RAM
  (`< 2^64 B/node`, total `< 2^100 B`). `nonuniform_advice_log2_bytes = 0`.
- **FIX-U Claim:** `71.026596980 u` (`"71026596980"/"1000000000"`, outward `ceil9`,
  `exp_run = 72.385048065`). Gate `gate_K = 7194244577235879602` (`p_gate = 0.39000078`,
  `p_run >= 0.999998`, `p_succ > 0.39`), `E[W] = log2(1 + p_gate * 2^exp_run) <= 71.026596980 u`.
- **Preprocessing is 72.385048065 log2 u (all one-target setup included).**
- **Deltas:** `-3.585 mbit` vs `r7`, `-6.777` vs `r6`, `-8.361` vs `r5`, `-59.840` vs `v3300-slab8d`.
- **Sensitivities:** `cz_minus_gamma = 71.268560`, `plain_dickman_rho = 71.119084`,
  `no_ls64_scalar = 71.151752`, `no_lse_scalar = 71.729436` (`exp_run`: `72.627011`, `72.477535`,
  `72.510204`, `73.087887`).
- **Leave-One-Out Ablations (all `rc=0`):**
  `W27_SLAB8D_off = 71.059897900` (`+33.301 mb`), `W27_S4_CY_GBATCH_off = 71.035767123` (`+9.170`),
  `W28_B2_off = 71.035130058` (`+8.533`), `W27_POOL4G_off = 71.028262720` (`+1.666`),
  `W26_CRT_off = 71.028157311` (`+1.560`), `W27_L1_256_off = 71.027997842` (`+1.401`),
  `W27_SZ_UNROLL_off = 71.026930080` (`+0.333`), `W27_DEADA_2M_off = 71.026636334` (`+0.039`),
  `ALL_W27_OFF = 71.073721914` (`+47.125 mb`).

## 2. Smoothness (Layer 1 Unconditional `M=12000` + Layer 2 NFS Heuristic)

- **Layer 1 (UNCONDITIONAL, `fd_bounds.py::thm_a1_lb()`):** Certified float64 `math.sumprod`
  lower-bound prover (`P0 = 10.54M`, `M = 12000`, `nb = 8`, `um = (6.0, 7.2)` for `66.0`/`66.25`,
  observed max queried `u = 5.999833 / 7.199667 (idx 71998/72000, 86396/86400, oob=0)`, `1e-300`
  fallback beyond) with dynamic Higham guard `gd = max(1e-11, (i + 16) * 2^-51)`, stride-4 bound
  `k4 = aq * (1 - 8 * 2^-51)` for `a - x4 >= M + 3`, `*(1 - 1e-12)` rounding, and prime-power check.
  Verified `0` entries above exact `stride=1` across `66.0` (`72,001` pts) and `66.25` (`86,401`).
  Lower-bounds rational `Psi_Z(y^u, y) / y^u` via Hildebrand + **Buthe (2018) Thm 2 (1.6)-(1.7)**
  (`[1423, 1e19]`) + **Dusart (2018) Thm 4.2** (`(1e19, y]`). `log2_V = 84.342809`, `Ra = 309.35`,
  `aI = 84.29 <= log2_V - 0.05`.
- **Layer 2 (NFS/TNFS Heuristic):** Replaces `rho(u)` on Murphy-alpha-adjusted norms with Layer 1;
  no degree-48/12 prime-ideal error bound is claimed.

## 3. Orthogonal Architectural Cuts (Wave 1M-R2)

1. **`K_DH_17_NOTBNZ` Fused 3-Op Index + Chernoff `128 KiB` Slab (`kernels_v32.s:447`, `-3.585 mb`):**
   Drops `tbnz x0,#14,.L1` using `add x3,x2,\i,lsr #17; ldadd x1,x0,[x3]; str \i,[x0]`
   (`26` ops / `8` hits = `3.25` ops/hit -> `3.25*1.05 + 1.26 + 0.02 = 4.6925 Ir/hit`,
   `two_logs: 68.287217 -> 68.224408`). Note: `.L1:` is an unused legacy label; the producer
   batching loop is outside the `.s` file. Reset billing: `20*1.05/2048 = 0.01025 <= 0.0200 Ir/hit`
   (`1.95x` cushion) per `<= 2048`-hit static prime-batch flush.
   **Contract & Rescaled Chernoff Proof (`stor_bound.Gd`, `fail_terms['desc_slab_overflow']`):**
   `x1=8`, `\i=(owner_id<<20)|offset`, `0<=offset<2^17` (`128 KiB`, `(\i&0xE0000)==0`),
   `slab_B=131072` (`128 KiB/owner`, `16384` 8B slots), `flush_mu<=2048`, `r_max=48` (full
   `deg(f)=48` correlation per rational prime `p>=2^17`; each degree-1 prime ideal hits a
   `128 KiB` 1D sub-block `<=1` time), `n_owners<=2^27` (`2^44 B/node = 16 TiB << 2^64`; with a
   `2^40` conservative node-count cap, `2^84 B` global in `machine_total=95.7354`). Setting
   `Z_p = Y_p / r_max in [0,1]` (`mu_z = 2048/48`, `cap_z = 16384/48`), multiplicative Chernoff
   `(-mu_z + cap_z * (1 + ln(mu_z / cap_z))) / ln(2)` gives `log2(p_flush) = -593.1151`,
   union-bounded over `2^81` flushes (`two_logs` hits `<=2^80.82`) for `log2(p_ovf) = -512.1151
   <= -50` (`p_ovf = 6.887e-155`), added to `fail_terms`. Note exact `p_ovf = 6.886513e-155`.
   *L2 disclosure:* distinct-prime independence across `p>=2^17` on `128 KiB` sub-blocks uses the
   standard NFS/TNFS CRT heuristic. `audit_bn_cm.py` enforces exact 8-lane expanded instructions,
   live `SB.Em` execution on 8 owners x `{0,64,0x1fff8}` plus bit-17 divergence, `DW._aj>=4.6925`,
   `Gd()` bounds (`slab_B==131072, hit_B==8, flush_mu==2048, r_max>=48, log2_p_ovf<=-50`), and
   `desc_slab_overflow <= 2^-50` in `fail_terms`.
2. **`W20_CB[429]` `K:1->2, R:53->73` (`desc_w2.py:15`):**
   `W20_CB[429] = (2,128,56,4,1,60,0,0,0,73,60,0,96)`, `CE >= 500` verified live (`-0.095 mbit` at
   `r7`, `-0.150 mbit` at `r6`), pinned `sha256=37df842d608f680d2b5c5a7be594973087e6ce72dae6970d44c357e7bcd0564c`.
   *Memory note:* `B4` `2^(k/8)` (`-0.313 mb`) was NOT shipped (`322.62 MiB` `VmHWM` > `256 MiB`
   verifier cap; `268.14 MiB` capped); `B4` `2^(k/2)` keeps `VmHWM ~175 MiB`.
3. **`thm_a1_lb` Grid `M=12000, nb=8, um=(6.0, 7.2)` + `O(1)` Prefix Sums (`-1.584 mb` vs `r5`):**
   Paired with `descent_bn254_v6.py::_C3p`, GC-safe `desc_w2.py::_lp`, inlined `pt_pop.py::Fv`,
   and bounded caches (`aE=256, a4=256, BG=256`).
4. **`W22_G_CFGS_OPT` (`bins 9, 11, 13`):** `(4,4,3,10)`, `(3,3,3,10)`, `(3,3,2,8)` with
   `4,160`-lat `w23_clat` (`sha16=38c32a5b3c37a04e`, `gm=0, fn=0`, `aI=84.29 <= 84.3428 - 0.05`).
5. **`W27v2-5pat` + `W27v3-LDE` + `c16` + `W28-LUT22` (`[40.5, 45.5]`, `nb=5`):**
   5 affine gap patterns (`p1/p2/p11/p12/p21`), no dead `add #64` on `*e`, `clang -Werror` clean
   `add x12,x20,x1,lsl #4; str x4,[x12]` sentinel (`x4` 64B-readable 8B-aligned, `B >= -64*W_s`).
   `.Lw27s_crp`/`.Lw27s_neg` verified on 7 shapes `(8,16,24,48,88,176,152)` (`12,263` hits, `0` OOB,
   `fi_b=15.75<=16.80, fc_b=21.0<=22.05, sc_b=10.5<=11.55`), `Q[B%W_s]` `83.16 KiB`/class.
   `affine_bijection_ok=True` executes `_w27s_o4_strip_dispatch_asm` across 8 shells. Witness
   `eaaee8572554ad8e` (`7,800 B`, `Ra=309.0<=309.35<312.0`): `gm=0`, `pct_8d=80.38%`,
   `u3_ls64=2.98339<=2.9838`, `u3_nols64=3.46180<=3.4622`, `u3_nolse=5.24148<=5.2419`.
   *Inherited layout disclosure:* inherited unchanged from `v3300-slab8d` (`a930b947`),
   `stor_bound.py:69` (`Gk()`) builds 2D `(a_0, a_1)` slab nodes fixing `(a_2..a_5)` per node
   (`node_log2=63.9785`), while `v20_lat_b2.py::Fj` projects only 1D `a_0 // W_s` inside each node.
6. **`W21-Direct-Stub` + `W27_S4_CY_GBATCH_ON` + `P51 CRT14`/`Pack14` + `W26-CRT` + `DW.I5 kA=12`:**
   `c6:4->3`, `pp3i_pkt:3->2`, `w25_a_dl3:22.4792`, `450.15<=450.20`, `15.075<=15.08`, `L<=24`,
   `kA=12`, zero `os.fork()`, conservative `Fv(450k, 600k)`.

## 4. Collection, Filtering, Linear Algebra, Descent & Heuristics

- **OP:** `(lf, lg) = (66.0, 66.25)`, `exc = 0.00570`, `AR = 128`, `W = 18.5`, `h = 0.999101`,
  `exc_crit = 0.005688`, `stalls = False`.
- **Filtering (L2):** 11-scale `U = 2^25..2^35` `w27_filtsim_z6` H3 ladder (`174` runs,
  `col_lost_dyn=0, kerr=0, beta=1.348, M_nc(2^35)=6.7424e-10 <= 7.80e-10`). L2 heuristic
  disclosures: smoothness independence across `(f, g)` norms, merge scaling past simulated `U`,
  descent independence across shells, bootstrap independence, and Block Wiedemann full rank over
  `F_r` are standard NFS/exTNFS Layer-2 heuristics.
- **LA & Descent:** Block Wiedemann `F_r` + `S_3` order-3 + sign folding (`la=61.932019`,
  `gen=55.795463`, `mem_1own=59.2738<64`). `boot_dp.py` 4,096 live lattices (`p_node_abort=0`,
  `p_repeat_loss<1e-10`, `cap=112`), H5/PGF/strict-`k=1` Boole-Wald IID DP.

## 5. Ledger (`log2 u`, Outward `ceil9`, Synced) & Flat-64 RAM

- **Per-Cell:** `4.639591` (`lat_b2=3.037181, rep_lo=0.899772, cof=0.430547, sz=0.194710, lll=0.077380`).
- **16 Ledger Rows:** collection=72.269094594 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.488359214 two_logs=68.224407722 canon=49.868777206 sm=60.248586051 misc=61.777081637 fb=61.018961780 split=63.671603791 gtree=59.931720687 log_reconstruct=45.960873672 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Aggregate:** `exp_run = 72.385048065`, `claim = 71.026596980` (`gate_K = 7194244577235879602`,
  `success = 0.999998`, `desc_slab_overflow = 6.887e-155`).
- **Flat-64 RAM (`< 2^64 B/node`, `W27_RA_SLAB=312 > 309.35=Ra`):**
  `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`, `bcoord=51.4507`,
  `desc_slab=44.0`, `machine_total=95.7354 < 100.0` (with `2^40` conservative node cap).
- **Reproducibility:** Pure-stdlib single-process `audit_bn_cm.py` verifies `default`,
  `sensitivity`, `ablation`, `kernels`, `filtsim` (`e8`, `ht`), `hx`, `boot_dp`, `pt`, plus
  exact 16-row `proof.md` sync and pure 7-bit ASCII across `.py/.md/.s/.json`. Zero external
  deps, zero host paths, zero `os.fork()`. All 9 `.s` files pass `clang -target aarch64-linux-gnu
  -march=armv8.7-a+ls64+lse -c -Werror -mgeneral-regs-only -ffixed-x18` (`desc=51528, pt=35908,
  v32=39772, boot=58097, cof=12382, dmr=45712, s4=55907, w23=30446, w27=22696 B`; `0` SIMD/FP/
  SVE/x18/ADRP/GOT/PLT/libc). Linux x86 `VmHWM ~175 MiB < 256 MiB`.
  *(Legacy keys `clat_445_6625_*` in `v20_lat_b2.py::Ev` compute at `PP.H6=45.5`.)*
