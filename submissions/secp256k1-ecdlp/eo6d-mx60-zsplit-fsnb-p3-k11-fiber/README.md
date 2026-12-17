# CurveSmash secp256k1-ecdlp candidate: Even/Odd 6D MX=60 (K11 + yround/WORDS/yfwd reductions)

## Exact claim

For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh RNDR coins, under the analytical scalar AArch64 machine model in `proof.md` Section 2.1, the grouped stored-leaf search succeeds with probability `>= 0.39` and has upper bound

**`122.573109996304269`** units of `log2(total expected classical computation)`

in the fixed `C = 1000` scalar AArch64 instruction normalization, exact rational **`122573109996304269/1000000000000000`**. All preprocessing, failed paths, arithmetic, addressing, direct-home atomics, scans, transfers, verification, and output are charged across processors; advice is zero with no future-target amortization; peak reserved memory is `<= 2^140.466084 B < 2^142 B`.

This package is a new add-only submission candidate derived from the public rank-0 architecture `eo6d-mx60-zsplit-fsnb-p3` (commit `a88001128950`, solver `syncyberg`, score `122.573151411086031`). Relative to rank-0 it incorporates the K11 parameter/filter/KEYBITS candidate and a coherent set of fully validated `secp_fe.s` kernel reductions; it does **not** include any E1 leaf-alias change, any YPC=35 change, or the rejected F1 dead-`umulh` edit.

## What changed relative to the K11 parent and rank-0

### K11 parameter/search changes (retained)

- `K_MINE_FILT = K_SLICE = 11`, active-prefix `+2` instruction charge (`NODES_ACT = (2047/2048)*NODES`, `NODES_SKIP = NODES/2048`), and the emitted 171-bit window shifted to `A[244:74]` in `route.s` (`d1=A[117:74]`, `d2=A[161:118]`, `p[63:19]=A[206:162]`, `q[63:23]=A[244:204]`; filter `A < 2^245`). `P_FS_BORROW = 0`, `D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`.
- `KEYBITS = 87`; `KB_172 = KB(173) = KB(KEYBITS + D1 + D2 - 2)` across the ordinary/overflow/defect bounds.
- Exact-minimal mining batch count `NBATCH_MINE = 385,019,264 * 256 = 98,564,931,584` (the `M-1` candidate fails the exact `c19b_mine` Poisson threshold; `M = 385,019,264` passes).
- Stopping scheduling `G_BASE = 120,000`, `G_EXP = 28`, `Q1GD = 13,220,000,000,000` with `COLD_SCHEDULE = 5,788,187,754,496`.
- No YPC=35: the 33-round/17-step chain structure and `2^44 * L_CHAIN < 2^63` wrap-free archive invariant are preserved unchanged.

### Kernel reductions in `secp_fe.s` (applied together, validated)

1. **`yround`/`WORDS`/`fe_inv_y` reductions:** added `fe_inv_y` (identical 270-intermediate addition chain to `fe_inv`, with three fewer prologue/epilogue instructions and caller-provided `x4`/`(SQ_T0_BASE, SQ_T2_BASE)` state) used by `yround`; shared `OFFS_K6_A3/A4/A5` base calculations; `YALLOC_B_BODY` mask removal (`23 -> 22` instructions; valid because `0 <= k - group_first < q_g < 2^32`); `wordsm_sub_body` immediate add; rewritten/inlined `ybwd_chain_m` with shared-base folds. Measured producer macros: `full_words_insns = 1166` (down from 1,173), `yr_fix = 13,141`, `yr_blk = 51,290`, `yr_blk_mine = 14,474`; certificate expectation constants are the `+1` cold-path bounds `YR_FIX = 13,142`, `YR_BLK = 51,291`, `YR_BLK_MINE = 14,475`. `INV_FAST = 13,135`, `INV = 13,136` and the `+1` expectation constants are justified by the rigorous composed-fiber/bounded-density bounds `E_INV_COLD_UB = 4.668255e-7 < 1` and `E_YR_COLD_UB = 7.463495e-4 < 1` (Lemma 1.4, `D_BLK=264`, exact site counts and gcd sums verified in `math_checks.py` and `certificate.py`); `W_DET_MAX` uses the sound static all-slow-path ceilings `INV_MAX = 14,210`, `YR_FIX_MAX = 14,220` (`fe_inv_y`+fixed max `14,214`), `YR_BLK_MAX = 56,722` (`10 + 2,047 + 54,665`) and `YR_BLK_MINE_MAX = 17,779` (`10 + 2,047 + 15,722`).
2. **Hot-path `WORDS_LIVE` cut:** compacted the hot `WORDS_LIVE` write sequence while preserving all 38 live `Y_VIEW` lines, `C7` pointer line, self-pointers, `5x A^6`, and inline `EXPAND_K6_INPLACE`.
3. **`yfwd_chain` post-index/pointer rewrite:** `YFWD_STEP` now advances a single post-indexed step pointer `x23` by 64 bytes per step instead of materializing per-step offset macro arguments; the hoisted `(x26,x27)`/`(x20,x21)` state and exact outputs are unchanged.

