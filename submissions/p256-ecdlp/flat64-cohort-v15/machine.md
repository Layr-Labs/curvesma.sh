# Machine Model Specification (`flat64-cohort-v15`)

This document fixes the exact execution model, instruction set, flat 64-bit per-node memory map, ideal random-word premise, 5-channel bounded 1-packet hardware FIFO interconnect (with both `FEAT_LS64` and `no-LS64` scalar subaccess protocols), ARMv8 `WFE` wakeup semantics, and `no-LS64` sensitivity for `flat64-cohort-v15` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json`).

---

## 1. Standard Flat 64-Bit `grid72` Cluster Architecture

`flat64-cohort-v15` runs on the standard flat 64-bit 2D mesh **`grid72`**:

- **Topology**: $N = 2^{72}$ identical scalar AArch64 processors arranged in a $2^{36} \times 2^{36}$ grid indexed by `(r, c)` with $r, c \in \{0, \dots, 2^{36}-1\}$.
- **Private flat 64-bit address space**: Each node $(r, c)$ owns a standard flat, byte-addressed private virtual address space inside $[0, 2^{64})$ (peak `< 15.0 EiB < 16.0 EiB = 2^{64} B`). Every load, store, `LD64B`, `ST64B`, `LDADD`, and `DC ZVA` executes against standard 64-bit addresses in the node's own local memory or its standard 4 KiB local MMIO port window.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** >64-bit local addressing, **no** shared global address space, **no** remote atomic (`CASP`/`LDADD`) memory access, and **no** out-of-band hardware global-quiescence oracle. All inter-node communication and distributed global quiescence detection execute exclusively via explicit, instruction-counted, deadlock-free scalar AArch64 kernels over five physically separate bounded 1-packet hardware FIFO ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`; `18,176 B` total hardware FIFO storage per node).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every node (including every `STATUS` poll, `wfe`, scheduler dispatch, and distributed binary-tree barrier instruction) is charged 1 instruction equivalent, summed across all $N = 2^{72}$ processors, and divided by $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit.

---

## 2. ISA Extensions & Disclosure (`no-LS64` Sensitivity & Scalar FIFO Protocol)

All four assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_p256.s`, `home_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **8,072 scalar AArch64 instructions** (`32,288` bytes `.text`), audited byte-for-byte in `encoding_audit.json`.

