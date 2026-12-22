# ADAPTIVE.md (`v1700`, `two_log<=68.6674`)

- **Stage-2 16T+T3_SORT(12)+4D-SZ:** `16,896` real `MONIC_M1` orbits (`0/7.14M` misses, `0/232,960` T3 misses, `0/469,560` JV FN), `[53,65.5]` `100% EMIT8` (`abort=2^{-539}`) -> `W17_CLAT<=4.59616`, `lat_b2=3.2695`, `scan_zero=0.2314`.
- **LLL/FB/Boot `H-EB3`:** `s2_prered_lll_w13` (`<=605K`), `w13_fb_roots_p66` (`<=2^{16.10}`), `boot_prered_lll_w10+svp` (`<=25.0M`), `Cu=47` Tier-B (`DW=2M,CK=5.5M,DX=4M`, `2^{61.534}` B), `B9_w17` multiplicative ECM (`sum(b_i-1)<=K-1`) + Rosser-Schoenfeld/Schoenfeld `psi(B1)`.
- **Stage-4 DAG (`LB=60.0,CT=55.5`):** `936` `0.25`b + `90` `0.1`b leaves (`mu_min=47.9>=40,p0_max=0.0401<=0.05,bot_mu_min=774.9>=700,bot_p0_max=0.00257<=0.003,phi=0.1631,e_runs=1.1949`), `SH=7.75,AA=5.95` (`32/32` `desc_b2` `7.73<=7.75`), `PAIR_SETUP_PT=(335K,290K,280K)`, `two_dag<=68.287476`, `two_logs<=68.667351882`.
- **Zero-fail `C_6` + `boot_dp`:** `4,096/4,096` `boot_dp` (`p_pair<=7e-6,FM=1.041`), `max_sb=0`, `p_occ_b2=0`.
