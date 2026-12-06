# Machine Model Specification (`flat64-cohort-v21`)

This document fixes the exact execution model, instruction set, flat 64-bit per-node memory map (including power-of-two window and staging alignments), ideal random-word premise, 5-channel bounded 1-packet hardware FIFO interconnect (with explicit 9-level 16-ary passive axis-fabric disclosure and both `FEAT_LS64` and `no-LS64` scalar subaccess protocols), non-deadlocking `T_REJ = 16` fallback-scalar-1 protocol, ARMv8 `WFE` wakeup semantics, ARMv8 `DC ZVA` granule disclosure (`BS = 9` `2,048 B`, with exact `BS = 6` `256 B` sensitivity), and `no-LS64` sensitivity for `flat64-cohort-v21` on `p256-ecdlp` (`tracks/classical-group-work-v2.json`).

---

## 1. Standard Flat 64-Bit `grid72` Cluster Architecture

`flat64-cohort-v21` runs on the standard flat 64-bit 2D mesh **`grid72`**:

- **Topology**: $N = 2^{72}$ identical scalar AArch64 processors arranged in a $2^{36} \times 2^{36}$ grid indexed by `(r, c)` with $r, c \in \{0, \dots, 2^{36}-1\}$.
- **Private flat 64-bit address space**: Each node `(r, c)` owns a standard flat, byte-addressed private virtual address space inside $[0, 2^{64})$ (peak `18,430,419,927,739,652,608 B` $\le 2^{63.998723}\text{ B} < 2^{64}\text{ B}$). Every load, store, `LD64B`, `ST64B`, `LDADD`, and `DC ZVA` executes against standard 64-bit addresses in the node's own local memory or its standard 4 KiB local MMIO port window.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** >64-bit local addressing, **no** shared global address space, **no** remote atomic (`CASP`/`LDADD`) memory access, and **no** out-of-band hardware global-quiescence oracle. All inter-node communication and distributed global quiescence detection execute exclusively via explicit, instruction-counted, deadlock-free scalar AArch64 kernels over five physically separate bounded 1-packet hardware FIFO ports (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`; `51,712 B` total hardware FIFO storage per node).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every node (including every `STATUS` poll, `wfe`, scheduler dispatch, distributed binary-tree barrier, and candidate-resolution instruction) is charged 1 instruction equivalent, summed across all $N = 2^{72}$ processors, and divided by $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit.

---

## 2. ISA Extensions & Disclosures (`no-LS64` & `256B DC ZVA` Sensitivities)

