# CurveSmash secp256k1-ecdlp candidate: Even/Odd 6D MX=60 (rank-0 + K11 deterministic ledger + own-call FDX1 two-branch envelope)

## Exact claim

For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh RNDR coins, under the analytical scalar AArch64 machine model in `proof.md` Section 2.1, the grouped stored-leaf search succeeds with probability `>= 0.39` and has upper bound

**`122.572878374738162`** units of `log2(total expected classical computation)`

in the fixed `C = 1000` scalar AArch64 instruction normalization, exact rational **`61286439187369081/500000000000000`** (`= 61286439187369081/500000000000000`). All preprocessing, failed paths, arithmetic, addressing, direct-home atomics, scans, transfers, verification, and output are charged across processors; advice is zero with no future-target amortization; peak reserved memory is `<= 2^140.466084 B < 2^142 B`.

This package is a new add-only submission candidate derived from the public rank-0 architecture `eo6d-mx60-zsplit-fsnb-p3` (commit `a88001128950`, solver `syncyberg`, score `122.573151411086031`). It applies the K11 deterministic-ledger parameter/filter/KEYBITS/prefix/schedule changes plus one leaf-local own-call uncheck: the first `FDX_B` on `inv(Q_h)` in `PAIR7C`/`PAIR7C_I`/`PAIR7C_I_R2_TAIL` becomes unchecked `FDX_UB` (`BWD_BASE_2Y = 78,829`, `BWD_BASE_1Y = 39,416`, saving 20/2Y), repaired soundly by the schedule-independent two-branch envelope `M_env` (`WLT[9] = (36, 2^66 + 1, 2)`) and the corrected 8-regime Lemma V/Bombieri 2-drop strata; **`kernels/secp_fe.s` expands byte-for-byte identically to the accepted rank-0 executable assembly** (raw-source SHA-256 `089853412e70b5286892022cefaec2797dbd6b1b5c660b183a9ed2852a62b55c`; only inherited instruction-count comments were corrected to the full-width ranges in `lemmas.md`/`proof.md`), so all `yround`/`WORDS`/`fe_inv` kernels remain the accepted rank-0 kernel (`58,575` template instructions; hot-path measurements `INV_FAST = 13,135`, `YR_WORDS_NEW = 1,173`, `YR_FIX_FAST = 13,145`, `YR_BLK_FAST = 51,548`, `YR_BLK_MINE_FAST = 14,949`). The work ledger now charges deterministic all-branch static ceilings (`INV = INV_MAX = 14,210`, `YR_FIX = YR_FIX_MAX = 14,220`, `YR_BLK = YR_BLK_MAX = 56,584`, `YR_BLK_MINE = YR_BLK_MINE_MAX = 18,254`), and Lemma 1.4 is rewritten accordingly; full-width exact kernel ranges and the canonical reviewer/max `fe_mul_r_nc` witness operands are checked by `bank_checks.py`. No additional `secp_fe.s` inversion entrypoint, no `yfwd_chain`/`WORDS` rewrite, no E1 leaf-alias change, no YPC=35 change, and none of the rejected F1 dead-`umulh` edit are present.

## Additional further-opt changes relative to accepted r4

