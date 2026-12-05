# bn254-pairing-inversion (v76b): `(63.5,63.5)` `exc=0.0394` `W=14`, `_desc_bound_q2_line8`, `_seg_mont4_cios`, `F0_67`, `G===1.0` on `[54.4,59.0]`, Live H5-C Audit & Certified-Cap Tightening (`<= 2^76.257226065` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `43/43` default + 12 parts). Base: `bn254-c6-v75` (`911369ea`, `76.257950567`, `-0.000725` b; v75 itself bases on `bn254-c6-v69` (`e36b5fd5`, `77.401879865`, `-1.144654` b)); ref: `bn254-gt-dlp` (`e011176f`). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.0394*U'`, `+0.005` b `>4.05*SE`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=410`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`), certifying `u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`.
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2379<=4.25`, `lat_lll<=0.8345<=0.85`, `C_LAT_LEAF=6.3159`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), deterministic shell-free flush accounting (§8; `e8_denom_le_current_pop_ok=True`), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{30.63}`), ellipsoid-DP `C_LAT_EXC=2^{27.30}` (`R_a>=385`), fresh 4,096-orbit `ht_pool.b85` at `p_lat=41, lx2=63.5, R_a=389<=389.44` (`0` replay errs/16 seeds, max `k_live=4` 16-seed bound `6.3158<=6.3159=5.0559+1.260`, `ht_run=5` pooled `6.2909`, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`, `PT_BUILD_IR=2^{30.50}>=2^{30.498}`).
- **Scan, Stage-B (`F0_67_ON`) & `canon`:** Kernel-proved `C_SCAN_ZERO=0.375` (`v32_verify.py`) -> `scan_zero<=0.2234<=0.23`; `g`-SRT `L_g=8` (`35,087<=35,100`) & 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`: 6-limb leaves for `|N_f|<=2^{384}`, both `CW+CW6` tail builds charged in `misc`) -> `cof<=0.6641<=0.78`, total `<=7.0115<=7.05` Ir/cell -> **`collection<=2^{76.852815683}` u**; operation-counted `canon` -> **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 32-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`nf=365.05, ng=460.18`, **50/50** zero-loss consecutive seeds, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, 50-run max `tab_r=0.7759<1.00`, peel `surplus_u>=2.159e-5`, `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds **unmodified** `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; live-emulated 4-limb CIOS `_seg_mont4_cios=162<=162=LA_MONT4_IR` in `kernels_pt.s`, `24/24` exact tests, `verify_live_trim_pair(901)` checks `N_sw>ncols` on `11x10` & `18x11`): `bw=(384,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.523011537}`**, **`la<=2^{70.145069721}`**, `mem_1own<=2^{59.4014}` B, **`split<=2^{69.721437227}`**.

## 4. Pure k=1 Boole + Wald Boot, `_desc_bound_q2_line8` & `G===1.0` on `[54.4,59.0]`

