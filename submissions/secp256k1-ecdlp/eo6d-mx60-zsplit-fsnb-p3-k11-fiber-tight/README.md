# CurveSmash secp256k1-ecdlp candidate: Even/Odd 6D MX=60 (K11 + yround/WORDS/yfwd kernel reductions + pure-certificate tightening)

## Exact claim

For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh RNDR coins, under the analytical scalar AArch64 machine model in `proof.md` Section 2.1, the grouped stored-leaf search succeeds with probability `>= 0.39` and has upper bound

**`122.573090287339536`** units of `log2(total expected classical computation)`

in the fixed `C = 1000` scalar AArch64 instruction normalization, exact rational **`7660818142958721/62500000000000`** (equal to `122573090287339536/1000000000000000`). All preprocessing, failed paths, arithmetic, addressing, direct-home atomics, scans, transfers, verification, and output are charged across processors; advice is zero with no future-target amortization; peak reserved memory is `<= 2^140.466084 B < 2^142 B`.

This package is a new add-only submission candidate built on the accepted fiber-proof candidate (`C1-fiber-max-fix`, claim `122.573109996304269`), which derives from the public rank-0 architecture `eo6d-mx60-zsplit-fsnb-p3` (commit `a88001128950`, solver `syncyberg`, score `122.573151411086031`). Relative to rank-0 it retains the K11 parameter/filter/KEYBITS candidate and the accepted `secp_fe.s` kernel reductions, and adds only sound pure-certificate tightening: certificate/check/proof arithmetic and its dependent synchronization; no kernel byte, archive, or `encoding-audit.json` member changes. It does **not** include any E1 leaf-alias change, any YPC=35 change, or the rejected F1 dead-`umulh` edit.

## What changed relative to the K11 parent and rank-0

### K11 parameter/search changes (retained)

- `K_MINE_FILT = K_SLICE = 11`, active-prefix `+2` instruction charge (`NODES_ACT = (2047/2048)*NODES`, `NODES_SKIP = NODES/2048`), and the emitted 171-bit window shifted to `A[244:74]` in `route.s` (`d1=A[117:74]`, `d2=A[161:118]`, `p[63:19]=A[206:162]`, `q[63:23]=A[244:204]`; filter `A < 2^245`). `P_FS_BORROW = 0`, `D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`.
- `KEYBITS = 87`; `KB_172 = KB(173) = KB(KEYBITS + D1 + D2 - 2)` across the ordinary/overflow/defect bounds.
- Exact-minimal mining batch count `NBATCH_MINE = 385,019,264 * 256 = 98,564,931,584` (the `M-1` candidate fails the exact `c19b_mine` Poisson threshold; `M = 385,019,264` passes).
- Stopping scheduling `G_BASE = 120,000`, `G_EXP = 28`, `Q1GD = 13,220,000,000,000` with `COLD_SCHEDULE = 5,788,187,754,496`.
- No YPC=35: the 33-round/17-step chain structure and `2^44 * L_CHAIN < 2^63` wrap-free archive invariant are preserved unchanged.

### Kernel reductions in `secp_fe.s` (retained unchanged from the accepted fiber base)

1. **`yround`/`WORDS`/`fe_inv_y` reductions:** `fe_inv_y` (270-intermediate addition chain with caller-provided `x4`/`(SQ_T0_BASE, SQ_T2_BASE)` state) used by `yround`; shared `OFFS_K6_A3/A4/A5` base calculations; `YALLOC_B_BODY` mask removal (`23 -> 22` instructions); `wordsm_sub_body` immediate add; rewritten/inlined `ybwd_chain_m` with shared-base folds. Measured producer macros: `full_words_insns = 1166`, `yr_fix = 13,141`, `yr_blk = 51,290`, `yr_blk_mine = 14,474`; certificate expectation constants are `YR_FIX = 13,142`, `YR_BLK = 51,291`, `YR_BLK_MINE = 14,475` (`+1` cold-path bounds). `INV_FAST = 13,135`, `INV = 13,136` and the `+1` expectation constants are justified by the rigorous composed-fiber/bounded-density bounds `E_INV_COLD_UB = 4.668255e-7 < 1` and `E_YR_COLD_UB = 7.463495e-4 < 1` (Lemma 1.4, `D_BLK=264`, exact site counts and gcd sums verified in `math_checks.py` and `certificate.py`); `W_DET_MAX` uses the sound static all-slow-path ceilings `INV_MAX = 14,210`, `YR_FIX_MAX = 14,220`, `YR_BLK_MAX = 56,722` (`10 + 2,047 + 54,665`), `YR_BLK_MINE_MAX = 17,779` (`10 + 2,047 + 15,722`). These ceilings and Lemma 1.4's cold-branch proof remain byte-preserved.
2. **Hot-path `WORDS_LIVE` cut:** compacted hot `WORDS_LIVE` while preserving all 38 live `Y_VIEW` lines, `C7` pointer line, self-pointers, `5x A^6`, and inline `EXPAND_K6_INPLACE`.
3. **`yfwd_chain` post-index/pointer rewrite:** `YFWD_STEP` advances a single post-indexed step pointer `x23` by 64 bytes per step instead of materializing per-step offset macro arguments; hoisted `(x26,x27)`/`(x20,x21)` state and exact outputs are unchanged.

