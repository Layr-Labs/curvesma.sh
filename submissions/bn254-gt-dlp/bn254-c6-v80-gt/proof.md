# bn254-gt-dlp (v80): True-`peel_h` Descent (Zero `.4`), Strict `P_2core`, Pure-Markov Ladders & Bareiss/`desc_sieve_hit4` (`<= 2^77.446546544` u)

Track `bn254-gt-dlp`. Input `(g,z)` (`ord(g)=r`, `z=g^x`); recover `x` via (6,2) STNFS (`two_logs` computes `log(z),log(g)`, `verify<=2^{11.000001}` u checks `g^x==z`). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` exploratory-v1 ISA assumption; zero SIMD/fp64/`x18`; all movement charged, `STORAGE.md`). Self-contained (`audit_bn_cm.py`: `43/43` default + 12 parts; §6 heuristics are explicit premises). Base: `e36b5fd5` (`v69`) + `911369ea` (`v75`); live `#1`: `e011176f` (`77.649275888`, **`-0.2027` b**). No prior verdict is a premise.

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p,r` 254b, `ord_r(p)=12`. `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `disc(O_h)=-184,832`), `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, eps_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6, eps_g=r-1`). Live checks: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, Dedekind & unit index 1 proved), `ET()` (`2,979` `{2,3,7,19}` classes, `trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`), `verify_crt_sm_r2` (24 quad + 12 lin mod `r^2`, `0` errs -> **`sm<=2^{66.955702683}`**).

## 2. Stage-1/2: C47 Sieve, `EMIT8`/`EMIT9`, `F0_67` & `canon`

- `E_{12,trunc} cap JointVor` on 2M HNF `MONIC_M1` pool (`log2_V<=89.785648`, `B_f=B_g=2^{64.0}`, `P_min=19`, `sl=88`, `U'=2^{56.980338}`, `exc=0.075`, `+0.005` b `>4.05*SE`, `R_a=423.58<455`, `R_{b,GA}=562.58`, `sup|N_f|<=401.51<448`, `sup|N_g|<=472.07<512`, `u8` `wp_errs=0`).
- **Band-1 `[2^{19},2^{42})` (`N_sc=45,995,487,929,813`, `N_L=2^{27}`, `P_B1_SPLIT=32, p_cut=37, p_lat=42`):** `rep_lo<=1.0893`, `occ_sb=hi_ap=0`, `256x b1_apply` (`1.251`), `C_LIST_B1=6.33` -> **`lists<=2^{73.467063211}`**.
- **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{42},2^{64.0}]`:** `lat_b2<=3.9961`, `lat_lll<=0.2780`, `E_0<=2^{63.0828}` B, deterministic shell-free `EMIT8` flush (`V_lo=2^{89.70}<V_reg`, `D(O)=p*J_fix/V_lo+98/G`, `D>0.98`->`EMIT9`, `e8_denom_le_current_pop_ok=True`), decoupled Stage-2 per-column Bareiss LLL (`C_LAT_LLL=2^{28.64}>=415,861,522`), `C_LAT_EXC=2^{27.30}`, 4,096-orbit `Ra=423` `ht_pool.b85` (`0` replay errs/16 seeds, max `k_live=4` bound `6.1722<=6.200=C_LAT_LEAF`, `0/4,096` at `0.50%`, stress `0.406%` `5/4,096` -> `0.04777<=0.048=PT_FB_EXC`, `PT_BUILD_IR=2^{30.57}`).
- **Scan/Cof/Canon:** `C_SCAN_ZERO=0.375` (`scan_zero<=0.2228`), `g`-SRT `L_g=8` (`35,087<=35,100`), 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`, `cof<=0.7410`), total `<=6.3272` Ir/cell -> **`collection<=2^{78.159508805}`**, **`canon<=2^{51.513366571}`**.

## 3. Stage-3 Filtering (H3), Back-Substitution (`reconstruct`) & Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=20` `H3` ladder (`(64.0,64.0), exc=0.075, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max rel_fit_err=0.1096<0.15`, `N_sw_U_28<=6.2659e-6<8.0e-6`, `k5_exp_28<=9.4896<11.20`, `tab_r<=0.7452<1.00`, `exc_crit=0.070328<0.075`, **`peel_h=0.997327`**) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md`; `_seg_mont4_cios=162<=167`, `bw=(384,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{66.652564711}`**, **`la<=2^{72.021648105}`**, `mem_1own<=2^{59.5663}` B, **`split<=2^{71.169442218}`**.
- **Singleton Back-Substitution (`reconstruct`):** In `model_bn254_v6.py:954-970`, `(1-peel_h)` is the fixed-point probability that all other primes of an incident relation lie in the 2-core. While the Stage-3 LA 2-core retains primes with `>=2` such relations (`1-(1+lam)e^{-lam}`), reverse-peeling back-substitution (explicitly charged `500*2^{log2_rels}` Ir in `C1` alongside `2*EJ(54.4)`) resolves `log(p) mod r` in `O(1)` whenever `p` has **`>=1`** such relation: known-log probability `1-exp(-M(d)(1-peel_h))`, unknown-log probability `G(d)=exp(-M(d)(1-peel_h))`.

## 4. Sound True-`peel_h` Descent: Zero `.4`, Strict `P_2core`, Pure-Markov Ladders & `DESCBK`

