# BN254 `bn254-pairing-inversion` v3500-r11 Proof

## 1. Problem, Architecture, and Claim
- **Curve/Task:** BN254 over F_p, u=4965661367192848881, p=36u^4+36u^3+24u^2+6u+1, r=36u^4+36u^3+18u^2+6u+1, k=12. Given target z in G_T, output (P_0, [k]Q_0) with e(P_0,[k]Q_0)=z (verify<=2^11.000001 u).
- **exTNFS:** (6,2) tower, h(t)=t^6-2t^5+t^4+2t^3-4t+3 (disc=-184832, w_K=2, Gal=S_3=D_3, NOT C_6; order-3 j plus negation folding). Polynomials f,g live in `model_bn254_v6.py` and `v20_lat_b2.py`.
- **Cost Model:** Pure scalar ARMv8.7-A+ls64+lse, C=20000/u, 0 SIMD/FP/x18/ADRP/libc (`clang -Werror -mgeneral-regs-only -ffixed-x18` 27/27 across armv8.7-a+ls64+lse, armv8.2-a+lse, armv8-a). Flat-64 <2^64 B/node, <2^100 B global, advice=0, 0 `os.fork()`.
- **FIX-U Claim:** `70.997799234` log2 u (`70997799234/1e9`, `exact=70.997799233480`, `exp_run=72.356250319`, `gate_K=7194244577235879602`, `p_gate=0.39000078`, `p_run>=0.999998`). Preprocessing is `72.356250319` log2 u and is included inside the 17-row total. Delta: -27.018 mbit vs v3500-s3, -12.541 mbit vs v3350-r10.
- **Gate Rounding:** Uniform 64-bit early-abort gate `gate_K/2^64` before full work; outward Decimal rounding enforces `log2(1+gate_K/2^64*2^exp_run_decl)<=70.997799234` and `log2(sum(2^ceil9_row))<=72.356250319`.

## 2. Smoothness and Audited W29 Base (6/6 Pass)
- **W29-TA1-12K (L1):** `fd_bounds.thm_a1_lb` float64 `sumprod` lower bound (P0=10.8M, M=12000, nb=8, um=(6.05,7.25), Higham `gd=max(1e-11,(i+16)*2^-51)`, Buthe 2018 Thm 2 + Dusart 2018 Thm 4.2, 0 mono err u>=1; `log2_V=84.336455`, `Ra=309.20`, `aI=84.24<=log2_V-0.05`).
- **W29-JB96:** Exact `Fraction` downward grid `floor(v*96)/96` (`gs=96`, `ex_f=8.0336>=8.0237`, `ex_g=5.4107>=5.4006`, `sum_p=1`), 0 OOB.
- **W29-PKT7D:** Exact 5D Z-linear `(a_0,a_2..a_5)` coalescing `8*(W/487)=2^46.18 B` inside `emit=63.5493` (0 extra RAM), `168` `w9_*` stubs + E2E `w22_dl3_fast_8k`, `K=3` warm LLL in `DR()` (`+11*KZ` on `[44.5,58.2]`, `+0.55*KZ` on `[58.2,66.25]`, `224327<=0.55*KZ`).
- **W29-SLAB16:** `16` 8D-o4 + `6` `w9_*` `[40.5,44.5]` slab (`W27_RA_SLAB=310>Ra=309.20`, `score_node=63.9932`, `1,040`-lat `dab33779b33cf504`, `pct_8d=92.9%`, `u3=2.98584<=2.9862`, `3.42301/5.03035`). *Inherited disclosure:* `v20_lat_b2.py::Fj` projects `a_0//W_s` in 1D vs 2D nodes in `stor_bound.py::Gk()` (inherited W27-SLAB8D convention, preserved verbatim).
- **W29-BOOT-TAU & W29-SLACK87:** `tau1=1295.5` across `4,096` `boot_dp` lattices; `slack=87.0`, `exc=0.00570>exc_crit=0.005688` (`AR=128, W=18.5, stalls=False`).

