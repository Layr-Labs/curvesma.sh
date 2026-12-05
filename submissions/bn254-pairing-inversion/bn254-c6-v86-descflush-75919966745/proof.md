# bn254-pairing-inversion (v86): 4,089-Record Descent Flush Path (`tbnz #15`, shipped stubs + `desc_tail_apply`), Certified Radix-3/5 3-Prime NTT (`bw=(384,24)`), `+ls64` Computed-Ladder `pt_pair`, 2-Zone KNAP-3G `plan59` & Tuned 3-Gate Boot (`<= 2^75.919966745` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `43/43` default + 12 parts). Base: `bn254-c6-v84` (`e1e4ae08-a05f-426f-959a-4d98e1a9cc83`, `75.920279882`) via our add-only retighten sibling `bn254-c6-v84-retighten-75919710626` (rejected `dda61064`, `75.919710626`; that rejection's sole objection — the descent apply allowance `1.26` vs the shipped `tbnz x0,#14` 2,048-record cadence, unpriced end-of-descent tails and the vestigial `ER=1.25644` check — is fixed structurally in §4 and §Retighten below). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.0394*U'`, `+0.005` b `>4.05*SE`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=410`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`), certifying `u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`.
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.250977`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2394<=4.25`, `lat_lll<=0.2893<=0.85`, `C_LAT_LEAF=6.318`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), shell-free flush (§8; `e8_denom_le_current_pop_ok=True`), schedule-matched `3/4->24/25` Bareiss LLL (`C_LAT_LLL=293,356,496`), ellipsoid-DP `C_LAT_EXC=162,651,294`, 4,096-orbit `ht_pool.b85` (`p_lat=41, lx2=63.5, R_a=389`, `0` replay errs, max 16-seed `6.3158<=6.318`, `ht_run=5` pooled `6.2909`, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`), and `+ls64` computed-ladder `pt_pair` + 3-unrolled `gen_neg/pos` + fused `BP_EXT` + packed `pt_e3_build` (`kernels_pt.s`: `ht_run=5` `593.16M`/`632.12M=2^{29.236}`, all-16-seed max `701.24M=2^{29.385}<=2^{29.39}=PT_BUILD_IR`, `0` dev, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`F0_67_ON` + Radix-3/5 `NTT3`) & `canon`:** `C_SCAN_ZERO=0.375` -> `scan_zero<=0.2234<=0.23`; `g`-SRT `L_g=8` (`35,087<=35,100`), 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`, `CW+CW6` in `misc`), certified radix-3/5 `NTT3` (`R3_51`, `R5_51`, `R3_54`, live `r3_shoup_bfly`/`r5_shoup_bfly` & 3-prime Garner CRT `0` errs in `verify_ntt55_harvey4p`) -> `cof<=0.6054<=0.78`, total `<=6.4098<=7.05` Ir/cell -> **`collection<=2^{76.723369044}` u**; **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`nf=365.05, ng=460.18`, **50/50** zero-loss consecutive seeds, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, 50-run max `tab_r=0.7759<1.00`, peel `surplus_u>=2.159e-5`, `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds **unmodified** `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; live-emulated 4-limb CIOS `_seg_mont4_cios=162<=167=LA_MONT4_IR` in `kernels_pt.s`, `24/24` exact tests, `verify_live_trim_pair(901)` checks `N_sw>ncols` on `11x10` & `18x11`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.896015170}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.582142929}`**.

## 4. Pure k=1 Boole + Wald Boot, Upgraded `_desc_bound_q2_line8`, Schedule-Matched Bareiss LLL & `G===1.0`

248-row 1-bit 2-zone Lagrangian DP + KNAP-3G minimax `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=500.50>=500`, `p0_max<=0.003981<=0.005`), **upgraded computed-branch `_desc_bound_q2_line8`** (`kernels_pt.s`: `4.375+13.625/(0.709*sqrt(R))` Ir/cell, `60/60` exact tests `0` errs, `max_ov=13.625` (charged), `theta_3^{12}/theta_3^{11}>=0.70958>=0.709` over `R in [8..117]`), live-emulated 8x-unrolled `desc_sieve_hit8` with the complete shipped flush path (`SIEVE_HIT=6.392361`, full derivation in the retighten section; `9/9` + `6/6` live tests `0` errs), **schedule-matched Abel-summation per-column Bareiss LLL + live-emulated scalar kernels** (`_bareiss_vec_sub2x2=109`, carry-preserving `_bareiss_div_knuth` static `<=17*ql*D+68*ql+8*U+8*D+60`/`19*ql+8*U+68` with exact `ql=U-D+1` and forced add-back tests `0` errs, `_bareiss_swap_u3d1=116`, `_bareiss_swap_u3d2=207`, `swap_back_sr_updates==0` live; exact matching schedules `11/40->9/10` for `boot_dp`/`sq220` giving `FIX_LLL=40,692,920,651`, `3/4->24/25` for `ht_orbit` giving `C_LAT_LLL=293,356,496`, and live-verified `3/8->1/2->5/8->11/16->3/4` giving `PAIR_SETUP=11,798,286`, zero new premises), 3-gate 1-rung T2 ECM (`86.5521/1075, 130.875/620`), `boot=[174,87,13,1], ea=[2,1340]`, exact `KNAP-3G`, `boot_mini5a/5b` (`14,784` lattices, `0` mismatches, `6/6` point `>=0.6307`, `5/6` CI LBs `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`), and `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()` `799->707`, `92` purged rows, `500/500` descents, `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`) -> **`two_logs<=2^{75.445887595}` u** (`two_dag<=75.214057`, `two_boot_exp<=72.687744`, `Phi_tree<=0.497865`, `E[runs/log]<=1.991497`, `boot_prob>=5.8770e-15`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.723369043|76.723369044|misc|68.644371272|68.644371272|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.582142929|69.582142929|
|gen|64.896015169|64.896015170|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|75.445887594|75.445887595|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|output|11.761902223|11.761902224|
|exp_run|77.278417829|77.278417830|E[W] claim|75.919966744|75.919966745|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.875e-13` + meter `t_run=2^{112}` `<=4.291e-11` + MR `<=1.735e-18` + group/SM `<=2.125e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.278417830}<=2^{75.919966745}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.318`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi` (`H5-W`), `G===1.0` unconditionally on `[54.4,59.0]` (`verify_h5c_omitted_incidence()` `799->707`, `92` purged rows, `500/500` descents), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`86.5521/1075`, `130.875/620`; `H-EB1` `boot_mini` `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{29.39}`. Certified radix-3/5 3-prime NTT triples (`NTT3_R3_51`, `NTT3_R5_51`, `NTT3_R3_54`, enabling `bw=(384,24)`), `+ls64` computed-ladder `pt_pair`, 2-zone KNAP-3G `plan59` & tuned 3-gate boot (`86.5521/1075`), computed-branch `_desc_bound_q2_line8`, schedule-matched Bareiss LLL + live-emulated scalar Bareiss kernels (`C_LAT_LLL=293,356,496`, `PAIR_SETUP=11,798,286`, `FIX_LLL=40,692,920,651`), `desc_sieve_hit8` (`SIEVE_HIT=6.392361`, complete 4,089-record flush path), `_seg_mont4_cios`, `F0_67_ON`, `C_SCAN_ZERO=0.375`, `G===1.0`, deterministic `EMIT8` flush (§8), `{2,3,7,19}` PJ, `canon`, `R_A_MAX=410`, `NTT2`, `C_LAT_EXC=162,651,294`, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G` add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.804351`, `lat_b2+10` `76.690045`, `srt_030` `75.921747`, `flat_arena` `75.978810`, `dB_tighter` `75.916775`.
- **Ablation (`30` switches, all raise claim):** `shipped_all_on` `75.919966744`, `v75_all_off` `76.159092888`, `BOUND_CELL_Q2_off` `76.072335205`, `LA_MONT4_off` `75.920940380`, `F0_67_off` `75.927633746`, `v75_exc394_off` `76.007609654`; `part="descbk"` (`a`/`b`): `PAIR_off` `76.138996`, `FIXB_off` `76.178180`, `HIT_off` `76.346465`, `all_off` `76.697834`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)` (`R_a=389.00<=389.44`), C1–C3 + IH (`fd_bounds.py` at `Lg=63.5, R_a>=385.0`: `lemma_e min=+1.961>0`, `C_LAT_EXC=162,651,294`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Deterministic Shell-Free `EMIT8` Flush Accounting:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}` across all 64 shells, `m_gs_ell_dp` certifies `K_s(O)=3*m_gs_ell_dp(s)` and `T_s(O,G)=floor((F_s-G+1)/K_s(O))>=1` (`F_s=16,375`). For **any** `N_emit(O,s)>=0`, `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `J_fix(O,G):=sum_{s=0}^{63}(ceil(L_s/T_s)*2.75+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64` (`R_A_MAX=410`). Adding `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg=2^{88.330808}<V_{E_{12,trunc}}`; `D(O)>0.98` -> `EMIT9`) cancels `1/p` with `p` identically against `V_{E_{12,trunc}}*ln(63.5/41.0)` (`e8_denom_le_current_pop_ok=True`).
- **Calibration:** `0/4,096` fail `0.50%` (max `0.430%`); stress `0.414%` -> `10/4,096` (`0.06325<=0.064=PT_FB_EXC`); max 16-seed `k_live=4` bound `6.3158<=6.318=C_LAT_LEAF` (`ht_run=5` pooled `6.2909`, `0` replay errs/16 seeds); `PT_BUILD_IR=2^{29.39}>=2^{29.385}` (all-16-seed max `701.24M`; `ht_run=5` `632.12M=2^{29.236}`), `C_LAT_LLL=293,356,496`, `E_0<=2^{62.5986}` B.