| Extension / Feature | Instructions Used | Role in `flat64-cohort-v15` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `wfe` | Field arithmetic (`63`-inst $4\times 4$ mul, `43`-inst $4\times 4$ sqr, `27`-inst `extr` P-256 MontRed, `27`-inst hot 1-word MontDelta [9-inst 1w MontRed] + 1-pass `5`-inst `fold2`, zero-frame `109`/`87`-inst `gfp_mul`/`gfp_sqr`), symmetric `bwd_pair_p256`/`bwd_pair_neg_p256` (`826` hot, $\sigma_2=\pm 1$), assembled `batch_y_driver_p256` (`20`/Y), LDEC table lookups, `9`-inst WC `neg_step` table builders, `844`-inst `relay1_block_p256` (source-packed `src_row`), `14.5 EiB` `umulh` bucket indexing, inlined `+4`-inst net Slot-1 fast path + `+3`-inst full-bucket init + `12`-inst byte-pointer `x29+=64` probing, level-ordered port schedulers, distributed binary-tree quiescence barriers | Core scalar AArch64 ISA (`1` inst each; every `wfe`, poll, and barrier instruction explicitly charged via Packet-Event Charging Theorem, `proof.md` Sec. 2.5). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64-byte aligned reads/writes for flat table rows, `efold_tbl`, `PQ_buf`, `B_next`, `[x19,#192]` emit-constants block, `yprep` lines, 128-record block transport, 64B 2-slot hash buckets, cohort `Y`-pipelining, and 64B `PORT_BAR` messages | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, zero `x18` overlap, base `Rn` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity (including explicit scalar FIFO subaccess protocol) reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x15, x14, [x12]` / `ldadd x25, x6, [x5]`) in `bwd_pair[_neg]_p256`, `relay1_block_p256`, `drain_relay1_var_p256` | Standard ARMv8.1-A scalar atomic on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coins `(sigma_1, sigma_2)`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the standard randomized-complexity coin tape of `tracks/classical-group-work-v2.json` ("fresh independent algorithm coins"): each `mrs Xd, rndr` always returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$). Hence `gate_p256` executes in `6` constant-time instructions with exact open probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$. Non-power-of-two draws in $\mathbb{F}_p, \mathbb{F}_p^*, \mathbb{F}_r, \mathbb{F}_r^*$ still use bounded modular rejection ($T_{\text{rej}} = 16$) charged explicitly in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` port wakeup | `wfe` + ARMv8 1-bit Event Register | Zero-busy-spin sleep inside all data schedulers and distributed binary-tree barrier kernels (`tx_row_sched`, `tx_col_sched`, `drain_tx_col/row_sched`, `ypipe_tx_entry`, `y_pipe_step`, `bar_drain_tx`, `bar_send`, `bar_recv`) | **Explicit local port-event premise (zero external barrier hardware):** The local port controller asserts the core's ARMv8 1-bit Event Register (`SEV`-equivalent) **strictly** on a `0 -> 1` transition of `RX_READY` or `TX_READY` on one of that node's 5 local hardware ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`), with zero spurious wakeups. By induction (`W(t) + E(t) <= T(t)`), total `wfe` executions on any node are strictly $\le \sum_{p=1}^5 (N_{\text{TX}}(p) + N_{\text{RX}}(p))$ with zero lost-wakeup races. |
| `DC ZVA` (`DCZID_EL0 = 256B`) | `dc zva, x0` | Startup zeroing of the `14.5 EiB` local `HH_TABLE` (`zero_zva_256`, 256x unrolled = `514` insts / `64 KiB`) | Standard AArch64 data-cache zero instruction at `256`-byte block size (`BS = 6`), charged in full inside `E_run` (`4.1007` insts/inc). |

### Exact `no-LS64` Sensitivity & Scalar FIFO Subaccess Protocol

Every hardware port aperture (`0x100` bytes, Section 4) exposes a standard 64-byte TX line register window at `[port + 0x40 .. +0x7F]` and a 64-byte RX line register window at `[port + 0xC0 .. +0xFF]`. Without `FEAT_LS64`:
- **RAM `ld64b Xt, [Xn]` / `st64b Xt, [Xn]`** is replaced 1-for-1 by four base ARMv8 `ldp`/`stp` instructions using scaled immediate offsets `#0, #16, #32, #48` off `Xn` (`+3` instructions, zero extra address instructions, zero extra registers).
- **FIFO `st64b Xt, [port + 0x40]`** is replaced 1-for-1 by four ascending `stp` instructions across `[port + 0x40, #0..#48]` (`+0x40..+0x78`): writing the 8th 64-bit word at `+0x78` commits the 64-byte line into the 1-packet TX FIFO (`+3` instructions, zero extra address arithmetic).
- **FIFO `ld64b Xt, [port + 0xC0]`** is replaced 1-for-1 by four ascending `ldp` instructions across `[port + 0xC0, #0..#48]` (`+0xC0..+0xF8`): reading the 8th 64-bit word at `+0xF8` pops/advances the 64-byte head line of the 1-packet RX FIFO (`+3` instructions, zero extra address arithmetic).

This exact sequential 8-word scalar subaccess protocol is implemented directly in `a64_sim.py::BoundedPort` and `PortBank` (rejecting out-of-order or mixed partial accesses) and executed live on all 5 port types in `experiment.py`. Charging `+3` instructions for every `ld64b` and `st64b` across the entire algorithm (leaf hot path, leader & follower cohort `Y`-pipeline, 2-hop block transport, home hot/cold probing, count-aware end-of-group partial drains, distributed `PORT_BAR` barriers, table builds, Phase-0 2-hop transport + partial drain + bounded tree collect, and worst-case continuation tail):

- **Added expected instructions per incidence**: `+98.94` insts/inc
- **Exact `no-LS64` total work bound**: **`124.835371329937692`** (`log2` target-group-operation equivalents), compared to **`124.592818749352253`** with `FEAT_LS64`.

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map

