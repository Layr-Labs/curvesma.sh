# bn254-gt-dlp (`v104-gt-hyb`): `7faeac3e` Stage 4 (9-Gate Boot `KNAP-9G`, 46-Bin `0.1`-Bit Bottoms, `plan59`) on the `v101` `+ls64`/`bfxil` Collection Kernels (`C_LAT_LEAF=5.933`, `C_LIST_B1=5.78`) (`<= 2^{75.594161117}` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` in `G_T subset F_p[W]/(W^{12}-18W^6+82)`: `<=508` `F_{p^{12}}` products (`m_{12}=75*MONT5+6875=28,325` Ir, `MONT5=286`) plus `5,000` Ir equality/JSON, `<=14,394,100` Ir in all (`719.705` u `<2^{11.000001}` u, row `verify`, check `gt_verify_bound_ok`; `wrapper<=2^{53.712288}` u); no pairing preimage is computed or charged (§9). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`audit_bn_cm.py`: default `28/28` and 15 other parts). Part `default` replaces the Stage-4 descent by its stored interface (`declared.json`): the `two_logs` cell of §5 is that stored value; part `default` checks that the descent's live inputs equal the stored ones (`interface_inputs_match_ok`), part `descent` runs the descent live and compares its outputs with the declared rows, and part `sensitivity` runs the unsplit ledger live.