## 3. Orthogonal Wave 1O/1P/2A-R2 Stack
1. **Option 1b `K_DH_17_NOTBNZ` (`kernels_v32.s`):** Fused 3-op `seg_desc_sieve_hit8` (26 expanded ops, `DW._aj=4.6925`). `stor_bound.Gd()` bills `slab_B=131072` (128 KiB/owner, 16384x8B), `flush_mu<=2048`, `r_max=48` (full `deg(f)=48` correlation, `p>=2^17`, <=1 hit/ideal/128 KiB block), `2^27` owners -> `2^44 B/node`, `2^40` node cap -> `2^84 B` (`total=95.6967<100`). Chernoff: `log2(p_ovf)=-512.1151<=-50` (`p_ovf=6.887e-155` in `fail_terms`). Reset `20*1.05/2048=0.01025<=0.0200 Ir/hit`. Dead `.L1:` retained; `0<=offset<2^17` producer lives outside `.s`.
2. **Causal `W20` CB-Pareto (`w20_wave1p_best`):** In-place `desc_w2.py:2` `LZMA1(0,0,0,32K)` (0 extra RAM, pin `aa65e3a9962e1c9928c4b57ff288ba157cfa4c9161c80c79054d13b64fc6e166`). Pure leaf `CB` water-fill unfroze `CB[429]=(2,115,72,5,1,60,0,0,0,59,60,1,32)`; `CA` 936 rows (`K=1:54`, `R:[46,76]`), `CB` 468 rows (`K=1:0`, `R:[44,65]`), `c0 in [0..9]`, `g0 in [0,1]`, `c0+g0<=10<<Cs=16`, `bad_a=bad_b=0`, `mu_min=82.42`, `p0_max=0.02369`, `boot_charge=4.0`, `w_dag_one=1.6576e+24`, `phi_dag_one=0.13342`.
3. **`dl3` `x12/x13` Hoist:** `w5_dl3_*` (`22.2285`) and `w22_dl3_fast_*` hoist `_11`/`_10` masks (`112/112` `SB.Em`), `4,160`-lat witness `5acda443b62c2a1a` (`445_6625=4.26921<=4.2696`, `4.72867/7.10682`, `415/410/39=4.19565/4.18508/4.14489`).
4. **`fL` Reuse & `W22_G_CFGS_OPT`:** `fL()` reuses `F_p=NTT_{2^51}(P)[0::2]` (`0.21875` inside `0.875 EiB`, `_fl_ok` over `F_998244353`). `W22_G_CFGS_OPT` (`FD=4802e02e5fe61e4d`).

## 4. Layer-1 vs Layer-2 Disclosures & Verifier
- **Layer 1 (Unconditional/Checked):** `S_3` algebra, `thm_a1_lb` Higham guard, `Fraction` `JB96`, `SB.Em` (26-op `seg_desc_sieve_hit8`, `168` `w9_*`, `112` `dl3`, `W27v2-o4`), `Gd()` Chernoff, `_fl_ok`, `clang -Werror` `27/27`, Flat-64 RAM caps.
- **Layer 2 (Heuristics):** Smoothness independence (no deg-48/12 error bound), filtering/merge scaling (`174`-run H3 `U=2^25..35`), Block Wiedemann rank and SM independence, H5 descent and bootstrap-DP independence across `p>=2^17`.
- **Packaging:** Pure-stdlib 1-proc verifier (`0 os.fork()`), lossless `LZMA1(0,0,0,32K)` + `.macro`/local-label factoring (`c6_witnesses.b85`, `desc_w2.py`, 9 `.s` exact via `SB.ko()` and `clang -Werror` `27/27`). `W22_G_CFGS_OPT` bin-9/11/13 Pareto tweaks are exact and self-verified. Exact outward `Decimal` rounding guarantees neither `exp_run_decl` nor `score_numerator` can be underbid by `-1 nbit`. `audit_bn_cm.py::do()` machine-verifies all 17 synced ledger rows in `proof.md`, exact `claim`/`score_numerator`, and strict 7-bit ASCII across all `.py/.md/.s/.json` files. Linux x86_64 single-proc peak `VmHWM ~189 MiB` (`<256 MiB` CI cap) and wall `~19.4 s` (vs `18.4 s` for v3500-s3 on the same host).

## 5. Ledger (17 Rows, ceil9), RAM, Sensitivities
- **Rows:** canon=49.868774975 cert=50.000001000 chi_setup=35.712287621 collection=72.256785959 fb=61.018961780 gen=55.795462948 gtree=59.931720687 la=61.932018945 lists=66.485709124 log_reconstruct=45.960873668 misc=61.771902958 sm=60.248586048 split=63.671603789 two_logs=67.879465516 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Per-cell:** `4.620483` (`lat_b2=3.007201`, `rep_lo=0.899807`, `cof=0.434180`, `sz=0.194760`, `lll=0.084535`).
- **RAM (log2 B):** `score=63.9932`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`, `bcoord=51.4507`, `desc_slab=44.0`, `total=95.6967<100`.
- **Sensitivities:** `cz_minus_gamma=71.240913` (`72.599364`), `plain_dickman_rho=71.089998` (`72.448449`), `no_ls64_scalar=71.132341` (`72.490792`), `no_lse_scalar=71.693340` (`73.051791`).
