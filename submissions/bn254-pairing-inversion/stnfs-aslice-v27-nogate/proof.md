# Gate-Free (6,2)-STNFS for `bn254-pairing-inversion` with Bounded `K=3` Prime-Disjoint Descent: 2^118.80 reference units

> **Gate-Free Bound:** Pre-walk `K_GATE` abort scaling is removed (`p_gate = 1.0`). Every run executes under deterministic global work meters (`MAIN_CAP = 2^102.88`, `DESCENT_CAP = 2^118.70`), establishing a worst-case total-work bound `W_max <= 2^118.700025 <= 2^118.80` units (`C = 20,000` scalar AArch64 insns/unit) at modelled success probability `0.4372 >= 0.39`.

Track `bn254-pairing-inversion`. One reference unit is a dense F_p12 multiplication at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets, future-target amortization or prior results are used.

## Claim

The algorithm below returns `(P, Q)` with `e(P, Q) = z` (`P = P_0`, `Q = [a]Q_0` for fixed generators `P_0 in G_1`, `Q_0 in G_2`, `z = 1 -> Q = O`) with success at least `0.39` over uniform full-production challenges and fresh coins; the modelled success is `0.4372`. A global instruction meter bounds all work, including preprocessing, failures, restarts, transfers, verification and output, by **2^118.80 units**; the score is **118.80**. The ledger totals `2^118.700025`. Distributed storage is at most `2^105` bytes (`STORAGE.md`) in individually bounded, explicitly addressed objects. The claim is analytic and exploratory under the NFS heuristics H1-H5 with the measurements and checks cited; no full-size run is made.

Every number has one source: `model16.py` and `descent16.py` with `config.json` and `stats16.b85` (LZMA, base85 JSON); `evidence16.py` recomputes every figure in `~19.6s`.

## 1. Reduction

Let `g = e(P_0, Q_0)` for fixed generators `P_0 in G_1`, `Q_0 in G_2` of prime order `r` (254-bit BN254 order). Since `e` is nondegenerate, `g` generates `G_T` and `z = g^a` for a unique `a mod r`, so `Q = [a]Q_0` satisfies `e(P_0, Q) = z` (with `z = 1 -> Q = O`). `log z` and `log g` are computed against one shared relation and linear-algebra phase; `a = log z / log g mod r`, verified by `e(P_0, [a]Q_0) == z`.

## 2. Tower, polynomials, automorphism ([0], [0b], [0c])

`K_h = Q[y]/h`, `h = Phi_7(y) = y^6 + y^5 + y^4 + y^3 + y^2 + y + 1`: `Disc(h) = -16807 = -7^5`, and since `h` is the 7th cyclotomic polynomial, `O_h = Z[y]` is the full ring of integers; `h` is irreducible mod `p` (`p mod 7 = 5`). Using `c_shift = 2` (`sgn = 1, d = 2`), `f(x)` is the degree-8 BN254 polynomial in `(x^2)/(u*(y+2))` (`leading coeff 36`) and `g = x^2 - u*(y+2)` with `u = 0x44e992b44a6909f1`. `[0b]` checks that `(u*(y+2))^((p^6-1)/2) = -1` in `F_p6`, so `g` is irreducible over `F_p6` and `F_p[y,x]/(h, g) = F_p12`; `[0]` checks `Res_y(h, f(x^2 -> u*(y+2))) = 0 mod p` (1544 bits). The map `x -> -x` is Frobenius^6 conjugation `sigma` (`log sigma(P) = -log P`), so candidates and unknowns are quotiented by `sigma`. Murphy alpha is charged at `(5.0, 1.0)`. `[9]` verifies `nbar` directly on `common12.TERMS` and `common12.G_TERMS` (`1.792 <= 2.0`).

## 3. Relation collection

Candidates are `(a, b)` in `O_h^2` with `a - b*x` `B`-smooth on both sides, `B = 2^56`, cofactor bound `X2 = 2^52` (`slacks = (190, 160)`). The factor base is the relative-degree-1 prime ideals over `K_h` of norm `<= B` on both sides.

