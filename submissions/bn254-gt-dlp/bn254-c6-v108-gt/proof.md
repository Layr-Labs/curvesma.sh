# bn254-gt-dlp (v108-gt): Pooled 4,096-Orb HT (`5.900`), `+ls64` R8 NTT, 6D+6D `K=64` & `BA=8.0` (`<= 2^75.651582520` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, order `r`); if `z==1` output `x=0` (`O(1)`); else recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`verify <=14,389,100` Ir `<2^{11.000001000}` u). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64` `LD64B`/`ST64B` exploratory-v1 ISA assumption; no SIMD/DC ZVA/fp64/TABM/C/`x18`; all movement & 2-phase drain charged, `STORAGE.md`). Self-contained (`audit_bn_cm.py`: `47/47` default `<7.5s` `<55 KiB` stdout + 14 parts incl. `8/8` `boot_evidence` `<10s`). Unconditional deterministic upgrades (zero new heuristic families) + conservative `BA=8.0` boot (`1/8=12.5%` lower envelope, `cap_A=14`, zero boot alpha). No prior verdict is a premise.

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254 (`u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `C_6` tower `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `O_h=ZK_NUM/3`, `disc=-184,832`). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`eps_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`eps_g=r-1`), verified live (`min_lo=+0.449890`, `unit_index1_proved=True`). `{2,3,7,19}` Passive Jensen (`2,979` exact `Fraction` classes). CRT SM mod `r^2` (`DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{65.512745118}` u**.

## 2. Stage-1/2: Sieve, Pooled HT (`5.900`), `+ls64` R8 NTT & Stage-3 LA

- `E_{12,trunc} cap JointVor` (`log2_V<=88.291537`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`).
- **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305`):** `256x b1_apply`, `b1c_row` (`21.15`), `16x b1_row_sec` (`4.13`), `C_LIST_B1=5.78` (`5.7773`) -> **`lists<=2^{71.626598781}` u**.
- **Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9524`, `lat_lll<=0.1122`, `C_LAT_LEAF=5.900`):** 64-shell `448 KiB` `EMIT8` (`E_0<=2^{63.9505}` B), 7-stage Bareiss LLL `C_LAT_LLL=2^{27.88}`, 2-cand DP `C_LAT_EXC=2^{25.15}`, 2-phase drain (`0` hooks, `EMIT9` `1.27150<=1.272`), PT+FP (`PT_BUILD_IR=2^{27.19}`, `PT_FB_EXC=0.050`, `PT_ROWS=1.013`, `PT_CANDS=1.026`). `ht_pool.b85` pools both `ir` (`5.7675+/-0.0239`) and conservative `ceil(gauss*16)/16` (`1.8771+/-0.0197`) across 4,096 orbits (`0` live replay errs) -> **`pooled_bound=5.8996<=5.900=C_LAT_LEAF`** (`C_LAT_EMIT=4.640`).
- **Scan, Stage-B & `+ls64` Radix-8 `sqrt(2)` NTT (`KERNELS.md` §2):** `C_SCAN_ZERO=0.208` (`scan_zero<=0.2160`), `reg_bingcd8` `26,400`, `F0_67_ON`; live-emulated `r8_clamp/noclamp_hoist_tw_x16=1,123/1,087` Ir + 4 proved tiers (`26.20/26.52/27.90`, `k=56` `44.20`) -> **`cof<=0.5233`**, **`collection<=2^{76.548377778}`**, **`split<=2^{69.385501617}`**, **`gtree<=2^{61.143948317}`**, **`canon<=2^{50.071732417}`**.
- **Stage-3 H3 & Gram BW LA:** 9-scale `2^{20}..2^{28}` `W=14` H3 ladder (50/50 zero-loss, `min_ncols_28=76`, `exc_crit=0.037352<0.0387`) -> Cauchy-Binet Gram BW (`RANK-BRIDGE.md`; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B) -> **`gen<=2^{64.715243370}`**, **`la<=2^{70.139794078}`**.

## 3. Stage-4: 6D+6D `K=64` Descent, `+ls64` Bareiss LLL & `BA=8.0` Boot