**Rejected and not included:** the proposed F1 deletion of `umulh x3,x15,x4` in `SQR_TBL_NC_BODY_H` is invalid because `C0 = 2^32 + 977` and `T3*C0` exceeds `2^64`; it was reverted and `bank_checks.py` fails on the deletion. E1 leaf-alias, YPC=35, and selected-X `P_BAD_X` tightening are also not included.

### Pure-certificate tightening relative to the accepted fiber base (no kernel/archive change)

- **Exact WLT window and SQ_TBL counts:** replaced the loose `w*C0*ceil(p/2^(64l))` residue-window bound by `(w-1)*C0*ceil(p/2^(64l))+C0` in both `D_WLT` and `_wlt_p`; replaced `SQ_M2_ADD_BAD = 12*2^193/(r-1)` by exact `6*(2^26-1)*(2^26)*(2^140)/(r-1)` and `SQ_FOLD_BAD` by `12*(3*C0*ceil(p/2^64)+C0)/(r-1)` (`D_WLT <= 2^-22.9804`, was `2^-22.7355`). `_M_CELL` now floors the integer lattice-point count after division by `p`.
- **Exact SHX/FDX/LKFOLD4 site and fixup bounds with published fiber weights:** `N_SHX = (C0-1)*(2^64-1)/2`; `N_TRIG_SHX = 2^128*N_SHX = (C0-1)*(2^64-1)*2^127`; `FOLD_BAD_T = (2^66-5)*C0`; `FIX_FOLD_T = ((2^66-5)*2^128+1)*C0`; `FIX_LK7_T = (13*2^192+1)*C0` (from the exact FDX/LKFOLD4 analyses in `lemmas.md` and the C1 error-bound/tightening handoffs). `SITES`/`FIXUPS` charge the published exact aggregate fiber weights `2730 = 30*1 + 30*36 + 30*36 + 90*6` (SHX) and `380 = 10*1 + 10*1 + 10*36` (FDX), with `10*L_CHAIN` BLK sites at fiber `36` (`D_SITES <= 2^-129.5056`). `g_def` charges the direct origin union `NODES*q1p*(D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_WRAP_CHAIN + D_YGEN)`; `D_BATCH` includes `256*CH*D_YGEN` and strict `D_WRAP_CHAIN` slack so `D_eff < D_BATCH`.
- **`GEN_MUL = 674,608`:** the `math_checks.py` envelope `35,840 + 64*(6,144+512+2,560+64) + 2,560 + 30,000 + 4,096 + 8,192 = 674,608` (previously charged with slack at `912,688`) is now the charged `GEN_MUL` in every affected row; `GEN_MINE_Y` and `GEN_MINE_Y_MAX` drop the redundant `+CHAIN_ADD` that `callbacks.md` already marked unused budget (the three scalar calls and 17-add table remain covered by `CHAIN_SET = 2*GEN_MUL + 17*CHAIN_ADD` plus `GEN_MUL`). This lowers Rows 2, 4, 13, 17, 21, and 22.
- **Per-chain pair-inverse union bound:** `PAIR_INVERSE_ALL = NODES*Q1GD*D_PAIR_INVERSE_CHAIN` replaces the over-scaled `NODES*Q1GD*CHK*D_PAIR_INVERSE` (each of the `NODES*Q1GD` chains has per-chain budget `D_PAIR_INVERSE_CHAIN`; `CHK*D_PAIR_INVERSE >= D_PAIR_INVERSE_CHAIN`), lowering Row 17 `PAIR_INVERSE_EXC_WORK` to `73,910,148,712,318,041,854,815,030`.
- **Tighter deterministic table-builder bounds:** static CFG counting gives slow rows `<= 2*s + 2*n/K`, segments `<= 3*s + 2*n/K`, overhead `<= 819*s + 524*n/K`, so `tbld_p1_dir_pp/pm` charges `<= 160 + (20481/2048 + 524/K + 819*K^2/n)*n` (previously `720/K + 1050*K^2/n`), and `tbld_sq_m0` charges the exact `25/8` insns/row (previously `4`). `table_check.py` is updated to assert the new form; `numeric_check.py` independently reproduces all new exact values; `math_checks.py` checks the tight `D_SITES`/`D_BATCH`/`E_FIX` identities and `GEN_MUL` envelope.
- **Excluded levers (documented):** beta-table-opt S7 (requires a kernel/archive change and separate clang audit; not applied), inv-cold `CHK_eff` (not adapted; conflicts with the deterministic Lemma 1.4 accounting), BARRIER `max`-drop (`2^12*ALLN`/*T_SQ_BARRIER/T_BUILD_BARRIER use `3864*S` without max; conditional in audit and not proved), and exact-rational-rounding (nil beyond the above). The bounded-density Lemma 1.4 cold-branch proof and deterministic `YR_*_MAX` ceilings are preserved unchanged.

## Exact certificate values

| Quantity | Value |
|---|---|
| Exact claim | `7660818142958721/62500000000000` = `122.573090287339536` |
| `E_RUN` log2 upper | `133.897324` |
| `E_TOTAL` log2 upper | `132.538875` |
| `E_RUN/C` log2 upper | `123.931540` |
| Preprocessing units log2 upper | `115.9969` |
| Per-leaf upper | `28.2021` instructions |
| `E_MINE` log2 upper | `118.546187` |
| Row 4 (Phase-0 mining) | `118.5462` (`~0.0024%`) |
| Row 8 (table construction) | `124.8058` (`~0.1833%`) |
| Row 12 (leaf gen + archive + yconsume) | `133.8198` (`~94.7618%`) |
| Row 15 (direct home emissions) | `129.0359` (`~3.4399%`) |
| `K_GATE` | `132710547345927856565243953178697332946` |
| `P_GATE` upper / `LO_RUN` lower | `0.390001246749180` / `0.999996803217` |
| Peak memory bytes / log2 upper | `1925326710023135734346445322896976378455904` / `140.466084` |
| `PAIR_INVERSE_EXC_WORK` | `73910148712318041854815030` instructions |
| `GEN_MUL` / `CHAIN_SET` | `674,608` / `1,765,461` |
| `D_WLT` log2 upper | `-22.9804` |
| `D_SITES` / `D_BATCH` log2 upper | `-129.5056` / `-127.5056` |
| Program bytes | `4,575,480` assembled + `262,144` analytic = `4,837,624 B <= 5,242,880 B` (5 MiB) |
| `secp_fe.s` template | `60,634` insns / `242,536 B`, SHA-256 `7c945591925cd3e1ff728f8e605d932d4c387dca3ac0e2539d225dc4c01bd9d8` |

Approximate gains: `122.573151411086031 -> 122.573090287339536` (`~0.0000611237` bits below rank-0), `122.573119373045340 -> 122.573090287339536` (`~0.0000290857` bits below K11), and `122.573109996304269 -> 122.573090287339536` (`~0.0000197090` bits below the accepted fiber base).

## Files

| File | Role |
|---|---|
| `submission.json` | Inert manifest v1: exact claim rational, statement `7,922/8,000` chars, 18 evidence paths, one initial experiment (`run.py`). No `prior_results`. |
| `proof.md`, `lemmas.md`, `success.md`, `fabric.md`, `callbacks.md`, `selected-x.md` | Self-contained argument, ledger, error/success bounds, memory-fabric contract, callbacks, selected-X algebra |
| `certificate.py` | Exact-rational certificate (26 rows, cap tails, gate, claim); `65,511/65,536 B` |
| `numeric_check.py`, `math_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `archive_check.py`, `bank_checks.py` | Independent finite/emulator/encoding/archive/table/builder checks |
| `encoding-audit.json` | 69-unit offline Apple clang 21.0.0 `-cc1as` audit: hashes, counts, bytes (unchanged) |
| `run.py`, `runtime.json`, `runtime2.json` | Declared experiment entrypoint and bounded lossless source archives (7 kernels + `a64.py` + `experiment.py`, with codec negative controls; unchanged) |
| `README.md` | This file |

## Verification performed (isolated clean environment)

All executed checks ran in a clean `env -i` copy with `HOME=/tmp`, `TMPDIR=/tmp`, Python 3.14.10 (`/opt/homebrew/bin/python3.14 -I -B`), no network, no credentials, and no writes to the shared repository. This is local finite/emulator verification, not production execution, RTL synthesis, or a production collision law.

- `certificate.py`: rc `0`, `all_checks_pass=true`, `failed=[]`, exact claim above; clean-run sample wall `2.13 s` (user `2.08 s`, sys `0.02 s`), max RSS `169,345,024 B`.
- `numeric_check.py`: rc `0`, `all_checks_pass=true` (4/4 controls); clean-run sample wall `2.34 s` (user `2.32 s`, sys `0.02 s`), max RSS `176,865,280 B`.
- `math_checks.py` (stdin `{}`): rc `0`, `all_checks_pass=true` (3/3 controls); clean-run sample wall `0.26 s` (user `0.25 s`, sys `0.00 s`), max RSS `32,309,248 B`.
- `archive_check.py` (hash-verified decoded runtime tree): rc `0`, `all_checks_pass=true`, 7/7 archive/encoding controls true; clean-run sample wall `0.04 s` (user `0.03 s`, sys `0.00 s`), max RSS `35,766,272 B`.
- `table_check.py` (hash-verified decoded runtime tree): rc `0`, `ok=true`, 2/2 negative controls true; clean-run sample wall `2.34 s` (user `2.31 s`, sys `0.01 s`), max RSS `199,917,568 B`.
- `run.py` (stdin `{}`): rc `0`, `all_checks_pass=true`, 56/56 negative controls true, 69/69 cumulative assemblies (Apple clang 21.0.0 audit matches `encoding-audit.json`: leaf `809,454`, secp_fe `60,634`, pointer_init `85`, ystage+ytransport `1,137`, generic+route `269,545`; subtotal `1,140,855` insns = `4,563,420 B`, plus 64 generic bindings), 720/720 exact EC leaves, 360/360 strict builder-to-reader round-trip, codec 9/9 restored members and 8/8 codec controls; clean-run sample wall `6.75 s` (user `6.70 s`, sys `0.03 s`, internal `6.619 s`), max RSS `237,109,248 B` (`226.1 MiB`).
- Final private-copy `check_candidate.py` (`ok=true`, 20 files, `777,216 B`, expanded editable `788,764 B`), `scripts/run_experiments.sh --preflight-only` (`valid=true`, 20 files), and `llm_verifier intake` (`completed`, 20 files) results and exact SHA-256 bindings are recorded in the crew handoff `CHECK_RESULTS.md`.

**Executed vs static:** all checks listed above were executed. The assembly audit inside `run.py` verifies hashes/counts against `encoding-audit.json` without invoking clang; no kernel bytes changed from the accepted fiber base, so the 69-unit offline clang audit in `encoding-audit.json` remains unchanged. Production search, RTL/hardware synthesis, and the official verifier's hosted environment were not executed here.

## Compliance and disclosure notes

- Add-only layout: this folder is intended as a new folder under `submissions/secp256k1-ecdlp/` (suggested slug `eo6d-mx60-zsplit-fsnb-p3-fiber-cert-combine`); no existing submission file is modified by this package. 20 files `<= 32`, total `<= 1,048,576 B`.
- Machine/fabric premises (flat analytical 64-bit local address space, blocking in-order single-outstanding bridge, AXI5 remote atomics / window-base MMIO latches, 2 KiB DC ZVA, LDAXR+WFE isolation) are the disclosed premises of the rank-0/K11 architecture and are preserved in `proof.md`/`fabric.md`; no uncharged primitive is added. The analytical accounting and ideal-RNDR premise are disclosed in `submission.json` and `proof.md`.
- Known non-material audit nit retained from K11: `certificate.py` `W_DET_MAX` uses `NODES*q*_L_PER_Q_MAX` without separately adding active-prefix terms; the active-prefix `+2` and skip `5` terms are charged in Row 12 (`_N_LPQ`), and the omitted term is `~2/q` relative to exception slack and does not affect the claim or checks.
- No `dependencies.json` is included inside the candidate folder; the integrator supplies the submit-layer attribution file citing rank-0 UUID `2f80cf42-7502-4aea-93af-2ab9e1a0ec01` and the K11/fiber handoffs.
