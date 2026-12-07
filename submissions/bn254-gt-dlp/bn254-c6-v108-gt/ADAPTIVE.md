# ADAPTIVE.md: Honest Zero-`0.4` Full-DP Descent (`1,184` Nodes), 9-Gate Zero-Abort Boot (`BA=4.0`), `W=19` H3 & Proved `DESCBK`

## 1. Honest Zero-`0.4` Descent DAG (`[47.0, 175.0]`) & 9-Gate Zero-Abort `B[0]`-Only Boot

Full-DP descent (`LB=59.0`, `CT_CUT=47.0`, `p0_floor=0.001`, **1,184 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` with `k_p59 in {1,3,5,7}` & staged 1-sided `sl=64` + **240 exact `0.1`-bit bottom leaves** partitioning `[47.0,59.0]` with per-bin `k_bot in {1,2,3}` & `tg>e` known-FB leaves, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only 9-gate boot** (Wald, `BA=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`):

1. **Exact Post-Back-Substitution Omission Law (`ZERO 0.4`, `p_repeat_loss=1.51e-11`):**
   - Every omitted prime at bit-size `b` is modeled by the exact post-back-sub omission law `G(b)=exp(-M(b)*(1-peel_h))` (zero `0.4` attenuation, `G===1.0` on `[54.4,59.0]`, verified live in `verify_h5c_omitted_incidence()` on `k=6` and `k=12` random-hypergraph peeling + reverse-peeling back-substitution).
   - `BOT_SUBBINS_ON=True` partitions `[47.0,59.0]` into `120` exact `0.1`-bit sub-bins per side (`240` leaves, `part_err<1e-12`, `bot_mu_min>=367.63`, `bot_p0_max<=0.008849`; global `mu_min>=119.77`, `p0_max<=0.053225`).
   - 6D+6D `B_1` descent sieving (`DESC_B1_6D6D_ON=True`, `verify_desc_b1_6d6d`) splits the 12D descent ball into `K=64` 6D+6D slices (`-0.1363`b on claim).
   - Boole + Wald with repeat-ideal union bound (`P_REP=2^{-57}`): `Phi_tree<=0.194449<=0.60`, **`E[runs/log]<=1.241385<=2.50`**, `p_repeat_loss=p_descent_fail<=1.52e-11` (explicitly charged in `FIX-U`).
2. **Zero-Abort `B[0]`-Only 9-Gate Boot (`BOOT_SG_GATES`, `KNAP-SG sc=2`, Zero `H-EB2`, Zero LLL Abort):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`, `H-EB3` `E[lll_ir]<=1.56B`):** Universal WC `FIX_LLL=41B>=40,692,920,651`; `N=4,096` `MT19937` runs give `mean=1.0561B, std=14.24M, max=1.1087B` (`[0,41B]` Maurer-Pontil `delta=10^{-9}` envelope `1.5579B<=1.56B`).
   - **Zero Post-Selection (`v=B[0]` Only, `H-EB2` Eliminated):** Inspects exclusively `v=B[0]` (`4,028/4,096=98.34%` primitive; `kept_pairs===0`, `boot_dp_pair_loss===0.0`, `CS=1,762,375,232`).
   - **9-Gate Cascade (`BOOT_SG_ON=True`, `boot_sg_n_gates=9`):** Gate-1 (`<=1320` at `x_EA=61.4167`) + 8 monotone 1-rung T2 ECM gates `((12,1278),(19,1215),(23,1138),(40,968),(46,862),(62,621),(73,486),(76,349))` (`boot_2gate_mono=True`) + final ECM to `n_A=168.9583` (`<=13` A, `<=1` B `<=2^{175}`), Step B deferred (`2^{59}` Ir).
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`) & `part="boot_evidence"`:** Declared `H-EB1` directly on count-restricted `E_use(N)` at `BA=4.0` (`BOOT_ALPHA_G=0.0`); supported (not directly measured at full production 9-gate scale) by partial diagnostics: `4,096` production `B[0]` lattices (`fm_lb=1.0270`, `nl_lb=1.0273`), `512`-lat `1711`-bit `s(16,20]` audit (`0.9783`), `boot_mini5a/5b` (`14,784` lats), and `part="boot_evidence"` (`5/5` PASS).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(66.50,66.50)`, `exc=0.02280`, `W=19`)

Stored `48`-run `2^{22}..2^{30}` `W=19` `H3` ladder (`6` runs at `2^{22}..2^{27}`, `4` at `2^{28}..2^{30}`, `TEXC_REL=1.5e-6`, strictly monotonic across all 9 scales, `s=30`: `N_sw_max=2.03867e-6<2.35e-6`, `k5_max=10.949<11.50`, `tab_r_max=0.775<1.00`, `NC30=3.912e-8<5.0e-8`, peel `exc_crit<=0.019730<0.02280`, `h<=0.997979`) supports declared exploratory heuristic `H3`, while `verify_live_filtsim_ladder` tests toy-scale (`log2U=17,18`, `64/64`, `exc=0.105`) `Z[omega_6]` mechanics and `GF(p)` kernel preservation. Unmodified `M` (`0` drops, `W_ROW=19.5`) feeds `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.04585e-8`, `LA_MONT4_IR=167>=162`, `bw=(640,32)`, `mem_1own<=2^{59.4541}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

Full-DP `plan59` (`944` rows) + `240` `0.1`-bit bottom leaves (`1,184` nodes, `p0_floor=0.001`, `BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`, `9` boot gates): `mu_min>=119.77`, `p0_max<=0.053225`, `Phi_tree<=0.194449`, `E[runs/log]<=1.241385`, `boot_root_bytes<=2^{61.9456}` B, **`two_logs<=2^{74.820388047}`**, claim **`<=2^{75.590546706}`**.

## 5. DESCBK: Six Proved Descent Constants (`part="descbk"`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.46|`+ls64 ld64b` `desc_sieve_hit8` (`34/8+1.26=5.51<=6.460=C_LAT_LEAF+PT_FB_EXC<=6.46`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`)|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=40,692,920,651<=41B`; `H-EB3` `E[lll_ir]<=1.56B` (`4,096` runs)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `863` ECM targets checked)|
