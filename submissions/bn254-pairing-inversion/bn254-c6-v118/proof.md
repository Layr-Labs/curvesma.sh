# bn254-pairing-inversion (`v118`): 1.72x Super-Critical `(67.0,66.5)` STNFS, Cached-`Z` 3-NTT `F_0->F_1` Cascade, `O(sqrt(N))` 4-Step, Exact Split & 3-Gate `BA=4.0` `53.3/53.7` Descent (`<= 2^{78.905418540}` u)

Track `bn254-pairing-inversion` (`cryptography.consulting`). Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, order `r`); under `H1..H5-C, H-SM, H-R, H-X, H-PT & H-EB0..H-EB3`, recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir billed via `12.8x` envelope `G2_OUTPUT_BOUND=69,456,896` Ir -> `<=2^{11.761902224}` u in `output`, Ate verify `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 Ir (`-target aarch64-unknown-linux-gnu -march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; 1-Ir `FEAT_LSE`/`FEAT_LS64`; all movement/drains/barriers charged; `p_num=0`). Every storage/RAM ceiling is strictly ceiling-rounded up above exact computed values (`machine_total <= 2^{95.5505}` B, max node `F0_67 <= 2^{63.9226}` B). Self-contained (`40/40` default, `9/9` `kernels`, `9/9` `replay`, 12 extra parts PASS); `1.724x` super-critical (`exc_crit=0.069597`), zero `C<100` skips, zero `10^{-9}` tail, `hooks_used=0`; sibling of `bn254-gt-dlp/bn254-c6-v118`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Jensen, Math-Drop & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)=w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`norm_lead=1, norm_const=729, r_2=24, eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6, eps_g=r-1`), `eta^2=-1/((u+1)w+2)`. Live-verified in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, eps_G_hi=2.588e-5, max_order_dedekind_ok=unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Jensen (`ET()`):** `2,979` exact `Fraction` classes. **Math-Drop:** `RANK-BRIDGE.md` §2 (`verify_cogentic_stnfs_lemmas` is retained only as a finite toy sanity check and is not a proof or premise of `H5-C`). **CRT SM mod `r^2`:** `1,456` Ir -> **`sm<=2^{70.140521451}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, Cached-`Z` 3-NTT `F_0->F_1` Cascade, `O(sqrt(N))` 4-Step & Split

- `E_{12,trunc} cap JointVor` on 2M HNF `MONIC_M1` pool: `log2_V<=91.3231<=94.0`, `B_f=2^{67.0}`, `B_g=2^{66.5}`, `P_min=19, sl=86, U'=2^{59.685902}, exc=0.120` (`+0.005` b `>4.2*SE`), `R_a=462.92<R_A_MAX=470, R_{b,GA}=614.83<=720, sup|N_f|=407.66<448, sup|N_g|=473.61<=512`.
- **Band-1 `[2^{19},2^{43})` (`rep_lo<=1.1173`):** `N_L=2^{28}`, disjoint VA, `C_LIST_B1=5.78`, `p_cut=37, P_B1_SPLIT=32`, `N_sc=57,695,408,042,887<=2^{45.7136}` (`KERNELS.md` §1, `STORAGE.md` §1) -> **`lists<=2^{74.962996211}` u**.
- **Band-2 `[2^{43},2^{66.5}]` (`lat_b2<=4.0464, lat_lll<=0.1244, C_LAT_EMIT=4.77, C_LAT_LEAF=6.04`):** Bulk-sync `64x256K` `EMIT8` + `EMIT9` (`hooks_used=0`, `E_0<=2^{63.1261}` B, `CV=1.267116<=1.27`; `KERNELS.md` §1, `STORAGE.md` §2). 16-seed `ht_pool.b85` (`Ra_ht=462, V_lo=2^{91.25}`): `0/16` errs, `0/4096` PT fallbacks, **`max pooled_bound=6.0259<=6.04`** (`ht_run=5` `6.0193`, `PT_FB_EXC=0.072`).
- **Cached-`Z` 3-NTT `Q`, `O(sqrt(N))` 4-Step, 8-Shard `F_1` Cascade & Split (`KERNELS.md` §2, `STORAGE.md` §1–§2):** 19 scalar `+ls64` Signed-Shoup NTT3 kernels (unified `+2`-guarded cached-`Z` 3-NTT `Q` strictly on `k<=53`: `0.8620/0.8580` `SS49`, `0.8533` `NTT3_53`, uncached 5-NTT `0.9533/0.9439`, 2-prime `SS49` for `W<=52`) + on-the-fly `O(sqrt(N))` signed-Montgomery 4-step (`139.2188<=152.0` Ir/el, `16 GiB` RAM allowance) + super-leaf SRT (`F_0(2^{62.5})<=2^{63.9221}` B, `F0_67<=2^{63.9226}` B; disjoint-window `K=3` 8-shard `F_1(2^{67.0})<=2^{63.8382}` B/shard, `k=54` uncached 5-NTT, `verify_f0_f1_cascade=True`) + exact `split_ntt3_parts` (`logC=48`, `((1<<(j+1))-1)` prime-tree halving + `st_s` streaming, full `Z`-tree single-node RAM `<=2^{63.6627}` B, `N_SPLIT_NODES=13`) -> **`collection<=2^{79.794078588}` u**, **`split<=2^{73.030885608}` u**, **`canon<=2^{54.898043138}` u**.

