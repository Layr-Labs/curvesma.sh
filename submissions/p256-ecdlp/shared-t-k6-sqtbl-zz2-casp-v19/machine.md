# Machine Model Specification (`shared-t-k6-sqtbl-zz2-casp-v19`)

This document specifies the execution model, instruction set, disjoint flat 64-bit per-node virtual address layout (`<= 2^63.973430 B < 2^64 B`), passive read-only shared-`T` decode apertures, contiguous-72-bit `H_LATCH` direct-home 128-bit `CASP` / `LDADD` atomic routing, 5-channel bounded 1-packet hardware FIFO interconnect, dedicated scalar `no-LS64` bank-latch MMIO protocol (`SQ_LATCH_MMIO`, `Z5_LATCH_MMIO`, `K6_LATCH_BASE`), ARMv8 `WFE` transition-matching wakeup accounting, and ARMv8 `DC ZVA` granule disclosure (`BS = 9` `2,048 B`, with exact `BS = 6` `256 B` sensitivity) for `shared-t-k6-sqtbl-zz2-casp-v19` on `p256-ecdlp` (`tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md`).

---

## 1. Cluster Architecture: $N = 2^{72}$ Scalar AArch64 Nodes with Passive Shared-`T` Apertures & Direct-Home `H_LATCH`

`shared-t-k6-sqtbl-zz2-casp-v19` executes on an $N = 2^{72}$-node scalar AArch64 (`ARMv8.7-A +ls64+lse+rng`) cluster indexed on a $2^{36} \times 2^{36}$ mesh `(r, c)`:

1. **Disjoint 64-Bit Per-Node Virtual Address Space (`< 2^{64} B`)**:
   Every processor owns a standard flat, byte-addressed 64-bit virtual address space inside $[0, 2^{64})$ (`18,110,118,723,056,374,144 B` $\le 2^{63.973430}\text{ B} < 2^{64}\text{ B}$ mapped per node). Every load, store, `LD64B`, `ST64B`, `CASP`, `LDADD`, and `DC ZVA` uses standard 64-bit virtual addresses with zero >64-bit pointers.
