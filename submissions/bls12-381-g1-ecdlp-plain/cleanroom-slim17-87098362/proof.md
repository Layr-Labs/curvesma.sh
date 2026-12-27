# Slim17 clean-room FINAL CANDIDATE package (conditional; final independent re-audit PASS-with-defects, SUBMISSION-READY: YES)

**Status:** FINAL CLEAN-ROOM CANDIDATE (conditional/model-relative; final independent re-audit **PASS-with-defects, SUBMISSION-READY: YES**). Original clean-room code and payload; MIT for own code, Apache-2.0 only for challenge materials. No v80/v76 code or assembly copied. Original technical content was independently audited in `cr-final-package-audit` (`reports/cr-final-package-audit.md` sha256 `3e0b9fbe374eb991ff2e976b4b2e85fc44d52e5c0e0368bfdd6fb3b3c10a3444`): PASS-with-defects on technical content (fresh regen byte-identical, verifier 63/63, assembly 17/17 functions + 15/15 rodata labels, 0 x18, canonical guard, exact ledger replay). That audit's metadata/documentation defects D1 stale NOTICE, D2 stale status/integration text, D3 avg pin and D5 KCM-bound / NTT 64-byte ABI disclosures were fixed in the finalized copy and independently re-audited fresh-copy in `cr-final-package-reaudit` (`reports/cr-final-package-reaudit.md` sha256 `8cc25940caf892ab35e488591e33f0b429de594d3c1e2eae9f03a5723cc083a8`): **PASS-with-defects, SUBMISSION-READY: YES**, verifier 66/66, fresh-copy hashes, all six evidence modes, assembly/guard/ledger replay, non-blocking upstream D4 and minor m1-m3 documented. No external submission.

## Result (honest model-relative candidate score)

Track **bls12-381-g1-ecdlp-plain**, **C_ref=2000**, attack stack **V65 full42 / pool2 cheap coordinates + modA + opt9 + emit25**, 56-stage hazard transfer, canonical `<p` guarded API.

- **Declared candidate Claim:** **<= 87.098362** (reduced rational `43549181/500000`; exact UB `87.098361150408541361250389658247263939741581541991452757013874381983464034481999982415565645449180922724756225464188806309678375199194263956`).
- **Rates (measured clean-room artifacts; original technical PASS audited, finalized revision independently re-audited PASS-with-defects / SUBMISSION-READY: YES):** raw leaf17-shave **14486** (321-vec avg 14271.5333->14272; adv67 14483) + API root guard typical **108** (boundary **326**) = primary max; x18-free cyclo17-shave **7178** (standard 5-vector max 7148; extra GT_frob2 vector 7178 used as conservative max; avg 7097.0); x18-free KCM17 centered **4516** conservative observed max from cr-integrate18 157-vector sweep (base-5 max 4434; designated y=(P-1,0,..) 4440; adversarial29 max 4501 incl y_all_Pm1; KCM worst-case branch bound UNPROVEN; margin crosses zero ~KCM 4688 Ir). Exact total_ir = **331321237737741197154767482120**. `cr-integrate18` final report/ledger18 exists and matches: `reports/cr-integrate18.md 8befd8baca8c7c90a95e5e719be24030d1dfd43da864cd4be6867db9604b971e`, `ledger18.json 9ba8f7bec8378b903d193d7286a3744a36bdaad82e10738c125738bca0e494b1`, `ledger18.py dfe162b017a9f01e6217e52a334aef04d0a695a31a1673cee2302d0bda460bfd`; primary total_ir/claim match exactly. Public best anchor (11877/5369/3065, public NTT schedule) = total_ir 330709886756219094292969048097, exact UB 87.095696643416768406116..., claim **87095697**. Gap vs top exact UB 87.100177332802 = **-1.816182 mbit** (model-relative; **public/top-score acceptance NOT claimed**).
- **Model:** candidate_v2 full42/V65 + modA(1015/634)+opt9+emit25; field394; NTT17 exact tag-aware schedule substitution (generic 6058/3 per 256e = 2019.3333, untw 2625/2 per 256e = 1312.5); refined preproc pin scaling raw leaf rate; API root guard charged once per job (0 internal); eta=497/500 CONDITIONAL empirical. Avg row uses integrate18 final leaf321 avg 14272 / cyclo8 avg 7097 / KCM base-5 avg 4368 (raw 4367.8; adversarial29 avg 4412.52 disclosed) -> total_ir 330255765637901878836468861792 / claim 87093715, matching the `ledger18.json` candidate_avg row (and `ledger18.out` `primary_avg`) exactly.
- **Sensitivity rows:** theta/ladder below. Public NTT public schedule row is the exact anchor; top v80 public claim 87.100178 is not an external submission claim.

