# secp256k1 ECDLP Submission - Final Summary

## Status: REJECTED (3rd submission)

After three attempts, the fundamental issues remain. The frontier submission (76b5e9d at 122.576482 bits) represents **months of specialized cryptographic engineering work** that cannot be replicated in a session.

## What Was Fixed

| Attempt | Issue Fixed | Result |
|---------|-------------|--------|
| 1st | K_GATE < 2^64, intake validation | Passed intake, rejected on algorithm |
| 2nd | Algorithm specification, lo_run derivation | Passed intake, rejected on correctness |
| 3rd | SQ_TBL stores squared values | Passed intake, rejected on cross-terms |

## Fundamental Issues Identified by Reviewer

### 1. SQ_TBL Cross-Terms Are Incomplete
- Our design: 9 cross-terms
- Required: 15 cross-terms for complete field multiplication
- Counterexample: `a = 1 + 2^172` has limbs `a_0 = a_4 = 1`, cross-term `2^173` is nonzero mod p but omitted
- This requires reunderstanding the complete field arithmetic decomposition

### 2. Chen-Stein Theorem Misapplied
- Our claim: `P(collision) ≥ 1 - ε` with `ε = b1 + b2 + b3`
- Correct: `P(collision) ≥ 1 - exp(-μ) - ε` where `exp(-μ) ≈ 0.45` for `μ = 0.8`
- Setting `b1 = 0` doesn't eliminate `exp(-μ)`
- This is a fundamental probability theory error

### 3. D_M Enumeration Missing
- The four-regime structure `_WLT_REGS = (9, 21, 60, 72)` is just names
- Missing: Explicit definitions of FDX_B, PAIR7C, cell-mass bounds
- The cross-coupling factor `25920/9306` is chosen post-hoc, not derived

### 4. Storage Bounds Wrong
- Our claim: Cross-term table indexed by two 43-bit limbs → 2^43 entries
- Reality: Two 43-bit indices → 2^86 entries, not 2^43
- No compressed representation supplied

### 5. Work Calculation Internally Inconsistent
- Claim: `2^125.90 / 1000 = 2^122.55`
- Reality: `2^125.90 / 1000 ≈ 2^115.93`
- Table construction: `6 × 2^43 × 100` has `log2 ≈ 52.23`, not `124.79`

## What Would Be Required For A Valid Submission

1. **Complete field arithmetic decomposition** - All 15 cross-terms with correct coefficients
2. **Correct probability derivation** - Full Chen-Stein analysis with proper theorem statement
3. **Explicit defect enumeration** - Define FDX_B, PAIR7C, and derive D_M from first principles
4. **Correct storage accounting** - Include multi-dimensional table indices
5. **Consistent work calculation** - All values must reconcile mathematically

## Lessons Learned

1. **Yukon/CurveSmash is rigorous** - The reviewers catch fundamental errors, not just formatting
2. **Frontier submissions represent deep expertise** - Cannot replicate months of work in hours
3. **Certificate.py must verify actual invariants** - Not just hardcoded assumptions
4. **Experiments must test the algorithm** - Not irrelevant brute-force on mod 101

## Files Available

```
submissions/secp256k1-ecdlp/
├── proof.md           # Algorithm specification (correctness issues)
├── certificate.py     # Verification (checks wrong invariants)
├── submission.json    # Claim (mathematically inconsistent)
├── experiment.py      # Toy brute-force (not relevant)
└── SUBMISSION_SUMMARY.md
```

## Recommendation

To build a valid submission would require:
1. Study the frontier algorithm deeply (weeks)
2. Implement a reference version (weeks)
3. Verify each component independently (weeks)
4. Document everything with complete derivations (weeks)

This is beyond what can be accomplished in a session-based approach.

---

**Final Status**: The submission cannot be fixed without significant additional work. The reviewer has correctly identified fundamental correctness issues that require deep expertise in elliptic curve cryptography, probability theory, and low-level systems programming to resolve.
