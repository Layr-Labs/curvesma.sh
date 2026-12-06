# Machine Model Specification (`flat64-cohort-v22`)

This document fixes the exact execution model, instruction set, flat 64-bit per-node memory map, ideal random-word premise, 5-channel bounded 1-packet hardware FIFO interconnect (with both `FEAT_LS64` and `no-LS64` scalar subaccess protocols), ARMv8 `WFE` wakeup semantics, ARMv8 `DC ZVA` granule disclosure (`BS = 9` `2,048 B`, with exact `BS = 6` `256 B` sensitivity), and `no-LS64` sensitivity for `flat64-cohort-v22` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json`).

---

## 1. Standard Flat 64-Bit `grid72` Cluster Architecture

`flat64-cohort-v22` runs on the standard flat 64-bit 2D mesh **`grid72`**:

- **Topology**: $N = 2^{72}$ identical scalar AArch64 processors arranged in a $2^{36} \times 2^{36}$ grid indexed by `(r, c)` with $r, c \in \{0, \dots, 2^{36}-1\}$.
- **Private flat 64-bit address space**: Each node $(r, c)$ owns a standard flat, byte-addressed private virtual address space inside $[0, 2^{64})$ (peak `18,446,182,523,401,896,448 B` $\le 2^{63.999957}\text{ B} < 2^{64}\text{ B}$). Every load, store, `LD64B`, `ST64B`, `LDADD`, and `DC ZVA` executes against standard 64-bit addresses in the node's own local memory or its standard 4 KiB local MMIO port window.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** >64-bit local addressing, **no** shared global address space, **no** remote atomic (`CASP`/`LDADD`) memory access, and **no** out-of-band hardware global-quiescence oracle. All inter-node communication and distributed global quiescence detection execute exclusively via explicit, instruction-counted, deadlock-free scalar AArch64 kernels over five physically separate bounded 1-packet hardware FIFO ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`; `98,816 B` total hardware FIFO storage per node).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every node (including every `STATUS` poll, `wfe`, scheduler dispatch, distributed binary-tree barrier, and candidate-resolution instruction) is charged 1 instruction equivalent, summed across all $N = 2^{72}$ processors, and divided by $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit.

---

## 2. ISA Extensions & Disclosures (`no-LS64` & `256B DC ZVA` Sensitivities)

