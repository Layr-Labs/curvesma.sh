# BN254 `bn254-pairing-inversion` v2200 Proof & Ledger
- Curve: `MONIC_M1`, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`
- Claim (`FIX-U`): `71.406626937` (`71406626937/1000000000`), `exact=71.406626935`, reserve `1.52 nbit`, `exp_run=72.765078021`, `gate_K=7194244577235879602`, `p_succ>0.39` (`success=0.999998`)
- Deltas: `-11.432 mbit` vs `v2100-pi` (`71.418059129`, `ALL_W22_OFF=71.418059127`); `-9.046 mbit` vs `carni-ships` (`71.415672518`); `-92.818 mbit` vs `v2000r3` (`ALL_W21_OFF=71.499445255`); `no_ls64_scalar=71.518260`, `no_lse_scalar=72.075571`
- Reduction: `bn254-pairing-inversion` reduces to `bn254-gt-dlp` on `MONIC_M1` (`F_p^{12}` inversion in `misc`; `output` row charged separately).

## 1. OP & H3 Ladder (Unchanged)
`W21_OP`: `(lf,lg)=(66.0,66.5)`, `exc=0.00562`, `W=13.7`, `A3=39.0`, `p_lat=41.5`, `log2_V<=84.613156`, `NC27=1.20e-8`, `CZ(-gamma)` intact. 180-run ladder (`m184_z6_66.00_66.50_e0.00562_W137_25..33`): `mono=True`, `all_runs_28_below_4caps=True`, `tab_max=0.7879<0.80`, `k5_max=8.902<9.2`, `W_max=14.213<15.0`, `1.15*M33=1.192e-8<1.20e-8`, `min33=77>=35`, `F4 exc_crit=0.005605<0.00562`, `stalls=False`, `LA mem_1own=59.2788<59.4541`.

## 2. Wave-22 Stack (5 Verified Levers)
1. `W22_DEAD_A_JV_ON` (`-1.82 mbit`): 3D-LP dead-`a` pruning under `JointVor` (`live_fn=0/10000`, `primal_mc_fail=0/200`, `eig_err=0.0`, `W22_DEAD_A_FRAC=0.0145<=0.01471`, `W22_DEAD_VOL_FRAC=0.0010<=0.00109`, cold `4e14 Ir` billed). Applies strictly to B1 `(DJ+DK)` header `(CO+2)` (never B1.5a `Br`), B1.5 setup/apply, `stor_bound.Ny` (`emitter_log2: 63.570->63.549`), and B2 dummy-sink skip (`0.754%` of `2,053,072` hits, `live_drain_fn=0`).
2. `W22_DL3_FAST_ON` (`-5.44 mbit`): Pre-folded `WE1`/`WE5` (0 `x22`/`x30`), reg-packed `f0`/`f1`, unmirrored `W22_END` (`max_nb=29`, `1.108 TB<<4096 GiB A8`). Emulated bit-exact (`113/113`, `0` err, `8/8` carry, `dyn=21.587`, `a_dl3=23.7326`, `no_ls64=26.8826`, `b_dl3=31.50`).
3. `W22_TIER_OPT_ON` (`-1.98 mbit`): 16T 3D `PolX` `S3+BR` (`BR=11..8`, 14 asm tiers), honest `1.6x` unmirrored `W22_PT16_IR` (`2.5x` `no_ls64`). Live 260-lattice (`6240` nodes, `grand_miss=0`): `[41.5,66.5] u3=4.39773<=4.3990` (`no_ls64 4.91951`, `no_lse 7.32093`), `[41.0,66.5] u3=4.38105<=4.3830`, `[39.0,66.5] u3=4.32879<=4.3310`.
4. `W22_CRT14_PRIV_ON` (`-2.42 mbit`): `2x30b` Priv-RAM CRT14 (`_w22_crt14_priv2x30_u384_ls64_asm`, Q56 `#32`): `32/32` 836b words exact, `673.0 Ir/word`, billed `+5%` `708.0` (`no_ls64=891.0`), exact `3,324,170,471,168 B = 3.023 TiB/node` (`f_node_log2=63.0623<64.0`) + 100% cold build billed.
5. `W22_COF_B1_61P5_ON` (`-0.26 mbit`): Stage-2 `F2_B1=61.5` at legal `CT=51` (`L9_req=5.88e15<=L9`, `KM_req==KM`, `f_node_log2=63.0623<64.0`).

## 3. Ledger (exact / declared log2)
Per-cell: `4.961959` (`lat_b2=3.149480`,`rep_lo=0.984306`,`cof=0.522676`,`scan_zero=0.226609`,`lat_lll=0.078888`).
`collection`:72.636352570/72.636352570 | `chi_setup`:35.712287620/35.712287621 | `la`:65.687808574/65.687808575 | `gen`:60.482086209/60.482086210 | `lists`:67.298652837/67.298652837 | `two_logs`:68.491631235/68.491631236 | `canon`:49.993463292/49.993463293 | `sm`:60.373264780/60.373264780 | `misc`:61.966812215/61.966812216 | `fb`:61.263527894/61.263527894 | `split`:63.920481205/63.920481205 | `gtree`:60.146938103/60.146938104 | `log_reconstruct`:46.085552400/46.085552400 | `cert`:50.000001000/50.000001000 | `verify`:11.000001000/11.000001000 | `wrapper`:53.712288000/53.712288000 | `output`:11.761902223/11.761902224

## 4. Ablations & Sensitivities (`audit_bn_cm.py`)
Ablations: `shipped_all_on` 71.406626935 (+0.00); `W22_DEAD_A_JV_off` 71.408451432 (+1.82); `W22_DL3_FAST_off` 71.412061988 (+5.44); `W22_TIER_OPT_off` 71.408603859 (+1.98); `W22_CRT14_PRIV_off` 71.409050359 (+2.42); `W22_COF_B1_61P5_off` 71.406882216 (+0.26); `ALL_W22_OFF` 71.418059127 (+11.43); `ALL_W21_OFF` 71.499445255 (+92.82).
Sensitivities: `plain_dickman_rho` 71.261306 (-145.32); `de_bruijn_tighter_cap` 71.402724 (-3.90); `fb_corr_2x` 71.407908 (+1.28); `conservative_srt_030_cap` 71.412759 (+6.13); `flat_shared_arena_ref` 71.491379 (+84.75); `no_ls64_scalar` 71.518260 (+111.63); `no_lse_scalar` 72.075571 (+668.94); `conservative_lat_b2_plus10` 72.620577 (+1213.95).

## 5. Storage & Verifier
`stor_bound.main()`: `emitter_log2=63.549275<64.0` (`63.5700<64.0` w/o W22-1), `list_node_log2=63.918882<64.0`, `f_node_log2=63.062300<64.0` (exact `3,324,170,471,168 B=3.023 TiB/node`), `score_node_log2=54.583714<64.0`, `machine_total_log2=98.033499<100.0`. All 7 `.s` dual-target `clang -Werror` clean (`arm64-apple-macos14` & `aarch64-unknown-linux-gnu`), 0 `x18`/SIMD/FP/GOT/overlap; exact rational score cross-check; `0 B` stderr.