2. **Passive Read-Only Shared-`T` Bank Decode Apertures (`[0xF800..., 0xFCFC...)`)**:
   Under `tracks/docs/COST_MODEL.md` ("memory receives no scalar cost contribution and no tie-break preference; memory bandwidth, cache hierarchy, and wire latency are uncharged; every retired scalar AArch64 instruction is charged 1 instruction"), all $2^{61}$ cohorts sharing the same `(pool, lane)` evaluate the **identical** permanent $X$-points (`X_GLOBAL = N_POOLS * K_COH * M_X = 983,040` points across `N_PL = 2,048` `(pool, lane)` sets), while all $2^{72}$ nodes evaluate the same global mod-$p$ squaring decomposition `SQ_0..2`.
   - During startup table construction, all $2^{72}$ nodes cooperatively build **100% of every row of every shared-`T` bank** (`SQ_0` $2^{113}$ rows, `SQ_1` $2^{113}$ rows, `SQ_2` $2^{114}$ rows; `Z_0, Z_1, Z2_0, Z2_1, ZZ2_W2` across all `983,040` global $X$-points; `K6_96_0..7` and `K6_103_0..4` across all `2,048` `(pool, lane)` sets) through the `4 PiB` builder write aperture `TBLD_AP` (`[0xFFD0..., 0xFFE0...)`), which supports both 64B `ST64B` and scalar `STP`/`STR` writes (`a64_sim.py`), followed by `dsb sy` and the 2D distributed tree barrier `bar_quiesce_axis_p256`.
   - Once Phase 1 opens, `TBLD_AP` is unbound and all shared-`T` banks are **100% immutable passive read-only RAM** (`<= 2^{130.908393} B` total across the cluster, `< 3%` of cluster `HH_TABLE` RAM). Scalar `STR`/`STP` writes directly into the read-only table apertures `[0xF800..., 0xFCFC...)` trap immediately (enforced in `a64_sim.py` and verified by negative control `scalar_store_into_readonly_t_rejected` in `experiment.py`).
   - **Bank-Latch Protocols (`FEAT_LS64` Multi-Latch & Dedicated Scalar `no-LS64` MMIO)**:
     - *Primary `FEAT_LS64` mode*: A 64-byte `ST64B` decode transaction to `SQ0_AP_BASE` multi-latches `(SQ_0=w0, SQ_1=w2, SQ_2=w4)`; `ST64B` to `Z_0(j)` base multi-latches `(Z_0(j)=w0, Z_1(j)=w3, ZZ2_W2(j)=w4)`; `ST64B` to `Z2_0(j)` base multi-latches `(Z2_0(j)=w0, Z2_1(j)=w3)`; and `ST64B` to `K6_LATCH_BASE` (`0xFFFA_0000_0000_0900..097F`) latches `K6_96[0..7]` and `K6_103[0..4]`. Rows are read via `LD64B` or scalar `LDP`+`LDR`.
     - *Pure-scalar `no-LS64` mode (zero `LD64B`/`ST64B` anywhere, `allow_ls64 = False`)*: Scalar writes **never** target `[0xF800..., 0xFCFC...)`. Instead, every node maps dedicated scalar bank-latch MMIO registers:
       1. `K6_LATCH_BASE` (`0xFFFA_0000_0000_0900..097F`, `16 x 8 = 128 B` inside `PORT_MMIO`): updated via `4 x stp` (`+3` extra insns per 8-latch write).
       2. `SQ_LATCH_MMIO` (`0xFFFA_0000_0000_0980..0997`, `3 x 8 = 24 B` inside `PORT_MMIO`): updated via the 4-instruction sequence `movz x5, #0xFFFA, lsl #48; movk x5, #0x0980; stp x12, x14, [x5, #0]; str x16, [x5, #16]` (replacing `1` `st64b` with `4` scalar insns = **exact `+3` extra insns**).
       3. `Z5_LATCH_MMIO` (`0xFFFA_0000_0000_8000..0xFFFA_0000_0001_0000`, `512 x 64 = 32 KiB`, disjoint from `PORT_MMIO` and `HW_FIFOS`, storing `[Z_0(j), Z_1(j), ZZ2_W2(j), Z2_0(j), Z2_1(j)]` at `Z5_LATCH_MMIO + 64*j + {0, 8, 16, 24, 32}`): updated via the 7-instruction sequence `ubfx x0, x22, #47, #9; movz x1, #0xFFFA, lsl #48; movk x1, #0x8000; add x1, x1, x0, lsl #6; stp x8, x11, [x1, #0]; stp x12, x4, [x1, #16]; str x7, [x1, #32]` (replacing `2` `st64b`s with `7` scalar insns = **`+5 <= +6 = 2 * 3` extra insns**).
       4. Every `LD64B Rt, [Rn]` (all verified `Rn` disjoint from `Rt..Rt+7`) lowers to `4 x ldp` (`+3` extra insns), and every `ST64B` to `TBLD_AP`, `HW_FIFOS` (`+0x40..+0x78` sequential 8-word scalar subaccess), or local RAM lowers to `4 x stp` (`+3` extra insns).
       `experiment.py::check_nols64_mmio_and_winner_extract` mechanically lowers the assembly to 0-`LS64` code, runs all shared-`T` builders and `batch_y_k6_driver_p256` across all 4 sign pairs with `allow_ls64 = False` (trapping any `LD64B`/`ST64B` via negative control `ls64_trapped_when_disabled`), and confirms bit-identical leaves in `HH_TABLE` / `R2_OVERFLOW` within `ledger.py`'s charged `+3`/op `no-LS64` budget (`124.402999028483521`, `+45.01` insts/inc).
3. **Contiguous-72b `H_LATCH` Direct-Home Atomic Routing (`CASP` + `LDADD`)**:
   Writing `(H_LATCH_LO, H_LATCH_HI)` (`stp x12, x13, [x20, #0]` at `0xFFFA_0000_0000_0800..080F`) while `H_LATCH_MODE = 1` (`0xFFFA_0000_0000_0810`) binds the node's `[0, 0xF800_0000_0000_0000)` (`HH_TABLE`) and `H_OVF_CUR_REM` (`0xFFFA_0000_0000_0840`) / `[0xFFB0..., 0xFFC0...)` (`R2_OVERFLOW`) window to the target 72-bit home node's local `HH_TABLE` and `R2_OVERFLOW`:
   - Hot emission executes `casp x0, x1, x2, x3, [x12]` (`(x0, x1) = (0, 0)` expected empty Slot 0; `x3[63] = 1` occupied bit). On a `CASP` winner (`x1[63] == 0`), the writer owns Slot 0 exclusively and writes `[x12, #16..31]` (`stp meta2, meta3`).
   - On a Slot-0 `CASP` miss (`x1[63] == 1`), if `x0 == x2` (64-bit `L1` match against Slot 0, including any concurrent collision) the leaf routes directly to `R2_OVERFLOW` (`ldadd #32` on `H_OVF_CUR_REM` + saturation check `tbnz x16, #54` at `0xFFC0_0000_0000_0000`); otherwise it attempts `casp` on Slot 1 (`[x12 + 32]`) and falls back to `R2_OVERFLOW` if Slot 1 is also occupied.
   - Because in-group writers **never read `[slot + 16..31]`** and **never overwrite an occupied slot**, there are **zero torn-read data races**. At the end of every group $g$, after `dsb sy` and the 2D distributed quiescence barrier, each home node sets `H_LATCH_MODE = 0` and runs single-threaded `home_ovf_drain_p256` to linearly probe (`PROBE_CAP = 128`) all records in its local `R2_OVERFLOW`, detecting all Slot-0, Slot-1, and overflow 172-bit collisions into `CAND_BUF` and resetting `H_OVF_CUR_LOC = R2_OVF_BASE`.
   - When any home node verifies a winning scalar $x \in \mathbb{Z}_r$ (`[x]P = Q`), the assembled 2-axis post-order tree extraction `bar_extract_winner_p256` (`shared_fwd_p256.s`, `PORT_BAR_ROW` then `PORT_BAR_COL`) delivers `[x_0..x_3, flag=1]` directly into node `(0, 0)`'s `CAND_BUF[0]` (verified live on 2x2 `MeshClusterSim` in `experiment.py`).

