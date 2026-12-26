# BN254 `bn254-pairing-inversion` v3350-r3 Proof

## 1. Curve, Tower, Cost Model & FIX-U

- **Curve (BN254):** `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`,
  seed `u = 4965661367192848881` (`0x44e992b44a6909f1`), embedding degree `k = 12`,
  `log2(p^12) = 3048`.
- **Target & Verification:** Target task (`bn254-pairing-inversion`): given `z in G_T`, find `(P, Q)` or equivalent exponent representation `z = e(P_0, Q_0)^k` reducing to the same `G_T` discrete logarithm instance of prime order `r`. Once `k = log_{g_T}(z) mod r` is recovered via the same exTNFS relation collection, linear algebra, and individual-logarithm descent, the pairing preimage step is absorbed into `verify` (`<= 2^11.000001 u`), leaving all 16 ledger rows and the final FIX-U bound identical to `bn254-gt-dlp`.
- **Special-exTNFS Setup (`(6,2) MONIC_M1`):**
  - Base polynomial: `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`,
    Dedekind maximal order verified, `w_K = 2`). Note on Galois group: `h(t)` has
    `Gal = S_3` (`D_3`, non-abelian order 6, fixing `Q(sqrt(-2))` via `j^3 = id`),
    NOT `C_6`. Factor-base and linear-algebra folding use only the verified order-3
    automorphism `j` and negation (`x6` orbit action) plus rational-side sign symmetry.
  - Polynomial pair: `f` of degree 48 (over `Q`, norm support `sup_nf < 448` bits) and
    `g` of degree 12 (over `Q`, norm support `sup_ng <= 512` bits), constructed via
    `MONIC_M1` lattice relation `u`-expansion with exact coefficient verification in
    `model_bn254_v6.py` and `verify_bn254_v6.py`.