What this is. Two live submissions improved different halves of the same attack: `7faeac3e` (this track) improved Stage 4; `0bf3245c` (track `bn254-pairing-inversion`; lineage `3fdcf690` -> `d48f3f51` -> `0bf3245c`) improved the collection kernels and replaced the boot by a conservative 3-gate one (no `H-EB2`, no boot alpha credit, `BA=4.0`; rows in §7). This package joins the collection side of `0bf3245c` with Stage 4 of `7faeac3e`, including its boot (`H-EB2`, `ALPHA=-0.995/-0.946`, `BA=2.0`), and changes one accounting function (`AB`, §7): no premise is new to the two parents. The Stage-4 premises (§6) are `7faeac3e`'s, in the words of `ADAPTIVE.md` §1 (a few phrases and some printed numbers edited, see its Provenance); the collection side (`H1`-`H3`, `H-PT`, the `exc=0.0387` ladder) is `0bf3245c`'s (§§1-3, 6, 8); `H-SM`/`H-R`/`H-X` are as in `7faeac3e` (`RANK-BRIDGE.md`); the parents' unplanted `F_1187` Block-Wiedemann miniature `hx_z6.py` (byte-identical to `7faeac3e`'s) runs in part `default` (`unplanted_5sm_bw`: `rank(C_d)=rank(O_e)=59`, 5 retained columns with independent Schirokauer-coordinate leading vectors, recovered `F_1187` DLP) and, with its Schur-operator check, in part `hx`; it is the only `H-X` instance run here: a miniature (`c=59`, `m=10`, `n=8`), not a production-size test. Dropped from the parents' evidence for the 1 MiB cap: `verify_v43_descent` (`u=13` tower), the `c6_pgf` campaign, `ablation`, the `F_{13^12}` relation-filter miniature and the planted Gram toy (the Gram-setup budget check stays). The four descent constants that come from kernels (`SIEVE_HIT`, `SCAN`, `ZERO`, `PAIR_SETUP`) are the values this tree's kernel checks prove (`part=descbk`, §7). Credited: `711e0844`, `7c209bb0`, `7faeac3e`; `3fdcf690`, `d48f3f51`, `0bf3245c`. No prior verdict or score is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`, `eta^2=-1/((u+1)w+2)`).
- `{2,3,7,19}` Passive Jensen (`ET()`): `2,979` exact classes (`trunc_f_bits=8.00153<=8.03358`, `trunc_g_bits=5.37781<=5.41069`, `ET() ok=True`). CRT Schirokauer map (`verify_crt_sm_r2`): 24 quadratics + 12 linears mod `r^2` (`iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,685` Ir) -> `sm<=2^{65.512745118}` u.

## 2. Stage-1 & Stage-2: C47 Sieve, `448 KiB` `EMIT8`, `(CW=26,PB=28,CW3=24,EB=26)` PT Emitter (`KERNELS.md`, `STORAGE.md`)

- `E_{12,trunc} cap JointVor` on the 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.291537<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`, `sup|N_f|<=395.53<448`, `sup|N_g|<=470.58<512`).
- Two-tier C47 sieve (`N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41, P_top=63.5`, `DELTA=1.50%`):
  1. Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305<=1.15`, `occ_sb=hi_ap=0`): disjoint VA, `256x b1_apply`, 2-row `ld64b`/`st64b` `b1c_row` (`21.13<=21.15=C_B1C_ROW`), `16x b1_row_sec` (`4.125<=4.13`), `lists_node_max<=2^{59.6824}` B, -> `C_LIST_B1=5.78` (`KERNELS.md` §1) -> `lists<=2^{71.626598781}` u.
  2. All-64-Shell `448 KiB` `EMIT8` + `EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9743<=4.25`, `lat_lll<=0.1430<=0.85`, `C_LAT_EMIT=4.673`, `C_LAT_LEAF=5.933`): `57,335` slots/owner, `E_0<=2^{63.9505}` B, shell-free flush (§8), 7-stage Sylvester Bareiss LLL `C_LAT_LLL=2^{27.88}` (`246,327,843`), exact ellipsoid DP `C_LAT_EXC=2^{27.23}`, `+ls64`/`bfxil` PT emitter (`PRICE_ROW=5`, `PRICE_CAND=23`, `PRICE_HAND=32`), 2-phase distributed owner drain (`hooks_used=0`, `12,777` hits, `EMIT9` `1.2715<=1.272` Ir/hit), `PT_BUILD_IR=2^{27.19}`, 4,096-orbit `ht_pool.b85` (`0` replay errors, pooled bound `5.9105`, per-run pooled means `<=5.923`, `0/4,096` fallbacks at `1.50%`) -> `C_LAT_LEAF=5.933`.
- Scan, Stage-B (`F0_67_ON` + alternating negated-twiddle signed-Shoup `NTT3`/`NTT2`, `28.27` Ir/`N log2 N`, `+ls64` signed-Montgomery pointwise `6.0` Ir/el, lazy-clamp Garner CRT) & `canon`: `C_SCAN_ZERO=0.375` (`scan_zero<=0.2234`), `g`-SRT `L_g=8` (`35,087<=35,100`), `f`-SRT `L_f=51` -> `cof<=0.6016`, total `<=5.9727` Ir/cell -> `collection<=2^{76.582197457}` u; `canon<=2^{50.071732417}` u.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6`, 50/50 zero-loss, `min_ncols_all=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> `gen<=2^{64.774749589}`, `la<=2^{70.139794078}`, `mem_1own<=2^{59.3440}` B, `split<=2^{69.656821255}`. Live filtering replays (`replay`, `filtsim`) run the earlier `(64,64)` setup as monotonicity checks only; the `(63.5,63.5)` caps rest on the stored ladder.

## 4. Stage-4 Descent (`ADAPTIVE.md`): 46-Bin `0.1`-Bit Bottoms, 9-Gate Boot `KNAP-9G`, `plan59`

248-row 1-bit 2-zone Lagrangian DP `plan59` (`lam=(3.0e26,4.0e26)`, `cells[2..117]`) + 92 exact `0.1`-bit bottom leaf nodes (`[54.4,59.0]->54.4`, `R in [58..67]`, `0.00` partition error, `340` nodes, `p0_floor=0.001`, `mu_min>=500.78>=500`, `p0_max<=0.003978<=0.005`), `_desc_bound_q2_line8`, `desc_sieve_hit8` (`SIEVE_HIT=5.99`), `desc_scan8_u8` (`43/256`), `desc_zero16` (`34/1024`), schedule-matched Bareiss LLL with `3by2` kernels (`FIX_LLL=41B>=40.69B`, `PAIR_SETUP=8.921M>=8,920,804`), 9-gate progressive 1-rung T2 ECM boot (`boot=[174,87,13,1]`, `ea=[2,1340]`, the 8 gates of `ADAPTIVE.md` §1, `df_sg` + exact `KNAP-9G`, `536` live ECM targets / `550,764` intervals, stored `boot_mini` census of `14,784` lattices (part `boot_mini` replays `n<=40` per run, `0` mismatches), `G_HI_ONE_ON=True`) -> `two_logs<=2^{74.484668553}` u (`two_dag<=74.116101`, `two_boot_exp<=72.335541`, `Phi_tree<=0.4854994`, `E[runs/log]<=1.943633`, `boot_prob>=4.8470e-15`, `p_descent_fail=0.0`). Its inputs from the collection side (`log2_rels=51.799688`, `peel_h`, `nf_main`, `ng_main`) are the live outputs of §§2-3.

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`) & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.582197457|76.582197457|misc|68.613378552|68.613378553|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.656821255|69.656821255|
|gen|64.774749588|64.774749589|gtree|61.212448703|61.212448703|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.484668553|74.484668553|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|76.952612201|76.952612202|E[W] claim|75.594161115|75.594161117|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.793e-13` + meter `t_run=2^{112}` `<=2.817e-11` + MR `<=1.735e-18` + group/SM `<=3.665e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602` (a run is opened iff an independent uniform 64-bit coin is `<K`; `K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{76.952612202}<=2^{75.594161117}` units.

## 6. Declared Exploratory Heuristics (all inherited, none new)

- H1/H2: `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sector bounds, 12D Lattice B2 HT, Chebotarev caps `0.30/0.08/0.16/0.20`. H3: the zero-skip ladder of §3, caps `3.5e-6/3.5e-6/11.20/1.00`, `c_M/U'<=5.0e-7`. H-SM/H-R/H-X: `RANK-BRIDGE.md` §1.
- H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G: `ADAPTIVE.md` §§1-2 (`p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]`, `SEPARATION>=0.60`, 9-gate boot at `BA=2.0, D2=2.0`). H-PT: `KERNELS.md` §1 (`PT_ROWS<=1.014`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.011`, `PT_FB_EXC=0.050`); the kernel changes over `7faeac3e` are instruction-level and live-emulated (`KERNELS.md`).

## 7. Reconciliation with the Parents, Sensitivity (`part=descbk`, `part=sensitivity`)

|Row|`7faeac3e`|`0bf3245c`|this|
|---|---:|---:|---:|
|collection|76.723369044|76.574182063|76.582197457|
|lists|71.794674985|71.626598781|71.626598781|
|gen|64.896015170|64.774749589|64.774749589|
|split|69.582142929|69.503401010|69.656821255|
|two_logs|74.586544095|74.945085137|74.484668553|
|exp_run|77.084333200|77.040784126|76.952612202|
|claim|75.725882115|75.682333041|75.594161117|

`AB` also differs from `0bf3245c`'s: it charges transforms of size `2^k`, `k>=54`, the linear term `150*N` (plus the unchanged `512*N` transfer term above `2^{26}` elements; `lin_rate` `133`/`136`, `KERNELS.md` §2) and uses the signed radix-3/5 options only for `P<=51`, whereas `0bf3245c`'s `AB` charged `91*N` and allowed the unsigned radix-3 option up to `P<=54`. The rows with a transform of size `2^54` or more move (`collection`, `split`, `gtree`, `misc`, and `two_logs` through the descent's Step B and FFT costs); `lists` and `gen` do not.

`two_logs` against `7faeac3e` (74.586544095): with `7faeac3e`'s four descent constants (`SIEVE_HIT 6.39`, `SCAN 13/64`, `ZERO 10/256`, `PAIR_SETUP 11.8M`) this tree's live descent gives `74.576804625` (`part=descbk`, `which=c`); the remaining `0.009739` against the declared row comes from the descent code and cost functions taken from `0bf3245c` (its Bareiss prices, `AB`/`AD`, Step B) and from this tree's collection outputs (`log2_rels`, `peel_h`, `nf_main`, `ng_main`); no finer attribution is claimed; with the proved constants `74.484668553`.
- Sensitivity: `plain_dickman_rho` `75.458499`, `lat_b2+10` `76.489724`; `dag_survivors` `x2` `75.626303`.

## 8. PT & Deterministic Shell-Free `448 KiB` `EMIT8` Flush Accounting

Enumeration: `T=round(1764*389.00^2*196608)` (`R_a=388.56<=389.00`), C1-C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.23}`) guarantee zero missed points (`KERNELS.md` §5). Flush: for any orbit `O` and trigger `G in {64,120,248,504,1016,2040,4088,8184,16376}` over 64 shells (`57,335` slots/owner), `C_flush(O)<=J_fix(O,G)+(26.0/G)*N_emit(O)` (`4.0` Ir/owner `e8_owner_drain`, `25.25<=26.0` Ir/flush worst case), `D(O):=p*J_fix/V_lo+26.0/G` (`V_lo=2^{88.20}<V_reg`, `D(O)>1.02` -> `EMIT9`) cancels `1/p` identically (`e8_denom_le_current_pop_ok=True`).

## 9. GT Input/Output Bridge (`wrapper`, `verify`)

`z` arrives, and the profile fixes `g`, in `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds a root `w_0` (`<2^{40}` Ir) giving the `F_p`-linear basis map applied once to `z,g` (`<2^{20}` Ir) in `wrapper`. Each descent randomizes its target by fresh `e` (`z*g^e` takes `<=14,394,100` Ir, inside the `FIX_LLL` slack `41e9-40,692,920,651` Ir) and returns the virtual log `l` up to a nonzero scalar (`H-SM`, `H-R`, `H-X`), giving `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects a wrong `x`.
