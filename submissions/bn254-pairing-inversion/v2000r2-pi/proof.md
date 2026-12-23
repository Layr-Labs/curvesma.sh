# bn254-pairing-inversion (v2000r2-pi): `<=2^71.498616911` u
Invert `e(P,Q)=z` via `x=log_g(z)` and output `P'=[x]P` (`output<=2^{11.761902224}` u, `verify<=2^{11.000001000}` u) via (6,2) `MONIC_M1` `C_6` STNFS (`disc=-184,832`). `C=20,000` scalar AArch64 (`armv8.7-a+ls64`, `0` SIMD/FP/`x18`, `1`-Ir `LSE/LS64` exploratory-v1, `<2^{64}` B/node, `<=2^{98.0545}` B `<2^{100}` B). `CZ(-gamma)` & `log2_V<=84.731761` (`84.731760328`) untouched.

## 1. Wave-20r2 Pillars (-89.53%/9.55x vs `v138`; `-43.794` mb vs `ALL_W18_OFF`; `-9.365` mb vs `ALL_W20_OFF=71.507982282`)
1. `W20_B2_PP3I_ON` (`-6.197` mb LOO): Full-table scalar LS64 `PP3i` (`EVEN`/`ODD` zero-overlap 10-reg `ld64b`) + `T4_END4_{EVEN,ODD}` (`2`-insn tail, `0` `x23` clobber, `EVEN` serves `pkt0` via `x9=pkt0`) + all 16 `2z_BR-3` tiers `w20_pt_flat3l_l3loop_pp3i_pb_batch_{256m..8k}` (`[sp,#112]` `d2q_lo`, `x12/x13` preserved) + 21-insn `st64b` `w20_s2_upper_level_loop_pb_batch` in `kernels_w11_dmr.s` (`349,678` real `W20` stubs + 6 `w20_get_*_ptr`). `16,896`-orbit x 28-geo `GRAND_MISS=0` (`0` `P_2`, `W17_PT16` unchanged, `max<=9<<25` cells), M4 Max `+5% CG-ALL` (`A_DL3=27.00,B_DL3=28.50,U_UP=22.15,UL_UP=20.50`), `max(nom+3SE,drPMU+3SE)` -> `W20_CLAT=4.5127`, `W20_CLAT_39=4.45005`. Conservative `2x AH_27` (`1.344` PB, `E_0<=2^{63.5701}` B `<2^{64}`, `2x` build in `misc`).
2. `W20_S4_OPT_ON` (`-3.182` mb LOO): Stage-4 `R<=80` (`maxR=79/75`) DP `W20_CA/CB` (`936/468` rows, `913`-B diff, `min_BH=500.2413` CZ/`500.1072` PDR) + Boot `_Cu=48` (`boot_root<=2^{60.5289}` B, `48*2^{48}*248+2^{57}<2^{64}`); `hd=1.27` untouched.
Atop W19 (`POLX2B,B1_MULTITIER,COF_G14,SM_FAST,SPLIT_FAST,LA_TAIL,GTREE_FB,FB_ARTIN`).

## 2. Ledger
|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|72.735528448|72.735528448|chi_setup|35.712287620|35.712287621|
|la|64.515745031|64.515745031|gen|60.107594118|60.107594119|
|lists|67.537118496|67.537118497|two_logs|68.552295908|68.552295908|
|canon|49.261639631|49.261639632|sm|59.640695412|59.640695413|
|misc|61.954204368|61.954204369|fb|60.285387328|60.285387328|
|split|62.987658598|62.987658598|gtree|59.059059813|59.059059813|
|log_reconstruct|45.352983033|45.352983033|cert|50.000001000|50.000001000|
|verify|11.000001000|11.000001000|wrapper|53.712288000|53.712288000|
|output|11.761902223|11.761902224|||
|**exp_run**|72.857067995|72.857067996|**E[W]**|71.498616909|71.498616911|

Per-cell: `<=4.8956` (`lat_b2<=3.2102`,`rep_lo<=0.9774`,`cof<=0.4133`,`scan_zero<=0.2315`,`lat_lll<=0.0635`). RAM: `L[k]<=2^{63.9189}`,`E_0<=2^{63.5701}`,`F_0<=2^{63.0557}`,`total<=2^{98.0545}` B.

## 3. Repro
`echo '{}' | python3 -I -B audit_bn_cm.py` (`26/26`,`all_ok=true`); `kernels`,`ablation` (`W20_B2_PP3I_off=71.504814101`,`W20_S4_OPT_off=71.501798714`,`ALL_W20_OFF=71.507982282`,`ALL_W19_OFF=71.526148318`,`ALL_W18_OFF=71.542410929`),`sensitivity` (`plain_dickman_rho<=71.346554`),`filtsim e8`,`desc_pt`,`desc_b2 core`.
