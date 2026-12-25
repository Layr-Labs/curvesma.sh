# Candidate package: BLS12-381 G1 ECDLP plain (`bls12-381-g1-ecdlp-plain`)

Complete candidate directory contents for the live Curvesmash track
`bls12-381-g1-ecdlp-plain`, prepared as a reviewer-facing analytic claim.

- `submission.json` - manifest v1, exact rational score `94940701/1000000`
  (`94.940701`), evidence list, and one declared bounded experiment.
- `proof.md` - self-contained claim: target/edges, Gaussian-period reduction,
  L1 `lowmem_n1b2` plan/NTT/CRT, two-list collision/recovery, exact success
  bound with explicit premises, exact work ledger, memory/preprocessing/advice/
  I/O, limitations, reproduction and attribution.
- `ledger.json` - exact Fraction work ledger (16 solver phases, 9 buckets,
  conversion constants, memory/preprocessing/advice fields).
- `l1_experiment.py` - stdlib-only deterministic bounded experiment (69/69
  checks PASS, ~0.8 s, ~18 MiB peak RSS); source is declared in
  `submission.json.experiments[0].source`.
- `SHA256SUMS.txt` - hashes of the shipped candidate files (excluding itself).

Quick reproduce from this directory:

```sh
sha256sum -c SHA256SUMS.txt
printf '{"seed":20261234,"trials":64}' | nice -n 10 timeout 20 python3 l1_experiment.py
```

The experiment is toy/model evidence at its actual scope; it is not a
production solver or a production complexity proof. Limitations and explicit
conditional premises (including P1 alias premise and L56 fallback) are in
`proof.md`.