All six assembly translation units (`field_fwd_p256.s`, `fwd_p256.s`, `bwd_pos_p256.s`, `bwd_neg_p256.s`, `route_p256.s`, `home_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-none-elf -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **`13,323` scalar AArch64 instructions** (`53,292` bytes `.text`), audited byte-for-byte in `encoding_audit.json` (zero `x18` references, zero SIMD/SVE instructions).

| Extension / Feature | Instructions Used | Role in `flat64-cohort-v21` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches, `wfe` | Field arithmetic (`62`-inst 6-chain $4\times 4$ mul, `42`-inst `umulh<=2^64-2` $4\times 4$ sqr, `26`-inst exact mod-$2^{256}$ P-256 MontRed, `25`-inst hot 1-word MontDelta + `5`-inst `fold1`/`fold2`, zero-frame `107`/`85`-inst `gfp_mul`/`gfp_sqr`), fused-$B_Y$ 6x-dual-pair `fwd_pair_p256` (`277` hot / `293` WC per dual-pair = **`138.5` hot/pair**, 64B-packed dual `tau0` rows, `4 KiB` 2D `eps_tab_2d`, `ld64b x0, [sp]` for `t_off_2..5`, zero `ld64b` on Pair B `MontMul`, `24`/Y outer, `42` pro/epi, 64B-aligned `256`-B frame), symmetric fused-$B_Y$ 3x-unrolled `bwd_pair_p256`/`bwd_pair_neg_p256` (**`777` hot**, `808` WC arith, `28`/Y outer, `69` pro/epi: `bfi`/`bic`/`csel` aligned-window `c1`+`comb` lookup `-24`/pair, `bic` `~d0`-indexed `HOP1_PTRS` emit `-4`/pair, `ubfx x1, x14, #14, #36` flush-stub peer recovery, `Win5_c0`/`Win5_c1` in `comb` ptr words 5 & 7), straight-line `batch_y_driver_p256` (`0`/Y, `42` pro/epi, max stack `<= 848 B` in `bwd` / `<= 384 B` in `fwd`), `576`-B `yprep_p256` (`4,049` WC), 16-`Y` `PORT_YPIPE`, 32x-unrolled Dirichlet-stride (`K_dir=1,024`) table builders (`tbld_tau0_p256` 32B dual-half `stp+stp` with zero `st64b`; bit-inverted Win 2/5 `c1`/`comb`), `block_tx_256_p256` (`392`), `bic` `~d1`-indexed `relay1_block_p256` (**`1,426` hot**, `dr1_var_wc = 1,942`, `ubfx x1, x6, #14, #36` flush recovery), `15.7031 EiB` `umulh` (`0x03ED`, `K_HH=1005`) zero-fill + Slot-1-swap `ST64B` `home_block_p256` (`1,437` hot), level-ordered schedulers, distributed binary-tree quiescence barriers | Core scalar AArch64 ISA (`1` inst each; every `wfe`, poll, barrier, and candidate-resolution instruction explicitly charged via `proof.md` Sec. 2.4–2.5). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64-byte aligned reads/writes for dual-pair `tau0` / `c1` / `comb` rows, `eps_tab_2d`, `[sp, #0]` (`t_off_2..5` in `fwd`, `emit_cfg` in `bwd`), `PQ_buf`, `B_next`, `F_fast`, `yprep` lines, 256-record block transport, 64B 2-slot hash buckets, 144-line `PORT_YPIPE`, and 64B `PORT_BAR` messages | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, zero `x18` overlap, base `Rn|SP` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x23, x14, [x12]` / `ldadd x25, x6, [x5]`) in `bwd_pair[_neg]_p256`, `relay1_block_p256`, `drain_relay1_var_p256` | Standard ARMv8.1-A scalar atomic on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coins `(sigma_1, sigma_2)`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the standard randomized-complexity coin tape of `tracks/classical-group-work-v2.json`: each `mrs Xd, rndr` returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$). Non-power-of-two draws use bounded modular rejection ($T_{\text{rej}} = 16$) with deterministic non-deadlocking fallback scalar `1` (Section 5 below), charged in `delta_p0_rej` and `delta_rej_main`. |
| Event-driven `wfe` port wakeup | `wfe` + ARMv8 1-bit Event Register | Zero-busy-spin sleep inside all data schedulers and distributed binary-tree barrier kernels | **Explicit local port-event premise (zero external barrier hardware):** Local port controller asserts the core's ARMv8 1-bit Event Register **strictly** on a `0 -> 1` transition of `RX_READY` or `TX_READY` on one of that node's 5 local ports, with zero spurious wakeups (`W(t) + E(t) <= T(t)`). |
| `DC ZVA` (`DCZID_EL0.BS = 9`, `2,048 B`) | `dc zva, x0` | Startup zeroing of the `15.7031 EiB` local `HH_TABLE` (`zero_zva_2048`, 256x unrolled = `514` insts / `512 KiB`) | Standard ARMv8-A architectural `DC ZVA` maximum granule (`DCZID_EL0.BS = 9` $\implies 2{,}048\text{ B}$, ARMv8-A ARM D19.2.33), charged in full inside `E_run` (`0.5548` insts/inc). Exact `BS = 6` (`256 B`) sensitivity disclosed below. |

### Exact `no-LS64` & `256B DC ZVA` Sensitivities and Scalar FIFO Subaccess Protocol

Every hardware port aperture (`0x100` bytes, Section 4) exposes a standard 64-byte TX line register window at `[port + 0x40 .. +0x7F]` and a 64-byte RX line register window at `[port + 0xC0 .. +0xFF]`. Without `FEAT_LS64`, every RAM or FIFO `ld64b`/`st64b` is replaced 1-for-1 by four ascending `ldp`/`stp` instructions across `+0..+48` (`+3` instructions, zero extra address arithmetic; implemented in `a64_sim.py` and verified live on all 5 port types in `experiment.py`):

- **`no-LS64` sensitivity**: `+96.31` insts/inc $\implies$ **`124.723955253238814`** (`log2` target-group-operation equivalents; `-62.21 mbit` better than `flat64-cohort-v20` because dual-pair `tau0` cuts `fwd` LS64 loads from `20` to `12` per 2 pairs and `tbld_tau0_p256` uses zero `st64b`).
- **`256B DC ZVA` (`DCZID_EL0.BS = 6`) sensitivity**: `+3.89` insts/inc $\implies$ **`124.479671203738367`** (`log2` target-group-operation equivalents), compared to **`124.468496133951887`** at `BS = 9` (`2,048 B`).

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map & Power-of-Two Alignments

Every data structure and hardware port buffer on node `(r, c)` occupies a fixed, strictly disjoint region inside $[0, 2^{64})$ verified in `ledger.py::fixed_layout()`. Inside `TABLES` (starting at `0xFB40_0000_0000_0000`, `2^54`-aligned), all **480** 43-bit windows (`12*4` dual-`tau0` + `48*4` `c1` + `48*5` `comb`, each `2^49 B`) are laid out contiguously first (every single one strictly `2^49`-aligned for single-instruction `bfi Xbase, Xwin, #6, #43`), followed contiguously by all **168** 42-bit windows (`12*2` dual-`tau0` + `48*2` `c1` + `48*1` `comb`, each `2^48 B`, every single one strictly `2^48`-aligned for single-instruction `bic Xbase_inv, Xbase_inv, Xreg, lsr #16` with `Xbase_inv = BASE | (0x3FFFFFFFFFF << 6)`), with **zero alignment padding bytes**. In each `comb` table, 43-bit Window 5 (`2^49 B`, `2^49`-aligned) splits into two contiguous `2^48`-aligned 42-bit halves `[Win5_BASE, Win5_BASE + 2^48)` (`c = 0`) and `[Win5_BASE + 2^48, Win5_BASE + 2^49)` (`c = 1`), both stored in bit-inverted `~w5_lo` order with `Win5_c0` and `Win5_c1` stored in words 5 and 7 of the 64B `comb` pointer block (`csel + bic` preserving NZCV from `adcs x30`).

| Region | Start Address (Hex) | Alignment | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | ---: | ---: | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `2^64` | `18,104,470,502,016,450,560` (`1005 * 2^54`) | `15.7031 EiB` | `1005 * 2^48` 64-byte 2-slot buckets (`K_HH = 1005`, `0x03ED`); reused during Phase 0 as temporary radix-sort / Sidon-filter double buffer before `zero_zva_2048` |
| `TABLES` | `0xFB40_0000_0000_0000` | `2^54` | `317,503,773,731,545,088` | `0.2754 EiB` | `12` dual-pair `tau0` + `48` `c1` + `48` `comb` (`480 * 2^49 + 168 * 2^48` B; zero padding) |
| `HOP1_STAGE` | `0xFFC0_0000_0000_0000` | `2^50` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | `2^36` Hop-1 staging buffers (`16 KiB` stride; `ubfx #14, #36` recovers exact `d0`) |
| `HOP2_STAGE` | `0xFFC4_0000_0000_0000` | `2^50` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | `2^36` Hop-2 staging buffers (`16 KiB` stride; `ubfx #14, #36` recovers exact `d1`) |
| `HOP1_PTRS` | `0xFFC8_0000_0000_0000` | `2^39` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging pointers indexed by `~d0` (`bic x12, x20, x2, lsr #25`) |
| `HOP2_PTRS` | `0xFFC8_0080_0000_0000` | `2^39` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging pointers indexed by `~d1` (`bic x5, x20, x9/x13, lsr #25`) |
| `PHASE0_BUF` | `0xFFD0_0000_0000_0000` | `2^52` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records) |
| `SEED_ARCHIVE` | `0xFFE0_0000_0000_0000` | `2^48` | `302,899,200,000` | `282.1 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `2,366,400,000` segments (`128B`/seg) |
| `CAND_BUF` | `0xFFE1_0000_0000_0000` | `2^48` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^43` 64B candidate pairs) |
| `REQ_BUF` | `0xFFE9_0000_0000_0000` | `2^48` | `1,125,899,906,842,624` (`2^50`) | `1.0 PiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^44` 64B requests) |
| `SCRATCH_CODE` | `0xFFF9_0000_0000_0000` | `2^48` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`53,292 B`), `NodeCtx` (`64 B`), `tree_cfg` (`80 B`), stack (`<= 848 B < 1 KiB`), `lanes/steps/scr` (`6,291,584 B`), `yprep` (`18.0 MiB`), `PQ_buf` (`50.0 MiB`), `pair_meta`, `tau_dual_ptrs` (`768 B`), `eps_tab_2d` (`4,096 B` = `64 * 64 B`), Dirichlet sort scratch (`64 KiB`) (total `~74.2 MiB << 256 MiB`) |
| `PORT_MMIO` | `0xFFFA_0000_0000_0000` | `4 KiB` | `4,096` (`0x1000`) | `4.0 KiB` | 5-port MMIO register window (`COL +0x000`, `ROW +0x100`, `YPIPE +0x200`, `BAR_COL +0x300`, `BAR_ROW +0x400`) |
| `HW_FIFOS` | `0xFFFA_0000_0000_1000` | `4 KiB` | `51,712` | `50.5 KiB` | Strictly bounded 1-packet hardware FIFOs (`COL`: `16,512 B`; `ROW`: `16,512 B`; `YPIPE`: `18,432 B`; `BAR_COL`: `128 B`; `BAR_ROW`: `128 B`) |

