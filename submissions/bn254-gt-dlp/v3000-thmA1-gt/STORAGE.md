# BN254 v2800-stacked Flat-64 Storage Bounds
`stor_bound.main(...)`: `emitter_log2=63.5493`, `list_node_log2=63.9189`, `f_node_log2=63.0623`, `score_node_log2=54.5837`, `bcoord_node_log2=51.4507`, `machine_total_log2=98.0335 < 100.0`.
- `W24_L1_64`: `64x64` JointVor mask `327,155,712 B` (`312.0 MiB`) inside `score_node` (reverted `W27_L1_256x256`).
- `W25_Q14_P51`: `16,362,932,044,562,432` rows x `128 B` = `1.81665 EiB` (`-0.183 EiB` vs `v2600`), `Pack14` `0.10938 EiB`, `RootNTT` `0.21875 EiB`.
- `W26-A1/B1/C3` + `W25-SNAP2P`: zero extra node RAM.
