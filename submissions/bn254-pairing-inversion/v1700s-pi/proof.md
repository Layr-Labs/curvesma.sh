# bn254-pairing-inversion (v1700-pi): `<=2^71.542410931` u

Invert `e(P,Q)=z` via `x=log_g(z)`, output `P'=[x]P` (`output<=2^{11.761902224}` u, `verify<=2^{11.000001000}` u) via (6,2) `MONIC_M1` `C_6` STNFS (`disc=-184,832`). Machine: `C=20,000` scalar AArch64 insns (`armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0,x18=0,ext_u=0`; disclosed `1`-Ir `LSE/LS64` exploratory-v1 assumption; RAM `<2^{64}` B/node, total `<=2^{98.0545}` B `<2^{100}` B; `p_num=0`). `CZ(-gamma)` & `log2_V=84.731760328` intact. Attribution: Gemini 4 Neon / Antigravity.

## 1. Wave-17 Levers (`-89.21%`/`9.27x` vs `v138`; `-14.129` mb vs `v1600`; `ALL_W17_OFF=71.556539834`)
1. `W17_16T_T3S12_ON` (`-5.638` mb): 16-tier 1b `2z_BR-3` `PT_FLAT_3L` (`8K..256M`, `290.25 GiB<<4096 GiB`) + length-sorted `T3_SORT(12)` (`53,248` stubs, `0/232,960` misses) -> `W17_CLAT<=4.59616`, `lat_b2=3.2695`.
2. `W17_SZ_4D_ON` (`-4.157` mb): 4D`(8,8,6,6)` continuous-`b0` JointVor (`0/469,560` FN) + Dual-Edge Clean-`Z_64` `r in {1,2,4,8}` ScanZero -> `W17_SZ_4D_LT=0.2020`, `scan_zero=0.2314`.
3. `W17_COF_B15_ON` (`-0.380` mb): Garner `h2g54` (`87..343`/`115..400`) + Shoup `mu>>56` Barrett bitpack (`[0,1.53q)<2q`) -> `cof=0.4316`.
4. `W17_ECM_JOINT_ON` (`-2.187` mb): Exact mult. joint ECM `B9_w17` (`sum(b_i-1)<=K-1`) + Rosser-Schoenfeld(1975)/Schoenfeld(1976) `psi(B1)` + `9.5L+35` (unchanged `boot_ecm`).
5. `W17_S4_POLX3_ON` (`-1.817` mb): `PolX3-S4(6)` `<5/3` + `W17S4_TC` + `.Ll2_fd` abelian jump + `UPPER_V6_H1_FF` (`SH=7.75,AA=5.95`, `32/32` `desc_b2` `7.73<=7.75`, `PAIR_SETUP_PT=(335K,290K,280K)`) -> `two_dag<=68.287476`, `two_logs<=68.667351882`.

## 2. Ledger
|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|72.770213649|72.770213650|misc|61.954934565|61.954934566|
|chi_setup|35.712287620|35.712287621|fb|62.135387328|62.135387328|
|la|64.667812615|64.667812615|split|64.230745111|64.230745112|
|gen|60.107594118|60.107594119|gtree|62.495302982|62.495302982|
|lists|67.529367776|67.529367776|log_reconstruct|45.352983033|45.352983033|
|two_logs|68.667351882|68.667351882|cert|50.000001000|50.000001000|
|canon|49.261639631|49.261639632|verify|11.000001000|11.000001000|
|sm|63.542373282|63.542373282|wrapper|53.712288000|53.712288000|
|output|11.761902223|11.761902224|exp_run|72.900862015|72.900862016|
|E[W] claim|71.542410929|71.542410931||||

FIX-U: `success>=0.999998`, `K=7,194,244,577,235,879,602`, `E[W]<=1+(K/2^{64})*2^{72.900862016}<=2^{71.542410931}` u.

## 3. Premises & Audit
`H1/H1-ROW/H2`, `H3/H3-left` (`(65,65.5) exc=0.00666,W=13,NC27=2e-8`), `H-SM/R/X`, `H-PT`, `H-EB0/1/3`, `H5/FB/B2/PT4`. 7/7 `.s` Clang 21 `-Werror` PASS, `nm -u` EMPTY (W11..17), `0` GOT/ADRP/x18/SIMD, `SP 16B`. `audit_bn_cm.py` PASS (`plain_dickman_rho=71.391582`), `0` B stderr.
