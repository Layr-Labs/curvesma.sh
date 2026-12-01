# bn254-pairing-inversion: Scalar ARMv8.7-A +ls64 C47 1-Plane In-Place `a_tab` Cursor, Period-9 `RTOWER` `32 KiB` Skewed `emit9`, `128x` `lat_apply`, `42.0` Shoup NTT, `p_cut = 39.0`, 2-Gate Progressive Boot ECM & Sigma-Derived Band-1c Lists on MONIC_M1 C6 STNFS: Expected Work <= 2^81.617181533 Units

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g = e(P_0, Q_0)` of prime order `r`); recover `x in [0, r - 1]` with `g^x = z` via (6,2) STNFS and output `(P_0, [x]Q_0)` in `G_1 x G_2` (`<= 5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified by `e(P_0, Q) == z` via complete optimal Ate pairing verification `<= 40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Score unit: `C = 20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd = 0`); four architectural scalar GPR atomic instructions are disclosed and priced at `1` Ir each: `STADDB`, `LDADD` (`FEAT_LSE`), and optional ARMv8.7-A `FEAT_LS64` `LD64B`/`ST64B` (64B atomic load/store across 8 scalar GPRs `Xt..Xt+7`, even `t <= 22`, `Xn not in Xt..Xt+7`, `Xn % 64 == 0`; unified LS64-capable Normal Non-Cacheable memory region; `1` Ir per `LD64B`/`ST64B` is an explicit exploratory-v1 ISA-extension modelling assumption). No NEON/SVE, DC ZVA, fp64, TABM, external C, routers, or `x18`; every cross-node byte and flush is charged (`STORAGE.md` §2); `p_num = 0`. Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md`, proof.md §11 and pure-Python stdlib `audit_bn_cm.py` (`36/36` default checks; `part="sigma"`, `"kernels"`, `"pt"`, `"sensitivity"`, `"ablation"`, `"descbk"`, `"diagnostics"`, `"boot_evidence"`, `"dag_survivors"`). Analytic, exploratory claim. Direct base: `bn254-c6-v51-inpl9` (`f4e9143e`, built on `bn254-c6-v48-c47-rpn` `cbb9829e`); the 2-gate progressive boot ECM is ported from `bn254-c6-v50-boot2gate-pi` (`0fcb1198`); parent package `bn254-c6-v53-inpl9-boot2gate-pi` (`cbfc03c9`). No prior verdict, status, or score is a premise.