## 9. REPLAN, `R=72` `Ct=54.4` Bottom Nodes & `KNAP-3G`

`c6_data.b85`: exact dense `cells[2..117]`, 248-row 1-bit 2-zone Lagrangian DP + KNAP-3G minimax `plan59` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `bot_mu>=(1999.30,1843.39)`, `bot_p0<=(0.001001,0.001084)`), upgraded `_desc_bound_q2_line8` (`4.375+13.625/(0.709*sqrt(R))`), `G===1.0` on `[54.4,59.0]`, `desc_sieve_hit8` (`SIEVE_HIT=6.392361`, retighten-section derivation), schedule-matched scalar Bareiss LLL (`PAIR_SETUP=11,798,286`, `FIX_LLL=40,692,920,651`), 3-gate boot (`[174,87,13,1]`, `ea=[2,1340]`, `86.5521/1075`, `130.875/620`), exact `KNAP-3G` -> `Phi_tree<=0.497865`, `E[runs/log]<=1.991497`, **`two_logs<=75.445887595`**.

`audit_bn_cm.py`: `43/43` default + 12 parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64` `0/0`.

## v86 provenance: the complete 4,089-record descent flush path (Class-A structural fix)

This package is an add-only sibling of `bn254-c6-v84-retighten-75919710626` (our rejected
`dda61064`, claim `75.919710626`). The rejection objected that the descent charge
`SIEVE_HIT=6.385=41/8+1.26` was never reconciled end-to-end: the shipped kernel's marker
`tbnz x0,#14` pins flush events at most every 2,048 records per tab cell (so the main path's
4,089-record amortization cannot transfer), the end-of-descent partial-ring tails were unpriced,
and `v25_verify.py` bound a vestigial hard-coded `ER=1.25644` instead of the printed complete
apply value. v86 fixes all three structurally — the kernel, the ring geometry, the tail path and
every binding check — and charges the complete ceiling.