- **Peak per-node storage**: `18,430,419,927,739,652,608` bytes $\le 2^{63.998723}\text{ B} < 2^{64}\text{ B}$ (explicitly includes `HW_FIFOS`).
- **Peak cluster storage** ($N = 2^{72}$ nodes): `87,035,197,331,970,523,974,909,252,126,536,963,719,168` bytes $\le 2^{135.998723}\text{ B}$.
- **Nonuniform advice**: `0` bytes ($2^0\text{ B}$).

---

## 4. Five-Channel Bounded-FIFO Interconnect & Explicit 2D Axis-Fabric Disclosure

Each node `(r, c)` connects to five **physically separate** point-to-point hardware FIFO channels inside `PORT_BASE = 0xFFFA_0000_0000_0000`, with strictly **1-packet TX + 1-packet RX** capacity per port (`51,712 B` total hardware FIFO storage per node):

- **`PORT_COL` (`PORT_BASE + 0x000`, Level 2 — Column / Hop-1 channel)**: `129`-line (`8,256 B`) TX + `129`-line (`8,256 B`) RX (`16,512 B`). Fixed frame: `128` lines (`8,192 B`, 256 records); variable drain frames: `1..129` lines. Routes along column `c` to `(dst_r, c)`.
- **`PORT_ROW` (`PORT_BASE + 0x100`, Level 1 — Row / Hop-2 channel)**: `129`-line (`8,256 B`) TX + `129`-line (`8,256 B`) RX (`16,512 B`). Fixed frame: `128` lines; variable drain frames: `1..129` lines. Routes along row `r` to `(r, dst_c)`.
- **`PORT_YPIPE` (`PORT_BASE + 0x200`, Level 3 — Cohort `Y`-pipeline channel)**: `144`-line (`9,216 B`) TX + `144`-line (`9,216 B`) RX (`18,432 B`). Fixed frame: `144` lines (`9,216 B` = 16 `yprep` entries). Nearest-neighbor point-to-point link along the contiguous $K_{\text{coh}} = 1{,}024$-node row cohort (`pos -> pos + 1`).
- **`PORT_BAR_COL` (`PORT_BASE + 0x300`, Level 4)** & **`PORT_BAR_ROW` (`PORT_BASE + 0x400`, Level 4)**: `1`-line (`64 B`) TX + `1`-line (`64 B`) RX (`128 B` each). Static binary-tree parent/child links (`<= 2` children, `<= 1` parent) along column `c` / row `r`.

