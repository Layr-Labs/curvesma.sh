# Machine Model Specification (`flat64-cohort-v5`)

This document fixes the exact execution model, instruction set, flat 64-bit per-node memory map, ideal random-word premise, blocking peer-port interconnect, and `no-LS64` sensitivity for `flat64-cohort-v5` on the `p256-ecdlp` track (`tracks/classical-group-work-v2.json`).

---

## 1. Standard Flat 64-Bit `grid72` Cluster Architecture

`flat64-cohort-v5` runs on the standard flat 64-bit 2D mesh **`grid72`**:

- **Topology**: $N = 2^{72}$ identical scalar AArch64 processors arranged in a $2^{36} \times 2^{36}$ grid indexed by `(r, c)` with $r, c \in \{0, \dots, 2^{36}-1\}$.
- **Private flat 64-bit address space**: Each node $(r, c)$ owns a standard flat, byte-addressed private virtual address space inside $[0, 2^{64})$ (peak $< 15.0\text{ EiB} < 16.0\text{ EiB} = 2^{64}\text{ B}$). Every load, store, `LD64B`, `ST64B`, `LDADD`, and `DC ZVA` executes against standard 64-bit addresses in the node's own local memory or its standard 4 KiB local MMIO port window.
- **Zero non-standard memory fabric**: There is **no** address-translation bridge, **no** multiword bank-latching mechanism, **no** >64-bit local addressing, **no** shared global address space, and **no** remote atomic (`CASP`/`LDADD`) memory access. All inter-node communication occurs exclusively via explicit, instruction-counted 2-hop block transfers over standard blocking point-to-point row/column FIFO ports (`block_tx_128_p256`, `relay1_block_p256`, `home_block_p256`, `y_pipe_step_p256`).
- **Work accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction on every node is charged 1 instruction equivalent, summed across all $N = 2^{72}$ processors, and divided by the borrowed track normalization constant $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group-operation unit. Elapsed wall-clock time does not define the score.

---

## 2. ISA Extensions & Disclosure (`no-LS64` Sensitivity)

