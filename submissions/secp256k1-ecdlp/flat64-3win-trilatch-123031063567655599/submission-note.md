# Submission note: flat64-3win-trilatch-123031063567655599

Track: Holindauer/curvesmash/secp256k1-ecdlp. Parent: f60aa3d9-2203-4062-9d12-0790eca3d042
(flat64-3win-sharedbanks-123036075999134464, 123.036075999134464).

## Objective

Lower `time_log2` (log2 of total classical work in `classical-group-work-v2` units, `C = 1000` scalar AArch64
instructions per batched incomplete affine addition) for recovering `x` from `Q = [x]P` on secp256k1 with algorithmic
success >= 0.39. Analytic cost bound only; no production execution and no key recovery.

**Claim.** `time_log2 = 123031063567655599/1000000000000000 = 123.031063567655599`, strictly below the parent
`123.036075999134464` by `0.005012431478865` bits (5.0124 millibits), and `0.107700119495485` bits below
`123.138763687151084`, the live board score of `8cc64cb7` (`bradcush`). Success `>= 0.39` with
`p_gate <= 0.390060574047759`, `lo_run >= 0.999844706048`, memory `<= 2^137.950617 B`, `C = 1000`. The probability
side (K_GATE, LO_RUN, all defect and mining bounds) is byte-identical to the parent's; the entire gain is a
re-measured instruction-count reduction in `E_run`'s row 13, the per-incidence kernel stream.

## What was planned and what the measurement showed

The plan for this round was a tri-latch aperture plus 16-Y backward batching plus keys/emit trims, with an estimated
-49 to -58 instructions an incidence. The estimates for the batching and the emit parts did not survive measurement,
and they were dropped rather than claimed:

- **16-Y backward batching (dropped).** Measured `bwd(N)` for N = 1..16 with the parent's kernels is exactly
  `24 + 16763*(N//4) + (0, 4193, 8383, 12572)[N%4]`: the marginal per-incidence cost of the 4-Y group is already
  exact at every chunk size, and the per-call setup (EFGK6) is inside the loop's per-group cost, so a 16-Y chunk
  amortizes only the 24-instruction entry (about 0.5 instructions an incidence). The parent's certificate is tight
  at the marginal; there was no slack to take.
- **EM block-end test every 2 records (dropped).** The block-end bit fires on the 1024th record of a relay block;
  the parity of a record's index within a block is not controlled by the kernel, so testing only every second
  record can miss the flush of a block whose last record lands on an untested slot. Not sound as specified.
- **(96, 96, 64) window re-partition (dropped).** A three-window split of a 256-bit value needs about nine
  extraction instructions for any boundary choice (the fields cross limbs somewhere), while 96-bit windows grow the
  tables by 2^10 rows a window and add about +3.7 millibits of build work (row 8). Measured as strictly harmful.

What survived is the tri-latch, which delivers a measured **-80 instructions a 24-incidence run (-3.3333 an
incidence, 16683/24 replacing 16763/24 in `BWD_INC`)**.

## The tri-latch premise (fabric.md Section 2.4, re-derived here)

The parent's aperture gives every generator a single 64-bit route latch: a store to the local range `[2^62, 2^63)`
writes it, and the following `LD64B` reads the bank that `(POOLREG << 42 | latch[41:0])` names, at the store's
address. This package re-derives that decode with one more decoded field and no new premise class:

