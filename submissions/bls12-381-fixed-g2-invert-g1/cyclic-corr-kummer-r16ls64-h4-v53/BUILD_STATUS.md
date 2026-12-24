# v51b BUILD STATUS: COMPLETE, post-t1sq-FAIL fixes (self-consistent; ready for t1sq re-audit; NOT submitted)

Claimed score: 85.384133 (UB 85.383133, C=20000), +1e-3 b reserve, -120.419 mbit vs v50 (85.504552/88.826480) and GoJackzi.

All 3 t1sq BLOCKERS + 3 MAJORS + 2 MINORS fixed and verified in-package:
- B1: proof.md Sec 6.2 rows regenerated from the fused ledger (sum == total_ir); evidence.py row-sum check.
- B2: ntt61_tw_local_ls64.s (4 symbols, x27=inv_q) audited by arm64_kernel_audit.py (51 kernels / 8 .s);
  delete/nop/corrupt all make evidence.py exit non-zero.
- B3: chained_ntt.py shipped + invoked by evidence.py; REAL radix-8 chaining (N=512=[8,8,8], 2048=[16,16,8])
  + R16 (256,4096) + Bailey 2D; bit-exact vs pure Python; inter-stage |x|/q ~2.013 < 2.1.
- M1 proof prose (Option A direction, fused bottom, -120.419 mbit, 53/8 counts); M2 note 7.3 KB;
  M3 structural prologue cross-check (billed 0.720% >= measured 190-Ir/call structural 0.718%).

Verify: printf '{"quick": true, "mode": "default"}' | python3 -I -B evidence.py  -> exit 0, all_ok=true.
refute_gate.py PASS; tamper_suite.py 15/15 fail-closed. No stale v51-clean values. repo/ untouched.
