# Machine Model Specification (`flat64-decoupled-5w`)

This document fixes the exact execution model, instruction set, decoupled flat 64-bit per-node memory maps (`G`-nodes and `H`-nodes), ideal random-word premise, 5-channel bounded 1-packet hardware FIFO interconnect (with both `FEAT_LS64` and `no-LS64` scalar subaccess protocols), ARMv8 `WFE` wakeup semantics, and `no-LS64` sensitivity for `flat64-decoupled-5w` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json`).

---

## 1. Decoupled Flat 64-Bit Cluster Architecture (`G`: $2^{63}$ + `H`: $2^{72}$)

`flat64-decoupled-5w` runs on a standard flat 64-bit scalar AArch64 cluster of $N_{\text{tot}} = N_H + N_G = 2^{72} + 2^{63}$ nodes partitioned into two specialized flat 64-bit node classes sharing the $2^{36}$ columns $c \in \{0, \dots, 2^{36}-1\}$:

- **Home / Relay Mesh `H`** ($N_H = 2^{72} = 2^{36} \times 2^{36}$ nodes, indexed `H(h_r, c)` with $h_r, c \in \{0, \dots, 2^{36}-1\}$): Each `H`-node dedicates `15.0000 EiB` of its private flat 64-bit RAM to its local `HH_TABLE` (`15 * 2^{54}` 64-byte 2-slot buckets; zero lookup tables on `H`), relays Hop-1 packets arriving on `PORT_COL.RX` to Hop-2 destinations along row `h_r` via `PORT_ROW`, inserts arriving Hop-2 packets into `HH_TABLE`, and executes Phase-0 mining on the $2^{72}$ `H`-mesh.
- **Generator Array `G`** ($N_G = 2^{63} = 2^{27} \times 2^{36}$ nodes, indexed `G(g_r, c)` with $g_r \in \{0, \dots, 2^{27}-1\}$, $c \in \{0, \dots, 2^{36}-1\}$): Each `G`-node dedicates `14.5000 EiB` of its private flat 64-bit RAM exclusively to **5-window** `(52,51,51,51,51)` / `(52,51,51,51,52)` flat lookup tables for $P_X = 4$ mined-delta pairs ($M_X = 8$ points; zero `HH_TABLE` on `G`). Contiguous row slices of $K_{\text{coh}} = 2{,}048$ `G`-nodes form $N_{\text{coh}} = 2^{52}$ independent `Y`-cohorts pipelining compact 384-byte `YPrep` records in 8-`Y` (`48`-line) packets over `PORT_YPIPE`, executing batched multi-`Y` `fwd_pair_p256`/`gfp_inv_p256`/`bwd_pair_p256`, and injecting 128-record Hop-1 blocks downward along column `c` via `PORT_COL.TX` into `H(d0, c)`. `G`-nodes have **zero** incoming data RX ports (`PORT_COL.RX` and `PORT_ROW` are unused on `G`).
- **Private flat 64-bit address space**: Every `G`-node ($\le 2^{63.859604}\text{ B} < 2^{64}\text{ B}$) and every `H`-node ($\le 2^{63.907149}\text{ B} < 2^{64}\text{ B}$) operates strictly inside its own private flat 64-bit virtual address space $[0, 2^{64})$.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** $>64$-bit local addressing, **no** shared global address space, **no** remote atomic (`CASP`/`LDADD`) memory access, and **no** out-of-band hardware global-quiescence oracle. All inter-node communication and distributed quiescence execute exclusively via explicit, instruction-counted, deadlock-free scalar AArch64 kernels over five physically separate bounded 1-packet hardware FIFO ports (`23,040 B` total hardware FIFO storage per node).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every `G`-node and every `H`-node (including every `STATUS` poll, `wfe`, scheduler dispatch, and distributed binary-tree barrier instruction) is charged 1 instruction equivalent, summed across all $2^{72} + 2^{63}$ nodes, and divided by $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit.

---

## 2. ISA Extensions & Disclosure (`no-LS64` Sensitivity & Scalar FIFO Protocol)

All three assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_home_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **3,668 scalar AArch64 instructions** (`14,672` bytes `.text`), audited byte-for-byte in `encoding_audit.json`.

| Extension / Feature | Instructions Used | Role in `flat64-decoupled-5w` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `wfe` | Canonical P-256 field ops, 2-pair-packed 5-window batched `fwd_pair_p256`, 5-window + single-`LD64B` `F_448` exact 192-bit `TP` batched `bwd_pair_p256`, `15.0 EiB` `umulh` bucket indexing, linear probing, decoupled port schedulers, distributed binary-tree quiescence barriers | Core scalar AArch64 ISA (`1` inst each; every `wfe`, poll, and barrier instruction explicitly charged via Packet-Event Charging Theorem, `proof.md` Sec. 2.5). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64B aligned reads/writes for 5-window table rows, single-`LD64B` `F_448` (`448`-bit reciprocal) & `carry_fold[0..4]`, 8-`Y` `PORT_YPIPE` transfers, 128-record block transport, 64B 2-slot hash buckets, and `PORT_BAR` messages | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, base `Rn` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x15, x6, [x5]`) in `bwd_pair_p256`, `relay1_block_p256`, `drain_relay1_var_p256` | Standard ARMv8.1-A scalar atomic on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coin `sigma_1`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the randomized-complexity coin tape of `tracks/classical-group-work-v2.json` ("fresh independent algorithm coins"): each `mrs Xd, rndr` always returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$). `gate_p256` executes in `6` constant-time instructions with exact open probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$. Non-power-of-two draws use bounded modular rejection ($T_{\text{rej}} = 16$), charged in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` port wakeup | `wfe` + ARMv8 1-bit Event Register | Zero-busy-spin sleep inside all data schedulers and distributed binary-tree barrier kernels (`tx_col_sched`, `tx_row_sched`, `drain_tx_col/row_sched`, `ypipe_tx_batch`, `y_pipe_batch`, `bar_drain_tx_g`, `bar_drain_tx`, `bar_send`, `bar_recv`) | **Explicit local port-event premise (zero external barrier hardware):** The local port controller asserts the core's ARMv8 1-bit Event Register strictly on a `0 -> 1` transition of `RX_READY` or `TX_READY` on one of that node's 5 local hardware ports, with zero spurious wakeups. By induction (`W(t) + E(t) <= T(t)`), total `wfe` executions on any node are strictly $\le \sum_{p=1}^5 (N_{\text{TX}}(p) + N_{\text{RX}}(p))$ with zero lost-wakeup races. |
| `DC ZVA` (`DCZID_EL0 = 256B`) | `dc zva, x0` | Startup zeroing of the `15.0 EiB` local `HH_TABLE` on `H`-nodes (`zero_zva_256`, 64x unrolled = `130` insts / `16 KiB`) | Standard AArch64 data-cache zero instruction at `256`-byte block size (`BS = 6`), charged in full inside `E_run` (`4.2882` insts/inc). |

### Exact `no-LS64` Sensitivity & Scalar FIFO Subaccess Protocol

Every hardware port aperture (`0x100` bytes, Section 4) exposes a standard 64-byte TX line register window at `[port + 0x40 .. +0x7F]` and a 64-byte RX line register window at `[port + 0xC0 .. +0xFF]`. Without `FEAT_LS64`:
- **RAM `ld64b Xt, [Xn]` / `st64b Xt, [Xn]`** is replaced 1-for-1 by four base ARMv8 `ldp`/`stp` instructions at scaled offsets `#0, #16, #32, #48` off `Xn` (`+3` instructions).
- **FIFO `st64b Xt, [port + 0x40]`** is replaced 1-for-1 by four ascending `stp` instructions across `[port + 0x40, #0..#48]`: writing the 8th 64-bit word at `+0x78` commits the 64-byte line into the 1-packet TX FIFO (`+3` instructions).
- **FIFO `ld64b Xt, [port + 0xC0]`** is replaced 1-for-1 by four ascending `ldp` instructions across `[port + 0xC0, #0..#48]`: reading the 8th 64-bit word at `+0xF8` pops/advances the 64-byte head line of the 1-packet RX FIFO (`+3` instructions).

