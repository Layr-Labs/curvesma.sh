# Passive-Wire Fabric, Disjoint 64-Bit Memory Maps, and Encoding Audit (`p256-pw-v53`)

## 1. Processor Roles and Cluster Geometry

The cluster consists of four disjoint scalar ARMv9.6-A (`+ls64+lse+rng+cmpbr`) processor roles plus one root controller:
- **Generators `G`:** $N = 2^{58}$ processors arranged into $N_{\text{clust}} = 2^{53}$ clusters of $M_G = 32$ members, mapped via $\mathbb{F}_{32}$ (`0x25`) into $N_{\text{pools}} = M_G \cdot R_{\text{pool}} = 32 \cdot 16 = 512$ pools ($K_{\text{gen}} = 2^{49}$ generators per pool).
- **Home Buckets `H`:** $N_H = F_1 F_2 = 2^{44} \cdot 2^{44} = 2^{88}$ processors addressed by $(D_1, D_2) = (L_2[63:20], L_1[63:20])$.
- **Sub-Bank Archives `B`:** $N_B = N \cdot N_{\text{sub}} = 2^{58} \cdot 2^{10} = 2^{68}$ processors ($K_S = 54$ top-bit sub-slicing on $x_Y[255:202]$).
- **Table Banks `T`:** $N_T < 2^{84.4} \ll 2^{88}$ read-only processors hosting exact, non-overlapping domains (`certificate.py:T_SPEC`, zero domain undercounting):
  - **Global 6-table zero-fold `SQ_TBL`** (input $x_{\text{full}} = a + 2^{115} m + 2^{141} b_u + 2^{256} \text{sgn}$ with $a \in [0, 2^{115})$, $m \in [0, 2^{26})$, $b_u \in [0, 2^{115})$ unsigned, $\text{sgn} \in \{-9, \dots, +9\}$ = 19 exact signed carry copies):
    - `SQ_0(a, sgn)`: $19 \cdot 2^{115}$ rows $\times 64\text{ B}$ = $19 \cdot 2^{65}$ 64-PiB banks ($2^{50}$ rows/bank).
    - `SQ_1(b_u, sgn)`: $19 \cdot 2^{115}$ rows $\times 64\text{ B}$ = $19 \cdot 2^{65}$ 64-PiB banks ($2^{50}$ rows/bank).
    - `SQ_2(w_1[51], w_5[51], s_{\text{lo}})`: $1 \cdot 2^{117}$ rows $\times 64\text{ B}$ = $2^{67}$ 64-PiB banks (zero-XOR passive-wire 117-bit index independent of $\text{sgn}$).
    - `SQ_M0(m, a[89:0])`: $2^{116}$ rows $\times 16\text{ B}$ (words 0..1) = $2^{64}$ 64-PiB banks ($2^{52}$ rows/bank, inner index $a[51:0]$, exact entry $m \cdot a_0 < 2^{116} < 2^{128}$, zero step jumps).
    - `SQ_M1(m, b_u[87:0])`: $2^{114}$ rows $\times 16\text{ B}$ (words 2..3, strictly disjoint from `SQ_M0`!) = $2^{62}$ 64-PiB banks ($2^{52}$ rows/bank, inner index $b_u[51:0]$, exact entry $(m \cdot b_0) \ll 13 < 2^{127} < 2^{128}$, zero step jumps).
    - `SQ_M2(m, a[114:90], b_u[114:88], sgn)`: $19 \cdot 2^{78}$ rows $\times 64\text{ B}$ = $19 \cdot 2^{53}$ 2-GiB banks ($2^{25}$ rows/bank = $a_1 = a[114:90]$, bank selector = $(\text{sgn}, m[25:0], b_1[26:0])$, zero step jumps!).
  - **Per-pool 5-bank asymmetric zero-fold $Z/Z^2$ (`N_POOLS = 512`, `MX = 96`):**
    - `Z_0`: $17$ signed-carry copies ($c_z \in \{-9, \dots, +7\}$) $\times M_X \times 512 \times 2^{64} = 17 \cdot 96 \cdot 2^{73}$ 32-TiB banks ($2^{39}$ rows/bank $\times 64\text{ B}$, inner index $z[38:0]$).
    - `Z_1`: $1 \times M_X \times 512 \times 2^{64} = 96 \cdot 2^{73}$ 32-TiB banks ($2^{39}$ rows/bank $\times 64\text{ B}$, inner index $z[141:103]$).
    - `Z2_0`, `Z2_1`: $2 \times M_X \times 512 \times 2^{64} = 192 \cdot 2^{73}$ 16-TiB banks ($2^{38}$ rows/bank $\times 64\text{ B}$, inner indices $z^2_{\text{raw}}[37:0]$ and $z^2_{\text{raw}}[139:102]$).
    - `ZZ2_W2`: $5$ carry copies ($x_7 \in \{0, \dots, 4\}$) $\times M_X \times 512 \times 2^{64} = 5 \cdot 96 \cdot 2^{73}$ 16-TiB banks ($2^{38}$ rows/bank $\times 64\text{ B}$). **Explicit low-52b bank layout:** the 102-bit input $(z_{\text{hi}} = z[255:206]\text{ [50b]},\; z^2_{\text{hi}} = z^2_{\text{raw}}[255:204]\text{ [52b]})$ places $z^2_{\text{hi}}[37:0]$ as the 38-bit inner row index inside each 16-TiB bank and $(x_7, z_{\text{hi}}[49:0], z^2_{\text{hi}}[51:38])$ as the bank selector, so `tbld_p256_z2_u_torus` sweeps all $2^{38}$ rows of every `ZZ2_W2` bank with a single constant stride $(c_u \cdot 2^{204}, c_2 \cdot 2^{204})$ and zero mid-bank jumps.
  - **Per-pool 12-bank `K6`:** `K6_32` (7 banks $\times$ 102b, 2,048-B rows, 64 PiB/bank) and `K6_8` (5 banks = 103, 103, 102, 102, 102b, 512-B rows, 64 PiB/bank), totaling $N_{T,64P} \le 2^{73}$ banks.

