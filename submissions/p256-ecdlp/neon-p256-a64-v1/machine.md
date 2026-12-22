# Machine Model, Memory Layouts, and Scalar Kernels (`neon-p256-a64-v1`)

## 1. Role-Separated Flat 64-Bit Cluster (`grid73_sep`)

The cluster `grid73_sep` consists of $N_{\mathrm{tot}} = N_H + N_G$ standard scalar ARMv8.7-A (`+ls64+lse+rng`) nodes partitioned into two roles sharing a common column dimension $H_{\mathrm{cols}} = G_{\mathrm{cols}} = 2^{37}$:

- **Home/Relay Grid ($H$-nodes):** $H_{\mathrm{rows}} \times H_{\mathrm{cols}} = 2^{36} \times 2^{37} = 2^{73}$ nodes indexed by $(d_0, d_1) \in [0, 2^{36}) \times [0, 2^{37})$. Each $H$-node holds the local `HH_TABLE` shard for its $(d_0, d_1)$ partition, runs `relay1_block_p256` on column arrivals, runs `home_block_p256` on row arrivals, and executes Phase-0 candidate collection and Round R4 verification.
- **Generator Grid ($G$-nodes):** $G_{\mathrm{rows}} \times G_{\mathrm{cols}} = 2^{27} \times 2^{37} = 2^{64}$ nodes indexed by $(r_g, c_{\mathrm{src}}) \in [0, 2^{27}) \times [0, 2^{37})$. Each row of $G$-nodes is partitioned into $N_{\mathrm{coh}} = N_G / K_{\mathrm{coh}} = 2^{53}$ cohorts of $K_{\mathrm{coh}} = 2{,}048$ nodes sharing a common $Y$-chain stream over `PORT_YPIPE`. Each $G$-node holds one Equal-Sum Hexad ($r = 3$ pairs, $M_X = 6$ points, $12$ leaves per $Y$) and its private 5-window lookup tables.

Every node executes standard scalar ARMv8.7-A instructions over a strictly private flat 64-bit address space $[0, 2^{64})$ bytes. The architecture includes zero custom memory bridges, zero passive-wire triggers, zero remote memory atomics, and zero addresses beyond 64 bits. All cross-node transfers use bounded 1-packet hardware FIFOs accessed via memory-mapped registers (`PORT_MMIO`), and every instruction executed on senders, relays, receivers, and (in the switched-fabric sensitivity) radix-8 switch cores is billed explicitly.

## 2. Architectural Premises and Exact Sensitivities

Each node uses the following ARMv8.7-A capabilities, with every non-baseline premise quantified by an exact pure-`Fraction` sensitivity in `ledger.py`:

1. **ISA Extensions (`+ls64+lse+rng`):** 64-byte single-copy loads/stores (`ld64b`/`st64b`), atomic fetch-add (`ldadd`), and an idealized always-available uniform 64-bit random-word instruction (`mrs Xd, rndr`). Replacing every `ld64b`/`st64b` with four 16-byte `ldp`/`stp` pairs (`+3` instructions per `ld64b`/`st64b`) raises the certified bound from `124.322581879464998` to `124.641199974005354` (`+111.15` instructions per $X$-incidence).
2. **Block Zeroing (`DC ZVA`):** Architectural `DCZID_EL0.BS = 9` (2,048-byte `dc zva` stride) zeros `HH_TABLE` in `zero_zva_2048` (`514` instructions per 512 KiB). Reducing `DC ZVA` to `BS = 6` (256-byte stride) raises the certified bound to `124.335174006309012` (`+3.95` instructions per $X$-incidence).
3. **Event Wait (`WFE`):** `wfe` suspends a core until a local FIFO port experiences a `TX` full-to-empty or `RX` empty-to-occupied state transition. No external barrier-wakeup hardware exists; `a64_sim.py` enforces `wfe_count <= tx_transitions + rx_transitions` on every core.
4. **Axis-Switched Hardware FIFOs (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`):** Five physically separate channels hold at most one full packet in `TX` and one in `RX` (`107,008` bytes total per node, detailed in Section 4). In the baseline model, committed packets are delivered along their axis by the interconnect fabric. To audit the full scalar routing cost without hardware switching, `route_p256.s` assembles a complete 8-traffic-class radix-8 13-stage scalar-switched butterfly (`sw8_step_p256` and `sw8_quiesce_axis_p256`, $\lceil 37 / 3 \rceil = 13$ stages per axis) with physically separate data and barrier switches and switch-inclusive bit-47 in-band marker-wave quiescence. Billing every switch instruction raises the certified bound to `124.630091947246924` (`+107.04` instructions per $X$-incidence).

## 3. Strictly Disjoint Private Flat 64-Bit Memory Maps

`ledger.py::fixed_layouts()` verifies that every region on both node types is 64-byte aligned, strictly non-overlapping, and strictly below $2^{64}$ bytes.

### 3.1 Dedicated $G$-Node Memory Map (`15.252 EiB` = `2^{63.930926} B < 2^{64} B`)

Every $G$-node allocates 18 all-5-window `(52, 51, 51, 51, 51)` 64-byte-row lookup tables: 5 single mod-$p$ tables ($u'$, $J_3$, $I_{p,0}, I_{p,1}, I_{p,2}$), 1 dual mod-$p$ table ($J_2$), 6 single 192-bit torus tables ($c_{1,0}\dots c_{1,5}$), and 6 combined mod-$p$ + torus tables ($\mathrm{comb}_0\dots \mathrm{comb}_5$, each carrying an extra 51-bit Window-4 slab for `MontSqr` carry $c = 1$). Total table volume is $(12 \cdot 6 + 6 \cdot 7) \cdot 2^{57} = 114 \cdot 2^{57} = 14.250\text{ EiB}$.

To guarantee single-instruction `bfi x8, reg, #6, #52` addressing on every 52-bit Window-0 slab without carry or bit-57 clobber, all 18 Window-0 slabs ($2^{58}$ B each) are placed first at $2^{58}$-aligned offsets $[0, 36) \cdot 2^{57}$ (`0x0000_0000_0000_0000` to `0x4800_0000_0000_0000`), followed by all 78 Window-1..5 slabs ($2^{57}$ B each) at $[36, 114) \cdot 2^{57}$ (`0x4800_0000_0000_0000` to `0xE400_0000_0000_0000`). Window-4 slabs store base pointers OR'd with `((1 << 51) - 1) << 6` so single-instruction `bic reg, reg, hi_limb, lsr #7` indexes bits `[255:205]` in descending stride (`-64` B).

| Region | Start Address | Size (Bytes) | Role |
|---|---|---|---|
| `G_TABLES_5W` | `0x0000_0000_0000_0000` | `114 * 2^57` (`14.250 EiB`) | 18 all-5-window 64-B local tables |
| `REQ_BUF` | `0xE800_0000_0000_0000` | `2^53 * 128` (`1.000 EiB`) | Round R1 resolution request buffer (`REQ_CAP_NODE = 2^53`) |
| `HOP1_STAGE` | `0xF800_0000_0000_0000` | `2^36 * 32,768` (`2.000 PiB`) | Double-buffered 512-rec Hop-1 output queues |
| `HOP1_PTRS` | `0xF900_0000_0000_0000` | `2^36 * 8` (`512.0 GiB`) | Inverted-`d0` (`bic`) Hop-1 tail pointers |
| `SEED_ARCHIVE` | `0xFA00_0000_0000_0000` | `297.6e9 * 128` (`34.65 TiB`) | Per-segment `(b, c, s)` seeds for Round R2 replay |
| `SCRATCH_CODE` | `0xFFC0_0000_0000_0000` | `2^28` (`256 MiB`) | Code (`57,264 B`), stack, `yprep` (`32 MiB`), `PQ_buf`, `hexad_meta` |
| `PORT_MMIO` | `0xFFC9_1000_0000_0000` | `4,096` | 5-channel FIFO control and status registers |
| `HW_FIFOS` | `0xFFC9_1000_0000_1000` | `107,008` | 5-channel 1-packet hardware FIFO storage |

Total $G$-node RAM is `17,584,343,387,892,462,080` bytes ($\le 2^{63.930926}\text{ B} < 2^{64}\text{ B}$).

### 3.2 Dedicated $H$-Node Memory Map (`8.015 EiB` = `2^{63.002464} B < 2^{64} B`)

Every $H$-node places its power-of-2 `HH_TABLE` ($2^{57}$ two-slot 64-byte buckets plus `PROBE_CAP = 47` tail-guard buckets) at virtual address `0x0`, allowing single-instruction bucket masking `and x29, x4, #0x7fffffffffffffc0` with zero multiplication or wraparound logic.

| Region | Start Address | Size (Bytes) | Role |
|---|---|---|---|
| `HH_TABLE` | `0x0000_0000_0000_0000` | `(2^57 + 47) * 64` (`8.000 EiB`) | Power-of-2 2-slot bucket table + 47 tail guards |
| `CAND_BUF` | `0x9000_0000_0000_0000` | `2^46 * 128` (`8.000 PiB`) | Monotonic candidate buffer (`CAND_CAP = 2^46`) |
| `HOP2_STAGE` | `0xA000_0000_0000_0000` | `2^37 * 32,768` (`4.000 PiB`) | Double-buffered 512-rec Hop-2 output queues |
| `PHASE0_BUF` | `0xB000_0000_0000_0000` | `2^45 * 64` (`2.000 PiB`) | Phase-0 Stage-A/B receive buffer (`P0_RECV_CAP = 2^45`) |
| `HOP2_PTRS` | `0xC000_0000_0000_0000` | `2^37 * 8` (`1.000 TiB`) | Inverted-`d1` (`bic`, 37-bit) Hop-2 tail pointers |
| `SCRATCH_CODE` | `0xFFC0_0000_0000_0000` | `2^28` (`256 MiB`) | Code (`57,264 B`), stack, and scratch buffers |
| `PORT_MMIO` | `0xFFC9_1000_0000_0000` | `4,096` | 5-channel FIFO control and status registers |
| `HW_FIFOS` | `0xFFC9_1000_0000_1000` | `107,008` | 5-channel 1-packet hardware FIFO storage |

Total $H$-node RAM is `9,239,135,735,330,749,888` bytes ($\le 2^{63.002464}\text{ B} < 2^{64}\text{ B}$). Cluster-wide peak RAM is $N_H \cdot \mathrm{RAM}_H + N_G \cdot \mathrm{RAM}_G = 87{,}585{,}543{,}736{,}598{,}932{,}265{,}971{,}823{,}462{,}322{,}458{,}853{,}376$ bytes ($\le 2^{136.007817}\text{ B}$).

## 4. Bounded 1-Packet Hardware FIFOs (`107,008 B/Node`)

Five physically separate FIFO pairs sit at `PORT_MMIO` (`0xFFC9_1000_0000_0000`, stride `0x100` per channel):

| Channel | Base Offset | Max Packet Lines (64 B) | TX + RX Bytes | Traffic Class |
|---|---|---|---|---|
| `PORT_COL` | `+0x000` | `257` | `32,896` | Hop-1 512-rec blocks (`256`), partial drains (`<=257`), R1/R3 col relays (`1..2`) |
| `PORT_ROW` | `+0x100` | `257` | `32,896` | Hop-2 512-rec blocks (`256`), partial drains (`<=257`), R1/R3 row packets (`1..2`) |
| `PORT_YPIPE` | `+0x200` | `320` | `40,960` | 32-$Y$ `yprep` blocks (`256` lines = `32 * 8`), 2-line cohort seed broadcasts |
| `PORT_BAR_COL` | `+0x300` | `1` | `128` | Column barrier tree & bit-3 payload-mode R4 scalar extraction |
| `PORT_BAR_ROW` | `+0x400` | `1` | `128` | Row barrier tree & bit-3 payload-mode R4 scalar extraction |

Total FIFO storage is `107,008` bytes per node. Each FIFO exposes `TX_HDR` (`+0x00`, bits `[63:48]` line count, bit `47` marker flag, low bits peer index), `STATUS` (`+0x10`, bit `0` = `TX` empty, bit `1` = `RX` occupied), `TX_DATA` (`+0x40`, 64-byte `st64b` or strictly sequential 8-word scalar writes), `RX_HDR` (`+0x80`), and `RX_DATA` (`+0xC0`). Out-of-order scalar subaccess or writing into an occupied `TX` buffer raises an immediate hardware fault (verified by negative controls in `experiment.py`).

## 5. Assembled Kernel Inventory and Static Verification

All 7 assembly units assemble cleanly under Apple `clang` (`-target aarch64-unknown-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -Werror -c`) with zero warnings and zero static stack-alignment violations (`83/83` SP-modifying instructions preserve `SP = 0 mod 64`):

| Unit | Instructions | `.text` Bytes | File Bytes | Core Routines |
|---|---:|---:|---:|---|
| `field_fwd_p256.s` | `3,492` | `13,968` | `64,707` | `gfp_mul/sqr/sqr_n/inv/sub/add_canon`, `fe_red/add/sub_ct`, `ychain_batch`, `yprep_frac256`, `yprep_hexad`, `ypipe`, `seed_send/recv`, `zero_zva_2048`, 4 table builders, `batch_y_driver` |
| `fwd_hexad_p256.s` | `699` | `2,796` | `13,780` | `fwd_hexad_pos_p256`, `fwd_hexad_neg_p256` (`299` hot / `324` WC per $Y$, 64B packed `(K_c, c'_2-m01)`, register-resident `P_k`, double-borrow guarded) |
| `bwd_hexad_p256.s` | `2,323` | `9,292` | `46,265` | Sign-unified `bwd_hexad_p256` (`2,168` hot / `2,234` WC per $Y$, 64B packed stack frames, fused `I_{p,0}+k_{02}J_2`, embedded `c1`/`comb` pointers) |
| `relay1_p256.s` | `1,960` | `7,840` | `48,784` | `relay1_block_p256` (`2,836` hot, 37-bit `d1`) and flush stubs |
| `home_a_p256.s` | `1,868` | `7,472` | `43,583` | `home_block_p256` part A (`and` on `8 EiB` `HH_TABLE`, 7-bit `L0_tag`, `#20/#40`) |
| `home_b_p256.s` | `2,100` | `8,400` | `49,990` | `home_block_p256` part B (`2,328` hot total across A+B) + register-reused cold probe/Stage-2 (`hb_cold_cand_wr = 11`, `hb_cold_cand_skip = 3`) |
| `route_p256.s` | `1,874` | `7,496` | `39,951` | `gate_p256` (`6`), `block_tx_512_p256` (`770`), drains, schedulers, barriers, R1-R4 resolvers, `sw8_step`, `sw8_quiesce_axis` |
| **Total** | **`14,316`** | **`57,264`** | **`307,060`** | **`sp64 = 83 checked, 0 violations`** |

## 6. Self-Contained Constant-Time Field Primitives and RCB-2016 Callbacks

All non-hot elliptic curve scalar multiplications (Phase-0 chain initialization, per-segment $Y$-chain seed initialization, Round R2 endpoint reconstruction, and Round R4 $Q = [x]P$ verification) are specified directly from assembled primitives in `field_fwd_p256.s` with zero external dependencies:

### 6.1 Branchless Constant-Time Field Primitives (`field_fwd_p256.s`)

- **`fe_red_ct` (`15` instructions):** Reduces any 256-bit integer $a \in [0, 2^{256})$ to canonical $a \bmod p \in [0, p)$ via trial subtraction of $p$ (`adds #1; sbcs x4; sbcs xzr; sbcs x5`, adding $\varepsilon = 2^{256} - p$ to test $a \ge p$ in `NZCV.C`) followed by four `csel ..., cs` selections.
- **`fe_add_ct` (`23` instructions):** Computes canonical $(a + b) \bmod p$ for $a, b \in [0, p)$ by computing $s = a + b$ saving the top carry via `cset x5, cs`, performing a 5-limb trial subtraction of $p$ (`adds #1; sbcs x4; sbcs xzr; sbcs x4; sbcs x5, x5, xzr`), and selecting four `csel ..., cs`.
- **`fe_sub_ct` and `gfp_sub_mod_p` (`18` instructions):** Computes canonical $(a - b) \bmod p$ for $a, b \in [0, p)$ in 100% branchless constant time with zero `csel`s by computing $d = a - b$ (`subs/sbcs/sbcs/sbcs`), materializing the borrow mask $m \in \{0, -1\}$ via `sbc x4, xzr, xzr`, deriving the masked Solinas modulus limbs $(m_0, m_1, m_2, m_3) = (m, m \gg 32, 0, m \mathbin{\&} \text{0xFFFFFFFF00000001})$ in two instructions (`lsr x10, x4, #32; and x5, x4, #0xFFFFFFFF00000001`), and adding $d + (m \mathbin{\&} p)$ (`adds/adcs/adcs/adc`). Verified live on `(p-1, 0)` and 219 corner/random pairs in `experiment.py`.
- **`gfp_mul_p256` (`107` instructions) and `gfp_sqr_p256` (`85` instructions):** Strictly canonical $[0, p)$ zero-frame Montgomery multiplication and squaring (62-instruction 4x4 schoolbook multiply or 42-instruction symmetric square, 26-instruction parallel P-256 Montgomery reduction, plus branchless canonicalization).
- **`gfp_inv_p256` (`22,028` instructions WC):** Canonical Fermat inversion $a^{p-2} \bmod p$ via an explicit addition chain of `255` squarings and `13` multiplications using an inlined register-resident `gfp_sqr_n_p256` loop that keeps all four 64-bit limbs and Solinas constants in registers across repeated squarings (eliminating per-squaring `bl`/`ldp`/`stp` overhead), mapping $0 \mapsto 0$.
- **`yprep_frac256_p256` (`309` instructions WC):** Computes $\lfloor 2^{256} a / p \rfloor$ for $a < p$ via a 2x-unrolled 4-pair ping-pong Solinas shift-add loop followed by an exact 7-instruction branchless step-9 reduction exploiting $t_8 \in \{0, 1\}$ and $t_9 = 0$ deterministically for all $a < p$.

### 6.2 Complete Projective Formulas (Renes-Costello-Batina 2016, $a = -3$)

Every scalar multiplication uses complete projective coordinates $(X : Y : Z)$ on $E/\mathbb{F}_p: y^2 = x^3 - 3x + b$ via Renes-Costello-Batina (2016) Algorithms 4 and 6, which handle $O$, $P + (-P)$, and $P + P$ uniformly without branching:

- **Complete Addition (`rcb_add`, Algorithm 4):** `12` general multiplications + `2` multiplications by $b$ (`14` calls to `gfp_mul_p256`), `20` modular additions (`fe_add_ct`, `23` insns) + `15` modular subtractions (`fe_sub_ct`, `18` insns), and `<= 160` load/store/call instructions:
  $$\mathrm{rcb\_add\_wc} = 14 \cdot 107 + 20 \cdot 23 + 15 \cdot 18 + 160 = 2{,}388\text{ instructions}.$$
- **Complete Doubling (`rcb_dbl`, Algorithm 6):** `3` squarings (`gfp_sqr_p256`), `10` multiplications (`gfp_mul_p256`), `18` modular additions (`fe_add_ct`, `23` insns) + `10` modular subtractions (`fe_sub_ct`, `18` insns), and `<= 167` load/store/call instructions:
  $$\mathrm{rcb\_dbl\_wc} = 3 \cdot 85 + 10 \cdot 107 + 18 \cdot 23 + 10 \cdot 18 + 167 = 2{,}086\text{ instructions}.$$
- **Segment Initialization (`seg_init_wc = 57,400,667`):** Computes $Y_0 = b_c P + c_c Q$ and $S = s_c P$ via 256-bit complete double-and-add ($3 \cdot 256 \cdot (\mathrm{rcb\_dbl\_wc} + \mathrm{rcb\_add\_wc}) + \mathrm{rcb\_add\_wc}$), expands $k = 16$ doublings of $S$ and $B_Y = 65{,}536$ strided lanes via `ychain_batch_p256`, and converts to affine Montgomery coordinates via one `gfp_inv_p256`.
- **Candidate Resolution (`cand_res_wc = 9,414,560`):** Each candidate executes two Round R2 endpoint reconstructions (`res_1endpt_wc = 3,506,403`, exact 24-bit $u$ requiring `RES_BLK_STEPS = 1` single step across all `M_X = 6` points via shared batch inversion, returning a 2-line R3 reply whose Line 0 carries routing/slot metadata and Line 1 carries the exact 64-byte `(a, b)` coefficient pair stored into `CAND_BUF[cand_idx * 128 + ep_bit * 64]` by `res_rx_row_p256`) plus Round R1/R3 network exchange (`res_net_per_cand_wc = 1,066`) and Round R4 both-sign ($\varepsilon \in \{+1, -1\}$) trial scalar extraction with two independent complete-formula `[x]P = Q` verifications (`res_final_verify_wc = 2,401,754`).
