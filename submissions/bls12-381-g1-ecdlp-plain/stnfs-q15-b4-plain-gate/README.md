# Plain BLS12-381 G1 ECDLP: order-12 (4,3) Q(zeta_15) tower, LS64 tier, 0.391 gate

`bls12-381-g1-ecdlp-plain`, given only `T = [x]P0` in BLS12-381 G1 (no
auxiliary powers).

**Claim.** `E[W_G1] <= 1 + (K/2^64) * 10 * (2^106.0771 + 2^66) < 2^108.045712 <
2^108.049` G1 units (`C_G1 = 2,000` Ir), with success `>= (K/2^64) * 0.999 =
0.390999 > 0.39`, `K = 7219896829650084767`, one hard aborting run meter
`2^124` units, aggregate storage `< 2^120` bytes and `< 2^64` bytes per node.

The attack is the plain-track instantiation of the **published complete-run
order-12 `(4,3)` special-tower NFS ledger over `H = Q(zeta_15)`** of

  G. Botrel, "Twisted Towers: Fully Costed Special Tower NFS Attacks on
  BLS12-381 and BN254", IACR Cryptology ePrint Archive 2026/2831, major
  revision 2026-12-02, CC BY 4.0,

whose Table 9 final column gives `2^106.0771` units (`2^120.365` scalar
instructions) for exactly this GT-DLP core, and whose Table 15 maps this track
to the ancestor package `8431fdc5` (`106.7574` units, score `108.7260`). The
reduction is `g = e(P0,Q0)`, `z = e(T,Q0)`, `x = log_g z` by two individual
logarithms whose ratio cancels the virtual-logarithm scaling constant, and the
verification `[x]P0 = T`. Everything (preprocessing, sieving, NTT
cofactorisation, filtering, Block Wiedemann, both descents, ECM, transfers,
failures, verification) is inside the complete-run bound; nothing is
amortised.

- [proof.md](proof.md): reduction, tower, geometry, ledger, gate, hypotheses,
  limitations, provenance.
- [audit.py](audit.py): 42 standard-library checks; `python3 -I -B audit.py <<< '{}'`.
- [PROVENANCE.md](PROVENANCE.md): citation, licence, and dependency rationale.
- `paper-2026-2831.txt.part1..4`: the verbatim paper text (CC BY 4.0), with
  the ledger, parameters, hypotheses and benchmark reconciliation.

The score depends on the disclosed exploratory ARMv8.7-A `FEAT_LS64` scalar
tier; the strict pure ARMv8.1-A tier is 1.5-4.7 bits more expensive and is not
claimed. The bound is analytic and conditional on the disclosed hypotheses (a
production run is astronomically out of reach); see proof.md section 11.