Total peak memory certified by `certificate.py` (`c40_maps`):
$$\text{PEAK\_BYTES} = 1925825504151191806695990730007793967046752\text{ B} \le 2^{140.466457}\text{ B} < 2^{142}\text{ B}.$$

---

## 2. Disjoint 64-Bit Local Memory Maps & Service Apertures

Every role's local RAM regions and remote MMIO apertures are verified pairwise disjoint and strictly contained in $[0, 2^{64})$ by `certificate.py` (`c_service_backing`, `c_builder_stack_disjoint`, `c_program_placement`, `c_qacc_bounds`, `c_service_decode`, `c40_maps`).

### 2.1 Generator `G` Local Regions & Remote Apertures
| Region / Aperture | Base | End | Purpose |
|---|---|---|---|
| `POOLREG` (alias) | `20 TiB` | `20 TiB + 4 KiB` | Pool registration |
| `G34_CTRL_MMIO` | `34 TiB` | `38 TiB` | Code (`+1 MiB`, 5 MiB), `chain_blocks` (`+0x2000000`), `YSP` (`+0x4000000`), `leaf_stack` (`+0x6FFF000`), `G34_SCRATCH_K6` (`+0x7010000` $\pm 16\text{ KiB}$), `YS` (`+0x7100000`), `y_complete_flag` (`+0x7120000`), `G_YDROP` (`+0x7210000`), `member_offer` (`+0x7300000`), `command_source` (`+0x7600000`), `generic` (`+0x7800000`), `sub_fwd_const` (`+0x8000000`, 2 MiB), `sub_meta` (`+0x8200000`, 16 KiB) |
| `YVIEW` (alias) | `38 TiB` | `38 TiB + 128 GiB` | Direct remote aperture into `B_DATA[slot]` (4,096-B frames) |
| `EB` (`Q_ACC`, `ST64B`-backed) | `42 TiB` | `46 TiB` | $1024 \times 4\text{ GiB}$ sub-slice stacks (`Q_ACC_REC = 1,024 B`, `CH = 2^{20}` $\implies 1\text{ GiB} < 2\text{ GiB}$ half) |
| `CN` | `84 TiB` | `84 TiB + 64 * Q1GD` | Per-group coin archive ($\approx 2,519\text{ TiB} < 4,096\text{ TiB}$) |
| `CNM` | `4,096 TiB` | `4,096 TiB + 96 * NBATCH_MINE` | Phase-0 mining coin archive |
| `REQ_CURSOR_MONITOR` | `8 EiB - 2 KiB` | `8 EiB` | Direct `H -> G` request cursor and ERG-isolated monitor |
| `REQ_64B` | `8 EiB` | `8 EiB + 64 * REQ_CAP + 64` | Direct `H -> G` 64-B request log (`REQ_CAP = 256 * 933 * 2^{39}`) |
| `G_BATCH_META` | `15 EiB + 320 PiB` | `+ G_BATCH_META_BYTES` | Batch scalars and seeds |
| `K6_AP_A` / `K6_AP_C` / `T_FWD` | `0x01..08`, `0x0D..10`, `0xF8..FA << 56` | 64 PiB/bank | 12-bank `K6_32`/`K6_8` read-only apertures |
| `Z_TRIG` / `Z_ACT` | `0x0900...0000` / `+0x6000` | `+24 KiB` / `+1,280 B` | Passive-wire 5-bank zero-fold $Z/Z^2$ trigger & active readout |
| `H_LATCH` / `T_LATCH` / `B_LATCH` / `B_META_AP` | `0x0C00...0000` / `+0x9C0` / `+0xA40` / `+0xA80` | 48 / 128 / 16 / 16 B | Blocking in-order window-base route latches & atomic `LDADD #1` allocator |
| `H_HH_APERTURE` | `0x7100_0000_0000_0000` | `0x7102_0000_0000_0000` | Half-zeroed 512-TiB/H `HH_INLINE` (`CASP` + `str q_60`) |
| `H_OVF_CUR_APERTURE` | `0x7200_0000_0000_0000` | `+4 KiB` | Atomic `LDADD #32` cursor into `R2_OVERFLOW` |
| `SQ_T0` / `SQ_T1` / `SQ_T2` | `0x74`, `0x76`, `0x78 << 56` | 256 / 64 / 64 B | Global 6-table non-overlapping `SQ_TBL` passive-wire apertures |
| `H_OVF_BUF_APERTURE` | `0xFFF8_0000_0000_0000` | `2^{64}` | 2,048-TiB/H `R2_OVERFLOW` (32-B records `[t0, t1, q_60, s]`, `CAP_H = 2^{46}-1`) |