## Exact ledger rows (Fraction/Decimal outside Lean)

| row | total_ir | exact UB (truncated) | claim_c6 |
|---|---:|---:|---:|
| public_best_anchor | 330709886756219094292969048097 | 87.095696643416768406116... | 87095697 |
| candidate_max_api_guard_eta994 | 331321237737741197154767482120 | 87.098361150408541361250... | 87098362 |
| candidate_max_boundary_guard_eta994 | 331321237737741197154767482338 | 87.098361150408541361250... | 87098362 |
| candidate_avg_api_guard_eta994 | 330255765637901878836468861792 | 87.093714215476451902886... | 87093715 |
| candidate_eta990 | 331756953513037843124943543631 | 87.100257171381717650534... | 87100258 |
| candidate_eta985 | 332305137852887479685913220118 | 87.102639066142831499440... | 87102640 |
| candidate_zero_hsc | 1167124207980720095938240507953 | 88.915016666022346715542... | 88915017 |

Hazard/probability/RAM/preproc pins: `p_run_floor9=0.999468508`, `p_gate_floor9=0.390207393`, `p_succ_floor9=0.390000001` (>0.39), `K_gate=0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9` minimal; peak node `2^63.515011` B, global `2^95.515011` B; refined preproc run over 2000 `78.893303` and total over 2000 `79.475078` (pinned baseline check `2^78.838351` retained in ledger_prob). H-SC eta=497/500 CONDITIONAL; ladder eta=.990 claim 87100258, eta=.985 87102640, zero-HSC 88915017. No top-score/public acceptance/BLS/security/`<=2^60` claim.

## KCM bound and NTT 64-byte alignment ABI disclosures

- **KCM worst-case branch bound UNPROVEN:** primary max uses observed max 4516 over 157 adversarial/random y vectors (base-5 max 4434; designated y=(P-1,0,..) 4440; adversarial29 max 4501). The ~1.816 mbit margin to top exact UB crosses zero near KCM ~4688 Ir; no exhaustive upper-bound proof.
- **NTT 64-byte alignment ABI:** NTT17 `radix8_e6_*` kernels require a 64-byte-aligned in-place buffer in x0 and a 64-byte-aligned twiddle-table block in x3 (`ld64b` reads a 64B block). This 64-byte twiddle-table alignment ABI is an explicit precondition, also stated in `ntt_e6.s` comments and `kernels.json` (`ntt_abi`).

## Canonical `<p` guard API and x18 status

Contract: every Fp coordinate is 6 little-endian u64 limbs (48 B), `0 <= x < P`. `canon_guard.py` implements exact 6-limb subtraction-chain semantics `canon_check_limbs(coords,ncoords) -> 0/1`; guarded wrappers return status in x0, and on rejection inner kernel is not called and output is untouched. Accepted wrapper costs: leaf 24 coords **255 Ir**, cyclo/wsd6/kcm 12 coords **133 Ir**; standalone `13*n+9`; first-coord rejection 18 Ir. API-root guard charged +108 typical / +326 boundary Ir per job (per-call costs disclosed separately). Wrappers included: **leaf16_eval5_red384_w48_g, cyclo16_sqr_w48_g, wsd16_kummer_w48_g, kcm16_wsd6_cmq_w48_g** in `canon_guard_wrap.s` plus `canon_check_w8`; machine bytes match cr-integrate17 clean-room wrappers. **no x18:** payload assembly has 0 explicit x18 register lines, built object disassembly has 0 x18 lines, and 0 LS64 blocks touch x18 (1378 LS64 instructions scanned).