**Explicit 2D Axis-Fabric Analytical Machine Premise**: Under `tracks/classical-group-work-v2.json` (which charges every retired scalar AArch64 CPU instruction on every node and treats passive wire/crossbar transport as hardware interconnect rather than CPU instructions), each $2^{36}$-node column (`PORT_COL`) and each $2^{36}$-node row (`PORT_ROW`) is wired by a passive non-blocking **9-level 16-ary radix butterfly/crossbar** ($16^9 = 2^{36}$, consuming zero CPU instructions per switching stage) connecting the `PORT_COL`/`PORT_ROW` TX and RX 1-packet FIFOs along that 1D axis, with hardware backpressure holding a sender's committed 1-packet TX FIFO (`TX_READY = 0`) until the destination's 1-packet RX FIFO is empty (`RX_READY = 0`) and receives the packet. Every single CPU instruction that constructs, polls (`STATUS`), sleeps (`WFE`), transmits, receives, routes (`relay1_block_p256`), inserts (`home_block_p256`), or synchronizes (`bar_quiesce_axis_p256`, `bar_tree_pass_p256`) is explicitly assembled, emulated, and charged 1-for-1 in `ledger.py`.

Within each port's `0x100`-byte aperture, the registers are `+0x00` (`TX_PEER`: `peer = val & 0xFFFFFFFFFFFF`, `n_lines = (val >> 48) or default_lines`), `+0x10` (`STATUS`: `bit0 = TX_READY`, `bit1 = RX_READY`), `+0x40..+0x7F` (`TX_DATA`: `st64b` or 4 ascending `stp`), `+0x80` (`RX_PEER`), and `+0xC0..+0xFF` (`RX_DATA`: `ld64b` or 4 ascending `ldp`). `NodeCtx` layout (`64 B` in `SCRATCH_CODE`) is `[+0x00: PORT_COL, +0x08: PORT_ROW, +0x10: PORT_YPIPE, +0x18: HOP2_PTRS, +0x20: HH_TABLE, +0x28: CAND_BUF, +0x30: &cand_cnt, +0x38: CAND_CAP]`.