### 2.2 Home `H`, Archive `B`, and Table `T` Maps
- **`H`:** `H_CTRL_CODE` (`0x10000`, 16 MiB), `H_HCC_CAND` (`0x4000...`, `CAND_CAP = 2^{36}`), `HH_OVF` (`0x7000...`, 16 TiB, half-zeroed), `HH_INLINE` (`0x7100...`, 512 TiB, half-zeroed), `H_OVF_CUR` (`0x7200...`, 4 KiB), `H_GENERIC` (`2^{55} - 32 MiB`, 2 MiB), `H_SP_HDR` (`2^{55} - 1 MiB`, 1 MiB), `NX_OVF` (`0xFFF4...`, 1,024 TiB), `R2_OVERFLOW` (`0xFFF8...`, 2,048 TiB).
- **`B`:** `B_DATA` (`[0, 2^{63})`), `B_META` (`[2^{63}, 2^{63} + 2^{31})`), `B_INBOX` (`2^{63} + 2^{32}`), `B_CTRL` (`2^{63} + 2^{33}`), `B_CODE_GENERIC` (`2^{63} + 2^{34}`).
- **`T`:** `T_CTRL_CODE` (`0x10000`, 16 MiB), `T_GENERIC` (`192 TiB + 20 MiB`, 2 MiB), plus its disjoint family bank (`32 TiB` for `Z_0/1`, `16 TiB` for `Z2_0/1/ZZ2_W2`, `64 PiB` for `K6`/`SQ_0..2`/`SQ_M0`/`SQ_M1`, `2 GiB` for `SQ_M2`).

---

## 3. Passive-Wire Trigger Semantics & ERG Isolation