**Rejected and not included:** the proposed F1 deletion of `umulh x3,x15,x4` in `SQR_TBL_NC_BODY_H` is invalid for this implementation because `C0 = 2^32 + 977` (not `977`), so `T3*C0` exceeds `2^64` and the removed `umulh` is nonzero; deleting it made `fe_sqr_r(1)` return wrong output and fail `bank_checks.py`. It was reverted completely; `secp_fe.s` retains the original `SQR_TBL_NC_BODY_H` carry sequence (`fe_sqr_r` fast 49..57, `fe_sqr_f` fast 53..61, `SQR_TBL_NC_BODY_H = 44`). The E1 leaf-alias candidate was rejected by independent audit and none of its changes are present. Selected-X `P_BAD_X` tightening was not applied (negligible score effect).

## Exact certificate values

| Quantity | Value |
|---|---|
| Exact claim | `122573109996304269/1000000000000000` = `122.573109996304269` |
| `E_RUN` log2 upper | `133.897344` |
| `E_TOTAL` log2 upper | `132.538895` |
| `E_RUN/C` log2 upper | `123.931559` |
| Preprocessing units log2 upper | `115.9994` |
| Per-leaf upper | `28.2025` instructions |
| `E_MINE` log2 upper | `118.607272` |
| Row 4 (Phase-0 mining) | `118.6073` (`~0.0025%`) |
| Row 12 (leaf gen + archive + yconsume) | `133.8198` (`~94.7607%`) |
| Row 15 (direct home emissions) | `129.0359` (`~3.4399%`) |
| `K_GATE` | `132710593821361311714418236907825979882` |
| `P_GATE` upper / `LO_RUN` lower | `0.390001383328204` / `0.999996453017` |
| Peak memory bytes / log2 upper | `1925326710023135734346445322896976378455904` / `140.466084` |
| `PAIR_INVERSE_EXC_WORK` | `591300362587021932781683104` instructions |
| Program bytes | `4,575,480` assembled + `262,144` analytic = `4,837,624 B <= 5,242,880 B` (5 MiB) |
| `secp_fe.s` template | `60,634` insns / `242,536 B`, SHA-256 `7c945591925cd3e1ff728f8e605d932d4c387dca3ac0e2539d225dc4c01bd9d8` |

Approximate gains: `122.573151411086031 -> 122.573109996304269` (`~0.0000414148` bits below rank-0), and `122.573119373045340 -> 122.573109996304269` (`~0.0000093767` bits below K11).

## Files

