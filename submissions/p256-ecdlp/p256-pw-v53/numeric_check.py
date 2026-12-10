"""Independent high-precision numeric cross-check of certificate.py (Decimal + exact integer bounds)."""
import math
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)


def run(cert):
    getcontext().prec = 100
    assert cert.FAILED == [], f"certificate.py failed checks: {cert.FAILED}"

    # 1. Independent high-precision log2 enclosure of E_TOTAL / C vs CLAIM
    we = Fr(cert.E_TOTAL, cert.C)
    sn = max(0, we.numerator.bit_length() - 280)
    sd = max(0, we.denominator.bit_length() - 280)
    log2_we = (Decimal(we.numerator >> sn).ln() - Decimal(we.denominator >> sd).ln()) / Decimal(2).ln() + Decimal(sn - sd)
    claim_dec = Decimal(cert.CLAIM.numerator) / Decimal(cert.CLAIM.denominator)
    diff = claim_dec - log2_we
    assert Decimal(0) <= diff < Decimal("1e-14"), f"CLAIM mismatch: diff={diff}"

    # 2. Exact gate verification: P_GATE * LO_RUN >= 39/100 and (K_GATE - 1)/2^128 * LO_RUN < 39/100
    assert cert.P_GATE == Fr(cert.K_GATE, 1 << cert.GB)
    assert cert.P_GATE * cert.LO_RUN >= Fr(39, 100)
    assert Fr(cert.K_GATE - 1, 1 << cert.GB) * cert.LO_RUN < Fr(39, 100)
    assert cert.LO_RUN >= Fr(9999, 10000)

    # 3. Exact 8-attempt RNDR rejection bound on NIST P-256
    assert cert.P_COIN_FAIL == Fr((1 << 256) - cert.r + 1, 1 << 256) ** 8
    assert cert.P_COIN_FAIL < Fr(1, 1 << 255)

    # 4. 26-row exact sum and monotonicity of survival profile
    assert len(cert.ROWS) == 26
    assert sum(cert.ROWS) == cert.E_RUN
    assert all(x >= 0 for x in cert.ROWS)
    assert cert.E_TOTAL == cert.GATE_INSNS + cert.P_GATE * cert.E_RUN
    assert all(a >= b for a, b in zip(cert.PHIN, cert.PHIN[1:]))
    assert all(a >= b >= c >= d for a, b, c, d in zip(cert.PHIN_OVF4, cert.PHIN_OVF, cert.PHIN_OVF2, cert.PHIN))

    # 5. Uniform group schedule & archive capacity
    assert len(cert.Q1G) == cert.G_BASE == 25000
    assert sum(cert.Q1G) == cert.Q1GD
    assert max(cert.Q1G) <= cert.ARCHIVE_CAP
    assert cert.MQ1[0] == 0 and cert.MQ1[-1] == cert.Q1GD

    # 6. Disjoint 64-bit role memory maps & peak memory < 2^142 B
    for name, regs in cert.ROLE_MAPS.items():
        rs = sorted(regs, key=lambda x: x[1])
        for i, (_, lo, hi) in enumerate(rs):
            assert 0 <= lo < hi <= (1 << 64), f"{name} map out of 64-bit range"
            if i > 0:
                assert rs[i - 1][2] <= lo, f"{name} map overlap"
    assert cert.PEAK_BYTES < (1 << 142)
    peak_log2 = math.log2(cert.PEAK_BYTES)

    # 7. Exact 3-channel thickened-box & 2-wise affine pair bounds (zero heuristic KBF)
    p192_pre = -(-cert.p // (1 << 192))
    w2 = (1 << 20) + 26
    w1 = (1 << 20) + 26
    w0 = 8 * ((1 << 17) + 34)
    b_bkt = w2 * w1 * w0 * p192_pre
    assert cert.M_LAB == 81 * (1 << 238)
    assert cert.P_MA_LAB_FAIL == Fr(2, Fr(1, 1 << 60) * Fr((cert.r - 1) * cert.M_LAB, cert.p))
    assert cert.P_MA_LAB_FAIL < Fr(1, 1 << 183)
    assert cert.D_LAB_SYM_EXACT == (1 + Fr(1, 1 << 30)) * Fr(cert.M_LAB, cert.p)
    assert cert.D_LAB_SYM == Fr(cert.cd(cert.D_LAB_SYM_EXACT * (1 << 32), 1), 1 << 32)
    assert cert.D_LAB_SYM_EXACT <= cert.D_LAB_SYM < Fr(31, 100000)
    assert cert.PAIRM_L2 == Fr(2, cert.r - 1) + Fr((1 << 132) * b_bkt * (b_bkt - 1), cert.p * (cert.p - 1))
    assert cert.PAIRM_L2 < Fr(1001, 1000) * Fr(1, 1 << 132)
    assert cert.KB_145 == Fr(2, cert.r - 1) + Fr((1 << 132) * b_bkt * (w2 * w1 * (8 * 143) * p192_pre), cert.p * (cert.p - 1))
    assert cert.KB_168 == Fr(2, cert.r - 1) + Fr((1 << 132) * b_bkt * (105 * 105 * (8 * 141) * p192_pre), cert.p * (cert.p - 1))
    assert cert.KB_BUCKET_PT == Fr(2 * (2 * w2) * (2 * w1) * (12 * 2 * ((1 << 17) + 34)) * p192_pre, cert.r - 1)
    assert cert.KB_145_PT == Fr(2 * (2 * w2) * (2 * w1) * (12 * 143) * p192_pre, cert.r - 1)
    assert cert.KB_168_PT == Fr(2 * 105 * 105 * (12 * 141) * p192_pre, cert.r - 1)
    assert cert.KB_145 < Fr(1, 1 << 141) and cert.KB_168 < Fr(1, 1 << 168) and cert.KB_145_PT < Fr(1, 1 << 138) and cert.KB_168_PT < Fr(1, 1 << 166)

    # 8. Exact program budget check
    assert cert.PROGRAM_SOURCE_BYTES + cert.PROGRAM_ANALYTIC_BYTES <= cert.PROGRAM_BYTES == (5 << 20)

    # 9. Negative control: perturbed gate numerator must fail 0.39 threshold
    neg_gate_ok = Fr(cert.K_GATE - 1, 1 << cert.GB) * cert.LO_RUN < Fr(39, 100)
    assert neg_gate_ok

    return {
        "ok": True,
        "claim_decimal": cert.dec_up(cert.CLAIM, 15),
        "claim_rational": cert.rat(cert.CLAIM),
        "log2_we_15dp": f"{log2_we:.15f}",
        "lo_run_12dp": cert.dec_dn(cert.LO_RUN, 12),
        "peak_memory_log2": round(peak_log2, 6),
        "rows_verified": 26,
        "negative_controls": 1,
    }
