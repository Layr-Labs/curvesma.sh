# bn254-gt-dlp (v83): 100% True-`peel_h` & Exact `B=66` Incidence Descent, Schedule-Matched Abel Bareiss (`41B`/`11.8M`), Computed-Branch `q2` & Live `66/66` Filtsim (`<= 2^76.188562519` u)

Track `bn254-gt-dlp`. Input `(g,z)` (`ord(g)=r`, `z=g^x`); recover `x` via (6,2) STNFS (`two_logs` computes `log(z),log(g)`, `verify<=2^{11.000001000}` u checks `g^x==z`). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` exploratory-v1 ISA assumption; zero SIMD/fp64/`x18`; all movement charged, `STORAGE.md`). Self-contained (`audit_bn_cm.py`: `46/46` default + 14 parts; §6 heuristics are explicit premises). Improves live `#1` `adbe9d58` (`76.257226065`) by **`-0.0687` b**. No prior verdict is a premise.

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p,r` 254b, `ord_r(p)=12`. `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `disc(O_h)=-184,832`), `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, eps_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6, eps_g=r-1`). Live checks: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, Dedekind & unit index 1 proved), `ET()` (`2,979` `{2,3,7,19}` classes, `trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`), `verify_crt_sm_r2` (24 quad + 12 lin mod `r^2`, `0` errs -> **`sm<=2^{67.588227891}`**).

## 2. Stage-1/2: C47 Sieve, Split Band-2 (`PT` + `v43b`), Schedule-Matched Abel Bareiss, `q=8` Barrett + `r3` `F0_67`

