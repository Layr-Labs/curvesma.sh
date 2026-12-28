#!/usr/bin/env python3
"""Compact clean-room rodata generator for the slim17 kernel payload.

Emits the exact .quad tables referenced by the production W48 kernel chunks
(leaf17_eval5_red384_w48, cyclo17_sqr_w48, wsd17_kummer_w48 and
kcm17_wsd6_cmq_w48). This is original clean-room table code derived from our
own cr-leaf17-shave/gen_stream.py, cr-kcm17-shave/gen_final.py and
cr-cyclo17-shave/gen_final.py table formulas; no v80/v76 source or assembly is
copied. Large quotient/bucket tables are expanded at package build time to an
ASCII .S file so the shipped payload stays within the <=32-file / <=64 KiB-per-
file / <=1 MiB limits.
"""
P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
HALF_P = (P - 1) // 2
MASK64 = (1 << 64) - 1
Q_CS = [298, 292, 272, 271, 251, 248, 238, 226, 222, 220]
QS = [c * 3 * (1 << 49) + 1 for c in Q_CS]


def limbs(x, n):
    return [(x >> (64 * i)) & MASK64 for i in range(n)]


def quads(vals):
    return [f"    .quad 0x{v:016x}" for v in vals]


def main():
    out = [".section .rodata", ".align 3"]
    out.append(".Llz_p64:")
    out += quads(limbs(P, 6))
    out.append(".Llz_hp1:")
    out += quads(limbs(HALF_P + 1, 6))
    # leaf17 shave center-selection constant: -HALF_P mod 2^384
    out.append(".Llz_negH:")
    out += quads(limbs((1 << 384) - HALF_P, 6))
    out += [".align 6", ".global red_p64_ld", "red_p64_ld:", ".Llz_p64_ld:"]
    out += quads(limbs(P, 8))
    # leaf signed/zero-bias bucket quotient table (2*1024 rows x 8 limbs)
    Rb = 1 << 384
    R1b = Rb % P
    Tmax = 18 * P * P
    Hmin = ((1 << 768) - Tmax) // Rb
    bucket = 1 << 374
    out += [".align 6", ".global red_leaf_qt", "red_leaf_qt:", ".Ll9_leaf_qt:"]
    for sign in (0, 1):
        for b in range(1024):
            lo = b * bucket
            hi = (b + 1) * bucket
            if sign == 0:
                q = (hi - 1) // P
                row = q * P
            else:
                if hi - 1 >= Hmin:
                    q = (hi - 1 - R1b) // P
                    row = q * P + R1b
                else:
                    q = (hi - 1) // P
                    row = q * P
            out += quads(limbs(row, 8))
    # KCM17 rodata: 128*P bias, aligned qtab row, 512-row q*P table, R2/P rows
    R2 = (1 << 768) % P
    ph = P >> 320
    Cq = (1 << 96) // ph
    out += [".align 6", ".Lmono_bias64:"]
    out += quads(limbs(128 * P, 7) + [0])
    out += [".align 6", ".Lk16_qtalgn:"]
    out += quads([0] * 7 + [Cq])
    out.append(".Lk16_qtab:")
    for q in range(512):
        out += quads(limbs(q * P, 8))
    out += [".align 6", ".Lk16_r2p64:"]
    out += quads(limbs(R2, 6) + [0, 0])
    out.append(".Lk16_p64:")
    out += quads(limbs(P, 6) + [0, 0])
    out.append(".L7_stride_48:")
    out += quads([1 << 54])
    out.append(".Ll8_wsd_stride_43:")
    out += quads([0x0002000000000000])
    out.append(".Ll8_wsd_cbytes_43:")
    out += quads([0x0010400000000000])
    out.append(".Ll8_cmq_stride_48:")
    out += quads([0x0080000000000000])
    # final CMQ centered bucket table: 895 rows x 256 B (32 quads)
    SH = 52
    W = 1 << SH
    maxq = max(QS)
    nbuck = ((8 * maxq - 1) >> SH) + 1
    out += [".align 8", ".Lfinal_cmq_bqtab:"]
    for j in range(nbuck):
        lo = j * W
        hi = lo + W - 1
        row = []
        for q in QS:
            m = (q - 1) // 2
            k = (lo + m) // q
            safe = ((lo + m) // q) == ((hi + m) // q)
            off = k * q
            second = 0 if safe else (q | (1 << 63))
            row += [off & MASK64, second & MASK64]
        while len(row) < 32:
            row.append(0)
        out += quads(row)
    import sys
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
