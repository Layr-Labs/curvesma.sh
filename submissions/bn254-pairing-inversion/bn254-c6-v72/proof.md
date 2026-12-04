# bn254-pairing-inversion (v72): `(63.5,63.5)` `exc=0.041` `W=14`, `R_A_MAX=415` / `R_a=391` PT/HT, Current-Geometry `EMIT8` & 1-Bit 3-Gate Descent (`<= 2^76.406294607` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` (`g^x=z`) via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, optimal Ate verify `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; explicit exploratory-v1 ISA assumption: `1`-Ir `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B`, Normal Non-Cacheable; no NEON/SVE, DC ZVA, fp64, TABM, C, routers, or `x18`; all cross-node bytes/flushes charged in `STORAGE.md` §2; `p_num=0`). Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md` and pure-stdlib `audit_bn_cm.py` (`41/41` default checks + 12 parts). Direct accepted base: `bn254-c6-v69` (`e36b5fd5`, `77.401879865`); cross-track ref: `bn254-gt-dlp` (`e011176f`, `77.649275888`). No prior verdict/score is a premise.

**Delta vs `v69` (`<= 2^{76.406294607}`, `-0.995585258` b, zero unstated premises):**
1. **`(Lf,Lg)=(63.5,63.5)`, `exc=0.041, TEXC_REL=2.0e-6, W=14` + Zero-Skip 50-Run `H3` Ladder (`§§2–3`):** Peel `exc_crit=0.037369<0.041`, `log2_V<=88.417979` (`R_a=391.41`), `p_lat=41.0` -> `collection<=2^{76.926736567}`, `lists<=2^{72.040266768}`, `la<=2^{70.276896344}`, `gen<=2^{64.523011537}`; `verify_live_trim_pair` asserts `N_sw>ncols` (`s901: 11x10`, `s907: 18x11`).
2. **Current-Geometry `EMIT8` Denom (`E8_LOG2_V_LO=88.35`), `EMIT8_P_MIN=2^{41}`, `R_A_MAX=415` & Fresh `R_a=391` PT/HT (`§§2, 8`):** Explicit lower bound `I=2^{88.35}/p<=V_reg/p<=(512/729)*Vol(E_{12}(391))/(12*p)=2^{88.4928}/p` (`e8_denom_le_current_pop_ok=True`; `D(I)>0.98` uses `EMIT9`), `N_SC=26,676,192,731,343` (`RAM<=2^{93.4682}` B `<2^{94}` B), 4,096-orbit `ht_pool`/`pt_pop` (`C_LAT_LEAF=6.296>=6.2951`, `PT_FB_EXC=0.049>=0.04806`, `PT_BUILD_IR=2^{30.52}>=2^{30.515}`), `C_LAT_LLL=2^{30.63}`, `C_LAT_EXC=2^{27.30}`.
3. **1-Bit 250-Node `plan59` + 3-Gate Boot (`[174,87,13,1], ea=[2,1340]`) + `SIEVE_HIT=10.26` + `25x`-Faster Pareto `KNAP-3G` (`§4`):** `two_logs<=2^{76.474420507}` (`Phi_tree<=0.510902`, `E[runs/log]<=2.044579`, `mu_min>=504.59`, `boot_prob>=8.8517e-15`), `audit_bn_cm.py` default runtime `~7.7s` (`219 MiB`), explicitly separating `H5`, `H5-W`, and `H5-C`.

## 1. Tower, `Z_6` Symmetry, `MONIC_M1` & `{2,3,7,19}` Passive Jensen