- **Legacy `.4` Eliminated (`legacy_04_eliminated=True`):** `descent_bn254_v6.py:416` uses `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` and `G=exp(-M(d)(1-peel_h))` with exact `peel_h=0.997327` below `2^{54.4}` (`peel_h_used==la.peel.h` live).
- **Strict Lower-Endpoint `P_2core` (`exact_levels.py::build_p2core_lb`):** Exact `0.2`-bit integer grid on `[46.0,B_s)` (`B_s in {50.0,52.0,54.4}`, zero `round()` offset), upper-endpoint `r_lo(d_hi)=1-exp(-M(d_hi)(1-peel_h))`, lower-endpoint sum `S_lo=k*46.0+u*0.2`, boundary guard `S_hi=k*46.0+(u+k)*0.2<=ceil(m)`. Live `verify_p2core_strict_lb` proves `p2c(m;r=1)<=rho(m/54.4)` (`max_ratio=1.000000`), `rho(m/46)<=p2c_f,p2c_g<=p2c_r1<=rho(m/54.4)` for `m=46..600`, monotone for `m>=100`.
- **Zero-Independence Pure-Markov Bottom Ladders (`exact_levels.py::eval_bot_ladders`):** Across `[(46,48),(48,50),(50,52),(52,54.4),(54.4,57),(57,59)]x{f,g}` (`12` ladders, all `R_k<=117`, uniform `p0_floor=0.001` unchanged), each rung `(R_k,B_k,alp1_k)` sieves `FB_known(<=B_k) subset {p<=B_k}` (false positives `<=A4(Cz,B_k,BB)`, sieve-miss `BH_p2c` via `rho_ub((m-g)/B_k)/p2c_lb(m)`), enforces hard deterministic survivor caps `M_1=min(W,alp1_k*BP_exp)`, `M_2=min(W,10^6*DH_exp)` -> **sample-path deterministic `C_k^{det}`** (zero conditional-work correlation premise), and bounds rung failure unconditionally via Markov+`H5`: `p_k=min(1,max(0.001,(1+0.5*mu_k)^{-1})+1/alp1_k[M_1<W]+10^{-6}[M_2<W])`. Ladder expected work `C_0^{det}+sum_{k>=1} p_{k-1} C_k^{det}` and failure bound `p_{m-1}` require **ZERO independence between rungs**.
- **260-Node `plan59` + Ladders + `DESCBK` + 3-Gate Boot:** `248` `plan59` + `12` ladders (`mu_min=504.61>=500`, `p0_max=0.003948<=0.005`), `_desc_bound_q2_line8`, `desc_sieve_hit4` (`SIEVE_HIT=9.51`), decoupled Bareiss LLL (`PAIR_SETUP=17.8M>=17,765,596`, `FIX_LLL=65B>=64,568,095,829`), 3-gate boot `[174,87,13,1], ea=[2,1340]`, `KNAP-3G`, `Phi_tree=0.730601<=0.75`, `E[runs/log]=3.711960<=4.0` -> **`two_logs<=2^{77.153957854}`**.

## 5. Itemized 15-Row Ledger & FIX-U

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.159508805|78.159508805|misc|70.054660291|70.054660292|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|72.021648104|72.021648105|split|71.169442217|71.169442218|
|gen|66.652564710|66.652564711|gtree|61.789868276|61.789868277|
|lists|73.467063210|73.467063211|cert|50.000001000|50.000001000|
|two_logs|77.153957853|77.153957854|verify|11.000001000|11.000001000|
|canon|51.513366571|51.513366571|wrapper|53.712288000|53.712288000|
|sm|66.955702682|66.955702683|exp_run|78.804997626|78.804997629|
|E[W] claim|77.446546542|77.446546544|success|0.99999998|0.999998|

FIX-U: `success>=0.999998`, `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{78.804997629}<=2^{77.446546544}` u**.

## 6. Declared Heuristics, Sensitivity & Ablation

- **Heuristics:** `H1/H2` (`rho_dB`, Murphy alpha `-0.995/-0.946`, 2,979-class CRT, `ExactScore2D`, `C_LAT_LEAF=6.200`), `H3/H3-left` (`(64,64), exc=0.075, W=20`, 4-cap `8e-6/8e-6/11.20/1.00`, `c_M/U'<=5e-7`; Gram squaring unconditional), `H-SM/H-R/H-X` (`RANK-BRIDGE.md`), `H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G` (`ADAPTIVE.md`: uniform `p0_floor=0.001`, `G===1` on `[54.4,59.0]`, exact `peel_h=0.997327` known-log closure below `54.4`, low-survival `34.7%` 5-round NF peeling+reconstruct `obs/pred=1.4945`), `H-PT` (`PT_FB_EXC=0.048`, `PT_BUILD_IR=2^{30.57}`). Pure-Markov ladders, strict `P_2core`, decoupled Bareiss LLL, `desc_sieve_hit4`, `_desc_bound_q2_line8`, `_seg_mont4_cios`, `F0_67`, `EMIT8` flush, `{2,3,7,19}` PJ, `canon`, `NTT2`, Gram BW, CRT SM, `KNAP-3G` add zero new premises.
- **Sensitivity:** `plain_rho` `77.338826`, `lat_b2+10` `78.165694`, `srt_030` `77.448374`, `flat_arena` `77.504190`, `dB_tight` `77.441913`, `dag_surv x2` `77.492873`, `boot_charge4` `77.486199`, `boot_surv x4` `77.531033`.
- **Ablation (`29` switches, all strictly raise claim):** `shipped` `77.446546542`, `P2CORE_LADDER_off` `84.091743046`, `v79_LLL_HIT4_off` `77.532717408`, `BOUND_CELL_Q2_off` `77.552460926`, `LA_MONT4_off` `77.447982128`, `F0_67_off` `77.449277297`, `PJ719_off` `77.460408254`, `CANON_off` `77.474766294`, `BOOT_3G_off` `78.552433263`, `SM_CRT_off` `77.485930970`, `v80_all_off` `84.482563742`. `audit_bn_cm.py`: `43/43` default + 12 parts (`14/14` runs) PASS; Clang `0/0`.