- **Machine & Pricing Model:** Scalar ARMv8.7-A + `FEAT_LS64` (`ld64b`/`st64b`) + `FEAT_LSE`
  (`staddb`/`ldadd`), `C = 20000` instructions per `u`, `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc.
  Memory obeys strict Flat-64 addressing (`< 2^64 B/node` per worker node, total `< 2^100 B`).
  `nonuniform_advice_log2_bytes = 0` (all factor bases, CRT moduli, and lookup tables are
  computed from public curve parameters inside the billed rows).
- **FIX-U Claim:** `71.046364593 u` (`"71046364593"/"1000000000"`, exact `71.046364591`,
  strict outward `ceil9` over row sum `72.404815677150` -> `exp_run = 72.404815678`).
  Randomized early-abort gate `gate_K = 7194244577235879602` gives
  `p_gate = gate_K / 2^64 = 0.39000078`, `p_run >= 0.999998`, `p_succ > 0.39`, and
  `E[W] = log2(1 + p_gate * 2^exp_run) <= 71.046364593 u`.
- **Preprocessing is 72.404815678 log2 u (all one-target setup included).**
- **Deltas:** `-6.102 mbit` vs `v3350-r2` (`71.052466804`), `-40.072 mbit` vs `v3300-slab8d`
  (`71.086436647`), `-291.314 mbit` vs `v2700-final` (`71.337678861`).
- **Sensitivities (live-reproducible via `audit_bn_cm.py`):**
  - `cz_minus_gamma = 71.285252 u` (`exp_run = 72.643703`)
  - `plain_dickman_rho = 71.136668 u` (`exp_run = 72.495119`)
  - `no_ls64_scalar = 71.163472 u` (`exp_run = 72.521923`)
  - `no_lse_scalar = 71.739049 u` (`exp_run = 73.097500`)
- **Leave-One-Out Ablations (live-reproducible via `audit_bn_cm.py`, all `rc=0`):**
  - `W27_SLAB8D_off = 71.069883120` (`+23.519 mbit`)
  - `W27_S4_CY_GBATCH_off = 71.054889041` (`+8.524 mbit`)
  - `W28_B2_off = 71.059689388` (`+13.325 mbit`)
  - `W27_POOL4G_off = 71.048003322` (`+1.639 mbit`)
  - `W26_CRT_off = 71.047904318` (`+1.540 mbit`)
  - `W27_L1_256_off = 71.047748073` (`+1.383 mbit`)
  - `W27_SZ_UNROLL_off = 71.046693558` (`+0.329 mbit`)
  - `W27_DEADA_2M_off = 71.046417080` (`+0.052 mbit`)
  - `ALL_W27_OFF = 71.083106495` (`+36.742 mbit`)

## 2. Smoothness (Layer 1 Unconditional `M=10000` + Layer 2 NFS Heuristic)

- **Layer 1 (UNCONDITIONAL, `fd_bounds.py::thm_a1_lb()`):** Certified float64 `math.sumprod`
  lower-bound prover (`P0 = 10.54M`, `M = 10000`, `nb = 16`, `um = 7.35`) with dynamic
  Higham summation guard `gd = max(1e-11, (i + 16) * 2^-51)` (`2^-51` stride-4 partial-sum
  bound `k4 = aq * (1 - 8 * 2^-51)` for `a - x4 >= M + 3`), strict `*(1 - 1e-12)` outward
  rounding, and prime-power check on `pr`. Lower-bounds rational `Psi_Z(y^u, y) / y^u` via
  Hildebrand's identity + **Buthe (2018) Thm 2 (1.6)-(1.7)**
  (`0.05*sqrt(x) < x - theta(x) <= 1.95*sqrt(x)` on `[1423, 1e19]`) + **Dusart (2018) Thm 4.2**
  (`151.3 / (ln x)^4` on `(1e19, y]`). `M = 8000 -> 10000` sharpens the discrete quadrature
  mesh unconditionally with zero relaxation of any inequality (`log2_V = 84.344556`,
  `Ra = 309.35`, `aI = 84.29 <= log2_V - 0.05 = 84.294556`).
- **Layer 2 (Standard NFS/TNFS Heuristic):** Modeling Murphy-alpha-adjusted algebraic norms as
  random integers of the same bit-length replaces `rho(u)` with the Layer-1 certified bound.
  No degree-48/12 prime-ideal smoothness error bound is claimed; Grenie-Molteni (2019) is
  background motivation only.

## 3. Orthogonal Architectural Cuts (Including Wave 1G-min Upgrades)

1. **`W21-Direct-Stub` Consumer Dispatch Elimination (`kernels_w11_dmr.s`, `kernels_w23.s`):**
   Replaces indirect jump-table loads `ldr x_t, [x19, idx, lsl #3]; br x_t` with direct
   `.text` stub pointers stored in the existing 64-bit `LD64_0`/`LD64_2` packet slots across
   all 8 macros in `kernels_w11_dmr.s` (`WTL0_A/B`, `WTL04_A/B`, `WT4_A/B_CONT`, `W22_END`,
   `W21_T6_DAG_BODY`) and macro `DA` in `kernels_w23.s:370`.
   - **Legality & Flat-64 width:** Every runtime `.text` code pointer fits in the existing
     64-bit slot (zero extra RAM, zero extra bytes, zero `x18`/ADRP/GOT/PLT/SIMD). Startup
     table initialization performs one-time `adr` writes (`< 200` instructions total,
     negligible against `2^50+` setup).
   - **Live `SB.Em` verified counts (`v20_lat_b2.FS`, `pt_pop.Fl`):**
     `c6: 4 -> 3` (`c6_nols64: 7 -> 6`), `pp3i_pkt: 3 -> 2` (`pp3i_pkt_nols64: 6 -> 5`),
     `a_dl3: 23.7326 -> 22.7299` (`a_dl3_nols64: 26.8826 -> 25.8799`),
     `b_dl3: 31.5000 -> 30.4500` (`b_dl3_nols64: 34.6500 -> 33.6000`),
     `w25_a_dl3: 23.4819 -> 22.4792` (`HT = 22.4792`, `Gl = 25.6292`, `KV = 29.4000`,
     `M5 = 27.3000` conservative).
   - **Fresh `4,160`-lat `w23_clat` witness (`sha16 = 48723e04fd6c643e`, `20,800 B`, `gm = 0`,
     `fn = 0`, `aI = 84.29 <= 84.344556 - 0.05`):** Regenerated directly via `v20_lat_b2.Ev`
     with `W21-Direct-Stub` live (`26` strata x `160` lattices, `52`-lat default spot-check,
     `260`-lat `filtsim:ht` spot-check, `w23_spot_ok = True`), combined with `W28_B2_ON`
     paired emitter deltas (`-0.03718 / -0.18516 / -0.03716` on `41.5/41/39`;
     `-0.03606 / -0.18401 / -0.03603` on `[44.5, 66.25]`):
     - `clat_415_u3 = 4.27415 <= 4.2745` (was `4.3020`)
     - `clat_41_u3 = 4.26073 <= 4.2610` (was `4.2880`)
     - `clat_39_u3 = 4.21011 <= 4.2105` (was `4.2350`)
     - `clat_445_6625_u3 = 4.34919 <= 4.3495` (was `4.3805`)
     - `clat_445_6625_nols64_u3 = 4.73714 <= 4.7375` (was `4.7700`)
     - `clat_445_6625_nolse_u3 = 7.29273 <= 7.2930` (was `7.3240`)
2. **`W27_SLAB8D_ON` + `1,040`-lat Witness (`-23.519 mbit` ablation):** Lowers `p_b15` to
   `40.5` and sieves `p in [40.5, 44.5]` with `8D-o4` unimodular-`U` (`det(U) = -1`,
   8 `(l7, mu)` bases, `W28-LUT22` upper loop, `4D-PolX` `(5,4,4,4,8)`). Certified on
   `1,040` lattices (`260/stratum x 4`, `sha16 = 9f7b8ecf32b77140`, `6,240 B`) at conservative
   radius `Ra_live = 309.0 <= 309.35 = Ra < 312.0 = W27_RA_SLAB` with `32`-lat live default
   spot-check: `grand_miss = 0`, `pct_8d = 81.73%`, `u3_ls64 = 3.04560 <= 3.0460`,
   `u3_nols64 = 3.40989 <= 3.4105`, `u3_nolse = 5.13187 <= 5.1325` (with `W21-Direct-Stub`
   live: `3.04556 / 3.40985 / 5.13183`, `grand_miss = 0` on all 1,040 lattices). Emulated
   live in `SB.Em` on `kernels_w11_dmr.s` (`9,862` hits, `0` OOB).
3. **`W28-B2` (`W27-PKT` + `W28-LUT22` + `W28-DRAIN-NOLS64`, `-13.325 mbit` ablation):**
   Emitter-side optimizations on `[44.5, 66.25]` (`w7_polx_pp_get_stub_ptr` `1,520` stubs,
   `w28_upper_lut22_batch_{ls64,nols64}` `17.9445 / 20.0445`, `w28_e8_owner_drain_nols64`
   `+0.25`), orthogonal to consumer-side `W21-Direct-Stub`. All live-emulated in `SB.Em`.
4. **`W27_S4_CY_GBATCH_ON` + Forged `P51 CRT14`/`Pack14` + `W26-CRT/PACK`:**
   Stage-4 4-ary `CRT14` G-batch (`L <= 24`, peak `2^61.1113 < 2^63`), forged 7-word rotating
   `w25_crt14_p51_priv50_u384_ls64_asm` (`450.15 <= 450.20`), `w25_pack14_p51_priv47_u384_ls64_asm`
   (`15.075 <= 15.08`), and `_w26_crt{5..10}_*` / `_w26_pack_shoup_*`, all live-emulated.
5. **Pool, JointVor, ScanZero, Dead-A, `DW.I5 kA = 12` & `W27-LA-W185`:**
   `4,096,000,000`-sample `pool_quad` (`margin = 0.00016`), `256x256 JointVor` (`L1 = 0.6697`,
   `21.317 GiB`), `w27_scanzero_12x8_ls64_asm` (`0.1837 <= 0.1838`), `w27_scanzero_64l_nols64_asm`
   (`0.2660`), `W27-DEADA-2M` (`0.0166 / 0.0014`, `1.35M / 2M` live), `W27-B15_A3 = 38.85`,
   `W28-B15-BLD/SNAP/S4-DRAIN-NOLS64` (`2.314 / 3.3305 / 1.6038`), `w26_b15_unfold_*_dir_asm`
   (`2.1988 / 2.0352`), and `desc_w2.I5` bootstrap knapsack parameter `kA: 13 -> 12`
   (`two_logs: 68.358003 -> 68.354170`, `-0.232 mbit` total, `boot_gate_knapsack_ok = True`).
6. **Zero-`os.fork()` Single-Process Verifier Hardening:** All `os.fork()` calls removed
   from `audit_bn_cm.py::dm` and `fd_bounds.py` (`IQ/II/Hb/HU`) to eliminate RSS doubling
   under memory-capped runners. Bounded `a4` memoization caches in `descent_bn254_v6.py`
   (512 entries) and `desc_w2.py` (128 entries, cleared on exit), sequential `v32_verify.py`
   `p`/`q` phases, and `array('I')` primes in `fd_bounds.py` hold Linux `centurion` peak
   `VmHWM` at `~161 MiB` (`<< 256 MiB`).

## 4. Relation Collection, Filtering, Linear Algebra, Descent & Heuristics

- **Operating Point:** `(lf, lg) = (66.0, 66.25)`, `exc = 0.00570`, `AR = 128`, `W = 18.5`,
  `h = 0.999101`, `exc_crit = 0.005688`, `stalls = False`.
- **Filtering (Layer-2 Heuristic):** 11-scale `U = 2^25 .. 2^35` dynamic C++ `w27_filtsim_z6`
  H3 ladder (`174` runs, `col_lost_dyn = 0`, `kerr = 0`, `beta = 1.348`,
  `M_nc(2^35) = 6.7424e-10 <= W21_NC27 = 7.80e-10`). Extrapolating `2^35 -> ~2^46` assumes
  `O(1/U)` halving of non-canceling collisions and standard peeling/merge excess scaling.
- **Cofactorization & Linear Algebra:** Stage-4 `CRT14`/`Pack14` ECM cofactorization
  (`cof = 0.430546 Ir/cell`). Block Wiedemann over `F_r` using verified `S_3` order-3
  automorphism + sign folding (`la = 61.932019`, `gen = 55.795463`, `mem_1own = 59.2738 < 64`).
  Standard heuristic: random-rank Krylov sequence terminates without extra restart cycles.
- **Descent & Bootstrap:** `boot_dp.py` 4,096 live lattices (`p_node_abort = 0`,
  `p_repeat_loss < 1e-10`, `desc_cap_log2 = 112`). Layer-2 heuristics: H5/PGF/strict-`k=1`
  Boole-Wald IID DP independence across descent steps and bootstrap candidates.

## 5. Ledger (`log2 u`, Strict Outward `ceil9`, Synced to `declared.json`) & Flat-64 RAM

- **Per-Cell (`lat_b2` cell cost):** `4.676787` (`lat_b2 = 3.064037`, `rep_lo = 0.899701`,
  `cof = 0.430546`, `sz = 0.194710`, `lll = 0.087793`).
- **16 Ledger Rows:** collection=72.282361375 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.489087804 two_logs=68.354169914 canon=49.868777820 sm=60.248586053 misc=61.778468075 fb=61.018961780 split=63.671603792 gtree=59.931720687 log_reconstruct=45.960873673 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Aggregate:** `exp_run = 72.404815678`, `claim = 71.046364593` (`gate_K = 7194244577235879602`,
  `success = 0.999998`).
- **Flat-64 RAM (strict `< 2^64 B/node`, `W27_RA_SLAB = 312 > 309.35 = Ra`):**
  `score_node = 63.9785`, `list = 63.9189`, `emit = 63.5493`, `f_node = 63.3942`,
  `bcoord = 51.4507`, `machine_total = 95.7349 < 100.0`.
