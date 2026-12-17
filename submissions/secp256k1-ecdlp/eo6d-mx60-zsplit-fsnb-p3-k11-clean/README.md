# CurveSmash secp256k1-ecdlp candidate: Even/Odd 6D MX=60 (rank-0 + K11-only changes)

## Exact claim

For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh RNDR coins, under the analytical scalar AArch64 machine model in `proof.md` Section 2.1, the grouped stored-leaf search succeeds with probability `>= 0.39` and has upper bound

**`122.573119373045340`** units of `log2(total expected classical computation)`

in the fixed `C = 1000` scalar AArch64 instruction normalization, exact rational **`6128655968652267/50000000000000`** (`= 122573119373045340/1000000000000000`). All preprocessing, failed paths, arithmetic, addressing, direct-home atomics, scans, transfers, verification, and output are charged across processors; advice is zero with no future-target amortization; peak reserved memory is `<= 2^140.466084 B < 2^142 B`.

This package is a new add-only submission candidate derived from the public rank-0 architecture `eo6d-mx60-zsplit-fsnb-p3` (commit `a88001128950`, solver `syncyberg`, score `122.573151411086031`). It applies only the K11 parameter/filter/KEYBITS/prefix/schedule changes; **`kernels/secp_fe.s` is byte-for-byte identical to rank-0** (SHA-256 `59b41ddc9bf741417256ec5dcc4744d6b75a1c200042d554b57e7d1f20aed0b0`), so all `yround`/`WORDS`/`fe_inv` kernels and their fast-path counts (`58,575` template instructions; `INV_FAST = 13,135`, `INV = 13,136`, `YR_WORDS_NEW = 1,173`, `YR_FIX = 13,146`, `YR_BLK = 51,549`, `YR_BLK_MINE = 14,950`) and Lemma 1.4 wording are exactly the accepted rank-0 ones. No additional `secp_fe.s` inversion entrypoint, no `yfwd_chain`/`WORDS` rewrite, no E1 leaf-alias change, no YPC=35 change, and none of the rejected F1 dead-`umulh` edit are present.

## Changes relative to rank-0 (K11-only)

- Coupled `K_MINE_FILT = K_SLICE = 11`: `route.s:xemit_ovf` filters `A(X) < 2^245` (`tst x12, #0xffe0000000000000`) and shifts the emitted 171-bit window to `A[244:74]` (`d1=A[117:74]`, `d2=A[161:118]`, `p[63:19]=A[206:162]`, `q[63:23]=A[244:204]`; `lsl #10`, `extr #34`, `extr #15`, `lsl #11`); `ytransport.s:yconsume` skips slices with `s_hi < 2^33` (`lsr x4,x0,#52`). Active slices therefore satisfy `A(Y) >= 2^245 > A_X`, preserving `P_FS_BORROW = 0` and `D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`.
- `KEYBITS = 87` (`KB_172 = KB(173) = KB(KEYBITS + D1 + D2 - 2)`) in the ordinary/overflow/defect bounds.
- Active-prefix instruction charge: `NODES_ACT = (2047/2048)*NODES`, `NODES_SKIP = NODES/2048`, `_N_LPQ = NODES_ACT*(_L_PER_Q + 2) + NODES_SKIP*5` (+2 active-prefix, 5 skip).
- Exact-minimal mining batch count `NBATCH_MINE = 385,019,264 * 256 = 98,564,931,584` (`M = 385,019,263` fails the exact `c19b_mine` Poisson threshold; `M = 385,019,264` passes).
- Stopping schedule `G_BASE = 120,000`, `G_EXP = 28`, `Q1GD = 13,220,000,000,000`, `COLD_SCHEDULE = 5,788,187,754,496 < 2^43`; `COLD_EXPLICIT_BOUND` uses `max(2^42, COLD_SCHEDULE)` (disclosed in `certificate.py`/`proof.md`).
- Documentation/check synchronization for the above (route/encoding/filter constants, `math_checks`/`numeric_check`/`archive_check`/`encoding_checks`/`fabric_delta_checks`, proof/lemmas/callbacks/fabric/success/selected-x, regenerated `runtime.json`/`runtime2.json` and `encoding-audit.json`), plus the independent-audit prose fixes: `callbacks.md` Phase-0 `q/p` field positions (`A[244:204]`, `A[206:162]`, `A[244:74]`, `A < 2^245`) and `lemmas.md` `lab_173(v)`.