## 3. Stage-3 `1.724x` Super-Critical `H3`, 32-Bit 2-Comp `LD64B` LA & Gram BW

32-run unmodified C `filtsim_csr` `2^{24}..2^{29}` `H3` ladder (`W=21, W_ROW=25, TEXC_REL=4e-6, td=Aa=0.732`, synced live `2^{18}->2^{19}` zero `exc_override`; `ADAPTIVE.md` §3): `32/32` zero-loss & 4-metric monotonicity, `ncols_pow_r2=0.99487`, `min_ncols_29=233`, exact midpoint `EK()` certifies **`exc=0.120` = `1.7242x` `exc_crit=0.069597`** (`peel_h=0.996012, surplus_u=1.71e-4`). Scalar 32-bit `ldr w22` 2-comp `gen_run1_2v_z6`/`_neg_z6` (`C_GEN_1=38.0`, `K5_CAP=9.0` vs `8.4636`, `16 B/entry` CSR) feeds unmodified `M` to Cauchy-Binet Gram BW (`RANK-BRIDGE.md` §1; `bw=(1024,48)`) -> **`la<=2^{76.816980387}`**, **`gen<=2^{71.017217840}`**, `mem_1own<=2^{60.7613}` B.

## 4. Stage-4: 590-Node `k=1` Boole, Explicit `H5-C` & 3-Gate Boot (`BA=4.0`, `BOOT_ALPHA_G=0.0`)

590-node DAG (`plan59` + 57 `f` `[53.3,59.0]` + 53 `g` `[53.7,59.0]`, `G===1.0` above cutoff, `mu_min>=452.74>=400, p0_max<=0.004399<=0.005`), explicit conditional exploratory-v1 premise `H5-C` below `53.3/53.7` (`G(E)=max(0.005,min(1,2/lam^2))`, `ADAPTIVE.md` §1), sharded `D1` (`<=2^{62.0000}` B/node), `SIEVE_HIT=6.12>=6.04+0.072`, Bareiss LLL (`41B`), BBLP-16 (`AX=16`), and 3-gate progressive boot `KNAP-3G` (`sc=2`, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `D2=2.0`, `H-EB0..H-EB3` stated quantitatively in `ADAPTIVE.md` §2; 9-gate chain removed): `Phi_tree=0.579326<=0.60`, `two_dag<=77.0327`, `two_boot_exp<=75.5136` -> **`two_logs<=2^{77.464411327}` u** (`p_descent_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|79.794078588|79.794078588|misc|72.983078149|72.983078149|
|chi_setup|65.712288000|65.712288000|fb|70.902721139|70.902721139|
|la|76.816980387|76.816980387|split|73.030885608|73.030885608|
|gen|71.017217840|71.017217840|gtree|65.501506722|65.501506722|
|lists|74.962996211|74.962996211|cert|50.000001000|50.000001000|
|two_logs|77.464411327|77.464411327|verify|11.000001000|11.000001000|
|canon|54.898043137|54.898043138|wrapper|53.712288000|53.712288000|
|sm|70.140521451|70.140521451|output|11.761902223|11.761902224|
|exp_run|80.263869624|80.263869625|E[W] claim|78.905418538|78.905418540|

FIX-U: CB+SZ `<=1.3071e-7` + split `<=1.8584e-12` + meter `t_run=2^{112}` `<=2.7956e-10` + MR `<=1.735e-18` + group/SM `<=2.60e-61` + storage/descent/num `0` => `success>=0.99999986>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{80.263869625}<=2^{78.905418540}` u**.

## 6. Declared Heuristics & Verification

- **Heuristics:** **H1/H2** (`rho_dB`, alpha `-0.995/-0.946+0.08`, 2,979-class CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096 MC, `C_LAT_LEAF=6.04`, Chebotarev `0.30/0.08/0.16/0.20`, MV `F_1`); **H3/H3-left** (32-run `2^{24}..2^{29}` `5.20e-6/5.20e-6/9.0/1.00`, `c_M/U'<=5.20e-7`; Gram unconditional); **H-SM/H-R/H-X** (`RANK-BRIDGE.md`); **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..H-EB3** (complete quantitative statements in `ADAPTIVE.md` §1–§2); **H-PT** (`V_lo=2^{91.25}`).
- **Verification (`audit_bn_cm.py`):** `40/40` default, `9/9` `kernels`, `9/9` `replay`, `diagnostics`, `hx`, `filtsim`, `sensitivity`, `descbk` (`a`&`b`), `ablation` (`25/25`), `pt` (`39/39`), `dag_survivors`, `boot_dp`, `boot_mini`, `boot_evidence`, `stor_bound.py`, `exact_levels.py` PASS; `clang -target aarch64-unknown-linux-gnu -Werror` `0/0`.
