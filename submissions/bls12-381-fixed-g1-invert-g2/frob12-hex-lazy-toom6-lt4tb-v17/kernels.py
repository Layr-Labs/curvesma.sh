#!/usr/bin/env python3
"""Seven verified scalar ARMv8.0-A (-mgeneral-regs-only) kernels (uses asm_core.py)."""
import importlib.util
from pathlib import Path as _Path

_core_path = _Path(__file__).resolve().parent / "asm_core.py"
_spec = importlib.util.spec_from_file_location("asm_core", _core_path)
_core = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_core)
for _k, _v in _core.__dict__.items():
    if not _k.startswith("__"):
        globals()[_k] = _v

# ---------------------------------------------------------------------------
# KERNEL 1: lazy_step_kernel (3,330 Ir fast path)
# ---------------------------------------------------------------------------
def build_lazy_step_kernel():
    b = AsmBuilder("lazy_step_kernel")
    b.emit("SUB_I", "sp", "sp", 768)
    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("STP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("STP", "x0", "x1", "x16", 80)
    b.emit("STP", "x2", "x3", "x16", 96)

    a_r = [f"x{i}" for i in range(2, 8)]
    b_r = [f"x{i}" for i in range(8, 14)]
    acc = [f"x{i}" for i in range(14, 26)]
    t0, t1, c_hi = "x26", "x27", "x28"

    def ld6(dst, base, off, pt):
        if off + 32 <= 504: emit_load6(b, dst, base, off)
        else: b.emit("ADD_I", pt, base, off); emit_load6(b, dst, pt, 0)

    pairs = [(0, 0, 288, 96), (96, 192, 192, 288), (384, 384, 480, 480)]
    for idx, (bx, ex, by, ey) in enumerate(pairs):
        ld6(a_r, "x0", bx, t0); ld6(b_r, "x1", ex, t0)
        emit_add6_unred(b, a_r, a_r, b_r); emit_store6(b, a_r, "sp", 48*idx)
        ld6(b_r, "x0", by, t0)
        if ey + 32 <= 504: eb, eo = "x1", ey
        else: b.emit("ADD_I", c_hi, "x1", ey); eb, eo = c_hi, 0
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, eb, eo + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", b_r[k], b_r[k], t0)
            b.emit("ADCS", b_r[k+1], b_r[k+1], t1)
        emit_store6(b, b_r, "sp", 144 + 48*idx)
        if idx == 0: emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        else: emit_macc6xN_reg(b, a_r, b_r, acc, t0, t1, c_hi)
    for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 288 + 8*k)

    for idx, (bx, ex, by, ey) in enumerate(pairs):
        ld6(a_r, "x0", bx + 48, t0); ld6(b_r, "x1", ex + 48, t0)
        emit_add6_unred(b, a_r, a_r, b_r)
        emit_load6(b, b_r, "sp", 48*idx); emit_add6_unred(b, b_r, b_r, a_r); emit_store6(b, b_r, "sp", 48*idx)
        ld6(b_r, "x0", by + 48, t0)
        if ey + 80 <= 504: eb, eo = "x1", ey + 48
        else: b.emit("ADD_I", c_hi, "x1", ey + 48); eb, eo = c_hi, 0
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, eb, eo + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", b_r[k], b_r[k], t0)
            b.emit("ADCS", b_r[k+1], b_r[k+1], t1)
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, "sp", 144 + 48*idx + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", t0, t0, b_r[k])
            b.emit("ADCS", t1, t1, b_r[k+1])
            b.emit("STP", t0, t1, "sp", 144 + 48*idx + 8*k)
        if idx == 0: emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        else: emit_macc6xN_reg(b, a_r, b_r, acc, t0, t1, c_hi)
    for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 384 + 8*k)

    for idx in range(3):
        emit_load6(b, a_r, "sp", 48*idx); emit_load6(b, b_r, "sp", 144 + 48*idx)
        if idx == 0: emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        else: emit_macc6xN_reg(b, a_r, b_r, acc, t0, t1, c_hi)
    for off in (288, 384):
        for k in range(0, 12, 2):
            b.emit("LDP", t0, t1, "sp", off + 8*k)
            b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0)
            b.emit("SBCS", acc[k+1], acc[k+1], t1)

    b.emit("ADD_I", "x0", "sp", 512); b.emit("LDR", "x1", "x0", 96)
    emit_load6(b, a_r, "x1", 0); emit_load6(b, b_r, "x1", 48); b.emit("LDR", "x0", "x1", 192)
    res_im = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=True, p2_r=b_r)
    emit_store6(b, res_im, "sp", 48)

    for k in range(0, 12, 2): b.emit("LDP", acc[k], acc[k+1], "sp", 288 + 8*k)
    for k in range(0, 12, 2):
        b.emit("LDP", t0, t1, "x1", 96 + 8*k)
        b.emit("ADDS" if k == 0 else "ADCS", acc[k], acc[k], t0)
        b.emit("ADCS", acc[k+1], acc[k+1], t1)
    for k in range(0, 12, 2):
        b.emit("LDP", t0, t1, "sp", 384 + 8*k)
        b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0)
        b.emit("SBCS", acc[k+1], acc[k+1], t1)
    res_re = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=True, p2_r=b_r)

    b.emit("MOV", "x28", "x0")
    b.emit("ADD_I", t0, "sp", 512); b.emit("LDP", "x0", "x1", t0, 80); b.emit("ADD_I", t1, "x1", 576)
    emit_load6(b, b_r, "x0", 288); emit_sub6_modp(b, res_re, res_re, b_r, a_r, acc[:6])
    emit_load6(b, b_r, t1, 0); emit_add6_modp(b, res_re, res_re, b_r, a_r, acc[:6])
    emit_store6(b, res_re, "sp", 384)
    emit_load6(b, res_re, "sp", 48); emit_load6(b, b_r, "x0", 336)
    emit_sub6_modp(b, res_re, res_re, b_r, a_r, acc[:6])
    emit_load6(b, b_r, t1, 48); emit_add6_modp(b, res_re, res_re, b_r, a_r, acc[:6])
    emit_store6(b, res_re, "sp", 432)

    b.emit("ADD_I", "x16", "sp", 512); b.emit("LDP", "x0", "x1", "x16", 96)
    emit_12key_and_min_reg(b, 384, "x0", "x1", "x28", 0, "L_lazy", p_loaded=True)

    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("LDP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("ADD_I", "sp", "sp", 768)
    b.emit("RET")
    return b

# ---------------------------------------------------------------------------
# KERNEL 2: root_key_kernel (2,378 Ir fast path)
# ---------------------------------------------------------------------------
def build_root_key_kernel():
    b = AsmBuilder("root_key_kernel")
    b.emit("SUB_I", "sp", "sp", 768)
    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("STP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("STP", "x0", "x1", "x16", 80)
    b.emit("STP", "x2", "x3", "x16", 96)

    b.emit("ADD_I", "x3", "x1", 576)
    p_r = [f"x{i}" for i in range(4, 10)]
    v0  = [f"x{i}" for i in range(10, 16)]
    v1  = [f"x{i}" for i in range(19, 25)]
    tmp = ["x16", "x17", "x25", "x26", "x27", "x28"]
    emit_load6(b, p_r, "x2", 0)

    def neg6(dst, src):
        b.emit("ORR", tmp[0], src[0], src[1]); b.emit("ORR", tmp[1], src[2], src[3])
        b.emit("ORR", tmp[2], src[4], src[5]); b.emit("ORR", tmp[0], tmp[0], tmp[1])
        b.emit("ORR", tmp[0], tmp[0], tmp[2])
        b.emit("SUBS", dst[0], p_r[0], src[0])
        for k in range(1, 6): b.emit("SBCS", dst[k], p_r[k], src[k])
        b.emit("CMP_I", tmp[0], 0)
        for k in range(6): b.emit("CSEL", dst[k], "xzr", dst[k], "EQ")

    for sub in (0, 48):
        emit_load6(b, v0, "x0", sub); emit_add6_modp(b, v0, v0, v0, p_r, tmp)
        neg6(v1, v0); emit_store6(b, v1, "x1", sub); emit_store6(b, v1, "x3", sub)
    for sub in (96, 144):
        emit_load6(b, v0, "x0", sub); emit_store6(b, v0, "x1", sub); neg6(v1, v0); emit_store6(b, v1, "x3", sub)
    for sub in (192, 240):
        emit_load6(b, v0, "x0", sub); emit_store6(b, v0, "x1", sub); emit_store6(b, v0, "x3", sub)
    for sub in (288, 336):
        emit_load6(b, v0, "x0", sub); emit_store6(b, v0, "x1", sub); neg6(v1, v0); emit_store6(b, v1, "x3", sub)
    emit_load6(b, v0, "x0", 384); emit_load6(b, v1, "x0", 432); emit_store6(b, v0, "sp", 0)
    emit_sub6_modp(b, v0, v0, v1, p_r, tmp); emit_store6(b, v0, "x1", 384); emit_store6(b, v0, "x3", 384)
    emit_load6(b, v0, "sp", 0); emit_add6_modp(b, v0, v0, v1, p_r, tmp)
    emit_store6(b, v0, "x1", 432); emit_store6(b, v0, "x3", 432)
    b.emit("ADD_I", "x0", "x0", 480); b.emit("ADD_I", "x1", "x1", 480); b.emit("ADD_I", "x3", "x3", 480)
    for sub in (0, 48):
        emit_load6(b, v0, "x0", sub); emit_store6(b, v0, "x1", sub); neg6(v1, v0); emit_store6(b, v1, "x3", sub)

    b.emit("ADD_I", "x16", "sp", 512); b.emit("LDR", "x0", "x16", 80); b.emit("LDR", "x1", "x16", 96)
    a_r = [f"x{i}" for i in range(2, 8)]
    b_r = [f"x{i}" for i in range(8, 14)]
    acc = [f"x{i}" for i in range(14, 26)]
    t0, t1, c_hi = "x26", "x27", "x28"

    emit_load6(b, a_r, "x0", 96); emit_load6(b, b_r, "x1", 392); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
    for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 8*k)
    emit_load6(b, a_r, "x0", 144); emit_load6(b, b_r, "x1", 440); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
    for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 96 + 8*k)
    for k in range(0, 6, 2):
        b.emit("LDP", t0, t1, "x0", 96 + 8*k)
        b.emit("ADDS" if k == 0 else "ADCS", a_r[k], a_r[k], t0); b.emit("ADCS", a_r[k+1], a_r[k+1], t1)
    for k in range(0, 6, 2):
        b.emit("LDP", t0, t1, "x1", 392 + 8*k)
        b.emit("ADDS" if k == 0 else "ADCS", b_r[k], b_r[k], t0); b.emit("ADCS", b_r[k+1], b_r[k+1], t1)
    emit_mul6xN_reg(b, a_r, b_r, acc, t0)
    for off in (0, 96):
        for k in range(0, 12, 2):
            b.emit("LDP", t0, t1, "sp", off + 8*k)
            b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
    emit_load6(b, a_r, "x1", 0); b.emit("LDR", "x0", "x1", 192)
    res_b = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=False)
    emit_store6(b, res_b, "sp", 432)
    emit_load6(b, b_r, "x1", 48)
    for k in range(0, 12, 2): b.emit("LDP", acc[k], acc[k+1], "sp", 8*k)
    for k in range(0, 12, 2):
        b.emit("LDP", t0, t1, "x1", 96 + 8*k)
        b.emit("ADDS" if k == 0 else "ADCS", acc[k], acc[k], t0); b.emit("ADCS", acc[k+1], acc[k+1], t1)
    for k in range(0, 12, 2):
        b.emit("LDP", t0, t1, "sp", 96 + 8*k)
        b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
    res_a = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=True, p2_r=b_r)
    emit_store6(b, res_a, "sp", 384)

    b.emit("MOV", "x28", "x0")
    b.emit("ADD_I", "x16", "sp", 512); b.emit("LDP", "x0", "x1", "x16", 96)
    emit_12key_and_min_reg(b, 384, "x0", "x1", "x28", 0, "L_root", p_loaded=True)

    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("LDP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("ADD_I", "sp", "sp", 768)
    b.emit("RET")
    return b

# ---------------------------------------------------------------------------
# KERNEL 3: flush_toom6_kernel (16,182 Ir constant-time, 33-mul Toom-6)
# ---------------------------------------------------------------------------
def build_flush_toom6_kernel():
    b = AsmBuilder("flush_toom6_kernel")
    FRAME = 4080
    b.emit("SUB_I", "sp", "sp", FRAME)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("STP", f"x{r_i}", f"x{r_i+1}", "sp", 16 * idx)
    b.emit("STP", "x0", "x1", "sp", 80)
    b.emit("STP", "x2", "x3", "sp", 96)

    def ld6(dst, base, off, pt):
        if off + 32 <= 504: emit_load6(b, dst, base, off)
        else: b.emit("ADD_I", pt, base, off); emit_load6(b, dst, pt, 0)

    def st6(src, base, off, pt):
        if off + 32 <= 504: emit_store6(b, src, base, off)
        else: b.emit("ADD_I", pt, base, off); emit_store6(b, src, pt, 0)

    p_r = [f"x{i}" for i in range(4, 10)]
    u_r = [f"x{i}" for i in range(10, 16)]
    v_r = [f"x{i}" for i in range(19, 25)]
    tmp = ["x16", "x17", "x25", "x26", "x27", "x28"]
    pt = "x3"
    emit_load6(b, p_r, "x2", 0)
    offA = lambda j: 112 + 96 * (j - 1)

    def add_sub(da, ds, ab, ao, cb, co):
        for s in (0, 48):
            ld6(u_r, ab, ao + s, pt); ld6(v_r, cb, co + s, pt)
            emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", da + s, pt)
            ld6(u_r, ab, ao + s, pt)
            emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", ds + s, pt)

    def add_m(do, ab, ao, cb, co):
        for s in (0, 48):
            ld6(u_r, ab, ao + s, pt); ld6(v_r, cb, co + s, pt)
            emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", do + s, pt)

    def mul_u_pair(da, ds, eo, oo):
        ld6(u_r, "sp", eo, pt); ld6(v_r, "sp", oo + 48, pt)
        emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", da, pt)
        ld6(u_r, "sp", eo, pt); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", ds, pt)
        ld6(u_r, "sp", eo + 48, pt); ld6(v_r, "sp", oo, pt)
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", da + 48, pt)
        ld6(u_r, "sp", eo + 48, pt); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", ds + 48, pt)

    def mul_1pu(do, ab, ao):
        ld6(u_r, ab, ao, pt); ld6(v_r, ab, ao + 48, pt)
        emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", do, pt)
        ld6(u_r, ab, ao, pt); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", do + 48, pt)

    def mul_1mu(do, ab, ao):
        ld6(u_r, ab, ao, pt); ld6(v_r, ab, ao + 48, pt)
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", do, pt)
        ld6(u_r, ab, ao, pt); emit_sub6_modp(b, v_r, v_r, u_r, p_r, tmp); st6(v_r, "sp", do + 48, pt)

    # Phase 1: Evaluate A(w_j) mod p for j=1..9
    add_m(1168, "x0", 0, "x0", 384); add_m(1264, "x0", 96, "x0", 480)
    add_sub(1360, 1456, "sp", 1168, "x0", 192); add_sub(1552, 1648, "sp", 1264, "x0", 288)
    add_sub(offA(1), offA(2), "sp", 1360, "sp", 1552)
    mul_u_pair(offA(3), offA(4), 1456, 1648)
    for s in (0, 48):
        ld6(v_r, "x0", 384 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp)
        ld6(u_r, "x0", s, pt); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", 1360 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp)
        ld6(u_r, "x0", s, pt); emit_add6_modp(b, v_r, v_r, u_r, p_r, tmp); st6(v_r, "sp", 1168 + s, pt)

        ld6(v_r, "x0", 480 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp)
        ld6(u_r, "x0", 96 + s, pt); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", 1456 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp)
        ld6(u_r, "x0", 96 + s, pt); emit_add6_modp(b, v_r, v_r, u_r, p_r, tmp); st6(v_r, "sp", 1264 + s, pt)

        ld6(v_r, "x0", 192 + s, pt); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); st6(v_r, "sp", 1552 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); ld6(u_r, "sp", 1168 + s, pt)
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", 1168 + s, pt)

        ld6(v_r, "x0", 288 + s, pt); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); st6(v_r, "sp", 1648 + s, pt)
        emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp); ld6(u_r, "sp", 1264 + s, pt)
        emit_add6_modp(b, v_r, v_r, u_r, p_r, tmp); emit_add6_modp(b, v_r, v_r, v_r, p_r, tmp)
        ld6(u_r, "sp", 1168 + s, pt); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); st6(u_r, "sp", offA(9) + s, pt)
    mul_u_pair(1744, 1840, 1360, 1552); mul_u_pair(1936, 2032, 1456, 1648)
    mul_1pu(1360, "sp", 1936); mul_1mu(1456, "sp", 2032)
    add_sub(offA(5), offA(6), "sp", 1744, "sp", 1360)
    add_sub(offA(7), offA(8), "sp", 1840, "sp", 1456)

    # Phase 2: 33x in-register 6x6 muls -> 13-limb signed P[0..10]
    a_r = [f"x{i}" for i in range(2, 8)]
    b_r = [f"x{i}" for i in range(8, 14)]
    acc = [f"x{i}" for i in range(14, 26)]
    t0, t1, t2 = "x26", "x27", "x28"
    b.emit("LDR", "x1", "sp", 88)
    offP = lambda j: 1168 + 208 * j
    for j in range(11):
        if j == 0: b.emit("LDR", "x0", "sp", 80)
        elif j == 10: b.emit("LDR", "x0", "sp", 80); b.emit("ADD_I", "x0", "x0", 480)
        else: b.emit("ADD_I", "x0", "sp", offA(j))
        if j > 0: b.emit("ADD_I", "x1", "x1", 144)
        emit_load6(b, a_r, "x0", 0); emit_load6(b, b_r, "x1", 0); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        b.emit("ADD_I", t2, "sp", 976)
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], t2, 8*k)
        emit_load6(b, a_r, "x0", 48); emit_load6(b, b_r, "x1", 48); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], t2, 96 + 8*k)
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, "x0", 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", a_r[k], a_r[k], t0); b.emit("ADCS", a_r[k+1], a_r[k+1], t1)
        emit_load6(b, b_r, "x1", 96); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        for base_o in (0, 96):
            for k in range(0, 12, 2):
                b.emit("LDP", t0, t1, t2, base_o + 8*k)
                b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
        b.emit("ADD_I", "x0", "sp", offP(j) + 104)
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "x0", 8*k)
        b.emit("STR", "xzr", "x0", 96)
        for k in range(0, 12, 2):
            b.emit("LDP", acc[k], acc[k+1], t2, 8*k); b.emit("LDP", t0, t1, t2, 96 + 8*k)
            b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
        b.emit("SBC", t0, "xzr", "xzr")
        b.emit("ADD_I", "x0", "sp", offP(j))
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "x0", 8*k)
        b.emit("STR", t0, "x0", 96)

    # Phase 3: 13-limb signed two's-complement factored Toom-6 reconstruction
    rX = [f"x{i}" for i in range(2, 15)]
    rY = ["x15", "x16", "x17"] + [f"x{i}" for i in range(19, 29)]

    def ld13(dst, off, ptr="x0"):
        if off + 96 <= 504:
            for k in range(0, 12, 2): b.emit("LDP", dst[k], dst[k+1], "sp", off + 8*k)
            b.emit("LDR", dst[12], "sp", off + 96)
        else:
            b.emit("ADD_I", ptr, "sp", off)
            for k in range(0, 12, 2): b.emit("LDP", dst[k], dst[k+1], ptr, 8*k)
            b.emit("LDR", dst[12], ptr, 96)

    def st13(src, off, ptr="x0"):
        if off + 96 <= 504:
            for k in range(0, 12, 2): b.emit("STP", src[k], src[k+1], "sp", off + 8*k)
            b.emit("STR", src[12], "sp", off + 96)
        else:
            b.emit("ADD_I", ptr, "sp", off)
            for k in range(0, 12, 2): b.emit("STP", src[k], src[k+1], ptr, 8*k)
            b.emit("STR", src[12], ptr, 96)

    def add13(d, a, c):
        b.emit("ADDS", d[0], a[0], c[0])
        for k in range(1, 12): b.emit("ADCS", d[k], a[k], c[k])
        b.emit("ADC", d[12], a[12], c[12])

    def sub13(d, a, c):
        b.emit("SUBS", d[0], a[0], c[0])
        for k in range(1, 12): b.emit("SBCS", d[k], a[k], c[k])
        b.emit("SBC", d[12], a[12], c[12])

    def shl13(d, s, sh):
        for k in range(12, 0, -1): b.emit("EXTR", d[k], s[k], s[k-1], 64 - sh)
        b.emit("LSL_I", d[0], s[0], sh)

    def neg13(d, s):
        b.emit("SUBS", d[0], "xzr", s[0])
        for k in range(1, 12): b.emit("SBCS", d[k], "xzr", s[k])
        b.emit("SBC", d[12], "xzr", s[12])

    def mul13x1(d, s, imm_k):
        b.emit("MOVZ", "x0", imm_k, 0); hi = d[12]
        b.emit("MUL", d[0], s[0], "x0"); b.emit("UMULH", hi, s[0], "x0")
        for j in range(1, 12):
            b.emit("MUL", "x1", s[j], "x0"); b.emit("ADDS", d[j], "x1", hi)
            b.emit("UMULH", hi, s[j], "x0"); b.emit("ADC", hi, hi, "xzr")
        b.emit("MUL", "x1", s[12], "x0"); b.emit("ADD", d[12], "x1", hi)

    def p_add_sub(sd, dd, pa, pb):
        for s in (0, 104):
            ld13(rX, pa + s); ld13(rY, pb + s)
            add13(rX, rX, rY); st13(rX, sd + s)
            sub13(rX, rX, rY); sub13(rX, rX, rY); st13(rX, dd + s)

    def p_shl_add(d, a, sh, c):
        for s in (0, 104):
            ld13(rX, a+s); shl13(rX, rX, sh); ld13(rY, c+s); add13(rX, rX, rY); st13(rX, d+s)

    def p_shl_sub(d, a, sh, c):
        for s in (0, 104):
            ld13(rX, a+s); shl13(rX, rX, sh); ld13(rY, c+s); sub13(rX, rX, rY); st13(rX, d+s)

    P0, Pp1, Pm1, Ppu, Pmu, Pp1u, Pm1u, Pp1m, Pm1m, P2, Pinf = [offP(j) for j in range(11)]
    F0, F1, F2, F3, F4, F5, F6, F7 = 112, 320, 528, 736, 944, 3456, 3664, 3872

    for s in (0, 104):
        ld13(rX, P0 + s); ld13(rY, Pinf + s)
        add13(rX, rX, rY); shl13(rX, rX, 1); st13(rX, F0 + s)
        ld13(rX, P0 + s); sub13(rX, rX, rY); shl13(rX, rX, 1); st13(rX, F1 + s)
    ld13(rX, P0); shl13(rX, rX, 1); ld13(rY, Pinf + 104); shl13(rY, rY, 6)
    sub13(rX, rX, rY); st13(rX, F2); add13(rX, rX, rY); add13(rX, rX, rY); st13(rX, F3)
    ld13(rX, P0 + 104); shl13(rX, rX, 1); ld13(rY, Pinf); shl13(rY, rY, 6)
    add13(rX, rX, rY); st13(rX, F2 + 104); sub13(rX, rX, rY); sub13(rX, rX, rY); st13(rX, F3 + 104)

    def sym_sub(ed, dd, pa, pb, sub_sl):
        for s in (0, 104):
            ld13(rX, pa + s); ld13(rY, pb + s)
            sub13(rX, rX, rY); st13(rX, dd + s)
            add13(rX, rX, rY); add13(rX, rX, rY)
            ld13(rY, sub_sl + s); sub13(rX, rX, rY); st13(rX, ed + s)

    S1, D1 = Pp1, Pm1;     sym_sub(S1, D1, Pp1, Pm1, F0)
    Su, Du = Ppu, Pmu;     sym_sub(Su, Du, Ppu, Pmu, F1)
    S1u, D1u = Pp1u, Pm1u; sym_sub(S1u, D1u, Pp1u, Pm1u, F2)
    S1m, D1m = Pp1m, Pm1m; sym_sub(S1m, D1m, Pp1m, Pm1m, F3)

    f48_1, f26_1 = F0, F1; p_add_sub(f48_1, f26_1, S1, Su)
    f48_2, f26_2 = S1, Su
    ld13(rX, S1u); ld13(rY, S1m); add13(rX, rX, rY); st13(rX, f48_2)
    sub13(rX, rX, rY); sub13(rX, rX, rY); shl13(rX, rX, 1); neg13(rX, rX); st13(rX, f26_2 + 104)
    ld13(rX, S1u + 104); ld13(rY, S1m + 104); add13(rX, rX, rY); st13(rX, f48_2 + 104)
    sub13(rX, rX, rY); sub13(rX, rX, rY); shl13(rX, rX, 1); st13(rX, f26_2)

    c2_80, c6_80, c4_80, c8_80 = F2, F3, F4, F5
    p_shl_sub(c6_80, f26_1, 2, f26_2); p_shl_add(c2_80, f26_1, 4, f26_2)
    p_shl_add(c8_80, f48_1, 2, f48_2); p_shl_sub(c4_80, f48_1, 4, f48_2)

    g1_e, g1_o = F0, F1
    ld13(rX, D1); ld13(rY, Du + 104); add13(rX, rX, rY); st13(rX, g1_e)
    sub13(rX, rX, rY); sub13(rX, rX, rY); st13(rX, g1_o)
    ld13(rX, D1 + 104); ld13(rY, Du); sub13(rX, rX, rY); st13(rX, g1_e + 104)
    add13(rX, rX, rY); add13(rX, rX, rY); st13(rX, g1_o + 104)

    O2u, Om2u = S1, Su
    ld13(rX, D1u); ld13(rY, D1u + 104); add13(rX, rX, rY); st13(rX, O2u)
    ld13(rX, D1u); sub13(rY, rY, rX); st13(rY, O2u + 104)
    ld13(rX, D1m); ld13(rY, D1m + 104); sub13(rX, rX, rY); st13(rX, Om2u)
    ld13(rX, D1m); add13(rX, rX, rY); st13(rX, Om2u + 104)

    g2_e, g2_o = D1, Du
    ld13(rX, O2u); ld13(rY, Om2u); add13(rX, rX, rY); st13(rX, g2_e)
    sub13(rX, rX, rY); sub13(rX, rX, rY); neg13(rX, rX); st13(rX, g2_o + 104)
    ld13(rX, O2u + 104); ld13(rY, Om2u + 104); add13(rX, rX, rY); st13(rX, g2_e + 104)
    sub13(rX, rX, rY); sub13(rX, rX, rY); st13(rX, g2_o)

    c3_80, c7_80 = D1u, D1m
    p_shl_sub(c7_80, g1_o, 2, g2_o); p_shl_add(c3_80, g1_o, 4, g2_o)

    c0_80, c10_80 = S1, Su
    for s in (0, 104):
        ld13(rX, P0 + s); mul13x1(rY, rX, 80); st13(rY, c0_80 + s)
        ld13(rX, Pinf + s); mul13x1(rY, rX, 80); st13(rY, c10_80 + s)

    c9_48k, c5_48k, c1_48k = F6, S1u, S1m
    for s in (0, 104):
        ld13(rY, P2 + s); mul13x1(rX, rY, 80)
        ld13(rY, c0_80 + s); sub13(rX, rX, rY)
        for sl, sh in ((c2_80, 2), (c4_80, 4), (c6_80, 6), (c8_80, 8), (c10_80, 10), (c3_80, 3), (c7_80, 7)):
            ld13(rY, sl + s); shl13(rY, rY, sh); sub13(rX, rX, rY)
        st13(rX, F7 + s)
        ld13(rY, g1_e + s); mul13x1(rX, rY, 40); st13(rX, F1 + s)
        ld13(rY, F7 + s); sub13(rY, rY, rX); st13(rY, Du + s)
        ld13(rX, g2_e + s); mul13x1(rY, rX, 20)
        ld13(rX, F1 + s); sub13(rX, rX, rY); st13(rX, F7 + s)
        shl13(rY, rX, 1); add13(rY, rY, rX); ld13(rX, Du + s); sub13(rX, rX, rY); st13(rX, c9_48k + s)
        shl13(rY, rX, 1); add13(rX, rX, rY); st13(rX, Du + s)
        ld13(rX, F7 + s); mul13x1(rY, rX, 60); ld13(rX, Du + s); add13(rX, rX, rY); st13(rX, c5_48k + s)
        ld13(rY, c9_48k + s); add13(rX, rX, rY); st13(rX, Du + s)
        ld13(rX, F1 + s); mul13x1(rY, rX, 300); ld13(rX, Du + s); sub13(rY, rY, rX); st13(rY, c1_48k + s)

    def fold_600(lo_s, hi_s):
        ld13(rX, lo_s); ld13(rY, hi_s); add13(rX, rX, rY)
        ld13(rY, hi_s + 104); sub13(rX, rX, rY); mul13x1(rY, rX, 600); st13(rY, lo_s)
        ld13(rX, lo_s + 104); ld13(rY, hi_s); add13(rX, rX, rY)
        ld13(rY, hi_s + 104); add13(rX, rX, rY); mul13x1(rY, rX, 600); st13(rY, lo_s + 104)

    fold_600(c0_80, c6_80); fold_600(c2_80, c8_80); fold_600(c4_80, c10_80)
    ld13(rX, c7_80); ld13(rY, c7_80 + 104); sub13(rX, rX, rY)
    mul13x1(rY, rX, 600); ld13(rX, c1_48k); add13(rX, rX, rY); st13(rX, c1_48k)
    ld13(rX, c7_80); ld13(rY, c7_80 + 104); add13(rX, rX, rY)
    mul13x1(rY, rX, 600); ld13(rX, c1_48k + 104); add13(rX, rX, rY); st13(rX, c1_48k + 104)
    ld13(rX, c3_80); mul13x1(rY, rX, 600)
    ld13(rX, c9_48k); add13(rY, rY, rX); ld13(rX, c9_48k + 104); sub13(rY, rY, rX); st13(rY, c3_80)
    ld13(rX, c3_80 + 104); mul13x1(rY, rX, 600)
    ld13(rX, c9_48k); add13(rY, rY, rX); ld13(rX, c9_48k + 104); add13(rY, rY, rX); st13(rY, c3_80 + 104)

    # Phase 4: Branchless sign-fix (+2^448*P if negative) + 12x in-register 7-step REDC
    out_slots = [c0_80, c1_48k, c2_80, c3_80, c4_80, c5_48k]
    p_r = [f"x{i}" for i in range(19, 25)]
    p_inv, q_r, t0, c_hi = "x25", "x26", "x27", "x28"
    b.emit("LDP", "x15", "x16", "sp", 96)
    emit_load6(b, p_r, "x15", 0); b.emit("LDR", p_inv, "x15", 192)
    for i, sl in enumerate(out_slots):
        for s_idx, sub in enumerate((0, 104)):
            ld13(rX, sl + sub, ptr="x0")
            b.emit("LSR_I", "x0", rX[12], 63); b.emit("SUB", "x0", "xzr", "x0")
            for j in range(6):
                b.emit("AND", "x1", p_r[j], "x0")
                if j == 0: b.emit("ADDS", rX[7], rX[7], "x1")
                elif j < 5: b.emit("ADCS", rX[7+j], rX[7+j], "x1")
                else: b.emit("ADC", rX[12], rX[12], "x1")
            res6 = emit_redc_k_reg(b, 7, rX, p_r, p_inv, q_r, t0, c_hi)
            st6(res6, "x16", 96 * i + 48 * s_idx, "x0")

    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("LDP", f"x{r_i}", f"x{r_i+1}", "sp", 16 * idx)
    b.emit("ADD_I", "sp", "sp", FRAME)
    b.emit("RET")
    return b

