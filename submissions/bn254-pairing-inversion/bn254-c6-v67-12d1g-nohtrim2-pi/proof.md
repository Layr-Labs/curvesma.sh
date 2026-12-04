# bn254-pairing-inversion (v67-12d1g-nohtrim2): `E[W] <= 2^78.585426327` u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u, Ate `<=40,297,005` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` + 11 parts; `bn254-c6-v67-12d1g-nohtrim2-pi`, `2^{78.585426327}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`), `chi_setup<=2^{65.712288}` u. `C_6` `h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `eps_f=r^2-1, norm_f_const=729`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `eps_g=r-1`).
- **Hensel-Split CRT SM (`sm_hensel_crt_r2_ok=True`):** 6 linear roots of `h(y)` mod `r^2`; each `f(x,y_i)=F_4(x^2)` lifts into 4 monic quadratics `x^2+-a_{ij}x+b_{ij}` mod `r^2` (24 quadratic `f` + 12 linear `g`, bit-for-bit matched vs deg-8 exp mod `f(x,y_0)`). Naive binary exp `~26M` Ir/rel, billed `SM_HENSEL_CRT_IR=80,000,000` Ir/rel -> **`sm<=2^{65.403674895}` u**.

## 2. Stage-1/2: C47, `{2,3,7,19}` Jensen, `64x256 KiB` `EMIT8` + `b4->b3`, Ellipsoid-DP & `NTT2`

