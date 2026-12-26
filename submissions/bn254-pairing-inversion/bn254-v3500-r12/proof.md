# BN254 `bn254-pairing-inversion` v3500-r12 Proof

## 1. Problem, Architecture, and Claim
- **Curve/Task:** BN254 over F_p, u=4965661367192848881, p=36u^4+36u^3+24u^2+6u+1, r=36u^4+36u^3+18u^2+6u+1, k=12. Given target z in G_T, output (P_0, [k]Q_0) with e(P_0,[k]Q_0)=z (verify<=2^11.000001 u).
- **exTNFS:** (6,2) tower, h(t)=t^6-2t^5+t^4+2t^3-4t+3 (disc=-184832, w_K=2, Gal=S_3=D_3, NOT C_6; order-3 j plus negation folding). f,g in `model_bn254_v6.py`, `v20_lat_b2.py`.
- **Cost Model:** Scalar ARMv8.7-A+ls64+lse, C=20000/u, 0 SIMD/FP/x18/ADRP/libc (`clang -Werror -mgeneral-regs-only -ffixed-x18` 27/27 across armv8.7-a+ls64+lse, armv8.2-a+lse, armv8-a). Flat-64 <2^64 B/node, <2^100 B global, advice=0, 0 `os.fork()`.
- **FIX-U Claim:** `70.996018372` log2 u (`70996018372/1e9`, `exact=70.996018370480`, `exp_run=72.354469457`, `gate_K=7194244577235879602`, `p_gate=0.39000078`, `p_run>=0.999998`). Preprocessing is `72.354469457` log2 u inside the 17-row total. Delta: -1.781 mbit vs v3500-r11, -28.799 mbit vs v3500-s3.
- **Gate Rounding:** Uniform 64-bit gate `gate_K/2^64` before full work; outward Decimal rounding enforces `log2(1+gate_K/2^64*2^exp_run_decl)<=70.996018372` and `log2(sum(2^ceil9_row))<=72.354469457`.

## 2. Smoothness and Audited W29+W2B Base
- **TA1-12K(15M,B=8) (L1):** `fd_bounds.thm_a1_lb` float64 `sumprod` lower bound (P0=15M, M=12000, nb=8, B=8, um=(6.05,7.25), Higham `gd=max(1e-11,(i+16)*2^-51)`, Buthe 2018 Thm 2 + Dusart 2018 Thm 4.2). Block-8 tail coarsening uses `k4=aq*(1-16*2^-51)` only for `a-x4>=M+8` (past the `j<=M+3` ramp, where `Lv` is monotone non-increasing, so `sum(ak[j:j+8])*d[j+7]<=sum(ak[j+t]*d[j+t])`). Verified `mono_err=0/0` (u>=1) on 66.0/66.25 (`l66[-1]=1.730808e-05`, `l6625[-1]=3.997291e-07`, `Fo/Ho=12000`, `1e-12` final factor); `log2_V=84.334472`, `Ra=309.17`, `aI=84.24<=log2_V-0.05`.
- **JB10:** Exact `Fraction` downward grid `floor(v*512)/512` (`r=10, mc=20, ci=3e-8, cp=3e-9, gs=512, e1=7, e2=8, n_cls=12930`, `ex_f=8.03358, tr_f=8.03278, df=0.00079`, `ex_g=5.41069, tr_g=5.40980, dg=0.00089`, `sum_p=1`), 0 OOB.
- **W29-PKT7D:** 5D Z-linear `(a_0,a_2..a_5)` coalescing `8*(W/487)=2^46.18 B` inside `emit=63.5493` (0 extra RAM), `168` `w9_*` stubs + E2E `w22_dl3_fast_8k`, `K=3` warm LLL in `DR()` (`+11*KZ` on `[44.5,58.2]`, `+0.55*KZ` on `[58.2,66.25]`, `224327<=0.55*KZ`).
- **W29-SLAB16:** `16` 8D-o4 + `6` `w9_*` `[40.5,44.5]` slab (`W27_RA_SLAB=310>Ra=309.17`, `score_node=63.9932`, `1,040`-lat `dab33779b33cf504`, `pct_8d=92.9%`, `u3=2.98584<=2.9862`, `3.42301/5.03035`). *Inherited:* `v20_lat_b2.py::Fj` projects `a_0//W_s` in 1D vs 2D nodes in `stor_bound.py::Gk()` (preserved verbatim).
- **W29-BOOT-TAU & W29-SLACK87:** `tau1=1295.5` across `4,096` `boot_dp` lattices; `slack=87.0`, `exc=0.00570>exc_crit=0.005688` (`AR=128, W=18.5, stalls=False`).