All fifteen assembly translation units (`field_fwd_p256.s`, `fwd_a_p256.s`, `fwd_b_p256.s`, `bwd_pos_a..d_p256.s`, `bwd_neg_a..d_p256.s`, `relay1_p256.s`, `route_p256.s`, `home_a_p256.s`, `home_b_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-none-elf -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **33,469 scalar AArch64 instructions** (`133,876` bytes `.text`), audited byte-for-byte in `encoding_audit.json` (zero `x18` references, zero SIMD/SVE instructions).

| Extension / Feature | Instructions Used | Role in `flat64-cohort-v22` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `wfe` | Field arithmetic (`62`-inst 6-chain $4\times 4$ mul, `42`-inst `umulh<=2^64-2` $4\times 4$ sqr, `26`-inst exact mod-$2^{256}$ P-256 MontRed, `25`-inst hot 1-word MontDelta [`7`-inst shifted-reg 1w MontRed + `b.cs` `5`-inst rare `c_red=1` branch-out] + `5`-inst `fold1` + 1-pass `5`-inst `fold2` reusing hoisted `(x24, x25)` $p$-constants, zero-frame `107`/`85`-inst `gfp_mul`/`gfp_sqr`), fused-$B_Y$ 24x-unrolled `fwd_pair_p256` across `fwd_a/b_p256.s` (`147` hot, `155` WC, `14`/Y outer reusing `t^2` in `x16,x17,x20,x21` at `L_fp_u0_fast` and omitting `u23` ptr bump/loop-back, hoisted `(x22,x30)` $p$-consts, `y_base@[sp,#0..31]`, Duff entry for $1 \le n_{\text{pairs}} \le 24$) and symmetric 12x-unrolled `bwd_pair_p256`/`bwd_pair_neg_p256` across `bwd_pos/neg_a..d_p256.s` (`802` hot, `833` WC arith, `26`/Y outer, `emit_cfg` at `[sp, #0]` via `ld64b x20, [sp]` with `emit_cfg[4..5]=(0xFFFFFFFF, 0xFFFFFFFF00000001)` eliminating both `orr x24/x25` on every pair, `node_ctx@[sp,#160]` in shared cold `L_bp[n]_flush_common`, `pm_end@[sp,#168]`, hoisted `pq_ptr` across `u=0..11`, zero-add `x14=3` `carry_fold`, single-`ld64b` 448-bit `F_fast` truncated product, Duff mid-loop entry, $\sigma_2=\pm 1$), straight-line `batch_y_driver_p256` (`0`/Y, `42` pro/epi, 64B-aligned `128`-B stack), `576`-B `yprep_p256` (`4,049` WC), 64-`Y` 8-line/Y (`512`-line) packetized `PORT_YPIPE` skipping statically-zero `carry_fold[0]`, LDEC table lookups, deterministic Dirichlet-stride (`K_dir=2,048`) 32x-unrolled table builders, full 128-line straight-line `block_tx_256_p256` (`387`), full 128-pair straight-line `relay1_block_p256` (`1,676` hot in `relay1_p256.s`, source-packed `src_row` + 32-bit `seg_idx` + 7-bit `u_hi`), `15.6875 EiB` `umulh` bucket indexing (`0x03EC`), full 128-pair straight-line zero-fill + Slot-1-swap + 2-stage `L1`-verify `ST64B` `home_block_p256` across `home_a/b_p256.s` (`1,430` hot, `+3`-inst net Slot-1 fast path, `+4`-inst full-bucket init, `7`/`3`-inst 2-stage `L1` verify, `12`-inst byte-pointer `x29+=64` probing), level-ordered port schedulers, distributed binary-tree quiescence barriers | Core scalar AArch64 ISA (`1` inst each; every `wfe`, poll, barrier, and candidate-resolution instruction explicitly charged via `proof.md` Sec. 2.4–2.5). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64-byte aligned reads/writes for flat table rows, `efold_tbl`, `PQ_buf`, `B_next`, `F_0..F_6`, `[sp, #0]` emit-constants block (`ld64b x20, [sp]`), `yprep` lines, 256-record block transport, 64B 2-slot hash buckets (incl. zero-fill + Slot-1-swap `st64b`), 512-line (64-`Y` x 8-line) cohort `Y`-pipelining, and 64B `PORT_BAR` messages | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, zero `x18` overlap, base `Rn|SP` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x23, x14, [x12]` / `ldadd x25, x6, [x5]`) in `bwd_pair[_neg]_p256`, `relay1_block_p256`, `drain_relay1_var_p256` | Standard ARMv8.1-A scalar atomic on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coins `(sigma_1, sigma_2)`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the standard randomized-complexity coin tape of `tracks/classical-group-work-v2.json` ("fresh independent algorithm coins"): each `mrs Xd, rndr` always returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$). Hence `gate_p256` executes in `6` constant-time instructions with exact open probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$. Non-power-of-two draws in $\mathbb{F}_p, \mathbb{F}_p^*, \mathbb{F}_r, \mathbb{F}_r^*$ still use bounded modular rejection ($T_{\text{rej}} = 16$) charged explicitly in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` port wakeup | `wfe` + ARMv8 1-bit Event Register | Zero-busy-spin sleep inside all data schedulers and distributed binary-tree barrier kernels (`tx_row_sched`, `tx_col_sched`, `drain_tx_col/row_sched`, `ypipe_tx_pkt64`, `y_pipe_step`, `bar_drain_tx`, `bar_send`, `bar_recv`) | **Explicit local port-event premise (zero external barrier hardware):** The local port controller asserts the core's ARMv8 1-bit Event Register (`SEV`-equivalent) **strictly** on a `0 -> 1` transition of `RX_READY` or `TX_READY` on one of that node's 5 local hardware ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`), with zero spurious wakeups. By induction (`W(t) + E(t) <= T(t)`), total `wfe` executions on any node are strictly $\le \sum_{p=1}^5 (N_{\text{TX}}(p) + N_{\text{RX}}(p))$ with zero lost-wakeup races. |
| `DC ZVA` (`DCZID_EL0.BS = 9`, `2,048 B`) | `dc zva, x0` | Startup zeroing of the `15.6875 EiB` local `HH_TABLE` (`zero_zva_2048`, 256x unrolled = `514` insts / `512 KiB`) | Standard ARMv8-A architectural `DC ZVA` maximum granule (`DCZID_EL0.BS = 9` $\implies 4 \cdot 2^9 = 2{,}048\text{ B}$, ARMv8-A ARM D19.2.33), charged in full inside `E_run` (`0.5542` insts/inc). Exact `BS = 6` (`256 B`) sensitivity disclosed below. |

### Exact `no-LS64` & `256B DC ZVA` Sensitivities and Scalar FIFO Subaccess Protocol

Every hardware port aperture (`0x100` bytes, Section 4) exposes a standard 64-byte TX line register window at `[port + 0x40 .. +0x7F]` and a 64-byte RX line register window at `[port + 0xC0 .. +0xFF]`. Without `FEAT_LS64`:
- **RAM `ld64b Xt, [Xn]` / `st64b Xt, [Xn]`** is replaced 1-for-1 by four base ARMv8 `ldp`/`stp` instructions using scaled immediate offsets `#0, #16, #32, #48` off `Xn` (`+3` instructions, zero extra address instructions, zero extra registers).
- **FIFO `st64b Xt, [port + 0x40]`** is replaced 1-for-1 by four ascending `stp` instructions across `[port + 0x40, #0..#48]` (`+0x40..+0x78`): writing the 8th 64-bit word at `+0x78` commits the 64-byte line into the 1-packet TX FIFO (`+3` instructions, zero extra address arithmetic).
- **FIFO `ld64b Xt, [port + 0xC0]`** is replaced 1-for-1 by four ascending `ldp` instructions across `[port + 0xC0, #0..#48]` (`+0xC0..+0xF8`): reading the 8th 64-bit word at `+0xF8` pops/advances the 64-byte head line of the 1-packet RX FIFO (`+3` instructions, zero extra address arithmetic).

This exact sequential 8-word scalar subaccess protocol is implemented directly in `a64_sim.py::BoundedPort` and `PortBank` (rejecting out-of-order or mixed partial accesses) and executed live on all 5 port types in `experiment.py`. Charging `+3` instructions for every `ld64b` and `st64b` across the entire algorithm (including leaf hot path, 512-line 64-`Y` cohort `Y`-pipeline, 2-hop 256-record block transport, home hot/cold probing, count-aware final partial drain, distributed `PORT_BAR` barriers, Dirichlet-32x table builds, Phase-0 transport/drain/collect/sort, and worst-case continuation tail including candidate resolution packets):

- **`no-LS64` sensitivity**: `+102.12` insts/inc $\implies$ **`124.780798939101476`** (`log2` target-group-operation equivalents).
- **`256B DC ZVA` (`DCZID_EL0.BS = 6`) sensitivity**: `+3.88` insts/inc $\implies$ **`124.530493075764559`** (`log2` target-group-operation equivalents), compared to **`124.519716993419855`** at `BS = 9` (`2,048 B`).

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map

Every data structure and hardware port buffer on a node $(r, c)$ occupies a fixed, 64-byte-aligned, strictly non-overlapping region inside $[0, 2^{64})$. `ledger.py::fixed_layout()` asserts strict non-overlap and $< 2^{64}$ containment directly:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `18,086,456,103,519,952,896` (`1004 * 2^54`) | `15.6875 EiB` | `1004 * 2^48` 64-byte 2-slot linear-probing buckets (`1004 * 2^49` 32B slots; `PROBE_CAP = 128`); reused during Phase 0 as temporary radix-sort / Sidon-filter double buffer (`<= 1.0 EiB`) before `zero_zva_2048` zeroes it |
| `TABLES` | `0xFB00_0000_0000_0000` | `351,280,770,934,898,688` | `0.3047 EiB` | 6-window flat tables for `P_X = 24` pairs (`24` `tau0` + `48` `c1` of `5*2^43` rows + `48` `comb` of `11*2^42` rows, `64B`/row) |
| `HOP1_STAGE` | `0xFFE0_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | `2^36` Hop-1 row staging buffers (`16 KiB` stride; `8 KiB` = `256` recs triggers `tbnz #13` flush) |
| `HOP2_STAGE` | `0xFFE4_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | `2^36` Hop-2 column staging buffers (`16 KiB` stride; `8 KiB` = `256` recs triggers `tbnz #13` flush) |
| `PHASE0_BUF` | `0xFFE8_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records = `21x` mean) |
| `SEED_ARCHIVE` | `0xFFF8_0000_0000_0000` | `299,865,600,000` | `279.3 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `2,850 * 822,000 = 2,342,700,000` segments (`128B`/seg) |
| `HOP1_PTRS` | `0xFFF8_0080_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 1 |
| `HOP2_PTRS` | `0xFFF8_0100_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 2 |
| `SCRATCH_CODE` | `0xFFF9_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`133,876 B`), `NodeCtx` (`64 B`), `tree_cfg` (`80 B`), stack (`<= 848 B < 1 KiB`), strided-lane `lanes/steps/scr` (`12,583,040 B` = `12 MiB + 128 B` for `B_Y = 65,536`), `yprep` batch (`36.0 MiB` = `65,536 * 576 B`), `PQ_buf` (`100.0 MiB` = `65,536 * 25 * 64 B`), `pair_meta`, `tau0_ptrs`, `eps_tab` (`448 B`), Dirichlet `K_dir=2,048` sort scratch (`128 KiB`) (total `~148.4 MiB << 256 MiB`) |
| `PORT_MMIO` | `0xFFF9_1000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO register window (`COL +0x000`, `ROW +0x100`, `YPIPE +0x200`, `BAR_COL +0x300`, `BAR_ROW +0x400`) |
| `HW_FIFOS` | `0xFFF9_1000_0000_1000` | `98,816` | `96.5 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`: `16,512 B`; `ROW`: `16,512 B`; `YPIPE`: `65,536 B`; `BAR_COL`: `128 B`; `BAR_ROW`: `128 B`) |
| `CAND_BUF` | `0xFFFA_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^43` 64B candidate pairs) |
| `REQ_BUF` | `0xFFFC_0000_0000_0000` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^44` 64B requests) |

- **Peak per-node storage**: `18,446,182,523,401,896,448` bytes $\le 2^{63.999957}\text{ B} < 2^{64}\text{ B}$ (explicitly includes `HW_FIFOS`).
- **Peak cluster storage** ($N = 2^{72}$ nodes): `87,109,634,085,408,930,743,709,318,693,412,623,351,808` bytes $\le 2^{135.999957}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).

---

## 4. Five-Channel Bounded-FIFO Interconnect (`PORT_MMIO` & `NodeCtx`)

Each node $(r, c)$ connects to five **physically separate** point-to-point hardware FIFO channels inside the 4 KiB MMIO window `PORT_BASE = 0xFFF9_1000_0000_0000`, with zero shared packet buffers across channels and strictly **1-packet TX + 1-packet RX** capacity per port:

- **`PORT_COL` (`PORT_BASE + 0x000`, Level 2 — Column / Hop-1 channel)**: `129`-line (`8,256 B`) TX + `129`-line (`8,256 B`) RX (`16,512 B`). Default fixed frame: `128` lines (`8,192 B`, 256 records); variable drain frames: `1..129` lines. Routes along column `c` to `(dst_r, c)`.
- **`PORT_ROW` (`PORT_BASE + 0x100`, Level 1 — Row / Hop-2 channel)**: `129`-line (`8,256 B`) TX + `129`-line (`8,256 B`) RX (`16,512 B`). Default fixed frame: `128` lines; variable drain frames: `1..129` lines. Routes along row `r` to `(r, dst_c)`.
- **`PORT_YPIPE` (`PORT_BASE + 0x200`, Level 3 — Cohort `Y`-pipeline channel)**: `512`-line (`32,768 B`) TX + `512`-line (`32,768 B`) RX (`65,536 B`). Fixed frame: `512` lines (`32,768 B` = 64 `yprep` entries x 8 live lines skipping statically-zero `carry_fold[0]` at `+192`, `B_Y = 65,536 = 1,024 * 64` packets). Routes strictly forward along the contiguous $K_{\text{coh}} = 1{,}024$-node row cohort (`pos -> pos + 1`).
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
