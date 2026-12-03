# Machine Model Specification (`flat64-cohort-v6`)

This document fixes the exact execution model, instruction set, flat 64-bit per-node memory map, ideal random-word premise, bounded 1-packet hardware FIFO interconnect, ARMv8 `WFE` wakeup semantics, and `no-LS64` sensitivity for `flat64-cohort-v6` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json`).

---

## 1. Standard Flat 64-Bit `grid72` Cluster Architecture

`flat64-cohort-v6` runs on the standard flat 64-bit 2D mesh **`grid72`**:

- **Topology**: $N = 2^{72}$ identical scalar AArch64 processors arranged in a $2^{36} \times 2^{36}$ grid indexed by `(r, c)` with $r, c \in \{0, \dots, 2^{36}-1\}$.
- **Private flat 64-bit address space**: Each node $(r, c)$ owns a standard flat, byte-addressed private virtual address space inside $[0, 2^{64})$ (peak $< 15.0\text{ EiB} < 16.0\text{ EiB} = 2^{64}\text{ B}$). Every load, store, `LD64B`, `ST64B`, `LDADD`, and `DC ZVA` executes against standard 64-bit addresses in the node's own local memory or its standard 4 KiB local MMIO port window.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** >64-bit local addressing, **no** shared global address space, and **no** remote atomic (`CASP`/`LDADD`) memory access. All inter-node communication occurs exclusively via explicit, instruction-counted, deadlock-free transfers over three physically separate bounded 1-packet hardware FIFO ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`; `17,920 B` total hardware FIFO storage per node).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every node (including every `STATUS` poll, `wfe`, and scheduler dispatch instruction) is charged 1 instruction equivalent, summed across all $N = 2^{72}$ processors, and divided by the borrowed track normalization constant $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit. Elapsed wall-clock time does not define the score.

---

## 2. ISA Extensions & Disclosure (`no-LS64` Sensitivity)

All three assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_home_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **3,405 scalar AArch64 instructions** (`13,620` bytes `.text`), audited byte-for-byte in `encoding_audit.json`. The architectural features used are:

| Extension / Feature | Instructions Used | Role in `flat64-cohort-v6` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `wfe` | Field arithmetic (`63`-inst $4\times 4$ mul, `43`-inst $4\times 4$ sqr, `27`-inst `extr` P-256 MontRed, `28`-inst hot 1-word MontDelta), LDEC table lookups, `umulh` bucket indexing, linear probing, level-ordered port schedulers, event-driven `wfe` waits | Core scalar AArch64 ISA (`1` inst each; every `wfe` and poll loop iteration explicitly charged via Packet-Event Charging Theorem, `proof.md` Sec 2.5). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64-byte aligned reads/writes for flat table rows, `yprep` lines, 128-record block transport, 64B 2-slot hash buckets, and cohort `Y`-pipelining | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, base `Rn` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x15, x6, [x5]`) in `bwd_pair_p256`, `relay1_block_p256`, `drain_relay1_var_p256` | Standard ARMv8.1-A scalar atomic; replaces `ldr + add + str` on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coin `sigma_1`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the standard randomized-complexity coin tape of `tracks/classical-group-work-v2.json` ("fresh independent algorithm coins"): each `mrs Xd, rndr` always returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$). Hence `gate_p256` executes in `6` constant-time instructions with exact open probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$. Non-power-of-two draws in $\mathbb{F}_p, \mathbb{F}_p^*, \mathbb{F}_r, \mathbb{F}_r^*$ still use bounded modular rejection ($T_{\text{rej}} = 16$) charged explicitly in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` port wakeup | `wfe` + ARMv8 1-bit Event Register | Zero-busy-spin sleep inside `tx_row_sched_p256`, `tx_col_sched_p256`, `drain_tx_col_sched_p256`, `drain_tx_row_sched_p256`, `ypipe_tx_entry_p256`, `y_pipe_step_p256`, `drain_wait_p256` | **Explicit hardware port-event premise:** The local port controller asserts the core's ARMv8 Event Register (`SEV`-equivalent) **strictly** on a `0 -> 1` transition of `RX_READY` or `TX_READY` on one of that node's 3 ports (or once on global sub-barrier completion), with zero spurious timer/microarchitectural wakeups. By induction on `(WFE_completed + EventReg <= Transitions)`, total `wfe` executions on any node are strictly $\le N_{\text{TX}} + N_{\text{RX}}$ (plus `3` per executed group for sub-barriers), with zero lost-wakeup races. |
| `DC ZVA` (`DCZID_EL0 = 256B`) | `dc zva, x0` | Startup zeroing of the `14.0 EiB` local `HH_TABLE` (`zero_zva_256`, 64x unrolled = `130` insts / `16 KiB`) | Standard AArch64 data-cache zero instruction at `256`-byte block size (`BS = 6`), identical to accepted `grid72` submissions. Charged in full inside `E_run` (`3.995` insts/inc). |

### Exact `no-LS64` Sensitivity

