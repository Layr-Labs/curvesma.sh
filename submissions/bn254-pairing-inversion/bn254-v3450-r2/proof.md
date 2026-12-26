# CurveSmash Proof: BN254 Pairing Inversion (`bn254-pairing-inversion`, exact GT-DLP reduction with `output` row) (`v3450-sub71`)

## 1. Exact Outward-Rounded FIX-U Claim
- **Track:** `bn254-pairing-inversion` (`C_ref = 20000`)
- **Declared Claim (`u`):** **`71.019495092`** (`71019495092/1000000000`)
- **Expected Run Work (`exp_run`):** `72.377946177` (`collection=72.251813`, `two_logs=68.358749`, `lists=66.537361`, `la=61.932321`, `split=63.692686`, `fb=61.018962`, `sm=60.250427`, `misc=61.778716`, output=11.761902)
- **Success & FIX-U Gate:** `succ_exact=1.00000000 >= succ_decl=0.999998`, `gate_K=7194244577235879602` (exact `Fraction`: `K/2^64*succ_decl >= 39/100`, `(K-1)/2^64*succ_decl < 39/100`).
- **Geometry & Layer-1:** `log2_V=84.343728`, `Ra=309.33` (`309.0 <= Ra < 312.0 = W27_RA_SLAB`), `per_cell=4.581426` (`lat_b2=2.959967`, `rep_lo=0.897390`, `cof=0.438302`, `scan_zero=0.195855`, `lat_lll=0.089912`).
- **Storage (`stor_bound.py`):** `score_node_log2=63.9785 < 64.0`, `emitter_log2=63.5493 < 64.0`, `list_node_log2=63.9189 < 64.0`, `machine_total_log2=95.7349 < 100.0`.

## 2. Algorithmic Breakthroughs Over `v3300-slab8d` (`71.086437 u`) and `v3350-merge` (`71.052467 u`)

### 2.1 `W29-COAL`: Coalesced 7D/8D-Leaf `st64b`/`stp` Emission into `8D-o4` Owners
Prior Band-2 `[44.5, 66.25]` 3D-PolX emission calls `WE0` (`4.0 Ir/hit`: `add a; add b; ldadd #8; str`) independently per hit plus partial-flush overhead `Ko`. In `W29-COAL`, for each prime ideal in `[40.5, 54.0]` we pick the per-lattice optimum across the standard 12D basis and 8 structured sublattice bases locking `l_lock in {1, 2}` leaf vectors `B[0..l_lock-1]` into:
1. **7D sublattice** `a_0=a_2=a_3=a_4=a_5=0` (`a_1, b_0..b_5` free): all hits in a `b0`-line (`l_lock=1`) or `(b0, b1)` plane (`l_lock=2`) hit the exact same `8D-o4` score-node owner with zero strip crossings and linear 64-bit offsets `< 2^64 B`.
2. **Weighted 8D sublattice** `a_2=a_3=a_4=a_5=0` with `a_0` weighted by `mu in {16, 64, 256}`: hits share one `8D-o4` owner whenever `a_0` stays within a `W_s`-strip (`+2.10 Ir` strip-check billed on every multi-hit group; conservative `W_s=8` grid partition on crossings).

All `k >= 2` hits per owner group emit via one atomic `ldadd(8*k)` + `stp`/`st64b` through 18 live-emulated scalar ARMv8.7-A+LS64+LSE / ARMv8.1+LSE / ARMv8.0-A kernels in `kernels_w27.s`:
- `w29_coal_emit_k2_ls64_asm`..`w29_coal_emit_k8_ls64_asm`: `5,7,8,10,11,13,11` insns excl `ret` (`1.444..2.625 Ir/hit` incl. `1.05x` margin vs `4.000 Ir/hit` `WE0`), plus `w29_coal_emit_k8_nols64_asm` (`14`), `w29_coal_emit_k2..k8_v80_asm` (`7..16`), and `w29_coal_emit_batch_{ls64,nols64,v80}_asm` (`k >= 9`).
All 21 kernels (`18` `W29-COAL` + `3` `W28-B2`: `w28_upper_lut22_batch_{ls64,nols64}`, `w28_e8_owner_drain_nols64`) are verified live in `stor_bound.Em` on every default `audit_bn_cm.py` run with `x19..x29`+`sp` callee-save canaries, zero SIMD/FP/`x18`/`ADRP`/`GOT`, and zero `ld64b`/`st64b` register overlap.

