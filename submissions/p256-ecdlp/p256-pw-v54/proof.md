# Passive-Wire K=6 MX=96 Zero-Fold Stored-Leaf Attack on NIST P-256 (`p256-pw-v54`)

**Headline analytical upper bound:**
$$\log_2\!\left(\frac{\mathbb{E}[\text{scalar AArch64 instructions}]}{1000}\right) \le \frac{61887009108138907}{500000000000000} = 123.774018216277814$$
with provable success probability at least $0.39$ ($P_{\text{gate}} \cdot \text{lo}_{\text{run}} \ge 0.39$, $\text{lo}_{\text{run}} \ge 0.999983886453$, $P_{\text{gate}} = 132712261564329297958696472979695509917 / 2^{128} \le 0.390006284384298$), peak cluster memory $1925825504151191806695990730007793967046752\text{ B} \le 2^{140.466457}\text{ B} < 2^{142}\text{ B}$, zero nonuniform advice ($0\text{ B}$), and total preprocessing $\le 2^{117.6824}$ target-group-operation equivalents (included in the total expected work).

> **Scope and honesty notice:** This submission establishes an analytical classical complexity upper bound under the flat 64-bit passive-wire scalar AArch64 machine model specified in Section 2 and `fabric.md`. It is **not** a practical break of NIST P-256, does not claim RTL synthesis, and its accompanying Python/AArch64 test suite verifies finite kernel behavior, algebraic invariants, and the exact-rational certificate rather than production-scale execution.

---

## 1. Target Instance and Cost Normalization