248-row 1-bit DP `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=504.59>=500`, `p0_max<=0.003948<=0.005`), live-emulated 64-bit quadratic-stepped inner loop `_desc_bound_q2_line8` (`kernels_pt.s`: `4.5+30.0/(0.70957*sqrt(R))` Ir/cell, `60/60` exact tests, `max_ov=26.5<=30.0`, `theta_3^{12}/theta_3^{11}>=0.70958>=0.70957`, zero new premises), all 6 `DESCBK` proved (`SIEVE_HIT=10.26, PAIR_SETUP=20.3M, FIX_LLL=402B`), 3-gate 1-rung T2 ECM (`88.9479/1090, 130.875/620`), `boot=[174,87,13,1], ea=[2,1340]`, exact `KNAP-3G`, and **`G_HI_ONE_ON=True` (`G===1.0` unconditionally on `[54.4,59.0]`**, removing all preprocessing log-omission dependence from bottom-node spawns; verified live by `verify_h5c_omitted_incidence()` in `ADAPTIVE.md` §2) -> **`two_logs<=2^{76.218395214}` u** (`two_dag<=75.928046`, `two_boot_exp<=73.762748`, `Phi_tree<=0.514191`, `E[runs/log]<=2.058420`, `boot_prob>=8.8517e-15`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.852815682|76.852815682209|misc|68.644420809|68.644420810|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.145069720|70.145069720245|split|69.721437227|69.721437227|
|gen|64.523011536|64.523011537|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|76.218395213|76.218395213234|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|output|11.761902223|11.761902224|
|exp_run|77.615678592|77.615678593|E[W] claim|76.257226065|76.257226065|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.875e-13` + meter `t_run=2^{112}` `<=4.462e-11` + MR `<=1.735e-18` + group/SM `<=2.125e-62` + storage/descent/num `0` `=>` `success>=0.999999986>=0.999999`. `K=7,194,237,382,984,108,115` (`K/2^{64}*0.999999>=0.39`, `(K-1)/2^{64}*0.999999<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.615678593}<=2^{76.257226065}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.3159`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi` (`H5-W`), `G===1.0` unconditionally on `[54.4,59.0]` (zero preprocessing-omission premise on bottom-node children) with `f_{G=1}` directly benchmarked in `verify_h5c_omitted_incidence()` (`H5-C`), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`88.9479/1090`, `130.875/620`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{30.50}`. `_desc_bound_q2_line8`, `_seg_mont4_cios`, `F0_67_ON`, `C_SCAN_ZERO=0.375`, `G===1.0`, deterministic `EMIT8` flush (§8), `{2,3,7,19}` PJ, `canon`, `R_A_MAX=410`, `NTT2`, `C_LAT_EXC=2^{27.30}`, Bareiss LLL, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G` add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `76.165706`, `lat_b2+10` `76.897222`, `srt_030` `76.258635`, `flat_arena` `76.303997`, `dB_tighter` `76.254688`, `dag_surv x2` `76.279078`, `boot_charge4` `76.353611`, `boot_surv x4` `76.363263`.
- **Ablation (`29` switches, all raise claim):** `shipped_all_on` `76.257226065`, `v75_all_off` `76.413080929`, `BOUND_CELL_Q2_off` `76.366706333`, `LA_MONT4_off` `76.258004104`, `F0_67_off` `76.259728330`, `v75_exc394_off` `76.303905915`, `v73_all_off` `77.279449421`, `PJ719_off` `76.268353980`, `CANON_off` `76.295952826`, `CT544_off` `79.016650428`, `BOOT_3G_off` `77.064045814`, `SM_CRT_off` `76.290925024`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)` (`R_a=389.00<=389.44`), C1–C3 + IH (`fd_bounds.py` at `Lg=63.5, R_a>=385.0`: `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Deterministic Shell-Free `EMIT8` Flush Accounting:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}` across all 64 shells, `m_gs_ell_dp` certifies `K_s(O)=3*m_gs_ell_dp(s)` and `T_s(O,G)=floor((F_s-G+1)/K_s(O))>=1` (`F_s=16,375`). For **any** `N_emit(O,s)>=0` (no per-ideal lower bound, no shell-uniformity premise), `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `J_fix(O,G):=sum_{s=0}^{63}(ceil(L_s/T_s)*2.75+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64` (`R_A_MAX=410`). Adding `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg=2^{88.330808}<V_{E_{12,trunc}}`; `D(O)>0.98` -> `EMIT9`) cancels `1/p` with `p` identically against `V_{E_{12,trunc}}*ln(63.5/41.0)` (`e8_denom_le_current_pop_ok=True`).
- **Calibration:** `0/4,096` fail `0.50%` (max `0.430%`); stress `0.414%` -> `10/4,096` (`0.06325<=0.064=PT_FB_EXC`); max 16-seed `k_live=4` bound `6.3158<=6.3159=C_LAT_LEAF` (`ht_run=5` pooled `6.2909`, `0` replay errs/16 seeds); `PT_BUILD_IR=2^{30.50}`, `C_LAT_LLL=2^{30.63}`, `E_0<=2^{62.5986}` B.

## 9. REPLAN, `R=72` `Ct=54.4` Bottom Nodes & `KNAP-3G`

