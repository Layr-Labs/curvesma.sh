# bn254-gt-dlp (v109-gt): Deep64 Bareiss LLL (`5.865`/`0.043`), `+ls64` R8 NTT, 6D+6D `K=64` & `BA=8.0` (`<= 2^75.646643510` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, order `r`); if `z==1` output `x=0` (`O(1)`); else recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`verify <=14,389,100` Ir `<2^{11.000001000}` u). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64` `LD64B`/`ST64B` exploratory-v1 ISA assumption; no SIMD/DC ZVA/fp64/TABM/C/`x18`; all movement & 2-phase drain charged, `STORAGE.md`). Self-contained (`audit_bn_cm.py`: `47/47` default `<7.5s` `<55 KiB` stdout + 14 parts incl. `9/9` `boot_evidence`). No prior verdict is a premise.

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254 (`u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `C_6` tower `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `O_h=ZK_NUM/3`, `disc=-184,832`). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`eps_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`eps_g=r-1`), verified live (`min_lo=+0.449890`, `unit_index1_proved=True`). `{2,3,7,19}` Passive Jensen (`2,979` exact `Fraction` classes). CRT SM mod `r^2` (`DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{65.512745118}` u**.

## 2. Stage-1/2: Sieve, Deep64 LLL + Pooled HT (`5.865`), `+ls64` R8 NTT & Stage-3 LA

- `E_{12,trunc} cap JointVor` (`log2_V<=88.291537`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`).
- **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305`):** `256x b1_apply`, `b1c_row` (`21.15`), `16x b1_row_sec` (`4.13`), `C_LIST_B1=5.78` (`5.7773`) -> **`lists<=2^{71.626598781}` u**.
- **Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9245`, `lat_lll<=0.1126`, `C_LAT_LEAF=5.865`):** 64-shell `448 KiB` `EMIT8` (`E_0<=2^{63.9505}` B), 2-cand DP `C_LAT_EXC=2^{25.15}`, 2-phase drain (`0` hooks, `EMIT9` `1.27150<=1.272`). **Unconditional `K_LIM`-Guarded Exact-Integer Sylvester Bareiss `Deep64` LLL (`v20_lat_b2.deep64_post`, `descent_bn254_v6.verify_live_bareiss_12d_lll`):** after 7-stage Bareiss `(24/25)`, runs `<=64` backward-scanned deep insertions (`delta=999/1000`) guarded by `Ns[j]<2^{a_{j+1}}` (`a=[44,87,130,172,213,254,295,335,374,414,452,490]`), guaranteeing `0` div errs, `0` limb overflow, and deterministic WC **`247,974,873<=2^{27.89}=C_LAT_LLL`** (`deep64_proved=True`). Tighter Gram-Schmidt profiles lower PT+FP (`PT_BUILD_IR=2^{27.19}`, `PT_ROWS=1.013>=1.01198`, `PT_CANDS=1.027>=1.02674`, tightened stress gate `1.25%` -> **`PT_FB_EXC=0.043`**) and 4,096-orbit pooled `ht_pool.b85` (`ir` `5.7349+/-0.0234`, conservative `ceil(gauss*16)/16` `1.8416+/-0.0191`, `0` live replay errs) -> **`pooled_bound=5.8640<=5.865=C_LAT_LEAF`** (`C_LAT_EMIT=4.605`).
- **Scan, Stage-B & `+ls64` Radix-8 `sqrt(2)` NTT (`KERNELS.md` §2):** `C_SCAN_ZERO=0.208` (`scan_zero<=0.2160`), `reg_bingcd8` `26,400`, `F0_67_ON`; live-emulated `r8_clamp/noclamp_hoist_tw_x16=1,123/1,087` Ir + 4 proved tiers (`26.20/26.52/27.90`, `k=56` `44.20`) -> **`cof<=0.5233`**, **`collection<=2^{76.541571761}`**, **`split<=2^{69.385501617}`**, **`gtree<=2^{61.143948317}`**, **`canon<=2^{50.071732417}`**.
- **Stage-3 H3 & Gram BW LA:** 9-scale `2^{20}..2^{28}` `W=14` H3 ladder (50/50 zero-loss, `min_ncols_28=76`, `exc_crit=0.037352<0.0387`) -> Cauchy-Binet Gram BW (`RANK-BRIDGE.md`; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B) -> **`gen<=2^{64.715243370}`**, **`la<=2^{70.139794078}`**.

## 3. Stage-4: 6D+6D `K=64` Descent, `+ls64` Bareiss LLL & `BA=8.0` Boot