## 3. Orthogonal Wave 1O/1P/2A-R2 Stack
1. **Opt1b `K_DH_17_NOTBNZ` (`kernels_v32.s`):** 3-op `seg_desc_sieve_hit8` (26 ops, `DW._aj=4.6925`). `stor_bound.Gd()` bills `slab_B=131072` (128 KiB/owner, 16384x8B), `flush_mu<=2048`, `r_max=48` (full `deg(f)=48`, `p>=2^17`, <=1 hit/ideal/128 KiB), `2^27` owners -> `2^44 B/node`, `2^40` nodes -> `2^84 B` (`total=95.6967<100`). Chernoff: `log2(p_ovf)=-512.1151<=-50` (`6.887e-155` in `fail_terms`). Reset `20*1.05/2048=0.01025<=0.0200 Ir/hit`. Dead `.L1:`; external `0<=offset<2^17` producer.
2. **Causal `W20` CB-Pareto (`w20_wave1p_best`):** In-place `desc_w2.py:2` `LZMA1(0,0,0,32K)` (0 extra RAM, pin `aa65e3a9962e1c9928c4b57ff288ba157cfa4c9161c80c79054d13b64fc6e166`). Unfroze `CB[429]=(2,115,72,5,1,60,0,0,0,59,60,1,32)`; `CA` 936 rows (`K=1:54, R:[46,76]`), `CB` 468 rows (`K=1:0, R:[44,65]`), `c0+g0<=10<<Cs=16`, `bad_a=bad_b=0`, `mu_min=82.42`, `p0_max=0.02369`, `boot_charge=4.0`, `w_dag_one=1.6576e+24`, `phi_dag_one=0.13342`.
3. **`dl3` `x12/x13` Hoist:** `w5_dl3_*` (`22.2285`) & `w22_dl3_fast_*` hoist `_11`/`_10` (`112/112` `SB.Em`), `4,160`-lat `5acda443b62c2a1a` (`445_6625=4.26921<=4.2696`, `4.72867/7.10682`, `415/410/39=4.19565/4.18508/4.14489`).
4. **`fL` Reuse & `W22_G_CFGS_OPT`:** `fL()` reuses `F_p=NTT_{2^51}(P)[0::2]` (`0.21875` in `0.875 EiB`, `_fl_ok` over `F_998244353`). `W22_G_CFGS_OPT` (`FD=4802e02e5fe61e4d`).

## 4. Layer-1 vs Layer-2 Disclosures & Verifier
- **Layer 1 (Checked):** `S_3` algebra, `thm_a1_lb` Higham + B=8 monotone guard, `Fraction` `JB10`, `SB.Em` (26-op `seg_desc_sieve_hit8`, `168` `w9_*`, `112` `dl3`, `W27v2-o4`), `Gd()` Chernoff, `_fl_ok`, `clang -Werror` `27/27`, Flat-64 caps.
- **Layer 2 (Heuristics):** Smoothness independence (no deg-48/12 error bound), filtering/merge scaling (`174`-run H3 `U=2^25..35`), Block Wiedemann rank and SM independence, H5 descent and bootstrap-DP independence across `p>=2^17`.
- **Packaging:** Pure-stdlib 1-proc verifier (`0 os.fork()`), lossless `LZMA1(0,0,0,32K)` + `.macro`/local-label factoring (exact via `SB.ko()`, `clang -Werror` `27/27`). Outward `Decimal` rounding blocks `-1 nbit` on `exp_run_decl` and `score_numerator`. `audit_bn_cm.py::do()` checks all 17 `proof.md` rows, `claim`/`score_numerator`, and strict 7-bit ASCII. Linux x86_64 peak `VmHWM ~195 MiB` (`<256 MiB` CI cap) and wall `~19.3 s` (vs `18.4 s` for v3500-s3 on same host).

## 5. Ledger (17 Rows, ceil9), RAM, Sensitivities
- **Rows:** canon=49.868774280 cert=50.000001000 chi_setup=35.712287621 collection=72.254894135 fb=61.018961780 gen=55.795462948 gtree=59.931720687 la=61.932018945 lists=66.484882413 log_reconstruct=45.960873668 misc=61.770330763 sm=60.248586047 split=63.671603789 two_logs=67.879465921 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Per-cell:** `4.620775` (`lat_b2=3.007201`, `rep_lo=0.899833`, `cof=0.434332`, `sz=0.194760`, `lll=0.084648`).
- **RAM (log2 B):** `score=63.9932`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`, `bcoord=51.4507`, `desc_slab=44.0`, `total=95.6967<100`.
- **Sensitivities:** `cz_minus_gamma=71.238716` (`72.597167`), `plain_dickman_rho=71.087821` (`72.446272`), `no_ls64_scalar=71.130551` (`72.489002`), `no_lse_scalar=71.691485` (`73.049936`).
