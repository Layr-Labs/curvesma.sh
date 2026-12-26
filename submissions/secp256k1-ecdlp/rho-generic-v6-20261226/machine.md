# Machine basis and cost ledger (secp256k1-ecdlp, candidate v6)

The per-step instruction ledger of this candidate is the v4 ledger with one
change: the index-selection mixer is now four 64-bit limb multiplies plus
Lemire's multiply-shift reduction, charged at 30 Ir instead of 70 Ir, so the
extras are 340 Ir per walk step instead of 380. The walk budget is
sized against the **measured** walk constant rather than the ideal one (see
`proof.md`), which is why the cap is larger than v5's and the score is
`128.037936`.

## 1. The billing model of the track

`tracks/classical-group-work-v2.json` (pinned policy) and
`tracks/docs/COST_MODEL.md`:

* `W = H + R/C`, `C = 1000` for `secp256k1-ecdlp`;
* `H` counts reference operations; one reference operation is a **batched
  incomplete affine secp256k1 addition, 6M with S=M and A=0**
  (`6 * 179 = 1074` instruction equivalents, priced at the normalisation
  constant `1000`);
* `R` counts everything else as scalar AArch64 instructions;
* "a reference operation costs one group-equivalent unit. Other work costs its
  justified scalar AArch64 instruction count divided by C. [...] Do not
  double-count a reference operation and its implementation."

So one walk step is one reference operation (`H += 1`), and the *additional*
work of the step is charged instruction by instruction.

## 2. Per-step items (per walk step, per group addition)

| item | charged Ir | justification |
|---|---|---|
| batch-inversion share | 12 | one Montgomery batch inversion per 4096 additions: `48330/4096 = 11.8` Ir |
| index selection | 30 | four 64-bit limb loads and multiplies, four shift-xors, one 64x64->128 multiply and one shift (Lemire reduction) |
| coefficient update `A+=alpha_i, B+=beta_i (mod r)` | 60 | two 256-bit modular additions (8 limbs each): ~30 Ir per addition |
| visited-point table insert | 200 | static table, load factor 0.5, <= 3 probes; each probe = multi-word address arithmetic (slot index needs 129 bits -> 3-word byte offset, ~15 Ir) + 32-byte key compare (~10 Ir); insert = 96-byte entry write + occupancy bitmap update (~20 Ir). Upper bound 200 Ir. |
| loop, addressing, branching | 38 | round loop over the 4096 walks, state loads and stores |
| **total extras** | **340** | |

One reference operation (1000 Ir) plus 340 Ir of extras = 1414
Ir per step.

## 3. Outside the walk

| item | instructions | note |
|---|---|---|
| preprocessing | 34,206,656 | 64 increment points (`64 * 256` Jacobian mixed additions) + 32 field inversions + setup |
| verification | 504,128 | one Jacobian scalar multiplication, checking `[x]P == Q` |
| output | 64 | the 32-byte scalar |
| **total** | **34,710,848** | |

## 4. The walk budget

```
N = ceil(sqrt(r * 1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375)) = 260708053186364575627106505405759048129 = 0.7661521093361201 * sqrt(r)
log2(N) = 127.61570275365878

H = N
R = N * 340 + 34,710,848 = 88640738083363955713216211837958111074708
W = H + R/1000 = 349348791269728531340322717243717159203.708
score = log2(W) = 128.037936
```

The constant `1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375` is the certified rational upper bound of
`(-ln(1 - 0.40)) * (c/c_ideal)^2` for every measured walk constant
`c <= c* = 0.95`; see `proof.md` section 2.3 and `rho.py`
(`ledger_numbers()`).

## 5. Memory model

| item | bytes |
|---|---|
| visited-point table (`2N` slots x 96 bytes) | 50055946211781998520404449037905737240768 |
| occupancy bitmap (`2N` bits) | 65177013296591143906776626351439762032 |
| walk states (4096 x 96 bytes) | 393216 |
| batch-inversion buffers | 163840 |
| **peak total** | **50121123225078589664311225664257177559856** |

`log2(peak) = 135.2025425416206`, below the incumbent baseline's
`2^136.000001` bytes. The table is pre-allocated with a load factor of 0.5,
so there is no rehash and no growth-phase peak. The slot index needs 129 bits
(`log2(2N) = 128.616`); the multi-word addressing is charged
inside the per-step table item.

## 6. Break-even

With the cap `N = 0.766152*sqrt(r)` and the outside-of-the-walk
work of 34,710,848 instructions, the score is
`log2(N * (1 + extras/1000) + 34.7M/1000)`. The score depends on the cap only through the walk constant `c*` that sizes
it, so the break-even is a table over `c*` (with the claimed probability
0.40 and the 340 Ir of extras):

| `c*` | cap `N` | score |
|---|---|---|
| 0.92 | 252475167296268861773322754897578025055 | 127.991642 |
| 0.93 | 255219462592967436357815393537769090545 | 128.007239 |
| 0.94 | 257963757889666010942308032177960156035 | 128.022669 |
| 0.95 | 260708053186364585526800670818151221524 | 128.037936 |

With the conservative `c* = 0.95` the score is `128.037936`; with the
measured point estimate `c* = 0.93` it is `128.007239`. Even in the
limit of an **ideal** walk (`c* = c_ideal = 0.886227`, i.e. the assumption the
referee refuted for v5) the same accounting gives `127.937685` with the
340 Ir of extras and `127.515452` with zero extras. The
rank-398 threshold `127.600` is therefore reachable only by an ideal walk with
literally zero per-step extras - that is, by no honest generic rho attack
under this cost convention. This candidate family is stuck around `128`, and
the score difference to the field leader (`122.466307`) is a difference of
*algorithm*, not of accounting: the leader's note reports an end-to-end
instruction budget of `2^132.432092` for its `secp256k1-r8-r3`
paired-butterfly construction, which is below the cost of the `2^128` group
additions a rho walk needs - i.e. the leader is not doing a generic
discrete-log walk at all.

## 7. What is charged and what is not

* All work is charged: preprocessing, the full capped walk (including
  failures, degenerate and spurious collisions), mixing, table lookups and
  inserts, memory addressing, recovery, verification, output.
* The 4096 parallel walks are summed, never divided by a parallel
  speed-up; elapsed time does not define the score.
* No amortisation across challenges, no multi-processor transfer, no advice
  is reused between targets.
* The mixer is cheap on purpose and is disclosed as such.
