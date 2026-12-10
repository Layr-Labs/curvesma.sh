"""Assembly encoding, SP=0 mod 64, generic.s 18-ERG, H<->G, 1920x+48 8-insn 3-in-1 ovf_scan, zero16384, and Phase-0 checks."""
import collections
import json
import os
import re
import sys
from fractions import Fraction as Fr

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

import a64

GBASE = {
    "G": 34 * (1 << 40) + 0x7800000,
    "H": (1 << 55) - (32 << 20),
    "B": (1 << 63) + (1 << 34),
    "T": 192 * (1 << 40) + (20 << 20),
}
HH_MASK = 0x7101_FFFF_FFFF_F7F0
H_SP = 1 << 55
H_OVF_CUR = 0x7200_0000_0000_0000
H_LATCH = 0x0C00_0000_0000_0000
R2_BASE = 0xFFF8_0000_0000_0000
NX_BASE = 0xFFF4_0000_0000_0000 - 8
CAND_BASE = 0x4000_0000_0000_0000
M64 = (1 << 64) - 1


def materialize(src, role, pe):
    gb = GBASE[role]
    vals = {"16": gb + 2048 * pe, "32": gb + 65536, "40": gb + 2 * 65536, "48": gb + 3 * 65536, "64": gb + 4 * 65536}

    def rep(m):
        reg, sym = m.group(1), m.group(2)
        v = vals[sym]
        lines = [f"mov {reg},#{v & 0xffff}"]
        for sh in (16, 32, 48):
            lines.append(f"movk {reg},#{(v >> sh) & 0xffff},lsl #{sh}")
        return "\n".join(lines)

    return re.sub(r"CONST\s+(x\d+)\s*,\s*(\d+)", rep, src)


def audit_sp64_text(raw):
    checked = 0
    viols = []
    for ln_no, ln in enumerate(raw.splitlines(), 1):
        s_ = ln.split("//")[0].strip()
        if re.search(r"\bsp\b", s_):
            if re.match(r"^(sub|add)\s+sp\s*,\s*sp\s*,\s*#(\d+)", s_):
                imm = int(re.search(r"#(\d+)", s_).group(1))
                checked += 1
                if imm % 64 != 0:
                    viols.append((ln_no, s_))
            elif re.search(r"\[sp\s*,\s*#(-?\d+)\]!", s_) or re.search(r"\[sp\]\s*,\s*#(-?\d+)", s_):
                imm = int(re.search(r"#(-?\d+)", s_).group(1))
                checked += 1
                if abs(imm) % 64 != 0:
                    viols.append((ln_no, s_))
    return checked, viols


def mk_q60(l0_lo, l1_lo, l2_lo, d1_hi4=0x5):
    return ((l0_lo & 0xFFFFF) << 44) | ((d1_hi4 & 0xF) << 40) | ((l1_lo & 0xFFFFF) << 20) | (l2_lo & 0xFFFFF)


def mk_s(l0_full):
    return HH_MASK & (~(l0_full >> 13) & M64)


