# bls12-381-g1-ecdlp-plain — rho-add-r20-replay-12650

Pure-additive (`|E|=1`) replay-only DP Pollard-rho, removing only the double-counted `fp_add_sub_6x = 108` insns already covered by the `6M, A=0` reference addition (`1.047` units/step, computed `2^126.465813 <= 2^126.50`).