# ---------------------------------------------------------------------------
# KERNEL 4: cyclotomic_sqr_kernel (7,687 Ir constant-time, 18-mul Granger-Scott)
# ---------------------------------------------------------------------------
def build_cyclotomic_sqr_kernel():
    b = AsmBuilder("cyclotomic_sqr_kernel")
    b.emit("SUB_I", "sp", "sp", 768)
    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("STP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("STP", "x0", "x1", "x16", 80)
    b.emit("STR", "x2", "x16", 96)

    a_r = [f"x{i}" for i in range(2, 8)]
    b_r = [f"x{i}" for i in range(8, 14)]
    acc = [f"x{i}" for i in range(14, 26)]
    t0, t1, c_hi = "x26", "x27", "x28"

    def ld6(dst, base, off, pt):
        if off + 32 <= 504: emit_load6(b, dst, base, off)
        else: b.emit("ADD_I", pt, base, off); emit_load6(b, dst, pt, 0)

    def st6(src, base, off, pt):
        if off + 32 <= 504: emit_store6(b, src, base, off)
        else: b.emit("ADD_I", pt, base, off); emit_store6(b, src, pt, 0)

    def fp2_mul_stk(ab, ao, bb, bo, do):
        ld6(a_r, ab, ao, t0); ld6(b_r, bb, bo, t0); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 8*k)
        ld6(a_r, ab, ao + 48, t0); ld6(b_r, bb, bo + 48, t0); emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        for k in range(0, 12, 2): b.emit("STP", acc[k], acc[k+1], "sp", 96 + 8*k)
        if ao + 32 <= 504: ba, oa = ab, ao
        else: b.emit("ADD_I", c_hi, ab, ao); ba, oa = c_hi, 0
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, ba, oa + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", a_r[k], a_r[k], t0); b.emit("ADCS", a_r[k+1], a_r[k+1], t1)
        if bo + 32 <= 504: bb2, ob = bb, bo
        else: b.emit("ADD_I", c_hi, bb, bo); bb2, ob = c_hi, 0
        for k in range(0, 6, 2):
            b.emit("LDP", t0, t1, bb2, ob + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", b_r[k], b_r[k], t0); b.emit("ADCS", b_r[k+1], b_r[k+1], t1)
        emit_mul6xN_reg(b, a_r, b_r, acc, t0)
        for off in (0, 96):
            for k in range(0, 12, 2):
                b.emit("LDP", t0, t1, "sp", off + 8*k)
                b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
        b.emit("ADD_I", t0, "sp", 512); b.emit("LDR", "x1", t0, 88)
        emit_load6(b, a_r, "x1", 0); b.emit("LDR", "x0", "x1", 192)
        res_im = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=False)
        emit_store6(b, res_im, "sp", do + 48)
        emit_load6(b, b_r, "x1", 48)
        for k in range(0, 12, 2): b.emit("LDP", acc[k], acc[k+1], "sp", 8*k)
        for k in range(0, 12, 2):
            b.emit("LDP", t0, t1, "x1", 96 + 8*k)
            b.emit("ADDS" if k == 0 else "ADCS", acc[k], acc[k], t0); b.emit("ADCS", acc[k+1], acc[k+1], t1)
        for k in range(0, 12, 2):
            b.emit("LDP", t0, t1, "sp", 96 + 8*k)
            b.emit("SUBS" if k == 0 else "SBCS", acc[k], acc[k], t0); b.emit("SBCS", acc[k+1], acc[k+1], t1)
        res_re = emit_redc_k_reg(b, 6, acc, a_r, "x0", t0, t1, c_hi, extra_sub_2p=True, p2_r=b_r)
        emit_store6(b, res_re, "sp", do)
        b.emit("ADD_I", t0, "sp", 512); b.emit("LDR", "x0", t0, 80)

    p_r = [f"x{i}" for i in range(4, 10)]
    u_r = [f"x{i}" for i in range(10, 16)]
    v_r = [f"x{i}" for i in range(19, 25)]
    tmp = ["x16", "x17", "x25", "x26", "x27", "x28"]

    for ia, ib, ize, izo, mxi in ((0, 3, 0, 3, False), (1, 4, 2, 5, False), (2, 5, 4, 1, True)):
        fp2_mul_stk("x0", 96*ia, "x0", 96*ib, 288)
        b.emit("ADD_I", "x1", "sp", 512); b.emit("LDR", "x2", "x1", 88); emit_load6(b, p_r, "x2", 0)
        for s in (0, 48):
            ld6(u_r, "x0", 96*ia + s, "x3"); ld6(v_r, "x0", 96*ib + s, "x3")
            emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 192 + s)
        ld6(u_r, "x0", 96*ib, "x3"); ld6(v_r, "x0", 96*ib + 48, "x3")
        emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); ld6(v_r, "x0", 96*ia, "x3")
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 384)
        ld6(u_r, "x0", 96*ib, "x3"); ld6(v_r, "x0", 96*ib + 48, "x3")
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); ld6(v_r, "x0", 96*ia + 48, "x3")
        emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 432)
        fp2_mul_stk("sp", 192, "sp", 384, 192)
        b.emit("ADD_I", "x1", "sp", 512); b.emit("LDP", "x2", "x3", "x1", 88); emit_load6(b, p_r, "x2", 0)
        emit_load6(b, u_r, "sp", 192); emit_load6(b, v_r, "sp", 288)
        emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp)
        emit_load6(b, v_r, "sp", 336); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 384)
        emit_load6(b, u_r, "sp", 240)
        emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp)
        emit_load6(b, v_r, "sp", 288); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 432)
        for s in (0, 48):
            emit_load6(b, u_r, "sp", 384 + s); emit_add6_modp(b, v_r, u_r, u_r, p_r, tmp)
            emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); ld6(v_r, "x0", 96*ize + s, "x1")
            emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp)
            st6(u_r, "x3", 96*ize + s, "x1")
        src_o = 288
        if mxi:
            emit_load6(b, u_r, "sp", 288); emit_load6(b, v_r, "sp", 336)
            emit_sub6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 384)
            emit_load6(b, u_r, "sp", 288); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_store6(b, u_r, "sp", 432)
            src_o = 384
        for s in (0, 48):
            emit_load6(b, u_r, "sp", src_o + s); emit_add6_modp(b, v_r, u_r, u_r, p_r, tmp)
            emit_add6_modp(b, u_r, v_r, v_r, p_r, tmp); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp)
            ld6(v_r, "x0", 96*izo + s, "x1")
            emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp); emit_add6_modp(b, u_r, u_r, v_r, p_r, tmp)
            st6(u_r, "x3", 96*izo + s, "x1")

    b.emit("ADD_I", "x16", "sp", 512)
    for idx, r_i in enumerate(range(19, 29, 2)):
        b.emit("LDP", f"x{r_i}", f"x{r_i+1}", "x16", 16 * idx)
    b.emit("ADD_I", "sp", "sp", 768)
    b.emit("RET")
    return b


