# BN254 `bn254-pairing-inversion` v2101-pi-drain512: `71.416990044` (`-1.069 mbit` vs `v2100-pi-exactceiling`)

Builds on `v2100-pi-exactceiling` (`df711083`, `71.418059128`, declared dependency). Three verified improvements lower the exact claim from `71.418059128` to **`71.416990044`** (`71416990044/1000000000`, exact computed `claim_exact = 71.416990042`, `exp_run = 72.775441128`, declared `exp_run_decl = 72.775441129`, `delta = -1.069084 mbit`):

1. **`.rept 512` owner drain (`kernels_w11_dmr.s` `w15_e8_owner_drain`, `v20_lat_b2.py`):** Doubles the inner unroll from `.rept 256` (`lsr x11,x12,#11`, `ubfx x11,x12,#3,#8`, `2562/2048 = 1.25098 Ir/hit`) to **`.rept 512`** (`lsr x11,x12,#12`, `ubfx x11,x12,#3,#9`, `5122/4096 = 1.25049 Ir/hit`), tightening billed `dr_lo: 1.254 -> 1.251` and `dr_hi: 1.257 -> 1.252` (strictly above `1.25049` with tail headroom). Verified by `v20_lat_b2.verify_w20_b2_live` (`ok = True`, `grand_miss = 0`, `clat_415_u3 = 4.44821 <= 4.44821`).
2. **Exact live `W21_CLAT_415` tightening (`pt_pop.py`):** Tightens `W21_CLAT_415: 4.4527 -> 4.44821` (matching the live 260-lattice `mu + 3*se` bound under `.rept 512`: `-0.2902 mbit` from `4.4527 -> 4.45116` plus `-0.5562 mbit` from `.rept 512`).
3. **Exact live `W21_B15_BLD` tightening (`pt_pop.py`):** Tightens `W21_B15_BLD: 1.53 -> 1.5173` (matching the live `W21_T8F`/`W21_T8R` measured bound `t8_ls64 = 1.5173`, `t8_ok = True`: `-0.2227 mbit`).

Updated ledger rows (`log2` declared): `collection = 72.647960866`, `lists = 67.287177775`, `exp_run_decl = 72.775441129`, `K_gate = 7194244577235879602`, `succ_decl = 0.999998`, `per_cell = 5.014595463` (`lat_b2 = 3.184712077`), `ram_log2 = 98.054420018`, `list_1node_ram_log2 = 63.918881674`, `emit_1own_ram_log2 = 63.570024151`.

---

# GoJackzi exact-ceiling tightening of odinfree v2100 -- bn254-pairing-inversion: 71.418059128

Builds on odinfree frontier filing `e7f0ee18-3cf9-42df-b598-3685455eb68b` (71.418059129, VALID/review, declared dependency; package recovered from its public evaluated commit, audit reproduced `checks_ok: true`, exact computed claim 71.418059127, reserve 1.52 nbit). **GoJackzi ingredient: exact-ceiling claim tightening** -- claim 71.418059129 -> 71.418059128 (71418059128/1000000000), still above exact computed value (reserve 0.52 nbit), verified by the package audit `claim_ok`. Only claim literals plus declared exp_run 72.776510214->72.7765102135 and declared collection row 72.648885417->72.6488854165 (both still above computed values, needed so audit exp_run_ok bound fits the tighter claim) in declared.json/submission.json/proof.md/ADAPTIVE.md/STORAGE.md changed; no kernel/algorithm/gate/memory term changed. Exploratory `plausible_not_refuted` status inherited unchanged -- not a certification or practical break.

---

