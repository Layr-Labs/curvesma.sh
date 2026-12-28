# V23 exact cost ledger (standalone derivation)

**Status:** clean-room corrected submission candidate; exact Fraction/Decimal arithmetic outside Lean; conservative upper bound.

## Parameters

- `K=12`, `N1=2^30`, `N2=856104967040627`, `P_len=6*8^16=1688849860263936`, `d=K*N1*N2=11030828506147952605003776`, `D_SURV=10428843987682818244214784`, `D_INS=11080646736912994384478208`, `N_ntt=K*N1*P_len=21760664753063325144711168`, `P_proc=2^32`.
- 15 NTT primes `c_s=[298,292,272,271,251,248,238,226,222,220,367,497,521,563,623]`, product log2 `883.49` > exact integer correlation bound `d*(p-1)^2 <2^845.20`; exact CRT reconstruction then `C_j=S_j mod p`.
- `leaf=11909` proven deterministic worst-case, `cyclo=5335`, `kcm=2326`, `field=394`, guard `+108`, `eta=0` unconditional.
- `FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960`, `FWD_EXTRA=14869003399710776682770595840`, `INV_EXTRA=14683289110184881520679321600`; `R_stage=547902770291322035/17592186044416`, `R8_max=118287/64`, `fwd12=53/3`, `inv12=65/3`.
- `crt_exact_reconstruct=(eF+eM)*D_SURV*1000 Ir`; routing `bpc_route=(eF+eM)*15*N_ntt*(1365/32)` Ir (`20 Ir/elem/hop *2 hops *273/256 framing`, all15 primes/full padded N); `prologues=eF*fwd_pro+eM*inv_pro`; `bsgs_step=255*(cyclo+field)+255*(leaf+field)=4598160 Ir`.
- Geometry uses 256 Ir/row for KCM2326/cyclo5118 rows (`geom_actual_build=17331160550003768097889058816`); NTT tablebuild per node `674333622776949580` Ir, pairs `39406496739490760`, `table_pair_rate=33716681138847479/1970324836974538`, cold ungated `cold_raw=20634313205477413157951602588`; barriers `5153960755200000`.

## Formula and exact values

For eta=0, `v10_primary.py` yields exact weights `eF`, `eM`, `eConj=8`, `ePrior`, `tail_sum`. Runtime buckets:
`inv_ntt=eM*INV_IR`, `fwd_ntt=eF*FWD_IR`, `fwd_leaf=N_orb*((2+2*tail_sum)*(3*leaf+1841)+sqr_weight*(cyclo+94)+mul_weight*(leaf+94)+eF*2326)`, `crt_exact_reconstruct=(eF+eM)*D_SURV*1000`, `crt10_tab5=eM*D_SURV*(425/8)`, `shard_route=eM*D_INS*(35/2)`, `bpc_route=(eF+eM)*15*N_ntt*(1365/32)`, `chain_hash=eM*14*D_INS+ePrior*scan_rate`, `prologues=eF*fwd_pro+eM*inv_pro`, `aux_stream=0`, `bsgs_var=bsgs_step*2^72`.
`T0=ceil(p_gate*(sum_runtime+bsgs_var)+builds+barriers+per_node_table+setup_ir+16)+extra_root_ir=2031571443685014638154846081546`; uniform8x gives `T=8*T0=16252571549480117105238768652368`; exact 200-digit outward UB `92.71465466225887478008263980372920745107766033069497810467397393355839607962882394742302112106847134771195806895862015984083449267558869841502161969169384884795262717365517220394063399557521515982142143`; claim `92714655/1000000=92.714655`.
Components pre-safety: `{"aux_stream": 0, "bpc_route": 284579409182696717457528519671, "bsgs_var": 8472333395191965211886430138, "ceil_reconcile": -5, "chain_hash": 3465853249407234881612778162, "cold_preproc_and_table": 20634313205477413157951602588, "crt10_tab5": 7593596864722647486307743167, "crt_exact_reconstruct": 213154032747505609535329500650, "fwd_leaf": 136613928732337362454116926950, "fwd_ntt": 405130514365616977774403322727, "inv_ntt": 949175000553651203989729508579, "prologues": 94702485754579585572038686, "setup_and_extra": 200000124, "shard_route": 2657758902652926620207710109}`; reconcile `-5`; sum==T0.
Memory: per-node `14,688,736,157,313,887,824 B` (`2^63.671345`, `<2^64`), global `63,087,641,415,235,859,410,692,603,904 B` (`2^95.671345`, `<=2^100`), including per-node NTT `630,503,947,831,852,160 B`, KCM `720,575,940,379,541,504 B`, cyclo `432,345,564,227,796,992 B`.

## Labels

Exact arithmetic/hash/static-scan replay is PROVEN outside Lean at tested/emulated scope; production P_len extrapolation, virtual per-node table row-build rates, analytic overflow/routing models and emulator timing are CONDITIONAL/model-relative; no Lean/BLS/security/full-curve/`<=2^60` claim. 8x uniform multiplier is an explicit conservative upper-bound conversion covering LS64 at8 Ir and emulator uncertainty.