---

## 5. Non-Deadlocking `T_REJ = 16` Modular-Rejection Fallback Protocol

Whenever a node draws a uniform scalar in $\mathbb{Z}_r^*$ (Phase-0 `(a_c, s_c)`, main-loop `(b_c, c_c, s_c)`) or $\mathbb{F}_p^*$ (startup `M_hash`, batch blind `r_1`) via bounded rejection ($T_{\text{rej}} = 16$ tries of `mrs rndr`):
1. If any try lands in the valid target interval, it is used directly.
2. If all `16` tries reject (event $E_{\text{rej}}$, total cluster-wide probability $\delta_{\text{p0,rej}} + \delta_{\text{rej,main}} \le 2.67 \times 10^{-122}$), the node **never aborts locally or skips any interconnect packet**; instead it sets a sticky local flag `rej_fail = 1`, substitutes the valid deterministic fallback scalar **`1`** ($\in [1, r-1] \cap [1, p-1]$, non-zero so no point-at-infinity or zero-denominator division is introduced by the fallback), and executes its full prescribed `PORT_YPIPE` packet sequence (`2,048` 16-`Y` packets/batch), data schedules, and `PORT_BAR` barriers identically to a normal run.
3. Consequently, **zero cohort peers ever stall waiting on `PORT_YPIPE` or `PORT_BAR`**, preserving strict 5-level deadlock-freedom on **100% of coin tapes** (verified live on a 3-node cohort in `experiment.py::_check_rej16_fallback`). The `rej_fail` bit is OR-aggregated at the 2D `bar_tree_pass_p256` barrier to suppress output on $E_{\text{rej}}$, and the worst-case continuation cost on $E_{\text{rej}}$ is fully charged inside `delta_fail_det * W_opened_wc` (`row cap_tail`).
