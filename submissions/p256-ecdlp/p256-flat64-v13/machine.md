# Machine Model, Memory Layouts, and Scalar Kernels (`p256-flat64-v11`)

## 1. Role-Separated Flat 64-Bit Cluster (`grid73_sep`)

The cluster `grid73_sep` consists of $N_{\mathrm{tot}} = N_H + N_G$ standard scalar ARMv8.7-A (`+ls64+lse+rng`) nodes partitioned into two roles sharing a common column dimension $H_{\mathrm{cols}} = G_{\mathrm{cols}} = 2^{35}$:

- **Home/Relay Grid ($H$-nodes):** $H_{\mathrm{rows}} \times H_{\mathrm{cols}} = 2^{38} \times 2^{35} = 2^{73}$ nodes indexed by $(d_0, d_1) \in [0, 2^{38}) \times [0, 2^{35})$. Each $H$-node holds the local `HH_TABLE` shard for its $(d_0, d_1)$ partition, runs `relay1_block_p256` on column arrivals, runs `home_block_p256` on row arrivals, and executes Phase-0 Octad collection and Round R4 verification.
- **Generator Grid ($G$-nodes):** $G_{\mathrm{rows}} \times G_{\mathrm{cols}} = 2^{28} \times 2^{35} = 2^{63}$ nodes indexed by $(r_g, c_{\mathrm{src}}) \in [0, 2^{28}) \times [0, 2^{35})$. Each row of $G$-nodes is partitioned into $N_{\mathrm{coh}} = N_G / K_{\mathrm{coh}} = 2^{50}$ cohorts of $K_{\mathrm{coh}} = 8{,}192$ nodes sharing a common $Y$-chain stream explicitly delivered via `ypipe_tx_pkt32_p256` and `y_pipe_step_p256` over `PORT_YPIPE`. Each $G$-node holds one Equal-Sum Octad ($r = 4$ pairs, $M_X = 8$ points, $16$ leaves per $Y$) and its strictly private packed 5-window local lookup tables (zero 6-window tables).

Every node executes standard scalar ARMv8.7-A instructions over a strictly private flat 64-bit address space $[0, 2^{64})$ bytes. The architecture includes **zero** shared remote lookup tables, **zero** `>64-bit` addressing, **zero** custom memory bridges, **zero** MMIO lookup/CAS accelerators, **zero** passive-wire triggers, and **zero** remote memory atomics. All cross-node transfers use bounded 1-packet hardware FIFOs accessed via memory-mapped registers (`PORT_MMIO`), and every instruction executed on senders, relays, receivers, and (in the switched-fabric sensitivity) radix-8 switch cores is billed explicitly.

## 2. Architectural Premises and Exact Sensitivities

Each node uses the following ARMv8.7-A capabilities, with every non-baseline premise quantified by an exact pure-`Fraction` sensitivity in `ledger.py`:

1. **ISA Extensions (`+ls64+lse+rng`):** 64-byte single-copy loads/stores (`ld64b`/`st64b`, with strict zero `x18`/`w18`, zero `ld64b`/`st64b` windows crossing `x18`, all windows in `{x0, x4, x8, x20}` with `field_fwd`, `fwd_octad`, and `bwd_octad` strictly in `{x0, x8, x20}`, zero ARMv8.7-A C6.2.155 destination/base register overlaps across all 8 assembly units), atomic fetch-add (`ldadd`), and an idealized always-available uniform 64-bit random-word instruction (`mrs Xd, rndr`). Replacing every `ld64b`/`st64b` with four 16-byte `ldp`/`stp` pairs (`+3` instructions per `ld64b`/`st64b`) raises the certified bound from `124.243111745609025` to `124.553764038547709` (`+102.63` instructions per $X$-incidence).
2. **Full Contiguous Block Zeroing (`DC ZVA`):** Architectural `DCZID_EL0.BS = 9` (2,048-byte `dc zva` stride) zeros the entire contiguous `8.000 EiB` `HH_TABLE` on each $H$-node in `zero_zva_2048` (`514` instructions per 512 KiB; zero interleaved sub-line or quarter-table zeroing). Reducing `DC ZVA` to `BS = 6` (256-byte stride) raises the certified bound to `124.256413551408781` (`+3.96` instructions per $X$-incidence).
3. **Event Wait (`WFE`):** `wfe` suspends a core until a local FIFO port experiences a `TX` full-to-empty or `RX` empty-to-occupied state transition. No external barrier-wakeup hardware exists; `a64_sim.py` enforces `wfe_count <= tx_transitions + rx_transitions` on every core.
4. **Axis-Switched Hardware FIFOs (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR_COL`, `PORT_BAR_ROW`):** Five physically separate channels hold at most one full packet in `TX` and one in `RX` (`107,008` bytes total per node, detailed in Section 4). `PORT_YPIPE` is a static nearest-neighbor point-to-point ring/daisy-chain link within each cohort (`K_coh = 8,192`), while only `PORT_COL`, `PORT_ROW`, `PORT_BAR_COL`, and `PORT_BAR_ROW` traverse axis switches. In the baseline model, committed packets on the four axis-switched channels are delivered along their axis by the interconnect fabric. To audit the full scalar routing cost without hardware switching, `route_p256.s` assembles a complete 8-traffic-class radix-8 13-stage scalar-switched butterfly (`sw8_step_p256` and `sw8_quiesce_axis_p256`, $\max(\lceil 38 / 3 \rceil, \lceil 35 / 3 \rceil) = 13$ stages per axis) with physically separate data and barrier switches and switch-inclusive bit-47 in-band marker-wave quiescence. Billing every switch instruction raises the certified bound to `124.564919411715773` (`+106.74` instructions per $X$-incidence).

## 3. Strictly Disjoint Private Flat 64-Bit Memory Maps

`ledger.py::fixed_layouts()` verifies that every region on both node types is 64-byte aligned, strictly non-overlapping, and strictly below $2^{64}$ bytes.

### 3.1 Dedicated $G$-Node Memory Map (`15.758 EiB` = `2^{63.978000} B < 2^{64} B`)

Every $G$-node allocates exactly 19 private 5-window `(52, 51, 51, 51, 51)` 64-byte-row tables (`15.250 EiB` total, zero 6-window tables):

- 1 single mod-$p$ 5-window table (`u'(t)`: `0.750 EiB` at `0x0000_...`),
- 2 dual mod-$p$ 5-window tables (`(L_0, L_1)` at `0x1000_...` and `(L_2, L_3)` at `0x2000_...`: `0.750 EiB` each, both pre-sliced by `yprep_octad_p256` into free slots `[56..95]`, `[96..127]`, and `[216..223]` of each 512-byte `Y_CTX`),
- 5 single 192-bit torus 5-window tables (`c1_3..c1_7`: `3.750 EiB`, built by `tbld_c1_p256`),
- 3 half-row interleaved torus + mod-$p$ 5-window tables (`c1_0+Q_23`, `c1_1+I_01`, `c1_2+I_23`: `2.250 EiB`, built by `tbld_c1_modp_p256`, packing the 256-bit mod-$p$ linear terms into the previously unused `[32..63]` half-rows of `c1_0..c1_2` and eliminating all 6-window tables),
- 8 carry-guarded 5-window tables (`c2_0, c2_4` torus-only + `comb_1,2,3,5,6,7` mod-$p$ + torus, each carrying an extra 51-bit Window-4 slab for `MontSqr` carry $c = 1$: `7.000 EiB`; Word 7 (`[56..63]`) of `c2_0, comb_2, comb_3, c2_4, comb_6, comb_7` Win-4 slabs carries `&G_CTX.c1_{next}_ptrs` via `tbld_comb_p256` arg `x7`).

All 16 per-point Window-0 slabs ($2^{58}$ B each) sit $2^{58}$-aligned in `[0x3000_..., 0x7000_...)`, all 64 per-point Window-1..4 slabs ($2^{57}$ B each) sit $2^{57}$-aligned in `[0x7000_..., 0xF000_...)`, and the 8 carry-1 Window-4 slabs fill the 8 aligned `0.125 EiB` gaps (`0x0C00`, `0x0E00`, `0x1C00`, `0x1E00`, `0x2C00`, `0x2E00`, `0xF000`, `0xF200`), guaranteeing single-instruction `bfi` / `bic` indexing on every window with zero overlaps.

| Region | Start Address | Size (Bytes) | Role |
|---|---|---|---|
| `G_U_5W` | `0x0000_0000_0000_0000` | `6 * 2^57` (`0.750 EiB`) | 5-window `u'(t)` mod-$p$ table (`-lam_p * s * t + m_01`) |
| `G_CB_C01` | `0x0C00_0000_0000_0000` | `2 * 2^57` (`0.250 EiB`) | Carry-1 Win-4 slabs for `c2_0, comb_1` |
| `G_L01_5W` | `0x1000_0000_0000_0000` | `6 * 2^57` (`0.750 EiB`) | Dual 5-window `(L_0, L_1)` table (`u'_ptr | 0x1000_...`) |
| `G_CB_C23` | `0x1C00_0000_0000_0000` | `2 * 2^57` (`0.250 EiB`) | Carry-1 Win-4 slabs for `comb_2, comb_3` |
| `G_L23_5W` | `0x2000_0000_0000_0000` | `6 * 2^57` (`0.750 EiB`) | Dual 5-window `(L_2, L_3)` table (`u'_ptr | 0x2000_...`) |
| `G_CB_C45` | `0x2C00_0000_0000_0000` | `2 * 2^57` (`0.250 EiB`) | Carry-1 Win-4 slabs for `c2_4, comb_5` |
| `G_W0_16X` | `0x3000_0000_0000_0000` | `16 * 2^58` (`4.000 EiB`) | 16 Win-0 slabs (`c1_0..7`, `c2/comb_0..7`, `0 mod 2^58`) |
| `G_W14_64X` | `0x7000_0000_0000_0000` | `64 * 2^57` (`8.000 EiB`) | 64 Win-1..4 slabs (`c1_0..7`, `c2/comb_0..7`, `0 mod 2^57`) |
| `G_CB_C67` | `0xF000_0000_0000_0000` | `2 * 2^57` (`0.250 EiB`) | Carry-1 Win-4 slabs for `comb_6, comb_7` |
| `REQ_BUF` | `0xF400_0000_0000_0000` | `2^52 * 128` (`0.500 EiB`) | Round R1 resolution request buffer (`REQ_CAP_NODE = 2^52`) |
| `SCRATCH_CODE` | `0xFFC0_0000_0000_0000` | `2^34` (`16 GiB`) | Code (`63,468 B`), stack, `yprep` (`8 GiB`), `pbuf` (`3 GiB`), `fold2d` (`2,560 B`), `meta` (`~5 GiB` headroom) |
| `PORT_MMIO` | `0xFFC9_1000_0000_0000` | `4,096` | 5-channel FIFO control and status registers |
| `HW_FIFOS` | `0xFFC9_1000_0000_1000` | `107,008` | 5-channel 1-packet hardware FIFO storage |
| `HOP1_PTRS` | `0xFFD0_0000_0000_0000` | `2^38 * 8` (`2.000 TiB`) | Inverted-`d0` (`bic`) Hop-1 tail pointers |
| `SEED_ARCHIVE` | `0xFFD8_0000_0000_0000` | `458.880e9 * 128` (`53.42 TiB`) | Per-segment `(b, c, s)` seeds for Round R2 replay |
| `HOP1_STAGE` | `0xFFE0_0000_0000_0000` | `2^38 * 32,768` (`8.000 PiB`, $2^{53}$-aligned) | Double-buffered 512-rec Hop-1 output queues |

Total $G$-node RAM is `18,167,580,375,095,816,704` bytes ($\le 2^{63.978000}\text{ B} < 2^{64}\text{ B}$).

### 3.2 Dedicated $H$-Node Memory Map (`8.024 EiB` = `2^{63.004397} B < 2^{64} B`)

Every $H$-node places its power-of-2 `HH_TABLE` ($2^{57}$ two-slot 64-byte buckets plus `PROBE_CAP = 47` tail-guard buckets) at virtual address `0x0`, allowing single-instruction bucket masking `and x29, x4, #0x7fffffffffffffc0` with zero multiplication or wraparound logic and zero unmapped `0xFFFF_...` overflow regions.

| Region | Start Address | Size (Bytes) | Role |
|---|---|---|---|
| `HH_TABLE` | `0x0000_0000_0000_0000` | `(2^57 + 47) * 64` (`8.000 EiB`) | Power-of-2 2-slot bucket table + 47 tail guards |
| `CAND_BUF` | `0x9000_0000_0000_0000` | `2^46 * 128` (`8.000 PiB`) | Monotonic candidate buffer (`CAND_CAP = 2^46`) |
| `HOP2_STAGE` | `0xA000_0000_0000_0000` | `2^35 * 32,768` (`1.000 PiB`) | Double-buffered 512-rec Hop-2 output queues |
| `PHASE0_BUF` | `0xB000_0000_0000_0000` | `2^48 * 64` (`16.000 PiB`) | Phase-0 Stage-A/B receive buffer (`P0_RECV_CAP = 2^48`) |
| `HOP2_PTRS` | `0xC000_0000_0000_0000` | `2^35 * 8` (`256.0 GiB`) | Inverted-`d1` (`bic`, 35-bit) Hop-2 tail pointers |
| `SCRATCH_CODE` | `0xFFC0_0000_0000_0000` | `2^28` (`256 MiB`) | Code (`63,468 B`), stack, and scratch buffers |
| `PORT_MMIO` | `0xFFC9_1000_0000_0000` | `4,096` | 5-channel FIFO control and status registers |
| `HW_FIFOS` | `0xFFC9_1000_0000_1000` | `107,008` | 5-channel 1-packet hardware FIFO storage |

Total $H$-node RAM is `9,251,519,809,672,297,920` bytes ($\le 2^{63.004397}\text{ B} < 2^{64}\text{ B}$). Cluster-wide peak RAM is $N_H \cdot \mathrm{RAM}_H + N_G \cdot \mathrm{RAM}_G = 87{,}545{,}700{,}495{,}855{,}443{,}426{,}960{,}523{,}484{,}691{,}324{,}469{,}248$ bytes ($\le 2^{136.007161}\text{ B}$).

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

All 8 assembly units assemble cleanly under `clang` (`--target=aarch64-unknown-linux-gnu -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -Wall -Wextra -Werror -c`) with zero warnings, zero SIMD/FP instructions, zero `LD64B` register overlaps, and zero static stack-alignment violations (`85/85` SP-modifying instructions preserve `SP = 0 mod 64`):

| Unit | Instructions | `.text` Bytes | File Bytes | Core Routines |
|---|---:|---:|---:|---|
| `field_fwd_p256.s` | `2,054` | `8,216` | `38,342` | `gfp_mul/sqr/sqr_n/inv/sub/add_canon`, `fe_red/add/sub_ct`, `zero_zva_2048` (full contiguous `DC ZVA`), `ychain_batch`, `yprep_frac256`, `yprep_octad` (pre-slicing `(L_0,L_1)` into `Y_CTX[56..95]` and `(L_2,L_3)` into `Y_CTX[96..127,216]`), `ypipe_tx_pkt32`, `y_pipe_step`, `seed_send/recv` |
| `tbld_p256.s` | `2,203` | `8,812` | `40,921` | `tbld_u_p256`, `tbld_u_dual_p256`, `tbld_c1_p256`, `tbld_comb_p256`, `tbld_c1_modp_p256`, `batch_y_driver_octad_p256` (dispatches `fwd_octad_{pos\|neg}_p256`) |
| `fwd_octad_p256.s` | `863` | `3,452` | `17,287` | `fwd_octad_{pos\|neg}_p256` (`362` hot / `395` WC per $Y$, sign-paired 2-chain `(P_A, P_B)`, prologue `[sp, #0]` hoist of `[c'_1-m_01, c'_3-m_01]`, packed `[u+c_1, u+c_3]`, `d_01^2` in `efold[0..1]+32`, double-borrow guard in `neg`, packed 5w linear `Q_23` in `c1_0[32..63]`) |
| `bwd_octad_p256.s` | `2,945` | `11,780` | `58,067` | `bwd_octad_p256` (`2,755` hot / `2,855` WC per $Y$, sign-unified 2-chain tree unpack, batch `w2/w3` recurrence + `st64b x20, [sp]` tail, 6-leaf Word-7 `c1` chaining into `ld64b x8, [x7]`, packed 5w `I_01/I_23` in `c1_1/c1_2[32..63]`, reg-resident `P_prev`/`I_{p,odd}`, pre-sliced `L01`/`L23` `ldp`, QR-folded `c2_0/c2_4`, bounds-checked `L_bo_flush_common`) |
| `relay1_p256.s` | `1,960` | `7,840` | `48,784` | `relay1_block_p256` (`2,836` hot, 35-bit `d1`) and flush stubs |
| `home_a_p256.s` | `1,868` | `7,472` | `43,583` | `home_block_p256` part A (`and` on `8 EiB` `HH_TABLE`, 9-bit `L0_tag`, `#20/#40`) |
| `home_b_p256.s` | `2,100` | `8,400` | `49,990` | `home_block_p256` part B (`2,328` hot total across A+B) + register-reused cold probe/Stage-2 (`hb_cold_cand_wr = 11`, `hb_cold_cand_skip = 3`) |
| `route_p256.s` | `1,874` | `7,496` | `39,951` | `gate_p256` (`6`), `block_tx_512_p256` (`770`), drains, schedulers, barriers, R1-R4 resolvers, `sw8_step`, `sw8_quiesce_axis` |
| **Total** | **`15,867`** | **`63,468`** | **`336,925`** | **`sp64 = 85 checked, 0 violations`** |

## 6. Self-Contained Constant-Time Field Primitives and RCB-2016 Callbacks

All non-hot elliptic curve scalar multiplications (Phase-0 chain initialization, per-segment $Y$-chain seed initialization, Round R2 endpoint reconstruction, and Round R4 $Q = [x]P$ verification) are specified directly from assembled primitives in `field_fwd_p256.s` with zero external dependencies:

### 6.1 Branchless Constant-Time Field Primitives (`field_fwd_p256.s`)

- **`fe_red_ct` (`15` instructions):** Reduces any 256-bit integer $a \in [0, 2^{256})$ to canonical $a \bmod p \in [0, p)$ via trial subtraction of $p$ (`adds #1; sbcs x4; sbcs xzr; sbcs x5`) followed by four `csel ..., cs` selections.
- **`fe_add_ct` (`23` instructions):** Computes canonical $(a + b) \bmod p$ for $a, b \in [0, p)$ via 5-limb trial subtraction and four `csel ..., cs`.
- **`fe_sub_ct` and `gfp_sub_mod_p` (`18` instructions):** Computes canonical $(a - b) \bmod p$ in 100% branchless constant time via borrow mask $m \in \{0, -1\}$ and masked Solinas modulus addition. Verified live on `(p-1, 0)` and 219 corner/random pairs in `experiment.py`.
- **`gfp_mul_p256` (`107` instructions) and `gfp_sqr_p256` (`85` instructions):** Strictly canonical $[0, p)$ zero-frame Montgomery multiplication and squaring.
- **`gfp_inv_p256` (`22,052` instructions WC):** Canonical Fermat inversion $a^{p-2} \bmod p$ via `255` squarings (inlined register-resident `gfp_sqr_n_p256`) and `13` multiplications, mapping $0 \mapsto 0$.
- **`yprep_frac256_p256` (`309` instructions WC):** Computes $\lfloor 2^{256} a / p \rfloor$ for $a < p$ via a 2x-unrolled 4-pair ping-pong Solinas shift-add loop plus an exact 7-instruction branchless step-9 reduction.

### 6.2 Complete Projective Formulas (Renes-Costello-Batina 2016, $a = -3$)

Every scalar multiplication uses complete projective coordinates $(X : Y : Z)$ on $E/\mathbb{F}_p: y^2 = x^3 - 3x + b$ via Renes-Costello-Batina (2016) Algorithms 4 and 6:

- **Complete Addition (`rcb_add`, Algorithm 4):** `14` calls to `gfp_mul_p256`, `20` `fe_add_ct`, `15` `fe_sub_ct`, and `<= 160` load/store/call instructions (`rcb_add_wc = 2,388`).
- **Complete Doubling (`rcb_dbl`, Algorithm 6):** `3` `gfp_sqr_p256`, `10` `gfp_mul_p256`, `18` `fe_add_ct`, `10` `fe_sub_ct`, and `<= 167` load/store/call instructions (`rcb_dbl_wc = 2,086`).
- **Segment Initialization (`seg_init_wc = 13,711,038,835`):** Computes $Y_0 = b_c P + c_c Q$ and $S = s_c P$, expands $B_Y = 262{,}144$ strided lanes via `ychain_batch_p256`, and converts to affine Montgomery coordinates via one `gfp_inv_p256`.
- **Candidate Resolution (`cand_res_wc = 9,422,588`):** Two Round R2 endpoint reconstructions (`res_1endpt_wc = 3,510,417`, scanning all `M_X = 8` Octad points at exact 24-bit step $u$, `RES_BLK_STEPS = 1`, via shared batch inversion and returning the 2-line 64-byte `(a, b)` R3 reply into `CAND_BUF`) plus Round R1/R3 network exchange (`res_net_per_cand_wc = 1,066`) and Round R4 both-sign trial extraction with two complete-formula `[x]P = Q` verifications (`res_final_verify_wc = 2,401,754`).