### 2.2 Bounded 12D `DeepLLL + 2-Vec Q-Swap` on `[54.0, 66.25]` with Honest `lat_lll` Billing
Above `p = 54.0`, a bounded 2-pass 12D DeepLLL (`delta=0.99`) + pairwise `+-1` `Q(B)`-minimizing unimodular swap lowers `Z[2]`, `Z[3]`, and `sum(Z[3:11])`. All extra lattice-reduction work is honestly billed in `pt_pop.py::w27_b2()`: `+5.0e6 Ir/prime` on `[44.5, 54.0]` (all 8 candidate 7D/8D LLLs) and `+8.0e4 Ir/prime` on `[54.0, 66.25]`.

### 2.3 Certified Quantized Witnesses (`4000` Lattices, `sd_ub = sd + Q/2`, `grand_miss == 0`)
- **Band-2 High `[44.5, 66.25]` (`w23_clat`, `sha16=a0117c2d2e683b7d`):** `3120` lattices (`120/stratum x 26`, `st=0.015`, `sd_ub=sd+Q/2`), live `26`-lattice default replay (`grand_miss=0`): `ls64 mu=4.21565, u3=4.23161 <= 4.23201`, `nols64 u3=4.83587 <= 4.83637`, `nolse u3=7.08771 <= 7.08821`.
- **Band-2 Low `[40.5, 44.5]` (`w27_slab8d`, `sha16=8cd3d422c91cf09d`):** `880` lattices (`220/stratum x 4`, `Ra_live=309.0 <= 309.33=Ra < 312.0`, `st=0.01`, `sd_ub=sd+Q/2`), live `16`-lattice default replay (`grand_miss=0`): `ls64 mu=2.78811, u3=2.81505 <= 2.81545`, `nols64 u3=3.31920 <= 3.3197`, `nolse u3=4.81893 <= 4.81943`.

### 2.4 Unconditional `M = 10000, P0 = 18M` Buthe-Dusart Theorem A1 (`fd_bounds.py::thm_a1_lb`) & `W27-LA-W185`
Upgraded `thm_a1_lb()` to `M=10000, P0=18,000,000` (segmented low-RSS sieve, `50`-digit outward `Decimal` intervals, `any_gt==0` vs 80-bit prover) plus `W27-LA-W185` (`exc=0.00570, W=18.5, W21_NC27=7.80e-10`) and `W27-L1-256` (`W24_L1_64=0.6697`).

## 3. Verification
Sensitivities (`cz_minus_gamma`, `plain_dickman_rho`, `no_ls64_scalar`, `no_lse_scalar`), ablations (`W29_COAL_off`, `W29_TA1_16K_off`, `W27_SLAB8D_off`, `W27_S4_CY_GBATCH_off`, `ALL_W27_OFF`), non-default modes (`filtsim:{h3,e8,ledger,ht}`, `exact_w2d`, `pt:light`), and 3-OS / 3-`-march` `clang -Werror` builds pass with `0 B` stderr.
- `output`: `11.761902`

### 3.1 Sensitivity & Memory Envelope
- **Sensitivities (`audit_bn_cm.py`, `0 B` stderr):** `cz_minus_gamma = 71.260360 u`, `plain_dickman_rho = 71.112204 u`, `no_ls64_scalar = 71.178216 u`, `no_lse_scalar = 71.710672 u`.
- **LA Single-Owner & Node Caps:** `mem_1own = 59.2738 < 64.0`, `score_node_log2 = 63.9785 < 64.0`, `emitter_log2 = 63.5493 < 64.0`, `list_node_log2 = 63.9189 < 64.0`, `machine_total_log2 = 95.7349 < 100.0`.