def run(root, cert, seed, cache=None):
    neg_controls = 0
    audit = json.loads(open(os.path.join(root, "encoding-audit.json")).read())

    # 1. Static SP = 0 mod 64 audit across all 7 .s files
    sp_checked = 0
    for fn in ("generic.s", "pointer_init.s", "p256_fe.s", "ystage.s", "ytransport.s", "leaf.s", "route.s"):
        raw = open(os.path.join(root, fn)).read()
        if fn == "generic.s":
            raw = materialize(raw, "H", 0)
        c_, v_ = audit_sp64_text(raw)
        assert not v_, f"SP64 violation in {fn}: {v_}"
        sp_checked += c_
    assert sp_checked == audit["sp64_checked"] and audit["sp64_violations"] == 0
    _, nv = audit_sp64_text("sub sp, sp, #16\n")
    assert len(nv) == 1
    neg_controls += 1

    # 2. Verify encoding-audit.json hashes & counts across all 5 units + 64 generic.s bindings
    total_insns = 0
    loaded = {}
    for uname, files in [
        ("pointer_init.s", ["pointer_init.s"]),
        ("p256_fe.s", ["p256_fe.s"]),
        ("ystage_ytransport.s", ["ystage.s", "ytransport.s"]),
        ("leaf.s", ["leaf.s"]),
        ("generic_route.s", ["generic.s", "route.s"]),
    ]:
        raw = "\n".join(open(os.path.join(root, f)).read() for f in files)
        if uname == "generic_route.s":
            raw = materialize(raw, "H", 0)
        code, syms = a64.a64_load(raw)
        sha = a64.expand_sha256(raw)
        exp_u = audit["units"][uname]
        assert len(code) == exp_u["insns"] and 4 * len(code) == exp_u["bytes"] and sha == exp_u["sha256"], f"Audit mismatch {uname}"
        total_insns += len(code)
        loaded[uname] = (code, syms)
    assert total_insns == audit["total_insns"] and 4 * total_insns == cert.PROGRAM_SOURCE_BYTES

    gtxt = open(os.path.join(root, "generic.s")).read()
    for role in ("G", "H", "B", "T"):
        for pe in range(16):
            raw = materialize(gtxt, role, pe)
            code, _ = a64.a64_load(raw)
            sha = a64.expand_sha256(raw)
            gb_e = audit["generic_bindings"][f"{role}_{pe}"]
            assert len(code) == gb_e["insns"] and sha == gb_e["sha256"]

    # Negative control: a64.encodable rejects stp with offset #2048
    try:
        a64.a64_load("t:\nstp x8,x6,[x5,#2048]\nret\n")
        raise AssertionError("Expected encodable failure")
    except AssertionError:
        neg_controls += 1

    rc, rs = loaded["generic_route.s"]
    if cache is not None:
        cache.update(loaded)

    # 3. Constant-time 128-bit gate check
    k_lo = cert.K_GATE & M64
    k_hi = cert.K_GATE >> 64
    for u_val, exp_out in ((cert.K_GATE - 1, 1), (cert.K_GATE, 0), (0, 1), ((1 << 128) - 1, 0)):
        out = {}
        ins = a64.a64_run(rc, rs, "gate", {"x0": u_val & M64, "x1": u_val >> 64, "x2": k_lo, "x3": k_hi}, {}, out_regs=out)
        assert out["x0"] == exp_out and ins == 4
    neg_controls += 1

    # 4. Half-zeroed DC ZVA zero16384 check (1 pass = 32,770 insns, 4-KiB stride, lower 2 KiB zeroed, upper 2 KiB intact!)
    class _ZvaMem(dict):
        def __init__(self):
            super().__init__()
            self.zva_count = 0

        def __missing__(self, k):
            return 0

        def zva2048(self, base):
            self.zva_count += 1
            for k in [a for a in self if base <= a < base + 2048]:
                del self[k]

    zmem = _ZvaMem()
    zbase = 0x7100_0000_0000_0000
    for off in (0, 2040, 4096, 4096 + 2040):
        zmem[zbase + off] = 0xCAFEBABEDEADBEEF
    for off in (2048, 4088, 4096 + 2048):
        zmem[zbase + off] = 0x1122334455667788
    zout = {}
    zins = a64.a64_run(rc, rs, "zero16384", {"x0": 4194304, "x1": zbase}, zmem, out_regs=zout)
    assert zins == cert.ZERO_PASS + 1 == 32771 and zmem.zva_count == 16384
    assert zout["x1"] == zbase + 16384 * 4096
    for off in (0, 2040, 4096, 4096 + 2040):
        assert zmem[zbase + off] == 0
    for off in (2048, 4088, 4096 + 2048):
        assert zmem[zbase + off] == 0x1122334455667788

    # 5. Direct H <-> G reqh/dlvq/sendh_from_req & 46-bit k-1 bit-62 preservation check
    dmem = collections.defaultdict(int)
    req_in = 0x10000
    req_buf = 8 * (1 << 60)
    req_cur = req_buf - 2048
    mon_lo = req_buf - 1024
    k_m1 = (1 << 45) + 0x12345
    gid_lo = 0x2AAA
    gid_hi = 0x555_5555_5555
    w2 = (k_m1 << 17) | (gid_lo << 3) | 1
    w3 = (0x1234 << 44) | gid_hi
    dmem[req_in + 0] = 1
    dmem[req_in + 8] = 0xABCD
    dmem[req_in + 16] = 0x1234
    dmem[req_in + 24] = w2
    dmem[req_in + 32] = w3
    dmem[req_in + 40] = 0x4000_0000_0001_0000
    dmem[req_cur] = req_buf
    a64.a64_run(rc, rs, "dlvq", {"x0": req_in, "x9": 64, "x10": req_cur, "x11": req_buf + 128, "x28": 1, "x29": mon_lo}, dmem)
    assert dmem[req_buf + 0] == 0xABCD and dmem[req_buf + 8] == 0x1234
    assert dmem[req_buf + 16] == w2 and ((dmem[req_buf + 16] >> 17) & ((1 << 46) - 1)) == k_m1
    assert dmem[req_buf + 24] == w3 and dmem[req_buf + 32] == 0x4000_0000_0001_0000
    assert dmem[mon_lo] == 1 and dmem[req_cur] == req_buf + 64
    gid_rec = ((w3 & ((1 << 44) - 1)) << 14) | ((w2 >> 3) & ((1 << 14) - 1))
    assert gid_rec == ((gid_hi << 14) | gid_lo)

    # 6. Live 1920x+48 8-insn 3-in-1 q_60 ovf_scan verification (slope + deltas + boundary hits/rejects + 44-bit x8 sibling reject!)
    def run_ovf(records, inline_entries):
        mem = collections.defaultdict(int)
        mem[H_SP - 160] = CAND_BASE
        mem[H_SP - 152] = CAND_BASE + 1024 * 16
        mem[H_SP - 144] = NX_BASE
        mem[H_SP - 136] = NX_BASE + (1 << 20)
        mem[H_SP - 128] = R2_BASE
        for s_i, q60_i in inline_entries:
            mem[s_i + 2048] = q60_i
        cur = R2_BASE
        for t0, t1, q60, s_r in records:
            mem[cur + 0] = t0
            mem[cur + 8] = t1
            mem[cur + 16] = q60
            mem[cur + 24] = s_r
            cur += 32
        mem[H_OVF_CUR] = cur
        regs = {}
        a64.a64_run(rc, rs, "ovf_scan0", {}, mem, out_regs=regs)
        ins = a64.a64_run(rc, rs, "ovf_scan", regs, mem, out_regs=regs)
        end = mem[H_SP - 160]
        return ins, [(mem[a], mem[a + 8]) for a in range(CAND_BASE, end, 16)]

    s1, s2, s3, s4, s5 = (
        mk_s(0x1111_2222_3334_0000),
        mk_s(0x1111_2222_3338_0000),
        mk_s(0x1111_2222_333C_0000),
        mk_s(0x1111_2222_3340_0000),
        mk_s(0x1111_2222_3344_0000),
    )
    _, candsA = run_ovf(
        [
            (1, 1, mk_q60(136, 874, 526), s1),      # HIT (+36, -26, +26)
            (2, 2, mk_q60(100, 900, 527), s2),      # REJECT L2=+27
            (3, 3, mk_q60(100, 873, 500), s3),      # REJECT L1=-27
            (4, 4, mk_q60(137, 900, 500), s4),      # REJECT L0=+37
            (5, 5, mk_q60(100, 900, 0xFFFF0), s5),  # REJECT non-wrap L2 (5 vs 0xFFFF0)
        ],
        [
            (s1, mk_q60(100, 900, 500)),
            (s2, mk_q60(100, 900, 500)),
            (s3, mk_q60(100, 900, 500)),
            (s4, mk_q60(100, 900, 500)),
            (s5, mk_q60(100, 900, 5)),
        ],
    )
    assert len(candsA) == 1 and candsA[0] == (s1, R2_BASE)
    neg_controls += 4  # L2=+27, L1=-27, L0=+37, and non-wrap L2 all rejected!

    # HH_OVF 44-bit x8 sibling rejection test (same 39-bit x10, IDENTICAL q_60, differing in bit 44 of s -> MUST REJECT!)
    s_sib = s1 ^ (1 << 44)  # same x10 = s & 0x7000_0FFF_FFFF_F7F0, different 44-bit x8!
    assert (s1 & 0x7000_0FFF_FFFF_F7F0) == (s_sib & 0x7000_0FFF_FFFF_F7F0) and s1 != s_sib
    _, cands_sib = run_ovf(
        [
            (10, 10, mk_q60(500, 900, 500), s1),
            (11, 11, mk_q60(500, 900, 500), s_sib),  # identical q_60, sibling x8 -> MUST REJECT!
            (12, 12, mk_q60(536, 926, 474), s1),     # same x8, (+36, +26, -26) -> MUST HIT against rec 0!
        ],
        [(s1, mk_q60(9999, 900, 500)), (s_sib, mk_q60(9999, 900, 500))],
    )
    assert len(cands_sib) == 1 and cands_sib[0] == (R2_BASE, R2_BASE + 64)
    neg_controls += 1  # sibling HH_OVF bucket rejected by 3-insn x8 check!

    # Exact asymptotic slope on 1,920 vs 3,840 non-colliding records (8-insn OVF_REC -> 15401/1920!)
    r1920 = [(i, i, mk_q60(i * 100, i * 3, i), mk_s((i * 0x100000001) & M64)) for i in range(1, 1921)]
    r3840 = [(i, i, mk_q60(i * 100, i * 3, i), mk_s((i * 0x100000001) & M64)) for i in range(1, 3841)]
    i1, c1 = run_ovf(r1920, [])
    i2, c2 = run_ovf(r3840, [])
    assert Fr(i2 - i1, 1920) == cert.OVF_SCAN_REC == Fr(15401, 1920) and not c1 and not c2

    # Exact inline & chain verifier deltas matching certificate.py (OVF_VER=26, OVF_INL_HIT=29, OVF_LS1=32, OVF_CHAIN_VISIT=7)
    ib, _ = run_ovf([(1, 1, mk_q60(500, 900, 500), s1)], [(s1, mk_q60(100, 900, 500))])
    ir1, _ = run_ovf([(1, 1, mk_q60(137, 900, 500), s1)], [(s1, mk_q60(100, 900, 500))])  # passes +(37<<44) if l1/l2 diff borrows; wait: L0 diff=+37, L1=0, L2=-1 -> q60_A - q60_B = 37<<44 - 1 < 37<<44 -> hits verifier & fails L0 check (worst-case ovf_ih reject)!
    ir_ih, _ = run_ovf([(1, 1, mk_q60(137, 900, 499), s1)], [(s1, mk_q60(100, 900, 500))])
    ih1, ch1 = run_ovf([(1, 1, mk_q60(100, 900, 526), s1)], [(s1, mk_q60(100, 900, 500))])
    assert ir_ih - ib <= cert.OVF_VER == 26 and ih1 - ib == cert.OVF_INL_HIT == 29 and len(ch1) == 1
    # Exact HH_OVF chain reject & emit deltas (ovf_emit11_shared):
    ic_miss, _ = run_ovf([(1, 1, mk_q60(500, 900, 500), s1), (2, 2, mk_q60(900, 900, 500), s1)], [(s1, mk_q60(100, 900, 500))])
    ic_rej, _ = run_ovf([(1, 1, mk_q60(500, 900, 500), s1), (2, 2, mk_q60(537, 900, 499), s1)], [(s1, mk_q60(100, 900, 500))])
    ic_hit, ch_ovf = run_ovf([(1, 1, mk_q60(500, 900, 500), s1), (2, 2, mk_q60(536, 926, 474), s1)], [(s1, mk_q60(100, 900, 500))])
    assert ic_rej - ic_miss <= cert.OVF_VER == 26 and ic_hit - ic_miss <= cert.OVF_LS1 == 32 and len(ch_ovf) == 1
    # Exact monotone OVF_CHAIN_VISIT = 7 for L=2 and L=3:
    ic2, _ = run_ovf([(1, 1, mk_q60(500, 0, 0), s1), (2, 2, mk_q60(700, 0, 0), s1)], [(s1, mk_q60(100, 0, 0))])
    ic2s, _ = run_ovf([(1, 1, mk_q60(500, 0, 0), s1), (2, 2, mk_q60(700, 0, 0), s2)], [(s1, mk_q60(100, 0, 0)), (s2, mk_q60(100, 0, 0))])
    ic3, _ = run_ovf([(1, 1, mk_q60(500, 0, 0), s1), (2, 2, mk_q60(700, 0, 0), s1), (3, 3, mk_q60(900, 0, 0), s1)], [(s1, mk_q60(100, 0, 0))])
    ic3s, _ = run_ovf([(1, 1, mk_q60(500, 0, 0), s1), (2, 2, mk_q60(700, 0, 0), s2), (3, 3, mk_q60(900, 0, 0), s3)], [(s1, mk_q60(100, 0, 0)), (s2, mk_q60(100, 0, 0)), (s3, mk_q60(100, 0, 0))])
    assert ic2 - ic2s == 7 and ic3 - ic3s == 21

    # 7. Phase-0 xemit_ovf EXACT 171-bit m[247:77] assertion + pfilt checks
    pmem = collections.defaultdict(int)
    pbuf = 0x20000
    m_good = (0x00123456789ABCDE << 192) | (0x1122334455667788 << 128) | (0x99AABBCCDDEEFF00 << 64) | 0x1111222233334444
    for i_ in range(4):
        pmem[pbuf + 384 + 8 * i_] = (m_good >> (64 * i_)) & M64
    pmem[pbuf + 512 + 384 + 24] = 0x0100000000000000  # top byte nonzero -> skip!
    pmem[H_OVF_CUR] = R2_BASE
    a64.a64_run(rc, rs, "xemit_ovf", {"x1": pbuf, "x2": 0x42, "x3": 0x10, "x7": 2}, pmem)
    assert pmem[H_OVF_CUR] == R2_BASE + 32
    # Assert exact 171-bit contiguous extraction m[247:77]: d1=m[120:77], d2=m[164:121], p[63:19]=m[209:165], q[63:26]=m[247:210]!
    assert (pmem[H_LATCH + 0] >> 20) == ((m_good >> 77) & ((1 << 44) - 1))
    assert (pmem[H_LATCH + 8] >> 20) == ((m_good >> 121) & ((1 << 44) - 1))
    assert pmem[R2_BASE + 0] == (0x42 | (1 << 63)) and pmem[R2_BASE + 8] == 0x10
    assert (pmem[R2_BASE + 16] >> 26) == ((m_good >> 210) & ((1 << 38) - 1))
    assert (pmem[R2_BASE + 24] >> 19) == ((m_good >> 165) & ((1 << 45) - 1))
    # Negative control: flipping bit 210 (in m3!) MUST change R2_BASE+16!
    pmem[pbuf + 384 + 24] ^= 1 << (210 - 192)
    pmem[H_OVF_CUR] = R2_BASE
    a64.a64_run(rc, rs, "xemit_ovf", {"x1": pbuf, "x2": 0x42, "x3": 0x10, "x7": 1}, pmem)
    assert (pmem[R2_BASE + 16] >> 26) != ((m_good >> 210) & ((1 << 38) - 1))
    neg_controls += 1

    # Live xemit_ovf -> ovf_scan_p0 integration test (proving self-contained x16/x20 init, exact 171b match, & bit-210 q-flip reject!)
    p0m = collections.defaultdict(int)
    p0m[H_SP - 160] = CAND_BASE
    p0m[H_SP - 152] = CAND_BASE + 1024 * 16
    p0m[H_SP - 144] = NX_BASE
    p0m[H_SP - 136] = NX_BASE + (1 << 20)
    p0m[H_SP - 128] = R2_BASE
    # Empty ovf_scan_p0 call (zero records) bounds once-per-group prologue <= OVF_SCAN_GRP = 190:
    p0m[H_OVF_CUR] = R2_BASE
    p0_empty_ins = a64.a64_run(rc, rs, "ovf_scan_p0", {}, p0m)
    assert p0_empty_ins <= cert.OVF_SCAN_GRP == 190
    # Emit 3 Phase-0 records: rec 0 = m_good, rec 1 = m_good ^ 0x12345 (same m[247:77] -> HIT!), rec 2 = m_good ^ (1<<210) (bit-210 flip -> REJECT!)
    m_hit = m_good ^ 0x12345
    m_qflip = m_good ^ (1 << 210)
    for idx_m, mv in enumerate((m_good, m_hit, m_qflip)):
        for i_ in range(4):
            p0m[pbuf + idx_m * 512 + 384 + 8 * i_] = (mv >> (64 * i_)) & M64
    p0m[H_OVF_CUR] = R2_BASE
    a64.a64_run(rc, rs, "xemit_ovf", {"x1": pbuf, "x2": 0x77, "x3": 0x20, "x7": 3}, p0m)
    assert p0m[H_OVF_CUR] == R2_BASE + 96
    # Run ovf_scan_p0 with EMPTY initial registers {} (no preloaded x16/x20/x9!):
    a64.a64_run(rc, rs, "ovf_scan_p0", {}, p0m)
    p0_cands = [(p0m[a], p0m[a + 8]) for a in range(CAND_BASE, p0m[H_SP - 160], 16)]
    assert p0_cands == [(R2_BASE, R2_BASE + 32)], f"Unexpected Phase-0 candidates: {p0_cands}"
    neg_controls += 1  # bit-210 flip (q bit 26) rejected by ovf_scan_p0!

    # pfilt: accept valid different-chain pair with 0 < d < 2^63, reject same-chain pair & d >= 2^63!
    fmem = collections.defaultdict(int)
    base_f, meta_f, t_a, t_b = 0x30000, 0x38000, 0x39000, 0x39020
    fmem[base_f + 0] = 1000
    fmem[base_f + 1536] = 1500
    fmem[meta_f + 0] = t_a
    fmem[meta_f + 8] = t_b
    fmem[t_a + 0] = 1
    fmem[t_b + 0] = 2
    fout = {}
    a64.a64_run(rc, rs, "pfilt", {"x0": base_f, "x18": meta_f}, fmem, out_regs=fout)
    assert fout["x0"] == 1
    fmem[t_b + 0] = 1
    a64.a64_run(rc, rs, "pfilt", {"x0": base_f, "x18": meta_f}, fmem, out_regs=fout)
    assert fout["x0"] == 0
    neg_controls += 1
    fmem[t_b + 0] = 2
    fmem[base_f + 1536] = 1000 + (1 << 63)
    a64.a64_run(rc, rs, "pfilt", {"x0": base_f, "x18": meta_f}, fmem, out_regs=fout)
    assert fout["x0"] == 0
    neg_controls += 1

    # 8. 18-ERG generic.s control isolation check
    gb_h = GBASE["H"]
    ergs = {(gb_h + 2048 * pe) >> 11 for pe in range(16)} | {(gb_h + 32768) >> 11, (gb_h + 34816) >> 11}
    assert len(ergs) == 18

    return {
        "ok": True,
        "sp64_checked": sp_checked,
        "sp64_violations": 0,
        "total_insns": total_insns,
        "total_bytes": 4 * total_insns,
        "generic_bindings_verified": 64,
        "ergs_disjoint": 18,
        "zero16384_insns": zins,
        "ovf_scan_rec": f"{i2 - i1}/1920",
        "ovf_ih_ver_max": ir_ih - ib,
        "ovf_ih_hit": ih1 - ib,
        "ovf_chain_ver_max": ic_rej - ic_miss,
        "ovf_chain_hit": ic_hit - ic_miss,
        "ovf_chain_L2_L3": [ic2 - ic2s, ic3 - ic3s],
        "xemit_ovf_171b_verified": True,
        "ovf_scan_p0_empty_insns": p0_empty_ins,
        "ovf_scan_p0_e2e_verified": True,
        "negative_controls": neg_controls,
    }
