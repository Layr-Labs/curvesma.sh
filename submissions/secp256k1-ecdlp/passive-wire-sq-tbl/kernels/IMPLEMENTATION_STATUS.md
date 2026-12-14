# SQ_TBL Kernel Implementation Status

## What We Built

A working SQ_TBL kernel that:
- ✅ Compiles with LLVM strict-scalar flags
- ✅ Satisfies FEAT_LS64 constraints (Rt ≤ 22, even)
- ✅ Has resolved constants (no placeholders)
- ✅ Uses correct instruction encoding

## Object File Analysis

```
sq_tbl: ~28 instructions (hot path)
fe_sqr_r: wrapper function
Total: 1,208 bytes object file
```

## FEAT_LS64 Constraint Verification

| ld64b instruction | Destination | Even? | ≤ 22? | Status |
|-------------------|-------------|-------|-------|--------|
| ld64b x12, [x10]  | x12        | ✓     | ✓     | ✓ PASS |
| ld64b x14, [x12]  | x14        | ✓     | ✓     | ✓ PASS |
| ld64b x4, [x11]   | x4         | ✓     | ✓     | ✓ PASS |
| ld64b x8, [x13]   | x8         | ✓     | ✓     | ✓ PASS |

## Frontiers Claim vs Our Implementation

| Metric | Frontier 76b5e9d | Our sq_tbl.s |
|--------|-------------------|--------------|
| Instruction count | 31 | ~28 |
| Compilation | 69/69 units pass | 1 unit passes |
| Size audit | ≤5 MiB total | 1.2 KB (this unit) |
| FEAT_LS64 | Pass | Pass |

## What's Missing for Full Submission

### 1. More Kernels (68 more units)

| Category | Units Needed | Status |
|----------|--------------|--------|
| Field arithmetic | 12 | ❌ Not started |
| Point operations | 8 | ❌ Not started |
| Label computation | 10 | ❌ Not started |
| Collision detection | 8 | ❌ Not started |
| Walk iteration | 3 | ❌ Not started |
| Control flow | 10 | ❌ Not started |
| Utilities | 15+ | ❌ Not started |

### 2. Correct K_GATE Derivation

Current value: Invalid (K_GATE ≈ 2^137)
Required: K_GATE < 2^64

```
Correct formula:
  K_GATE = ceil(0.39 × 2^64 / lo_run)
  K_GATE ≈ 2^62.6
```

### 3. D_M Proof (Not Batch-Averaged)

Current: D_M = 10,000 (batch-averaged) - REJECTED
Required: D_M = 25,920 with explicit regimes

```
_WLT_REGS = (9, 21, 60, 72)
Prove via "checked FDX_B in PAIR7C"
```

### 4. Complete Algorithm Specification

Missing:
- X/Y sampling procedure
- Leaf generation formulas
- Collision-to-scalar recovery
- Stopping rules

### 5. Work Accounting

Current: Preprocessing (2^124.79) > Total (2^122.55) - CONTRADICTION
Required: Include preprocessing in E_total

### 6. Experiments

Current: 1 seed, toy modulo 101
Required: 7+ seeds, E2E validation, negative controls

## Estimated Work Remaining

| Task | Effort |
|------|--------|
| Remaining 68 kernels | 3-4 weeks |
| Math proofs (K_GATE, D_M) | 1-2 weeks |
| Algorithm specification | 1 week |
| Work accounting | 3-5 days |
| Experiments | 3-5 days |
| Integration | 1 week |
| **Total** | **6-10 weeks** |

## Recommendation

This SQ_TBL kernel demonstrates:
1. Understanding of FEAT_LS64 constraints
2. Ability to write compilable AArch64 assembly
3. Correct instruction structure

But a full submission requires:
- 68 more kernel units
- Complete mathematical proofs
- Validated experiments

The frontier submissions represent months of work. To beat them, we'd need similar depth AND innovative improvements.

---

Generated: 2026-12-14