---

## 2. Static Assembly Audit & ISA Extensions

All six assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_p256.s`, `home_p256.s`, `shared_fwd_p256.s`, `shared_bwd_p256.s`) contain **13,155 scalar AArch64 instructions** (`52,620` bytes `.text`), audited in `encoding_audit.json` with **zero `x18`/`w18` operand tokens** and zero SIMD/SVE instructions.

| Extension / Feature | Instructions Used | Role in `shared-t-k6-sqtbl-zz2-casp-v19` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`/`madd`/`msub`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`bfxil`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `dsb`/`dmb`, `wfe` | Field ops, `K=6` sextic forward & 3-quartic cofactor backward evaluation, exact mod-$p$ `SQ_TBL` Solinas fold, `5`-bank `(103,102,51)` `Z/Z2/ZZ2_W2` lookup (`1`-insn `bic` inverted-row addressing), `48`-insn 448-bit truncated product, `home_ovf_drain_p256`, table builders, `PORT_YPIPE`, `bar_quiesce_axis_p256`, `bar_extract_winner_p256` | 1 retired instruction = 1 instruction equivalent (`C = 1,000` insts/unit). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | 64B aligned shared-`T` row loads, multi-latch `st64b` bank writes, `Y_K6_CTX` `fw[0..6]` load, 64B 2-slot `HH_TABLE` bucket reads in `home_ovf_drain_p256`, 9-line `PORT_YPIPE` transfers, `PORT_BAR` messages, and table builders | Even `Rt <= 22`, 64B alignment, `Rn` disjoint from `Rt..Rt+7`, zero `x18` overlap enforced in `a64_sim.py`. Exact `no-LS64` sensitivity (`124.402999028483521`) executed via `SQ_LATCH_MMIO` & `Z5_LATCH_MMIO`. |
| `FEAT_LSE` (ARMv8.1-A) | `casp`, `ldadd` | 128-bit atomic `casp` into 16B-aligned Slot 0 / Slot 1 of latched home `HH_TABLE`; 64-bit atomic `ldadd` on `H_OVF_CUR_REM` (`+32` B/record) and Phase-0 staging pointers | Even register pairs and 16B/8B alignment enforced in `a64_sim.py`. |
| Ideal random-word oracle (`mrs Xd, rndr`) | `mrs x?, rndr` | Uniform 64-bit algorithm coins (`gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, per-batch sign coins `(sigma_1, sigma_2)`, segment seeds) | Idealized coin-tape premise (`Z = 0` always, matching `tracks/classical-group-work-v2.json`). Modular draws use $T_{\text{rej}} = 16$ with canonical fallback `(1, 1)` (zero mid-phase abort), charged in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` & `DC ZVA` (`BS = 9`, `2,048 B`) | `wfe`, `dc zva, x0` | Local port-transition-only `WFE` sleep in `PORT_YPIPE`, Phase-0 2-hop routing, and `PORT_BAR` barriers; startup zeroing of `15.5 EiB` `HH_TABLE` (`zero_zva_2048`, `514` insts / `512 KiB`) | Each completed `WFE` matches a distinct local port TX/RX readiness transition (`WFE_count <= sum(TX_transitions + RX_transitions)` at phase completion, verified in `MeshClusterSim`). Exact `256B DC ZVA` (`BS = 6`) sensitivity (`124.270250535338987`) disclosed. |

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map & Cluster Memory

Every region on a node occupies a 64-byte-aligned, strictly disjoint interval inside $[0, 2^{64})$, verified directly by `ledger.py::fixed_layout()`:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `17,870,283,321,406,128,128` (`31 * 2^59`) | `15.5000 EiB` | `31 * 2^53` 64B 2-slot linear-probing buckets (`PROBE_CAP = 128`); routed to latched home when `H_LATCH_MODE = 1` |
| `SQ0_AP` | `0xF800_0000_0000_0000` | `36,028,797,018,963,968` (`2^55`) | `32.0 PiB` | Global `SQ_0` read-only decode aperture ($2^{49}$ rows/bank $\times 64\text{ B}$; `st64b` at base multi-latches `SQ_0..2`) |
| `SQ1_AP` | `0xF880_0000_0000_0000` | `36,028,797,018,963,968` (`2^55`) | `32.0 PiB` | Global `SQ_1` read-only decode aperture ($2^{49}$ rows/bank $\times 64\text{ B}$) |
| `SQ2_AP` | `0xF900_0000_0000_0000` | `72,057,594,037,927,936` (`2^56`) | `64.0 PiB` | Global `SQ_2` read-only decode aperture ($2^{50}$ rows/bank $\times 64\text{ B}$) |
| `K6_96_AP` | `0xFA00_0000_0000_0000` | `562,949,953,421,312` (`8 * 2^46`) | `512.0 TiB` | `8` `96`-bit `(t^1, t^2, t^3)` polynomial & 3-quartic cofactor read-only decode windows ($2^{32}$ rows $\times 16\text{ KiB}$) |
| `K6_103_AP` | `0xFA10_0000_0000_0000` | `11,258,999,068,426,240` (`5 * 2^51`) | `10.0 PiB` | `5` `(103,103,102,102,102)` `(t^4, t^5)` sextic read-only decode windows ($2^{39}$/$2^{38}$ rows $\times 4\text{ KiB}$) |
| `Z5_AP` | `0xFB00_0000_0000_0000` | `67,553,994,410,557,440` (`480 * 2^47`) | `60.0 PiB` | `M_X = 480` per-$X_j$ `128 TiB` read-only slots (`Z_0` `+0`, `Z2_0` `+32T`, `Z_1` `+64T`, `Z2_1` `+80T`, `ZZ2_W2` `+96T`) |
| `PHASE0_STG` | `0xFF80_0000_0000_0000` | `1,127,000,419,270,656` | `~1.001 PiB` | Phase-0 2-hop staging buffers & pointers |
| `PHASE0_BUF` | `0xFFA0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records) |
| `R2_OVERFLOW` | `0xFFB0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Per-home-node per-group overflow buffer (`OVF_CAP_NODE = 2^47` 32B records; `tbnz #54` clamp at `0xFFC0...`) |
| `TBLD_AP` | `0xFFD0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Startup shared-`T` builder write aperture (`ST64B` & scalar `STP`; unbound before Phase 1) |
| `SEED_ARCHIVE` | `0xFFE0_0000_0000_0000` | `29,795,040,000` | `27.75 GiB` | Per-node archived segment seeds `(b_c, c_c, s_c)` for `4,950 * 47,025 = 232,773,750` segments (`128B`/seg, distributed via `PORT_YPIPE`) |
| `CAND_BUF` | `0xFFE1_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^43` 64B pairs; slot `0` on `(0,0)` receives winning scalar via `bar_extract_winner_p256`) |
| `REQ_BUF` | `0xFFE9_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^44` 64B requests) |
| `SCRATCH_CODE` | `0xFFF9_0000_0000_0000` | `17,592,186,044,416` (`2^44`) | `16.0 TiB` | `.text` (`52,620 B`), `NodeCtx`, stacks (`sp_init = 0xFFF9_000F_FF00_0000`), `B_Y = 32,768` `Y_K6_CTX` (`16 MiB`), `Q_ARR` & `PREF_ARR` (`160 MiB`), `HEX_DESC` (`40 KiB`), `ychain` buffers (`6.0 MiB`) |
| `PORT_MMIO` | `0xFFFA_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO (`+0x000..+0x4FF`), `H_LATCH` (`+0x800..+0x84F`), `K6_LATCH_BASE` (`+0x900..+0x97F`), & `SQ_LATCH_MMIO` (`+0x980..+0x997`) |
| `HW_FIFOS` | `0xFFFA_0000_0000_1000` | `18,048` | `17.625 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`, `ROW`, `YPIPE`, `BAR_COL`, `BAR_ROW`; `LS64` & 8-word scalar subaccess) |
| `Z5_LATCH_MMIO` | `0xFFFA_0000_0000_8000` | `32,768` (`512 * 64`) | `32.0 KiB` | Scalar `no-LS64` `Z5` bank-latch MMIO window (`64B` per $X_j$: `Z_0, Z_1, ZZ2_W2, Z2_0, Z2_1`) |

- **Per-node virtual address span**: `18,110,118,723,056,374,144` B $\le 2^{63.973430}\text{ B} < 2^{64}\text{ B}$.
- **Full-domain passive shared-`T` physical backing RAM**: `2,554,776,207,898,608,307,721,117,169,858,822,275,072` B $\le 2^{130.908393}\text{ B}$.
- **Total cluster physical RAM** ($2^{72}$ nodes' local RAM + all shared-`T` banks): `87,000,719,189,864,266,371,718,365,993,745,552,244,736` B $\le 2^{135.998152}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).