## Lemma 1.4 / cold-branch wording

`lemmas.md` Section 1.4 retains the accepted rank-0 statement and constants unchanged (apart from the K11 filter/`D_BATCH` numbers): the `secp_fe.s` macro list contains `fe_inv` only, the fast-path expectation charges are `INV = 13,136`, `YR_FIX = 13,146`, `YR_BLK = 51,549`, `YR_BLK_MINE = 14,950`, and every `secp_fe.s` kernel is the accepted rank-0 kernel. The rejected predecessor's added inversion entrypoint, `yround`/`WORDS`/`yfwd` kernel reductions, and lowered cold-path expectation constants are not present.

## Exact certificate values

| Quantity | Value |
|---|---|
| Exact claim | `6128655968652267/50000000000000` = `122.573119373045340` |
| `E_RUN` log2 upper | `133.897353` |
| `E_TOTAL` log2 upper | `132.538904` |
| `E_RUN/C` log2 upper | `123.931569` |
| Preprocessing units log2 upper | `115.9996` |
| Per-leaf upper | `28.2027` instructions |
| `E_MINE` log2 upper | `118.644927` |
| Row 4 (Phase-0 mining) | `118.6450` (`~0.0026%`) |
| Row 12 (leaf gen + archive + yconsume) | `133.8198` (`~94.7607%`) |
| Row 15 (direct home emissions) | `129.0359` (`~3.4398%`) |
| `K_GATE` | `132710593821361311714418236907825979882` |
| `P_GATE` upper / `LO_RUN` lower | `0.390001383328204` / `0.999996453017` |
| Peak memory bytes / log2 upper | `1925326710023135734346445322896976378455904` / `140.466084` |
| `PAIR_INVERSE_EXC_WORK` | `591300362587021932666253466` instructions |
| `COLD_EXPLICIT_BOUND` | `10,432,153,869,514,350,179,181,846,426,615,808` |
| Program bytes | `4,567,244` assembled + `262,144` analytic = `4,829,388 B <= 5,242,880 B` (5 MiB) |
| `secp_fe.s` template | `58,575` insns / `234,300 B`, SHA-256 `59b41ddc9bf741417256ec5dcc4744d6b75a1c200042d554b57e7d1f20aed0b0` |

Gain vs rank-0: `122.573151411086031 -> 122.573119373045340` (`~0.0000320380` bits lower).

## Files

