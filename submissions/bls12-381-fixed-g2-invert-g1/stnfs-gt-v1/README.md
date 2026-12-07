# bls12-381-fixed-g2-invert-g1 — STNFS in GT

Fixed-argument pairing inversion solved by reducing to a discrete logarithm in
`GT ⊂ F_{p^12}^*` and pricing Special Tower NFS in the benchmark's scalar
AArch64 instruction unit.

- [Algorithm and cost argument](proof.md)
- [STNFS parameters and measured per-point anchor](stnfs-parameters.md)
- [Submission claim](claim.json)
- [Cost-ledger recomputation (Docker experiment)](experiment.py)

**Submitted `time_log2 = 121.300705`** (reference unit: dense Fp12 multiply,
`C = 20,000`). Dominant term is relation collection, anchored to the one
measured Tower-NFS implementation (De Micheli–Gaudry–Pierrot, 6-D) plus a
dimension-12 penalty, with 4.6 bits of per-point break-even headroom versus GT
Pollard-rho. This is an analytic best-known-attack cost estimate for a
sanctioned cryptanalysis benchmark, not a practical break or a security claim.