1. **`SQ_T0/T1/T2` trigger (`31` insns, strictly bit-sliced, zero runtime XOR):** `ST64B` to `SQ_T0` latches 7 raw 64-bit words `w[0..6]`: `(x_0, x_1, x_2, x_3)` = 256-bit unsigned $x_u$, `w[4..5]` = raw 116-bit unmasked sum `(x_0, x_1) + (b_u[63:0], b_u[114:64])`, and `w[6][4:0]` = 5-bit two's-complement carry $\text{sgn} \in \{-9, \dots, +9\}$. Pure bit-wiring decodes:
   - $a = (w_1[50:0], w_0[63:0])$ (115b), $m = (w_2[12:0], w_1[63:51])$ (26b), $b_u = (w_3[63:0], w_2[63:13])$ (115b);
   - $a_0 = a[89:0]$ (90b), $a_1 = a[114:90]$ (25b), $b_0 = b_u[87:0]$ (88b), $b_1 = b_u[114:88]$ (27b);
   - `SQ_2` 117-bit bank/row index $= (w_1[51], w_5[51], w_5[50:0], w_4[63:0])$ (since $w_5[51] = (a + b_u)[115] \oplus w_1[51]$, the bank mapping absorbs $w_1[51] \oplus w_5[51]$ at build time with zero runtime XOR);
   - Mapped readouts: `SQ_M2(m, a_1, b_1, sgn)` at `[SQ_T0+0..63]` (word 0 = `SQ_T0+192`, words 1..4 = 256-bit residue, words 5..6 = `SQ_T1, SQ_T2`), non-overlapping 16-B `SQ_M0(m, a_0)` at `[SQ_T0+64..79]` (words 0..1) and `SQ_M1(m, b_0)` at `[SQ_T0+80..95]` (words 2..3), `SQ_0(a, sgn)` at `[SQ_T0+192..255]` (word 6 = `SQ_T1`), `SQ_1(b_u, sgn)` at `[SQ_T1+0..63]`, and `SQ_2` at `[SQ_T2+0..63]`.
2. **`Z_TRIG(j)` / `Z_ACT` trigger (zero-fold `P256_INC_BODY`):** `ST64B` to `Z_TRIG(j)` latches $(z[255:0], z^2_{\text{raw}}[255:0])$ first, followed immediately by `stp x28, x7, [Z_TRIG(j), #64]` latching the 5-bit signed carry $c_z = x_{28}[4:0] \in \{-9, \dots, +7\}$ and 3-bit carry $x_7[2:0] \in \{0, \dots, 4\}$ (completing the trigger before any readout). Pure bit-wiring maps `Z_0(z[102:0], c_z)` at `[Z_TRIG(j)]`, `Z_1(z[205:103])` at `[Z_ACT+256]`, `Z2_0(z^2_{\text{raw}}[101:0])` at `[Z_ACT+512]`, `Z2_1(z^2_{\text{raw}}[203:102])` at `[Z_ACT+768]`, and `ZZ2_W2(z[255:206], z^2_{\text{raw}}[255:204], x_7)` at `[Z_ACT+1024]`.
3. **18-ERG `generic.s` control plane:** Within the 64-KiB `generic_control` block, PE $p \in \{0..15\}$ owns dedicated 2-KiB ERG $p$ (`+2048*p`, ACK at `+16`); `INBOX_LOCK` sits in ERG 16 (`+32768`, acquired via `SWP` + `LDAXR`/`WFE`); `READY` sits in ERG 17 (`+34816`).
4. **4-page 16-KiB `ystage.s` control blocks:** `ACK` (`+16`, ERG 0), `READY` (`+2048`, ERG 1), `CMD_READY` (`+4120`, ERG 2), `DRIVER_FLAG` (`+6144`, ERG 3), staging payload (`+8192..12287`), and Device-nGnRnE doorbells (`+12288..12304`).

---

## 4. Apple `clang 21.0.0 -Werror` & `SP = 0 mod 64` Encoding Audit

All 5 assembly units and all 64 `(role, pe)` materializations of `generic.s` assemble cleanly with Apple `clang 21.0.0 -target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror` and are hash-locked in `encoding-audit.json`:

| Assembly Unit | Instructions | Bytes | `SP = 0 mod 64` Violations |
|---|---:|---:|---:|
| `pointer_init.s` | 109 | 436 | 0 |
| `p256_fe.s` | 1,847 | 7,388 | 0 |
| `ystage.s` + `ytransport.s` | 1,101 | 4,404 | 0 |
| `leaf.s` | 31,902 | 127,608 | 0 |
| `generic.s` + `route.s` | 123,949 | 495,796 | 0 |
| **Total assembled** | **158,908** | **635,632** | **0 (63 ops checked)** |
| Analytic allowance | 65,536 | 262,144 | - |
| **Total program vs 5 MiB budget** | **224,444** | **897,776 / 5,242,880 (17.1%)** | - |
