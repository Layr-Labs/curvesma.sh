# bn254-pairing-inversion (v67c1): `E[W] <= 2^78.484915464` u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u, Ate `<=40,297,005` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` + 11 parts; `bn254-c6-v67c1-pi`, `2^{78.484915464}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`), `chi_setup<=2^{65.712288}` u. `C_6` `h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `[2,2,2,2]` mod `r`, `eps_f=r^2-1`; full-rank `O_48 subset O_{K_f}`, `[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}` [`okf_idx_ok`], `1,176` `b_i b_j in O_48` [`okf_ring_ok`], Bareiss `disc(O_48)=2^{144} 3^{36} 19^{16}` [`okf_disc_ok`], unramified/locally maximal at `q not in {2,3,19}`), `g_{M1}=((u+1)w+2)a^2+b^2` (deg 12, `[1,1]` mod `r`, `eps_g=r-1`).
- **Hensel-Split CRT SM (`sm_hensel_crt_r2_ok=True`):** 6 linear roots of `h(y)` mod `r^2`; each `f(x,y_i)=F_4(x^2)` lifts into 4 monic quadratics `x^2+-a_{ij}x+b_{ij}` mod `r^2` (24 quadratic `f` + 12 linear `g`, bit-for-bit matched vs deg-8 exp mod `f(x,y_0)`). Naive binary exp `~26M` Ir/rel, billed `SM_HENSEL_CRT_IR=80,000,000` Ir/rel -> **`sm<=2^{65.403674895}` u**.

## 2. Stage-1/2: C47, `{2,3,7,19}` Jensen, `64x256 KiB` `EMIT8` + `b4->b3`, Ellipsoid-DP & `NTT2`