## Payload (clean-room extraction only; no v80/v76 imports/asm)

- leaf production W48 symbol `leaf16_eval5_red384_w48` (inlined helpers; 1/1 function verified machine-byte-identical to cr-leaf17-shave pinned source) in `leaf_payload_01.s..06.s`;
- x18-free KCM/WSD production symbols `kcm16_wsd6_cmq_w48`, `wsd16_kummer_w48` (2/2 functions verified) in `kcm_payload_01.s..03.s`;
- x18-free cyclo production symbol `cyclo16_sqr_w48` + c17 helpers (`lz_l6_mul12_c17{,_ls64,_sa,_sa_ls64}`) (5/5 functions verified) in `cyclo_payload_01.s..02.s`;
- NTT17 production symbols `radix8_e6_fwd`, `radix8_e6_inv`, `radix8_e6_untw_fwd`, `radix8_e6_untw_inv` in `ntt_e6.s`, compacted with `.macro/.rept` expanding to byte-identical `.text` for all four (verified); 64-byte buffer/twiddle-table alignment ABI disclosed above;
- `rodata_gen.py` emits exact `.rodata` tables needed by those symbols at package build time (15 labels matched quad-for-quad to pinned leaf17/kcm17/cyclo17 sources; includes `.Llz_negH = 2^384 - HALF_P`);
- uncompressed package is <=32 ASCII files, max file <=65536 B, total <=1 MiB (<=960000 B self target); build: `python3 -I -B rodata_gen.py > rodata.S; cat leaf_payload_*.s kcm_payload_*.s cyclo_payload_*.s ntt_e6.s canon_guard_wrap.s rodata.S > slim_kernels.S; aarch64-linux-gnu-as -o slim_kernels.o slim_kernels.S`.

## Schema/verifier/provenance/limits

`submission.json` is in intake limits but excluded from claim.evidence (evidence=`proof.md` only). `evidence.py` validates schema/limits/ASCII/files/encoding hashes/guard/ledger/payload/x18; `verify_package.py` runs standalone checks + negative mutations. Hashes in `kernels.json`, `NOTICE`, `encoding_audit.json`. Read history: own clean-room reports/artifacts only; v80 schema/behavior reference only. Technical payload bytes are preserved from the audited original package copy; only metadata/docs/status/avg-pin/verifier-token updates were applied in `cr-final-package-finalize`.

## Residuals / limits (do not overclaim)

1. **Audit status:** original technical content independent audit PASS-with-defects in reports/cr-final-package-audit.md; metadata/doc defects D1/D2/D3/D5 fixed and finalized revision independently re-audited PASS-with-defects / SUBMISSION-READY: YES in reports/cr-final-package-reaudit.md (sha256 8cc25940caf892ab35e488591e33f0b429de594d3c1e2eae9f03a5723cc083a8); non-blocking upstream D4 and minor m1-m3 remain as documented; no external submission.
2. **KCM bound:** KCM worst-case branch bound UNPROVEN; observed max 4516 over 157 y vectors; margin crosses zero ~KCM 4688 Ir.
3. **Model/ledger residuals:** NTT17 exact tag-aware schedule substitution and refined preproc pin are CONDITIONAL/model-relative; H-SC eta=497/500 CONDITIONAL; public profile/acceptance UNVERIFIED. LS64/w48 counts are instruction-faithful emulation/static (no hardware timing).
4. **Guard/domain/ABI residuals:** guard enforces canonical `<p` inputs only; cyclo16_sqr_w48 retains host-only Phi12 domain precondition; NTT17 requires 64-byte-aligned buffer and twiddle table; outside-domain behavior unchanged.
5. **Rate-pin provenance:** primary/avg pins match cr-integrate18 final report/ledger18 (ledger18.json 9ba8f7bec8378b903d193d7286a3744a36bdaad82e10738c125738bca0e494b1); package independently recomputes exact rows; conservative observed KCM max 4516 kept.
6. **Candidate score:** model-relative FINAL CLEAN-ROOM CANDIDATE exact UB 87.098361150408541361250... vs top exact UB 87.100177332802 (-1.816182 mbit); no public/top-score/BLS/security/`<=2^60`/external submission claim.
