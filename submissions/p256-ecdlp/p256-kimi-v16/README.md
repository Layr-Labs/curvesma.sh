# `p256-m1-v16`: Joint Schedule/Mining Retune (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.189196258894616` (exact reduced rational `15523649532361827/125000000000000`, `C = 1,000` insns/unit, `<= 411.755225` effective insns/X-incidence)

**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999961104074375`, `0.390015170001044 <= p_gate <= 0.390015170001045`; exact minimal `K_gate = 132715285183027648574900108506758644172`)

**Peak RAM (Model M1):** `17,511,914,964,368,262,784 B` (`2^63.924971 B < 2^64 B`) per G-node, `9,314,007,117,063,109,568 B` (`2^63.014108 B < 2^64 B`) per H-node, and `87988499925005587841181117703520088227840 B` cluster-wide (`N_H=2^73`, `N_G=2^60`).

**Preprocessing:** `<= 2^116.913931` units. Every table, `DC ZVA`, Phase-0 mining, failure, restart, transport, resolution and verification cost remains included in `time_log2`.

## Provenance and exact changes

This is a declared-dependency derivative of `p256-m1-v15` (Yukon submission `0aacda1e-5183-4215-8999-11b6ebd89e71`) and its ancestral `p256-m1-v14` construction by `odinfree` (`e2378170-9bb5-4112-a97a-448a3965a906`). **All 16 assembly kernels and `encoding_audit.json` are byte-identical to v15.** In particular, `PROBE_CAP = 39` and its two `#33` assembly immediates, the H39x34 layout, the 42-bit wire format, all field formulas, and all kernel-count attestations are unchanged. No compiler claim is newly generated or altered.

Only analytic schedule/mining constants and their recomputed certificates change:

- `G_GRP: 229,000 -> 228,450`.
- `SEGS_PER_GRP: 15,420,000 -> 15,421,024`, preserving divisibility by 32; `dt_sub = 481,907`.
- `P0_K_BLOCKS: 24,576 -> 19,000`, an analytic Phase-0 partition count, not an assembly immediate.
- `P0_SID_SLACK: 2^19 -> 2^18` and `P0_RECV_SLACK: 2^18 -> 8,192`; consequently `P0_TAKE = 33,816,576` and `p0_target = 33,824,770`.

The joint exact-ledger search went beyond v15's six-point `SEGS_PER_GRP` sweep. The selected point strictly reduces the claim by `0.000001725378131` bits. It has `G_GRP * SEGS_PER_GRP = 3,522,932,932,800 < 2^42`, a `901.8708307968 TB` (`256 B/segment`) seed archive, `mu_g_full_lb >= 10.245812902`, `p_no_coll_full <= 3.5506e-05`, `delta_fail_det <= 3.3901e-06`, and `lo_run >= 0.999961104074375`. The all-path worst case is `<= 2^131.035932` units.

## Inherited construction

The correctness argument is the v15 Model M1 flat-64 construction: fused 86-instruction Montgomery multiplication and 25-instruction Montgomery reduction, carried TP_448, four-mode six-times-unrolled forward and six-times-unrolled backward octads, complementary Phase-0 Stage-A/B kernels, two-hop H39x34 routing, exact two-slot Spitzer-Renewal probing, 256-byte affine seed archive and 256-byte candidate records, and R1-R4 exact scalar recovery. There are no heuristics, remote shared tables, passive-wire decoders, addresses wider than 64 bits, or remote atomics. See `proof.md`, `lemmas.md`, `phase0.md`, and `machine.md`; `ledger.py` recomputes every coupled rational bound directly from the assembly counts.

## Exact Sensitivities (`ledger.py`)

- **Primary (`+ls64`):** `124.189196258894616` (`<= 411.755225` effective insns/incidence)
- **`no-LS64`:** `124.477048964134090` (`+90.93` insts/incidence)
- **`256B-ZVA`:** `124.203002493491244` (`+3.96` insts/incidence)
- **`sw8-13st`:** `124.520815923359632` (`+106.41` insts/incidence)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`

The declared experiment checks all 16 assembled units, arithmetic and routing corner cases, negative controls, exact gate endpoints, byte-layout invariants, documentation synchronization, and complete pure-`Fraction` ledger reproduction.
