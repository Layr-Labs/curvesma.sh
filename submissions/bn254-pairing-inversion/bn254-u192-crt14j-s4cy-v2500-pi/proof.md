# BN254 `bn254-pairing-inversion` (`v2500-pi`): `(6,2)` `MONIC_M1` `C_6` Special-exTNFS Proof
- Claim (`FIX-U`): `71.376959171` (`71376959171/1000000000`), `exact=71.376959169`, `exp_run=72.735410256`, `gate_K=7194244577235879602`, `p_succ>0.39` (`success=0.999998`), `-8.608 mbit` vs `v2400` (`71.385567412`).

## 1. Target, Cost & Cold Memory Model (`classical-group-work-v2`)
- **Problem**: BN254 (`u=0x44e992b44a6909f1`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `g=e(P_0,Q_0) in F_p[w]/(w^{12}-18w^6+82)`). Given uniform `z in G_T`, find `x=log_g(z) mod r` via `two_logs` (logs of `z,g`, 0 free precomp), `Q=[x]Q_0` (`output`; `(O,O)` if `z=1`), check `e(P_0,Q)=z`, output `(P_0,Q)`.
- **Metric & RAM**: `W=R/C` (`C=20,000` scalar 64b `ARMv8.7-A+ls64+lse` insns/u; `ld64b`/`st64b`=1 insn; 0 SIMD/FP/SVE/x18/ADRP/C6.2.155 overlap). Cold fills, trials, failures, gating, and verify billed in full. Node `<2^64 B` (`list=63.9189,emit=63.5493,f_node=63.3720` incl. `2.0001 EiB` W23+`5.505 TiB` W24 CRT, `boot=63.3102`, S4 `CY=62.7366<63,la=59.2785,b2=55.3055,score=54.5837`); total `2^98.0335<2^100 B` (`stor_bound.main`). ISA: `no_ls64_scalar=71.491291,no_lse_scalar=72.058711,flat_shared_arena_ref=71.464234`.

## 2. `(6,2)` `MONIC_M1` `C_6` Polynomials & 12-Fold Symmetry
- **Tower**: `K=Q[t]/(h)`, `h=t^6-2t^5+t^4+2t^3-4t+3`, `Gal(K/Q)=<sigma>~=C_6`, `sigma(t)=(9-4t-5t^2+t^3+3t^4-2t^5)/3`, `[O_K:Z[t]]=3, Delta_K=-184,832`, basis `1,t,sigma(t),(2t+t^2-2t^3+t^5)/3,(6+t-t^2-t^3+3t^4-t^5)/3,-2+2t+2t^2-t^4+t^5` (`JA()`). Mod `p`, `h` irred (`t^{p^4}==sigma(t)`), `l=-2t-t^2+t^4-t^5` (`sigma(l)=l,|N(l)|=216`), `J_g=(u+1)l+2` non-square in `F_{p^6}`, `F_{p^{12}}~=F_{p^6}[x]/(J_g x^2+1)`. Top `g=J_g x^2+1`, `f=x^8+c_6 x^6+c_4 x^4+c_2 x^2+c_0` (`c_6=8-5l,c_4=30-6l,c_2=-4+7l,c_0=-5+2l,|N(c_0)|=729`) share `x^2==-J_g^{-1} mod (p,h)`.
- **Symmetry**: `sigma` acts on `G_T` as `Frob_p^{-1}` = power by 192b `zeta_6==p^{10}==36u^3+18u^2+6u+2 mod r`. Joint-Voronoi `JA(R2=50)` picks 1 rep/12-orbit (`1/12` vol, 0 dupes); 5 `r^2`-adic Schirokauer maps give logs mod `r`.

## 3. 17-Row Ledger (`W24_OP`: `B_f=2^66, B_g=2^66.25, W=13.7, exc=0.00573, NC27=1.25e-8, C4=13.8`)
|Row|Exact/Decl log2(u)|Formula & Charged Work (R = 20,000 * 2^row)|
|---|---|---|
|`collection`|`72.613067214/.215`|V*c_cell*1.0005/C: 2^84.627079*4.835619 Ir (b2=3.1087,rep=0.9840,cof=0.4445,sz=0.2264,lll=0.0721)|
|`two_logs`|`68.375772165`|2(B_0+(W_boot/y+W_ecm+W_dag)/(1-phi))/C: z,g logs (boot_dp+936/468 W23_CA/CB on CY, phi=0.13297)|
|`lists`|`67.304456869`|(GN+DN+GQ)/C: B1/1.5 build, tile8 ld64b (1.517<=1.53), 4.92 snap, drain|
|`la`|`65.381618069`|Wiedemann (256,24), N<=2^32.8058: N^2*c_spmv (TG-CSR, u192 z6 274, 4L Mont 159)+SGE|
|`split`|`63.738693315/.316`|stor_bound.Kz on ~2^46 pairs via 4-ary W23/W24 CRT (<2^64 B/node)|
|`misc`|`61.949919721/.722`|Cold fills: 2.594e18 W23 CRT14 + 8.634e12 W24 CRT6..10, 4e14 dead-a LP, polx, roots|
|`fb`|`61.018961780`|FB primes <=2^66.25 enum & roots (w19_fb_roots_p66, Artin+Tonelli, 14.25 Ir/p)|
|`sm`|`60.263573568`|5 r^2-adic Schirokauer maps (8e6 Ir/rel, _w19_mont8_mul_asm)|
|`gen`|`60.111052936`|Wiedemann generator 4(m+n)^3*ceil(log2 d)*(FFT(18d)+640d)/C over F_r|
|`gtree`|`59.972585659`|Global FB product trees (w19_gtree_ir) on f (<2^60 B) and g (<2^62 B)|
|`wrapper`|`53.712288000`|Parse, z^r=1 check, F_{p^{12}} Phi, FIX-U coin draw & format|
|`cert`|`50.000001000`|Deterministic LLL/HNF primitivity, Dedekind order & self-check (2^50*C Ir)|
|`canon`|`49.883857974`|{+-1}*C_6 orbit canonicalization & dedup (6000 Ir/rel + 200(N_a+N_b))|
|`log_reconstruct`|`45.975861188`|SGE singleton/clique back-substitution from kernel vector (400 Ir/rel)|
|`chi_setup`|`35.712287620/.621`|r^2-adic Hensel lift of h,f_t,g_t roots & zeta_6 projector|
|`output`|`11.761902223/.224`|Windowed G_2(F_{p^2}) scalar mul Q=[x]Q_0 + affine norm (KP/C)|
|`verify`|`11.000001000`|Optimal-Ate check e(P_0,Q)=z (<=40,297,005 Ir<=2^11*C)|

