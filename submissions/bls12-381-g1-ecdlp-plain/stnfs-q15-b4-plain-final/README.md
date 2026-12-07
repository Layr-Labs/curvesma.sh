# Plain BLS12-381 G1 ECDLP at 2^108.043000 G1 units (core 2^104.720127)

`bls12-381-g1-ecdlp-plain`: given only `T = [x]P0` in BLS12-381 G1 (no
auxiliary powers), recover `x` in `0..r-1`, success at least `0.39`, minimum
total classical work in G1 units (`C_G1 = 2,000` Ir).

The attack is the order-12 `(4,3)` special tower NFS over `H = Q(zeta_15)` of
G. Botrel, "Twisted Towers: Fully Costed Special Tower NFS Attacks on
BLS12-381 and BN254", IACR ePrint 2026/2831 (CC BY 4.0). The core rows are the
author's published final configuration at `B = (74.40, 74.76)`, `exc = 0.44`
(package `9508c143` on the sibling recover-Q track, `2^104.720127` units);
this package instantiates it on the plain track with the two-pairing
reduction `g = e(P0,Q0)`, `z = e(T,Q0)`, the ratio of two individual
logarithms, and the verification `[x]P0 = T`, and converts to the track's
`C_G1 = 2,000` unit (`+log2 10 = 3.3219280949`).

    E[W] < 2^104.720127 dense-Fp12 units (C = 20,000),
    E[W_G1] = 10 E[W] <= 2^108.04205453 < 2^108.043000 G1 units,
    P[success] >= (K/2^64) * 0.999 = 0.39001 > 0.39,
    K = 7201616272459922148, run meter 2^124 core units.

The archive is the complete quantitative artifact: 79 verified raw-opcode
kernel blocks, the 148-run Zero-column-loss filtering ladder, the 76-node
16D Gram-ellipsoid descent plan with `Phi_tree = 0.477747 <= 0.48` over
`c_det_one = 463` slots under `H5` (with production lattice norm surveys and
exact-degree cohorts), the Random Brent-Suyama-12 ECM campaigns, and the
80-digit `audit_cm.py` recomputation (`python3 -I -B audit_cm.py <<< '{}'`).
