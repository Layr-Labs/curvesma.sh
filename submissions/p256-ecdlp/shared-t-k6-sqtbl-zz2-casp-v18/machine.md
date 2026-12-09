# Machine Model Specification (`shared-t-k6-sqtbl-zz2-casp-v18`)

This document specifies the exact execution model, instruction set, disjoint flat 64-bit per-node virtual address layout (`<= 2^63.973430 B < 2^64 B`), passive read-only shared-`T` decode apertures, contiguous-72-bit `H_LATCH` direct-home 128-bit `CASP` / `LDADD` atomic routing, 5-channel bounded 1-packet hardware FIFO interconnect (with both `FEAT_LS64` and `no-LS64` scalar subaccess protocols), ARMv8 `WFE` wakeup semantics, ARMv8 `DC ZVA` granule disclosure (`BS = 9` `2,048 B`, with exact `BS = 6` `256 B` sensitivity), `no-LS64` sensitivity, and strict local-RAM-only `pure_grid72` sensitivity for `shared-t-k6-sqtbl-zz2-casp-v18` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md`).

---

## 1. Cluster Architecture: $N = 2^{72}$ Scalar AArch64 Nodes with Passive Shared-`T` Apertures & Direct-Home `H_LATCH`

`shared-t-k6-sqtbl-zz2-casp-v18` executes on an $N = 2^{72}$-node scalar AArch64 (`ARMv8.7-A +ls64+lse+rng`) cluster indexed on a $2^{36} \times 2^{36}$ mesh `(r, c)`:

1. **Disjoint 64-Bit Per-Node Virtual Address Space (`< 2^{64} B`)**:
   Every processor owns a standard flat, byte-addressed 64-bit virtual address space inside $[0, 2^{64})$ (`18,110,118,723,056,341,376 B` $\le 2^{63.973430}\text{ B} < 2^{64}\text{ B}$ mapped per node). Every load, store, `LD64B`, `ST64B`, `CASP`, `LDADD`, and `DC ZVA` uses standard 64-bit virtual addresses with zero >64-bit pointers.
2. **Passive Read-Only Shared-`T` Bank Decode Apertures (`[0xF800..., 0xFCFC...)`)**:
   Under `tracks/docs/COST_MODEL.md` ("memory receives no scalar cost contribution and no tie-break preference; memory bandwidth, cache hierarchy, and wire latency are uncharged; every retired scalar AArch64 instruction is charged 1 instruction"), all $2^{61}$ cohorts sharing the same `(pool, lane)` evaluate the **identical** permanent $X$-points (`X_GLOBAL = N_POOLS * K_COH * M_X = 983,040` points across `N_PL = 2,048` `(pool, lane)` sets), while all $2^{72}$ nodes evaluate the same global mod-$p$ squaring decomposition `SQ_0..2`.
   - During startup table construction, all $2^{72}$ nodes cooperatively build **100% of every row of every shared-`T` bank** (`SQ_0` $2^{113}$ rows, `SQ_1` $2^{113}$ rows, `SQ_2` $2^{114}$ rows; `Z_0, Z_1, Z2_0, Z2_1, ZZ2_W2` across all `983,040` global $X$-points; `K6_96_0..7` and `K6_103_0..4` across all `2,048` `(pool, lane)` sets) through the `4 PiB` builder write aperture `TBLD_AP` (`[0xFFD0..., 0xFFE0...)`), followed by `dsb sy` and the 2D distributed tree barrier `bar_quiesce_axis_p256`.
   - Once Phase 1 opens, all shared-`T` banks are **100% immutable passive read-only RAM** (`<= 2^{130.908393} B` total across the cluster, `< 3%` of cluster `HH_TABLE` RAM). Each node selects the upper 64-bit bank index of a >64-bit table by writing its local bank-latch register (or multi-latch `ST64B` decode target: `SQ0_AP_BASE` latches `(SQ_0=w0, SQ_1=w2, SQ_2=w4)`; `Z_0(j)` base latches `(Z_0=w0, Z_1=w3, ZZ2_W2=w4)`; `Z2_0(j)` base latches `(Z2_0=w0, Z2_1=w3)`; `K6_LATCH_BASE` latches `K6_96[0..7]` and `K6_103[0..4]`) and reads 64B rows via `LD64B` / `LDP`+`LDR` inside its disjoint `< 2^{64}` decode apertures. Scalar writes into read-only `T` apertures trap immediately (enforced in `a64_sim.py` and tested in `experiment.py`).
3. **Contiguous-72b `H_LATCH` Direct-Home Atomic Routing (`CASP` + `LDADD`)**:
   Writing `(H_LATCH_LO, H_LATCH_HI)` (`stp x12, x13, [x20, #0]` at `0xFFFA_0000_0000_0800..080F`) while `H_LATCH_MODE = 1` (`0xFFFA_0000_0000_0810`) binds the node's `[0, 0xF800_0000_0000_0000)` (`HH_TABLE`) and `H_OVF_CUR_REM` (`0xFFFA_0000_0000_0840`) / `[0xFFB0..., 0xFFC0...)` (`R2_OVERFLOW`) window to the target 72-bit home node's local `HH_TABLE` and `R2_OVERFLOW`:
   - Hot emission executes `casp x0, x1, x2, x3, [x12]` (`(x0, x1) = (0, 0)` expected empty Slot 0; `x3[63] = 1` occupied bit). On a `CASP` winner (`x1[63] == 0`), the writer owns Slot 0 exclusively and writes `[x12, #16..31]` (`stp meta2, meta3`).
   - On a Slot-0 `CASP` miss (`x1[63] == 1`), if `x0 == x2` (64-bit `L1` match against Slot 0, including any concurrent collision!) the leaf routes directly to `R2_OVERFLOW` (`ldadd #32` on `H_OVF_CUR_REM` + saturation check `tbnz x16, #54` at `0xFFC0_0000_0000_0000`); otherwise it attempts `casp` on Slot 1 (`[x12 + 32]`) and falls back to `R2_OVERFLOW` if Slot 1 is also occupied.
   - Because in-group writers **never read `[slot + 16..31]`** and **never overwrite an occupied slot**, there are **zero torn-read data races**. At the end of every group $g$, after `dsb sy` and the 2D distributed quiescence barrier, each home node sets `H_LATCH_MODE = 0` and runs single-threaded `home_ovf_drain_p256` to linearly probe (`PROBE_CAP = 128`) all records in its local `R2_OVERFLOW`, detecting all Slot-0, Slot-1, and overflow 172-bit collisions into `CAND_BUF` and resetting `H_OVF_CUR_LOC = R2_OVF_BASE`.
4. **Transparent Sensitivity Disclosures (`no-LS64`, `256B DC ZVA`, and `pure_grid72`)**:
   To ensure complete comparability across every architectural reading of `COST_MODEL.md`, `ledger.py` computes exact pure-`Fraction` bounds for:
   - Primary `v18` (`FEAT_LS64`, `2,048B DC ZVA`, shared-`T` + `H_LATCH`): **`124.248138260426464`** (`3882754320638327/31250000000000`, **`-326.60 mbit`** vs live `#1` SOTA `v16`).
   - `no-LS64` (`+3` insns per `ld64b`/`st64b` across all kernels and all full-domain table builders): **`124.394547419633707`** (`+45.01` insts/inc).
   - `256B DC ZVA` (`DCZID_EL0.BS = 6`): **`124.260981735211659`** (`+3.84` insts/inc).
   - Strict local-RAM-only `pure_grid72` (zero shared-`T` apertures, zero `H_LATCH` remote atomics, 100% private per-node RAM + 2-hop bounded-FIFO mesh on retained assembled kernels): **`124.546679613734097`**.

---

## 2. Static Assembly Audit & ISA Extensions

All six assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_p256.s`, `home_p256.s`, `shared_fwd_p256.s`, `shared_bwd_p256.s`) contain **13,095 scalar AArch64 instructions** (`52,380` bytes `.text`), audited in `encoding_audit.json` with **zero `x18`/`w18` operand tokens** and zero SIMD/SVE instructions. (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_p256.s`, and `home_p256.s` were additionally assembled under `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c`; all 6 units are verified by `a64_sim.py`'s strict ISA parser, alignment, `CASP` even-pair, `LD64B` register-overlap, and zero-`x18` checks, as `clang`/`llvm-mc` are not installed on the build host.)

| Extension / Feature | Instructions Used | Role in `shared-t-k6-sqtbl-zz2-casp-v18` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`/`madd`/`msub`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`bfxil`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `dsb`/`dmb`, `wfe` | Field ops, `K=6` sextic forward & 3-quartic cofactor backward evaluation, exact mod-$p$ `SQ_TBL` Solinas fold, `5`-bank `(103,102,51)` `Z/Z2/ZZ2_W2` lookup (`1`-insn `bic` inverted-row addressing), `48`-insn 448-bit truncated product, `home_ovf_drain_p256` 128-step linear prober, table builders (`tbld_sq`, `tbld_k6_2col`, `tbld_c1`, `tbld_comb`), cohort `PORT_YPIPE`, distributed binary-tree quiescence barriers | 1 retired instruction = 1 instruction equivalent (`C = 1,000` insts/unit). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | 64B aligned shared-`T` row loads, multi-latch `st64b` bank writes, `Y_K6_CTX` `fw[0..6]` load, 64B 2-slot `HH_TABLE` bucket reads in `home_ovf_drain_p256`, 9-line `PORT_YPIPE` transfers, `PORT_BAR` messages, and table builders | Even `Rt <= 22`, 64B alignment, `Rn` disjoint from `Rt..Rt+7`, zero `x18` overlap enforced in `a64_sim.py`. Exact `no-LS64` sensitivity (`124.394547419633707`) disclosed. |
| `FEAT_LSE` (ARMv8.1-A) | `casp`, `ldadd` | 128-bit atomic `casp x0, x1, x2, x3, [x12]` into 16B-aligned Slot 0 / Slot 1 of latched home `HH_TABLE`; 64-bit atomic `ldadd` on `H_OVF_CUR_REM` (`+32` B per overflow record) and Phase-0 staging pointers | Even register pairs `Xs, Xs+1` and `Xt, Xt+1` and 16B alignment enforced in `a64_sim.py`. |
| Ideal random-word oracle (`mrs Xd, rndr`) | `mrs x?, rndr` | Uniform 64-bit algorithm coins (`gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, per-batch Theorem-1 sign coins `(sigma_1, sigma_2)`, segment seeds) | Idealized coin-tape premise (`Z = 0` always, matching `tracks/classical-group-work-v2.json`). Modular draws in $\mathbb{F}_p, \mathbb{F}_r$ use bounded rejection $T_{\text{rej}} = 16$ charged in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` & `DC ZVA` (`BS = 9`, `2,048 B`) | `wfe`, `dc zva, x0` | Local port-transition-only `WFE` sleep in `PORT_YPIPE`, Phase-0 2-hop routing, and `PORT_BAR` barriers; startup zeroing of `15.5 EiB` `HH_TABLE` (`zero_zva_2048`, `514` insts / `512 KiB`) | `WFE_count <= sum(TX_transitions + RX_transitions)` verified in `MeshClusterSim`. Exact `256B DC ZVA` (`BS = 6`) sensitivity (`124.260981735211659`) disclosed. |

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map & Cluster Memory

Every region on a node occupies a 64-byte-aligned, strictly disjoint interval inside $[0, 2^{64})$, verified directly by `ledger.py::fixed_layout()`:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `17,870,283,321,406,128,128` (`31 * 2^59`) | `15.5000 EiB` | `31 * 2^53` 64B 2-slot linear-probing buckets (`PROBE_CAP = 128`); routed to latched home when `H_LATCH_MODE = 1` |
| `SQ0_AP` | `0xF800_0000_0000_0000` | `36,028,797,018,963,968` (`2^55`) | `32.0 PiB` | Global `SQ_0` decode aperture ($2^{49}$ rows/bank $\times 64\text{ B}$; `st64b` at base multi-latches `SQ_0..2`) |
| `SQ1_AP` | `0xF880_0000_0000_0000` | `36,028,797,018,963,968` (`2^55`) | `32.0 PiB` | Global `SQ_1` decode aperture ($2^{49}$ rows/bank $\times 64\text{ B}$) |
| `SQ2_AP` | `0xF900_0000_0000_0000` | `72,057,594,037,927,936` (`2^56`) | `64.0 PiB` | Global `SQ_2` decode aperture ($2^{50}$ rows/bank $\times 64\text{ B}$) |
| `K6_96_AP` | `0xFA00_0000_0000_0000` | `562,949,953,421,312` (`8 * 2^46`) | `512.0 TiB` | `8` `96`-bit `(t^1, t^2, t^3)` polynomial & 3-quartic cofactor decode windows ($2^{32}$ rows $\times 16\text{ KiB}$) |
| `K6_103_AP` | `0xFA10_0000_0000_0000` | `11,258,999,068,426,240` (`5 * 2^51`) | `10.0 PiB` | `5` `(103,103,102,102,102)` `(t^4, t^5)` sextic decode windows ($2^{39}$/$2^{38}$ rows $\times 4\text{ KiB}$) |
| `Z5_AP` | `0xFB00_0000_0000_0000` | `67,553,994,410,557,440` (`480 * 2^47`) | `60.0 PiB` | `M_X = 480` per-$X_j$ `128 TiB` slots (`Z_0` `+0`, `Z2_0` `+32T`, `Z_1` `+64T`, `Z2_1` `+80T`, `ZZ2_W2` `+96T`) |
| `PHASE0_STG` | `0xFF80_0000_0000_0000` | `1,127,000,419,270,656` | `~1.001 PiB` | Phase-0 2-hop staging buffers & pointers |
| `PHASE0_BUF` | `0xFFA0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records) |
| `R2_OVERFLOW` | `0xFFB0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Per-home-node per-group overflow buffer (`OVF_CAP_NODE = 2^47` 32B records; `tbnz #54` clamp at `0xFFC0...`) |
| `TBLD_AP` | `0xFFD0_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Startup shared-`T` builder write aperture (unbound & disabled before Phase 1) |
| `SEED_ARCHIVE` | `0xFFE0_0000_0000_0000` | `29,795,040,000` | `27.75 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `4,950 * 47,025 = 232,773,750` segments (`128B`/seg) |
| `CAND_BUF` | `0xFFE1_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^43` 64B candidate pairs) |
| `REQ_BUF` | `0xFFE9_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^44` 64B requests) |
| `SCRATCH_CODE` | `0xFFF9_0000_0000_0000` | `17,592,186,044,416` (`2^44`) | `16.0 TiB` | `.text` (`52,380 B`), `NodeCtx`, stacks (`sp_init = 0xFFF9_000F_FF00_0000`), `B_Y = 32,768` `Y_K6_CTX` (`16 MiB`), `Q_ARR` & `PREF_ARR` (`160 MiB`), `HEX_DESC` (`40 KiB`), `ychain` buffers (`6.0 MiB`) |
| `PORT_MMIO` | `0xFFFA_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO (`+0x000..+0x4FF`) + `H_LATCH` & `K6_LATCH_BASE` MMIO registers (`+0x800..+0x97F`) |
| `HW_FIFOS` | `0xFFFA_0000_0000_1000` | `18,048` | `17.625 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`, `ROW`, `YPIPE`, `BAR_COL`, `BAR_ROW`) |

- **Per-node virtual address span**: `18,110,118,723,056,341,376` B $\le 2^{63.973430}\text{ B} < 2^{64}\text{ B}$.
- **Full-domain passive shared-`T` physical backing RAM**: `2,554,776,207,898,608,307,721,117,169,858,822,275,072` B $\le 2^{130.908393}\text{ B}$.
- **Total cluster physical RAM** ($2^{72}$ nodes' local RAM + all shared-`T` banks): `87,000,719,189,864,111,629,213,455,321,211,189,854,208` B $\le 2^{135.998152}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).