| File | Role |
|---|---|
| `submission.json` | Inert manifest v1: exact claim rational, statement `7,893/8,000` chars, 18 evidence paths, one initial experiment (`run.py`). No `prior_results`. |
| `proof.md`, `lemmas.md`, `success.md`, `fabric.md`, `callbacks.md`, `selected-x.md` | Self-contained argument, ledger, error/success bounds, memory-fabric contract, callbacks, selected-X algebra |
| `certificate.py` | Exact-rational certificate (26 rows, cap tails, gate, claim); `65,413/65,536 B` |
| `numeric_check.py`, `math_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `archive_check.py`, `bank_checks.py` | Independent finite/emulator/encoding/archive/table/builder checks |
| `encoding-audit.json` | 69-unit offline Apple clang 21.0.0 `-cc1as` audit: hashes, counts, bytes |
| `run.py`, `runtime.json`, `runtime2.json` | Declared experiment entrypoint and bounded lossless source archives (7 kernels + `a64.py` + `experiment.py`, with codec negative controls) |
| `README.md` | This file |

## Verification performed (isolated clean environment)

All executed checks ran in a clean `env -i` copy with `HOME=/tmp`, `TMPDIR=/tmp`, Python 3.14.10 (`/opt/homebrew/bin/python3.14 -I -B`), no network, no credentials, and no writes to the shared repository. This is local finite/emulator verification, not production execution, RTL synthesis, or a production collision law.

- `certificate.py`: rc `0`, `all_checks_pass=true`, `failed=[]`, exact claim above; clean-run sample wall `4.64 s` (user `3.63 s`, sys `0.30 s`), max RSS `171,180,032 B`.
- `numeric_check.py`: rc `0`, `all_checks_pass=true` (4/4 controls); clean-run sample wall `6.95 s` (user `4.43 s`, sys `0.63 s`), max RSS `181,927,936 B`.
- `math_checks.py` (stdin `{}`): rc `0`, `all_checks_pass=true` (3/3 controls); clean-run sample wall `1.01 s` (user `0.57 s`, sys `0.13 s`), max RSS `32,423,936 B`.
- `archive_check.py`: rc `0`, `all_checks_pass=true`, 7/7 archive/encoding controls true; clean-run sample wall `0.15 s` (user `0.09 s`, sys `0.03 s`), max RSS `36,438,016 B`.
- `table_check.py`: rc `0`, `ok=true`, 2/2 negative controls true; clean-run sample wall `6.08 s` (user `4.69 s`, sys `0.39 s`), max RSS `203,603,968 B`.
- `run.py` (stdin `{}`): rc `0`, `all_checks_pass=true`, 56/56 negative controls true, 69/69 cumulative assemblies (Apple clang 21.0.0 audit matches `encoding-audit.json`: leaf `809,454`, secp_fe `60,634`, pointer_init `85`, ystage+ytransport `1,137`, generic+route `269,545`; subtotal `1,140,855` insns = `4,563,420 B`, plus 64 generic bindings), 720/720 exact EC leaves, codec 9/9 restored members and 8/8 codec controls. Clean-run samples on this 18-core host: wall `15.15 s` (user `13.09 s`, sys `0.61 s`, internal `14.664 s`, max RSS `254,640,128 B` = `242.8 MiB`), and under high host load (load average ~22) wall `19.51 s` (user `14.07 s`, sys `1.15 s`, internal `18.898 s`, max RSS `248,807,424 B` = `237.3 MiB`). Peak RSS stayed `< 256 MiB`; the `20 s` wall margin is host-load-sensitive while user CPU is ~13-14 s.
- `check_candidate.py` (`ok=true`, 20 files, `770,432 B`), private-copy `scripts/run_experiments.sh --preflight-only` and selector preflight (`valid=true`, 20 files, submission SHA-256 recorded in the crew handoff), and private-copy `llm_verifier intake` (`completed`, 20 files) are recorded in the crew handoff `CHECK_RESULTS.md`.

**Executed vs static:** all checks listed above were executed. The assembly audit inside `run.py` verifies hashes/counts against `encoding-audit.json` without invoking clang; the 69-unit offline clang audit was executed separately during package construction (`encoding-audit.json` regenerated with actual Apple clang 21.0.0, 69/69 rc 0, `4,575,480 B` per endpoint). Production search, RTL/hardware synthesis, and the official verifier's hosted environment were not executed here.

## Compliance and disclosure notes

- Add-only layout: this folder is intended as a new folder under `submissions/secp256k1-ecdlp/` (suggested slug `eo6d-mx60-zsplit-fsnb-p3-k11-plus`); no existing submission file is modified by this package. Total package size `770,432 B <= 1,048,576 B`, 20 files `<= 32`.
- Machine/fabric premises (flat analytical 64-bit local address space, blocking in-order single-outstanding bridge, AXI5 remote atomics / window-base MMIO latches, 2 KiB DC ZVA, LDAXR+WFE isolation) are the disclosed premises of the rank-0/K11 architecture and are preserved in `proof.md`/`fabric.md`; no uncharged primitive is added. The analytical accounting and ideal-RNDR premise are disclosed in `submission.json` and `proof.md`.
- Known non-material audit nit retained from K11: `certificate.py` `W_DET_MAX` uses `NODES*q*_L_PER_Q_MAX` without separately adding active-prefix terms; the active-prefix `+2` and skip `5` terms are charged in Row 12 (`_N_LPQ`), and the omitted term is `~2/q` relative to exception slack and does not affect the claim or checks.
- No `dependencies.json` is included inside the candidate folder; the integrator supplies the submit-layer attribution file citing rank-0 UUID `2f80cf42-7502-4aea-93af-2ab9e1a0ec01` and the K11 parent handoff.