- Exact WLT residue windows for `WLT` entries with `w <= 2^66` (entries `0..8`), retaining the conservative `(2^66 + 1)C0` envelope for `WLT[9]`; exact `SQ_M2_ADD_BAD = 6*(2^26 - 1)*2^26*2^140/(r - 1)` and `SQ_FOLD_BAD = 12*(3*C0*cd(p, 2^64) + C0)/(r - 1)`.
- `kernels/leaf.s` 31-instruction middle-`m` `SQ_TBL` satisfies the clean-path identity `2^-116*z^2 mod p` **only on clean (carry-free) executions** (`c1 = c2 = 0`); its rare bit-255 add carry (`adc x6,x15,xzr`, `SQ_M2_ADD_BAD`) and final 1-limb fold (`madd x15,x7,x0,x20`, `SQ_FOLD_BAD`) drops (`c1, c2 in {0,1}`) produce exact outputs `2^-116*z^2 - c1*2^256 - c2*2^64 mod p` (congruence verified by `bank_checks.py`, with nonzero `sq_tbl_drop_hits`), which are **not claimed to satisfy the clean-path identity** and are charged in `SQ_M2_ADD_BAD`/`SQ_FOLD_BAD` and the Lemma V WLT/defect perturbation inventory (`4` SQ shifts per leaf within the `384` charged modes).
- Exact SHX/FDX trigger residue counts `N_SHX = (C0 - 1)*(2^64 - 1)/2`, `N_TRIG_SHX = 2^128*N_SHX`, `FOLD_BAD_T = (2^66 - 5)*C0`, `FIX_FOLD_T = ((2^66 - 5)*2^128 + 1)*C0`, charged in `SITES`/`FIXUPS` at the r4 lemma tight weights `3840/380/36`; `D_SITES = D_SITES_tight <= 2^-129.2519`, `D_BATCH <= 2^-127.2518`, with `g_def = NODES*q1p*(D_SITES + 6*(C0 + 1)*Q2/(r - 1) + D_PAIR_INVERSE_CHAIN + D_WRAP_CHAIN + D_YGEN)` and `PAIR_INVERSE_ALL = NODES*Q1GD*D_PAIR_INVERSE_CHAIN`.
- `GEN_MUL = 674,608` (from `912,688`), with `GEN_MINE_Y` and `GEN_MINE_Y_MAX` charging `CHAIN_SET + GEN_MUL + 3*COIN_SCALAR + 96` (the retained `+CHAIN_ADD` margin is removed; `CHAIN_ADD` remains in `CHAIN_SET` and `REQ_SERVE`).
- Table builder row bounds tightened to `524/K + 819*K^2/2^R` (from `720/K + 1050*K^2/2^R`), and `SQ_M0`/`SQ_M1` rows `25/8` (from `4`).
- `_M_CELL` floors the exact rational cell integral; stopping schedule reswept to `G_BASE = 154,500`, `G_EXP = 24`, `Q1GD = 13,390,000,000,000` (`q_g in [65,000,053, 1,718,241,539]`, `<= 26/32` active banks, `COLD_SCHEDULE = 7,452,277,866,496`, `NBAR_ALLOW = 1,403,509`).

## Changes relative to rank-0 (K11 kernels + deterministic ledger)

