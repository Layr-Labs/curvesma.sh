# Peak-Live Memory Architecture & Level-Wise RAM Schedule (`STORAGE.md`)

Every stage and owner class stays strictly below **`16.000 EiB/owner`** (`2^64 B`) in the flat-RAM model, with Stage-4 Band-1 `< 8.0 EiB` (`2^63 B`), simultaneous machine total `<= 2^94 B`, zero MMU/TTBR remapping, and zero cross-owner `ld64b`/`st64b` (checked in exact integer bytes inside `certify_bounds.py`).

## 1. Stage-1 Epoch Tile, Baked Polar Band-1 & Pigeonhole DirRX
- **Epoch Sieve Architecture (`S_ep = 2^89 B`, `2^27` owners x `4.0000 EiB/owner`):** Local sieve tile (`4.0000 EiB`) + per-owner `256 B/orbit` metadata + `4 MiB` scratchpad; global Stage-1 footprint `2^89.0022 B <= 2^94 B`.
- **Baked Polar Band-1 (`p_lat = 55.5`, `Kr = 128, Ka = 32`):** Peak owner RAM = **`0.9962 EiB < 16.000 EiB`**.
- **Pigeonhole DirRX Handoff:** `_pt3d_row_disp_pigeonhole_bls12` fuses `buf_base + idx` into per-owner 16 KiB pages; `_pigeonhole_drain_sweep_w6` enforces synchronous `dmb ish` handoff before owner-local `_rx_apply_u256_ls64_baked` drain (`0` cross-owner `ld64b`/`st64b`).

## 2. Forced `48`-Bit Admissible `27 * 2^48` 2D-NTT3 RAM Schedule (`B_f = 80.0`, `B_g = 81.0`)
All 3 declared 61-bit NTT3 primes satisfy `27 * 2^48 | (p_i - 1)` and `8 * p_i < 2^64` (`prod = 2^182.5993`). Forcing `w_bits = 48` guarantees **`+7.0143b` minimum CRT headroom** across every level of both `leaf = 9` and `leaf = 11` trees:

| Side / Tree (`P_own = 2^21`, `w_bits = 48`) | CRT Headroom | Dedicated Peak (`EiB`) | Unified w/ `4.00 EiB` Epoch Tile | Status |
|---|---:|---:|---:|---|
| `B_f = 80.0` (`L = 68`, `leaf = 9`) | `+7.0143b` | `1.4442` | `5.4442` | **PASS `< 16.000 EiB`** |
| `B_g = 81.0` (`L = 69`, `leaf = 9`) | `+7.0143b` | `2.9215` | `6.9215` | **PASS `< 16.000 EiB`** |
| `B_g = 81.0` (`L = 69`, `leaf = 11`, true S1 peak) | `+7.0143b` | `3.3902` | **`7.3963`** | **PASS `< 16.000 EiB`** |

## 3. Stage-3 9-Class Owner RAM (`M4 = 2^46`, `U27+U28 W20 H3 = 2.00x`, `nbnd = 16`, `+112 B/row` Header)
- `dense_owner`: **`10.68575 EiB`** (peak `< 16.000 EiB`) | `recon_owner`: `5.88008 EiB` | `merge_owner`: `4.04823 EiB` | `purge_owner`: `3.97244 EiB`
- `proj_owner`: `3.33076 EiB` | `pm_owner_M4`: `1.76365 EiB` | `seq_owner`: `0.83920 EiB` | `mat_owner`: `0.17812 EiB` | `gen_vec_owner`: `0.10490 EiB` (global sum `2^81.5273 B << 2^94 B`).
- Reference `H3 = 2.50x` (`nbnd = 16`) peak: `dense_owner = 13.35719 EiB < 16.000 EiB`.

## 4. Stage-4 `PT-3D DESCBK` Single-Owner Band-1 RAM (`< 8.0 EiB`)
Every Stage-4 `11D+5D` Band-1 tile fits inside one single owner's local memory (`R <= 96`, `max_b1_ram <= 2^62.9550 B < 2^63 B = 8.0 EiB`, `0` cross-owner transfers). Band-2 16D `PT-3D` and 16D Guillevic Bareiss LLL fit in `< 1 GiB`.
