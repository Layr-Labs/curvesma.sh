/* Two inlinable AArch64 snippets for the six-class secp256k1 arrival pass.
 * These entry points expose their register conventions to make the exact
 * instruction listing auditable. The RETs are test-wrapper instructions;
 * neither RET belongs to the per-arrival price.
 *
 * F1 inputs: x14..x17 = four 64-bit limbs of x; x7..x11 = G1..G5, where
 * G = floor(2^384 * beta / p). Output x18 = F1; scratch x19.
 * Arithmetic body: 4 UMULH + 4 MADD + 3 ADD = 11 instructions. The accepted
 * row's two LDPs to load x remain separate, making F1 13 instead of 17.
 * MADD computes the low 64 bits of x_i*G_{5-i} plus x18. Every other term
 * is the high 64 bits of x_i*G_{4-i}. The sum is intentionally modulo 2^64.
 */
.text
.p2align 2
.global arrival_f1_core
.type arrival_f1_core, %function
arrival_f1_core:
    umulh x18, x14, x10
    madd  x18, x14, x11, x18
    umulh x19, x15, x9
    add   x18, x18, x19
    madd  x18, x15, x10, x18
    umulh x19, x16, x8
    add   x18, x18, x19
    madd  x18, x16, x9, x18
    umulh x19, x17, x7
    add   x18, x18, x19
    madd  x18, x17, x8, x18
    ret
.size arrival_f1_core, .-arrival_f1_core

/* Per-batch constants: x4 = table base, x12 = low limb of p. Output
 * x23 = negative-sign table base; x24 = low limb of (p+1)/2. x12 has its
 * sign bit set, so ASR(x12,1)+1 = 2^64-(C0-1)/2. Three instructions per
 * batch keep the fixed batch overhead below 2^15.
 */
.p2align 2
.global arrival_batch_constants
.type arrival_batch_constants, %function
arrival_batch_constants:
    add   x23, x4, #256
    asr   x24, x12, #1
    add   x24, x24, #1
    ret
.size arrival_batch_constants, .-arrival_batch_constants

/* Inlinable sign/key/table-address snippet, combined with the R=2^20
 * partition and distinguished-point check. Inputs: x14..x17 = canonical y,
 * x4 = positive table base, x12 = p0 = 2^64-C0, x13 = 2^64-1,
 * x19 = j in {0,1,2} (computed after F1, overwriting its scratch), and
 * x23/x24 from arrival_batch_constants. Outputs: x14..x17 = K,
 * x21 = ordinary-path table address, x20 = h; x22 is scratch.
 * The distinguished branch hands K to its own handler. Ordinary high-bit
 * path executes 9 instructions, low-bit path 8, excluding RET. The exact
 * cold path executes at most 18 (surcharge at most 9 over the 9-instruction
 * base). Existing sign/key + h/DP/address rows cost 18.
 *
 * True sign is [y >= (p+1)/2]. The sole uncertain case after testing
 * y's top bit is y3=2^63-1. Compare its lower limbs exactly on that slab.
 * A cold action is charged when the slab is entered; no answer is sacrificed.
 */
.p2align 2
.global arrival_sign_table_core
.type arrival_sign_table_core, %function
arrival_sign_table_core:
    tbnz  x17, #63, .Lsign_negative
    eor   x22, x17, x13, lsr #1
    cbz   x22, .Lsign_border
.Lsign_positive:
    and   x20, x14, #0xfffff
    cbz   x15, .Ldistinguished
    add   x21, x4, x20, lsl #9
    add   x21, x21, x19, lsl #6
    b     .Lsign_done
.Lsign_negative:
    subs  x14, x12, x14
    sbcs  x15, x13, x15
    sbcs  x16, x13, x16
    sbc   x17, x13, x17
    and   x20, x14, #0xfffff
    cbz   x15, .Ldistinguished
    add   x21, x23, x20, lsl #9
    add   x21, x21, x19, lsl #6
.Lsign_done:
    ret
.Lsign_border:
    cmp   x16, x13
    b.ne  .Lsign_positive
    cmp   x15, x13
    b.ne  .Lsign_positive
    cmp   x14, x24
    b.lo  .Lsign_positive
    b     .Lsign_negative
.Ldistinguished:
    ret
.size arrival_sign_table_core, .-arrival_sign_table_core
