# Peak-Live Memory Architecture & Level-Wise RAM Schedule (`STORAGE.md`)

Every stage and every owner class stays strictly below **`16.000 EiB/owner`** (`2^64 B`) in the flat-RAM model, with zero MMU/TTBR remapping and zero cross-owner `ld64b`/`st64b`.

## 1. Stage-1 Sieve Tile, Band-1 Pure-Radial Build & Spare-Pool Drain Invariant
- **7D Local Sieve Tile (`H_39`, `B = 82`, `exc = 0.14`):** `3.61 EiB/owner` (true chord length `L_b0_avg = 107.78`). Per-owner Band-2 DFS scratchpad (`_e16_dfs16_traverse`, `16 x 128 KiB = 8,192` disjoint 16-byte child slots/depth via `lsl #17`, proving zero cross-depth overwrite for all `H_39` ideals since `max_children <= 6,078 <= 8,192`) adds `2.125 MiB/owner` (`< 2 * 10^-12 EiB`, strictly inside `< 16.000 EiB`).
- **Pure-Radial Band-1 Build RAM (`p_lat = 60.5`, `Kr = 32` for `<= 58.0`, `Kr = 16` for `> 58.0`, `W_B = 1 / 8`):** Peak owner RAM = **`3.05 EiB < 16.000 EiB`**.
- **Band-2 Guarded Sink Emitter, Spare-Pool Drain Invariant & Unconditional Multi-Owner Aggregate RX Rate:** Active owners hold 64 KiB-aligned 32 KiB pages (`tbnz x10, #15` prevents any write past `32 KiB`). Every full 32 KiB page holds `4,096 = 16 * 256` hits (`0` residual scalar tail hits, `(16*322 + 2)/4096 Ir/hit`). Firing each synchronous drain barrier when `flush_log` accumulates `F_bar >= 8 * N_act` full pages (sizing `spare_pool >= 2 * F_bar` -> `1 MiB` per active owner, `< 10^-9` of `3.61 EiB`) executes `dmb ish` + full owner-local RX drain (verified conserved on all `4,096` hits BEFORE `_recycle_flushed_pages` at `5*n + 6` Ir). Because each active owner `o` holds exactly ONE open write cursor `dir_own[o]`, at most `N_act` partial open pages exist at each barrier (`<= 255` scalar tail hits + `4 Ir` call each), canceling `N_act` identically for an unconditional aggregate RX rate `<= 1.27977 <= 1.2850 Ir/hit` billed (zero per-owner uniformity assumption; the single final below-trigger end-of-run drain adds `<= N_act * 255` scalar tail hits once over `> 2^60 * N_act` run hits, `< 2^-40 Ir/hit`, absorbed inside the `0.00523 Ir/hit` margin). All hole owners share one 64 KiB `SINK_PAGE` recycled in-place (`0` spares, `0` flush-log entries).

## 2. Unified Admissible `27 * 2^48` 52-Bit 2D-NTT3 Level-Wise RAM Schedule (`j = 0..70`, `B = 82.0`)
All 3 declared 61-bit NTT3 primes satisfy `27 * 2^48 | (p_i - 1)` and `8 * p_i < 2^64` (`prod = 2^182.5993`). `verify_stage12.py::eval_stage1_cof_and_ram` uses ONE unified admissible selector (`N1, N2 in {2^a, 3*2^a} <= 2^48`, asserting `(p_i - 1) % N1 == 0` and `(p_i - 1) % N2 == 0` at every single level `j = 0..70`) across **PT (`2*n(j-1)`), RT (`n(j)+G`), and ROOT (`2*(max(SP, n(L))+G)`)** operands for BOTH `leaf = 9` (`f-SRT`, root `68719476736 x 824633720832`, `+3.0143b` strict CRT headroom) AND `leaf = 11` (`P_g / P_f`, root `68719476736 x 1099511627776`, `+2.5993b` headroom), charging simultaneous `48 B/elt` (all 3 primes x 2 operands live!) + `24 B/elt` XOR transpose tile (`P_grp = 2` at **`j = 51`** for `2^20` and **`j = 50`** for `2^21`) + parent/child RT buffers + `288 MiB` twiddle/scratch. Note explicitly: **`leaf = 11` at `P_own = 2^20` (`13.7091 EiB`) is a dedicated-only pass** (adding the `3.61 EiB` 7D sieve tile would exceed `16 EiB` at `17.3191 EiB`); unified co-residence with the 7D sieve uses `P_own = 2^21` (`10.4646 EiB < 16.000 EiB`):

| Tree / Owner Pool | Tree (`EiB`) | Cand (`EiB`) | Peak WS at `j = 70` (`ROOT`) (`EiB`) | Dedicated Peak (`EiB`) | Unified w/ 7D Sieve (`EiB`) | Status |
|---|---:|---:|---:|---:|---:|---|
| `leaf = 9` (`f-SRT`), `P_own = 2^20` | `4.4357` | `4.9922` | `2.3906` | **`11.8185`** | `15.4285` | **PASS `< 16.000 EiB`** |
| `leaf = 9` (`f-SRT`), `P_own = 2^21` | `2.2178` | `2.4961` | `1.1953` | **`5.9093`** | **`9.5193`** | **PASS `< 16.000 EiB`** |
| `leaf = 11` (`P_g/P_f`), `P_own = 2^20` | `4.4357` | `6.1016` | `3.1719` | **`13.7091`** | `dedicated-only (w/ sieve 17.3191)` | **PASS (dedicated) `< 16.000 EiB`** |
| `leaf = 11` (`P_g/P_f`), `P_own = 2^21` | `2.2178` | `3.0508` | `1.5859` | **`6.8546`** | **`10.4646`** | **PASS `< 16.000 EiB`** |

## 3. Stage-3 Direct-Fold Block Wiedemann 9-Class Owner RAM (Aligned to `M4 = 2^47` / `2^46`)
Across all 9 owner classes (`dense_owner`, `mat_owner`, `proj_owner`, `seq_owner`, `pm_owner_M4`, `gen_vec_owner`, `purge_owner`, `merge_owner`, `recon_owner`), with PM-basis generator RAM aligned explicitly to the same padded power-of-2 length **`M4`**:
- **Primary `H39_82_82_e14` (`fm = 0`, 6-seed `U27/U28` envelope, `M4 = 2^47`, `m = 16384`, `n = 256`, `nbnd = 16`):** Peak = **`11.9450 EiB/owner`** (`dense_owner`, `pm_owner_M4 = 3.4066 EiB`), strictly `< 16.000 EiB`!
- **Sensitivity `H39_82_82_e18` (`fm = 0`, 7-seed `U27/U28` envelope, `M4 = 2^46`):** Peak = **`10.9741 EiB/owner`** (`dense_owner`, `pm_owner_M4 = 1.6791 EiB`), strictly `< 16.000 EiB`!

## 4. Stage-4 Descent & Boot RAM
Legacy 16D `E_16 cap C_6` Mode-A descent + single-basis pure-LLL 48D boot uses **`max_stor_log2_B = 0.0`** (zero large table storage; all lattice work fits in `< 1 GiB`).