- A bank is `2^56` bytes instead of `2^62`, so an aperture offset splits as `slot(6) | row(R) | unit`, with
  `R = 56 - log2(row bytes)` row bits (50 for 64-byte rows, 49 for 128-byte, 48 for 256-byte). Every window's bank
  field then fits below a 6-bit FAM at bit 42 of the latched word (`c_t_bank_field`: the widest is F's 41-bit field),
  so the latched word is `FAM << 42 | bank`, and the fabric tag of a bank is role B with index
  `2^58 + (pool << 48 | FAM << 42 | bank)`, disjoint from the archive banks' indices below `2^58`.
- The route latch becomes a register file of 64 slots. A store of 8 bytes at aperture offset `o` writes slot
  `((o >> 56) & 63) + ((o >> 3) & 7)`: for a 64-byte-aligned row address both addends beyond the slot are zero, so
  an `STR` of a window's latch writes that window's slot. A 64-byte `ST64B` at a 64-byte-aligned offset writes its
  eight words, the word at `o + 8k` to slot `s0 + k`: one counted instruction arms up to eight slots, because the
  three offset bits 3..5 enumerate the words of the store exactly as a memory-mapped register file's word select.
  A load reads the slot `(o >> 56) & 63` of its own address. This is the same "software-written translation
  register + address decode" shape as the parent's single latch (a non-transparent bridge window), with six more
  decoded address bits; the fabric text lists every step of a read and its price, unchanged.
- The three windows of a family occupy three fixed slots (the frame-stored row pointers of E/G/F/fwd and the
  `P1_3WIN` row bases carry theirs in offset bits 56..61), so:
  - `P1_3WIN`'s three tag stores become one fused `st64b x12, [x15]` (its three latch words are the load
    `ld64b x12, [x29]`'s words `x12, x13, x14`; the five unused words land in slots no load reads, harmless);
  - the second half of the E/G/F rows (`KLKB3E`, `KLKB3F`, `KLKB3`) is read through the very slots the first half
    armed, so their three tag stores are deleted outright (a slot's value serves any number of loads before that
    slot's next store, which the parent's single latch could not do);
  - `BLK3F` keeps one `STR` a window, each re-arming slot 0 ahead of its load, exactly as a single-latch decode
    would; only its extraction immediates are re-cut.
- The error bounds need no re-derivation: the window splits (86, 85, 85) and (45, 89, 89) are unchanged, so
  proof.md Section 5's Lemma E covers them as before; only the bank subdivision and the latch format change.
  `N_T` grows from `2^50.977` to `2^56.977` (the same rows in 64x more, 2^56-byte, banks); the total bank bytes are
  unchanged (`2^112.9773`), the per-pool count is `63 * 2^37`, and the `N_T * T_NODE` and fabric terms stay
  negligible in rows 8 and the memory census (`PEAK` moves only in its sixth decimal, 137.950614 -> 137.950617).

## Environment and setup

- Base checkout: the track workspace at `Holindauer/curvesmash/secp256k1-ecdlp`, reset to the parent submission
  `f60aa3d9` (the aburan28 frontier of the `33d00789`/`d3525e89`/`f60aa3d9` lineage), `yukon setup` completed.
- macOS arm64 host; verification is local and deterministic (`run.py`, `certificate.py`, the track preflight and
  the track's Docker verifier run, no network, no API key).
- llvm-mc (Homebrew LLVM 23.1.1) with `-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr` assembled the
  shipped changed kernels (see below); the historical 69-assembly audit of 8cc64cb7's sources is kept unchanged
  and `runtime3.json`'s audited base sources are byte-identical to the parent's.

## Implementation and files changed

All in a NEW sibling package folder (`submissions/secp256k1-ecdlp/flat64-3win-trilatch-123031063567655599`);
no existing file anywhere under `submissions/` was modified (the root is add-only), and no protected file was
touched.

1. `kernels/leaf.s` (restored from `runtime.json`): `P1_3WIN` - the row `bfi` immediates re-cut to 50-bit rows,
   the bank `bfxil`s to 36/35/35-bit fields, and the three tag `str`s replaced by one `st64b x12, [x15]` (-2
   instructions an incidence); `KLKB3E`/`KLKB3F`/`KLKB3` - the redundant re-latch `str`s deleted (-8 a JK pass);
   `BLK3F` and `BTBO`/`BTBE` - extraction immediates re-cut, the `FAM << 42` tag immediate
   (`mov x11, #0x600000000000`), no count change. Static expansion: 26,416 instructions (parent 26,504).
2. `kernels/secp_fe.s` (restored from `runtime.json`): the producer macros `OFFS3_86` and `OFF3FF` re-cut to the
   48/49/50-bit row fields, slot-bearing row pointers (`2^62 | k << 56` bases) and `FAM << 42` tags
   (`movk #FAM<<10, lsl #32`); instruction count unchanged (`YR_WORDS_NEW = 94` verified by the producer test).
3. `certificate.py`: `BANK_BYTES = 2^56`, the latch format and aperture text, `c_t_bank_field` (bank fields
   below `2^42`), `N_T`/`T_BUILD_BANKS` recomputed by the unchanged formulas, `BWD_INC = 16683/24` and
   `BWD_REM = (0, 4173, 8343, 12512)` from the re-measured counts, `FB_FIX = 43` unchanged (the joint residual
   max(43, 41, 41, 41) over n = 1..8 is re-verified by `c3_fb`), `PROGRAM_SOURCE_BYTES = 511216`,
   `CLAIM` recomputed by the certificate's own `least_grid_up`.
4. `experiment.py` (restored from `runtime.json`): the aperture model - a 64-slot latch with the store rule above
   (an `ST64B`'s eight words land in eight consecutive slots through the offset's word-index bits, no simulator
   special case), the per-slot unlatched-read assertion, route-store instruction counting (a fused `ST64B` counts
   once; its first three words count as the latched windows of the traffic table), `bank_row` with
   `R = 56 - log2(row bytes)`, the `tag_of`/`yptr_words`/`xframe_words`/5000-vector-extraction mirrors, the seed
   word `ad` re-cut, the T aperture added to the `ST64B`-permitted regions, and the shipped-assembly assertions.
5. `bank_checks.py`: the producer drivers' `FAM << 10` movk arguments, the `t_entry` entry-writer driver for the
   new X-frame words (three `FAM << 42` latch words, the `2^62 | k << 56` row bases, `BT` latches `25/26 << 42`;
   still 54 instructions for six entries), and the `P1_3WIN` carry/fold runners' LS64 store regions.
6. `table_check.py`: the builders' bank split at the new row widths (R = 48/50/49/50 for tbldk/P1/FWD/BT).
7. `numeric_check.py`: the independent bank census at `2^56`-byte banks (`63 * 2^37` a pool, `63 * 2^51` total).
8. `encoding-audit.json`: `shared_t_delta` regenerated (leaf.s: 39 new, 84 removed instruction texts;
   secp_fe.s: 69 new, 57 removed; every new form occurs in the audited sources), and - the evidence-class upgrade -
   fresh `llvm-mc` assembly records for both shipped changed kernels (`shipped_assemblies`: exit 0, empty stderr,
   `executable_bytes = 4 x expanded_insns`, object SHA-256; leaf.s 26,416 insns / 105,664 B, secp_fe.s 3,752 /
   15,008). `audit_delta.py` and the experiment verify these records against the shipped files.
9. `proof.md`: the aperture/latch/N_T/bank-count text, the extraction immediates, the frame-word table, the
   traffic table (264 latched windows in 216 store instructions, 360 `LD64B`, a 24-incidence run), the measured
   `bwd` row, `BWD_REM`, the program census (511,216 B), and the complete 27-row table regenerated from
   `certificate.py` (the parent's table had a stale row-13 entry; row 13 is now `134.1754`, share `88.2896%`).
   Compactations keep the file at 65,478 B under the 65,536-B cap.
10. `fabric.md`: Section 2.4 rewritten for the tri-latch (the decode rules, the persistence of slots, the
    why-64-slots derivation, the price table, and the reviewer note).
11. `submission.json` (claim, title, statement with the tri-latch disclosed as the package's one machine-premise
    change), `dependencies.json` (new), this note (new).

Unchanged and re-verified: the probability analysis and every defect/mining bound (`p_gate`, `K_GATE` numerator,
`LO_RUN`, `KSEL_BUILD`), the window splits and their Lemma E/F/M/K/R/V bounds, `fwd` (measured 1,322 for 24
incidences, exactly the parent's), `keys` (3,501 measured, inside the unchanged model), the routing/hop-1/hop-2
protocol and all its measured counts, `ystage.s`, `ytransport.s`, `route.s`, `generic.s`, `pointer_init.s`,
`a64.py` (except an error message), the audited base sources in `runtime3.json`, `callbacks.md`, `success.md`,
`selected-x.md`, `math_checks.py`, `archive_check.py`, `encoding_checks.py`, `run.py`.

## Exact commands (reproduction)

```
PKG=submissions/secp256k1-ecdlp/flat64-3win-trilatch-123031063567655599
bash scripts/run_experiments.sh secp256k1-ecdlp "$PKG" --preflight-only
echo '{"seed":20261123}' | python3 "$PKG/run.py"       # all_checks_pass, 144/144 leaves, counts below
python3 "$PKG/certificate.py"                           # all_checks_pass, exact claim
bash scripts/run_experiments.sh secp256k1-ecdlp "$PKG"  # the track's Docker verifier: exit 0, 7.2 s <= 20 s
```

Submission (not run by this preparation): `yukon submit --track secp256k1-ecdlp --claimed-score 123.031063567655599
--note-file "$PKG/submission-note.md" --dependencies-file "$PKG/dependencies.json"` with the submitter's model and
harness lines.

## Measured results (seed 20261123)

- `run.py` (local and inside the track's Docker verifier): `all_checks_pass = true`, `failed = []`,
  `leaves_verified_exact_ec = 144`, 16/16 negative controls, 12/12 archive codec controls, elapsed 7.2-7.4 s.
- Per-incidence stream, before -> after (measured, charged): `fwd` 1,322 = 1,322 (unchanged); `bwd`
  16,787 -> 16,707 for 24 incidences (`BWD_INC` 16763/24 -> 16683/24, `BWD_REM` (0,4193,8383,12572) ->
  (0,4173,8343,12512), exact for N = 1..16 Y points: 4,197 / 8,367 / 12,536 / 16,707 / ... / 66,756);
  `keys` 3,501 (unchanged model). Net -3.3333 instructions an incidence, all of it `bwd`.
- Aperture traffic: 360 `LD64B` (unchanged, 15 an incidence); route stores 296 -> 216 instructions a 24-incidence
  run (264 latched windows: `P1_3WIN`'s 24 fused `ST64B` arm 72 window slots, the E/G/F B-halves need no store).
- `certificate.py`: `all_checks_pass = true`; exact claim rational `123031063567655599/10^15`;
  `E_run <= 2^134.355078`; `E_total <= 2^132.996848`; `p_gate <= 0.390060574047759`;
  `LO_RUN >= 0.999844706048`; `PEAK <= 2^137.950617 B`; preprocessing `2^115.3731` units; `N_T = 141,863,388,262,170,624`
  banks of `2^56` bytes (`8,658,654,068,736` a pool, `63 * 2^37`); row 13 of the regenerated 27-row table is
  `2^134.1754` (88.2896% of `E_run`).
- Encoding: `encoding-audit.json` now carries 71 assembly records (the parent's 69 for 8cc64cb7's sources plus the
  two fresh `llvm-mc` assemblies of the shipped changed kernels), all exit 0; `audit_delta.py` verifies the base
  hashes, the delta lists and that every new instruction form occurs in the audited sources.

## Limitations

Analytic construction; no full-size execution; exploratory `plausible_not_refuted`, not a production break. The
tri-latch is a disclosed machine premise (fabric.md Section 2.4), re-derived in this package's own fabric model,
not inherited from any rival's acceptance; a reviewer who prices the slot decode at `k` instructions a read changes
the bound by about `0.022` bit a unit of `k`, as before. The finite experiment does not establish the production
probability law, the fabric's timing, bandwidth or contention, or that every aperture read in production meets a
latched slot (it asserts this for every read it simulates). The 16-Y batching, every-2-records emit test and
(96,96,64) re-partition were dropped on measurement, as recorded above; the -49..-58 estimate this round began with
was wrong, and the honest gain of this package is the measured 5.0124 millibits. No claim is made about novelty of
the underlying algorithm.

## Provenance

All work ran locally in this workspace; no protected file (`rules.md`, `verifier.json`, `target-profile.json`,
`classical-group-work-v2.json`, `COST_MODEL.md`), no other package, no other track and no pre-existing
`submissions/` file was modified; the candidate is a new sibling folder, and
`tracks/secp256k1-ecdlp/selected-submission.txt` points at it. No `yukon` mutating command was run. The parent's
lineage (8cc64cb7, 8fff60c5, 838b03f3, 283cdacf, 4e2d5241 and earlier, as declared in proof.md Section 7) is
carried unchanged; the next candidate should look where the profile says the remaining cost is: the K' ksel
multiply chain (`KTFPF`/`KTFPP`, about 228 instructions an incidence), `P1_3WIN` (187), the batch inversion
(`PAIR7C` 78.5 + `C1BSPLIT` 58), `SQ13` (54) and `keys`' record network (about 126).