# ---------------------------------------------------------------------------
# KERNEL 5: hex_step_glue_kernel (v7: disjoint K0/DP/K_ord + in-kernel rollback
#           + pre-overwrite in-kernel 381-bit ring & 12-tier verification
#           + ShellByteOff[L] global out_byte_off + 192b meter)
# ---------------------------------------------------------------------------
def build_hex_step_glue_kernel(R=3, d_max=13):
    assert R == 3 and d_max == 13
    b = AsmBuilder("hex_step_glue_kernel")

    # 1. Exact 192-bit pointwise scalar instruction meter (offsets 360..407; charges EVERY eval incl. rollbacks)
    b.emit("LDP", "x10", "x11", "x0", 360); b.emit("LDR", "x12", "x0", 376)
    b.emit("ADDS", "x10", "x10", "x3"); b.emit("ADCS", "x11", "x11", "xzr"); b.emit("ADC", "x12", "x12", "xzr")
    b.emit("STP", "x10", "x11", "x0", 360); b.emit("STR", "x12", "x0", 376)
    b.emit("LDP", "x13", "x14", "x0", 384); b.emit("LDR", "x15", "x0", 400)
    b.emit("SUBS", "xzr", "x10", "x13"); b.emit("SBCS", "xzr", "x11", "x14"); b.emit("SBCS", "xzr", "x12", "x15")
    b.emit("B.LO", "L_meter_ok")
    b.emit("MOVZ", "x9", 64, 0); b.emit("STR", "x9", "x0", 320); b.emit("RET")

    b.label("L_meter_ok")
    # 2. Load K0, K1, K5, j_raw and unfold prev_flip into j_canon (x7)
    b.emit("LDP", "x4", "x5", "x1", 0)
    b.emit("LDP", "x6", "x7", "x1", 40)
    b.emit("LDR", "x8", "x0", 168)
    b.emit("MOVZ", "x9", 6, 0); b.emit("MUL", "x8", "x8", "x9")
    b.emit("ADD", "x7", "x7", "x8"); b.emit("SUBS_I", "x8", "x7", 12)
    b.emit("CSEL", "x7", "x8", "x7", "HS"); b.emit("STR", "x7", "x0", 336)

    # 3. Exact 3-way partition r_0 = K mod 3 (exact 6-limb carry-fold mod 2^64-1 + UMULH magic)
    #    + strict-F1 2-cycle check using 25-bit order key K_ord = K[5] >> 36 (L = 356, 9,089,120 buckets)
    b.emit("LDP", "x11", "x12", "x1", 16)
    b.emit("LDR", "x13", "x1", 32)
    b.emit("ADDS", "x10", "x4", "x5")
    b.emit("ADCS", "x10", "x10", "x11")
    b.emit("ADCS", "x10", "x10", "x12")
    b.emit("ADCS", "x10", "x10", "x13")
    b.emit("ADCS", "x10", "x10", "x6")
    b.emit("ADCS", "x10", "x10", "xzr")
    b.emit("ADC",  "x10", "x10", "xzr")
    b.emit("MOVZ", "x14", 0xaaab, 0); b.emit("MOVK", "x14", 0xaaaa, 16)
    b.emit("MOVK", "x14", 0xaaaa, 32); b.emit("MOVK", "x14", 0xaaaa, 48)
    b.emit("UMULH", "x11", "x10", "x14"); b.emit("LSR_I", "x11", "x11", 1)
    b.emit("LSL_I", "x12", "x11", 1); b.emit("ADD", "x12", "x12", "x11")
    b.emit("SUB", "x10", "x10", "x12")  # x10 = exact K mod 3 in {0, 1, 2}
    b.emit("MOV", "x9", "xzr")
    b.emit("LDR", "x11", "x0", 344); b.emit("CBNZ", "x11", "L_no_2c_clear")
    b.emit("LDP", "x11", "x12", "x0", 152); b.emit("CMP", "x10", "x11"); b.emit("B.NE", "L_no_2c_clear")
    b.emit("SUB", "x13", "x7", "x12"); b.emit("ADD_I", "x13", "x13", 12)
    b.emit("SUBS_I", "x14", "x13", 12); b.emit("CSEL", "x13", "x14", "x13", "HS")
    b.emit("CMP_I", "x13", 6); b.emit("B.NE", "L_no_2c_clear")
    b.emit("LSR_I", "x13", "x6", 36)
    b.emit("LDR", "x12", "x0", 216); b.emit("LSR_I", "x12", "x12", 36)
    b.emit("CMP", "x13", "x12")
    b.emit("B.LO", "L_2c_redir"); b.emit("B.HI", "L_2c_rb")
    b.emit("B", "L_no_2c_clear")  # exact 25-bit K_ord tie: strict '<' is false -> no redirect (caught at lag 2 by RING8_HIT)

    # In-kernel 1-step rollback (mid-block AND flush-boundary): restores v, applies (r_sel_v + 1) % 3
    b.label("L_2c_rb")
    b.emit("MOVZ", "x9", 8, 0)
    b.emit("ADD_I", "x16", "x0", 528)
    b.emit("LDR", "x11", "x16", 64)  # was_flush (offset 592)
    b.emit("CBZ", "x11", "L_rb_same_blk")
    b.emit("MOVZ", "x12", 256, 0); b.emit("ORR", "x9", "x9", "x12")  # RB_FLUSH_SLOT (bit 8)
    b.emit("STR", "xzr", "x16", 64)
    for hi in range(6):
        b.emit("LDP", "x12", "x13", "x16", 104 + 16 * hi)
        b.emit("STP", "x12", "x13", "x0", 16 * hi)
    for hi in range(3):
        b.emit("LDP", "x12", "x13", "x16", 200 + 16 * hi)
        b.emit("STP", "x12", "x13", "x0", 96 + 16 * hi)

    b.label("L_rb_same_blk")
    b.emit("LDP", "x11", "x12", "x16", 0)    # undo_h, undo_a
    b.emit("LDP", "x13", "x14", "x16", 16)   # undo_b, undo_hv
    b.emit("LSL_I", "x15", "x11", 4); b.emit("ADD", "x15", "x0", "x15")
    b.emit("STP", "x12", "x13", "x15", 0)
    b.emit("LSL_I", "x15", "x11", 3); b.emit("ADD_I", "x17", "x0", 96); b.emit("ADD", "x15", "x17", "x15")
    b.emit("STR", "x14", "x15", 0)
    b.emit("LDP", "x12", "x13", "x16", 32)   # undo_norm, undo_flip
    b.emit("STR", "x12", "x0", 144); b.emit("STR", "x13", "x0", 168)
    b.emit("LDP", "x10", "x7", "x16", 48)    # restored vertex v's own (undo_r_sel, undo_j_canon)
    b.emit("ADD_I", "x10", "x10", 1); b.emit("SUBS_I", "x12", "x10", 3); b.emit("CSEL", "x10", "x12", "x10", "HS")
    b.emit("STP", "x10", "x7", "x0", 152); b.emit("STP", "x10", "x7", "x0", 328)
    b.emit("MOVZ", "x13", 1, 0); b.emit("STR", "x13", "x0", 344)  # was_redir = 1
    b.emit("B", "L_hex_apply")

    b.label("L_2c_redir")
    b.emit("ADD_I", "x10", "x10", 1); b.emit("SUBS_I", "x12", "x10", 3); b.emit("CSEL", "x10", "x12", "x10", "HS")
    b.emit("MOVZ", "x9", 4, 0); b.emit("MOVZ", "x13", 1, 0); b.emit("STR", "x13", "x0", 344)
    b.emit("B", "L_after_2c")

    b.label("L_no_2c_clear")
    b.emit("STR", "xzr", "x0", 344)

    b.label("L_after_2c")
    b.emit("STR", "xzr", "x0", 592)  # clear was_flush on every committed step
    b.emit("STP", "x10", "x7", "x0", 152); b.emit("STR", "x10", "x0", 328)

    # 4. Exact 107-bit DP test (theta = 2^-107, bit 0 = 1):
    #    K mod 2^107 == 0 <=> K[0] == 0 AND (K[1] & ((1<<43)-1)) == 0 (coprime to 3 -> exact CRT lattice!)
    b.emit("LDR", "x8", "x0", 232); b.emit("AND", "x8", "x5", "x8"); b.emit("ORR", "x8", "x8", "x4")
    b.emit("CMP_I", "x8", 0); b.emit("MOVZ", "x14", 1, 0); b.emit("CSEL", "x14", "x14", "xzr", "EQ")
    b.emit("ORR", "x9", "x9", "x14")

    # 5. 128-bit Van Oorschot-Wiener trail timeout (offsets 408..431; bit 7 = 128)
    b.emit("LDP", "x10", "x11", "x0", 408)
    b.emit("ADDS_I", "x10", "x10", 1); b.emit("ADC", "x11", "x11", "xzr")
    b.emit("STP", "x10", "x11", "x0", 408)
    b.emit("LDR", "x12", "x0", 424); b.emit("CMP", "x11", "x12")
    b.emit("MOVZ", "x14", 128, 0); b.emit("CSEL", "x14", "x14", "xzr", "HS"); b.emit("ORR", "x9", "x9", "x14")

    # 6. 8-entry ring K0 check (offsets 240..303; bit 1 = 2) + shift ring
    b.emit("MOVZ", "x14", 2, 0)
    b.emit("LDP", "x10", "x11", "x0", 240); b.emit("LDP", "x12", "x13", "x0", 256)
    for rg in ("x10", "x11", "x12", "x13"):
        b.emit("CMP", "x4", rg); b.emit("CSEL", "x15", "x14", "xzr", "EQ"); b.emit("ORR", "x9", "x9", "x15")
    b.emit("LDP", "x16", "x17", "x0", 272)
    for rg in ("x16", "x17"):
        b.emit("CMP", "x4", rg); b.emit("CSEL", "x15", "x14", "xzr", "EQ"); b.emit("ORR", "x9", "x9", "x15")
    b.emit("STP", "x4", "x10", "x0", 240); b.emit("STP", "x11", "x12", "x0", 256)
    b.emit("LDP", "x10", "x11", "x0", 288)
    for rg in ("x10", "x11"):
        b.emit("CMP", "x4", rg); b.emit("CSEL", "x15", "x14", "xzr", "EQ"); b.emit("ORR", "x9", "x9", "x15")
    b.emit("STP", "x13", "x16", "x0", 272); b.emit("STP", "x17", "x10", "x0", 288)

    # 6a. Cold full 381-bit ring verification (runs STRICTLY BEFORE writing ring16_full[ring_wr_idx]!)
    #     Hot path when no K[0] match: 2 Ir (AND + CBZ). Rejects 64-bit false positives inside assembly!
    b.emit("AND", "x15", "x9", "x14"); b.emit("CBZ", "x15", "L_ring_after_v")
    b.emit("EOR", "x9", "x9", "x14"); b.emit("STR", "xzr", "x0", 624)
    b.emit("LDR", "x10", "x0", 224); b.emit("LDR", "x11", "x0", 352)
    b.emit("MOVZ", "x12", 8, 0); b.emit("CBNZ", "x11", "L_rv_have_lim")
    b.emit("CMP", "x10", "x12"); b.emit("CSEL", "x12", "x10", "x12", "LO")
    b.emit("CBZ", "x12", "L_ring_after_v")
    b.label("L_rv_have_lim")
    b.emit("LDR", "x10", "x0", 608); b.emit("MOVZ", "x11", 1, 0)
    b.label("L_rv_loop")
    b.emit("SUB", "x13", "x10", "x11"); b.emit("MOVZ", "x14", 15, 0); b.emit("AND", "x13", "x13", "x14")
    b.emit("LSL_I", "x14", "x13", 7); b.emit("LSL_I", "x15", "x13", 5); b.emit("ADD", "x14", "x14", "x15")
    b.emit("ADD_I", "x16", "x0", 776); b.emit("ADD", "x16", "x16", "x14")
    b.emit("LDP", "x14", "x15", "x16", 0)
    b.emit("EOR", "x14", "x14", "x4"); b.emit("EOR", "x15", "x15", "x5"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_rv_next")
    b.emit("LDP", "x14", "x15", "x16", 16); b.emit("LDP", "x8", "x17", "x1", 16)
    b.emit("EOR", "x14", "x14", "x8"); b.emit("EOR", "x15", "x15", "x17"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_rv_next")
    b.emit("LDP", "x14", "x15", "x16", 32); b.emit("LDR", "x8", "x1", 32)
    b.emit("EOR", "x14", "x14", "x8"); b.emit("EOR", "x15", "x15", "x6"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_rv_next")
    b.emit("MOVZ", "x14", 2, 0); b.emit("ORR", "x9", "x9", "x14"); b.emit("STR", "x11", "x0", 624)
    b.emit("B", "L_ring_after_v")
    b.label("L_rv_next")
    b.emit("ADD_I", "x11", "x11", 1); b.emit("CMP", "x11", "x12"); b.emit("B.LS", "L_rv_loop")
    b.label("L_ring_after_v")

    # 6b. Write full 381-bit ring16_full[ring_wr_idx] (16 slots x 160 B -> preserves all 8 prior lags intact!) + prev_K[0..5]
    b.emit("LDR", "x10", "x0", 608)
    b.emit("LSL_I", "x11", "x10", 7); b.emit("LSL_I", "x12", "x10", 5); b.emit("ADD", "x11", "x11", "x12")
    b.emit("ADD_I", "x16", "x0", 776); b.emit("ADD", "x16", "x16", "x11")
    b.emit("LDP", "x11", "x12", "x1", 16); b.emit("LDR", "x13", "x1", 32)
    b.emit("STP", "x4", "x5", "x0", 176); b.emit("STP", "x11", "x12", "x0", 192); b.emit("STP", "x13", "x6", "x0", 208)
    b.emit("STP", "x4", "x5", "x16", 0); b.emit("STP", "x11", "x12", "x16", 16); b.emit("STP", "x13", "x6", "x16", 32)
    for hi in range(6):
        b.emit("LDP", "x14", "x15", "x0", 16 * hi); b.emit("STP", "x14", "x15", "x16", 48 + 16 * hi)
    b.emit("LDR", "x14", "x0", 600); b.emit("LDR", "x15", "x0", 224)
    b.emit("STP", "x14", "x15", "x16", 144)
    b.emit("ADD_I", "x10", "x10", 1); b.emit("MOVZ", "x14", 15, 0); b.emit("AND", "x10", "x10", "x14")
    b.emit("STR", "x10", "x0", 608)

    # 7. Exact 12-tier geometric overwrite + EVERY-STEP compare + full 381-bit pre-overwrite verify (bit 4 = 16)
    b.emit("ADD_I", "x16", "x0", 432)
    b.emit("LDR", "x10", "x0", 224); b.emit("LDR", "x11", "x0", 352)
    b.emit("ORR", "x12", "x10", "x11"); b.emit("CBZ", "x12", "L_tier_upd")
    b.emit("MOVZ", "x17", 16, 0)
    for pair_i in range(6):
        b.emit("LDP", "x12", "x13", "x16", 16 * pair_i)
        b.emit("CMP", "x4", "x12"); b.emit("CSEL", "x15", "x17", "xzr", "EQ"); b.emit("ORR", "x9", "x9", "x15")
        b.emit("CMP", "x4", "x13"); b.emit("CSEL", "x15", "x17", "xzr", "EQ"); b.emit("ORR", "x9", "x9", "x15")

    # 7a. Cold full 381-bit tier verification (runs STRICTLY BEFORE L_tier_upd overwrites any tier_full[ti]!)
    #     Hot path when no K[0] match: 2 Ir (AND + CBZ). Rejects 64-bit false positives even at s_det = P_k!
    b.emit("AND", "x14", "x9", "x17"); b.emit("CBZ", "x14", "L_tier_upd")
    b.emit("EOR", "x9", "x9", "x17")
    b.emit("ADD_I", "x17", "x0", 3336); b.emit("MOVZ", "x12", 12, 0)
    b.label("L_tv_loop")
    b.emit("LDP", "x14", "x15", "x17", 0)
    b.emit("EOR", "x14", "x14", "x4"); b.emit("EOR", "x15", "x15", "x5"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_tv_next")
    b.emit("LDP", "x14", "x15", "x17", 16); b.emit("LDP", "x8", "x13", "x1", 16)
    b.emit("EOR", "x14", "x14", "x8"); b.emit("EOR", "x15", "x15", "x13"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_tv_next")
    b.emit("LDP", "x14", "x15", "x17", 32); b.emit("LDR", "x8", "x1", 32)
    b.emit("EOR", "x14", "x14", "x8"); b.emit("EOR", "x15", "x15", "x6"); b.emit("ORR", "x14", "x14", "x15")
    b.emit("CBNZ", "x14", "L_tv_next")
    b.emit("MOVZ", "x15", 16, 0); b.emit("ORR", "x9", "x9", "x15"); b.emit("B", "L_tier_upd")
    b.label("L_tv_next")
    b.emit("ADD_I", "x17", "x17", 48); b.emit("SUB_I", "x12", "x12", 1); b.emit("CBNZ", "x12", "L_tv_loop")

    b.label("L_tier_upd")
    tier_bits = (4, 6, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35)
    b.emit("LSL_I", "x12", "x10", 64 - tier_bits[0]); b.emit("CBNZ", "x12", "L_tier_inc")
    b.emit("LDP", "x13", "x14", "x1", 16); b.emit("LDR", "x15", "x1", 32)
    b.emit("ADD_I", "x17", "x0", 3336)
    for ti, mb in enumerate(tier_bits):
        if ti > 0:
            b.emit("LSL_I", "x12", "x10", 64 - mb); b.emit("CBNZ", "x12", "L_tier_inc")
        b.emit("STR", "x4", "x16", 8 * ti)
        b.emit("STP", "x4", "x5", "x17", 0); b.emit("STP", "x13", "x14", "x17", 16); b.emit("STP", "x15", "x6", "x17", 32)
        if ti + 1 < len(tier_bits):
            b.emit("ADD_I", "x17", "x17", 48)

    b.label("L_tier_inc")
    b.emit("ADDS_I", "x10", "x10", 1); b.emit("ADC", "x11", "x11", "xzr")
    b.emit("STR", "x10", "x0", 224); b.emit("STR", "x11", "x0", 352)
    b.emit("LDR", "x10", "x0", 328)  # reload r_sel for L_hex_apply

    # 8/9. Save 8-word undo_rec, update hex vector, compute total_norm, set FLUSH_13 (bit 5 = 32), store out_flags
    b.label("L_hex_apply")
    b.emit("MOVZ", "x12", 12, 0); b.emit("SUB", "x12", "x12", "x7")
    b.emit("CMP_I", "x7", 0); b.emit("CSEL", "x12", "xzr", "x12", "EQ")
    b.emit("MOVZ", "x13", 1, 0); b.emit("AND", "x13", "x12", "x13")
    b.emit("LSL_I", "x14", "x10", 1); b.emit("ADD", "x14", "x14", "x13")
    b.emit("LSR_I", "x15", "x12", 1)

    b.emit("MOVZ", "x16", 6912, 0); b.emit("ADD", "x16", "x2", "x16")
    b.emit("LSL_I", "x15", "x15", 4); b.emit("ADD", "x16", "x16", "x15")
    b.emit("LDP", "x15", "x16", "x16", 0)

    b.emit("LSL_I", "x11", "x14", 4); b.emit("ADD", "x11", "x0", "x11")
    b.emit("LDP", "x12", "x13", "x11", 0)

    b.emit("LSL_I", "x8", "x14", 3); b.emit("ADD_I", "x6", "x0", 96); b.emit("ADD", "x8", "x6", "x8")
    b.emit("LDR", "x3", "x8", 0)
    b.emit("LDR", "x4", "x0", 144); b.emit("LDR", "x5", "x0", 168)
    b.emit("ADD_I", "x6", "x0", 528)
    b.emit("STP", "x14", "x12", "x6", 0)     # undo_h, undo_a
    b.emit("STP", "x13", "x3", "x6", 16)     # undo_b, undo_hv
    b.emit("STP", "x4", "x5", "x6", 32)      # undo_norm, undo_flip
    b.emit("STP", "x10", "x7", "x6", 48)     # undo_r_sel, undo_j_canon

    b.emit("ADD", "x12", "x12", "x15"); b.emit("ADD", "x13", "x13", "x16")
    b.emit("STP", "x12", "x13", "x11", 0)

    b.emit("ADD_I", "x12", "x12", 13); b.emit("LSL_I", "x12", "x12", 5)
    b.emit("ADD_I", "x13", "x13", 13); b.emit("ADD", "x12", "x12", "x13")
    b.emit("LSL_I", "x12", "x12", 3); b.emit("ADD", "x12", "x2", "x12"); b.emit("LDR", "x15", "x12", 0)

    b.emit("STR", "x15", "x8", 0)
    b.emit("MOVZ", "x17", 0xff, 0); b.emit("AND", "x13", "x3", "x17"); b.emit("AND", "x15", "x15", "x17")
    b.emit("ADD", "x3", "x4", "x15"); b.emit("SUB", "x3", "x3", "x13")
    b.emit("STR", "x3", "x0", 144)
    b.emit("CMP_I", "x3", d_max); b.emit("MOVZ", "x16", 32, 0)
    b.emit("CSEL", "x16", "x16", "xzr", "HS"); b.emit("ORR", "x9", "x9", "x16"); b.emit("STR", "x9", "x0", 320)

    # 10. Bijective pi^6-quotient ranking of Z[zeta_6]^6 + exact out_byte_off
    b.emit("MOV", "x4", "xzr"); b.emit("MOV", "x5", "xzr"); b.emit("CBZ", "x3", "L_hex_done")
    b.emit("MOV", "x6", "xzr"); b.emit("MOVZ", "x7", 6, 0)
    b.emit("ADD_I", "x8", "x0", 96); b.emit("MOVZ", "x12", 0xff, 0)

    b.label("L_hex_loop")
    b.emit("LDR", "x11", "x8", 0); b.emit("ADD_I", "x8", "x8", 8)
    b.emit("AND", "x13", "x11", "x12"); b.emit("LSR_I", "x14", "x11", 8)
    b.emit("CBNZ", "x6", "L_after_first"); b.emit("CBZ", "x13", "L_hex_next")
    b.emit("MOVZ", "x6", 1, 0)
    b.emit("ADD", "x15", "x13", "x13"); b.emit("ADD", "x15", "x15", "x13")
    b.emit("SUBS", "x16", "x14", "x15"); b.emit("CSEL", "x14", "x16", "x14", "HS")
    b.emit("MOVZ", "x16", 1, 0); b.emit("CSEL", "x5", "x16", "xzr", "HS")
    b.emit("MOVZ", "x15", 22240, 0); b.emit("ADD", "x15", "x2", "x15")
    b.emit("SUB_I", "x16", "x7", 1); b.emit("LSL_I", "x17", "x16", 11); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LSL_I", "x17", "x3", 7); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LSL_I", "x17", "x13", 3); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LDR", "x15", "x15", 0); b.emit("ADD", "x4", "x4", "x15"); b.emit("B", "L_add_idx_W")

    b.label("L_after_first")
    b.emit("CBZ", "x5", "L_no_flip"); b.emit("CBZ", "x13", "L_no_flip")
    b.emit("ADD", "x15", "x13", "x13"); b.emit("ADD", "x15", "x15", "x13")
    b.emit("ADD", "x16", "x14", "x15"); b.emit("SUBS", "x17", "x14", "x15")
    b.emit("CSEL", "x14", "x17", "x16", "HS")
    b.label("L_no_flip")
    b.emit("MOVZ", "x15", 7904, 0); b.emit("ADD", "x15", "x2", "x15")
    b.emit("SUB_I", "x16", "x7", 1); b.emit("LSL_I", "x17", "x16", 11); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LSL_I", "x17", "x3", 7); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LSL_I", "x17", "x13", 3); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LDR", "x15", "x15", 0); b.emit("ADD", "x4", "x4", "x15")

    b.label("L_add_idx_W")
    b.emit("SUB", "x3", "x3", "x13")
    b.emit("MOVZ", "x15", 7008, 0); b.emit("ADD", "x15", "x2", "x15")
    b.emit("LSL_I", "x17", "x16", 7); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LSL_I", "x17", "x3", 3); b.emit("ADD", "x15", "x15", "x17")
    b.emit("LDR", "x15", "x15", 0); b.emit("MUL", "x15", "x14", "x15")
    b.emit("ADD", "x4", "x4", "x15"); b.emit("CBZ", "x3", "L_hex_done")

    b.label("L_hex_next")
    b.emit("SUB_I", "x7", "x7", 1); b.emit("CBNZ", "x7", "L_hex_loop")

    b.label("L_hex_done")
    b.emit("STP", "x4", "x5", "x0", 304); b.emit("STR", "x5", "x0", 168)
    b.emit("MOVZ", "x11", 672, 0); b.emit("MOVZ", "x12", 1584, 0); b.emit("MOVZ", "x13", 32, 0)
    b.emit("AND", "x13", "x9", "x13"); b.emit("CMP_I", "x13", 0)
    b.emit("CSEL", "x11", "x11", "x12", "EQ")
    b.emit("MUL", "x11", "x4", "x11")
    b.emit("LDR", "x14", "x0", 144)           # exact total_norm L in 0..13
    b.emit("MOVZ", "x15", 34528, 0); b.emit("ADD", "x15", "x2", "x15")
    b.emit("LSL_I", "x14", "x14", 3); b.emit("ADD", "x15", "x15", "x14")
    b.emit("LDR", "x15", "x15", 0)            # ShellByteOff[L] (global flat-table base for L=1..12; 0 for L=0,13)
    b.emit("ADD", "x11", "x11", "x15")        # exact global byte offset in lazy_tbl (L=1..12) or flush_tbl (L=13)
    b.emit("STR", "x11", "x0", 616)
    b.emit("RET")
    return b

# ---------------------------------------------------------------------------
# KERNEL 6: exp_update_kernel (<= 970 Ir at norm 13, 4-limb (a, b) mod r)
# ---------------------------------------------------------------------------
def build_exp_update_kernel():
    b = AsmBuilder("exp_update_kernel")
    b.emit("SUB_I", "sp", "sp", 48)
    b.emit("STP", "x19", "x20", "sp", 0)
    b.emit("STP", "x21", "x22", "sp", 16)
    b.emit("STP", "x0", "x3", "sp", 32)

    r_r = ["x4", "x5", "x6", "x7"]
    a_r = ["x8", "x9", "x10", "x11"]
    b_r = ["x12", "x13", "x14", "x15"]
    t_r = ["x19", "x20", "x21", "x22"]

    b.emit("LDP", r_r[0], r_r[1], "x2", 0); b.emit("LDP", r_r[2], r_r[3], "x2", 16)
    b.emit("LDP", a_r[0], a_r[1], "x0", 0); b.emit("LDP", a_r[2], a_r[3], "x0", 16)
    b.emit("LDP", b_r[0], b_r[1], "x0", 32); b.emit("LDP", b_r[2], b_r[3], "x0", 48)
    b.emit("ADD_I", "x2", "x2", 32); b.emit("MOVZ", "x16", 12, 0)

    def add4_modr(acc, ptr_r, off):
        b.emit("LDP", t_r[0], t_r[1], ptr_r, off); b.emit("LDP", t_r[2], t_r[3], ptr_r, off + 16)
        b.emit("ADDS", acc[0], acc[0], t_r[0]); b.emit("ADCS", acc[1], acc[1], t_r[1])
        b.emit("ADCS", acc[2], acc[2], t_r[2]); b.emit("ADC", acc[3], acc[3], t_r[3])
        b.emit("SUBS", t_r[0], acc[0], r_r[0]); b.emit("SBCS", t_r[1], acc[1], r_r[1])
        b.emit("SBCS", t_r[2], acc[2], r_r[2]); b.emit("SBCS", t_r[3], acc[3], r_r[3])
        for i in range(4): b.emit("CSEL", acc[i], t_r[i], acc[i], "HS")

    b.label("L_exp_outer")
    b.emit("LDR", "x17", "x1", 0); b.emit("ADD_I", "x1", "x1", 8); b.emit("CBZ", "x17", "L_exp_next")
    b.emit("LSR_I", "x0", "x17", 63); b.emit("SUB", "x3", "xzr", "x17")
    b.emit("CMP_I", "x0", 0); b.emit("CSEL", "x17", "x17", "x3", "EQ")
    b.emit("ADD_I", "x3", "x2", 64); b.emit("CSEL", "x0", "x2", "x3", "EQ")

    b.label("L_exp_inner")
    add4_modr(a_r, "x0", 0); add4_modr(b_r, "x0", 32)
    b.emit("SUB_I", "x17", "x17", 1); b.emit("CBNZ", "x17", "L_exp_inner")

    b.label("L_exp_next")
    b.emit("ADD_I", "x2", "x2", 128); b.emit("SUB_I", "x16", "x16", 1); b.emit("CBNZ", "x16", "L_exp_outer")

    b.emit("LDP", "x0", "x3", "sp", 32); b.emit("CBZ", "x3", "L_exp_store")
    for acc in (a_r, b_r):
        b.emit("ORR", "x16", acc[0], acc[1]); b.emit("ORR", "x17", acc[2], acc[3])
        b.emit("ORR", "x16", "x16", "x17")
        b.emit("SUBS", t_r[0], r_r[0], acc[0]); b.emit("SBCS", t_r[1], r_r[1], acc[1])
        b.emit("SBCS", t_r[2], r_r[2], acc[2]); b.emit("SBC", t_r[3], r_r[3], acc[3])
        b.emit("CMP_I", "x16", 0)
        for i in range(4): b.emit("CSEL", acc[i], "xzr", t_r[i], "EQ")

    b.label("L_exp_store")
    b.emit("STP", a_r[0], a_r[1], "x0", 0); b.emit("STP", a_r[2], a_r[3], "x0", 16)
    b.emit("STP", b_r[0], b_r[1], "x0", 32); b.emit("STP", b_r[2], b_r[3], "x0", 48)
    b.emit("LDP", "x19", "x20", "sp", 0); b.emit("LDP", "x21", "x22", "sp", 16)
    b.emit("ADD_I", "sp", "sp", 48); b.emit("RET")
    return b

# ---------------------------------------------------------------------------
# KERNEL 7: fp12_conj_kernel (constant-time pi^6 conjugation for flip=1 flush)
# ---------------------------------------------------------------------------
def build_fp12_conj_kernel():
    b = AsmBuilder("fp12_conj_kernel")
    b.emit("SUB_I", "sp", "sp", 48)
    b.emit("STP", "x19", "x20", "sp", 0)
    b.emit("STP", "x21", "x22", "sp", 16)
    b.emit("STP", "x23", "x24", "sp", 32)

    p_r = ["x3", "x4", "x5", "x6", "x7", "x8"]
    a_r = ["x9", "x10", "x11", "x12", "x13", "x14"]
    t_r = ["x19", "x20", "x21", "x22", "x23", "x24"]
    emit_load6(b, p_r, "x1", 0)

    # Copy even Fp2 slots c0 (0..95), c2 (192..287), c4 (384..479)
    for base_off in (0, 192, 384):
        for s_off in range(0, 96, 16):
            b.emit("LDP", "x15", "x16", "x0", base_off + s_off)
            b.emit("STP", "x15", "x16", "x2", base_off + s_off)

    # Negate odd Fp2 slots c1 (96..191), c3 (288..383), c5 (480..575) mod p
    def emit_neg6(src, dst, off):
        emit_load6(b, a_r, src, off)
        b.emit("ORR", "x15", a_r[0], a_r[1]); b.emit("ORR", "x16", a_r[2], a_r[3])
        b.emit("ORR", "x15", "x15", "x16"); b.emit("ORR", "x16", a_r[4], a_r[5]); b.emit("ORR", "x15", "x15", "x16")
        b.emit("SUBS", t_r[0], p_r[0], a_r[0])
        for i in range(1, 5): b.emit("SBCS", t_r[i], p_r[i], a_r[i])
        b.emit("SBC", t_r[5], p_r[5], a_r[5])
        b.emit("CMP_I", "x15", 0)
        for i in range(6): b.emit("CSEL", a_r[i], "xzr", t_r[i], "EQ")
        emit_store6(b, a_r, dst, off)

    for off in (96, 144, 288, 336):
        emit_neg6("x0", "x2", off)
    b.emit("ADD_I", "x0", "x0", 480); b.emit("ADD_I", "x2", "x2", 480)
    emit_neg6("x0", "x2", 0); emit_neg6("x0", "x2", 48)

    b.emit("LDP", "x19", "x20", "sp", 0)
    b.emit("LDP", "x21", "x22", "sp", 16)
    b.emit("LDP", "x23", "x24", "sp", 32)
    b.emit("ADD_I", "sp", "sp", 48); b.emit("RET")
    return b

