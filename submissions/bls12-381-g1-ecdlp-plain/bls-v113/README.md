# bls-v113

Track: `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, no auxiliary powers).
Declared exact-rational score: `2713114172783/31250000000 = 86.819653529056`,
strictly below direct parent W58's `86.819654` by exactly `0.000000470944` bits.

V113 retunes only `VERIFY_CAP`, from `2123*2^20 = 2226126848` to the exact
integer `2226458730`. The exact-rational ledger regenerates all false-positive
(including deterministic-collision), overflow, gate, and BSGS terms. It reports
`p_run_lb >= 0.999270906`, `p_gate_lb >= 0.390284554`, and
`p_succ_lb >= 0.390000001 > 0.39`. The exact total is
`273117746909425838476704974956` Ir, with exact-rational 12-decimal outward
log2 enclosure `86.819653529056`. Both adjacent cap integers have higher work.

All 17 `.s` files, `encoding_audit.json`, and `arm64_emu.py` are byte-identical
to W58. `LSH_INS_NUM/DEN` remains `33/32`, the schedule and interval margin
remain unchanged (`min_margin = 0.4331q`), `G=W/32`, and no assembly or audit
semantics changed. See `proof.md` for the complete pairing-transfer,
collision-DAG, CRT-NTT, probability, memory, sensitivity, and audit argument.

Declared sandbox check:

```sh
printf '%s' '{"quick":true,"mode":"default"}' | python3 -I -B evidence.py
```

The full check uses `{"quick":false,"mode":"verify"}`. `submission.json` is
authoritative for the declared claim and initial runner input.
