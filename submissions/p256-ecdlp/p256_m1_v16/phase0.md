# Phase-0 Unconditional Equal-Sum Octad Mining and Deterministic Sidon Filtering (`p256-m1-v16`)

## 1. Objective and Parameters

The main phase assigns each of `N_pools = 4,096` pools of `K_coh = 8,192` G-nodes one Equal-Sum Octad (`O_glob = 33,554,432` octads, `X_glob = 268,435,456` distinct points) satisfying extended Sidon `E_sidon` (no nontrivial signed relation with `sum |c_i| <= 4`, `max |c_i| <= 2`, and pairwise distinct `x_j`). Because both rescaled Toom-6 (`j in {1,2,3,5,6,7}`) and QR-fold (`j in {0,4}`, flipping `X_j -> -X_j` whenever `(M y_j / p) = -1`) impose zero coordinate restriction, 100% of Sidon-filtered octads are usable.

Phase 0 executes on `N_H = 2^73` H-nodes (`H_rows x H_cols = 2^39 x 2^34`, `ledger.py`):
- `P0_BATCH = 65,536`, `P0_CHAINS_PER_H = 32 * 65,536 = 2,097,152` chains/H-node (`1,048,576` per side `L_0, L_1`), `P0_CHAIN_LEN = 2^22`, using the inlined Krasnov `ychain_batch_p256` (`665` insns/lane WC, amortizing `gfp_inv_p256` over `65,536` lanes; each chain `(U_0 = [a]P, Delta = [d]P)` is initialized by two independent 4-bit windowed single-scalar RCB-2016 multiplications, `p0_chain_init_exact = 2 * rcb_single4_wc + 5,000 = 1,456,336` insns).
- Local Phase-0 Stage-A and Stage-B emission, collision-free open-addressing/bucketed storage inside `PHASE0_BUF` (`16 PiB`), exact-`(1,1)` multiplicity rejection, pair emission, and 8-distinct-chain verification are conservatively billed at `500` instructions per point/record (plus full two-hop transport `p0_xport_per_rec`) in `ledger.py`, both in `row_phase0` and in worst-case `W_opened_wc`.
- `P0_LOW_BITS = 118` (`B_low = 2^118`), `P0_RECV_CAP = 2^48`, `P0_K_BLOCKS = 16,384`, `P0_SID_SLACK = 2^19`, `P0_RECV_SLACK = 2^18`, `P0_TAKE = 34,078,720`, `p0_target = 34,340,866`.

## 2. Two-Stage 4-Collision Protocol & Unconditional Zero-Weil-Sum Proofs

1. **Strictly 2-wise chain distribution:** Distinct chains are independent; two distinct points on one chain are jointly uniform on `{U != V}` (factor `r / (r - 1)`). Zero 3-wise chain assumption and zero Weil sums are used.
2. **Stage A & Stage B:** Exact-(1,1) mod-`2^118` matching followed by exact-size-4 matching on `S` with deterministic 8-distinct-chain verification (`delta_p0_samechain_oct = 0` identically).
3. **Lemmas P1-P4 (`P0_K_BLOCKS = 16,384`):** 2-wise Chebyshev concentration of `f_0` (`delta_p0_f0 <= 3.7253e-09`), exact closed-form rational Holder lower bound (`mu_oct_lb >= 105109643.2`), opposite-sign Efron-Stein variance (`delta_p0_count <= 2.7092e-06`, `p0_chain_share_ub <= 1.6967e-08`), receive-cap Chebyshev (`delta_p0_recv_loss <= 1.8283e-11`), and unconditioned full-pool Sidon bound (`delta_p0_sidon <= 1.6967e-08`).

## 3. Certified Phase-0 Summary Table (`ledger.py`)

| Quantity | Certified Pure-`Fraction` Bound |
|---|---:|
| Surviving 8-chain octads `mu_oct_lb` | `>= 105109643.2` (vs `p0_target = 34,340,866`) |
| `delta_p0_f0` | `<= 3.7253e-09` |
| `delta_p0_count` | `<= 2.7092e-06` |
| `delta_p0_samechain_oct` | `= 0` (deterministic Stage-B check) |
| `p0_chain_share_ub` | `<= 1.6967e-08` |
| `delta_p0_recv_loss` | `<= 1.8283e-11` |
| `delta_p0_sidon` | `<= 1.6967e-08` |
| **Total Phase-0 failure `delta_phase0`** | **`<= 2.7197e-06`** |
| **Total Phase-0 work (`row_phase0 / E_inc_open`)** | **`<= 0.6675` insns/inc (`0.162%` of `E_run`)** |