Every data structure and hardware port buffer on a node $(r, c)$ occupies a fixed, 64-byte-aligned, strictly non-overlapping region inside $[0, 2^{64})$. `ledger.py::fixed_layout()` asserts strict non-overlap and `< 2^{64}` containment directly:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `16,717,361,816,799,281,152` (`29 * 2^59`) | `14.5000 EiB` | `29 * 2^53` 64-byte 2-slot linear-probing buckets (`29 * 2^54` 32B slots; `PROBE_CAP = 128`); reused during Phase 0 as temporary radix-sort / Sidon-filter double buffer (`<= 1.0 EiB`) before `zero_zva_256` zeroes it |
| `TABLES` | `0xE800_0000_0000_0000` | `526,921,156,402,348,032` | `0.4570 EiB` | 6-window flat tables for `P_X = 36` pairs (`36` `tau0` + `72` `c1` of `5*2^43` rows + `72` `comb` of `11*2^42` rows, `64B`/row) |
| `HOP1_STAGE` | `0xF000_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-1 row staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP2_STAGE` | `0xF008_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-2 column staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP1_PTRS` | `0xF010_0000_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 1 |
| `HOP2_PTRS` | `0xF010_0080_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 2 |
| `PHASE0_BUF` | `0xF020_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records = `18x` mean) |
| `SEED_ARCHIVE` | `0xF060_0000_0000_0000` | `195,379,200,000` | `182.0 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `4,800 * 318,000 = 1,526,400,000` segments (`128B`/seg) |
| `CAND_BUF` | `0xF070_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^43` 64B candidate pairs) |
| `REQ_BUF` | `0xF080_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^44` 64B requests) |
| `SCRATCH_CODE` | `0xF0A0_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`32,288 B`), `NodeCtx` (`64 B`), `tree_cfg` (`80 B`), stack (`<= 752 B < 1 KiB`), strided-lane `lanes/steps/scr` (`3,145,856 B` = `3 MiB + 128 B` for `B_Y = 16,384`: `lanes` `1 MiB`, `steps` `1 MiB`, `scr` `1 MiB + 128 B` + `3,648 B` 16-pt Step 1–2 buffers), `yprep` batch (`10.0 MiB`), `PQ_buf` (`37.0 MiB`), `pair_meta`, `tau0_ptrs`, `eps_tab` (`448 B`) (total `~50.1 MiB << 256 MiB`) |
| `PORT_MMIO` | `0xF100_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO register window (`COL +0x000`, `ROW +0x100`, `YPIPE +0x200`, `BAR_COL +0x300`, `BAR_ROW +0x400`) |
| `HW_FIFOS` | `0xF100_0000_0000_1000` | `18,176` | `17.75 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`: `8,320 B`; `ROW`: `8,320 B`; `YPIPE`: `1,280 B`; `BAR_COL`: `128 B`; `BAR_ROW`: `128 B`) |

- **Peak per-node storage**: `17,251,602,617,755,391,744` bytes $\le 2^{63.903365}\text{ B} < 2^{64}\text{ B}$ (explicitly includes `HW_FIFOS`).
- **Peak cluster storage** ($N = 2^{72}$ nodes): `81,468,389,977,874,293,691,761,485,265,067,074,125,824` bytes $\le 2^{135.903365}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).

---

## 4. Five-Channel Bounded-FIFO Interconnect (`PORT_MMIO` & `NodeCtx`)

Each node $(r, c)$ connects to five **physically separate** point-to-point hardware FIFO channels inside the 4 KiB MMIO window `PORT_BASE = 0xF100_0000_0000_0000`, with zero shared packet buffers across channels and strictly **1-packet TX + 1-packet RX** capacity per port:

- **`PORT_COL` (`PORT_BASE + 0x000`, Level 2 — Column / Hop-1 channel)**: `65`-line (`4,160 B`) TX + `65`-line (`4,160 B`) RX (`8,320 B`). Default fixed frame: `64` lines (`4,096 B`, 128 records); variable drain frames: `1..65` lines. Routes along column `c` to `(dst_r, c)`.
- **`PORT_ROW` (`PORT_BASE + 0x100`, Level 1 — Row / Hop-2 channel)**: `65`-line (`4,160 B`) TX + `65`-line (`4,160 B`) RX (`8,320 B`). Default fixed frame: `64` lines; variable drain frames: `1..65` lines. Routes along row `r` to `(r, dst_c)`.
- **`PORT_YPIPE` (`PORT_BASE + 0x200`, Level 3 — Cohort `Y`-pipeline channel)**: `10`-line (`640 B`) TX + `10`-line (`640 B`) RX (`1,280 B`). Fixed frame: `10` lines (`640 B` = 1 `yprep` entry). Routes strictly forward along the contiguous $K_{\text{coh}} = 1{,}024$-node row cohort (`pos -> pos + 1`).
- **`PORT_BAR_COL` (`PORT_BASE + 0x300`, Level 4 — Column binary-tree barrier channel)**: `1`-line (`64 B`) TX + `1`-line (`64 B`) RX (`128 B`). Fixed frame: `1` line (`64 B`). Routes along column `c` between binary-tree parent and children (`<= 2` children, `<= 1` parent).
- **`PORT_BAR_ROW` (`PORT_BASE + 0x400`, Level 4 — Row binary-tree barrier channel)**: `1`-line (`64 B`) TX + `1`-line (`64 B`) RX (`128 B`). Fixed frame: `1` line (`64 B`). Routes along row `r` between binary-tree parent and children (`<= 2` children, `<= 1` parent).

Within each port's `0x100`-byte aperture, the hardware registers are:

- `+0x00` (`TX_PEER`, 64-bit write): asserts `TX_READY == 1`, opens a new TX packet to 48-bit `peer = val & 0xFFFFFFFFFFFF` (covering full 36-bit `grid72` peer IDs) with line count `n_lines = (val >> 48) or default_lines` ($1 \le n_{\text{lines}} \le \text{max\_lines}$), and clears `TX_READY -> 0`.
- `+0x10` (`STATUS`, 64-bit read): returns `bit0 = TX_READY` (`1` iff 1-packet TX FIFO is empty) and `bit1 = RX_READY` (`1` iff 1-packet RX FIFO holds a complete unread packet).
- `+0x40..+0x7F` (`TX_DATA`, 64B line aperture): either a single `st64b` at `+0x40` (`FEAT_LS64`) OR four ascending 64-bit `stp` writes across `+0x40, +0x50, +0x60, +0x70` (`no-LS64`, committing the 64B line on writing `+0x78`). On line `n_lines`, commits the packet for transfer. Once the interconnect delivers the committed packet into the destination's empty 1-packet RX FIFO, sender `TX_READY` transitions `0 -> 1` and receiver `RX_READY` transitions `0 -> 1`, each asserting the respective core's ARMv8 Event Register.
- `+0x80` (`RX_PEER`, 64-bit read): asserts `RX_READY == 1`, returns the sender's 48-bit peer coordinate.
- `+0xC0..+0xFF` (`RX_DATA`, 64B line aperture): either a single `ld64b` at `+0xC0` (`FEAT_LS64`) OR four ascending 64-bit `ldp` reads across `+0xC0, +0xD0, +0xE0, +0xF0` (`no-LS64`, popping the 64B line on reading `+0xF8`). Popping the final line clears `RX_READY -> 0`.

### Uniform 64-Byte `NodeCtx` & 5-Level Acyclic Deadlock-Free Execution

Every routing, scheduling, `Y`-pipeline, drain, and barrier kernel receives `x0 = ctx_ptr`, pointing to a private 64-byte `NodeCtx` in `SCRATCH_CODE`:
`[+0x00: PORT_COL, +0x08: PORT_ROW, +0x10: PORT_YPIPE, +0x18: HOP2_PTRS, +0x20: HH_TABLE, +0x28: CAND_BUF, +0x30: &cand_cnt, +0x38: CAND_CAP]`, with `tree_cfg` passing `PORT_BAR_COL` or `PORT_BAR_ROW` plus static `(n_children, parent, child0, child1)` pointers. All five concurrent roles execute under the strict acyclic 5-level hierarchy (`Home/Sink (L0) < PORT_ROW (L1) < PORT_COL (L2) < PORT_YPIPE (L3) < PORT_BAR_COL/ROW (L4)`), proven deadlock-free and fully costed in `proof.md` Section 2.5 and verified end-to-end (with zero host-side quiescence) in `a64_sim.py::MeshClusterSim` and `experiment.py`.