BN254 (`u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `F_{p^{12}}`):
- Base `h(t)=t^6+t^5-3t^4+t^3+4t^2-3t-3`, `O_h=Z[t]/(h)` maximal (`disc=-3^9*7^4*19^3`, Dedekind-verified in `verify_exhaustive_fd`), `Gal(K_h/Q)=Z_6=<sigma>` (`sigma(t)=(2t^5+2t^4-6t^3+t^2+9t-3)/3`). Unit-index-1 (`verify_tower_algebra_and_crt`): `[O_h^*:<+-1,w_0,sigma(w_0),sigma^2(w_0)>]=1`, `Z_6` acts freely on non-zero `O_h`-primitive `(a,b)` with `b_0>0`.
- `MONIC_M1`: `g(x)=x^2-((u+1)w+2)` (deg 12, `r_2=6`), `f(x)=x^8+8x^6+30x^4-4x^2-5+w(5x^6+6x^4-7x^2-2)` (deg 48, `r_2=24`), sharing `m=r_0 in F_{p^6}` (`Res_t(h,f), Res_t(h,g)` irreducible).
- Exact `O_h`-primitive `{2,3,7,19}` Passive Jensen (`PJ719_ON=True`, `model_bn254_v6.py::ET()`, 2,979 classes verified live over `F_49` & `F_19`): `ALPHA_F=-0.995, ALPHA_G=-0.946` (`+0.08` pad).

## 2. Geometry, Collection & Exact Storage (`stor_bound.py`, `STORAGE.md`, `KERNELS.md`)

- **Region:** `E_{12,trunc} cap JointVor` at `(63.5,63.5), exc=0.041, W=14, P_min=19, sl=88, P_B1_SPLIT=32, p_cut=37, p_lat=41, lx2=63.5`: `log2_U<=56.488986`, `log2_V<=88.417979`, `R_a=391.41<R_A_MAX=415.0`, `Rb_GA=519.85`, `nf_rel=365.40`, `ng_rel=460.27`, `se_bits<=0.001234`, `ExactScore2D` (`r_g=0.989645, sf=1.37814e-6, s0=3.17250e-7`), exact 2M-draw `O_h`-primitivity (`1,367,943` prim + `632,057` non-prim across 99 bins, `verify_nonprim_hnf_witnesses=True`).
- **Per-Cell (`total<=6.947387` Ir/cell, `collection<=2^{76.926736567}` u):** `rep_lo<=1.037025` (Band-1 `[2^{19},2^{41})`, `C_HIT_LO=1.251`, `C_B1_ROW=32.7`, `C_B1C_ROW=25.7`); `lat_b2<=4.214763` (All-64-Shell `EMIT8` `[2^{41},2^{63.5}]` + `EMIT9`, `C_LAT_LEAF=6.296=5.036+1.260`, `PT_FB_EXC=0.049`, `E8_LOG2_V_LO=88.35`); `lat_lll<=0.790493` (`C_LAT_LLL=2^{30.63}>=1,654,673,040`, `PT_BUILD_IR=2^{30.52}>=2^{30.515}`, `PT_CERT_IR=2^{17}`, `C_LAT_EXC=2^{27.30}>=162,651,294`); `scan_zero<=0.224387` (`C_SCAN_G8=773/4096`); `cof<=0.680720` (`cof_nonprim<=0.004058`; CRT norms `8,130/16,660`, `cios8`+`reg_bingcd8` `35,087<=35,100=C_SRT_G_LEAF`, `2^{56}/2^{55}/2^{53}` NTT + `NTT2`, `L_g=8, L_f=51`).
- **Lists, `canon` & Storage:** `lists<=2^{72.040266768}` u (`C_LIST_B1=6.33`, `N_L=2^{27}`, `lists_node_max<=2^{60.1590}` B); operation-counted `canon<=2^{50.154976207}` u (`6,000` Ir/rel + `200` Ir/pt, `CANON_EXACT_ON=True`); `stor_bound.py` (`ok=True`): `R_A_MAX=415`, `N_SC=26,676,192,731,343<=2^{44.6007}`, `CB0<=2^{45.8953}` B, `CB1<=2^{48.5973}` B, `E_0<=2^{62.6479}` B, `L[k]<=2^{63.9190}` B, `F_0<=2^{63.9278}` B, `B[j]<=2^{52.5973}` B, **`machine_total<=2^{93.4682}` B `<2^{94}` B `<2^{100}` B** (`storage_cap_abort=0.0`).

## 3. Filtering, Cauchy-Binet Gram L-LA & CRT Schirokauer Maps (`RANK-BRIDGE.md`, `ADAPTIVE.md` §3)

- **Zero-Skip 9-Scale `H3` Ladder (`(63.5,63.5), exc=0.041, TEXC_REL=2.0e-6, W=14`):** 50/50 zero-loss (`201..206` at `2^{20}..2^{26}`, `201..204` at `2^{27}..2^{28}`): `min_ncols_all50=4>=3`, `min_ncols_28=83>=50`, `max_rel_fit_err=0.1249<0.15`, peel `exc_crit=0.037369<0.041` (`surplus_u>=2.330e-5`, `h=0.998423`), `2^{28}` `N_sw/U'` mean `2.3199e-6` (max `2.3469e-6<3.5e-6`), `k5` mean `9.171` (max `10.443<11.20`), max `tab_r=0.7459<1.00`, `ncols/U'=3.20e-7<5.0e-7` (`cap_over_c28=1.565`).
- **Cauchy-Binet Gram BW (`RANK-BRIDGE.md` §1):** `M_gram=M_prod^T D_alpha M_prod in F_r^{c_live x c_live}` (`c_live<=2^{35.5575}`, `0` drops, `0` `H-trim`): `P(det(M_gram)=0)<=c_live/2^{64}` (`main_matrix<=1.37057e-8`), `bw=(384,32)`, `C_UNIT_5=5.87>=5.8688`, `c_tail_z6=364.0>=357.34`, `MONT5=286`, `mem_1own<=2^{59.4014}` B -> **`la<=2^{70.276896344}` u**, **`gen<=2^{64.523011537}` u**. Live witnesses: `verify_trim_pairs` (`50x`), `hx_z6.py` (`68/68` + `63/63`), `verify_live_trim_pair(seed=901)` (`s901: 11x10`, `s907: 18x11`, asserting `N_sw>ncols`).
- **CRT SM (`sm<=2^{65.596036665}` u):** 24 quadratic + 12 linear CRT factors mod `r^2` (`verify_crt_sm_r2=True`, `2.675e8` Ir/rel).

## 4. Individual Logarithms (`ADAPTIVE.md` §§1–5)

- **1-Bit 250-Node `plan59` + `R=72, Ct=54.4` Bottom Nodes:** `248` rows (`[59,175]` at 1-bit, `[175,215]` at 5-bit) + `2` `(54.4,59.0)` bottom nodes (`p0_floor=0.001`, `bot_mu>=(1999.30,1843.40)`). Under explicitly separated `H5`, `H5-W`, `H5-C`: `mu_min>=504.59>=500`, `p0_max<=0.003948<=0.005`, `Phi_tree<=0.510902<=0.60`, `E[runs/log]<=2.044579<=2.50`, `c_det_one<=439.01`, `w_dag_one<=4.3560e26`.
- **3-Gate Boot + Pareto `KNAP-3G` (`boot=[174,87,13,1], ea=[2,1340]`):** `x_EA=61.3958` (`boot_root_bytes<=2^{61.9246}` B), `b_mid1=88.9479/1090.0` (`3.061e-6`/lat), `b_mid2=130.875/620.0` (`5.792e-9`/lat), `n_A=163.2188`, `boot_prob>=8.8517e-15`, `two_dag<=76.237193`, `two_boot_exp<=73.753014` -> **`two_logs<=2^{76.474420507}` u**. All 6 `DESCBK` constants (`SIEVE_HIT=10.26`, `SCAN=13/64`, `ZERO=10/256`, `PAIR_SETUP=20.3M`, `IDEAL=2^{24}`, `FIX_LLL=402B`, `OMEGA_BITS=20`) verified live (`part='descbk'`).

## 5. Complete Cost Ledger & Bernoulli Gate (`declared.json`, `audit_bn_cm.py`)

|Row|Exact (`log2` u)|Declared (`<=`)|Row|Exact (`log2` u)|Declared (`<=`)|
|---|---:|---:|---|---:|---:|
|collection|76.926736567|76.926736567|misc|68.713042273|68.713042274|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.276896344|70.276896344|split|69.795044646|69.795044646|
|gen|64.523011536|64.523011537|gtree|61.289868276|61.289868277|
|lists|72.040266768|72.040266768|cert|50.000001000|50.000001000|
|two_logs|76.474420507|76.474420507|verify|11.000001000|11.000001000|
|canon|50.154976206|50.154976207|wrapper|53.712288000|53.712288000|
|sm|65.596036664|65.596036665|output (`[x]Q0`)|11.761902223|11.761902224|
|**exp_run**|**77.764745692**|**77.764745692**|**E[W] claim**|**76.406294606**|**76.406294607**|

**FIX-U:** `main_matrix<=1.37057e-08` + `split_abort<=1.97262e-13` + `descent=0` + meter `t_run=2^{112}` `<=4.94495e-11` + `storage=0` (`<=2^{93.4682}` B) + MR `<=1.73473e-18` + group/boot/SM `<=2.11053e-62` + num `0` `=>` **`success>=0.99999998>=0.999998`**. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`): **`E[W]<=1+(K/2^{64})*2^{77.764745692}<=2^{76.406294607}` u**.

