# BN254 `bn254-pairing-inversion` v3350-r10 Proof

## 1. Curve, Tower, Cost Model & FIX-U

- **Curve (BN254):** `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`,
  seed `u = 4965661367192848881` (`0x44e992b44a6909f1`), `k = 12`, `log2(p^12) = 3048`.
- **Target & Verification:** Target task (`bn254-pairing-inversion`): given `z in G_T` of prime
  order `r`, output `(P_0, [k]Q_0)` with `e(P_0, [k]Q_0) = e(P_0, Q_0)^k = z` for fixed
  `P_0 in G_1`, `Q_0 in G_2`, `g_T = e(P_0, Q_0)`. Check fits in `verify <= 2^11.000001 u`.
- **Special-exTNFS Setup (`(6,2) MONIC_M1`):**
  `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`, Dedekind maximal order, `w_K = 2`,
  `Gal = S_3` (`D_3`), NOT `C_6`; folding uses only order-3 `j` and negation). `f` deg 48
  (`sup_nf < 448` b), `g` deg 12 (`sup_ng <= 512` b).
- **Machine & Cost Model:** Scalar ARMv8.7-A + `FEAT_LS64` + `FEAT_LSE`, `C = 20000` insns/`u`,
  `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc. Flat-64 RAM (`< 2^64 B/node`, total `< 2^100 B`).
  `nonuniform_advice_log2_bytes = 0`.
- **FIX-U Claim:** `71.010340221 u` (`"71010340221"/"1000000000"`, outward `ceil9`,
  `exp_run = 72.368791306`). Gate `gate_K = 7194244577235879602` (`p_gate = 0.39000078`,
  `p_run >= 0.999998`, `p_succ > 0.39`), `E[W] = log2(1 + p_gate * 2^exp_run) <= 71.010340221 u`.
- **Preprocessing is 72.368791306 log2 u (all one-target setup included).**
- **Deltas:** `-6.033 mbit` vs `r9`, `-16.257` vs `r8` (`71.026596980`), `-24.618` vs `r5`.
- **Sensitivities:** `cz_minus_gamma = 71.254613`, `plain_dickman_rho = 71.103755`,
  `no_ls64_scalar = 71.136839`, `no_lse_scalar = 71.718153` (`exp_run`: `72.613064`, `72.462206`,
  `72.495290`, `73.076604`).
- **Leave-One-Out Ablations (all `rc=0`):**
  `W27_SLAB8D_off = 71.043975841` (`+33.636 mb`), `W27_S4_CY_GBATCH_off = 71.020352692` (`+10.012`),
  `W28_B2_off = 71.019463364` (`+9.123`), `W27_POOL4G_off = 71.012023171` (`+1.683`),
  `W26_CRT_off = 71.011912542` (`+1.572`), `W27_L1_256_off = 71.011756950` (`+1.417`),
  `W27_SZ_UNROLL_off = 71.010677095` (`+0.337`), `W27_DEADA_2M_off = 71.010380021` (`+0.040`),
  `ALL_W27_OFF = 71.058662938` (`+48.323 mb`).

## 2. Smoothness (Layer 1 Unconditional `M=12000` + Layer 2 NFS Heuristic)

- **Layer 1 (UNCONDITIONAL, `fd_bounds.py::thm_a1_lb()`):** Certified float64 `math.sumprod`
  lower-bound prover (`P0 = 10.54M`, `M = 12000`, `nb = 8`, `um = (6.0, 7.2)` for `66.0`/`66.25`,
  observed max queried `u = 5.999833 / 7.199667 (idx 71998/72000, 86396/86400, oob=0)`, `1e-300`
  fallback beyond) with dynamic Higham guard `gd = max(1e-11, (i + 16) * 2^-51)`, stride-4 bound
  `k4 = aq * (1 - 8 * 2^-51)` for `a - x4 >= M + 3`, `*(1 - 1e-12)` rounding, prime-power check.
  `0` entries above exact `stride=1` across `66.0` (`72,001`) and `66.25` (`86,401`). Lower-bounds
  rational `Psi_Z(y^u, y) / y^u` via Hildebrand + **Buthe (2018) Thm 2 (1.6)-(1.7)** + **Dusart
  (2018) Thm 4.2**. `log2_V = 84.342809`, `Ra = 309.35`, `aI = 84.29 <= log2_V - 0.05`.
- **Layer 2 (NFS/TNFS Heuristic):** Replaces `rho(u)` on Murphy-alpha-adjusted norms with Layer 1;
  no degree-48/12 prime-ideal error bound is claimed.

## 3. Architectural Cuts (`v3350-r10`, Wave 1O)

1. **`w20_wave1o_best` Deep `W20_CA`/`W20_CB` Re-Optimization (`desc_w2.py`, `-6.033 mb` vs `r9`):**
   Causal topological DP (`p2mix`: `p2_b0_0` `K=2` + `lam0` `K=1` splice) over all `936` `W20_CA`
   (`833` diffs) + `468` `W20_CB` (`403` diffs) rows for `DW._aj = 4.6925` (`two_logs: 68.055761 ->
   67.930281`, `two_dag = 67.416521`, `w_dag_one = 1.6705e24`, `phi_dag_one = 0.151914`,
   `e_runs_per_log = 1.179126 <= 2.12`, `bot_subbins_mu_min = 796.97 >= 700`). Unfreezes
   `W20_CB[429]` (`(2,128,56,4,1,60,0,0,0,73,60,0,96) -> (2,121,64,5,1,60,0,0,0,55,60,1,32)`,
   `4.183e23 -> 3.345e23`), drops the old `[:429]` override line, and repacks `bk+bj+W20_CA+W20_CB+bi`
   in one `LZMA2` (`preset=9, dict_size=1<<15`) base94 stream (`desc_w2.py = 26,945 B`, `0` extra
   RAM, `boot_charge = 4.0`). Pinned `sha256 =
   93762e80866d24adb4f04100ab675be7b2b384c434c6eca14c0e760c4ed83b8c`. Verified on every row:
   `c0 in [0..9], g0 in {0,1}, c0+g0<=10 << Cs=16, R in [46..76] <= 80, Ps in [56..60],
   sm in {0,1,2}, sl1 in {0,32,36,44,96}, bad_a=bad_b=0, mu_min=82.42, p0_max=0.02369`.
2. **`dl3` `x12`/`x13` `_11`/`_10` Hoist (`kernels_w23.s` + `kernels_w11_dmr.s`, `r9`):**
   In `w5_dl3_*` (28 funcs), drops dead `S 12/13`, hoists `Et 13,30,0xffffffff00000000`, replaces
   `Et 2,30,...; T 11,11,2` with `T 11,11,13` (`_11->111`: `4->3`, `w25_a_dl3: 22.4792->22.2285`).
   In `w22_dl3_fast_*` (14 funcs), hoists `x12=x22&0xffffffff00000000` and
   `x13=x30&0xffffffff00000000` over dead `add x12/13`, replacing both hot `and x2,...` (`_c1`:
   `6->5`, `_c11`: `4->3`, `a_dl3: 22.7299->22.2285`, `dl3_dyn_raw: 20.587->20.073`, `112/112`
   `SB.Em` errs=`0`). Tightens `W27_CLAT_HI<=4.3958` (`live=4.395430`), `H9=4.7945`, `HD=7.3575`,
   `W25_CLAT_415/410/39 = 4.2824/4.2688/4.2174`. Enforced in `pt_pop.Fl` and `aK`.
3. **`fL` Top-Step `F_p = NTT_{2^51}(P)[0::2]` Reuse (`model_bn254_v6.py:fL`, `r9`):**
   `a_50=2^52.5812` gives `N_fl=2^50` vs `CY` `root_ntt` `N_rn=2^51`. Because `deg(P)<2^50`,
   `NTT_{2^51}(P)[0::2] == NTT_{2^50}(P)` exactly; top Newton step `t=(P*x_k)[N/2..N-1]` has
   disjoint wraparound, saving `1` forward NTT (`e:5->4, i:2->1`, `1,897.1 Ir/leaf`). `F_p`
   (`0.21875 EiB`) fits 4x inside `stor_bound._0` `2*l=0.875 EiB` (`0` extra `f_node` RAM). Live
   toy `F_998244353` (`N=16->32`) + `fL` recurrence enforced by `_fl_ok` in `audit_bn_cm.py`.
4. **`K_DH_17_NOTBNZ` Fused 3-Op Index + Chernoff `128 KiB` Slab (`kernels_v32.s:447`, `r8`):**
   Drops `tbnz x0,#14,.L1` (`add x3,x2,\i,lsr #17; ldadd x1,x0,[x3]; str \i,[x0]`, `26` ops/`8`
   hits = `3.25` -> `DW._aj=4.6925`, reset `20*1.05/2048=0.01025<=0.0200`). Unused legacy `.L1:`
   label; producer batching loop outside `.s`. Contract (`stor_bound.Gd`): `x1=8`,
   `0<=offset<2^17`, `slab_B=131072` (`16384` 8B slots), `flush_mu<=2048`, `r_max=48` (full
   `deg(f)=48` correlation), `n_owners<=2^27` (`2^44 B/node`, `2^40` node cap -> `2^84 B` global,
   `machine_total=95.7354`). Rescaled Chernoff `(-mu_z+cap_z*(1+ln(mu_z/cap_z)))/ln(2)` gives
   `log2(p_flush)=-593.1151`, union over `2^81` flushes -> `log2(p_ovf)=-512.1151<=-50`
   (`p_ovf=6.886513e-155` in `fail_terms`). *L2:* distinct-prime independence across `p>=2^17`.
   Enforced via exact 8-lane match, live `SB.Em` (8 owners x `{0,64,0x1fff8}` + bit-17
   divergence), `Gd()`, and `desc_slab_overflow<=2^-50`.
