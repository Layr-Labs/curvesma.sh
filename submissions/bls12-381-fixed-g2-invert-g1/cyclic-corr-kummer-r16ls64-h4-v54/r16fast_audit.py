"""v51 self-contained audit of the Wave-2 tightened non-local R16 fast kernels
(_ntt61_r16_ct_soa8_fast_ls64_asm, _ntt61_r16_gs_soa8_fast_ls64_asm) that the ledger
bills on the forward GS-DIF (1842 Ir/block) and inverse CT-DIT (1762 Ir/block) non-local
NTT layers in place of v50's R4 (265 Ir/block). These are the audited lycurgus/t17j
kernels, carried verbatim as a 2-symbol subset file so the package bills nothing it does
not also run and bound.

Guarantees asserted here (all via the shared arm64_emu.py ScalarArm64Emu, ZERO Python
shims inside the kernels):
  1. Static scalar audit: parse_and_audit_scalar_asm raises on any x18/w18, NEON/SIMD/FP/
     SVE opcode, SP<64B misalignment, or ls64 Rt/base-overlap violation. A clean parse ==
     0 x18, 0 FP/SIMD/SVE, 64B SP, ls64 Rt in {x0,x8,x20}.
  2. Dynamic bit-exactness + DFT identity + bounds across ALL 14 signed-61-bit p3 primes x
     all 8 SoA lanes x all R16 output arms, at adversarial +-q/+-2q/+-3q/0/q-1 edges
     (run_fast raises on any mismatch), PLUS the fast round trip GS(shrink(CT(x))) = 16 x.
  3. Measured per-block Ir <= the exact ledger budget (CT 1762, GS 1842), and the proven
     peak stays strictly below the binding-prime int64 ceiling (2^63/q = 4.0514q at c=337),
     with the fast GS output closed inside the (-0.26q, +1.26q) reduction contract.
"""
from __future__ import annotations

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from arm64_emu import parse_and_audit_scalar_asm
from ledger import PROF_LS64
from test_ntt61_fast import run_fast
from test_ntt61_v51 import Harness

_ASM = "ntt61_v51_r16fast_ls64.s"
CT = "_ntt61_r16_ct_soa8_fast_ls64_asm"
GS = "_ntt61_r16_gs_soa8_fast_ls64_asm"
_INT64_CEIL_Q = 4.0514          # 2^63 / q at binding prime c = 337 (smallest top-14 p3 prime)
_GS_CONTRACT_Q = 1.26           # fast GS asymmetric output contract upper edge


def verify_r16_fast_kernels() -> dict:
    path = os.path.join(_DIR, _ASM)
    # (1) Static scalar audit (raises on any disallowed opcode / SP<16B / bad ls64 Rt / mid-func align).
    insns, labels = parse_and_audit_scalar_asm(path)
    # Explicit reserved-platform-register scan: parse_and_audit's GPR regex admits x18/w18, so scan the
    # comment-stripped source for ANY x18/w18 token and reject (kills a `mov x18, x0` tamper injection).
    import re as _re
    for _raw in open(path, "r", encoding="utf-8").read().splitlines():
        _code = _re.sub(r"(//|;).*", "", _raw)
        if _re.search(r"\b[wx]18\b", _code):
            raise AssertionError(f"forbidden platform register x18/w18 in {_ASM}: {_raw.strip()!r}")
    globals_ = sorted(lb for lb in labels if lb.startswith("_"))
    assert globals_ == sorted((CT, GS)), f"unexpected/incomplete global symbol set: {globals_}"

    # (2) + (3) Dynamic bit-exact / bounds / per-block Ir measurement (raises on any mismatch).
    h = Harness([path])
    res = run_fast(h, 16, False)

    ct_ir = res[CT]["ir_per_block"]
    gs_ir = res[GS]["ir_per_block"]
    ct_budget = PROF_LS64.ir_r16ct_fast_per512es     # 1762
    gs_budget = PROF_LS64.ir_r16gs_fast_per512es     # 1842
    assert ct_ir <= ct_budget, f"R16 CT fast {ct_ir} > ledger budget {ct_budget}"
    assert gs_ir <= gs_budget, f"R16 GS fast {gs_ir} > ledger budget {gs_budget}"
    # Peaks strictly below the int64 ceiling; GS output inside its reduction contract.
    assert res[CT]["peak_q"] < _INT64_CEIL_Q, f"CT peak {res[CT]['peak_q']} >= int64 ceiling"
    assert res[GS]["peak_q"] < _INT64_CEIL_Q, f"GS peak {res[GS]['peak_q']} >= int64 ceiling"
    assert res[GS]["out_q"] <= _GS_CONTRACT_Q, f"GS out {res[GS]['out_q']} leaves (-0.26q,1.26q)"

    all_ok = (
        globals_ == sorted((CT, GS))
        and ct_ir <= ct_budget and gs_ir <= gs_budget
        and res[CT]["peak_q"] < _INT64_CEIL_Q and res[GS]["peak_q"] < _INT64_CEIL_Q
        and res[GS]["out_q"] <= _GS_CONTRACT_Q
    )
    return {
        "r16_fast_static_scalar_audit_clean": True,          # parse_and_audit_scalar_asm did not raise
        "r16_fast_symbols": globals_,
        "r16_fast_insn_count": len(insns),
        "r16_ct_fast_ir_per_block": ct_ir,
        "r16_gs_fast_ir_per_block": gs_ir,
        "r16_ct_fast_budget": ct_budget,
        "r16_gs_fast_budget": gs_budget,
        "r16_ct_fast_peak_q": round(res[CT]["peak_q"], 6),
        "r16_gs_fast_peak_q": round(res[GS]["peak_q"], 6),
        "r16_gs_fast_out_q": round(res[GS]["out_q"], 6),
        "r16_fast_within_budget_and_bitexact": bool(all_ok),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_r16_fast_kernels(), indent=2, sort_keys=True))