- **6D+6D Inc `K=64` (`DESC_B1_6D6D_ON=True`, `ADAPTIVE.md` §1):** Exact `U[R]=(sum dp6[m]*P6[R^2-m]-1)/2` (`R in [2..117]`, `0` errs), `ov<=1.0481`, storage `<=2^{78.06}` B across `<=1,092,189<<2^{27}` list nodes, `25,880`-hit parity (`0` errs/OOB).
- **`+ls64` Bareiss LLL & 1,036-Node DAG:** `verify_bareiss_ls64` (`0` errs) proves uncapped **`FIX_LLL=35.8B>=35,743,665,310`**, `H-EB3` **`C_LLL_EB=1.50B>=1,494,443,425`**, `PAIR_SETUP=8.417M`. 944-row `plan59` + 92 bottom leaves (`bot_mu_min>=1,682.17`, DAG `mu_min>=500.51`, `Phi_tree<=0.526963`, `E[runs/log]<=2.113997`).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,14,1]`, `BA=8.0`, `BOOT_ALPHA_G=0.0`, `ADAPTIVE.md` §1):** `P(Abort)===0`, `H-EB2` eliminated (`pair_loss===0.0`). `H-EB1` is an explicit `exploratory-v1` smoothness transfer premise at `BA=8.0` (`1/8=12.5%` lower envelope, `>40x` below continuous Dickman-Buchstab), corroborated in `part="boot_evidence"` (`9/9` PASS) across 3 independent axes: (1) `498/512` `1711`b `B[0]` `<=2^{24}` + scaled 3g+cap (`prod/rand=0.9969..1.0199`, `r=+0.0098`); (2) **`prod_rho_b0_b1_256_audit` (unbiased Brent-Pollard rho on `256` `1711`b lattices, zero `p-1` bias, `j=9,10` replayed `0` errs):** `(2^{24},2^{28}]` `B[0]=38/249` (`0.1526/n`) vs `B[1]=31/214` (`0.1449/n`, `B0/B1=1.054`) vs `rand=30/249` (`0.1205/n`, `B0/rand=1.267`); all `>2^{24}` `B[0]=68` (max `34`b) vs `B[1]=49` (max `35`b) vs `rand=61` (`B0/B1=1.193`, `B0/rand=1.115`); (3) **4-rung exact ladder (`u=-3,+5,-15,-7`) up to `norm/LB=9.92/9.99` (`u=-7`, `N=8,000`, ALL 32 pos+8 neg replayed `0` errs):** `B[0]` `cap_A=14` `20/16.23=1.2319` CI `[0.7322,1.7889]` (`>5.8x` above `1/8`), binding `cap_A=3` `7/3.98=1.7600` CI `[0.5136,3.2632]`; non-shortest LLL control `B[1]` `cap_A=14` `17/12.88=1.3203` (`B0/B1=0.9330`), `cap_A=3` `5/3.11=1.6077` (`B0/B1=1.0947`, zero `B[0]`-selection depletion). -> **`two_logs<=2^{74.895979983}` u** (`boot_prob>=4.5339e-17`).

## 4. Itemized 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.541571760|76.541571761|misc|68.613300045|68.613300045|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.385501617|69.385501617|
|gen|64.715243370|64.715243370|gtree|61.143948316|61.143948317|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.895979982|74.895979983|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|77.005094594|77.005094595|E[W] claim|75.646643508|75.646643510|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.486e-13` + meter `t_run=2^{112}` `<=2.921e-11` + MR `<=1.735e-18` + group/SM `<=4.261e-60` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{77.005094595}<=2^{75.646643510}` u** (`7564664351/100000000`, `gcd==1`).

## 5. Declared Heuristics, Sensitivity, Ablation & Audit

- **Heuristics:** H1/H2 (`rho_dB`+alpha `-0.995/-0.946`, `{2,3,7,19}` CRT, `ExactScore2D`, `JointVor`, `C_LAT_LEAF=5.865`, Chebotarev caps); H3/H3-left (9-scale `2^{20}..2^{28}` 50/50 zero-loss, caps `3.5e-6/11.20/1.00`, `c_M/U'<=5e-7`); H-SM/H-R/H-X (`RANK-BRIDGE.md`); H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3 (`ADAPTIVE.md`, `H-EB2` eliminated, zero LLL abort, `BA=8.0`, `cap_A=14`); H-PT (`DELTA=1.50%`, `C_LAT_LEAF=5.865`, `PT_FB_EXC=0.043`). No new heuristic family is added.
- **Sensitivity:** `plain_dickman_rho` `75.519081`, `lat_b2+10` `76.518172`, `srt_030` `75.648339`, `flat_shared_arena` `75.716085`, `dB_tighter` `75.642782`; `2x`-`BA` (`BA=16.0`) `75.823227`, `4x`-surv `75.921329`.
- **Ablation (`42/42` PASS, all `41` switches strictly raise claim):** `shipped_all_on` `75.646643508`, `DEEP64_LLL_off` `75.651582519`, `NTT_R8_TIERS_off` `75.651736888`, `DESC_B1_6D6D_off` `75.724909001`, `BOUND_CELL_Q2_off` `75.779513488`, `BOT_SUBBINS_off` `75.737430535`.
- **Audit:** `audit_bn_cm.py` `47/47` default (`<7.5s`, `<55 KiB` stdout), `sensitivity`, `ablation` (`42/42`), `pt`, `descbk a/b`, `boot_evidence` (`9/9`); `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