5. **`W27v2-5pat` + `W27v3-LDE` + `c16` + `W28-LUT22` (`[40.5, 45.5]`, `nb=5`):**
   5 affine gaps, no dead `add #64` on `*e`, `add x12,x20,x1,lsl #4; str x4,[x12]` sentinel
   (`B>=-64*W_s`, 7 shapes, `12,263` hits, `0` OOB, `Q[B%W_s]` `83.16 KiB`/class).
   `affine_bijection_ok=True` executes `_w27s_o4_strip_dispatch_asm`. `1,300`-lat witness
   `db0718761fbf3676` (`7,800 B`, `Ra=309.0<=309.35<312.0`, `spot_ok=True`, `gm=0`,
   `pct_8d=80.38%`, `u3_ls64=2.98333<=2.9838`, `u3_nols64=3.46167<=3.4622`,
   `u3_nolse=5.24143<=5.2419`). *Inherited layout disclosure:* inherited unchanged from
   `v3300-slab8d` (`a930b947`), `stor_bound.py:69` (`Gk()`) builds 2D `(a_0, a_1)` slab nodes
   fixing `(a_2..a_5)` per node (`node_log2=63.9785`), while `v20_lat_b2.py::Fj` projects only 1D
   `a_0 // W_s` inside each node.
6. **`W21DS` + `W27_S4_CY_GBATCH` + `P51 CRT14`/`Pack14` + `W26-CRT` + `DW.I5 kA=12` + `M=12000`:**
   `c6:4->3`, `pp3i_pkt:3->2`, `450.15`, `15.075`, `L<=24`, `kA=12`, zero `os.fork()`,
   `W22_G_CFGS_OPT` (`sha16=38c32a5b3c37a04e`), `O(1)` prefix sums (`_C3p`, `_lp`, inlined `Fv`).

