# BN254 v2400 Storage & Arena Bound (GT-DLP & Pairing-Inversion)
- Claim (`FIX-U`): `71.385567412` (`exact=71.385567410`, `K_gate=7194244577235879602`); OP `(66.0,66.25)`, `exc=0.00573`, `W=13.7`, `log2_V==Ba=84.627078932`, `NC27=1.25e-8`, `C4=13.8`, `CZ(-gamma)` intact.
- `stor_bound.main`: `ok=True`, `emitter=63.5493<64`, `f_node=63.0623<64` (incl. `3.023 TiB` CRT14 + `5.505 TiB` W24 G6/7/9/10 Priv-RAM = `8.528 TiB/node`, cold build `8.634e12 Ir` in `misc`), `list=63.9189<64`, `score=54.5837<64`, `bcoord=51.4507<64`, `total=98.0335<100`.
- B2 DL3 arena: max `(6,6,6,11)` `NB=29`, `2^30*1032 B=1.108 TB<<4096 GiB`; LA `mem_1own=59.2785<59.4541`.
