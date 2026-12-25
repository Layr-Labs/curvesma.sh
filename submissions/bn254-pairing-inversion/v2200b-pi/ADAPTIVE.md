# BN254 v2200 Adaptive Cost & Sensitivities (GT-DLP & Pairing-Inversion)
- Curve: `MONIC_M1`, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`
- Claim (`FIX-U`): `71.406626937` (`exact=71.406626935`, `exp_run=72.765078021`, `K_gate=7194244577235879602`, `p_succ>0.39`)
- Live 260-lattice `W22_CLAT` (`grand_miss=0`, `live_drain_fn=0`, `2,053,072` hits): `[41.5,66.5] 4.34720+-0.01684 -> u3=4.39773<=4.3990`; `[41.0,66.5] 4.33161+-0.01648 -> u3=4.38105<=4.3830`; `[39.0,66.5] 4.28178+-0.01567 -> u3=4.32879<=4.3310`.
- ISA Fallbacks: `no_ls64_scalar=71.518260` (`-15.364 mbit` vs v2100 `71.533624`; `u3=4.91951`, `W22_G14_CRT_NOLS64=891.0`); `no_lse_scalar=72.075571` (`u3=7.32093`, `+2.0 Ir` per `staddb`/`ldadd`).
- Baseline: `ALL_W22_OFF=71.418059127` (v2100 within `5e-10`).