- **6D+6D Inc `K=64` (`DESC_B1_6D6D_ON=True`, `ADAPTIVE.md` §1):** Exact `U[R]=(sum dp6[m]*P6[R^2-m]-1)/2` (`R in [2..117]`, `0` errs), `ov<=1.0481`, storage `<=2^{78.06}` B across `<=1,092,189<<2^{27}` list nodes, `25,880`-hit live parity (`0` errs/OOB).
- **`+ls64` Bareiss LLL & 1,036-Node DAG:** `verify_bareiss_ls64` (`0` errs) proves uncapped **`FIX_LLL=35.8B>=35,743,665,310`**, `H-EB3` **`C_LLL_EB=1.50B>=1,494,443,425`**, `PAIR_SETUP=8.417M`. 944-row `plan59` + 92 bottom leaves (`bot_mu_min>=1,682.17`, DAG `mu_min>=500.51`, `Phi_tree<=0.526963`, `E[runs/log]<=2.113997`).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,14,1]`, `BA=8.0`, `BOOT_ALPHA_G=0.0`, `ADAPTIVE.md` §1):** `P(Abort)===0`, `H-EB2` eliminated (`pair_loss===0.0`), `H-EB1` at **`BA=8.0`** (`1/8=12.5%` lower envelope, `>40x` below continuous Dickman-Buchstab). Corroborated (`part="boot_evidence"`, `8/8` PASS): (1) `498/512` real `1711`b `B[0]` `<=2^{24}` + scaled 3g+cap (`prod/rand=0.9969..1.0199`, `r=+0.0098`); (2) **`prod_pm1_gt24_512_audit` (`B_1=2048` Pollard `p-1` on `498` `1711`b norms, `j=85` live-replayed `0` errs):** `33` true primes in `(2^{24},2^{40}]` (max `39`b `320,033,311,531`) vs `23` rand (`1.435x`, zero depletion `32,768x` above `2^{24}`); (3) `u=-3,+5,-15` ladder (`norm/LB=8.73`: `cap_A=14` `14/13.33=1.0503` CI `[0.5327,1.6432]`, binding `cap_A=3` `10/7.61=1.3139` CI `[0.5328,2.2017]`, `>4.2x` above `1/8`). -> **`two_logs<=2^{74.895979983}` u** (`boot_prob>=4.5339e-17`).

## 4. Itemized 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.548377778|76.548377778|misc|68.613300045|68.613300045|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.385501617|69.385501617|
|gen|64.715243370|64.715243370|gtree|61.143948316|61.143948317|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.895979982|74.895979983|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|77.010033604|77.010033605|E[W] claim|75.651582519|75.651582520|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.595e-13` + meter `t_run=2^{112}` `<=2.948e-11` + MR `<=1.735e-18` + group/SM `<=4.534e-60` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{77.010033605}<=2^{75.651582520}` u** (`1891289563/25000000`, `gcd==1`).

## 5. Declared Heuristics, Sensitivity, Ablation & Audit

- **Heuristics:** H1/H2 (`rho_dB`+alpha `-0.995/-0.946`, `{2,3,7,19}` CRT, `ExactScore2D`, `JointVor`, `C_LAT_LEAF=5.900`, Chebotarev caps); H3/H3-left (9-scale `2^{20}..2^{28}` 50/50 zero-loss, caps `3.5e-6/11.20/1.00`, `c_M/U'<=5e-7`); H-SM/H-R/H-X (`RANK-BRIDGE.md`); H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3 (`ADAPTIVE.md`, `H-EB2` eliminated, zero LLL abort, `BA=8.0`, `cap_A=14`); H-PT (`DELTA=1.50%`, `C_LAT_LEAF=5.900`, `PT_FB_EXC=0.050`). No new heuristic family is added.
- **Sensitivity:** `plain_dickman_rho` `75.523828`, `lat_b2+10` `76.520874`, `srt_030` `75.653272`, `flat_shared_arena` `75.720793`, `dB_tighter` `75.647734`; `2x`-`BA` (`BA=16.0`) `75.827598`, `4x`-surv `75.925413`.
- **Ablation (`41/41` PASS, all `40` switches strictly raise claim):** `shipped_all_on` `75.651582519`, `C_LAT_LEAF=5.933` `75.655513302`, `DESC_B1_6D6D_off` `75.729587634`, `BOUND_CELL_Q2_off` `75.784018619`, `BOT_SUBBINS_off` `75.742068801`, `F0_67_off` `75.658871423`.
- **Audit:** `audit_bn_cm.py` `47/47` default (`<7.5s`, `<55 KiB` stdout), `sensitivity`, `ablation` (`41/41`), `pt`, `descbk a/b`, `boot_evidence` (`8/8`); `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