- **`FIX-U`**: `E[W_run]=2^72.735410254<=2^72.735410256 u, p_run>=0.999998` (`p_stor<=2^-539,p_desc<1e-10`). If `U_coin in [0,2^64) >= K_gate=ceil(0.39*2^64/0.999998)=7194244577235879602`, return trivial (`<=1 u`); else run all 17 rows: `p_succ>0.39` (`K_gate-1` fails), `E[W]<=1+(K_gate/2^64)*2^72.735410256<=2^71.376959171 u`.

## 4. Stacked Wave-24 & Wave-23 Kernels
1. **OP `(66,66.25)` (`W24_UBOWL_6625_W137_ON,W20..W22`)**: 180-run H3 (`u_top=86>=35,1.15*M33=1.2417e-8<=1.25e-8`), 260-lat `W24_CLAT` (`4.37612<=4.3770`), 14T `DL3_FAST`, 16T `TIER_OPT`, LP `DEAD_A_JV` (-1.45% B1/1.5, `0` FN).
2. **256b Gap/MR & `CRT6..10` (`W24_COF_GAP_MR_ON,W24_CRT_PRIV_ON`)**: `_w24_cof_gap_filter_v2200_asm` (`12.60<=13`) + `_w24_mont_mr_base2_asm` (`39986.1<=40000,56268.5<=56300,0` FN/FP) cut 83.49% `Be`; `_w24_crt{6,7,9,10}` (`202.49/205.60/319.07/374.75, 5.505 TiB/node, 8.634e12 Ir` cold).
3. **`14+3` Joint-Hi10 `CRT14` (`W23_CRT14_JHI50_ON`, `-1.348 mbit`)**: `W19_Q14` (`q_i=3a_i*2^50+1,hi_i<=948<2^10`) packs 3 joint (`2^50+2^50+2^40x128 B`) + 14 `2^50` low tables (`2.0001 EiB/node,2.594e18 Ir` cold), `ld64b`/w `58->36` (`_w23_crt14_jhi50_u384_ls64_asm`: `463.05<=464,no_ls64:576.45<=577`).
4. **S4 `CY` DAG (`W23_S4_CY_DAG_ON`+`W23_CA/CB`, `-6.914 mbit`)**: S4 `L>=2` on `CY` (`s4_cy_gbatch`, floor `max(c_leaf,225k^2)>=22e3`, `<2^63 B`, peak `62.7366,73,680` calls) + 936/468 `W23_CA/CB` (`68.511469->68.375772`).
5. **`u192` LA Tail & 4L Mont (`W23_LA_U192_ON`, `-0.361 mbit`)**: `_w23_la_row_tail_u192_batch_asm` (`M_2=B_4-B_5`, 4L mod `2^256`, `4x3` 192b `zeta_6`, Q381 Barrett, `273.05<=274`) + `_w23_mont4_r254_batch_asm` (`158.55<=159`).

## 5. Heuristics (`H1`-`H5`, `H_EB1`), Limitations & Sensitivities
- **`H1` (Smoothness)**: `rho(u)-gamma*rho(u-1)/ln N`+`F3` (2M pool, 1k HNF, 4,096 lat, `u in {-3,+5}`); `plain_dickman_rho=71.230032,fb_corr_2x=71.378077,conservative_srt_030_cap=71.383512`.
- **`H2` (12D LLL/Dead-a)**: 260-lat `W24_CLAT` & LP (`6,240` orbits, `10k` pairs, `0` FN); `conservative_lat_b2_plus10=72.609213`.
- **`H3` (SGE)**: `N_mat/U<=1.25e-8` at `2^46` (180-run `25..33` ladder, 13-oct extrap); `de_bruijn_tighter_cap=71.373791`.
- **`H4` (Wiedemann)**: `(256,24)`+5 SM cols over `F_r`; unplanted `hx` (`0` errs).
- **`H5` (DAG) & `H_EB1` (ECM)**: 1,026-node DAG (`R<=80,phi=0.13297`) & 96-bin 3-gate DP (`fd_bounds.Nb,CL<=0.001`; 224 PGF, 3 K=1, 4,096 lat `boot_dp.b85`, `u in {-3,+5}`); 2x surv/charge `<+8 mbit`.
- **Ablations**: `shipped=71.376959169,S4_CY_DAG_off=71.383873179,CRT14_JHI50_off=71.378306787,LA_U192_off=71.377320102,S4_DAG_off=71.377160393,ALL_W23_OFF=71.385567410,ALL_W24_OFF=71.407590668,ALL_W22_OFF=71.419015256`.

## 6. Codebase & Verification (`0 B` Advice)
15 stdlib `.py`, 7 `.s` (`KERNELS.md`), `declared.json`, `.b85` (`c6_data,c6_witnesses,boot_dp`); `python3 -I -B audit_bn_cm.py`.
