# BN254 `bn254-pairing-inversion` `bn254-v5500` Proof

## 1. Curve, Model, FIX-U Gate & Soundness Locks
- **BN254 (`bn254-pairing-inversion`):** `u=0x44e992b44a6909f1`, `k=12`, `log2(p^12)=3043.160`. Find `P in G_1` with `e(P,Q)=g_T` via `bn254-gt-dlp` + scalar mul (`output=11.761902224`, `GT==PI`).
- **`(6,2)` SexTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3`, `Aut(K) x {-I} = C_3 x {-I}`, `sup_nf_bits=377.01<448`, `sup_ng_bits=465.95<=512`, `JA()` unit-index-1.
- **FIX-U (`classical-group-work-v2`, `C_ref=20000`, scalar ARMv8.7-A `+ls64+lse`, `advice=0`):** `p_target=0.39, p_run>=0.999998, gate_K=7194244577235879602`, `Decimal(80)` outward ceiling **`70.396031713`** (`score_numerator = 70396031713`, `70396031713/1000000000`, `exp_run=71.754482798`), beating live `#1` `bn254-v5400` (`70.399741168`) by `-3.709 mbit`.
- **Soundness Locks:** `W54_W30_HONEST_ON=True` (`80/42/2/1/0*KZ` full-LLL), `W24_SZ_LT=0.1838`, `p_mid=p_lat=39.0`, `W32_COF612_ON=False` (`187*3*2^51+1` `priv52 CRT14`, `crt14_node=62.8074`), `W21_B15_BLD=1.5173`, `W5170_RB_UB_ON=True` (`b43491507eb8f445`, `A9=0`, SHA-256 pinned in `dn()`), `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, **Buthe (2018)**) + `JB4096`, `1290.0` (`8cca9ae063529eb6`), `C*F<1e2`, `plain_dickman` sensitivity tracked.

## 2. `bn254-v5500` Upgrades Over Live `#1` `bn254-v5400`
- **Design N6B Uniform-Scatter PT16 (`kernels_pt.s`, `W55_PT16_N6B_ON=True`):** Zero-bitmap 15-op Pass 1 + `ld64b x8,[x28]` + 4-bucket `orr` skip + known-nonzero `W49Q2` (`2,795 B` asm, `-1,605 B` vs live `W49`, zero stack buffer). Honest zero-slack billing `W22_PT16_IR=(1.55e3, 1.52)` (`<=1.000` on 16/16 bins, clustered, uniform, and `hi_12`), live `SB.Em` verified in `Fl()` across `sb=8..12`.
- **10-Shell `[39.5, 49.5]` `W54-ELL456D+W43_T8` (`w29_slab=fa3e1b747d03fc97`):** `2,560` lattices (`Ra_slab=303>Ra=297.39`, `K3L=20.5971`, `sum_d3=476389072`, `score_node=63.9785<64`, exact per-shell `Gc_m`, 4D-27b `m=0..1`/5D-27b `m=2..7`/5D-26b `m=8`/6D-26b `m=9`), strict 2-seed (`fresh3 z=-1.30 sigma`): `_Z9_L=2.1726`, `_Z9_N=2.5463`, `_Z9_V=4.2743`.
- **8,320-Lattice Strict 2-Seed `w23_clat` (`w23_clat=cd1d596901d0b5a9`, `I4=83.61`, `fmt=46`):** `80/42/2/1/0*KZ` full-LLL + `W43_T8` `ak()` + jointly DP-optimal `BEST_N6B_FD`, `fresh3 z=-0.03 sigma`: `_Z9_HL=4.5954`, `_Z9_HN=5.2110`, `_Z9_HV=7.5752`, `W27_CLAT_HI=4.1509`.
- **`HG=61.69, BP=202, slack=85.25, N1(31,52)`:** Exact `L=50` (`k4_64<=bU50`, `f_node=63.2707<64`, `dk=61000`), `split_ram=60.8661<64`, `log2_V=83.661924`, `Ra=297.39`.

## 3. Assembly Manifest & Ledger Summary
| File | Size | SHA-256 (16 hex) |
|---|---:|---|
| `kernels_desc.s` | 27659 B | `0160154232a97e0d` |
| `kernels_pt.s` | 9887 B | `a640567fedc97eb3` |
| `kernels_v32.s` | 23952 B | `0225f9948e363a0e` |
| `kernels_w11_boot_ecm.s` | 52964 B | `02932c8e9db10234` |
| `kernels_w11_cof_b15.s` | 39512 B | `6279e84bf2602afb` |
| `kernels_w11_dmr.s` | 40984 B | `3bae95b96c610590` |
| `kernels_w11_s4.s` | 19797 B | `58c50ec190dec4de` |
| `kernels_w23.s` | 25969 B | `2ef835c1d9033b89` |
| `kernels_w27.s` | 32109 B | `31d8891b55d68adf` |

- **Per-cell (`Ir/cell`):** `total=4.70711` (`lat_b2=2.93467`, `rep_lo=0.82677`, `cof=0.66456`, `scan_zero=0.19503`, `lat_lll=0.08608`).
- **Rows (`log2 Ir`):** collection=71.609052455 chi_setup=35.712287621 la=65.365318673 gen=59.962426616 lists=65.559611521 two_logs=67.721072470 canon=50.572656020 sm=58.800983653 misc=62.007406748 fb=60.836661289 split=64.460556994 gtree=61.418955329 log_reconstruct=46.665274367 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM (`log2 B`):** `score_node=63.9785`, `f_node=63.2707`, `crt14_node=62.8074`, `split=60.8661`, `la_1own=59.2776`, `machine_total=92.0529<100.0`.
