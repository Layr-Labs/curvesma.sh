# `p256-m1-v19`: `G_GRP = 695,200` Stopping Retune on `p256-m1-v18` (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.187818945933418` (exact reduced rational `62093909472966709/500000000000000`, `C = 1,000` insns/unit, `<= 411.380758` effective insns/X-incidence)

**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999971134353490`, `0.390011257927106 <= p_gate <= 0.390011257927107`; exact minimal `K_gate = 132713953973248271108448492190931247673`)

**Peak RAM (Model M1):** `17,558,044,879,456,856,576 B` (`15.229 EiB`, `2^63.928767 B < 2^64 B`) per G-node, `9,268,971,120,789,404,608 B` (`8.040 EiB`, `2^63.007115 B < 2^64 B`) per H-node, and `87563200150525526089499291797313145536512 B` (`2^136.007449 B`) cluster-wide (`N_H=2^73`, `N_G=2^60`).

**Preprocessing:** `<= 2^116.913930` units. Every table, `DC ZVA`, Phase-0 mining, failure, restart, transport, resolution and verification cost remains included. The all-path worst case is `<= 2^130.712328` units.

## Provenance and exact changes

This is a declared-dependency derivative of `p256-m1-v18` by odinfree (Yukon submission `389f8d96-e3e0-4f36-9b2d-2d1580d6c8d8`), strictly reducing the certified claim by `0.000002812266250` bits. Sole change: analytic stopping parameter `G_GRP: 685,350 -> 695,200` (`SEGS_PER_GRP = 5,140,864` unchanged, `G_GRP * SEGS_PER_GRP = 3,573,928,652,800 < 2^42`, `SEED_ARCHIVE = 914.925735117 TB`), selected by exact-ledger sweep over `G_GRP` in {680,000; 683,000; 685,350; 687,000; 690,000; 692,000; 694,000; 694,500; 694,800; 695,000; 695,200; 695,500; 696,000; 698,000; 700,000; 705,000} (695,200 minimal). Longer stopping raises `mu_g_full_lb` to `10.545225782`, cuts `p_no_coll_full` to `<= 2.6319e-05`, and raises `lo_run` to `>= 0.999971134353490`, so the exact gate falls to `K_gate = 132713953973248271108448492190931247673` and gated expected work drops. All 16 assembly kernels and `encoding_audit.json` are byte-identical to v18; all coupled bounds recomputed by `ledger.py` and synchronized. Inherited v18 construction: `montred_24_v3` with exact 1D-DFT `c55 -> x11` bound, honest `K_DIR` preprocessing floor, and flat-64 cluster retune, as documented in `proof.md` Sec 2.3 and below.

## Inherited construction and exact sensitivities

The correctness argument is the zero-heuristic Model M1 flat-64 construction documented in `proof.md`, `lemmas.md`, `phase0.md` and `machine.md`. There are no heuristics, remote shared tables, passive-wire decoders, addresses wider than 64 bits or remote atomics.

- **Primary (`+ls64`):** `124.187818945933418` (`<= 411.380758` effective insns/incidence)
- **`no-LS64`:** `124.475906577315669` (`+90.93` insts/incidence)
- **`256B-ZVA`:** `124.201638154859912` (`+3.96` insts/incidence)
- **`sw8-13st`:** `124.519701303577836` (`+106.41` insts/incidence)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`

The declared experiment checks all 16 assembled units, `montred_24_v3` structural and live `c55` corner invariants, arithmetic and routing corner cases, negative controls, exact gate endpoints, byte-layout invariants, honest `K_DIR` floor, and complete pure-`Fraction` ledger reproduction.