# BN254 `bn254-pairing-inversion` v2100 Proof & Ledger
- Curve: `MONIC_M1`, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`
- Claim (`FIX-U`): `71.418059128` (`71418059128/1000000000`), `claim_exact=71.418059127`, reserve `0.52 nbit`
- `exp_run=72.776510213` (decl `72.7765102135`), `gate_K=7194244577235879602`, `p_succ=p_open*p_run>0.39` (`success=0.999998`)
- Deltas: `-3.323144` b (`-90.0084%`, `10.0084x`) vs pre-pause `74.741203`; `-81.386 mbit` vs `v2000r3-gt` (`71.499445257`, `ALL_W21_OFF=71.499445255`); `no_ls64_scalar=71.533624`
- Reduction: `bn254-pairing-inversion` reduces to `bn254-gt-dlp` on `MONIC_M1` (`F_p^{12}` inversion absorbed in `misc`; `output` row charged separately).

## 1. Operating Point & H3 Ladder
- `W21_OP`: `(lf,lg)=(66.0,66.5)`, `exc=0.00562`, `W=13.7`, `A3=39.0`, `p_lat=41.5`, `log2_V=84.609540`, `NC27=1.20e-8`
- 180-run RTX 5090 ladder (`m184_z6_66.00_66.50_e0.00562_W137_25..33` in `c6_data.b85`): 24 seeds at `2^25..2^30`, 12 at `2^31..2^33`. `mono=True`, `all_runs_28_below_4caps=True`, `tab_max=0.7879<0.80`, `k5_max=8.902<9.2`, `W_max=14.213<15.0`, `1.15*M33=1.192e-8<1.20e-8`, `min33=77>=35`, `F4 exc_crit=0.005605<0.00562`, `stalls=False`, `LA mem_1own=59.2788<59.4541`.

## 2. Band-2, B1.5 & Wave-20/21 Kernels
- 13T uniform `BR=9` centrosymmetric `DL3` (`kernels_w11_dmr.s`): 12 shapes `[41.5,66.5]` (`(6,6,6,9)..(3,2,2,9)`) + `8k` `(3,3,2,5)`. `W20_SYM_END` `cr=29,sh=28`, 1024 `rem3` bins `[0,2^38)`. Max `NB=27` -> `138.5 GB<<4096 GiB A8`, `(BR+1)+B0+B1<=22<=32`. `a_dl3=27.2423<=27.40`, `u_up=21.0945<=21.20`.
- Dispatch (`kernels_w11_dmr.s`): `W21_T6_DAG_BODY` 4op/6ch (`LD64_2 x1`,`LD64_0 x9`,`ldr`,`br`), `W21_T6_END_BODY` 2op/6ch, `W21_T11_END_BODY` 4op/11ch, `W21_T3_END_BODY` 1op/3ch.
- `.rept 256` drain (`w15_e8_owner_drain`): `1.25098 Ir/hit`, billed `dr_lo=1.254`, `dr_hi=1.257` (`+0.375` no_ls64).
- `PT_BUILD` (`kernels_pt.s`): `w21_pt_build_cost_q38_batch_asm` (18 ops, no `isqrt`/div) + `w21_pt_build_rem3_fill_ls64_asm` (`0.28125 Ir/entry`). `W21_PT16_IR=2^(B2+B1+B0-1)*(11000*2^(0.215*(66.5-p_mid))+0.8*2^(BR+1))` (`1.035x..1.54x` above C++ `sim_br_free_dag` on `s=2..34`, `lat_lll=0.07220 Ir/cell`).
- Live 260-lattice `W21_CLAT` (`v20_lat_b2.verify_w20_b2_live`, 6240 nodes, `grand_miss=0`, 216-df SE): `[41.5,66.5] 4.39894+-0.01741 -> u3=4.45116<=4.4527` (`no_ls64 5.00975`); `[41.0,66.5] 4.38244+-0.01703 -> u3=4.43352<=4.4377`; `[39.0,66.5] 4.32960+-0.01614 -> u3=4.37800<=4.3850`.
- `W21_B15_TILE8` (`kernels_pt.s`): `W21_T8F`/`W21_T8R`, `1.5173<=1.53=W21_B15_BLD` (`no_ls64 2.354<=2.36`).
- W20 non-B2: `W20_B15_UNFOLD_P2` (`cof_b15`), `W20_COF_NORM` (`pt`), `W20_COF_LEAF` (`dmr`), `W20_SCANZERO` (`cof_b15`, `W20_SZ_LT=0.197`), `W20_S4_PP3_P2` (`s4`, `SIEVE_HIT_W2_W20=7.05`).

## 3. Ledger (exact / declared log2)
Per-cell: `5.017810` (`lat_b2=3.187927`,`rep_lo=0.985606`,`cof=0.545466`,`scan_zero=0.226609`,`lat_lll=0.072202`).
`collection`:72.648885416/72.6488854165 | `chi_setup`:35.712287620/35.712287621 | `la`:65.687808559/65.687808560 | `gen`:60.482086209/60.482086210 | `lists`:67.297146562/67.297146562 | `two_logs`:68.491631564/68.491631564 | `canon`:49.993460901/49.993460901 | `sm`:60.373263664/60.373263664 | `misc`:61.964452509/61.964452510 | `fb`:61.263527894/61.263527894 | `split`:63.920480558/63.920480559 | `gtree`:60.146938103/60.146938104 | `log_reconstruct`:46.085551284/46.085551285 | `cert`:50.000001000/50.000001000 | `verify`:11.000001000/11.000001000 | `wrapper`:53.712288000/53.712288000 | `output`:11.761902223/11.761902224

## 4. Ablations & Sensitivities (`audit_bn_cm.py`)
Ablations (`log2`, delta mbit): `shipped_all_on` 71.418059127 (+0.00); `W21_UBOWL_W137_off` 71.446431072 (+28.37); `W21_DMR_SYM_2DPT_off` 71.436954285 (+18.90); `W21_B15_TILE8_off` 71.432647180 (+14.59); `W20_B15_UNFOLD_P2_off` 71.424269230 (+6.21); `W20_COF_NORM_off` 71.422928371 (+4.87); `W20_COF_LEAF_off` 71.422302394 (+4.24); `W20_S4_PP3_P2_off` 71.420054672 (+2.00); `W20_SCANZERO_off` 71.419547283 (+1.49); `ALL_W21_OFF` 71.499445255 (+81.39).
Sensitivities: `plain_dickman_rho` 71.272597 (-145.46); `de_bruijn_tighter_cap` 71.414187 (-3.87); `fb_corr_2x` 71.419330 (+1.27); `conservative_srt_030_cap` 71.424128 (+6.07); `flat_shared_arena_ref` 71.501984 (+83.92); `no_ls64_scalar` 71.533624 (+115.56); `conservative_lat_b2_plus10` 72.623468 (+1205.41).

## 5. Storage & Verifier
`stor_bound.main()`: `emitter_log2=63.570024<64.0`, `machine_total_log2=98.054420`, `list_node_log2=63.918882`.
Exact rational score cross-check (`s_den>0 and s_num*10**9==int(U['score_numerator'])*s_den`); pinned `linux/amd64` Docker (`python@sha256:2986c55feb36e6cae00fa1fefb454283e4b33f35e75ff8bdd123b134130be301`), `0 B` stderr.