## 4. Collection, Filtering, Linear Algebra, Descent & Heuristics

- **OP:** `(lf, lg)=(66.0, 66.25)`, `exc=0.00570`, `AR=128`, `W=18.5`, `h=0.999101`,
  `exc_crit=0.005688`, `stalls=False`.
- **Filtering (L2):** 11-scale `U=2^25..2^35` `w27_filtsim_z6` H3 ladder (`174` runs,
  `col_lost_dyn=0, kerr=0, beta=1.348, M_nc(2^35)=6.7424e-10<=7.80e-10`). L2 disclosures:
  smoothness independence, merge scaling past simulated `U`, descent/bootstrap independence, and
  Block Wiedemann full rank over `F_r`.
- **LA & Descent:** Block Wiedemann `F_r` + `S_3` order-3 + sign folding (`la=61.932019`,
  `gen=55.795463`, `mem_1own=59.2738<64`). `boot_dp.py` 4,096 lattices (`p_node_abort=0`,
  `p_repeat_loss<1e-10`, `cap=112`), H5/PGF/strict-`k=1` Boole-Wald IID DP.

## 5. Ledger (`log2 u`, Outward `ceil9`, Synced) & Flat-64 RAM

- **Per-Cell:** `4.635104` (`lat_b2=3.035470, rep_lo=0.899772, cof=0.427771, sz=0.194710, lll=0.077380`).
- **16 Ledger Rows:** collection=72.267698500 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.488359214 two_logs=67.930281427 canon=49.868777206 sm=60.248586051 misc=61.776944564 fb=61.018961780 split=63.671603791 gtree=59.931720687 log_reconstruct=45.960873672 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Aggregate:** `exp_run = 72.368791306`, `claim = 71.010340221` (`gate_K = 7194244577235879602`,
  `success = 0.999998`, `desc_slab_overflow = 6.887e-155`).
- **Flat-64 RAM (`< 2^64 B/node`, `W27_RA_SLAB=312 > 309.35`):**
  `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.3942`, `bcoord=51.4507`,
  `desc_slab=44.0`, `machine_total=95.7354 < 100.0` (`2^40` node cap).
- **Reproducibility:** Pure-stdlib single-process `audit_bn_cm.py` verifies `default`,
  `sensitivity`, `ablation`, `kernels`, `filtsim` (`e8`, `ht`), `hx`, `boot_dp`, `pt`, exact
  16-row `proof.md` sync, and pure 7-bit ASCII. Zero external deps, host paths, or `os.fork()`.
  All 9 `.s` files pass `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse -c -Werror
  -mgeneral-regs-only -ffixed-x18` (`desc=51528, pt=35908, v32=39772, boot=58097, cof=12382,
  dmr=45670, s4=55907, w23=30422, w27=22696 B`; `0` SIMD/FP/SVE/x18/ADRP/GOT/PLT/libc).
  Exact `K_DH`, `w5_dl3` `x13` hoist (`_dc` exact `9.0+b`), `w22_dl3_fast` `x12/x13` hoist
  (`112/112` `SB.Em` errs=`0`), and `_fl_ok` toy NTT reuse assertions all fail closed.
  Linux x86 single-process runs peak at `VmHWM ~199 MiB` (`56+ MiB` below the `256 MiB` CI cap).
  *(Legacy `clat_445_6625_*` keys compute at `PP.H6=45.5`.)*