**Package (`bn254-c6-v54-sigmalite-pi`, claim `2^{81.617181533}`):** the `v53` package plus one lever, SIGMA-LITE (proof.md §11, switch `SIGMA_ON`): of the three Band-1c lists of each `sigma`-orbit of degree-one ideals only one is built; the other two are derived from it word for word by the payload permutation `PI_TAB` (`kernels_sigma.s`, `1.75` Ir/word) in the parent's Band-1c format, read by the parent's unchanged row path (`lists <= 2^{77.456541595}`; `SIGMA_off` reproduces the parent `cbfc03c9`'s declared claim and every declared row, as provenance). The `v53` core: Deterministic Stage-1/2 upgrades with unchanged Stage-3 (`RANK-BRIDGE.md`) and Stage-4 `BA=2.0, D2=2.0` plus a 2-gate progressive boot ECM filter (`ADAPTIVE.md` §4): (1) 1-plane `C[a]` + in-place `8 B` `a_tab` cursor + `8 B` `B_TAB` (`E_0<=13.299` EiB incl. the `2^{55}` B `PI_TAB` master); (2) Period-9 `RTOWER` (`x10=E3CUR`, `PRICE_CAND=27`) + `32 KiB` skewed `emit9` + `128x` `lat_apply` (`C_LAT_LEAF=5.642`, `lat_b2=2.883890`); (3) Band-1 `p_cut=39.0`; (4) Hoisted Shoup NTT `42.0*n*k` (`cof=0.461871`, RAM `<=2^{98.7557}` B); (5) 2-gate progressive boot ECM (`BOOT_2GATE_ON`, `b_mid = 146.0`, `tau2 = 500`, `two_logs<=2^{77.042541552}`; `BOOT_2GATE_off` gives `81.642701642`), with the descent pair-setup count bounded by Dusart's explicit prime-count inequality (§4).

## 1. Tower, Exact Algebra, and Joint-Voronoi Geometry

BN254: `u = 4965661367192848881 = 3*13*29*983*11003*405928799`, `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1` (254b), `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1` (254b, `6 | r - 1`, `ord_r(p) = 12`, `gcd(r, p^6 - 1) = 1`). Input-to-tower map (`F_p[W]/(W^{12}-18W^6+82) -> F_p[y]/(h(y))[t]/(t^2+(u+1)w+2)`) via 1 degree-12 Las Vegas Cantor-Zassenhaus root (`<= 2^{30}` Ir, paid in `chi_setup <= 2^{65.712288}` u). Totally complex `C_6` tower `K_h = Q[y]/(h(y))` with `h(y) = y^6 - 2y^5 + y^4 + 2y^3 - 4y + 3` (`H_COEFFS = [3,-4,0,2,1,-2,1]`, `0` real roots), `w = -y^5 + y^4 - y^2 - 2y` (`W_COEFFS = [0,-2,-1,0,1,-1]`, `norm_w = 216`, `sigma(w) == w`), `tau = Frob^{10}`. `MONIC_M1`: monic even degree-8 `f_{M1}(x) = x^8 + (8 + 5w)x^6 + (30 + 6w)x^4 + (-4 - 7w)x^2 + (-5 - 2w)` (`F_REC_COEFFS`, `CONTENT_BITS = 0.0`, `norm_f_lead = 1`, `norm_f_const = 729`, degree 48 over `Q`, totally complex `r_2 = 24`, splits `[2,2,2,2]` over all 6 CRT components of `h mod r`, `epsilon_f = r^2 - 1`), and `g_{M1}(a, b) = ((u+1)w + 2)a^2 + b^2` (degree 12 over `Q`, totally complex `r_2 = 6`, splits `[1,1]` over all 6 CRT components, `epsilon_g = r - 1`, `gcd(N((u+1)w+2), r) = 1`). All verified live in `verify_tower_algebra_and_crt` (`tower_ok = True`), exact-integer `G` (`verify_exhaustive_fd`, `min_lo = +0.449890`, `eps_G_hi = 2.588e-5`, `unit_index1_proved = True`), and `stor_bound.py`.

## 2. Stage-1 & Stage-2: C47 One-Row-Per-Score-Node Two-Tier Sieve, Constant `b_init(a)` Proof & `B_coord` Stage-B

- Coupled truncated ellipsoid `E_{12,trunc} = {Q(a)+Q(b) <= 1, Q(a) <= 17/20, Q(b) <= 17/20} cap JointVor` on the 2,000,000-active exact-HNF `MONIC_M1` pool (`log2_V = 94.889840 <= 94.8905`, `B_f = B_g = 2^{61.50}`, `P_min = 24`, `sl = 112.6`, `U' = 2^{54.536293}`, target `0.72*U'`, `+0.005` b `> 3.78*SE`, `R_a = 568.83`, `R_{b,GA} = 755.49`, `V_b = 2^{51.2245}`, `N_a = 2^{47.1830}`, `N_5 = 2^{39.1444}`, `L_b = 262.96`, `L_max = 535.69`, `sup log2|N_f| = 421.92 < 448`, `sup log2|N_g| = 477.18 <= 478.0 < 512`).
- **Exact AM-GM + Weierstrass Proof of Constant-Per-Row `b_init(a)` (`v32_verify.py::EV`):** Because `K_h` is totally complex with `3` conjugate pairs `sigma_0, sigma_1, sigma_2`, the certified `S`-invariant Gram form satisfies `a^T G_A a = c_0 sum_{j=0}^2 |sigma_j(a)|^2` (`c_0 = G_A[0,0]/3 = 1.277886`, verified to `eps_G < 3e-5`). On `E_a(0.855)`, `sum_{j=0}^2 |sigma_j(a)|^2 <= S_a <= 218,920`, and on `E_b(0.855)`, `sum_{j=0}^2 |sigma_j(b)|^2 <= S_b <= 382,415`. For any nonzero `a in O_h`, `1 <= |N(a)| = prod_{j=0}^2 |sigma_j(a)|^2`, so by AM-GM on the other two conjugates `prod_{i != j} |sigma_i(a)|^2 <= (S_a/2)^2`, giving `|sigma_j(a)|^2 >= 4/S_a^2` for all `j in {0,1,2}`. Since `|sigma_j(g_lead)| = |(u+1)sigma_j(w)+2| >= 1.216334e19` for all `j`, factoring `N_g(a,b) = N_g(a,0) prod_{j=0}^2 |1 + z_j|^2` (`z_j = sigma_j(b)^2 / (sigma_j(g_lead) sigma_j(a)^2)`) gives `sum_{j=0}^2 |z_j| <= S_b / (min_j |sigma_j(g_lead)| * 4/S_a^2) = r_max = 0.00037668`. By Weierstrass's inequality, `|log2 N_g(a,b) - log2 N_g(a,0)| <= 2(-log2(1 - r_max)) = 0.001087` bits (and `<= 6(-log2(1 - r_max)) = 0.003261` bits even without Weierstrass). Raising `ExactScore2D`'s initializer error pad `eb` from `0.016` to `0.020` (`+0.004` bits `> 0.003261` bits) rigorously accounts for constant `b_init(a)` in **both** the retention lower bound (`r_g = 0.979957`) and the survivor-rate upper bound (`sf = 1.5478e-6`, `s0 = 9.9448e-8`, `exact_w2d_default_ok = True`, `scale = 0.35`, `max_val <= 178 <= 255`).
- Two-tier C47 sieve (`N_sc = 178,747,611,399,790`, `ROW_VBASE = 2^{48}`, `N_L = 2^{30}`, `P_min = 24`, `P_B1_SPLIT = 35.0`, `P_cut = 39.0`, `P_lat = 44.0`, `P_top = 61.50`; `KERNELS.md` §1, `STORAGE.md`):
  1. **Unified Band-1 `[2^{24}, 2^{44.0})` (`rep_lo = 1.1898 <= 1.250` Ir/cell, `occ_sb = hi_ap = 0`):** Zero-rebase `32x b1_copy` (`0.515625` Ir/hit) + `64x b1_apply` (`1.2539`) + flush/handoff give `C_HIT_LO = 1.810 >= 1.8089`, with 100% stream switch fused into `b1_row` (`24` ops -> `C_B1_ROW = 49.0 >= 48.64`) and specialized `64B`-padded Band-1c `b1c_row`/`b1c_copy` (`C_B1C_ROW = 33.0 >= 32.67`). Band-1a `[24, 35)` (`12x12` sectors, `S_b1a = 0.738`, `359` runs) and Band-1b `[35, 39)` (`2x2` sectors, `S_b1b = 0.890`, `12` runs) retain the mod-3 wheel (`512/729`); **Band-1c `[39.0, 44.0)` (`p_cut = 39.0`) is unsectored (`1` run/row) with NO mod-3 wheel (`x = 1.0`)**. Disjoint `(regime, w_p)` sub-bands pack into `715,134,661 <= 2^{30} = N_L` shards (Band-1c: co-located `sigma`-orbit units, next-fit bound, proof.md §11.4) (`<= 11.5` EiB/shard pointwise, so each list node `L[k] <= 2^{63.8283}` B `< 2^{64}` B = pool cap `23*2^{59}` B + fixed per-node items incl. `PI_TAB`, `STORAGE.md` §1; mean pool load `2^{62.8744}` B, `C_LIST_B1 = 7.90 >= 7.875`), and all `<= N_L * N_sc` Band-1 tail pages are charged at `4,130` Ir/pair in `misc`.
  2. **100% `32 KiB` Skewed In-Place-`a_tab` Period-9 `RTOWER` `emit9` Lattice B2 `[2^{44.0}, 2^{61.50}]` (`lat_b2 = 2.8839 <= 3.600`, `lat_lll = 0.0218 <= 0.0225`, `C_LAT_LEAF = 5.642`):** Single-threaded `E_0` stores `8 B` cursors in-place in `a_tab[pack_a]` (init/reset `slot+0x40`, deleting `ptrs[]`; `E_0<=13.299` EiB, `EMIT8_P_MIN=2^{63}`) and runs period-9 `RTOWER` (`B_fam=9,6,6,3,6,3,3`, 4-op `o=0` in fam `0..3`, `x10=E3CUR`, `PRICE_CAND=27`, `PRICE_HAND=38`) on `64 KiB`-aligned `32 KiB` (`4,089`-slot) pages. Full-page flushes use deterministic sequential synchronous handoff on dual-mapped `P_a` (`E9FLUSH` 2 + loop-free `pt_flush_sync` 13 = `15/4089=0.003668<=0.008` Ir/leaf calling exported `28`-op callee-save `bl lat_sync_apply` in `kernels_v32.s` [saves/restores `NZCV` + all 19 regs, loads `a` from `[slot_a+24]`, runs `bl apply_page` `128x lat_apply` on `C[a]`]: `1.2635+0.004<=1.272=C_LAT_APPLY`, zero spin loops/WFE/LDAXR; `[DUMMY_SLOT+0]==0` resets in `8` ops, `STORAGE.md` §2), `8` weight-band valid tail flushes (`[slot+0]`), and `C[0]` dummy flushes are charged. `4,096`-orbit `ht_pool.b85`: `R=5.5600+-0.0104`, max bound `5.6414<=5.642=C_LAT_LEAF` (`C_LAT_EMIT=4.370`, `0/4,096` fallbacks, `PT_FB_EXC=0.030>=0.02918`).
- **Scan & `B_coord` Stage-B:** 1-row `+ls64` constant-byte `init8_u8` (`34/1024`) + `scan8_u8` (`163/1024`) on `128 B`-aligned `12x12` active sectors (`S_sc = 0.718`, `197/1024 = C_SCAN_G8`, `scan_zero = 0.2257 <= 0.230`). Survivors (`sf * V`) stream `16 B` `(a_coord, b_off)` records (`64` Ir/survivor forwarding+lookup charged in `cof`) to the `B_coord` tier (`N_B = 2^{16}` nodes, `0.040` EiB/node), which runs the exact Stage-B kernels (`C_NORM_G = 8,400`, `C_NORM_F = 16,800`, `g`-SRT `L_g = 13` `45,221 <= 45,250 = C_SRT_G_LEAF`) and forwards `f`-survivors to `F_0` (`L_f = 50`, `6.924` EiB) -> `cof = 0.4619 <= 0.490`, **total `4.7831 <= 5.570` Ir/cell** (`collection <= 2^{82.860083356}`, `lists <= 2^{77.456542}`, `misc <= 2^{75.516109}`).

## 3. Stage-3 Filtering (H3, L-LA) and 16-Vec Plain-Sparse Block Wiedemann LA

9-scale `2^{20}..2^{28}` `W = 100` H3 filtering ladder (`36/36` zero-loss runs; peel `exc_crit = 0.7076 < 0.72`, `all_runs_28_below_4caps = True`, `ladder_all4_monotonic = True`), extended by L-LA target-surplus-6 trimming (`H-trim`, `H3-left`, §7) to `N_l^sim <= 0.000061 U\x27 + 6 <= 2^{40.5355}` rows (`N_l = N_l^sim - 6` live ideal columns + `5` random `chi`-projected Schirokauer columns = `D = N_l + 5 = N_l^sim - 1` unknowns, `K5 <= 1.25 K5_CAP = 10.875`, `W <= 100.5`, `TAB_R <= 1.0`). 16-vec `Z[omega]` plain-sparse Block Wiedemann (`bw = (768, 32)`, `C_UNIT_5 = 6.71`, `c_tail_z6 = 364.0`, shifted Beckermann-Labahn `sigma`-basis `PM-Basis` over 9-limb Kronecker NTT `gen_at_cap <= 2^{73.067884}`, `la <= 2^{77.500018}`, `mem_1own <= 2^{62.0771}` B `< 2^{64}` B), `split <= 2^{71.727341}`, full Schirokauer/rank bridge in `RANK-BRIDGE.md` (with live unplanted 5-SM `F_{1187}^*` BW + DLP verification and `Z[omega]` Schur operator check in `hx_z6.py`), and `G_2` scalar-mul output (`<= 5,422,256` Ir `<< 2^{11.761903}` u) / complete optimal Ate pairing verification (`<= 40,297,005` Ir `< 2^{11.000001}` u).

## 4. Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot with 2-Gate Progressive ECM (`BA = 2.0`, `D2 = 2.0`, `b_mid = 146.0`, `tau2 = 500`)

`MONIC_M1` `plan59` (`LB = 59.0`, `62` nodes, `mu_min = 502.066 >= 500`, `p0_max = 3.968e-3 <= 0.005`, `ALPHA_F = -0.995, ALPHA_G = -0.946`), live-emulated descent kernels (`DESCBK`, `ADAPTIVE.md` §6), 1-rung T2 Suyama-12 ECM (`H-ECM, H-SEP >= 0.60`), DF post-order boot root (`|P| <= 2^{60.4664}` B, peak `4.2714*|P| < 2^{64}` B), and deterministic gate knapsack (§10). In the boot stage, kept vectors passing the first cofactor gate `cof_1 <= 2^{1225}` after batch-GCD `<= 2^{62.9375}` enter a 2-gate progressive ECM cascade (`b_mid = 146.0`, `tau2 = 500`, `ADAPTIVE.md` §4, `STORAGE.md` §3.5): Rung 1 runs `_ecm_best(146.0, 1225, 0.999)` (`B1 = 11,863,283`, `B2 = 35,589,849,000`, `p1_eff = 0.60*p1 = 1.5104e-4`, `Ay1 = 1.981e17` Ir) and applies a second bit-length gate `cof_2 <= 2^{500}`, stripping a found prime `p` from `cof_2` iff `p <= 2^{146.0}` (`p.bit_length() <= 146`) so every prime `> 2^{146.0}` remains in `cof_2`; only Rung-2 survivors (`<= 2.0 * psurv512_hi(m - 10, 146.0, 500)`, margin `2.4255`, `r2_surv_exact_nl = 1.0308 +/- 0.0021`) execute Rung-2 `_ecm_best(164.0, 500, 0.999)` (`B1 = 33,554,432`, `B2 = 100,663,296,000`, `p1_eff = 0.60*p1 = 5.1626e-5`), (ECM schedule `3.425e17` Ir), then `(kA + 1) * PRIME = 12 * 2^{23}` Ir of primality proofs and `Aw = 2^{59}` Ir for the deterministic recovery Steps B–E, which exclude ECM (`STORAGE.md` §3.5); each second-gate survivor is charged `Ay2 = 3.425e17 + 12 * 2^{23} + 2^{59} = 9.190e17` Ir, and each first-gate survivor `Ay1 = 1.981e17` Ir (batch strip + Rung-1 ECM). The outward-rounded `0.5`-bit 4-interval 2-gate usable-mass DP (`_build_boot_2gate_eval`, `boot2gate.py`) starts at `LB = 59.0` and enforces a strict subset of §10 condition `(G)` (counting `(59.0, 62.9375]` primes against the `kA = 11` A-child budget as in `(G)`, plus the Rung-2 gate `sum_{p > 2^{146}} log2(p) <= 500`, so the unchanged 1-gate `boot_gate_knapsack` over `(G)` remains a strict conservative upper bound). The number of special-q pair setups, `2 pi(2^{59})`, is bounded with Dusart's explicit inequality `pi(x) <= x/ln x * (1 + 1/ln x + 2.51/ln^2 x)` (valid for `x >= 355,991`; P. Dusart, *Estimates of some functions over primes without R.H.*, 2010), not with the truncated asymptotic series. The boot safety multipliers are kept at `v46`\x27s exact conservative values **`BA = 2.0`** (`boot_charge = 2.0`, charging usable kept vectors at `>= 1/2` of the model sum; `4x` sensitivity `two_logs = 77.689215`, claim `81.630474`) and **`D2 = 2.0`** (`surv_mult = 2.0`, charging surviving kept vectors at `2.0 * psurv512_hi(m - 10)`, margin `2.9300`; `4x` shipped Rung-1+Rung-2 survivor charge, equivalent to `8x` raw model survivors: `two_logs = 77.835863`, claim `81.634388`), backed by the stored 256-lattice `boot_dp.b85` (`first_moment_exact_nl = 1.0304 +/- 0.0083`, `surv_exact_nl = 1.0818 +/- 0.0079`, `r2_surv_exact_nl = 1.0308 +/- 0.0021`; `ADAPTIVE.md` §1, §4). Result: `Phi_tree = 0.205170 <= 0.50`, `E[runs/log] = 1.258131 <= 2.00`, **`E[two_logs] <= 2^{77.042541552}`** (Stage-4 with `42.0` NTT).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U and Exact Rational Gate

|Row|Comp. (log2 u)|Decl. (log2 u)|Row|Comp. (log2 u)|Decl. (log2 u)|
|---|---:|---:|---|---:|---:|
|collection|82.860083356|82.860083356|misc|75.516108272|75.516108272|
|chi_setup|65.712288000|65.712288000|fb|65.526295824|65.526295825|
|la|77.500017179|77.500017180|split|71.727340088|71.727340089|
|gen|73.067883786|73.067883787|gtree|59.403265391|59.403265391|
|lists|77.456541594|77.456541595|cert|50.000001000|50.000001000|
|two_logs|77.042541552|77.042541552|verify|11.000001000|11.000001000|
|canon|75.695310068|75.695310068|wrapper|53.712288000|53.712288000|
|sm|74.465933015|74.465933015|output (`[x]Q0 in G2`)|11.761902223|11.761902224|
|exp_run (sum decl 82.9756326183)|82.975632618|82.9756326183|E[W] claim|81.617181532|81.617181533|

FIX-U: Schwartz-Zippel `<= 3.45566e-7` + split `2^112` `<= 7.967e-13` + descent `0.0` + unified meter `t_run = 2^112` `<= 2.187e-9` + storage abort `0.0` (`<= 2^{98.7557}` B `< 2^{99}` B `< 2^{100}` B pointwise) + MR `<= 1.735e-18` + group/boot/SM `<= 3.863e-62` + numerical `0.0` `=>` `success >= 1 - 3.4776e-7 > 0.99999965 >= 0.999998`. Exact rational gate `K = 7,194,244,577,235,879,602` (`K/2^64 * 0.999998 >= 0.39`, `(K-1)/2^64 * 0.999998 < 0.39`); `E[W] <= 1 + (K/2^64) * 2^{82.9756326183} <= 2^{81.617181533}` units.

## 6. Declared Exploratory Heuristics (Self-Contained)

- **H1 / H2:** full `rho_dB` + coprime-to-6 Murphy alpha for `MONIC_M1` (`ALPHA_F_RAW = -0.995, ALPHA_G_RAW = -0.946`, `+0.08` truncation pad), truncated 167-class 2-adic x 3-adic CRT split, integer-score `ExactScore2D` (`get_ret2d_exact_w`, `bstep = 0.5`, exact `W in [0, 184]`, `pad = 0.270` b (`eb = 0.020`), `[T - 0.270, T + 0.270]` bin splitting, `r_g = 0.979957`, `sf = 1.5478e-6`, `s0 = 9.9448e-8`), uniform truncated-`E_{12}`+`JointVor` sampling (`SE = 0.001320` b), live 4,096-sample 2D-`(Q, e)` HT MC bounds on Split Band-1a/1b & Scan sectors (`S_b1a = 0.738`, `RUNS_b1a = 359.0`, `S_sc = 0.718`, `S_b1b = 0.890`, `RUNS_b1b = 12.0`), 12D Lattice B2 H2 hit rate & regenerated 16-run 4,096-orbit HT calibration on `[44.0, 61.50]` at `R_a = 568.83, C_LAT_APPLY = 1.272, EMIT8_P_MIN = 2^{63}` (`C_LAT_LEAF = 5.642`), and finite-interval Chebotarev caps `0.30/0.08/0.17/0.20`.
- **H3:** 9-scale `2^{20}..2^{28}` conservative 4-cap envelope `0.000207/0.000205/8.70/1.00` (§3; 36/36 zero-loss runs at `W = 100`, `C_UNIT_5 = 6.71`, `c_tail_z6 = 364.0`); L-LA production caps (`N_l^sim <= 0.000061 U\x27 + 6`, `K5 x 1.25`, `bw = (768, 32)`) are `H-trim` and `H3-left` (§7).
- **H-SM / H-R / H-X (`RANK-BRIDGE.md` §1):**
  - **`H-SM` (Schirokauer unit-map rank & class-group non-obstruction):** For `MONIC_M1`\x27s totally complex degree-48 and degree-12 `tau_6`-equivariant production fields `(K_f, K_g)` at the 254-bit prime `r` (`verify_tower_algebra_and_crt` verifies `r` unramified, `[2,2,2,2]` splitting with `epsilon_f = r^2 - 1` on `K_f`, `[1,1]` splitting with `epsilon_g = r - 1` on `K_g`, `gcd(r, p^6 - 1) = 1`, `gcd(N((u+1)w+2), r) = 1`; Dirichlet\x27s unit theorem + `C_6`-representation theory over `F_r` gives `chi`-eigenspace unit dimensions `4` and `1`, total `s_sm = 5`), `H-SM` is the standard exploratory STNFS number-field hypothesis (Schirokauer 1993; Barbulescu-Gaudry-Guillevic-Morain 2015; Guillevic 2019) that (i) the `chi`-isotypic parts of `Cl(K_f)[r]` and `Cl(K_g)[r]` are trivial (no `r`-torsion class-group obstruction), and (ii) the `chi`-projected Schirokauer maps `P_chi Lambda_f(O_{K_f}^*)` and `P_chi Lambda_g(O_{K_g}^*)` attain full `F_r`-ranks `4` and `1` modulo `r^2`. Under `H-SM`, random linear compression `(W_f, W_g)` to `5` columns loses rank w.p. `<= 5/r < 2^{-250}` (charged in `FIX-U`).
  - **`H-R`:** `rank(M_prod) = N_l` and `rank(A) = D - 1` (`1D` kernel `(w_true, c_true)` with `c_true != 0`).
  - **`H-X`:** existence of `(X, Z)` on the block-diagonal/dense support with `rank(C_d) = N_l` and `rank(O_e A) = D - 1` for the fixed production operator `(A, B)`, yielding conditional Schwartz-Zippel failure `<= 4 N_{sw,cap}/2^{64} <= 3.45566e-7` over the uniform 64-bit draws (validated on a genuine unplanted 5-SM `F_{1187}^*` system + `Z[omega]` Schur check in `hx_z6.py`).
- **H5 / H5-W / H-ECM / H-SEP (`ADAPTIVE.md` §1--§2, §4):** **H5** (`P(M=0|slot) <= max(0.001, (1+0.5*mu)^{-1})`, Boole `Phi_tree <= 0.205171 <= 0.50`, Wald `E[runs/log] = 1.258131 <= 2.00`); **H5-W** (expected gated survivors `<= 2.0 * psurv512_hi`); **H-ECM** & **H-SEP (`>= 0.60`)** (`165` targets / `194,321` `0.05`b model-monotonicity intervals `min_iv_ratio = 1.005406`, `curves = ceil(log(0.001)/log(1 - p1_eff))` with `p1_eff = 0.60*p1`).
- **H-EB0 / H-EB1 / H-EB2 / H-EB3 (`ADAPTIVE.md` §1, §4, `BA = 2.0, D2 = 2.0`, 2-gate `b_mid = 146.0, tau2 = 500`):** surviving kept boot vectors `<= 2.0 * psurv512_hi(m - 10)` at Rung 1 (margin `2.9300`) and Rung 2 (`(146.0, 500)`, margin `2.4255`; `4x` shipped Rung-1+Rung-2 survivor charge, equivalent to `8x` raw model survivors -> `2^{81.634388}`); usable kept vectors `>= (1/2)` outward 4-interval 2-gate model sum over `(G) cap {sum_{p > 2^{146}} log2(p) <= 500}` (`1/4` -> `2^{81.630474}`); usable pairs `<= 2^{30}` times model pair sum; population means within `3 SE` of 256-lattice sample means.
- **H-PT (§8):** (a) `kernels_pt.s` (in-place `a_tab` cursor + period-9 `RTOWER` `32 KiB` skewed `emit9`, `PRICE_ROW=6, PRICE_CAND=27, PRICE_HAND=38`) realizes §8.1 on all keys, nodes and orbits, together with property X of levels `11..3`; (b) production-weighted population factors `<= PT_ROWS = 1.008`, `PT_CANDS = 1.018`, `PT_EXTRA = 0.006`; (c) fallback excess `<= PT_FB_EXC = 0.030` (stress bound `0.02918`), build/cert `<= PT_BUILD_IR`, `PT_CERT_IR`; (d) host `pt_cert` cost table & `DESC`. `C47` 1-plane in-place `a_tab`, period-9 `RTOWER` `32 KiB` skewed `emit9`, `128x lat_apply`, `42.0` Shoup NTT, and `p_cut = 39.0` add zero new statistical or number-theoretic premises (`FEAT_LS64` `LD64B`/`ST64B` at `1` Ir is explicitly disclosed above and in `KERNELS.md`).

## 7. L-LA (`H-trim`, `H3-left`) and Ablation Switches (`part="ablation"`)

1. **L-LA (`H-trim`, `H3-left`, `ADAPTIVE.md` §3):** The filtering ladder (§3) trims to target surplus `texc = floor(1e-4 U\x27)`; merges preserve surplus, so `N_sw = ncols + surplus` and `N_l^sim = N_sw - nrec` (`2^{28}` means: `surplus/U\x27 = 1.456e-4` vs `N_l^sim/U\x27 = 1.77e-4`). Running the same pipeline (peel, trim, merge) with target surplus `6` (`verify_live_filtsim_z6`, `hx_z6.py`) produces `N_l^sim` rows and `N_l = N_l^sim - 6` live ideal columns (`N_l + 5 = N_l^sim - 1` unknowns with the 5 SM columns; LA keeps `D = N_l + 5` unscreened rows and is priced at `N_l^sim <= ncols + 6`). **`H-trim`:** `ncols <= c_old` (the `floor(1e-4 U\x27)` run bounded by `H3-left`), merges keep `TAB_R_CAP`, `W <= 100.5` and `K5 <= 1.25 K5_CAP` for `>= 100` columns, and trimming reaches surplus `6` in `<= 2^{12}` passes of `<= 2^{16}` Ir/rel (`<= 13,294` Ir/pass/rel + `8,192` Ir once per dropped row, `2^{28}` Ir/rel charged in `misc`). **`H3-left`:** `c_old/U\x27 <= 6.1e-5` at `U\x27 = 2^{54.536}` (`2^{27}` mean `6.009e-5` rounded up, `2^{28}` mean `3.342e-5`), giving `N_l^sim <= 0.000061 U\x27 + 6 <= 2^{40.5355}` where `la` and `gen` are priced (`K5_CAP x 1.25`).
2. **Ablation (`{"part": "ablation"}`):** Switches off each active lever individually (`SIGMA_off` = parent `cbfc03c9` configuration, `BOOT_2GATE_off` `81.642701642`, `v51_off` `81.656162141`, `v50_off` `81.821837052`, `C47_RPN_off` `81.936889669`, `SECTORS_off` `81.697325872`, `LISTS_LS64_off` `81.665016952`, `EMIT7_off` `81.919962160`, `PT_off` `82.183090169`, `L_LA_off` `81.877085840`, `KNAP_off` `81.628506011`), verifying `shipped_equals_declared = True` (`81.617181532`), `sigma_off_reproduces_parent_v53 = True` (claim string and all 16 declared rows of `v53`) and `each_switch_lowers_the_claim_from_all_on = True`. Two reference rows (not levers): `DUSART_rival_value` (truncated prime-count constant `2` in place of `2.51`) `81.617179608`, and `rival_f4e9143e_base` (that constant, `BOOT_2GATE_off` and `SIGMA_off`), which reproduces the base package's computed claim.

## 8. PT: Patch-Stencil Tables for Lattice Band 2 (Levels 2..0 of the `tau_6`-Orbit Tree)

For every orbit of band 2 (`[2^{44.0}, 2^{61.50}]`) levels `11..3` of `KERNELS.md` §1.3 (fixed-point and exact levels, wheel, emit kernels, epoch buffers) are unchanged apart from the splice (§8.4 (i)). Below each level-3 node the loops of levels `2, 1, 0` (`body_2`, `k1_exit`, `k0_body`) are replaced by lookups in tables that the builders of `kernels_pt.s` (`KERNELS.md` §5) build once per orbit on `E_0`: an E3 candidate list per level-3 node, and per candidate a directory entry pointing to a shared row array. The new loop runs only if the certificate `pt_cert` (8.2) and the in-kernel gate `orbit_check` accept; otherwise the orbit runs the unchanged loop at the unchanged price and builds nothing (8.3). The ledger changes in `lat_b2` (leaf price), `lat_lll` (build and certificate per orbit) and, once, `misc` (`PT_GLOBAL_IR`) only (8.4).

### 8.1 The enumeration in integers (`pt_orb`, `pt_geo`, `pt_rows`, `pt_e3`, `pt_cands`)

An orbit is an LLL-reduced basis `b_0..b_11` of `Lambda_p`; `Q(x) = sum_k E_k`, `E_k = r_k (x_k - c_k)^2`, `r_k = d[k+1]/d[k]`, `c_k = -sum_{j>k} mu_{jk} x_j`. The PT functions take an orbit `(p, B, d, lam, T)`, i.e. the Bareiss integers `d[0] = 1`, `d[k+1] = det Gram(b_0..b_k)`, `lam[j][k] = d[k+1] mu_{jk}` (`j > k`) returned by `bareiss_lll_12d` (`ret_dl`) for the orbits of the HT replay, and `T = 112,218,575,642,218` (`T12_prod = round(1764 * 568.83^2 * 196608)`). `E = {x != 0 : Q(x) <= T, the first nonzero coordinate of x (from index 11 down) positive}` is the ball of the unchanged tree, one of `x` and `-x` (the half-space entry of `KERNELS.md` §1.3). With `>>` floor shift, `//` floor division, `Q32 = 2^32` (`pt_orb`, as in the HT-replay loop of `v20_lat_b2.py`):

    MU[j][k] = (lam[j][k] << 32) // d[k+1]      EK[k] = min(2^64-1, (d[k+1] << 64) // (d[k] T))
    GW[k] = ceil(2^38 d[k] T / d[k+1])          CV[k] = isqrt(ceil(d[k] T / d[k+1])) + 1 + sum_{j>k} ceil(CV[j]/2)
    K_k = 1 + sum_{j>k} CV[j]                   en_k(D) = (((max(D - K_k, 0) >> 13)^2 EK[k]) >> 64)
    Lam(M) = isqrt(M << 52) + 1                 (Direct Q12 table, entry M-1)

A *level-3 node* is a prefix `x_{>=3}` accepted by levels `11..3`; it hands down `C2 = -sum_{j>=3} MU[j][2] x_j`, `c1b`, `c0b` (same sums with `MU[j][1]`, `MU[j][0]`) and `rem3 = 2^38 - sum_{j>=3} en_j(.)` (`pt_node_data`; `//@seg handoff3a/b/c`).

*E3 list* (`pt_e3`; `//@seg e3_*`). `cell3 = (C2 >> 22) & 1023`, `bin3 = rem3 >> 26` (`<= 4096`), `top3 = ((bin3+1) << 26) - 1` (`2^38` if `bin3 = 4096`), `[pa, pb] = [cell3 << 22, ((cell3+1) << 22) - 1]`, `dm(j) = dist(j << 32, [pa, pb])`, `s(j) = en_2(dm(j))`. `J3 = {j in [-120, 120] : s(j) <= top3}` (an interval, asserted), `binp(j) = min((top3 - s(j)) >> 28, 1023)`; list `jlo, binp(jlo) << 8, ...`, sentinel `2^31`, at index `cell3 << 13 | bin3` (flat `1024 x 8192 = 8,388,608`-entry = `64 MiB` table allocated in `pt_bmem` & `stor_bound.py`, `1024 x 4097` live keys, max index `8,384,512`).

*Candidates* (`pt_cands`; `//@seg node_L2`). `s2 = C2 >> 32`, `j = jlo + i`: `x2 = s2 + j`, `C1 = c1b - MU[2][1] x2`, `c0 = c0b - MU[2][0] x2`, `s1 = C1 >> 32`, `d0 = c0 - MU[1][0] s1`, `t0 = d0 >> 32`, `f1 = (C1 >> 24) & 255`, `f0 = (d0 >> 24) & 255`; directory index `f1 << 18 | binp << 8 | f0` (`2^26` entries).

*Patch rows of a key* (`pt_geo`, `pt_rows`; `//@seg pair_*`, `gen_neg`, `gen_pos`, `rows_*`). `top = ((binp+1) << 28) - 1` (`2^38` if `binp = 1023`), `[p1a, p1b] = [f1 << 24, ((f1+1) << 24) - 1]`; for `y` from `0` downwards and from `1` upwards until `rem < 0`: `dmin(y) = dist(y << 32, [p1a, p1b])`, `rem(y) = top - en_1(dmin(y))`, `W(y) = Lam(((rem(y) GW[0]) >> 64) + 1)`, `blo(y) = -MU[1][0] y - K_0 - W(y) + 2^32 - 1`, `bhi(y) = -MU[1][0] y + K_0 + W(y) - 1 + 2^24`, `lo(y) = (blo(y) + (f0 << 24)) >> 32`, `hi(y) = (bhi(y) + (f0 << 24)) >> 32`; the row exists if `lo <= hi`. `N(node) = {(x2, s1 + y, t0 + q) : j in J3, row y of the key of j, lo(y) <= q <= hi(y)}`, each triple once. The mod-3 wheel `BAD(v mod 3)` acts on `N` as on the old leaves. Row and chain encodings, the tails and the builders are in `KERNELS.md` §5.

### 8.2 Completeness (Theorem A), overshoot (Theorem B), the certificate `pt_cert`

Checks (integers): **C1** `2 |lam[j][k]| <= d[k+1]` (`j > k`: `|mu| <= 1/2`, `|MU| <= 2^31`); **C2** `2^39 <= EK[k] < 2^64 - 1` and `0 < d[k+1] < d[k] T`, `k = 0, 1, 2` (`a_k = r_k/T < 1`, `EK[k]` unclamped); **C3** `en_1(120 Q32 + 1) > 2^38` and `en_2(120 Q32 + 1) > 2^38`. **Interface hypothesis IH** (the package's own bound for its fixed-point levels): for every prefix accepted by levels `11..3`, `sum_{k=3}^{11} (2^38 E_k/T - en_k)/2^38 <= D1`. The package proves a bound of this form for levels `11..2` in `fd_bounds.py`: `delta1_levels_11_to_2 = 3.8866e-5`, printed by `{"part": "kernels"}`; `pt_verify.py` uses `D1 = 39 * 2^64 // 10^6 + 1` (units `2^-64`, `3.9e-5`), which is at least that value (`pt_light` asserts it against the live `fd_bounds` value, which it prints as `fd_delta1` = 3.8866e-5; the level-2 part of the sum is bounded separately below as `eta2`).

**Theorem A (completeness).** Under C1, C3 and the property **X** of the unchanged levels `11..3`, every `x` in `E` is emitted: `(x2, x1, x0)` lies in `N(node)`. **X:** levels `11..3` accept the prefix `x_{>=3}` of every `x` in `E` and hand down `rem3 >= 2^38 (T - sum_{j>=3} E_j)/T` (fixed-point levels: derived from C1 and the pads `K_k`, `KERNELS.md` §5.3 (1)-(2); exact levels, `exact_levels_possible` of `fd_bounds.py`: the unchanged code accepts every child of the exact ball, checked by `complete_root_to_leaf_*` in `part="hx"` (`verify_v20_lat_b2_and_srt`), not derived here; no word of the unchanged code overflows, as in the base). X belongs to H-PT (a): it is the completeness of the base's own tree, on which its enumeration of `E` and its HT calibration rest. IH is used by Theorem B only. `N` does not claim the leaves of the unchanged tree outside `E`; the yield is the ball's. Proof after X: `KERNELS.md` §5.3 (3)-(5).

**Theorem B (overshoot).** Under C1, C2, C3, IH and the lattice facts F1, F2 of `KERNELS.md` §5.4 (a bound for the minimum and `r_{k+1} >= 0.74 r_k`) every leaf of `N` of every node has `Q <= T (1 + eps)`, `eps = D1 + eta2 + sigma3 + ex`, with `a_k+ = (EK[k] + 1)/2^64`, `c_1 = 1 + K_1/2^13`, `G_k = sum_{j>k} CV'[j]` and `CV'[j] = ceil((K_j + Lam((GW[j] >> 26) + 1) + 2^25)/2^32) + sum_{i>j} ceil(CV'[i]/2)` (a bound for the coordinates of emitted leaves, `|x_j| <= CV'[j]`, `j >= 1`, proved by downward induction without the energy bound), `P1 = 2^24 - 1 + G_1`, `P0 = 2^24 - 1 + K_0 + G_0`, `Theta = (a_1+ P1^2 + a_0+ P0^2)/2^64`, `lm_1 = (2 + 2 c_1 2^19 sqrt(a_1+) (1 + 2^-30) + a_1+ c_1^2)/2^38`, `lm_0 = a_0+ 2^-12 (1 + 2^-25) + 2^-31 sqrt(a_0+) (1 + 2^-12) + 2^-64`, `lm = lm_1 + lm_0`, `ex = lm + Theta + 2 sqrt((1 + lm) Theta)`, `sigma3 = (2^26 + 2^28)/2^38 + 2^-9 sqrt((1 + 2^-38) a_2+) + 2^-20 a_2+ + 2^-38`, `eta2 = 2^-18 (1 + (K_2 + G_2)/2^13) sqrt(a_2+) 1.003 + 2^-37`. `lm_1`, `lm_0` bound the two patch inequalities `a_1 dmin(y)^2/2^64 <= e1/2^38 + lm_1`, `a_0 W(y)^2/2^64 <= (top - e1)/2^38 + lm_0` (`e1 = en_1(dmin(y))`); `ex` is the Minkowski bound of the patch, `sigma3` the E3 and bin slack, `eta2` the level-2 under-estimate. Proof: `KERNELS.md` §5.4.

*The certificate.* `pt_cert(d, lam, T)` returns `(ok, (m, 2^64), checks)`, `ok = C1 and C2 and C3 and (m <= G 2^64)`, gate `G = PT_GATES[PT_G]/10^4 = 0.35 %` (`pt_light_ok` checks that it equals `stor_bound.EPS_OR_MAX = 35/10000`). Units `2^-64`; `isq(n) = isqrt(n - 1) + 1` rounds a square root up (used for `sqrt(a_k+)` and `sqrt(Theta)` only; `CV` and `Lam` use `isqrt`). The five body lines of the shipped function are lines 189..193 of `pt_verify.py` (local names are minified; the statement order is the one below):
- L1 `EK`, `GW`, the gate, the constants; L2 `CV` (the recursion of §8.1); L3 `K_k = GX[k] = 1 + sum_{j>k} CV[j]`, `en_k`, the checks C1 (the 66 pairs `j > k`), C2, C3.
- L4 (`CV'`): `cv[k] = ceil((GX[k] + Lam((GW[k] >> 26) + 1) + 2^25) / 2^32) + s_k`, `s_k = sum_{i>k} ceil(cv[i]/2)`, `k = 11..1`.
- L5 `G2 = sum_{k=3}^{11} cv[k]`, `G1 = G2 + cv[2]`, `G0 = G1 + cv[1]`; `P1 = 2^24 - 1 + G1`, `P0 = 2^24 - 1 + GX[0] + G0`; `ap[k] = EK[k] + 1`, `sq[k] = isq(ap[k])` (`k = 0, 1, 2`); `Th = ceil((ap[1] P1^2 + ap[0] P0^2)/2^64)`, `sT = isq(Th)`, `c = 2^13 + GX[1]`;
  `lm_1 = 2^27 + 2 c sq[1] + ((2 c sq[1]) >> 30) + ceil(ap[1] c^2 / 2^64) + 4`; `lm_0 = (ap[0] >> 12) + (ap[0] >> 37) + 2 sq[0] + ((2 sq[0]) >> 12) + 5`; `lm = lm_1 + lm_0`;
  `ex = lm + Th + (sT << 33) + ceil(sT lm / 2^32) + 1` (`2 sqrt((1 + lm) Th) <= 2 sqrt(Th) + lm sqrt(Th)`);
  `sg = (2^26 + 2^28) 2^26 + (sq[2] << 23) + (sq[2] >> 16) + (ap[2] >> 20) + 2^26 + 3` (`sigma3`; `sq[2] >> 16` is the `2^-39` relative excess of `sqrt(1 + 2^-38)`);
  `et = ceil(2 (2^13 + GX[2] + G2) sq[2] 1003 / 1000) + 2^27 + 2` (`eta2`); `m = D1 + et + sg + ex`.

Memory safety: a leaf of `Q <= T (1 + G)` lies in the `a_tab`/`B_TAB` boxes and in the `K_max`, `max_rows`, epoch-buffer proofs stated for `Q(a) <= 1 + DELTA`, `DELTA = 1/200`: `stor_bound.py` asserts `DELTA >= EPS_OR_MAX` and the gated ball at the production radius inside `(1 + DELTA) T12_MAX`; `fd_bounds.py` evaluates its coordinate bounds (`uncond_xmax_max_log2`, `swar21_leaf_coord_ub`, `swar21_max_coord_ub` of its output) at `max(eps_or, EPS_OR_MAX)`; `v25_verify.py` requires `eps_or <= SC_GUARD_DELTA` and `EPS_OR_MAX <= DELTA`. `pt_light` prints `eps`: 0.17799 / 0.22706 / 0.30192 % (min / mean / max over the 256 replayed orbits, run 5; gate 0.35 %).

### 8.3 Fallback orbits

`orbit_run` runs `pt_cert` + `orbit_check` once per orbit (failing gate returns in 7 ops before any builder, `drivers/gate_fail`), selecting `level3_pt` (`b pt_handoff3`) or `level3_fallback` (`kernels_v32.s` `body_3..emit9` on `v51` in-place `a_tab`, `ptrs[]` absent, `emit_direct_flush` synchronous handoff, charged at `7/5` in `P_old`, live-verified E2E) if `GX[1]<=3972`, `EK[1],EK[2]>=2^39`, `GW[0]<2^63`, or `e>gate`. **Charge:** `c_lat_use = C_LAT_LEAF + PT_FB_EXC = 5.642 + 0.030 = 5.672`/leaf (`compute_ledger`). In `4,096` stored draws, `0` have `e > G` (`0.35%`), `7` have `e > G_S` (`0.30%`, weighted `P_old` mean `14.162`, max `14.812`, `x in [6.791, 7.615]`): `F_S = 0.00870 +- 0.00333`, `est + 3.78 SE = 0.02128`, Poisson upper limit `0.02918 <= PT_FB_EXC = 0.030` (16-run calibration, `KERNELS.md` §5.6).

### 8.4 Cost accounting

**Price vector (counted).** The `//@seg` segments of `kernels_pt.s`, counted by the package counter (`count_kernel_segments`) and by `pt_light` (key `prices`): row `6` (`row_disp`); level-2 candidate `27` (`node_L2` 26 + closing `b .Lp_top2` 1); level-3 hand-off `38` (jump `b pt_handoff3` 1, `handoff3a/b/c` 33, sentinel visit 2, `l3_exit` 2); empty patch `33`; level-3 total `105` = `97` - `30` + `38` (the `30` replaced lines of `body_3` are counted in `kernels_v32.s`). Identity executed on real nodes (keys `t2`, `t2_e9`, `t2_chunked`, `accounting`): per level-3 node `ops = 37 + 27 c + 6 R + E`, `c` candidates, `R` executed rows, `E` instructions inside period-9 in-place-`a_tab` chains, `E = (5 if E9 else 4) L + B_delta + 15 F` (`L` records, `B_delta = sum_{fam 0..3} (q - 1) + sum_{fam 4..6} 2 q`, `F` flushes); deviation `0` in every executed set.

**Counts and weights.** HT estimator (`ht_stratum`, `ht_orbit`, `verify_ht_pool`: 32 strata x 8 draws/run, 16 runs, 4096 orbits) applies Gaussian-heuristic counts `r12[k]` (`r12[0]` rows, `r12[1]` L2 cands, `r12[2..10]` L3..11) transferred via measured factors below. On accepted orbits (`pt_cert` ok), replay prices `r12[0]*PT_ROWS` rows at `6-4` (+ old chord-entry `wheel_disp4`), `r12[1]*PT_CANDS` L2 cands at `27`, L3 at hand-off (`105`), L4..11 at `FP_CL`, and `PT_EXTRA` extra leaves at emit+flush+apply (`HT_NEW`); rejected orbits keep the old price. Factors are **ratios of two HT-weighted totals across all nodes** (`pp_orbit`/`pp_ht`/`pp_check`, `6` walks/orbit to L3 with path prob `q`, interval counts `rows`, `cands`, `extra=(N-E)/E`, weighted by `m_p*unit_price`, stratified ratio estimator, **bound = est + 3.78 SE** <= declared). Run 5 (1536 nodes, none with `N < E`): bounds `rows` 1.00635, `cands` 1.01002, `extra` 0.00558 (estimates 1.00482 / 1.00564 / 0.00497, SE 0.00040 / 0.00116 / 0.00016); largest bound over all 16 HT runs 1.00672 / 1.01702 / 0.00558; declared `PT_ROWS = 1.008`, `PT_CANDS = 1.018`, `PT_EXTRA = 0.006` (strictly covering all 16 HT runs).  Result: `C_LAT_LEAF = C_LAT_EMIT + C_LAT_APPLY = 4.370 + 1.272 = 5.642`, `c_lat_use = 5.642 + 0.030 = 5.672` (16-run `ht_pool.b85` on `[44.0, 61.50]` pooled `R_hat = 5.5600 +- 0.0104`, max `pooled_bound` across all 16 HT seeds `5.6414 <= 5.642`; `HT_SEED_BASE = 5` gives `5.6344`, `KERNELS.md` §1).

**Build & certificate:** Single shared-array `pt_orbit_build` (`pair_*`, `e3_*`, `build_dir`). Per orbit (`accounting`): `W(o) = CERT(o) + (1 - phi_o) B(o)`, `B(o) = DESC(1024) + CHK(20) + DRV(14) + EMPTY(397) + WHEEL(120380) + FRAME(21) + PIN(6) + ENTRY(o) + DIR(2105351) + PAIRS(o) + E3(o)`. `PAIRS(o)` (`2^18` pairs, `pt_pair_cost`, `0` dev on executed `t3` pairs) and `E3(o)` (`7 + 2^10 cell(o)`) are HT-sampled per orbit (`mean + 3.78 SE <= PT_BUILD_IR = 2^{31.6}`, `pt_pop.py`). `CERT(o)` runs on limb-counting `CI` integers (`x1.25` control): Run 5 `31,970..33,100` (mean `32,529`) `<= PT_CERT_IR = 131,072`; combined `3,255,107,614`/orbit. **Placement:** `lat_lll = n_orb_lat (C_LAT_LLL + C_LAT_EXC + PT_CERT_IR + PT_BUILD_IR) / cells` (`compute_ledger`, charged on every orbit); `lat_b2 = 2.8839 <= 3.600`, `lat_lll = 0.021795 <= 0.0225`, total `4.7831 <= 5.570`; all lookups stay local to `E_0`.

**Outside the counted region.** (i) Splice: `orbit_run` selects `level3_pt` (`body_3` lines 628..657 -> `b pt_handoff3`, priced `+1`, `pt_l3_next=.Ltop_3`) or `level3_fallback` (`kernels_v32.s` in-place-`a_tab` + `emit_direct_flush` synchronous handoff, `ptrs[]` absent, live-verified E2E). (ii) `pt_global_init` (once on `E_0`): charged `PT_GLOBAL_IR = 2^{40}` in `misc` (`t3` measures `92,918 * 512 * 2 = 95.1M << 2^{40}`). (iii) Descriptor fill: `DESC = 1024`. (iv) First touch: not an instruction count.

### 8.5 Execution scope

Default run (`pt_light_ok`) and `part="pt"` verification scope and boundaries: `KERNELS.md` §5.7.

### 8.6 Storage

The per-orbit and global tables live on `E_0` (`STORAGE.md` §5): per orbit `<= 2^{41.31}` B, global `2^{29.48}` B; `E_0 <= 2^{63.7332}` B still holds.

## 9. REPLAN: Re-Planned Descent Data at `exc = 0.72`

`c6_data.b85` supplies the 62-row `descent.plan59` (35 integer radii in `8..86`, 55 deterministic + 7 ECM rows; `cells` theta counts `(#{x in Z^12 : |x|^2 <= R^2}-1)/2` recomputed for all 47 keys `2 <= R <= 117` by `cells_exact_ok` with off-by-one control). Every property (`mu(b)`, `p_0(b)`, `Phi_tree`, `E[runs/log]`, work rows) is evaluated directly from the table under H5/H5-W/H-ECM/H-SEP/H-EB0..3 (`peel`: `exc_crit=0.7076<0.72`, `boot=[185,80,11,1]`, `ea=[3,1225]`, `mu_min=502.066>=500`, `p0_max=3.968e-3<=0.005`, `Phi_tree=0.2051704<=0.50`, `E[runs/log]=1.258131<=2.00`, 165 ECM targets, 194,321 intervals `min_iv_ratio=1.005406`, `two_logs=77.042541552`, `KNAP_off=77.609591`; updated table in `ADAPTIVE.md` §4).

## 10. KNAP: Boot-Root Children Priced by the Gate Knapsack (No New Premise)

**Setting.** A boot root (`boot = [185, 80, 11, 1]`, `ea = [3, 1225]`) is a kept boot-lattice vector that is *usable*; the miniature `joint_ea_mini_audit` (`boot_dp.py`) applies the test. **(G)** Its rough part `cof` (the product, with multiplicity, of its prime factors above `2^{x_EA}`, `x_EA = 62.9375`) is `<= 2^{tau}`, `tau = 1225` (the early abort of `ADAPTIVE.md` §1.2, before ECM and any descent, which the survivor count, the ECM price and the usable mass of `evaluate_descent` already assume, `ADAPTIVE.md` §5); all its prime factors are `<= 2^{185}`; it has `<= 11` prime factors in `(2^{59}, 2^{n_A}]`, `n_A = 164` (A children), and `<= 1` in `(2^{n_A}, 2^{185}]` (B child). **(R)** A child of size `s` in the row `[b_lo, b_hi)` of `plan59` (side `g`; its 31 rows tile `[59, 215)`, `rows_tile_ok`) costs that row's values, unchanged: expected work `W` (with its subtree), Boole failure bound `PHI`, slots `CC`. **(A)** Works add and failure bounds add (union bound, no independence).

**Pricing.** Each `V in {W, PHI, CC}` is bounded by `min(M_V, worst row)` (rounded outward; legacy worst-row caps kept as `*_wc` for `KNAP_off`). `M_V` is the maximum of `sum V[r_i]` over all multisets of `<= 11` rows with `b_lo < n_A` (A) and `<= 1` row overlapping `(n_A, 185)` (B) for which the lower row ends `floor(b_lo)` (B: `floor(max(b_lo, n_A))`) of the rows with `b_lo >= x_EA` sum to `<= tau`; rows with `b_lo < x_EA` are free (their children are stripped with the small primes first), and rounding down only enlarges the set. `boot_gate_knapsack` computes `M_V` by an exact integer DP and returns an argmax; no monotonicity of `V` in the size is used (the row values are not monotone). Values and argmax rows: `ADAPTIVE.md` §5.

**Validity (deterministic).** (i) Every descending root lies in `C` of (G); (ii) each child falls in a row costing `<= W[r], PHI[r], CC[r]` (R); (iii) the DP feasible set contains every `c in C` (`<=11` A rows `b_lo<n_A`, `<=1` B row overlapping `(n_A,185)`, children above `x_EA` charged `floor(b_lo)<=size` summing `<=tau`), so `M_V >= V(c)`; (iv) separate maxima `wM, phiM` + Boole + Wald stopping time on i.i.d. runs give `E[N]<=1/(1-phiM)` and `tree + E[N](trial/prob + over + wM)`. Uses only (G),(R),(A) — no monotonicity, independence, or size-distribution premise; primes `<2^{59}` and Steps A-E (`ADAPTIVE.md` §1.2) are unchanged.

**Check, limit.** `boot_gate_knapsack_ok` verifies all 10 flags (re-derived params/rows/worst rows, DP matches exported bounds & feasible argmax, exact rational `<=` worst row, exact equality with exhaustive enumeration on 7 fixed + 48 random instances); `KNAP_ON=False` (ablation row `KNAP_off`, all other switches as shipped, `SIGMA_ON = True`) gives `two_logs=77.609591`, claim `81.628506011`. Limit: gate executed in miniature; DP verified live on real rows.

## 11. SIGMA-LITE: Sigma-Derived Band-1c Lists (switch `SIGMA_ON`, `sigma_lite.py`, `kernels_sigma.s`)

Code: `sigma_lite.py` (switch, ledger hooks, evidence), `kernels_sigma.s` (two counted loops). Call hooks: `model_bn254_v6.compute_ledger` (lists row, list-node RAM, Band-1c shard count), `stor_bound.main` (`PI_TAB` on `E_0` and on every `L[k]`), `audit_bn_cm.py` (default check `sigma_lists_ok`, part `sigma`, ablation row `SIGMA_off`). With `SIGMA_ON = False` every hook returns the parent's value.

### 11.1 The lever

**Parent Band-1c.** Band-1c is `[2^{39.0}, 2^{44.0})`. Every degree-one ideal `q` of `O_h` with `g`-roots has one list. The list is a counting sort of all b-classes by `r_q(b)`, built by `list_p1`/`list_b1_p2` at `C_LIST_B1 = 7.90` Ir per entry plus `DC = 4.75` Ir per bucket.

The layout is per shell. The table holds one `8 B` `START` word per bucket, plus an end word. Each bucket is padded to `64 B` with the `C[0]` sink payload `ROW_VBASE + 0`; this padding is the parent's `P64`.

Rows use the parent's row path unchanged. `b1c_row` reads `START_k` and `START_{k+1}` with one `ldp`. Then `b1c_copy`, `b1c_flush`/`b1c_term` and `b1_page`/`b1_apply` run, all at `C_B1C_ROW = 33.0`. Padding words are applied to the sink, and that cost is already inside `C_B1C_ROW`.

**Derivation.** The automorphism `sigma` of `K_h` has order 3 and fixes `w` (§1). It therefore fixes `g = t^2 + (u+1)w + 2`.

For each orbit `{q, sigma q, sigma^2 q}`, only the `q` list is built, using the parent's kernels and charges. The other two lists are derived on the same node:

- **`sigma_list8`** maps every `64 B` block of the `q` array through `PI_TAB`. It handles entries and padding alike, at `14` ops per `8` words (`1.75` Ir/word). A second pass over the `sigma(q)` array gives `sigma^2(q)`.
- **`sigma_rebase8`** copies the `START` table and adds `LBASE_j - LBASE_q` (`1.75` Ir/word).

`PI_TAB` is defined by:

- `PI_TAB[b_off(b)] = ROW_VBASE + b_off(sigma b)`;
- `PI_TAB[0] = ROW_VBASE`, so the sink maps to the sink.

`PI_TAB` is read through `PI_BIAS = PI_TAB - 8 ROW_VBASE (mod 2^64)`.

The score offset `b_off` is a function of the class `{b, -b}`, and `sigma(-b) = -sigma(b)`, so `PI_TAB` is well defined on classes. No sign rule enters it.

**Format.** By Lemma S2, the derived lists have the same bucket sizes, padding and `START`-table format as the `q` list, word for word. No word is added to the parent's Band-1c format. The parent's per-list storage, row path and row prices therefore apply to all three lists.

### 11.2 Lemmas

**S1 (residue identity).** Let `q` be a degree-one prime of `O_h` and `r_q(b) in [0, p)` the residue of `b`. Then `sigma(q)` is the degree-one prime with `r_{sigma q}(sigma b) = r_q(b)` for all `b`.

*Proof.* The map `b -> r_q(sigma^{-1} b)` is a ring homomorphism `O_h -> F_p` with kernel `sigma(q)`. ∎

**S2 (derived list).** Assume the cell set is sigma-stable. Word `i` of the `q` array is `enc(b)` in bucket `k = r_q(b)`, or the sink. The derived word is `enc(sigma b)` or the sink.

By S1, `sigma b` has residue `k` mod `sigma q`. The derived array therefore equals the `sigma(q)` list built with representatives `sigma b`: same buckets, same padding, same table offsets.

A row `a` of `sigma(q)` reads the buckets of both roots `-+s`, keys `-+ s^{-1} r(a)`. A class `{c, -c}` stored under either representative lies in exactly the buckets of the roots `Q` with `a + c t in Q`. The hits, and the number of times each is counted, are therefore unchanged. The same holds for `sigma^2(q)`. ∎

**S3 (orbits).** `K_h / K_h^sigma` is cyclic cubic. Suppose a degree-one prime `q` with `p >= 2^{39}` had `sigma q = q`. Then its prime of `K_h^sigma` would be inert, so `q` would have residue degree 3, or ramified, so `p` would divide the discriminant. Neither holds, so `sigma q != q`.

`-c` is sigma-invariant. It is therefore a square mod `q` if and only if it is a square mod `sigma q`. So Band-1c lists come in complete orbits of three, and exactly one in three is built.

**Cell set.** The b-region and its shells are sublevel sets of the integer form `Q_G` of `stor_bound.py`, the form whose lattice counts give the storage proof. `stor_bound` asserts `S^T G S = G` exactly, and the check verifies that `S` is the transpose of `sigma`'s matrix, which is computed from `SIGMA_NUM` and `ZK_NUM`. Hence `Q_G(sigma b) = Q_G(b)`, and every shell is sigma-stable.

### 11.3 Ledger (`lists` row)

The charges per Band-1c orbit are:

| List | Per entry | Per bucket (per shell) | Per (list, shell) |
|---|---|---|---|
| Built list `q` | `C_LIST_B1 = 7.90` | `DC = 4.75` | — |
| Each derived list | `1.75` | `7` padding words × `1.75` + `1` table word × `1.75` | `<= 8` extra table words (end word + block rounding) × `1.75` |

The hooks implement this:

- `list_factor = (7.90 + 2 * 1.75) / (3 * 7.90)` on the parent's Band-1c entry term;
- `bucket_factor = (4.75 + 2 * (7 + 1) * 1.75) / (3 * 4.75)` on its bucket term;
- `extra_ir` for the remaining charges.

`extra_ir` contains:

- the derived-table block rounding;
- the master build of `PI_TAB` on `E_0`, at `2^{12}` Ir per b-class (`W * 2^{12} = 2^{63.35}` Ir);
- the broadcast of `PI_TAB` to all `2^{30}` list nodes, at the parent's `bcast_ls64` price of `1.035` Ir per `16 B` (`2^{81.05}` Ir).

The `lists` row goes from `78.256733128` to `77.456541594`. Every other row is unchanged.

| | Claim |
|---|---|
| `exp_run` | `82.975632618` |
| Shipped | `2^{81.617181533}` (computed `81.617181532`) |
| Stress: derived prices `x2` | `81.624240` |
| Stress: derived prices `x3` | `81.631264` |
| Stress: `PI_TAB` build and broadcast `x16` | `81.617466` |

### 11.4 Storage and placement

**`PI_TAB`** takes `2^{55}` B: `8 B` per offset `b_off < 2^{52} - 2^{48}`, since `stor_bound` `sink_ok` asserts `ROW_VBASE + CB1 < 2^{52}`. The master copy is on `E_0`, and every `L[k]` holds a copy. `stor_bound.py` adds it to both:

- `E_0 <= 2^{63.7332}` B (`13.299` EiB);
- `L[k] <= 2^{63.8283}` B (`14.21` EiB, `1.79` EiB headroom);
- machine total `<= 2^{98.7557}` B pointwise (run value `machine_total_log2 = 98.755630`, rounded outward; `PI_TAB` adds `(2^{30} + 1) 2^{55}` B). `ram_ok` compares the run value with the declared exponent `machine_log2 = 98.7557` (`declared.json`).

**Placement.** The three lists of one orbit for one (sub-band, shell) are co-located on one list node. This is the indivisible allocation unit, so `sigma_list8` and `sigma_rebase8` run node-locally with no transfer.

Units are packed next-fit into shards of capacity `cap = 23 * 2^{59}` B. A new shard opens when the next unit does not fit. So every shard holds `<= cap` pointwise, every closed shard holds `> cap - max_unit`, and a sub-band needs at most `ceil(bytes / (cap - max_unit)) + 1` shards. Because a shard may hold up to `cap`, the pointwise list-node bound is `stor_bound`'s `L[k] = cap + 2^{57}` B scratch `+ N_sc (16 KiB + 32 B)` staging `+ 1072 SA` metadata `+ 2^{55}` B `PI_TAB` `<= 2^{63.8283}` B `< 2^{64}` B (`declared.json` `list_node_log2`; `layout_check` verifies the run value against it). The inputs are upper bounds (`sigma_lite.band1c_unit_and_bytes`):

- **Cells per list.** `<= W = |E_b+| <= 2^{51.353709}`, from `stor_bound.cnt_b_up`. It is a lattice-point count: the volume of the radius-padded body, `sqrt(R) + h` with `h = max_{+-} sqrt(v^T G v / 4)` the half-diagonal of the fundamental cube, which bounds the covering radius, halved for sign classes. The shells partition `E_b+`.
- **Per (list, shell).** `p < 2^{hi}` buckets of `8 B` `START` plus `<= 56 B` padding, plus an `8 B` end word and a `256 B` builder tail.
- **Lists per sub-band.** `<= 1.001 * 0.5 * (pi_U(2^{hi}) - pi_L(2^{lo}))`, with Dusart's (2010) bounds:
  - `pi_U(x) = x/ln x (1 + 1/ln x + 2.51/ln^2 x)` for `x >= 355,991`;
  - `pi_L(x) = x/ln x (1 + 1/ln x + 2/ln^2 x)` for `x >= 88,783`.

  Dusart bounds rational primes only. The number of eligible lists (degree-one ideals with `g`-roots) per rational prime uses the parent's modeled density `1.001 * 0.5`, an inherited model input (the same factor as in the parent's `lists` row and shard count), so the shard bound below is model-dependent. The trivial rigorous count (`<= 6` degree-one ideals per rational prime) would give about `6.6 * 10^9 > 2^{30}` Band-1c shards and is not used. Dusart over `li` is `1.0007` and `1.0006` on the two sub-bands.

Result:

| Sub-band | Shards | Max unit |
|---|---:|---:|
| `[39, 41.4286)` | `76,206,372` | `2^{55.95}` B |
| `[41.4286, 44)` | `470,383,514` | `2^{56.01}` B |

The total, with the parent's Band-1a/1b counts, is `715,134,661 <= 2^{30}` under that density model. Band-1c could hold `1.66x` its bounded bytes before the `2^{30}` node count binds. Storage abort stays `0.0`.

### 11.5 Evidence (`sigma_lite.verify_sigma`)

**Default check `sigma_lists_ok`.** It uses 2 completely split primes `> 60`, `>= 1500` classes and 6 rows per line, and checks:

- **Prices.** `sigma_list8` and `sigma_rebase8` run in `v25_verify`'s emulator (`_B1CPU`, the `b1c_e2e` CPU) at exactly `14` ops per `8` words, which equals the ledger constants.
- **Register scan.** Neither segment uses `x18` or writes `x30`, and each writes only `x0..x15`, `x19`, `x20`.
- **Layout.** The Band-1c shard bound is recomputed from the inputs above (Dusart prime-count bounds and padded lattice-point counts; the eligible-list density 1.001 x 0.5 is the inherited model input disclosed in §11.4), and the total is `<= 2^{30}`.

**Chain.** On each prime, with the real `K_h`, `O_h` basis, `sigma` and `g`-roots:

1. **Algebra.** The check verifies:
   - `sigma`'s matrix equals `stor_bound.S^T`;
   - `Q_G` is exactly invariant;
   - the cell set is sigma-stable;
   - the sign rule equals `v20_lat_b2._canon_cone_ref`;
   - the QR status of `-c` agrees across the orbit;
   - Lemma S1 holds on every cell.
2. **Build.** The `q` list is built in the parent's layout. The `sigma(q)` and `sigma^2(q)` lists and tables are then derived by the emulated kernels. They must equal, word for word (entries, sink padding and `START` table), the lists built directly for `sigma^j(q)` from their own roots with representatives `sigma^j(b)`. Some representatives change sign under the production rule; the counts are reported.
3. **Rows.** The parent's unchanged `b1c_row`, `b1c_copy`, `b1c_flush`, `b1c_term` and `b1_page` + `b1_apply` run on all three lists. Each ideal gets two lines, one per root, with one score node per row. Per (row, offset), the score bytes must equal the literal count `[r(a) + s r(b) = 0] + [r(a) - s r(b) = 0]` mod `sigma^j q`. The sink must receive exactly the padding words of the buckets read, and no other address may be written.

**Part `sigma`.** It uses 4 primes `> 200` with `>= 3000` classes, plus one prime with `>= 6000` classes, so that rows copy buckets of up to 5 blocks.

### 11.6 Ablation

The `part="ablation"` state `SIGMA_off` gives back the parent `bn254-c6-v53-inpl9-boot2gate-pi`:

- the claim of the parent `cbfc03c9` (provenance: its declared claim string);
- `exp_run`;
- all 16 declared rows (`sigma_off_reproduces_parent_v53`).

Its shard count is `650,965,128` and its `L[k]` is `2^{63.8251}` B.