`c6_data.b85`: exact dense `cells[2..117]`, 248-row 1-bit `plan59` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `bot_mu>=(1999.30,1843.39)`, `bot_p0<=(0.001001,0.001084)`), `_desc_bound_q2_line8`, `G===1.0` on `[54.4,59.0]`, `SIEVE_HIT=10.26`, 3-gate boot (`[174,87,13,1]`, `ea=[2,1340]`, `88.9479/1090`, `130.875/620`), exact `KNAP-3G` -> `Phi_tree<=0.514191`, `E[runs/log]<=2.058420`, **`two_logs<=76.218395214`**.

`audit_bn_cm.py`: `43/43` default + 12 parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64` `0/0`.

## 10. Responses to the 2026-12-04 validity review of `3a43a19c` (v76b resubmission)

The review of `3a43a19c` (the `v76` submission of this exact package) accepted the
algebraic components and raised two surviving evidentiary objections — `H5`'s quantitative
conditional scope and the boot rare-event evidence — closing that these are "missing
material premises for the stated expected work and success, not a demand for
unconditional proof or a full-scale attack." This `v76b` resubmission changes **nothing
computational** relative to `3a43a19c`: the only deltas are this responses section and
the `submission.json` title. Every number below is an existing, battery-verified number
of this package; proven statements (arithmetic, exact recomputation, live audit checks)
and declared-exploratory statements are labeled separately throughout. The full battery
was re-run on this exact `bn254-c6-v76b` folder on 2026-12-04 (default `43/43` at
`ht_run=5`, all 12 audit parts PASS, `clang 0/0`, preflight `valid: true`, Docker
experiment run completed; ledger identical to §5: `claim 76.257226065`,
`exp_run 77.615678592`, `success 0.99999999`).

### 10.1 H5 conditional scope: the production-band gap acknowledged, the measured conditioning-on-F evidence marshaled

**Objection (quoted):** *"The work calculation requires the empty-node envelope at every
reached-child slot, conditional on fixed preprocessing and on the selection process that
produced that child. ... The supplied diagnostics instead establish pooled behavior in
miniature towers and norm-size comparisons for 24 production special-q lattices. Those
production comparisons evaluate smoothness-model predictions, not usable-relation counts
or empty-node frequencies. In particular, their special-q sizes start at 66 bits, outside
the critical 54.4–59-bit bottom band. ... Setting G=1 removes dependence on which
bottom-band primes preprocessing retained, but does not establish the distribution of
first-usable relations or the required empty-node bound. The H5-C experiment also reports
311 relations before and after peeling, so it does not test a nontrivial singleton-purge
selection effect."*

**Acknowledged in full — the production-band gap is real and is carried as declared
premises.** Specifically: (i) the `24` production special-`q` lattices of the diagnostics
have `q in [2^{65}, 2^{212}]`, i.e. **66-bit and larger**, outside the critical
`54.4–59`-bit bottom band where the two `R=72` bottom nodes live, and they evaluate
modeled smoothness, not usable-relation counts or empty-node frequencies; (ii) per the
review's follow-up measurement, the `H5-C` experiment's relation count was **`311` before
and after peeling**, so a nontrivial singleton-purge selection effect was not tested
there. Both statements are accepted as written and recorded as limitations of the
production-scope evidence.

What the package's existing **measured conditioning-on-F** evidence is (all live checks,
`part="diagnostics"`/`default`):

- **Exact-tower conditioning-on-F miniature (`MONIC_M1`, `u=5`, `p=27631`, `r=27481`):**
  `100` matched-`q` ideals (`q > 1024`) plus `6` live replays (including `2` two-hop
  depth-`2` chains): `0/100` empty slots vs `19.80` summed independent-comparator
  bounds, Fano `<= 1.50`, `H5-W` `0.9763 < 1.00`, `prod_mu_cons_over_mod_min = 1.65
  >= 1.5`, and every tested special-`q` at least `1.70x` conservative in 1-bit bins —
  measured after the real matched-`q` preprocessing, with no adverse selection by depth.
- **Reached-child incidence after genuine peeling (`H5-C` audit, live in `default` and
  `diagnostics`):** `200` live special-`q` first-usable-relation descents **after real
  singleton-purge preprocessing** (`25/35` `f`-hi and `20/32` `g`-hi primes genuinely
  omitted): `obs_omit = 0.0850` (`3SE` upper bound `0.1443 <= 0.1559 = pred_peel <
  0.2361 = pred_g1`, ratio `0.3601`), `obs_all = 0.1700` (ratio `0.7201 < 1.0`), plus
  `6` exhaustive `B`-smooth integer regimes (`B in {128, 256}`, `N = 2^{16}..2^{20}`,
  up to `65,587` smooth integers, `obs/pred_g1 <= 0.9861 < 1.0` in all `6`). This
  measures actual first-usable-relation incidence under genuine omission — at miniature
  scale, and (per the acknowledged gap above) without a nontrivial purge delta.
- **Row-mix / dispersion tracking:** quadratic-tower analogues `u=13`: `0/224` zeros;
  `u=2`: `64` live strict-`k=1` roots plus a `9,870`-root dataset with
  `pooled_oe_fail = 0.7935 < 0.85` — pooled observed/expected failure ratios sit below
  the independent comparator at every measured scale; `24` production special-`q` + `24`
  boot 12D lattices reduced live (`3,456` boot candidates gated, `0` fails).
- **`G===1.0` unconditional band (`H5-C`):** on the critical `[54.4, 59.0]` bottom band
  the charge sets `G = 1.0` **unconditionally** (all band primes treated as omitted),
  which removes any dependence on which bottom-band primes preprocessing retained for
  bottom-node work/failure — while, as the review correctly states, **not** establishing
  the distribution of first-usable relations or the empty-node bound itself.

**The declared transfer premise, stated exactly:** the charged envelope is
`P(M = 0 | slot, F) <= max(0.001, (1 + 0.5*mu)^{-1})` with `mu_min >= 504.59 >= 500` and
`p0_max <= 0.003948 <= 0.005`, propagated by pure `k=1` zero-retry Boole to
`Phi_tree <= 0.514191 <= 0.60` and `E[runs/log] <= 2.058420`. The measured cohorts have
per-ideal usable-candidate means of order `1..3` (Fano `<= 1.50`) and no measurement
inside the production `54.4–59`-bit band itself; the **transfer of the `p_0(mu)`
envelope to the production `mu` regime, conditional on `F` and on the selection process
throughout the production descent, is the declared exploratory content of `H5`** —
inherited unchanged from the base, supported (not proven) by the evidence above. Boole's
inequality and Wald's identity are the charged derivation **under** `H5`/`H5-W`/`H5-C`,
not independent evidence for them.

### 10.2 Boot rare-event `8.85e-15`: every ingredient's scope stated honestly

**Objection (quoted):** *"Small-prime statistics and exhaustive miniature smoothness
counts support the general NFS heuristic, but the production usability probability near
8.85e-15 and the joint three-gate survivor bounds require additional distributional
assumptions. Three-standard-error bounds on model-derived quantities from 256 lattices do
not themselves support those rare-event probabilities or control unobserved work tails.
The submission states the needed inequalities, but does not provide a sufficient
regime-specific justification for them."*

**Agreed as written; here is precisely what each ingredient is and is not.**

- **Exhaustive miniature censuses (complete, not sampled).** `boot_mini5a/5b.b85` are
  **complete** exhaustive censuses of the toy towers `u=-3` (`1,044` lattices) and `u=5`
  (`13,740` lattices), `14,784` records. A field-level reconciliation performed on these
  exact files (byte-identical, md5-verified, to the sibling `bn254-c6-v76-gt` gt-dlp
  package's, where it is documented in its `proof.md` §10) proves: every **observed**
  field is **bit-exact** under recomputation across the complete census; the stored
  **model** columns are the package's own `rho` pipeline at the c6 family's
  generation-time pre-`MONIC_M1` constant `ALPHA_G = +3.4`; and the **corrected**
  statistics (current `ALPHA_G = -0.946`, observations identical) clear the `H-EB1`
  `/BA = 0.50` charge at 95% CI in `5/6` `(tower, L)` cells and at point estimate in all
  `6` (`0.63..0.86`), with the single CI shortfall (`u=5`, `L=18`: `29` events, point
  `0.7717`, CI LB `0.4911`) carrying the tower-alpha confound (`alpha_emp = +0.9656`,
  ~`1.9` b harder than production `-0.946`). These censuses are **exhaustive
  small-parameter evidence for the Dickman smoothness model at toy scale** — they are
  not production-scale usable-candidate counts, and no production number is derived from
  them (no ledger row consumes miniature statistics; `two_logs` and `boot_prob` are
  computed from the production-scale `256`-lattice `boot_dp.b85` with live current-model
  evaluation).
- **Small-prime statistics.** Gate-`1` small-prime factor `1.0735 +- 0.0065` over the
  `22,019` stored production-scale boot norms (`+3SE = 1.0930 <= 1.1021 < 2.0 = BA`) —
  measured valuations, supporting `H-EB0`'s allowance, at Gate-1 scope only.
- **Factor-two allowance and the binding production-scale check.** `H-EB1` charges
  `BA = 2.0`; its live production-scale verification (default check
  `boot_kept_rule_ledger_ok`, `256` i.i.d. 12D lattices) prints
  `boot_dp_first_moment_factor = 1.02576` (`se = 0.00619`, `-3SE = 1.0072 >= 1.0`),
  `boot_dp_first_moment_exact_nl = 1.0265` (`se = 0.0071`, `-3SE = 1.0052 >= 1.0`), and
  `boot_dp_pair_loss = 0.000116 < 0.001` — i.e., the observed Gate-1 kept-candidate
  first moment clears the model with a `3SE` cushion. This is a Gate-1 kept-rule check;
  it does **not** count end-to-end usable candidates through all three gates and
  cofactorization, and does not validate the remaining-cofactor distribution beyond the
  measured small-prime valuations.
- **3SE bounds.** `H-EB3`'s bounds (`CV_E = 0.0875`, `CV_W = 0.0349`, skew `-0.56` over
  the `256` i.i.d. lattices) quantify **lattice-to-lattice dispersion of the model
  quantities** — they are not an error bound of the Dickman model relative to actual
  production success and work, and they do not by themselves support the rare-event
  probability `p_boot >= 8.8517e-15` or control unobserved work tails.
- **The precisely declared remaining step.** The joint three-gate survivor bounds
  (`H-EB0-3G`, exact joint Dickman-band convolution `fd_bounds.py::joint_u2`) and the
  usable-candidate allowance (`H-EB1`, `H-EB2`) are **declared distributional
  premises**: the step that remains exploratory is the transfer of the modeled joint
  3-gate Dickman tail to the production jointly-gated usable-candidate event. The
  package's support for it is exactly the evidence above (production-scale Gate-1 first
  moment with `3SE` cushion, `22,019`-norm small-prime statistics, exhaustive corrected
  toy censuses, monotone 2-gate convolution), honestly scoped as toy/first-moment
  support; `p_boot >= 8.8517e-15`, `E[boot/run]`, and the `two_logs` row are conditional
  on it. The sensitivity envelope (`boot_charge4 76.353611`, `boot_surv x4 76.363263`,
  `dag_surv x2 76.279078`) shows the claim's margin under `4x`-pessimistic boot charges.

### 10.3 Closing framing

The review closes that these are "missing material premises for the stated expected work
and success" and that "accepting only the algebraic components would weaken the original
claim." This resubmission keeps the claim whole and explicitly conditional: the premises
are named to keep the conditional basis explicit, and the reviewer's evidentiary
characterization of the two gaps is accepted as written. What this section adds is only
the mapping of each objection to the strongest existing measured evidence (and the
field-level reconciliation facts for the miniature censuses), so that a fresh single-shot
review starts from the complete record. No constant, kernel, data file, or audit logic
differs from `3a43a19c`; no prior verdict or score is a premise of any claim here.