**Region and fundamental domain.** `Q_a = Q_b = I_6 - (1/7) J_6` (`config.json`); `A^2 = 294912`, `theta = 1/2`; eligible `a`: `a5 > 0`, `Q_a(a) <= A^2/2`; half-slice `b5 >= 1`, `Q_b(b) <= A^2 - Q_a(a)`. `lattice_count_bounds.py` certifies counts within `[0.98, 1.02]` of volumes; the model scales work by `107/100` and yield by `93/100`. `SEL_CELLS = 1.0`, `SEL_YIELD = 1.0` (unpruned scan).

**Pool & Yield ([2], [3], [4]).** `294` canonical rows from `6,000` uniform eligible pairs (`pool12-1.b85`, `pool12-2.b85`), `277` primitive. Mean norms `446.2 / 478.9` bits; `rels = 2^51.920` vs need (`1.3 * U`), margin `0.7816 >= 0.3` bits. Relation collection cost: `2^100.8713` units.

## 4. Filtering and Linear Algebra ([5], [6], [6b], [10])

Excess `1.3`, `N/U = 0.0538` with pad `2.0` gives matrix dimension `N = 2^47.5427`. Block Wiedemann (`la_mac.s`, 33-insn inner loop) costs `2^95.6116` units at `96` instr/entry.

## 5. Bounded `K=3` Prime-Disjoint Descent & Boot Concentration ([7], [8], [8b], [11], [11b], [12], [13])

- **Bounded `K_RETRY = 3` recurrence (`DESCENT.md`):** Eliminates `1/(1-psi)` and `phi_nb(mu*(1-psi))`. Each node selects up to `3` prime-disjoint relations (`> 2^56`), charging `W <= own + (1 + 2*psi) * sub` (Boole union bound on Attempt 1 only) and finite-mixture failure `PHI = max(0.002, min(1.0, p0 + p1*psi + p2*psi^2 + psi^3))`.
- **Descent tree:** 52 nodes (deg-48 `f`-norm scaling, 56-bit base), `min mu = 36.5`, `max psi = 0.425`, `max phi = 0.0327`, `two_log_units = 2^117.000`.
- **Boot & table-uniform concentration:** `n1 = 185`, `nA = 136.625`, `kA = 12`, `R = 4`, `thin = True`, `psi = 0.425`, `retry = 1.850`. Over `2^51.92` collected main-phase relations, the good factor-base event `G_S` (`P(~G_S) <= 2^-30`) bounds `p(S) <= psi_unif = 1.02 * psi + 0.01 = 0.4435` uniformly across all `16` randomized targets `z_j = z * g^{t_j}`, giving `E[p(S)^16] <= psi_unif^16 + 2^-30 = 2.24e-06`.
- **Global Markov Meters:** `MAIN_CAP = 2^102.88` (Markov `0.249`) and `DESCENT_CAP = 2^118.70` (Markov `2^-1.70 = 0.308`), giving `modelled_success = 0.4372 >= 0.39`.
- **Toy Retry Audit ([8b]):** `recursive_descent_retry_audit` on `50` failing 14-bit `g`-side ideals (`R^2 = 2`, `lb = 7`) directly observes failures and prime-disjoint retries (`a1 = 33, f1 = 8, p1 = 0.242; a2 = 5, f2 = 1, p2 = 0.200 <= p1`).

## 6. Ledger (log2 units, C = 20,000)

| Phase | log2 units |
|---|---:|
| Main-phase global meter (`MAIN_CAP`, covers relcol `100.8713`, LA `95.6116`, canon `90`, SM `88`, FBC `72`, misc `80`) | 102.8800 |
| Both individual logarithms (`DESCENT_CAP`, expected `117.000`) | 118.7000 |
| Verification and output | 11.0000 |

`total_log2W_full_ledger = 118.700025` (`<= 118.800000` claimed).

## 7. Heuristics

H1 smoothness (Dickman/Murphy, `alpha = (5.0, 1.0)`), H1' retention, H2 region, H3 matrix (`r` unramified in `K_f, K_g` verified in `[13]`), H4 kernel cost (`KERNELS.md`, `STORAGE.md`), H5 descent (`DESCENT.md`, `toy16.recursive_descent_retry_audit`).