- Coupled `K_MINE_FILT = K_SLICE = 11`: `route.s:xemit_ovf` filters `A(X) < 2^245` (`tst x12, #0xffe0000000000000`) and shifts the emitted 171-bit window to `A[244:74]` (`d1=A[117:74]`, `d2=A[161:118]`, `p[63:19]=A[206:162]`, `q[63:23]=A[244:204]`; `lsl #10`, `extr #34`, `extr #15`, `lsl #11`); `ytransport.s:yconsume` skips slices with `s_hi < 2^33` (`lsr x4,x0,#52`). Active slices therefore satisfy `A(Y) >= 2^245 > A_X`, preserving `P_FS_BORROW = 0` and `D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`.
- `KEYBITS = 87` (`KB_172 = KB(173) = KB(KEYBITS + D1 + D2 - 2)`) in the ordinary/overflow/defect bounds.
- Own-call `FDX1` leaf patch (leaf-local, add-only): replace only the first `FDX_B` into `FDX_UB` in `PAIR7C`, `PAIR7C_I`, and `PAIR7C_I_R2_TAIL`; the second `inv_acc` `FDX_B` remains checked; all SHX fixup branches stay metered and all SHX overflow defects (including `SPLIT3_BODY` `SHX_B` on `inv(Q_h)=r_drop`) are globally excluded on both branches by charged `D_SITES`/`FIXUPS` fiber `mult=72`. Template `leaf.s` drops from `809,454` to `809,334` insns (`3,237,336 B`); total assembled program `4,566,764 B`. The old rank-0 finite-pole `(9,21)` regimes are corrected to finite pole order `5` (new `(12,24,60,72)` regimes) and new `e_Q` regimes are `(72,72,120,120)`, sum `552`; the 10 `WLT` terms + two `SQ_TBL` sites give `D_WLT <= 2^-22.6271`, `D_M = 264,960`, `D_M_MAX = 317,952`, `WLT_SYM_4Q <= 2^-12.5460`, `WLT_PAIR_COEF <= 2^-12.5433`, `DEFWLT <= 2^117.4865`. The certificate retains the conservative `30*L_CHAIN` `FDX` `FIXUPS` charge even though only `20` checked `FDX_B` sites remain executed. The two-branch SHX global exclusion gives `D_SITES <= 2^-129.2519`, `D_BATCH <= 2^-127.2518`, `d_f <= 2^-50.3889`, `glob <= 2^-27.6456`; no perturbed-SHX output enters `U_2up` or the E/O strata, and the downstream dropped-carry audit is in `success.md` Section 7.5 and `lemmas.md` Section 1.2-1.3.
- Active-prefix instruction charge: `NODES_ACT = (2047/2048)*NODES`, `NODES_SKIP = NODES/2048`, `_N_LPQ = NODES_ACT*(_L_PER_Q + 2) + NODES_SKIP*5` (+2 active-prefix, 5 skip).
- Exact-minimal mining batch count `NBATCH_MINE = 385,019,264 * 256 = 98,564,931,584` (`M = 385,019,263` fails the exact `c19b_mine` Poisson threshold; `M = 385,019,264` passes).
- Stopping schedule `G_BASE = 154,500`, `G_EXP = 24`, `Q1GD = 13,390,000,000,000`, `COLD_SCHEDULE = 7,452,277,866,496 < 2^43`; `COLD_EXPLICIT_BOUND` uses `max(2^42, COLD_SCHEDULE)` (disclosed in `certificate.py`/`proof.md`).
- Documentation/check synchronization for the above (route/encoding/filter constants, `math_checks`/`numeric_check`/`archive_check`/`encoding_checks`/`fabric_delta_checks`, proof/lemmas/callbacks/fabric/success/selected-x, regenerated `runtime.json`/`runtime2.json` and `encoding-audit.json`), plus the independent-audit prose fixes: `callbacks.md` Phase-0 `q/p` field positions (`A[244:204]`, `A[206:162]`, `A[244:74]`, `A < 2^245`) and `lemmas.md` `lab_173(v)`.

## Lemma 1.4 / cold-branch wording

`lemmas.md` Section 1.4 replaces the withdrawn cold-branch expectation charges with deterministic all-branch static ceilings (no uniform-`x` / `gcd(e,p-1)` cold-branch premise is used): every `secp_fe.s` macro is exact mod `p` on every path. Full-width joint transition analysis with exact emulator witnesses (`bank_checks.py`) gives exact reachable min..max ranges: `SQR_TBL_NC_BODY_H = 44..47` (fast `44`), `SQR_TBL_CAN_BODY_H = 46..54`, `fe_sqr_r = 49..57`, `fe_sqr_f = 53..61`, `fe_sqr1_nc_h = 45..48`, `fe_mul_r_nc = 87..101` (fast `87`; canonical reviewer operands give `99`, canonical max witness gives `101`), `P1X_Y_REG/OFF = 84..98`/`86..100`, `PAIR_MUL_Y`/`_INV`/`_A5A3 = 156..175`, `SHX_Y` paths `4/7/9`, `FDX_Y` paths `6/9/11`, `RED`/`FSUB`/`FADD`/`FADD_CAN` exact maxima `10/10/10/20`, and fixed branchless `fe_mul_f=99`, `fe_mul_ct=95`, `fe_mul_nc_ct=92`, `red_ct=9`, `fadd_ct=18`, `fsub_ct=10`. Independent-arm static longest-path expansion with the package `a64.py` macro loader (all arms counted separately, conservative) gives ceilings `WORDS_LIVE <= 1,240` (fast `1,166`), `fe_inv <= 14,208` (fast `13,135`; macro-tight ceiling `13,135 + 255*3 + 15*14 + 8 = 14,118`), `yfwd_chain <= 2,072`, `ybwd_chain <= 54,502`, `ybwd_chain_m <= 16,172` (prologue `7` + `16*963` loop + `757` tail), hence `yround` fixed ceiling `14,208 + 10 = 14,218 <= YR_FIX_MAX = 14,220`, ordinary per-chain `10 + 2,072 + 54,502 = 56,584 = YR_BLK_MAX`, mining per-chain `10 + 2,072 + 16,172 = 18,254 = YR_BLK_MINE_MAX`, and leaf `INV = INV_MAX = 14,210` (conservative static ceiling `14,208`, macro-tight `14,118`). `*_MAX` values are charged conservative ceilings, not claimed exact reachable maxima; the earlier `YR_BLK_MAX = 56,581` and `YR_BLK_MINE_MAX = 16,600` did not bound the kernel and are replaced. `certificate.py` charges `INV = 14,210`, `YR_FIX = 14,220`, `YR_BLK = 56,584`, `YR_BLK_MINE = 18,254` (equalities verified by `c_cold_deterministic`), which changes `CHUNK_FIXED` to `14,562`. The rejected predecessor's added inversion entrypoint, `yround`/`WORDS`/`yfwd` kernel reductions, lowered cold-path expectation constants, and K11+ speedups are not present.