- `E_{12,trunc} cap JointVor`: `log2_V=90.797466<=90.9000`, `(B_f,B_g)=(2^{63.50},2^{63.50})`, `P_min=19, sl=94.0, U'=2^{56.488985}`, `exc=0.120` (`SE=0.001244`), `R_a=449.07, R_{b,GA}=596.44, sup log2|N_f|=405.55<448, sup log2|N_g|=473.09<=512`.
- **Exact `{2,3,7,19}` Passive Jensen (`get_exact_23719_classes`):** Exact `Fraction` convolution of `{2,3,7,19}` (zero flooring, tail `<1e-5` -> `(0,0)`), excluding `{2,3,7,19}` from `Retention` (`excl=(7,19)`). `ExactScore2D` (`scale=1/3, u8_max=173<=255`): `r_g=0.991346, sf=1.9374e-6, s0=2.7287e-7`.
- **B1 `[19,43.50)`:** `N_sc=52,318,164,377,909, P_B1_SPLIT=32.0, P_cut=37.0, P_lat=43.50`; B1a `0.711/624`, B1b `0.810/42.2`, B1c `2.3975/7.3696`, `83,974,228<=2^{30}` shards (`lists<=2^{74.234711}` w/`a,b` dedup; explicit HNF `canon=log2((P_a+2^u)*65536)-v<=2^{55.154746}`; `misc<=2^{69.550549}`, duplicate flush removed since `EMIT8` flush is in `C_LAT_EMIT`, and zero trim pass since `LLA_ON=False`).
- **B2 `[43.50,63.50]` (`lat_b2=3.3315, lat_lll=0.1892, C_LAT_LEAF=5.760`):** `R_A_MAX=465, 64x256 KiB EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`, flush `<=95.0` in `C_LAT_EMIT`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39, b43_inc_ok=True`). Bareiss LLL (`KAPPA=0.71`): `<=2^{30.83}`. Ellipsoid-DP (Lemma E `p<=2^{64}, 448.0<=R_a, I=9,216`): `exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`; `PT_BUILD_IR=2^{30.80}`. `ht_pool.b85` (`4,096` orbs, `80.1% EMIT8`): `R=5.6108+-0.0199, pooled_bound<=5.7539<=5.760` (16/16 seeds, `0` errs, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.040>=0.03821`).
- **Scan/SRT/NTT2:** `C_SCAN_G8=773/4096` (`scan_zero=0.2217`), S1 `14,327<=15,000`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8689}` B, `CF=1,879,864`, Hybrid NTT + `NTT2`) -> `cof=0.5873`, `5.5664` Ir/cell (`collection<=2^{78.986490898}`).

## 3. Stage-3 (`H3`, Zero Row Deletion Cauchy–Binet Normal Equations) & Stage-4 Single-Gate `12D` `g`-Side Boot (`12D-1G`)

- **Stage-3 (Zero Row Deletion, Zero Schur Complement, Zero `H-trim`, Zero `H-X`):** DZ `exc_crit=0.078598<0.120` (`surplus_u=0.0001282>10*TEXC_REL`). 9-scale `2^{20}..2^{28}` `W=22` H3 (`42/42` zero-loss, monotone, `2^{27}=2.012e-7<=3.0e-7=NC27, 2^{28} max=1.565e-7<3.0e-7`, `N_sw/U'<=7.20e-6=NU_SW_CAP`, `c_M/U'<=3.0e-7=NC27`). **Zero rows are deleted and zero `L_rec^{-1}` Schur complement is applied after `H3` merge (`LLA_ON=False`, `h3_mode=zero_htrim_normal_eq_cauchy_binet`).** Augmenting the exact unmodified post-merge matrix `M_sw` (all `N_sw<=2^{39.4055}` rows and `c_M<=2^{34.8205}` active columns) with 5 SM columns gives tall `A=[M_sw|S_sw] in F_r^{N_sw x D}` (`D=c_M+5`). Block Wiedemann runs on the `D x D` Cauchy–Binet normal equations `G=D_R A^T D_L A` (`bw=(96,8)`, dense 64-bit `X, Z`, `C_X=48`, both CSR of `M_sw` and `M_sw^T` stored in 1-owner RAM `mem_1own<=2^{59.1211}` B `<2^{64}` B, transpose build billed in `ver_ir`; `RANK-BRIDGE.md` Thms 1–4, **zero `H-X`**, `la<=2^{72.584539623}, gen<=2^{60.425236272}`), `split<=2^{70.315542}` (sums `f+g` once).
- **Stage-4 (`12D-1G`, `BOOT_2GATE_ON=False`):** Pure 12D `g`-side Bareiss LLL boot (`FIX_LLL=960,960,331,872` Ir, `boot_dp_fix_ir=970,909,221,024` Ir, `O_K`-primitive distinct-`|N_g|` vectors, `ALPHA_G=-0.946`, `BA=2.0, D2=2.0, DAG_SURV_X=2.0`, single-gate ECM `boot=[185,80,12,1], ea=[3,1200], x_EA=62.9375`, zero 2-gate heuristic `H-EB0-2G`) + 4-op `EMIT8` `desc_sieve_hit` (per-hit `5.467<=5.60`; setup/scan separate) + Bareiss `PAIR_SETUP` (`24,237,444<=2^{24.54}`) + non-overlapping `[30.0,54.4) U [54.4,59.0)` `BP(544)/_Eb` (Step-B `2^{59}` billed once/win) + 64-node DP `plan59` (`R_bot=74, p0_floor=0.001, mu_min>=1001.12>=1000, p0_max<=1.9938e-3, DESCBK` 6/6, `KNAP-1G`: `Phi_tree<=0.545117<=0.60, E[runs/log]<=2.198363<=2.50, two_logs<=2^{78.815796967}` [`two_dag<=78.368887, two_boot_exp<=76.907397`]).

## 4. 16-Row Ledger, FIX-U, Heuristics & Ablation

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.986490898|78.986490898|misc|69.550548142|69.550548143|
|chi_setup|65.712288|65.712288|fb|67.480125643|67.480125643|
|la|72.584539622|72.584539623|split|70.315541626|70.315541626|
|gen|60.425236271|60.425236272|gtree|61.458740291|61.458740291|
|lists|74.234710610|74.234710611|cert|50.000001|50.000001|
|two_logs|78.815796967|78.815796967|verify|11.000001|11.000001|
|canon|55.154745117|55.154745118|wrapper|53.712288|53.712288|
|sm|65.403674894|65.403674895|output|11.761902223|11.761902224|
|exp_run|79.943877411|79.943877412|claim|78.585426326|78.585426327|

FIX-U (conditional on heuristics): SZ `<=3.28936e-9` + split `<=2.82962e-13` + meter `t_run=2^{112}` `<=2.23948e-10` + MR `<=1.73473e-18` + group/boot/SM `<=5.93132e-62` `=>` `success>=0.99999999>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{79.943877412}<=2^{78.585426327}` u.
- **Heuristics:** `H1/H2` (`rho_dB`, alpha `-0.995/-0.946`, `{2,3,7,19}` CRT `excl=(7,19)`, `ExactScore2D`, `E_{12} cap JointVor`, HT `5.760`, Chebotarev); `H3/H3-left` (9-scale untrimmed H3 `N_sw/U'<=7.20e-6, c_M/U'<=3.0e-7, K5<=9.80, W_ROW=22.5`, **zero row deletion**); `H-SM/H-R` (Cauchy–Binet Normal Equations Thms 1–4, **zero `H-X`**); `H5` (declared exploratory-v1 STNFS conditional-slot zero-count heuristic `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, `mu_min>=1001.12>=1000`, `Phi_tree<=0.545117<=0.60`; scoped finite-scale `MONIC_M1` diagnostics `0/18` adaptive, `0/100` matched-`q`, 3-scale ladder `16.00->18.50->22.75`, `0` zeros — diagnostics only, not a proof of tail domination), `H5-W` (`2.0*psurv512_hi`), `H-SEP>=0.60`, single-gate `12D` `H-EB0..3` (`D2=2.0, BA=2.0, ALPHA_G=-0.946`, zero `H-EB0-2G`, `boot_mini` `u=-3` `0.8623`, `u=5` `0.6307`, `1/4` usable `->78.751242`, `4x` surv `->78.815176`, `3-SE` MC error); `H-PT` (`6/27/38, PT_FB_EXC=0.040, c_lat_use=5.800`).
- **Ablation (`all_on=78.585426326`, `each_switch_lowers=True`):** `v61=79.849738205, v60=79.966617061, v59=80.369290151, v58=79.189122065, v55=80.942135655, v54=81.099391664, v53=82.129924345, v52=82.249597094, v51=82.253897032, v50=78.898750237, RPN=78.814515004, SEC=78.625851465, LS64=78.767679353, E7=78.748163279, PT=78.900993708`.