Replacing every `ld64b` and `st64b` instruction across the entire algorithm (leaf hot path, leader & follower cohort `Y`-pipeline, 2-hop block transport, home hot/cold probing, count-aware end-of-group partial drains, table builds, Phase-0 2-hop transport and partial drain, and worst-case continuation tail) with four scalar `ldp`/`stp` pairs (`+3` instructions per `ld64b`/`st64b`, conservative even on 3-word and 4-word rows):

- **Added expected instructions per incidence**: `+84.32` insts/inc
- **Exact `no-LS64` total work bound**: **`124.852473578305072`** (`log2` target-group-operation equivalents), compared to **`124.649422868405080`** with `FEAT_LS64`.

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map

Every data structure and hardware port buffer on a node $(r, c)$ occupies a fixed, 64-byte-aligned, strictly non-overlapping region inside $[0, 2^{64})$. `ledger.py::fixed_layout()` asserts strict non-overlap and `< 2^{64}` containment directly:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `16,140,901,064,495,857,664` (`7 * 2^61`) | `14.0000 EiB` | `7 * 2^55` 64-byte 2-slot linear-probing buckets (`7 * 2^56` 32B slots; `PROBE_CAP = 128`); reused during Phase 0 as temporary radix-sort / Sidon-filter double buffer (`<= 1.0 EiB`) before `zero_zva_256` zeroes it |
| `TABLES` | `0xE000_0000_0000_0000` | `409,895,213,517,570,048` | `0.3555 EiB` | 6-window flat tables for `P_X = 28` pairs (`28` `tau0` + `56` `c1` of `5*2^43` rows + `56` `comb` of `11*2^42` rows, `64B`/row) |
| `HOP1_STAGE` | `0xE800_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-1 row staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP2_STAGE` | `0xE808_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-2 column staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP1_PTRS` | `0xE810_0000_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 1 |
| `HOP2_PTRS` | `0xE810_0080_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 2 |
| `PHASE0_BUF` | `0xE820_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records = `16x` mean `2^42`) |
| `SEED_ARCHIVE` | `0xE860_0000_0000_0000` | `260,835,328,000` | `242.9 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `512 * 3,980,000 = 2,037,760,000` segments (`128B`/seg) |
| `CAND_BUF` | `0xE870_0000_0000_0000` | `8,796,093,022,208` (`2^43`) | `8.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^37` 64B candidate pairs) |
| `REQ_BUF` | `0xE878_0000_0000_0000` | `8,796,093,022,208` (`2^43`) | `8.0 TiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^37` 64B requests) |
| `SCRATCH_CODE` | `0xE880_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`13,620 B`), `NodeCtx` (`64 B`), call stack (`< 1 KiB`), `yprep` batch buffer (`2048 * 640 B`), `PQ_buf`, `pair_meta`, `eps_tab` |
| `PORT_MMIO` | `0xF000_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 3-port MMIO register window (`PORT_COL +0x000`, `PORT_ROW +0x100`, `PORT_YPIPE +0x200`) |
| `HW_FIFOS` | `0xF000_0000_0000_1000` | `17,920` | `17.5 KiB` | Strictly bounded 1-packet hardware FIFOs (`PORT_COL`: `2 * 4,160 B`; `PORT_ROW`: `2 * 4,160 B`; `PORT_YPIPE`: `2 * 640 B`) |

- **Peak per-node storage**: `16,556,377,082,920,195,584` bytes $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$ (explicitly includes `HW_FIFOS`).
- **Peak cluster storage** ($N = 2^{72}$ nodes): `78,185,280,214,133,440,393,073,706,088,361,795,518,464` bytes $\le 2^{135.844021}\text{ B}$.
- **Nonuniform advice**: `0` bytes (`memory_log2_bytes` includes all retained seeds, tables, buffers, hardware FIFOs, and code; `nonuniform_advice_log2_bytes = 0`).

---

## 4. Three-Channel Bounded-FIFO Interconnect (`PORT_MMIO` & `NodeCtx`)

Each node $(r, c)$ connects to three **physically separate** point-to-point hardware FIFO channels inside the 4 KiB MMIO window `PORT_BASE = 0xF000_0000_0000_0000`, with zero shared packet buffers across channels and strictly **1-packet TX + 1-packet RX** capacity per port:

- **`PORT_COL` (`PORT_BASE + 0x000`, Level 2 — Column / Hop-1 channel)**: `65`-line (`4,160 B`) TX FIFO + `65`-line (`4,160 B`) RX FIFO (`8,320 B` total). Default fixed frame: `64` lines (`4,096 B`, 128 records); variable drain frames: `1..65` lines (`1` count header + $\lceil k/2 \rceil$ payload lines). Routes along column `c` to `(dst_r, c)`.
- **`PORT_ROW` (`PORT_BASE + 0x100`, Level 1 — Row / Hop-2 channel)**: `65`-line (`4,160 B`) TX FIFO + `65`-line (`4,160 B`) RX FIFO (`8,320 B` total). Default fixed frame: `64` lines; variable drain frames: `1..65` lines. Routes along row `r` to `(r, dst_c)`.
- **`PORT_YPIPE` (`PORT_BASE + 0x200`, Level 3 — Cohort `Y`-pipeline channel)**: `10`-line (`640 B`) TX FIFO + `10`-line (`640 B`) RX FIFO (`1,280 B` total). Fixed frame: `10` lines (`640 B` = 1 `yprep` entry). Routes strictly forward along the contiguous $K_{\text{coh}} = 1{,}024$-node row cohort (`pos -> pos + 1`).