## Exact certificate values

| Quantity | Value |
|---|---|
| Exact claim | `61286439187369081/500000000000000` = `122.572878374738162` |
| `E_RUN` log2 upper | `133.897113` |
| `E_TOTAL` log2 upper | `132.538663` |
| `E_RUN/C` log2 upper | `123.931328` |
| Preprocessing units log2 upper | `115.9988` |
| Per-leaf upper | `27.8400` instructions |
| `E_MINE` log2 upper | `118.832741` |
| Row 4 (Phase-0 mining) | `118.8328` (`~0.0029%`) |
| Row 12 (leaf gen + archive + yconsume) | `133.8196` (`~94.7638%`) |
| Row 15 (direct home emissions) | `129.0359` (`~3.4404%`) |
| `K_GATE` | `132710528895865949288734956139767690531` |
| `P_GATE` upper / `LO_RUN` lower | `0.390001192529321` / `0.999996942241` |
| Peak memory bytes / log2 upper | `1925326710027937652413132840568676378455904` / `140.466084` |
| `PAIR_INVERSE_EXC_WORK` | `75823236769878206279744289` instructions |
| `COLD_EXPLICIT_BOUND` | `10,432,153,869,514,350,179,181,846,426,615,808` |
| Program bytes | `4,566,764` assembled + `262,144` analytic = `4,828,908 B <= 5,242,880 B` (5 MiB) |
| `secp_fe.s` template | `58,575` insns / `234,300 B`, raw-source SHA-256 `089853412e70b5286892022cefaec2797dbd6b1b5c660b183a9ed2852a62b55c` (comment-only range corrections; executable expansion unchanged) |

Gain vs rank-0 published `122.573151411086031`: `122.572878374738162` is lower by `0.000273036347869` bits (beating rank-0 despite the deterministic all-branch static ceiling overhead, via the own-call FDX1 uncheck plus the sound envelope/Bombieri strata bound); gain vs live best `122.576482239344147`: `0.003603864605985` bits lower (target margin `0.003583864605985`).

## Files

