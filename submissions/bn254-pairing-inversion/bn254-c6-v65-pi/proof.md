# bn254-pairing-inversion (v65): `(64.00,64.00)` `exc=0.185` `W=22`, Ellipsoid-DP `C_LAT_EXC`, Extended `NTT2`, 4-Op `EMIT8` Descent & Bottom-Up DP `plan59`: E[W] <= 2^78.906711291 u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u, Ate `<=40,297,005` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `STADDB`/`LDADD`/`LD64B`/`ST64B`; no NEON/SVE/DC ZVA/fp64/C/`x18`; `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 11 parts; `bn254-c6-v65-pi`, `2^{78.906711291}`). No prior verdict, status, or score is a premise.

## 1. Tower, Algebra & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ map `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `eps_f=r^2-1, norm_f_const=729`; integral order `O_48 subset O_{K_f}`: `[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}` [`okf_idx_ok`], all `1,176` `b_i b_j in O_48` [`okf_ring_ok`], exact Bareiss `disc(O_48)=det(Tr(b_i b_j))=2^{144} 3^{36} 19^{16}` [`okf_disc_ok`], locally maximal & unramified at `q>19`, `lcm_den=18`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `eps_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True, prod_bits_9=576.0, stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, `EMIT8`, Ellipsoid-DP `C_LAT_EXC`, Extended `NTT2`

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` on 2M-active HNF pool: `log2_V=91.791002<=91.9000`, `(B_f,B_g)=(2^{64.00},2^{64.00})`, `P_min=19, sl=94.0, U'=2^{56.977397}`, target `0.185*U'`, `+0.005` b `>3.78*SE` (`SE=0.001237`), `R_a=475.60, R_{b,GA}=631.67, V_b=2^{49.6752}, N_a=2^{45.6337}, N_5=2^{37.8532}, L_b=219.86, L_max=447.90, sup log2|N_f|=409.53<448, sup log2|N_g|=474.08<=512`.
- Constant `b_init(a)` (`v32_verify.py::EV`): `<=0.000963` b (`<0.004` pad). `ExactScore2D` (`scale=1/3, u8_thr_max=128, u8_max_val=173<=255, bstep=0.5`): `r_g=0.991869, sf=2.1083e-6, s0=3.0542e-7`.
- **C47 sieve (`N_sc=95,858,282,916,545, N_L=2^{30}, P_min=19, P_B1_SPLIT=32.0, P_cut=37.0, P_lat=44.00, P_top=64.00`):**
  1. **B1 `[2^{19},2^{44.00})` (`rep_lo=1.2460, occ_sb=hi_ap=0`):** B1a `16x16` (`S=0.711,624`), B1b `4x4` (`S=0.810,42.2`), B1c `b_0`-chord (`2.3975<=2.50, 7.3696<=7.45`), `158,205,951<=2^{30}` shards (`lists<=2^{75.121599}, misc<=2^{72.753032}`).
  2. **64/64-Shell `EMIT8`/`EMIT9` B2 `[2^{44.00},2^{64.00}]` (`lat_b2=3.3739, lat_lll=0.1333, C_LAT_LEAF=5.820`):** `R_A_MAX=515`, `64/64` `128 KiB` shells (`E_0<=2^{63.759909}` B), `emit8_lazy_flush_ls64` (`<=1.75`, flush `<=96.0`), `EMIT9` (`<=1.268`). **Sturm Bareiss 12D LLL (`3/4->24/25, KAPPA=0.71`):** S1 (`<=3,583` sw, `2^{28.42}`) + S2 (`<=15,469` sw, `2^{30.53}`) prove `<=1,900,857,152<=2^{30.83}=C_LAT_LLL` (`p<2^{64}`). **Ellipsoid-DP (`fd_bounds.py::_edp`, `gb=2048`):** at exact level `B`, `||b*_G||^2/T>=KAPPA^{G-B}`, `d_j=max(0,j/2-2*eta_max-2^{-19})`, `w_G=KAPPA^{G-B}-2^{-64}`, Lemma E (`p<=2^{64}, 475.0<=R_a, min=+4.093>0`, `exact_node_ops=4,352`, `I=9,216>=2*4,352`) proves `exact_nodes<=17,722, fp_above<=20,101`, **`165,315,951<=2^{27.31}=C_LAT_EXC`**. Live `pp_acct` `30.73<=30.80` -> `PT_BUILD_IR=2^{30.80}`. `ht_pool.b85` (`4,096` orbs, `R_a=476.0, log2_V=91.791`): `R=5.6681+-0.0211, pooled_bound=5.8173<=5.820` (`k_live=4`, all 16 seeds `<=5.8173`, `0` replay errs, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.110>=0.10851` at `0.360%`, 30 events).