### Kernel changes (`kernels_v32.s`; all other v84-retighten constants unchanged)

1. `desc_sieve_hit8` (`41` ops, unchanged: labels are free) now carries per-hit continuation
   labels `.Ldsc_0..8` and tests `tbnz x0,#15` (was `#14`) with per-hit exit targets
   `.Lds_fl_0..7`. The descent ring contract is now identical to the main-path `EMIT9` geometry:
   8 tab lanes, one 64-KiB-aligned line each; a hit appends one 8-B record at the lane's old
   pointer from `line+64`; the marker fires exactly at the 4,089th record per lane (old pointer
   `line+32768`, the page's last record), i.e. **once per 4,089 records between serviced events**.
2. New segment `desc_fl_stubs` (32 ops): per exit position `j`, a 2-op exit stub
   (`adr x9,.Ldsf_cj; b emit_direct_flush`) and a 2-op continuation stub
   (`add x2,x2,x26; b .Ldsc_{j+1}`), so a mid-group marker exit is serviced by the shipped
   `emit_direct_flush` (page-header refill `mov x7,#4089`, `lat_sync_apply` call, tab re-arm
   `str x0,[x2]` resetting the lane to `line+64`, `br x9` resume) and the kernel resumes
   mid-group with zero lost or doubled hits.
3. New segment `desc_tail_apply` (6 ops): at descent end, each lane's partial ring (residual
   `FB in [0,4088]` records, already contiguous at `line+64`) is written a page header
   (`stp x11,x4,[x3]`) and applied as one page event via the shipped `lat_sync_apply ->
   apply_page -> apply`.

### Complete `SIEVE_HIT` derivation (every component priced from shipped segments)