Within each port's `0x100`-byte aperture, the 5 hardware registers are:

- `+0x00` (`TX_PEER`, 64-bit write): asserts `TX_READY == 1`, opens a new TX packet to 48-bit `peer = val & 0xFFFFFFFFFFFF` (covering full 36-bit `grid72` peer IDs) with line count `n_lines = (val >> 48) or default_lines` ($1 \le n_{\text{lines}} \le \text{max\_lines}$), and clears `TX_READY -> 0`.
- `+0x10` (`STATUS`, 64-bit read): returns `bit0 = TX_READY` (`1` iff 1-packet TX FIFO is empty) and `bit1 = RX_READY` (`1` iff 1-packet RX FIFO holds a complete unread packet).
- `+0x40` (`TX_DATA`, 64-byte `st64b` write): appends one 64B line to the TX FIFO; on line `n_lines`, commits the packet for transfer. Once the interconnect delivers the committed packet into the destination's empty 1-packet RX FIFO, the sender's `TX_READY` transitions `0 -> 1` and the receiver's `RX_READY` transitions `0 -> 1`, each asserting the respective core's ARMv8 Event Register.
- `+0x80` (`RX_PEER`, 64-bit read): asserts `RX_READY == 1`, returns the sender's peer coordinate (`r_src` on `PORT_COL`, `c_src` on `PORT_ROW`, cohort predecessor on `PORT_YPIPE`).
- `+0xC0` (`RX_DATA`, 64-byte `ld64b` read): pops one 64B line from the RX FIFO; popping the final line clears `RX_READY -> 0`, freeing the 1-packet RX FIFO for the next incoming packet.

### Uniform 64-Byte `NodeCtx` & Level-Ordered Deadlock-Free Execution

Every routing, scheduling, `Y`-pipeline, and drain kernel receives `x0 = ctx_ptr`, pointing to a private 64-byte `NodeCtx` in `SCRATCH_CODE`:
`[+0x00: PORT_COL, +0x08: PORT_ROW, +0x10: PORT_YPIPE, +0x18: HOP2_PTRS, +0x20: HH_TABLE, +0x28: CAND_BUF, +0x30: &cand_cnt, +0x38: CAND_CAP]`.

All four concurrent roles on every node execute under a **strict acyclic 4-level channel hierarchy** (`proof.md` Section 2.5, verified concurrently on strict 1-packet FIFOs in `a64_sim.py::MeshClusterSim` and `experiment.py`):

1. **Level 0 (Pure Sink — `home_block_p256`, `drain_home_var_p256`)**: Consumes 1 packet from `PORT_ROW.RX` directly into local `HH_TABLE` / `CAND_BUF` with **zero** outgoing port writes and **zero** `wfe` waits.
2. **Level 1 (`tx_row_sched_p256`, `drain_tx_row_sched_p256`)**: Before transmitting on `PORT_ROW.TX`, polls `PORT_ROW.STATUS` and ALWAYS drains `PORT_ROW.RX` via Level 0 first; sleeps on `wfe` only when `RX_READY == 0` and `TX_READY == 0`.
3. **Level 2 (`tx_col_sched_p256`, `drain_tx_col_sched_p256`, `relay1_block_p256`, `drain_relay1_var_p256`)**: Before transmitting on `PORT_COL.TX`, polls and drains `PORT_ROW.RX` (Level 0) first, then `PORT_COL.RX` (via `relay1_block`/`drain_relay1_var`, which flushes full Hop-2 blocks solely through Level 1), and sleeps on `wfe` only when `PORT_ROW.RX == 0`, `PORT_COL.RX == 0`, and `PORT_COL.TX == 0`.
4. **Level 3 (`ypipe_tx_entry_p256`, `y_pipe_step_p256`)**: Before reading/forwarding on the acyclic DAG `PORT_YPIPE`, always drains `PORT_ROW.RX` (Level 0) and `PORT_COL.RX` (Level 2) first, sleeping on `wfe` only when both are empty and `PORT_YPIPE` is not ready.
5. **Sub-barrier Idle Service (`drain_wait_p256`, `drain_step_p256`)**: Between group phases (Sub-barriers 1, 2, 3), nodes that finish local transmission enter `drain_wait_p256(ctx, mode, done_flag_ptr)` (servicing `PORT_ROW.RX` first and `PORT_COL.RX` second, sleeping on `wfe` at `<= 10` insns/wakeup) until all in-flight packets drain and the sub-barrier completes.