## 6. Declared Exploratory Heuristics (Self-Contained)

- **H1 / H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08`), 2,979-class `{2,3,7,19}` `ET()`, `ExactScore2D` (`r_g=0.989645, sf=1.37814e-6, s0=3.17250e-7`), uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample HT sectors, 12D B2 H2 & `p_lat=41, lx2=63.5, R_a=391` HT calibration under `I=2^{88.35}/p` (`C_LAT_LEAF=6.296`), Chebotarev `0.30/0.08/0.16/0.20`.
- **H3 / H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.041, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring `M_gram` is unconditional.
- **H-SM / H-R / H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full `F_r`-ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram` (`main_matrix<=1.37057e-8`), validated in `hx_z6.py`, `verify_trim_pairs()`, and `verify_live_trim_pair()` (`11x10` & `18x11`).
- **H5 / H5-W / H5-C / H-ECM / H-SEP / H-EB0..H-EB3 / H-EB0-3G (`ADAPTIVE.md` §§1–2):** Uniform `p0_floor=0.001` empty-slot envelope (`H5`, `Phi_tree<=0.510902`, `E[runs/log]<=2.044579`), gated survivor bound `2.0*psurv512_hi` (`H5-W`), conditional omitted-factor child-incidence Dickman-ratio law (`H5-C`), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`b_mid1=88.9479/1090.0`, `b_mid2=130.875/620.0`), tested live in `diagnostics`/`boot_dp`/`boot_evidence`.
- **H-PT (§8):** `kernels_pt.s` §8.1; pop `<=1.011/1.032/0.0065`; `PT_FB_EXC=0.049` (stress `0.04806` at `0.414%`, `5/4,096`, `0/4,096` at `0.50%`, max `eps=0.428%`); `PT_BUILD_IR=2^{30.52}`. Zero unstated premises from `{2,3,7,19}`, `canon`, `E8_LOG2_V_LO=88.35`, `EMIT8_P_MIN=2^{41}`, `R_A_MAX=415`, `2^{56}/2^{55}/2^{53}` NTTs, `NTT2`, `C_LAT_EXC=2^{27.30}`, `C_LAT_LLL=2^{30.63}`, Gram BW, CRT SM, `Ct=54.4`, `SIEVE_HIT=10.26`, 1-bit `plan59`, and Pareto `KNAP-3G`.