All three assembly translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_home_p256.s`) assemble with zero warnings and zero errors under:

```text
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c
```

Total static code size is **3,147 scalar AArch64 instructions** (`12,588` bytes `.text`), audited byte-for-byte in `encoding_audit.json`. The architectural features used are:

| Extension / Feature | Instructions Used | Role in `flat64-cohort-v5` | Disclosure & Accounting |
| --- | --- | --- | --- |
| Base ARMv8-A 64-bit scalar | `add`/`adds`/`adc`/`adcs`, `sub`/`subs`/`sbc`/`sbcs`, `mul`/`umulh`, `and`/`orr`/`eor`/`bic`, `lsl`/`lsr`/`extr`/`bfi`/`ubfx`, `cmp`/`csel`/`cset`, `ldr`/`str`/`ldp`/`stp`, branches | Field arithmetic (`63`-inst $4\times 4$ mul, `43`-inst $4\times 4$ sqr, `27`-inst `extr` P-256 MontRed, `28`-inst hot 1-word MontDelta), LDEC table lookups, `umulh` bucket indexing, linear probing, control | Core scalar AArch64 ISA (`1` inst each). |
| `FEAT_LS64` (ARMv8.7-A) | `ld64b`, `st64b` | Single-instruction 64-byte aligned reads/writes for flat table rows, `yprep` lines, 128-record block transport, 64B 2-slot hash buckets, and cohort `Y`-pipelining | Strictly adheres to ARMv8.7-A rules (`64B`-aligned address, even `Rt <= 22`, base `Rn` disjoint from `Rt..Rt+7`), enforced in `a64_sim.py`. Exact `no-LS64` sensitivity reported below. |
| `FEAT_LSE` (ARMv8.1-A) | `ldadd` | Single-instruction staging pointer bump (`ldadd x15, x6, [x5]`) in `bwd_pair_p256` and `relay1_block_p256` | Standard ARMv8.1-A scalar atomic; replaces `ldr + add + str` on local private staging pointer arrays. |
| Ideal random-word oracle (`mrs Xd, rndr`, `FEAT_RNG` encoding) | `mrs x?, rndr` | Fresh independent uniform 64-bit random words for `gate_p256`, Phase-0 chain seeds, affine hash `(M_hash, A_hash)`, sign coin `sigma_1`, segment seeds, and batch blinds | **Explicit idealized premise (distinct from physical TRNG depletion):** Models the standard randomized-complexity coin tape of `tracks/classical-group-work-v2.json` ("fresh independent algorithm coins"): each `mrs Xd, rndr` always returns an independent uniform 64-bit word with `Z = 0` ($p_{\text{rndr,fail}} = 0$), rather than a failure-capable physical TRNG pool. Hence `gate_p256` executes in `6` constant-time instructions with exact open probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$. Non-power-of-two draws in $\mathbb{F}_p, \mathbb{F}_p^*, \mathbb{F}_r, \mathbb{F}_r^*$ still use bounded modular rejection ($T_{\text{rej}} = 16$) whose exhaustion probability is charged explicitly in `delta_p0_rej` and `delta_rej_main`. |
| `DC ZVA` (`DCZID_EL0 = 256B`) | `dc zva, x0` | Startup zeroing of the `14.0 EiB` local `HH_TABLE` (`zero_zva_256`, 64x unrolled = `130` insts / `16 KiB`) | Standard AArch64 data-cache zero instruction at `256`-byte block size (`BS = 6`), identical to accepted `grid72` submissions. Charged in full inside `E_run` (`3.995` insts/inc). |

### Exact `no-LS64` Sensitivity

Replacing every `ld64b` and `st64b` instruction across the entire algorithm (leaf hot path, cohort `Y`-pipeline, 2-hop block transport, home hot/cold probing, count-aware end-of-group partial drains, table builds, Phase-0 2-hop transport, and worst-case continuation tail) with four scalar `ldp`/`stp` pairs (`+3` instructions per `ld64b`/`st64b`, conservative even on 3-word and 4-word rows):

- **Added expected instructions per incidence**: `+84.32` insts/inc
- **Exact `no-LS64` total work bound**: **`124.847805554282924`** (`log2` target-group-operation equivalents), compared to **`124.644059236977887`** with `FEAT_LS64`.

---

## 3. Explicit Disjoint 64-Bit Per-Node Virtual Address Map

Every data structure on a node $(r, c)$ occupies a fixed, 64-byte-aligned, strictly non-overlapping region inside $[0, 2^{64})$. `ledger.py::fixed_layout()` asserts strict non-overlap and `< 2^{64}` containment directly:

| Region | Start Address (Hex) | Exact Size (Bytes) | Human Size | Purpose |
| --- | --- | --- | --- | --- |
| `HH_TABLE` | `0x0000_0000_0000_0000` | `16,140,901,064,495,857,664` (`7 * 2^61`) | `14.0000 EiB` | `7 * 2^55` 64-byte 2-slot linear-probing buckets (`7 * 2^56` 32B slots; `PROBE_CAP = 128`); also reused during Phase 0 as temporary radix-sort / deterministic Sidon-filter double buffer (`<= 1.0 EiB`) before `zero_zva_256` zeroes it for the main attack |
| `TABLES` | `0xE000_0000_0000_0000` | `409,895,213,517,570,048` | `0.3555 EiB` | 6-window flat tables for `P_X = 28` pairs (`28` `tau0` + `56` `c1` of `5*2^43` rows + `56` `comb` of `11*2^42` rows, `64B`/row) |
| `HOP1_STAGE` | `0xE800_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-1 row staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP2_STAGE` | `0xE808_0000_0000_0000` | `562,949,953,421,312` (`2^49`) | `512.0 TiB` | `2^36` Hop-2 column staging buffers (`8 KiB` stride; `4 KiB` = `128` recs triggers `tbnz #12` flush) |
| `HOP1_PTRS` | `0xE810_0000_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 1 |
| `HOP2_PTRS` | `0xE810_0080_0000_0000` | `549,755,813,888` (`2^39`) | `512.0 GiB` | `2^36` 8-byte staging write pointers for Hop 2 |
| `PHASE0_BUF` | `0xE820_0000_0000_0000` | `4,503,599,627,370,496` (`2^52`) | `4.0 PiB` | Phase-0 receive/sort buffer (`P0_RECV_CAP = 2^46` 64B records = `16x` mean `2^42`) |
| `SEED_ARCHIVE` | `0xE860_0000_0000_0000` | `260,835,328,000` | `242.9 GiB` | Retained segment seeds `(b_c, c_c, s_c)` for `512 * 3,980,000 = 2,037,760,000` segments (`128B`/seg) |
| `CAND_BUF` | `0xE870_0000_0000_0000` | `8,796,093,022,208` (`2^43`) | `8.0 TiB` | Home candidate pair queue (`CAND_CAP = 2^37` 64B candidate pairs) |
| `REQ_BUF` | `0xE878_0000_0000_0000` | `8,796,093,022,208` (`2^43`) | `8.0 TiB` | Source-node resolution query queue (`REQ_CAP_NODE = 2^37` 64B requests) |
| `SCRATCH_CODE` | `0xE880_0000_0000_0000` | `268,435,456` (`2^28`) | `256.0 MiB` | `.text` (`12,588 B`), stack, `yprep` batch buffer (`2048 * 640 B`), `PQ_buf`, `pair_meta`, `eps_tab` |
| `PORT_MMIO` | `0xF000_0000_0000_0000` | `4,096` (`0x1000`) | `4.0 KiB` | Standard blocking row/column peer FIFO port window |

- **Peak per-node storage**: `16,556,377,082,920,177,664` bytes $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$.
- **Peak cluster storage** ($N = 2^{72}$ nodes): `78,185,280,214,133,355,768,266,333,064,319,566,086,144` bytes $\le 2^{135.844021}\text{ B}$.
- **Nonuniform advice**: `0` bytes (`memory_log2_bytes` includes all retained seeds, tables, buffers, and code; `nonuniform_advice_log2_bytes = 0`).

---

## 4. Blocking Peer-Port Interconnect (`PORT_MMIO`)

Each node $(r, c)$ communicates with peers in its own row $(r, \cdot)$ and column $(\cdot, c)$ through a standard 4 KiB MMIO FIFO window at `PORT_BASE = 0xF000_0000_0000_0000`:

- `+0x000` (`TX_PEER`, 64-bit write): sets the 36-bit destination peer index along the row or column for the next packet.
- `+0x040` (`TX_DATA`, 64-byte `st64b` write): pushes one 64-byte line into the blocking TX FIFO.
- `+0x080` (`RX_PEER`, 64-bit read): returns the 36-bit sender peer index for the next incoming packet.
- `+0x0C0` (`RX_DATA`, 64-byte `ld64b` read): pops one 64-byte line from the blocking RX FIFO.

All four communication operations execute real, assembled AArch64 kernels over this exact MMIO interface (verified in `a64_sim.py` and `experiment.py`):

1. **Cohort `Y`-pipeline (`y_pipe_step_p256`)**: Within each contiguous row cohort of $K_{\text{coh}} = 1{,}024$ nodes, the cohort leader computes `ychain_batch_p256` and `yprep_p256` (`640 B` = `10` 64B lines per `Y`-entry) and streams each `B_Y = 2,048` batch linearly across its 1,023 cohort peers via nearest-neighbor row hops (`52` insts/entry worst case, `0.93` insts/inc).
2. **Hop-1 emission (`bwd_pair_p256` + `block_tx_128_p256`)**: Each emitted 32-byte record routes on its 36-bit destination row `d0 = L2[63:28]` into `HOP1_STAGE[d0]`. Every `128` records (`4 KiB`, detected by `tbnz x6, #12` on an `8 KiB`-aligned stride), the cold stub flushes `64` lines (`4 KiB`) along column `c_src` to relay node `(d0, c_src)`.
3. **Hop-2 relay (`relay1_block_p256` + `block_tx_128_p256`)**: Relay `(d0, c_src)` unpacks `128` records, extracts destination column `d1 = L0[63:28]`, overwrites `w1[63:28]` with `r_src`, stages into `HOP2_STAGE[d1]`, and flushes every `128` records along row `d0` to home node `(d0, d1)`.
4. **Home insertion (`home_block_p256`)**: Home node `(d0, d1)` unpacks `128` records, maps the untouched 64-bit middle label word `w0 = L1` into `[0, 7 * 2^{55})` via one `umulh x28, w0, x23` (`x23 = 7 << 55`), performs 2-slot linear probing with hard `PROBE_CAP = 128` and exact 102-bit local key matching (`174` total exact key bits), and appends collisions to `CAND_BUF`.

5. **Count-aware end-of-group partial drain (`drain_tx_var_p256`, `drain_relay1_var_p256`, `drain_home_var_p256`)**: At the end of each group (separated by 3 global sub-barriers), every node flushes its $2^{36}$ Hop-1 buffers (Sub-phase 1) and $2^{36}$ Hop-2 buffers (Sub-phase 2) using an explicit 1-line (64B) count header carrying $k = (\text{ptr} \mathbin{\&} \texttt{0x1FFF}) \gg 5 \in [0, 128]$, resetting the staging pointer to `buf_base`, zeroing the unused upper 32 bytes of the final data line whenever $k$ is odd, and processing **only** the $k$ valid records at the relay and home receivers. Charged at full $k = 128$ worst-case cost on every executed group (`row grp_drain = 0.9686` insts/inc; zero stale-tail retransmission or duplicate candidates).