- `E_{12,trunc} cap JointVor`: `log2_V=90.797466<=90.9000`, `(B_f,B_g)=(2^{63.50},2^{63.50})`, `P_min=19, sl=94.0, U'=2^{56.488985}`, `exc=0.120` (`SE=0.001244`), `R_a=449.07, R_{b,GA}=596.44, sup log2|N_f|=405.55<448, sup log2|N_g|=473.09<=512`.
- **Exact `{2,3,7,19}` Passive Jensen (`get_exact_23719_classes`):** Exact `Fraction` convolution of `{2,3,7,19}` (zero flooring, tail `<1e-5` -> `(0,0)`), excluding `{2,3,7,19}` from `Retention` (`excl=(7,19)`). `ExactScore2D` (`scale=1/3, u8_max=173<=255`): `r_g=0.991346, sf=1.9374e-6, s0=2.7287e-7`.
- **B1 `[19,43.50)`:** `N_sc=52,318,164,377,909, P_B1_SPLIT=32.0, P_cut=37.0, P_lat=43.50`; B1a `0.711/624`, B1b `0.810/42.2`, B1c `2.3975/7.3696`, `83,974,228<=2^{30}` shards (`lists<=2^{74.234711}` w/`a,b` dedup; explicit HNF `canon=log2((P_a+2^u)*65536)-v<=2^{55.154746}`; `misc<=2^{69.800802}`, duplicate flush removed since `EMIT8` flush is in `C_LAT_EMIT`).
- **B2 `[43.50,63.50]` (`lat_b2=3.3315, lat_lll=0.1892, C_LAT_LEAF=5.760`):** `R_A_MAX=465, 64x256 KiB EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`, flush `<=95.0` in `C_LAT_EMIT`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39, b43_inc_ok=True`). Bareiss LLL (`KAPPA=0.71`): `<=2^{30.83}`. Ellipsoid-DP (Lemma E `p<=2^{64}, 448.0<=R_a, I=9,216`): `exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`; `PT_BUILD_IR=2^{30.80}`. `ht_pool.b85` (`4,096` orbs, `80.1% EMIT8`): `R=5.6108+-0.0199, pooled_bound<=5.7539<=5.760` (16/16 seeds, `0` errs, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.040>=0.03821`).
- **Scan/SRT/NTT2:** `C_SCAN_G8=773/4096` (`scan_zero=0.2217`), S1 `14,327<=15,000`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8689}` B, `CF=1,879,864`, Hybrid NTT + `NTT2`) -> `cof=0.5873`, `5.5664` Ir/cell (`collection<=2^{78.986490898}`).

## 3. Stage-3 (`H3`, L-LA), BW LA & Stage-4 Hardened `48D` Boot

- **Stage-3:** DZ `exc_crit=0.078598<0.120` (`surplus_u=0.0001282>10*TEXC_REL`). 9-scale `2^{20}..2^{28}` `W=22` H3 (`42/42` zero-loss, monotone, `2^{27}=2.012e-7<=3.0e-7=NC27, 2^{28}=1.481e-7`) + rank-preserving L-LA (`ADAPTIVE.md` §3: `24+4` pairs, joint LA linear factor `<=0.06608`, quadratic `>229x`) -> `N_l^sim<=2^{34.8205}`. 2-vec BW (`bw=(768,32), 5.5058<=5.51`) w/billed `1.0x` `U+D_L` retry (`RANK-BRIDGE.md` Thms 1–3a, `la<=2^{69.077937}, gen<=2^{68.137817}, mem_1own<=2^{59.4806}` B), `split<=2^{70.315542}` (sums `f+g` once).
- **Stage-4:** 48D `O_48` (`det=p^6, okf_*=t2_chol_102_ok=True, |N_{K_f}(gamma)|<2^{1690.65}<2^{1691}, L^2<=162,597,555,778<=165e9=FIX_LLL` [`boot_dp_fix_ir=174,948,889,152`], hardened `BA=8.0, D2=4.0, Q2_MULT=2.0` `H-EB1` deduction `0.486097`) + 4-op `EMIT8` `desc_sieve_hit` (per-hit `5.467<=5.60`; setup/scan separate) + Bareiss `PAIR_SETUP` (`24,237,444<=2^{24.54}`) + non-overlapping `BP(544)/_Eb` (Step-B billed once/win) + 64-node DP `plan59` (`R_bot=82, p0_floor=0.0002, p0_mult=2.0, mu_min=2011.35>=2000, DESCBK` 6/6, `KNAP-1G`: `Phi_tree<=0.447347<=0.60, E[runs/log]<=1.809454<=2.50, two_logs<=2^{78.605124073}` [`two_dag=78.141062, two_boot_exp=76.742932`]).

## 4. 16-Row Ledger, FIX-U, Heuristics & Ablation

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.986490898|78.986490898|misc|69.800801528|69.800801528|
|chi_setup|65.712288|65.712288|fb|67.480125643|67.480125643|
|la|69.077936154|69.077936154|split|70.315541626|70.315541626|
|gen|68.137816076|68.137816076|gtree|61.458740291|61.458740291|
|lists|74.234710610|74.234710611|cert|50.000001|50.000001|
|two_logs|78.605124073|78.605124073|verify|11.000001|11.000001|
|canon|55.154745118|55.154745118|wrapper|53.712288|53.712288|
|sm|65.403674894|65.403674895|output|11.761902223|11.761902224|
|exp_run|79.843366548|79.843366549|claim|78.484915462|78.484915464|

FIX-U (conditional on heuristics): SZ `<=6.57871e-9` + split `<=2.82962e-13` + meter `t_run=2^{112}` `<=2.08877e-10` + MR `<=1.73473e-18` + group/boot/SM `<=1.72044e-61` `=>` `success>=0.99999999>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{79.843366549}<=2^{78.484915464}` u.
- **Heuristics:** `H1/H2` (`rho_dB`, alpha `-0.995/-0.946`, `{2,3,7,19}` CRT `excl=(7,19)`, `ExactScore2D`, `E_{12} cap JointVor`, HT `5.760`, Chebotarev); `H3/H-trim/H3-left` (9-scale, rank-preserving L-LA `NC27=3.0e-7, K5 x 1.55, W_ROW=22.5`); `H-SM/H-R/H-X` (Thms 1–3a, narrowed `H-X`); hardened `2x p0` `H5` (`P(M=0|slot)<=max(0.0002,2.0/(1+0.5*mu))`, `mu_min=2011.35>=2000`, live `MONIC_M1` `0/18`), `H-SEP>=0.60`, hardened `H-EB0..3` (`D2=4.0, BA=8.0, Q2_MULT=2.0`, declared post-reduction uniform-ideal-incidence `q^2|N` premise `0.486097`, `boot_evidence` `which="a"` `ea=0.6151>=0.125, surv=0.7474<=4.0, bad_hi_16=0/23`, simultaneous `4x surv+1/4 usable+2x p0` stress `78.360727<78.484915464`, `3-SE` MC error); `H-PT` (`6/27/38, PT_FB_EXC=0.040, c_lat_use=5.800`).
- **Ablation (`all_on=78.484915462`, `each_switch_lowers=True`):** `v61=79.750079021, v60=79.929428019, v59=80.314365492, v58=79.117368803, v55=80.934093922, v54=81.814145975, v53=82.531757665, v52=82.623237749, v51=82.626557708, v50=78.818418421, RPN=78.729207615, SEC=78.528214049, LS64=78.679469296, E7=78.658713833, PT=78.820790250, LLA=78.641549484`.