## 7. Sensitivity & Ablation

- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `76.318931`, `lat_b2+10` `77.024418`, `srt_030` `76.407641`, `flat_shared` `76.450174`, `de_bruijn_tighter` `76.403749`, `boot_charge=4` `76.492929`, `4x`-surv `76.501636`.
- **Ablation (`part="ablation"`):** Every switch (`v72_all_off`, `PJ719_off`, `CANON_off`, `BOOT_3G_off`, `SM_CRT_off`, `PT_off`, `L_LA_off`, etc.) strictly raises the claim (`shipped_equals_declared=True`, `descbk_constants_ok=True`).

## 8. Patch-Stencil Lattice Emission & `EMIT8` Current-Population Normalization

1. **Current-Geometry `EMIT8` Denom (`v20_lat_b2.py::e8_orbit_flush_ir`):** Per ideal `(p,r)` (`p in [2^{41},2^{63.5}]`), `E_{12,trunc}(391.0)` count is lower-bounded by `(512/729)*Vol(E_{12}(391.0))/(12*p)=2^{88.4928}/p > 2^{88.35}/p` (`6x` below a full `Z_6`-orbit; `E8_LOG2_V_LO=88.35<=log2_V-0.05=88.3679`). Since `D(I)=J(I)/I` is strictly decreasing in `I`, dividing `N_SC`-bucket scans by `I=2^{88.35}/p` strictly upper-bounds per-record flush cost; `D(I)>0.98` uses `EMIT9` (`e8_denom_le_current_pop_ok=True`).
2. **PT (`part="pt"`, `pt_light_ok=True`):** At `R_a=391.00<=391.41, p_lat=41, lx2=63.5`: `0/4,096` fail `0.50%`, stress `0.414%` (`O=207`, `5/4,096`, `0.04806<=0.049`), pop `1.01045<=1.011`, `1.03147<=1.032`, `0.00629<=0.0065`, build `2^{30.515}<=2^{30.52}`, `38/38` + `11/11` mutants caught, `0`-mismatch live replay.

## 9. Verifier (`audit_bn_cm.py`)

Pure-stdlib `python3 audit_bn_cm.py`: default (`{"ht_run":5}`) `41/41` PASS in `~7.7s` (`219 MiB`); 12 extra parts (`sensitivity`, `ablation`, `descbk` `a/b`, `kernels`, `pt`, `diagnostics` `6/6`, `boot_dp`, `boot_evidence`, `dag_survivors`, `hx`, `filtsim`) ALL PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c kernels_v32.s kernels_pt.s` -> `0/0`.