- `E_{12,trunc} cap JointVor` on 2M HNF `MONIC_M1` pool (`log2_V<=88.119045`, `B_f=B_g=2^{66.0}`, `P_min=19`, `sl=88`, `U'<=58.931955`, `exc=0.0300`, `+0.005` b `>4.2*SE`, `R_a=384.71<410`, `R_{b,GA}=510.95`, `sup|N_f|<=394.84<448`, `sup|N_g|<=470.41<512`, `u8` `wp_errs=0`).
- **Band-1 `[2^{19},2^{41})` (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, p_cut=36, p_lat=41`):** `rep_lo<=1.0606`, `occ_sb=hi_ap=0`, `256x b1_apply` (`1.251`), `C_LIST_B1=6.33` -> **`lists<=2^{71.694140225}`**.
- **3-Subband Band-2 `[2^{41},2^{66.0}]`:** Band 2A `[41,62]` uses All-64-Shell `EMIT8`+`EMIT9` (`E_0<=2^{62.5986}` B, `V_lo=2^{88.00}<V_reg`, `e8_denom_le_current_pop_ok=True`), 4,096-orbit `Ra=384` `ht_pool.b85` (`0` replay errs/16 seeds, max `k_live=4` bound `6.0704<=6.071=C_LAT_LEAF`, `0/4,096` at `0.50%`, stress `0.396%` `7/4,096` -> `0.05353<=0.054=PT_FB_EXC`), and live-emulated `v80` incremental `pt_pair` + outward `pt_e3_build` (`PT_BUILD_IR=2^{29.50}=759.25M>=756.69M` bound). Band 2B-lo `[62,64.25]` (`lem[2]=+0.386>0`, `k>=3`) and Band 2B-hi `[64.25,66.0]` (`k>=2`) run direct `v43b`.
- **Schedule-Matched Abel-Summation Bareiss LLL (`bareiss_kernels_ok=True`, `swap_back_sr_zero_ok=True`):** Exact 2-stage `((3,4),(24,25))` matching `v20_lat_b2.ht_orbit` backed by 4 live-emulated Bareiss kernels (`_bareiss_vec_sub2x2` `109`, carry-preserving `_bareiss_div_knuth`, `_bareiss_swap_u3d1` `116`, `_bareiss_swap_u3d2` `207` Ir) proves Band-2 LLL `<=287.46M/317.40M/327.32M <= 288M/318M/328M`, + per-level `d_k,d_{k+1}` limb proof (`C_LAT_EXC=60M>=57.91M`, `C_LAT_EXC_2B=235M>=230.13M`) -> `lat_b2<=4.8488`, `lat_lll<=0.8719`.
- **Scan/Wraparound Barrett + `r3` `F0_67`/Canon:** `C_SCAN_ZERO=0.375` (`scan_zero<=0.2250`), `g`-SRT `L_g=8` (`35,087<=35,100`), precomputed-NTT cyclic-wraparound `q=8` Horner-Barrett `f`-SRT (`L_f=51`, `F_NODE_SP=133,068,856,995,751,280`, chunk `BC=2^{54}-K-2`, explicit `72*2^{54}` B Barrett NTT scratch, `F_0<=2^{63.9250}` B `<2^{64}` B, `barrett_q8_wrap_errs=0/200`) + live-emulated `r3_shoup_bfly` (`3*2^{k-2}` for `k<=53`) on 6-limb leaves (`F0_67_ON=True`, `cof<=1.7021`), total `<=8.7083` Ir/cell -> **`collection<=2^{76.953708282}`**, **`canon<=2^{52.144528512}`**.

## 3. Stage-3 Filtering (H3), Live `66/66` Filtsim, Back-Substitution, Left-Child Split & Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(66.0,66.0), exc=0.0300, TEXC_REL=2.0e-6`, 86/86 zero-loss, `min_ncols_28=58>=50`, `max rel_fit_err=0.1427<0.15`, `N_sw_U_28=2.225e-6<2.60e-6`, `NC27=2.70e-7`, `k5_exp_28=9.4936<11.20`, `tab_r=0.7452<1.00`, `exc_crit=0.025289<0.0300`, **`peel_h=0.997865`**; live `verify_live_filtsim_ladder(seed=10)` runs at exact production `(66.0,66.0,exc=0.0300)`: `U18=2.3e-5 > U19=1.1e-5 > cur20=6.915e-6`, `0` kernel/backsub/col errors) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md`; `_seg_mont4_cios=162<=167`, `bw=(512,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{67.757258609}`**, **`la<=2^{73.424082934}`**, `mem_1own<=2^{59.5987}` B. Exact left-child single binary prime product tree `split_ntt3_parts` (`C=2^{48}`, `ram<=2^{63.6746}` B `<2^{64}` B) -> **`split<=2^{71.481003926}`**.
- **Singleton Back-Substitution (`reconstruct`):** `(1-peel_h)` is the fixed-point probability all other primes of an incident relation lie in the 2-core; reverse-peeling back-substitution (`500*2^{log2_rels}` Ir charged in both `C1` and `misc`) resolves `log(p) mod r` whenever `p` has `>=1` such relation: known-log prob `1-exp(-M(d)(1-peel_h))`, unknown-log prob `G(d)=exp(-M(d)(1-peel_h))`, using exact main-sieve smoothness bounds `lf=lg=66.0` in `M(d)=6*2^{log2_rels-d}*rho((n_main-d)/66)/rho(n_main/66)` identically to `DZ`.

## 4. Sound 100% True-`peel_h` & `B=66` Incidence Descent, Computed-Branch `q2`, 26-Bin Ladders (`R<=124`) & `DESCBK`

- **Legacy `.4` Eliminated & Exact Main-FB Incidence (`legacy_04_eliminated=True`, `h5c_incidence_matches_main_fb_ok=True`):** `descent_bn254_v6.py` enforces `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` and exact `G=exp(-M(d)(1-peel_h))` with `peel_h=0.997865` below `2^{54.4}` (`peel_h_used==la.peel.h` asserted live), with `lf=lg=66.0` (`u_main=n_main/66.0`, `d/66.0`) identically to `DZ` in `f`, `f_jr`, and `build_p2core_lb`.
- **Computed-Branch `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`):** Live-emulated in `fd_bounds.py` (`0` errs, `desc_bound_max_ov=13.625<=13.7`, exact integer `theta_min_ratio=0.70958>=0.709` across all `R=8..124`).
- **Strict Lower-Endpoint `P_2core` & 26-Bin Single-Counter Zero-Indep Ladders (`exact_levels.py`):** Exact `0.2`-bit integer grid `(460+2*i)/10` on `[46.0,B_s)` with `bm=66.0` (`verify_p2core_strict_lb` `max_ratio=1.000000`, `bm_f=bm_g=66.0`). Across `52` bottom bins and laddered `plan59` rows (`R_0<...<R_m<=124`, EVERY radius `2..124` verified exact by integer $\theta_{\mathbb{Z}^{12}}$ in `verify_cells_theta`), each rung runs deterministic sieve/setup `W_det` plus a single live post-sieve instruction counter cap `alp*W_post_ub` using **ONLY `H5-W` upper-moment expectations (`C9+Ah`, `C0+Ah`) — ZERO lower-bound `At` in any Markov cap**. Ladder work `C_0+sum_{k>=1} p_{k-1} C_k`, failure `p_{m-1}` (**ZERO independence between rungs**).
- **300-Node `plan59` + Schedule-Matched `DESCBK` + 3-Gate Boot:** `mu_min>=500.74>=500`, `p0_min>=0.00102>=0.001`, `p0_max<=0.004864<=0.005`, 41-insn `seg_desc_sieve_hit8` (`SIEVE_HIT=6.39`, `9/9` live), schedule-matched Abel Bareiss (`PAIR_SETUP=11.8M>=11.798M` live 5-stage; `FIX_LLL=41B>=40.693B` 2-stage `((11,40),(9,10))` matching `boot_dp`), 3-gate boot `[174,87,13,1]`, `KNAP-3G`, `Phi_tree<=0.589709<=0.60`, `E[runs/log]<=2.437295<=2.50` -> **`two_logs<=2^{75.450929473}`**.

## 5. Itemized 15-Row Ledger & FIX-U

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.953708|76.953709|misc|70.184641|70.184642|
|chi_setup|65.712288|65.712288|fb|69.924416|69.924417|
|la|73.424083|73.424083|split|71.481004|71.481004|
|gen|67.757259|67.757259|gtree|64.294760|64.294761|
|lists|71.694140|71.694141|cert|50.000001|50.000001|
|two_logs|75.450929|75.450930|verify|11.000001|11.000001|
|canon|52.144529|52.144529|wrapper|53.712288|53.712288|
|sm|67.588228|67.588228|exp_run|77.547015|77.547015047|
|E[W] claim|76.188563|76.188562519|success|0.99999996|0.999999|

## 6. Explicit Heuristic Premises (Exploratory-v1) & Failure Budget (`FIX-U`)

- **Premises:** `H1` (norm smoothness on `E_{12,trunc} cap JointVor`, 2M HNF pool + passive `{2,3,7,19}` Jensen), `H2` (Band-2 lattice smoothness), `H3` (9-scale `2^{20}..2^{28}` zero-loss filtering ladder, 86 runs, `TEXC_REL=2.0e-6`), `H-SM`/`H-R`/`H-X` (rank bridge & BW controllability/observability; `RANK-BRIDGE.md`), `H5`/`H5-W`/`H5-C` (descent yield, survivor upper moments, exact `peel_h` & `lf=lg=66.0` Dickman incidence back-substitution), `H-PT` (4,096-orbit `ht_pool` / `pt_pop` fallback & build statistics), `H-EB0..3G` (3-gate boot 256-lattice DP + miniature towers `u=-3,5`: `6/6` point `>=0.5`, `5/6` 95%-CI `>=0.5`, `BA=4`->`76.244686`, `4x`-surv->`76.314758`).
- **Failure budget (`FIX-U`):** `main_matrix<=4.025e-8`, `split_abort<=6.35e-13`, `unified_run_meter<=4.26e-11`, `miller_rabin_64r<=1.74e-18`, `group_order_boot_and_sm<=2.52e-62`, `storage_cap_abort=filt_cap_h3=descent_wald=0` -> `succ_exact=0.99999995>=0.999999`, `K_gate=7,194,237,382,984,108,115`, `E[W]<=1+(K/2^{64})*2^{77.547015047}<=2^{76.188562519}` u.