This sequential 8-word scalar subaccess protocol is implemented directly in `a64_sim.py::BoundedPort` and `PortBank` (rejecting out-of-order accesses) and verified live on all 5 port types in `experiment.py`. Charging `+3` instructions for every `ld64b` and `st64b` across the entire algorithm (`G` and `H`, main hot path, 8-`Y` `YPIPE`, 2-hop transport, home hot/cold probing, partial drains, distributed barriers, 5-window table builds on `G`, Phase-0 on `H`, and worst-case continuation tail):

- **Added expected instructions per incidence**: `+75.17` insts/inc
- **Exact `no-LS64` total work bound**: **`124.771919610502939`** (`log2` target-group-operation equivalents), compared to **`124.582562523732831`** with `FEAT_LS64`.

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Maps (`G` and `H`)

Every region on both `G`-nodes and `H`-nodes is 64-byte-aligned, strictly non-overlapping, and strictly inside $[0, 2^{64})$. `ledger.py::fixed_layout()` asserts strict non-overlap and `< 2^{64}` containment for both node classes directly. Both classes place `PORT_MMIO` at the unified address `0xF800_0000_0000_0000`.

### 3.1 Generator Node `G(g_r, c)` Address Map ($N_G = 2^{63}$ nodes)

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `TABLES` | `0x0000_0000_0000_0000` | `16,717,361,816,799,281,152` (`29 * 2^59`) | `14.5000 EiB` | 5-window flat tables for $P_X = 4$ pairs ($M_X = 8$ points): `2` 2-pair-packed `tau0` (`1.50 EiB`) + `8` `c1` (`6.00 EiB`) of `3*2^52` rows + `8` `comb` (`7.00 EiB`) of `7*2^51` rows (`64B`/row) |
| `HOP1_STAGE` | `0xE800_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | $2^{36}$ Hop-1 staging buffers targeting `H(d0, c)` (`8 KiB` stride; `4 KiB` = 128 recs triggers `tbnz #12` flush) |
| `HOP1_PTRS` | `0xE808_0000_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | $2^{36}$ 8-byte staging write pointers for Hop 1 |
| `SEED_ARCHIVE` | `0xE810_0000_0000_0000` | `233,308,160,000,000` | `212.2 TiB` | Retained segment seeds $(b_c, c_c, s_c)$ for $1{,}024 \times 1{,}780{,}000{,}000 = 1{,}822{,}720{,}000{,}000$ segments (`128B`/seg) |
| `REQ_BUF` | `0xE840_0000_0000_0000` | `18,014,398,509,481,984` (`2^54`) | `16.0 PiB` | Source-node resolution query queue (`REQ_CAP_G = 2^48` 64B requests) |
| `SCRATCH_CODE` | `0xE980_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`14,672 B`), `NodeCtx` (`64 B`), `tree_cfg` (`40 B`), call stack (`<= 416 B < 1 KiB`), strided-lane `lanes/steps/scr` (`1 MiB + 1 MiB + 1 MiB + 128 B`), `yprep` batch (`16,384 * 384 B = 6.00 MiB`), `PQ_buf` (`65,536 * 64 B + 64 B = 4.00 MiB`), `pair_meta`, `eps_tab` (total `~13.02 MiB << 256 MiB`) |
| `PORT_MMIO` | `0xF800_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO register window (`COL +0x000`, `ROW +0x100`, `YPIPE +0x200`, `BAR_COL +0x300`, `BAR_ROW +0x400`) |
| `HW_FIFOS` | `0xF800_0000_0000_1000` | `23,040` | `22.5 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`: `8,320 B`; `ROW`: `8,320 B`; `YPIPE`: `6,144 B` [48 lines TX + 48 lines RX]; `BAR_COL`: `128 B`; `BAR_ROW`: `128 B`) |

- **Peak `G`-node storage**: `16,736,173,023,446,460,928` bytes $\le 2^{63.859604}\text{ B} < 2^{64}\text{ B}$.

### 3.2 Home / Relay Node `H(h_r, c)` Address Map ($N_H = 2^{72}$ nodes)

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `17,293,822,569,102,704,640` (`15 * 2^60`) | `15.0000 EiB` | `15 * 2^54` 64-byte 2-slot linear-probing buckets (`15 * 2^55` 32B slots; `PROBE_CAP = 128`); reused during Phase 0 as temporary radix-sort / Sidon-filter double buffer (`<= 1.0 EiB`) before `zero_zva_256` zeroes it |
| `HOP2_STAGE` | `0xF000_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | $2^{36}$ Hop-2 staging buffers targeting `H(h_r, d1)` (`8 KiB` stride; `4 KiB` = 128 recs triggers `tbnz #12` flush) |
| `HOP2_PTRS` | `0xF008_0000_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | $2^{36}$ 8-byte staging write pointers for Hop 2 |
| `PHASE0_BUF` | `0xF010_0000_0000_0000` | `2,251,799,813,685,248` (`2^51`) | `2.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^45` 64B records = `16x` mean `2^41`) |
| `CAND_BUF` | `0xF040_0000_0000_0000` | `281,474,976,710,656` (`2^48`) | `256.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^42` 64B candidate pairs) |
| `SCRATCH_CODE` | `0xF060_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`14,672 B`), `NodeCtx` (`64 B`), `tree_cfg` (`80 B`), call stack (`<= 512 B < 1 KiB`), Phase-0 `ychain` `B_0 = 2,048` workspace (`393,344 B = 384 KiB + 128 B`; total `< 1 MiB << 256 MiB`) |
| `PORT_MMIO` | `0xF800_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | Unified 5-port MMIO register window |
| `HW_FIFOS` | `0xF800_0000_0000_1000` | `23,040` | `22.5 KiB` | Strictly bounded 1-packet hardware FIFOs (`23,040 B` identical across all nodes) |

- **Peak `H`-node storage**: `17,296,919,343,870,798,336` bytes $\le 2^{63.907149}\text{ B} < 2^{64}\text{ B}$.
- **Peak cluster storage** ($N_G \cdot B_G + N_H \cdot B_H$): `81,836,756,116,663,492,655,476,196,539,717,312,839,680` bytes $\le 2^{135.909873}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).

---

## 4. Five-Channel Bounded-FIFO Interconnect (`PORT_MMIO` & `NodeCtx`)

Every node exposes five physically separate point-to-point hardware FIFO channels inside `PORT_BASE = 0xF800_0000_0000_0000`, with strictly **1-packet TX + 1-packet RX** capacity per port (`23,040 B` total):

- **`PORT_COL` (`PORT_BASE + 0x000`, Level 2 — Column / Hop-1 channel)**: `65`-line (`4,160 B`) TX + `65`-line (`4,160 B`) RX (`8,320 B`). Default fixed frame: `64` lines (`4,096 B`, 128 records); variable drain frames: `1..65` lines. During the main search, `G(g_r, c)` transmits along column `c` to `H(d0, c)` (delivering `RX_PEER = g_r`, injected by `relay1_block_p256` into `w1[63:28]`); during Phase-0 mining, `H`-nodes route along column `c` within the `H`-mesh.
- **`PORT_ROW` (`PORT_BASE + 0x100`, Level 1 — Row / Hop-2 channel)**: `65`-line (`4,160 B`) TX + `65`-line (`4,160 B`) RX (`8,320 B`). Default fixed frame: `64` lines; variable drain frames: `1..65` lines. Routes along row `h_r` between `H`-nodes `(h_r, c) -> (h_r, d1)`.
- **`PORT_YPIPE` (`PORT_BASE + 0x200`, Level 3 — Cohort `Y`-pipeline channel)**: `48`-line (`3,072 B`) TX + `48`-line (`3,072 B`) RX (`6,144 B`). Fixed frame: `48` lines (`3,072 B` = **8** compact 384-byte `YPrep` entries). Routes strictly forward along the contiguous $K_{\text{coh}} = 2{,}048$-node `G`-cohort (`pos -> pos + 1`).
- **`PORT_BAR_COL` (`PORT_BASE + 0x300`, Level 4 — Column binary-tree barrier channel)**: `1`-line (`64 B`) TX + `1`-line (`64 B`) RX (`128 B`). Spans all $2^{36} + 2^{27}$ nodes (`H` indices $0 \dots 2^{36}-1$, `G` indices $2^{36} \dots 2^{36}+2^{27}-1$) in column `c` via a static binary tree ($\le 2$ children, $\le 1$ parent).
- **`PORT_BAR_ROW` (`PORT_BASE + 0x400`, Level 4 — Row binary-tree barrier channel)**: `1`-line (`64 B`) TX + `1`-line (`64 B`) RX (`128 B`). Spans all $2^{36}$ `H`-nodes in row `h_r`.

Per-port registers (`+0x00 TX_PEER`, `+0x10 STATUS`, `+0x40..+0x7F TX_DATA`, `+0x80 RX_PEER`, `+0xC0..+0xFF RX_DATA`), the uniform 64-byte `NodeCtx`, and the strict acyclic 5-level hierarchy (`Home/Sink (L0) < PORT_ROW (L1) < PORT_COL (L2) < PORT_YPIPE (L3) < PORT_BAR_COL/ROW (L4)`) are verified end-to-end across 8 concurrent `G`+`H` cores (with zero host-side quiescence) in `a64_sim.py::DecoupledMeshSim` and `experiment.py`.