The target curve is NIST P-256 (SEC 2 v2.0 Section 2.4.2):
- Field prime $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$, with $C_0 = 2^{256} - p = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$ and $p \equiv -1 \pmod{2^{64}}$, $p \equiv 3 \pmod 4$.
- Short Weierstrass equation $E/\mathbb{F}_p: y^2 = x^3 - 3x + b$, where $b = \texttt{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$.
- Odd prime group order $r = \texttt{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$, generator $P = (G_x, G_y)$ (zero 2-torsion).
- Challenge: uniform $x \in \{0, 1, \dots, r - 1\}$ with public input $Q = [x]P$ (including $Q = \mathcal{O}$ at $x = 0$, handled at startup in constant time) and fresh independent algorithm coins (8-attempt `RNDR` rejection sampling, $P_{\text{coin,fail}} = ((2^{256} - r + 1)/2^{256})^8 < 2^{-255.9999}$).
- Work metric: $C = 1000$ scalar AArch64 instructions per target-group-operation equivalent, summed over all processors, preprocessing, failed paths, synchronization, verification, and output.

NIST P-256 has only the negation automorphism $\pm Z \mapsto (x(Z), \pm y(Z))$, yielding $\text{LEAVES} = 2$ leaves ($X_j - Y$ and $X_j + Y$) per $(X_j, Y)$ incidence.

---

## 2. Analytical Scalar AArch64 Passive-Wire Machine Model

All executed kernels in `generic.s`, `pointer_init.s`, `p256_fe.s`, `ystage.s`, `ytransport.s`, `leaf.s`, and `route.s` are valid scalar ARMv9.6-A (`+ls64+lse+rng+cmpbr`) assembly assembling cleanly under Apple `clang 21.0.0 -target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror` (`158,969` instructions = `635,876 B`, plus `262,144 B` analytic allowance for the self-contained callbacks in `callbacks.md` Section 6 = `898,020 B <= 5 MiB`). Every static stack-pointer modification across all 7 assembly files strictly preserves `SP = 0 mod 64` (`63` checked instructions, `0` violations).

We explicitly disclose all analytical machine-model premises (detailed in `fabric.md`):
1. **Flat 64-bit per-processor address space $[0, 2^{64})$:** Each processor in the four roles (generators `G` [$N = 2^{58}$], home buckets `H` [$N_H = 2^{88}$], sub-bank archives `B` [$N_B = 2^{68}$], and read-only table banks `T` [$N_T < 2^{84.4} \ll 2^{88}$]) executes scalar AArch64 instructions over disjoint local and remote address apertures mapped within $[0, 2^{64})$.
2. **Blocking single-outstanding in-order CPU-to-decode bridge:** Memory reads/writes, `LD64B`/`ST64B` single-copy 64-byte transfers, and AXI5 remote atomics (`CASP`, `LDADD`, `SWP`, `STADDL`) target remote roles through local MMIO window-base route latches (`H_LATCH`, `T_LATCH`, `B_LATCH`, `Z_TRIG`, `SQ_T0`). All passive-wire table apertures perform strictly fixed bit-slicing of latched words with zero arithmetic logic in hardware. `DSB SY` / `DMB ISH` enforce memory visibility across control boundaries.
3. **2,048-B `DC ZVA` granule on `H`:** `zero16384` zeroes the lower 2-KiB half of each 4-KiB stride in `HH_INLINE` (256 TiB/H zeroed of 512 TiB/H total) and `HH_OVF` (8 TiB/H zeroed of 16 TiB/H total) at `ZERO_PASS = 32,770` instructions per 32-MiB pass.
4. **ERG-isolated `LDAXR+WFE` wakeups:** Control-plane synchronization (`generic.s` 18-ERG 2-KiB layout; `ystage.s` 4-page 16-KiB layout) places every monitored lock or flag word in its own dedicated 2-KiB Exclusive Reservation Granule (ERG) in Normal Outer-Shareable memory, with single-sender ACK serialization and no unrelated spurious wakeups.
5. **Ideal fresh coins:** Every `MRS Xd, RNDR` succeeds and returns an independent uniform 64-bit value; both `ycoin_one` and `ycoin` execute up to 8 rejection attempts per scalar draw.

---

## 3. Mathematical Architecture: LDEC, 2-Wise Affine Hash, Zero-Fold 6-Table `SQ_TBL`, and `K=6 MX=96`

### 3.1 Exact NIST P-256 LDEC Identity & 2-Wise Affine Hash
For affine points $X = (A, y_A)$ and $Y = (B, y_B)$ on $E(\mathbb{F}_p)$ with $A \ne B$ and $z = (B - A)^{-1} \in \mathbb{F}_p$, `lemmas.md` Lemma 1 proves:
$$x(X \mp Y) = E(X, Y) \pm 2 y_Y U(X, Y) \pmod p, \qquad E(X, Y) = A + (3 A^2 - 3) z + 2 y_A^2 z^2, \qquad U(X, Y) = y_A z^2.$$
At startup, the cluster draws a fresh 2-wise independent affine hash $(M, A_{\text{aff}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$, $f(x) = M x + A_{\text{aff}} \bmod p$, and bakes $(M, A_{\text{aff}})$ directly into the per-pool 5-bank $Z/Z^2$ tables (`Z_0`, `Z_1`, `Z2_0`, `Z2_1`, `ZZ2_W2`), leaving $Y$-generation (`F_fast(2 y_Y)`) independent of $(M, A_{\text{aff}})$. By Lemma 1(3), exact negative-covariance Chebyshev over $(M, A_{\text{aff}})$ bounds boundary-straddle density to `D_LAB_SYM = 1327105 / 2^32` outside `P_MA_LAB_FAIL < 2^{-183.3399}`, and Lemma 3's 3-line union over all $2^{132}$ buckets proves `PAIRM_L2 < 1.000619 * 2^{-132}` without Weil sums or lattice counting.

### 3.2 Zero-Fold Non-Overlapping 6-Table `SQ_TBL` ($R_{\text{SQ}} = 2^{114}$) & Signed 1-Word `MontMul1`
For any signed carry $\text{sgn} \in \{-9, \dots, +9\}$ and 256-bit unsigned $x_u = a + 2^{115} m + 2^{141} b_u$ ($a = a_0 + 2^{90} a_1$, $b_u = b_0 + 2^{88} b_1$, $s = a + b_u < 2^{116}$), `lemmas.md` Lemma 2 proves that the six non-overlapping global tables `SQ_0(a, sgn)` ($19 \cdot 2^{115}$ rows), `SQ_1(b_u, sgn)` ($19 \cdot 2^{115}$ rows), `SQ_2(s)` ($2^{117}$ zero-XOR passive-wire rows), `SQ_M0(m, a_0)` ($2^{116}$ 16-B rows, words 0..1 $< 2^{116} < 2^{128}$), `SQ_M1(m, b_0)` ($2^{114}$ 16-B rows, words 2..3 $< 2^{127} < 2^{128}$), and `SQ_M2(m, a_1, b_1, sgn)` ($19 \cdot 2^{78}$ 64-B rows in 2-GiB banks) sum to $2^{-116}(x_u + 2^{256}\text{sgn})^2 \bmod p$ with exact raw carry $x_9 \in \{0, \dots, 4\}$ and **zero dropped carries** (`D_WLT = 0`, `D_M = 0`).
- **`LF_SQ_RAW_1/2`:** **31** scalar instructions, zero runtime XOR, zero carry drops.
- **Unfolded `LF_SQ_MUL_UF` (`77` insns):** computes $\text{SQ\_RAW}(x + y) - \text{SQ\_RAW}(x - y) \equiv 2^{-114} x y \pmod p$ leaving exact signed carry $c_{\text{out}} \in \{-5, \dots, +4\}$ without folding.
- **Signed 1-word `MontMul1`:** exploits $p \equiv -1 \pmod{2^{64}}$ plus `mul`/`smulh`/`adds`/`adc` for $c_I \in \{-5, \dots, +4\}$ and mined $d_m = 2^{-50}(A_{2m+1} - A_{2m}) \bmod p \in (0, 2^{63})$, outputting exact signed carry $x_{16} \in \{-3, \dots, +3\}$.
- **Zero-fold `BWD`:** eliminates ALL folds from `BWD_RPAIR`, `BWD_PAIR_EVAL`, `BWD_PAIR_TAIL`, and `P256_INC_BODY` by passing $(c_z \in \{-9..+7\}, x_7 \in \{0..4\})$ via `stp x28, x7, [Z_TRIG(j), #64]` into `17x Z_0` and `5x ZZ2_W2`, reducing metered cold fold sites from 352 to **49** sites/Y (`E_FIX = 0.5732`, `EF_Q < 2^{-100.80}`).

### 3.3 `K = 6, MX = 96` Hexad Batching, Live-Register `leaf.s`, and Exact Branchless Builders
Each of the $512$ GF(32) (`0x25`) pools holds $M_X = 96$ mined points (16 hexads, 48 mined pairs) using 12-bank `K6` tables ($K_S = 54$, $N_{\text{sub}} = 1,024$), 5-bank asymmetric zero-fold $Z/Z^2$ tables (`ZZ2_W2` explicit low-52b inner-38b bank layout), and 6 exact 16$\times$-unrolled branchless P-256 builders (`DIRICHLET_SEARCH_BOUND = 0`, `< 2^{-89}` ULP 320-bit torus drift, `T_BUILD_ALL = 0.3830%` of $E_{\text{run}}$). In `leaf.s`, `fwd` holds `acc_bar`, `Q_ACC` (post-indexed `ldp`), `SQ_T0/T2`, and `Y_VIEW` live across all 8 blocks; `bwd` holds `Q_ACC` live in `x30` (pre-indexed `ldp`) across all 16 `BWD_QSTEP`s, places `inv_Q_h[0..15]` at `[x30 - 512 .. -1]` (`P256_FOLD[18..25]`, unused) with an in-place 64-B scratch line `[x30]` (`P256_FOLD[26]`, unused), keeps $R_{2k}$ live with zero moves, and collapses `BWD_PAIR_TAIL` spills into single `st64b`/`ld64b` transfers with direct `x19 = &AP(2m)` from `PAIR_DESC[m]`.

Live-verified kernel counts (`bank_checks.py`):
- `fwd(0) = 10`, `fwd(n) = 26 + 2814*n` (`FWD_INC = 2814/96 = 469/16 = 29.3125` insns/$X$).
- `bwd(n) = 30 + 26454*n` (`BWD_INC = 26454/96 = 4409/16 = 275.5625` insns/$X$).
- Total `FWD + BWD = 304.875` insns/$X$ = **`152.4375` insns/leaf** (`H_HIT_DELTA = 6`, `H_HIT_DELTA_CROSS = 11/2`, `JPATH = 0`, `SUB_OVERHEAD = 306 >= 289` measured = `48` empty-in-nonempty-chunk + `241` marginal).

---

## 4. 3-Channel Torus Bounds, Half-Zeroed `HH_INLINE`, and `1920x+48` 8-Insn `ovf_scan`

By `lemmas.md` Lemma 3, every leaf evaluated by `P256_INC_BODY` has exact error $\hat{L}_k(Q) - T_k(f(x(Q))) \in (-E_{\text{err,hi}} - O_{\text{err},k}, +O_{\text{err},k}) \pmod{2^{64}}$ ($O_{\text{err},2} = O_{\text{err},1} = 10 + 2^{-50}$, $O_{\text{err},0} = 14 + 2^{-50}$), guaranteeing for any two images of the same curve point:
$$|\hat{L}_2(A) - \hat{L}_2(B)| \le 25 < 26 = Q_{1,\text{tol}}, \qquad |\hat{L}_1(A) - \hat{L}_1(B)| \le 25 < 26 = Q_{1,\text{tol}}, \qquad |(\hat{L}_0(A) - \hat{L}_0(B)) \bmod 2^{64}| \le 33 < 34 \le 36 = Q_{\text{tol}}.$$
- **Single-word 3-in-1 `q_60` & half-zeroed `HH_INLINE` (`HB = 44`):** Each leaf packs `q_60 = (L_0[19:0] << 44) | (L_2[43:40] << 40) | (L_1[19:0] << 20) | L_2[19:0]`, executes `CASP` on `HH_INLINE`, and stores `str q_60, [s, #2048]` on win or spills `[t0, t1, q_60, s]` into `R2_OVERFLOW` (`CAP_H = 2^{46}-1`) on loss.
- **`1920x+48` compacted 8-insn `SWP HH_OVF` (`ovf_scan`, `HB_OVF = 39`):** Fast path (`OVF_SCAN_REC = 15401/1920 = 8.021354`, monotone `OVF_CHAIN_VISIT = 7`) tests `((q_60_A - q_60_B + (37<<44)) mod 2^64) < (74<<44)` (exact zero false negatives since $D_1$ matches inside $H$, cancelling `L_2[43:40]`). Cold verifiers (`OVF_VER = 26`, `OVF_INL_HIT = 29`, `OVF_LS1 = 32`) verify exact 44-bit `s` (`x8`) equality on `HH_OVF` hits, non-wrapping $|L_2[19:0]| \le 26$, non-wrapping $|L_1[19:0]| \le 26$, and mod-$2^{20}$ $|L_0[19:0]| \le 36$, yielding exact 2-wise affine pair bounds `PAIRM_L2 < 1.000619 * 2^{-132}`, `KB_145 < 2^{-141.8396}`, `KB_168 < 2^{-168.4315}`, and `ycoin`-blind `exists-b` pointwise bounds `KB_145_PT < 2^{-138.2551}`, `KB_168_PT < 2^{-166.8470}`, `KB_BUCKET_PT < 2^{-127.4146}`.

---

## 5. Direct `H <-> G` Resolution, Self-Contained RCB-2016 Primitives, and Both-Sign Round R4

Across $G_{\text{base}} = 25,000$ uniform groups ($q_g = 1,638,400,000 \le \text{ARCHIVE\_CAP} = 2,147,483,648$, $Q_{1,\text{GD}} = 40.96\text{T} < 2^{46}$), home nodes forward candidates directly to generators (`reqh`/`dlvq`, preserving 46-bit $k - 1$ in `w2[62:17]`). All control-plane arithmetic (`GEN_MUL <= 886,048 < 912,688` via standalone constant-time 4-bit fixed-window Renes–Costello–Batina 2016 Algorithms 7 and 9, `CHAIN_ADD <= 18,841 < 24,485`, `CHAIN_SET`, Phase-0 mining driver, and Phase-4 `H-final`/R1–R4 resolution) is specified self-contained in `callbacks.md` Section 6. On any confirmed x-coordinate collision $x(Z_A) = x(Z_B)$ with $Z_A = [a_A]P + [b_A]Q$ and $Z_B = [a_B]P + [b_B]Q$, Round R4 tests **both signs** $\varepsilon \in \{+1, -1\}$:
$$x = (a_A - \varepsilon a_B)(\varepsilon b_B - b_A)^{-1} \bmod r \qquad (\text{whenever } \varepsilon b_B \not\equiv b_A \pmod r),$$
accepting $x$ iff $[x]P = Q$ (live-verified for both $\varepsilon = +1$ and $\varepsilon = -1$ plus negative controls in `math_checks.py`). Stopping-time survival and conditional overflow bounds are proved in `success.md` via the `ycoin`-blind Robust Thickened-Box Dominating Process on exact torus triples $T(Q)$ without assuming emitted-label invariance.

---

## 6. Exact 26-Row Expected Instruction Ledger (`certificate.py`)

All quantities below are certified in pure exact `fractions.Fraction` arithmetic by `certificate.py` (`all_checks_pass = true`, `failed = []`) and independently cross-checked to 100-digit `Decimal` precision by `numeric_check.py`:

| Row | Component | $\log_2(\text{upper})$ | Share (%) |
|---:|---|---:|---:|
| 1 | Cold initialization & node bootstrap (`COLD_TOTAL`) | 114.8970 | 0.0001 |
| 2 | Generator startup scalar mul (`NODES * GEN_MUL`) | 77.7998 | 0.0000 |
| 3 | Group control messages | 111.6097 | 0.0000 |
| 4 | Phase-0 $m(X) < 2^{248}$ pair mining (`E_MINE`) | 117.8525 | 0.0006 |
| 5 | Startup coin generation | 105.8043 | 0.0000 |
| 6 | Per-$X$ setup (`NODES * MX * XSETUP`) | 81.5850 | 0.0000 |
| 7 | `xframe_init` + `FWD_CONST_INIT` + headers | 79.0011 | 0.0000 |
| 8 | All table builds (`T_BUILD_ALL` + `T_NODE` + barriers) | 127.0697 | 0.3830 |
| 9 | Per-node scalar startup | 64.0000 | 0.0000 |
| 10 | Half-zeroed `HH_INLINE`/`HH_OVF` `DC ZVA` (`ZERO_INIT`) | 126.0445 | 0.1882 |
| 11 | Home reset (`HR_INIT`) | 92.3220 | 0.0000 |
| 12 | Main leaf evaluation (`FWD + BWD` excl. `EMIT`, `yround`, bank ctrl) | 135.0363 | **95.7934** |
| 13 | Metered cold fold fixup work (`E_FIX_WORK`) | 105.8759 | 0.0000 |
| 14 | Secondary path work (`JPATH = 0`) | $-\infty$ | 0.0000 |
| 15 | Direct-home `CASP` emit (`EMIT = 5`/leaf) | 130.1502 | **3.2394** |
| 16 | `HH_OVF` `1920x+48` 8-insn scan, monotone chains & prefilter verify | 126.9882 | **0.3619** |
| 17 | Same-$X$ pair & exception reserve (`SXV`, incl. global `g_def`) | 78.0675 | 0.0000 |
| 18 | Cold 3-channel verifier on `HH_INLINE` `KB_145` hits (`OVF_VER = 26`) | 123.4693 | 0.0316 |
| 19 | Candidate enqueue (`max(OVF_INL_HIT, OVF_LS1) = 32`) on `KB_168` hits | 96.1769 | 0.0000 |
| 20 | Batch defect fallback reserve | -25.6554 | 0.0000 |
| 21 | Candidate resolution (`E_CAND_WORK`) | 119.1787 | 0.0016 |
| 22 | Source generator request service (`E_REQ_WORK`) | 113.2746 | 0.0000 |
| 23 | End-of-group exchange (`EXCH_ROW`) | 112.8036 | 0.0000 |
| 24 | Group barriers (`BARRIER`) | 116.0994 | 0.0002 |
| 25 | Phase control | 111.3202 | 0.0000 |
| 26 | Final scalar output (`OUTPUT`) | 20.0000 | 0.0000 |
| **Sum** | **$E_{\text{run}}$ (un-gated)** | **135.098234** | **100.0000** |
| **Gated** | **$E_{\text{total}} = 256 + P_{\text{gate}} E_{\text{run}}$** | **133.739803** | - |
| **Claim** | **$\log_2(E_{\text{total}} / 1000)$** | **123.774018216277814** | - |

---

## 7. Verification Summary (`experiment.py`)

Running `experiment.py` verifies:
1. Full pure-`Fraction` `certificate.py` (`all_checks_pass = true`) and 100-digit `Decimal` `numeric_check.py`.
2. `math_checks.py`: P-256 LDEC, non-overlapping 6-table `SQ_TBL` across all 19 signed carries $\text{sgn} \in \{-9..+9\}$, signed `MontMul1`, `P256_FOLD` boundaries, 3-channel ULP bounds (`O_err < 10/10/14`, leaf diff $\le 25/25/33$), exact negative covariance on $\mathbb{F}_{101}$, GF(32) `0x25`, monotone `OVF_CHAIN_VISIT = 7`, live both-sign Round R4 extraction ($\varepsilon = +1, -1$), fixed-difference-window torus identity $T(d) \equiv T(u_B) - T(u_A) + \eta \pmod{2^{192}}$ on 10,000 pairs + 12-coset adversarial check, exhaustive degree-4 fiber verification ($|g^{-1}(c)| \le 4$) on prime-order $E/\mathbb{F}_{101}$ ($r = 109$), and complete projective Renes–Costello–Batina (2016) Algorithms 7 and 9 + constant-time 4-bit fixed-window `GEN_MUL` on real NIST P-256 points (`gen_mul_ub = 886,048 < 912,688`, `chain_add_ub = 18,841 < 24,485`).
3. `encoding_checks.py`: static `SP = 0 mod 64` audit (`63` ops, `0` violations), `encoding-audit.json` SHA-256 & count audit across all 5 units + 64 `generic.s` bindings (`158,969` insns = `635,876 B`), `gate`, `zero16384` (`32,771` insns), `dlvq` 46-bit $k-1$, `1920x+48` 8-insn 3-in-1 `ovf_scan` (`15401/1920`, `OVF_VER = 26`, `OVF_INL_HIT = 29`, `OVF_LS1 = 32`, `L = 2, 3` `+7/+21`, boundary/non-wrap & 44-bit `x8` sibling rejection), and live Phase-0 `xemit_ovf -> ovf_scan_p0` E2E (`171`-bit `m[247:77]`, self-contained `x16`/`x20` init, bit-210 `q`-flip rejection) + `pfilt`.
4. `table_check.py`: all 6 branchless P-256 builders (`137/8`, `57/8`, `169/8`, `241/8`, `25/8`, `129/8`) and 25 full-256-bit, arbitrary-signed, zero-oracle live builder-to-reader `fe_sqr_bar_f`/`fe_mul_bar_f` round-trips.
5. `bank_checks.py`: `xframe_init` (`1,429` insns), `p256_fe.s` primitives (live AArch64 emulation of branchless `fe_sub_ct` [`P256_SUB_CAN_BL`, `23` insns], `fe_add_ct` [`P256_ADD_CAN`, `23` insns], and `fe_red_ct` [`P256_RED_CAN`, `15` insns] on 220 corner/random canonical pairs including `(p - 1, 0)` and 209 reduction inputs, `fe_sqr_bar_f` AAPCS64 callee-saved `x19..x28` check, `fe_inv_bar` `13,111`), 33-frame ordinary (`77,432`) & mining (`17,398`, asserting all 33 `m(X)` outputs) `yround`, native `owner_sub_base` E2E `yconsume -> ychunk -> fwd -> fe_inv_bar -> 6x-unrolled yc_rel_r -> bwd` delivering **384/384 real NIST P-256 elliptic curve leaves inline** and **384/384 cold CASP-loser overflow leaves** + bit-63 clamp, exact `fwd`/`bwd` counts (`[10, 2840, 5654]`, `26,484`, slope `26,454`, hit delta `1,056`), exact non-empty sub-slice overhead (`48` empty-in-nonempty-chunk + `241` marginal = `289 <= 306 = SUB_OVERHEAD`), `ystage.s` checks, and 22 negative controls across all modules.