- **Scan, `L_g=8` SRT & Extended `NTT2`:** `C_SCAN_G8=773/4096` (`scan_zero=0.2215`); S1 (`14,327<=15,000`), S2 `L_g=8` (`497,392` B, `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.9278}` B, Hybrid NTT + extended exact-overflow-checked `NTT2` `b in {54..44}` w/`N*(2^b-1)^2<p_1 p_2` on `NTT2_52_PRIMES`, `+512*N` for `N>2^{26}`) -> `cof=0.6838`, **total `5.6583` Ir/cell** (`collection<=2^{80.003638100}`).

## 3. Stage-3 Filtering (H3, L-LA) & `+ls64` 2-Vec BW LA w/Proved `U+D_L` Retry

DZ 2-core cutoff: `exc_crit=0.150001<0.185`, `surplus_u=0.0003083>0.000200=10*TEXC_REL` (`1.541x`). 9-scale `2^{20}..2^{28}` `W=22` H3 ladder (`exc=0.185, TEXC_REL=2.0e-5`, `42/42` zero-loss [`6` seeds `901..906` at `u=20..22`, `4` at `u=23..28`], strictly monotone; `min_ncols_27=135, 28=226`, `2^{27}=1.056e-6<=1.2e-6=NC27, 2^{28}=8.913e-7`) + L-LA (`ADAPTIVE.md` §3, `24` high-scale `H-trim` pairs at `exc=0.185, u=22..24`) -> `N_l^sim<=2^{37.3089}` (`K5<=10.37, W_ROW=22.5, TAB_R<=1.0`). Guarded `+ls64` 2-vec BW (`bw=(768,32), 5.5058<=5.51`, tail `<=480.0`) w/**unconditionally billed `1.0x` proved `U+D_L` retry** (`A` untouched small-coeff; 5-row mix `U` + `D_L` via live `seg_mont5_cios` `+1920` Ir/row/vec + `[0|I_5]`/1-nnz/col `X'` `340` Ir/col/vec + `226 N_sw` B RAM, `RANK-BRIDGE.md` §1 Thms 1–3a, `la<=2^{72.625306}, gen<=2^{70.445958}, mem_1own<=2^{59.9715}` B), `split<=2^{72.579536}`, `G_2` + Ate verify.

## 4. Stage-4: Single-Gate `48D O_48` Boot, 4-Op `EMIT8` Descent & Bottom-Up DP `plan59`

48D `O_48 subset O_{K_f}` boot (`det=p^6`, `okf_idx_ok=okf_ring_ok=okf_disc_ok=t2_chol_102_ok=True`, `|N_{K_f}(gamma)|<2^{1690.65}<2^{1691}`, 3-stage `L^2` caps `(40000,320000,85000)` + limbs `[8,12,12,8,6]` + `8/8` tests `<=162,597,555,778<=165,000,000,000=FIX_LLL`, `ALPHA_F_BOOT=3.05`, exploratory `H-EB1` `q^2|N` deduction `BA*eps_q2=0.061401` via `[1197,1691]` `s_max=0.089101` & Dusart Abel sum) + 4-op `EMIT8` `seg_desc_sieve_hit` (`4+1.257+0.21=5.467<=5.60=SIEVE_HIT`) + 1-stage `3/4` Bareiss `PAIR_SETUP` (`24,237,444<=2^{24.54}`, `p<2^{59}`) + Bottom-Up Lagrangian DP `64`-node asym `(f,g)` `plan59` (`cells[2..117]`, `R_bot=72, b_main=64.00, jc=54.4, mu_min>=507.532, p0_max<=3.926e-3`), `DESCBK` 6/6, 1-rung T2 Suyama-12 ECM (`boot=[177,84,12,1], ea=[3,1040], x_EA=62.6875, n_A=162.25, n_B=177`, `228` targets/`274,821` ivs), DF (`<=2^{60.2163}` B), `KNAP-1G`: `Phi_tree<=0.502880<=0.60`, `E[runs/log]<=2.011583<=2.50`, `two_logs<=2^{76.645705897}` u (`two_dag=76.091783, two_boot_exp=74.996587, p_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|80.003638100|80.003638100|misc|72.753031348|72.753031348|
|chi_setup|65.712288|65.712288|fb|67.968810329|67.968810330|
|la|72.625305076|72.625305076|split|72.579535343|72.579535343|
|gen|70.445957034|70.445957034|gtree|61.958740291|61.958740291|
|lists|75.121598744|75.121598744|cert|50.000001|50.000001|
|two_logs|76.645705896|76.645705897|verify|11.000001|11.000001|
|canon|74.145890643|74.145890643|wrapper|53.712288|53.712288|
|sm|74.946379460|74.946379461|output|11.761902223|11.761902224|
|exp_run|80.265162376|80.265162376|claim|78.906711290|78.906711291|

FIX-U (conditional on exploratory premises below): SZ `<=3.69171e-8` + split `<=1.35912e-12` + meter `t_run=2^{112}` `<=2.79810e-10` + MR `<=1.73473e-18` + group/boot/SM `<=4.58308e-62` + descent/storage/num `0.0` `=>` `success>=0.99999996>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39, (K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{80.265162376}<=2^{78.906711291}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), 167-class CRT, `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, `g`-SRT `(14,60.0)`), uniform `E_{12} cap JointVor` (`SE=0.001237`), HT sectors (`0.711/624/0.711/0.810/42.2`), 16-run 4,096-orbit HT `[44.0,64.0]` (`C_LAT_LEAF=5.820`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3/H-trim/H3-left:** 9-scale 4-cap (`2.45e-5/2.44e-5/8.50/1.00`, `C_UNIT_5=5.51, c_tail_z6=480.0`, `42/42` zero-loss + `24` high-scale `exc=0.185` `H-trim` pairs); L-LA `N_l^sim<=1.2e-6 U'+6, K5 x 1.22, W_ROW=22.5, bw=(768,32)`.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Thms 1–3a prove retry `N_l` distinct nonzero eigvals, `rk(C_{d_fb})=N_l`, & 4D kernel injection from `H-R` (`U+D_L` `+1920` & `X'` `340` via `seg_mont5_cios=286` Ir in `la`/`gen`); narrowed `H-X` covers 1-nnz/col `X'` observability (`FIX-U` conditional on `H-X` & `SZ<=3.69171e-8`).
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`Phi_tree<=0.502880`); `2.0*psurv512_hi` (`H-EB0`, margin `3.6595`, `4x->2^{78.962272}`); `H-SEP>=0.60` (`228` targets); usable `>=1/2` (`ALPHA_F_BOOT=3.05`, `H-EB1` `q^2|N` `0.061401` over `[1197,1691]`, `boot_mini` `0/62`, `1/4->2^{78.948742}`); pairs `<=2^{30}`; 3-SE.
- **H-PT (`KERNELS.md` §5):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.110` (`0.10851`, 30 events), `c_lat_use=5.930`, `pt_cert` (`eps<=0.50%`) else `level3_fallback`.

## 7. L-LA & Ablation (`part="ablation"`)

L-LA (`ADAPTIVE.md` §3): `texc=6` trim -> `N_l^sim<=1.2e-6 U'+6<=2^{37.3089}` (`2^{27}` `1.056e-6`, `2^{28}` `8.913e-7`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`).
Ablation (`all_on=78.906711290`, `each_switch_lowers=True`): `v61_off=79.689929443, v60_off=79.801240306, v59_off=80.378035769, v58_off=79.291635293, v55_off=80.914514669, v54_off=82.742781895, v53_off=83.109199356, v52_off=83.174152764, v51_off=83.176345954, v50_off=79.304989858, C47_RPN_off=79.253988935, SECTORS_off=78.972812864, LISTS_LS64_off=79.182245675, EMIT7_off=79.149707890, PT_off=79.370131988, L_LA_off=80.421482717`.
