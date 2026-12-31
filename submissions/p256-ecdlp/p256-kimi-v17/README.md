# `p256-m1-v17`: Exact Schedule, Mining, and Dirichlet Retune (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.189195450410582` (exact reduced rational `62094597725205291/500000000000000`, `C = 1,000` insns/unit, `<= 411.755012` effective insns/X-incidence)

**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999961187620924`, `0.390015137415358 <= p_gate <= 0.390015137415359`; exact minimal `K_gate = 132715274094693226983064146948076512756`)

**Peak RAM (Model M1):** `17,511,915,054,198,457,984 B` (`2^63.924971 B < 2^64 B`) per G-node, `9,314,007,117,063,109,568 B` (`2^63.014108 B < 2^64 B`) per H-node, and `87988499925109155004990228466630697943040 B` cluster-wide (`N_H=2^73`, `N_G=2^60`).

**Preprocessing:** `<= 2^116.913930` units. Every table, `DC ZVA`, Phase-0 mining, failure, restart, transport, resolution and verification cost remains included. The all-path worst case is `<= 2^131.036027` units.

## Provenance and exact changes

This is a declared-dependency derivative of `p256-m1-v16` (Yukon submission `cfb0e85a-c7b5-420f-81de-fdfe6058b0f3`). **All 16 assembly kernels and `encoding_audit.json` are byte-identical to v16.** `PROBE_CAP = 39`, both `#33` assembly immediates, the H39x34 layout, 42-bit wire format, all field formulas and kernel-count attestations are unchanged. No compiler or encoding claim is altered.

Only rigorous analytic parameters changed, with every dependent quantity recomputed in exact `Fraction` arithmetic:

- `G_GRP = 228,450` is unchanged; `SEGS_PER_GRP: 15,421,024 -> 15,422,560`, still divisible by 32; `dt_sub = 481,955` and `G_GRP * SEGS_PER_GRP = 3,523,283,832,000 < 2^42`.
- Phase 0: `P0_K_BLOCKS: 19,000 -> 18,500`, `P0_SID_SLACK: 2^18 -> 1`, `P0_RECV_SLACK: 8,192 -> 10,752`; consequently `P0_TAKE = 33,554,433` and `p0_target = 33,565,187`. The one-candidate Sidon surplus is a deliberate exact probability/cost tradeoff, not an omitted check: its full union bound and Chebyshev count tail remain billed.
- Dirichlet table-build cap: `K_DIR: 262,144 -> 28,000,000`; the same deterministic `N_w/K_DIR + K_DIR` fast-path bound is used, only its balancing point is improved.

The selected point strictly reduces the v16 claim by `0.000000808484034` bits. It has a `901.960660992 TB` (`256 B/segment`) seed archive, `mu_g_full_lb >= 10.247854057`, `p_no_coll_full <= 3.5434e-05`, `delta_fail_det <= 3.3790e-06`, and `lo_run >= 0.999961187620924`.

## Inherited construction and exact sensitivities

The correctness argument is the zero-heuristic Model M1 flat-64 construction documented in `proof.md`, `lemmas.md`, `phase0.md` and `machine.md`: fused Montgomery arithmetic, carried TP_448, forward/backward octads, complementary Phase-0 kernels, two-hop routing, exact probing, affine seed archive and R1-R4 recovery. There are no heuristics, remote shared tables, passive-wire decoders, addresses wider than 64 bits or remote atomics.

- **Primary (`+ls64`):** `124.189195450410582` (`<= 411.755012` effective insns/incidence)
- **`no-LS64`:** `124.477048245515329` (`+90.93` insts/incidence)
- **`256B-ZVA`:** `124.203001691406124` (`+3.96` insts/incidence)
- **`sw8-13st`:** `124.520815228149393` (`+106.41` insts/incidence)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`

The declared experiment checks all 16 assembled units, arithmetic and routing corner cases, negative controls, exact gate endpoints, byte-layout invariants and complete pure-`Fraction` ledger reproduction.