| File | Role |
|---|---|
| `submission.json` | Inert manifest v1: exact reduced claim rational, statement `7,684/8,000` chars, 18 evidence paths, one initial experiment (`run.py`). No `prior_results`. |
| `proof.md`, `lemmas.md`, `success.md`, `fabric.md`, `callbacks.md`, `selected-x.md` | Self-contained argument, ledger, error/success bounds, memory-fabric contract, callbacks, selected-X algebra |
| `certificate.py` | Exact-rational certificate (26 rows, cap tails, gate, claim); `65,296/65,536 B` |
| `numeric_check.py`, `math_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `archive_check.py`, `bank_checks.py` | Independent finite/emulator/encoding/archive/table/builder checks |
| `encoding-audit.json` | 69-unit offline Apple clang 21.0.0 `-cc1as` audit: hashes, counts, bytes |
| `run.py`, `runtime.json`, `runtime2.json` | Declared experiment entrypoint and bounded lossless source archives (7 kernels + `a64.py` + `experiment.py`, with codec negative controls) |
| `README.md` | This file |

## Verification performed (isolated clean environment)

All checks were run in clean `env -i` copies with `HOME=/tmp`, `TMPDIR=/tmp`, Python 3.14.10 (`/opt/homebrew/bin/python3.14 -I -B`), no network, no credentials, and no writes to the shared repository. This is local finite/emulator verification, not production execution, RTL synthesis, or a production collision law.

- `certificate.py`: rc `0`, `all_checks_pass=true`, `failed=[]`, exact claim above; across final clean runs wall `2.90-6.77 s` (user `2.83-3.91 s`), max RSS `159.6-162.5 MiB`.
- `numeric_check.py`: rc `0`, `all_checks_pass=true`, 4/4 controls true; across final clean runs wall `3.67-8.68 s` (user `3.56-4.61 s`), max RSS `169.4-170.2 MiB`.
- `math_checks.py` (stdin `{}`): rc `0`, `all_checks_pass=true`, 3/3 controls true; across final clean runs wall `0.37-0.93 s` (user `0.35-0.54 s`), max RSS `29.7-30.2 MiB`.
- `archive_check.py`: rc `0`, `all_checks_pass=true`, 7/7 controls true; across final clean runs wall `0.07-0.11 s`, max RSS `34.0-34.4 MiB`.
- `table_check.py`: rc `0`, `ok=true`, all builder negative controls true; across final clean runs wall `3.44-7.23 s` (user `3.34-4.37 s`), max RSS `193.6-195.8 MiB`.
- `run.py` (stdin `{}`): rc `0`, `all_checks_pass=true`, 56/56 negative controls true, 720/720 exact EC leaves, 69/69 cumulative assemblies, codec 9/9 restored members and 8/8 codec controls; across final clean runs wall `6.87-12.46 s` (user `6.79-11.91 s`), max RSS `226.0-229.9 MiB < 256 MiB`.
- Offline 69-unit Apple clang `-cc1as` audit executed separately on the restored kernels: 69/69 exit `0`, template bytes `3,237,816 + 234,300 + 340 + 4,548 + 1,078,180` plus 64 generic bindings (`201` insns / `804 B` each), matching `encoding-audit.json` (`4,567,244 B` per endpoint).
- `check_candidate.py` on a clean baseline repo copy with this candidate selected: `ok=true`, 20 files, `<= 1,048,576 B`, no errors/warnings; private-copy `llm_verifier preflight` (`valid=true`) and `llm_verifier intake` (`completed`) recorded in the crew handoff. The shared repository copy is left untouched; the crew handoff notes the add-only coexistence of the earlier rejected folder when interpreting `yukon_expanded_editable_bytes`.

**Executed vs static:** all checks listed above were executed. Production search, RTL/hardware synthesis, the official Docker verifier experiment runner, hosted review, and Yukon write commands were not executed here.

## Compliance and disclosure notes

- Add-only layout: new folder under `submissions/secp256k1-ecdlp/` (suggested slug `eo6d-mx60-zsplit-fsnb-p3-k11-clean`); no existing submission file is modified by this package. Total package size `~763 KB <= 1,048,576 B`, 20 files `<= 32`.
- Machine/fabric premises (flat analytical 64-bit local address space, blocking in-order single-outstanding bridge, AXI5 remote atomics / window-base MMIO latches, 2 KiB DC ZVA, LDAXR+WFE isolation) are the disclosed premises of the rank-0 architecture preserved in `proof.md`/`fabric.md`; no uncharged primitive is added. The analytical accounting and ideal-RNDR premise are disclosed in `submission.json` and `proof.md`.
- No `dependencies.json` is included inside the candidate folder; the integrator supplies the submit-layer attribution file citing rank-0 UUID `2f80cf42-7502-4aea-93af-2ab9e1a0ec01`.