| # | Component | Price | Source |
|---|---|---:|---|
| 1 | `desc_sieve_hit8` body | `41/8 = 5.125` Ir/hit | static count (labels free) + `9/9` live emu (42 executed incl. driver return) |
| 2 | `lat_apply` body | `(1280+2)/1024 = 1.251953125` Ir/record | `apply_block_ops=1280` (label arithmetic); the `+2` covers the 128-block loop checks |
| 3 | full-page event | `63/4089` Ir/record | `13` `emit_direct_flush` live path + `4` `desc_fl_stubs` + `11` `apply_page` + `28` `lat_sync_apply` + `7` e2e-measured fixed (ladder end checks, sub-8-record `.Lla_tail` at 4 Ir/record, `.Lla_ret`; measured `6.76` on a 4,089-record page) |
| 4 | end-of-descent tail | `8*76/(cells[72]*2*ln(54.4/8))` Ir/record | `8` lanes x `76` = `desc_tail_apply` `6` + `5` driver loop ops + `11` + `28` + `26` e2e-measured worst residual-page fixed (`25.24` at `FB=7 mod 8`, e.g. `FB=1031`); amortized over the `R=72` bottom node's own hit estimate `cells[72]*2*ln(54.4/8) = 2^75.40` (every tree walk includes it), `= 1.2e-20` |
| — | **complete ceiling** | **`6.392360315`** | `= 5.125 + 1.251953125 + 63/4089 + 608/2^75.40` |
| — | **`SIEVE_HIT` charged** | **`6.392361`** | 6-dp round-up; bound by `desc_apply_ceiling` checks (below) |

`model_bn254_v6.py::desc_apply_ceiling` re-derives this table live from `kernels_v32.s`
(`marker_bit=15`, `page_records=4089` parsed from `mov x7,#4089`, `desc_sieve_hit8_ops=41`,
`desc_fl_stub_ops=32`, `desc_tail_apply_ops=6`, `emit_direct_flush_ops=16`, `lat_sync_apply_ops=28`,
`apply_page_ops=11`, `apply_block_ops=1280`) and is bound three ways: the default part's
`descbk_constants_ok` (`complete <= SIEVE_HIT`, printed with every component), the `kernels`
part's `v25_upgrades_ok` (`lat_apply_e2e` now prints `desc_apply_ceiling.complete=6.392360315
<= desc_sieve_hit_charged=6.392361` — the check that replaces the reviewer-named vestigial
`ER=1.25644 <= C_LAT_APPLY` line), and `c6_adaptive.py::verify_v43_descent`
(`DZ['complete'] <= SIEVE_HIT and DZ['ok']`).

### Live verification of the new flush behavior (bit-exact)

- **`9/9` exit-position emulation** (`c6_adaptive.py`, all 8 lanes' 64-KiB lines at
  `262144+A*65536`, marker armed at `+32768`): for every exit position `AH in 0..7` the walk
  exits after exactly `5*AH+5` ops with the fired lane's tab entry bumped and its record stored;
  the static check verifies all `tbnz` test bit `15`.
- **`v25_verify.py::desc_flush_e2e`** runs the real segments (`desc_sieve_hit8` + `desc_fl_stubs`
  + `desc_tail_apply` + `emit_direct_flush` + `lat_sync_apply` + `lat_apply_page` + `lat_apply`)
  as one program over `8` lanes for residual sizes `FB in {1,2,7,8,14,1031}` (groups
  `4089+FB`): the marker fires exactly `8` times per workload (once per lane at group `4089`
  — the cadence proof: a 2,048-record marker would fire `16+` times), per-segment executed-op
  counts are exact (`41*G-fires+G`, `13*fires`, `28*(fires+8)`, `11*(fires+8)`, `6*8`,
  `4*fires`), every counter byte ends at its exact expected tag sum (each record applied
  exactly once), and the aggregate total (excluding the per-group driver return, as in the base
  `41/8` scope) is within the charged decomposition.
- **Ring cadence model** (`v25_verify.py` `desc_ring_cadence_errs`, was `tbnz14_single_slot_errs`):
  4 line offsets x 8,199 records: single-slot marker at `line+32768`, page bounds
  `[line+64, line+32776)`, reset `line+64`, `8` full pages + `84` residual records conserved.

### Consequential re-derivations (package's own `compute_ledger`)

`SIEVE_HIT 6.385 -> 6.392361` moves claim `75.919710626 -> 75.919966745` (`+0.000256119` b),
`exp_run 77.278161711 -> 77.278417830`, `two_logs 75.444975191 -> 75.445887595` (all other rows
unchanged at 9 dp); `gate_K`, `success` unchanged. The claim beats the board leader
(`75.920279882`) by `0.000313137` b and our accepted best (`0fc89dc8`, `76.033274229`) by
`0.113308484` b. `C_LAT_APPLY=1.26` (the main collection path's budget, licensed by the 16-seed
`C_LAT_LEAF=6.318` replay) is untouched, as are all other v84-retighten constants and every
manifest bound (the descent ring scratch — 8 x 64-KiB lines + 8 x 24-B tab entries, `<=512 KiB +
192 B` per descent — is far below every cap; see STORAGE.md §3).
