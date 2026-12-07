# Plain BLS12-381 G1 ECDLP: order-12 (4,3) Q(zeta_15) tower, LS64 tier, 0.391 gate

`bls12-381-g1-ecdlp-plain`, given only `T = [x]P0` in BLS12-381 G1 (no
auxiliary powers).

**Claim.** `E[W_G1] <= 1 + (K/2^64) * 10 * (2^106.293617 + 2^66) <
2^108.262229 < 2^108.263` G1 units (`C_G1 = 2,000` Ir), success
`>= (K/2^64) * 0.999 = 0.390999 > 0.39`, `K = 7219896829650084767`, one hard
aborting run meter `2^124` units, aggregate storage `< 2^120` bytes and
`< 2^64` bytes per node.

The attack is the plain-track instantiation of the order-12 `(4,3)` special
tower NFS over `H = Q(zeta_15)` of

  G. Botrel, "Twisted Towers: Fully Costed Special Tower NFS Attacks on
  BLS12-381 and BN254", IACR Cryptology ePrint Archive 2026/2831, major
  revision 2026-12-02, CC BY 4.0,

whose Table 15 maps this track to the older configuration `8431fdc5`
(`exp_run 106.7574`, score `108.7260`). The reduction is `g = e(P0,Q0)`,
`z = e(T,Q0)`, `x = log_g z` as the ratio of two individual logarithms, and
the verification `[x]P0 = T`.

Unlike a pure derivative, the complete-run total here is **computed by
`audit.py`** as the log-sum of nine outward-rounded rows (`106.293617` units,
`0.0005` bits above the paper's separately asserted unrounded total, so
nothing is tightened), and the descent is charged with a conservative
uniform per-slot H5 bound (`Phi_tree <= 463 * 1/(1+0.5*1100.5) = 0.839909`,
`attempts <= 6.246459`, descent `2^103.975859`) rather than the paper's
unreported per-slot plan. The tower's symmetry is corrected and checked
exactly: `x^p = (u0 omega^2)^((p-1)/3) x = omega^2 x`, so
`tau = phi^11` and `chi = p^11 mod r` is a primitive 12th root of unity
(order 12 verified), giving 12-element ideal orbits.

- [proof.md](proof.md): reduction, tower, geometry, ledger, descent, gate,
  hypotheses, limitations, provenance.
- [audit.py](audit.py): standard-library audit, prints one JSON object;
  `python3 -I -B audit.py <<< '{}'`.
- [PROVENANCE.md](PROVENANCE.md): citation, licence, dependencies.
- `paper-2026-2831.txt.part1..4`: the verbatim paper text (CC BY 4.0).

The score depends on the disclosed exploratory ARMv8.7-A `FEAT_LS64` scalar
tier; the strict pure ARMv8.1-A tier is 1.5-4.7 bits more expensive and is not
claimed. The bound is analytic and conditional on the disclosed hypotheses (a
production run is astronomically out of reach); see proof.md section 11.