| File | Role |
|---|---|
| `submission.json` | Inert manifest v1: exact reduced claim rational, statement `7,998/8,000` chars, 18 evidence paths, one initial experiment (`run.py`). No `prior_results`. |
| `proof.md`, `lemmas.md`, `success.md`, `fabric.md`, `callbacks.md`, `selected-x.md` | Self-contained argument, ledger, error/success bounds, memory-fabric contract, callbacks, selected-X algebra |
| `certificate.py` | Exact-rational certificate (26 rows, cap tails, gate, claim); `65,403/65,536 B` |
| `numeric_check.py`, `math_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `archive_check.py`, `bank_checks.py` | Independent finite/emulator/encoding/archive/table/builder checks |
| `encoding-audit.json` | 69-unit offline Apple clang 21.0.0 `-cc1as` audit: hashes, counts, bytes |
| `run.py`, `runtime.json`, `runtime2.json` | Declared experiment entrypoint and bounded lossless source archives (7 kernels + `a64.py` + `experiment.py`, with codec negative controls) |
| `README.md` | This file |

## Verification performed (isolated clean environment)

All checks were run in clean `env -i` copies with `HOME`/`TMPDIR` outside the repository, Python 3.14.10 (`/opt/homebrew/bin/python3.14 -I -B`), no network, no credentials, and no writes to the shared repository. This is local finite/emulator verification, not production execution, RTL synthesis, or a production collision law.

- `certificate.py`: rc `0`, `all_checks_pass=true`, `failed=[]`, exact claim above; clean-env wall/RSS logged in the crew handoff `validation.md`.
- `numeric_check.py`: rc `0`, `all_checks_pass=true`, 4/4 controls true; clean-env wall/RSS logged in the crew handoff `validation.md`.
- `math_checks.py` (stdin `{}`): rc `0`, `all_checks_pass=true`, 3/3 controls true; clean-env wall/RSS logged in the crew handoff `validation.md` (via `run.py`, `math_checks.check(cert)` also verifies the charged deterministic ceiling equalities `INV=INV_MAX=14,210`, `YR_FIX=YR_FIX_MAX=14,220`, `YR_BLK=YR_BLK_MAX=56,584`, `YR_BLK_MINE=YR_BLK_MINE_MAX=18,254`, and absence of the withdrawn cold expectation symbols).
- `archive_check.py`: rc `0`, `all_checks_pass=true`, 7/7 controls true; clean-env wall/RSS logged in the crew handoff `validation.md`.
- `table_check.py`: rc `0`, `ok=true`, 2/2 builder negative controls true; clean-env wall/RSS logged in the crew handoff `validation.md`.
- `run.py` (stdin `{"seed": 20261123}`): rc `0`, `all_checks_pass=true`, 56/56 negative controls true, 720/720 exact EC leaves, 69/69 cumulative assemblies, codec 9/9 restored members and 8/8 codec controls; clean-env run completed with all checks passing and max RSS below `256 MiB` (exact wall/user/RSS values recorded in the crew handoff `validation.md`).
- Offline 69-unit Apple clang `-cc1as` audit executed separately on the restored kernels: 69/69 exit `0`, template bytes `3,237,336 + 234,300 + 340 + 4,548 + 1,078,180` plus 64 generic bindings (`201` insns / `804 B` each), matching `encoding-audit.json` (`4,566,764 B` per endpoint).
- Clean baseline repo copy with this candidate selected: static package validation confirms 20 files, total `<= 1,048,576 B`, exact reduced score rational `61286439187369081/500000000000000` (decimal `122.572878374738162`), no errors/warnings; private-copy `llm_verifier preflight` (`valid=true`) and `llm_verifier intake` (`completed`) recorded in the crew handoff. The shared repository copy is left untouched; the private-copy check removed the existing `eo6d-mx60-zsplit-fsnb-p3-k11-plus` folder in temp only, and the crew handoff notes coexistence/expanded-editable bytes.

**Executed vs static:** all checks listed above were executed. Production search, RTL/hardware synthesis, the official Docker verifier experiment runner, hosted review, and Yukon write commands were not executed here.

## Compliance and disclosure notes

- Add-only layout: new folder under `submissions/secp256k1-ecdlp/` (suggested slug `eo6d-mx60-zsplit-fsnb-p3-k11-detmax-fdx1-r4-opt`); no existing submission file is modified by this package. Total package size `794,349 B` (`< 1,048,576 B`), 20 files `<= 32`.
- Machine/fabric premises (flat analytical 64-bit local address space, blocking in-order single-outstanding bridge, AXI5 remote atomics / window-base MMIO latches, 2 KiB DC ZVA, LDAXR+WFE isolation) are the disclosed premises of the rank-0 architecture preserved in `proof.md`/`fabric.md`; no uncharged primitive is added. The analytical accounting and ideal-RNDR premise are disclosed in `submission.json` and `proof.md`.
- No `dependencies.json` is included inside the candidate folder; the integrator supplies the submit-layer attribution file citing rank-0 UUID `2f80cf42-7502-4aea-93af-2ab9e1a0ec01`.
