"""Section 9 of experiment.py (ystage/yworker guards, direct H <-> G request/reply, Phase-0 pfilt/psel/ptick on 88-bit homes,
top bit-field/direct-home indices, CN boundary, encoding ranges, and tinit). Executed in experiment.py's namespace."""
ycmd_ctrl = (34 << 40) + 0x7600000 + 4096
ycmd_in = (34 << 40) + 0x7610000
cmem = dd(int)
cmem[ycmd_ctrl + 104] = 42; cmem[ycmd_ctrl + 8208] = 0; cmem[ycmd_ctrl + 24] = 1
cmem[ycmd_in + 0] = 5; cmem[ycmd_in + 8] = cert.Q1GD; cmem[ycmd_in + 16] = 42
cmem[ycmd_in + 32] = 1 << 58; cmem[ycmd_in + 40] = 0
for w in range(8): cmem[ycmd_in + 64 + 8 * w] = 0x5500 + w
CN_LS64 = ([(ycmd_in, ycmd_in + 256)], [(84 << 40, (84 << 40) + 64 * cert.Q1GD)])
rc = {"sp": (34 << 40) + 0x7000000, "x30": SNT}
a64.a64_run(code_ys, lbl_ys, "ycmd_gen", rc, cmem, ls64=CN_LS64, out_regs=rc)
cn_last = (84 << 40) + (cert.Q1GD - 1) * 64
assert all(cmem[cn_last + 8 * w] == 0x5500 + w for w in range(8))
cmem[ycmd_ctrl + 24] = 1; cmem[ycmd_in + 8] = (1 << 44) + 1
ycmd_over_trapped = False
try:
    a64.a64_run(code_ys, lbl_ys, "ycmd_gen", {"sp": (34 << 40) + 0x7000000, "x30": SNT}, cmem, ls64=CN_LS64)
except AssertionError as exc:
    ycmd_over_trapped = "UDF" in str(exc)
assert ycmd_over_trapped

bmem = dd(int)
for ok_g in (0, (1 << 58) - 1, 1 << 58):
    a64.a64_run(code_ys, lbl_ys, "yboot_g", {"x0": ok_g, "x1": 0, "x2": 0, "x3": 0, "x4": 0, "x5": 0, "x30": SNT}, bmem)
boot_g_rejects_bad = True
for bad_lo, bad_hi in (((1 << 58) + 1, 0), (0, 4)):
    trapped = False
    try:
        a64.a64_run(code_ys, lbl_ys, "yboot_g", {"x0": bad_lo, "x1": bad_hi, "x2": 0, "x3": 0, "x4": 0, "x5": 0, "x30": SNT}, bmem)
    except AssertionError as exc:
        trapped = "UDF" in str(exc)
    boot_g_rejects_bad &= trapped
assert boot_g_rejects_bad
# Verify obsolete Y_VIEW pre-zeroing helpers are completely removed from production kernels:
assert "yboot_yzero_n" not in lbl_ys and "yboot_yzero" not in lbl_ys
a64.a64_run(code_ys, lbl_ys, "yboot_bank", {"x0": (1 << 64) - 1, "x1": (1 << 4) - 1, "x30": SNT}, bmem)
boot_bank_rejects_2p58 = False
try:
    a64.a64_run(code_ys, lbl_ys, "yboot_bank", {"x0": 0, "x1": 1 << 4, "x30": SNT}, bmem)
except AssertionError as exc:
    boot_bank_rejects_2p58 = "UDF" in str(exc)
assert boot_bank_rejects_2p58
ybank_over_trapped = False
try:
    a64.a64_run(code_ys, lbl_ys, "ybank_sweep", {"x0": 1, "x1": 1, "x2": (1 << 31) + 1, "sp": (34 << 40) + 0x7000000, "x30": SNT}, bmem)
except AssertionError as exc:
    ybank_over_trapped = "UDF" in str(exc)
assert ybank_over_trapped

# Verify yworker_once kind 5 (Phase-0 mining) and kind 4 (yw_fin) complete with STATE+112 == 0 and STATE+168 == 0:
_p0_stub = "\n.text\nstub_mine_ok:\nmov x0,#0\nret\n"
_code_yw, _lbl_yw = a64.a64_load((K / "ystage.s").read_text() + "\n" + (K / "ytransport.s").read_text() + _p0_stub)
_ym_w = dd(int)
_cmd_s = (34 << 40) + 0x7600000
_cmd_w = _cmd_s + 4096
_drv_s = (34 << 40) + 0x7640000
_ack_w_dev = (_cmd_s, 16384, lambda off, v: _ym_w.__setitem__(_cmd_s + 16, 1) if off == 12288 else None)
_ym_w[_drv_s + 176] = _lbl_yw["stub_mine_ok"][0]
_ym_w[_drv_s + 112] = 0
_ym_w[_drv_s + 168] = 0
_ym_w[_cmd_w + 2048] = 5
_ym_w[_cmd_w + 112] = 1 << 58; _ym_w[_cmd_w + 120] = 0
_g34_ls = ([(34 << 40, 38 << 40)], [(34 << 40, 38 << 40)])
a64.a64_run(_code_yw, _lbl_yw, "yworker_once", {"sp": (34 << 40) + 0x7000000, "x30": SNT}, _ym_w, dev=_ack_w_dev, ls64=_g34_ls)
assert _ym_w[(34 << 40) + 0x7620000 + 0] == 6 and _ym_w[(34 << 40) + 0x7620000 + 24] == 0
_ym_w[_cmd_w + 2048] = 4
a64.a64_run(_code_yw, _lbl_yw, "yworker_once", {"sp": (34 << 40) + 0x7000000, "x30": SNT}, _ym_w, dev=_ack_w_dev, ls64=_g34_ls)
assert _ym_w[(34 << 40) + 0x7620000 + 0] == 6 and _ym_w[(34 << 40) + 0x7620000 + 24] == 0
nc_yworker_no_dead_callbacks = True

RT_SRC = (K / "route.s").read_text()
def rt_part(a, b):
    i = RT_SRC.index(a); return RT_SRC[i:RT_SRC.index(b, i)]
SEND_LOG = 0x10000
LOG_STUB = ("\n.text\ngeneric_send:\nstr x15,[sp,#-16]!\nmov x15,#0x10000\nldr x15,[x15]\n"
            + "".join("ldp x16,x17,[x0,#%d]\nstp x16,x17,[x15,#%d]\n" % (16 * i, 16 * i) for i in range(5))
            + "add x15,x15,#80\nmov x16,#0x10000\nstr x15,[x16]\nldr x15,[sp],#16\nret\n")
HP_MACROS = rt_part(".macro GENERIC_COMMIT", ".text") + rt_part(".macro REQPUT_P4", ".globl reqh")
def hp_prog(role, body): return a64.a64_load(materialize(HP_MACROS + "\n.text\n" + body + LOG_STUB, role=role))
code_hH, lbl_hH = hp_prog(2, rt_part(".globl reqh\n", ".globl sendh_from_req"))
code_hG, lbl_hG = hp_prog(0, rt_part(".globl dlvq\n", "// Direct H -> G") + rt_part(".globl sendh_from_req\n", "// Direct G -> H Phase-0"))
class M0(dict):
    def __missing__(self, a): return 0
def run_log(code, lbl, entry, regs, mem):
    mem[SEND_LOG] = SEND_LOG + 64
    c = a64.a64_run(code, lbl, entry, dict(regs, x30=SNT, sp=0x50000), mem)
    n = (mem[SEND_LOG] - SEND_LOG - 64) // 80
    return c, [[mem[SEND_LOG + 64 + 80 * f + 8 * w] for w in range(10)] for f in range(n)]
def region(role, name): return next((lo, hi) for nm, lo, hi in cert.ROLE_MAPS[role] if nm == name)

HCC_LO, HCC_HI = region("H", "H_HCC_CAND")
HCC_REPLY0 = HCC_LO + 0x105000 + 16 * cert.CAND_CAP
assert 0x105000 == (1 << 20) + 8 * 2048 + 4096 and HCC_REPLY0 + 32768 * cert.CAND_CAP == HCC_HI
REQ_LO, REQ_HI = region("G", "REQ_64B")
REQ_END = REQ_LO + 64 * cert.REQ_CAP

# 9a. Direct H <-> G request/reply end-to-end (no relay tier R):
#     reqh (ordinary, bit-0 occupancy tag preserving bit 61 = bit 43 of k-1) distinguishes inline HH_INLINE s_1
#     (bit 63 == 0: w3 at [s_1], w2 at s_0 = (s_1 & ~0x1ff0) + ((s_1 & 0xff0) >> 1)) from R2_OVERFLOW (bit 63 == 1:
#     (w2, w3) at [rec+0]), while reqh0 (Phase 0, bit-63 tag) reads R2_OVERFLOW directly; both decode 58-bit G_id,
#     send cmd=1 payload [1, H_lo, H_hi, w2, w3, reply_va] to G's dlvq (which stores [H_lo, H_hi, w2, w3, reply_va]
#     at REQ_64B), and sendh reads H_lo, H_hi, reply_va EXCLUSIVELY from the queued REQ_64B slot to send 480 32-B
#     reply words (15,360 B <= 16,384-B slot, MX=60) directly back to 88-bit home (H_lo, H_hi | (2<<24))!
H_ID_88 = (0xabcdef << 64) | 0x123456789abcdef0
H_LO_E, H_HI_E = H_ID_88 & M64, H_ID_88 >> 64
hm = M0(); LST, S0 = 0x60000, HCC_REPLY0
RU = bkt_to_s1(0x12345); RV = H_OVF_BUF_BASE + 64
hm[LST], hm[LST + 8] = RU, RV
w2_u = 1 | (5 << 3) | (7 << 8) | (1 << 61); w3_u = 1          # inline s_1: bit-0 tagged, k = 2^43 + 1 preserved in bit 61!
w2_v = 1 | (6 << 3) | (8 << 8);             w3_v = 2          # overflow R2_OVERFLOW: bit-0 tagged, k = 1!
hm[s1_to_s0(RU)], hm[RU] = w2_u, w3_u
hm[RV + 0], hm[RV + 8] = w2_v, w3_v
hm[BASES[2] + 24], hm[BASES[2] + 32] = H_LO_E, H_HI_E
_, rq = run_log(code_hH, lbl_hH, "reqh", {"x0": 0x30000, "x12": LST, "x9": 1, "x13": S0}, hm)
assert len(rq) == 2 and [f[2] for f in rq] == [1, 1]
assert [f[0:2] for f in rq] == [[(1 << 15) | (7 << 5) | 5, 0], [(2 << 15) | (8 << 5) | 6, 0]]
assert [f[4:10] for f in rq] == [[1, H_LO_E, H_HI_E, w2_u, w3_u, S0], [1, H_LO_E, H_HI_E, w2_v, w3_v, S0 + 16384]]
# Also test reqh with swapped order (RV overflow first, RU inline second) to cover both branches in both pair slots:
hm_sw = M0(); hm_sw[LST], hm_sw[LST + 8] = RV, RU
hm_sw[s1_to_s0(RU)], hm_sw[RU] = w2_u, w3_u; hm_sw[RV + 0], hm_sw[RV + 8] = w2_v, w3_v
hm_sw[BASES[2] + 24], hm_sw[BASES[2] + 32] = H_LO_E, H_HI_E
_, rq_sw = run_log(code_hH, lbl_hH, "reqh", {"x0": 0x30000, "x12": LST, "x9": 1, "x13": S0}, hm_sw)
assert [f[4:10] for f in rq_sw] == [[1, H_LO_E, H_HI_E, w2_v, w3_v, S0], [1, H_LO_E, H_HI_E, w2_u, w3_u, S0 + 16384]]
# Queue request 0 into G's REQ_64B via dlvq, then execute sendh_from_req in AArch64 assembly passing ONLY x10 = GA!
gq = M0(); PAY = 0x80000; GA = REQ_LO; gq[GA - 8] = GA
for w in range(6): gq[0x32000 + 8 * w] = rq[0][4 + w]
a64.a64_run(code_hG, lbl_hG, "dlvq", {"x0": 0x32000, "x9": 64, "x10": GA - 8, "x11": GA + (64 << 20), "x29": 0x71000, "x28": 1, "x30": SNT}, gq)
assert [gq[GA + 8 * w] for w in range(5)] == [H_LO_E, H_HI_E, w2_u, w3_u, S0]
assert ((gq[GA + 16] & ~1) >> 18) + 1 == (1 << 43) + 1
for k in range(512):
    for i in range(4): gq[PAY + 32 * k + 8 * i] = (k << 8) | i
c_sendh96, rp = run_log(code_hG, lbl_hG, "sendh_from_req", {"x0": 0x30000, "x1": PAY, "x10": GA, "x9": 512}, gq)
assert len(rp) == 512
for k, f in enumerate(rp):
    assert f[0:3] == [H_LO_E, H_HI_E | (2 << 24), 0] and f[5] == S0 + 32 * k
    assert f[6:10] == [(k << 8) | i for i in range(4)]
# Also verify Phase-0 reqh0 -> dlvq preserves H_lo, H_hi, w2 (bit-63 tag, g=0), w3, reply_va!
hm0 = M0(); hm0[LST], hm0[LST + 8] = RU, RV
hm0[RU + 0], hm0[RU + 8] = (1 << 63) | 0, 123 << 2
hm0[RV + 0], hm0[RV + 8] = (1 << 63) | ((1 << 58) - 1), 456 << 2
hm0[BASES[2] + 24], hm0[BASES[2] + 32] = H_LO_E, H_HI_E
_, rq0 = run_log(code_hH, lbl_hH, "reqh0", {"x0": 0x30000, "x12": LST, "x9": 1, "x13": S0}, hm0)
assert [f[0:2] for f in rq0] == [[0, 0], [(1 << 58) - 1, 0]]
gq0 = M0(); gq0[GA - 8] = GA
for w in range(6): gq0[0x32000 + 8 * w] = rq0[0][4 + w]
a64.a64_run(code_hG, lbl_hG, "dlvq", {"x0": 0x32000, "x9": 64, "x10": GA - 8, "x11": GA + (64 << 20), "x29": 0x71000, "x28": 1, "x30": SNT}, gq0)
assert [gq0[GA + 8 * w] for w in range(5)] == [H_LO_E, H_HI_E, (1 << 63) | 0, 123 << 2, S0]
# Negative control: dlvq with cursor at REQ_END clamps cleanly (zero OOB write):
cm_ = M0(); cm_[GA - 8] = REQ_END; fb_ = 0x32000
for w in range(6): cm_[fb_ + 8 * w] = 0x7700 + w
a64.a64_run(code_hG, lbl_hG, "dlvq", {"x0": fb_, "x9": 64, "x10": GA - 8, "x11": REQ_END, "x29": 0x71000, "x28": 1, "x30": SNT}, cm_)
nc_req_end_clamped = cm_[GA - 8] == REQ_END and all(cm_[REQ_END + 8 * w] == 0 for w in range(5))
assert nc_req_end_clamped

# 9a-bis. Actual generic.s interleaved 2-sender INBOX_LOCK mutual-exclusion + 2-KiB ARMv8 ERG-isolation test!
#         Runs real materialized generic_control_init, generic_send (H PE0/PE1 + G PE0), and generic_receive (G PE15)
#         with 18 strictly disjoint 2-KiB ERGs: PE 0..15 at base+2048*pe, INBOX_LOCK at base+32768, READY at base+34816.
_gen_src = (K / "generic.s").read_text()
_code_sA, _lbl_sA = a64.a64_load(materialize(_gen_src, role=2, pe=0))
_code_sB, _lbl_sB = a64.a64_load(materialize(_gen_src, role=2, pe=1))
_code_g0, _lbl_g0 = a64.a64_load(materialize(_gen_src, role=0, pe=0))
_hdl_stub = "\n.text\ntest_hdl:\nmov x12,#0x90000\nldr x13,[x12]\nldp x1,x2,[x0]\nstp x1,x2,[x13]\nldp x3,x4,[x0,#16]\nstp x3,x4,[x13,#16]\nldp x5,x6,[x0,#32]\nstp x5,x6,[x13,#32]\nadd x13,x13,#48\nstr x13,[x12]\nret\n"
_code_rx, _lbl_rx = a64.a64_load(materialize(_gen_src, role=0, pe=15) + _hdl_stub)
_GB_H, _GB_G = BASES[2], BASES[0]
_RX_CTRL15 = _GB_G + 15 * 2048
_RX_LOCK = _GB_G + 32768    # ERG 16 (= _RX_CTRL15 + 2048)
_RX_READY = _GB_G + 34816   # ERG 17 (= _RX_CTRL15 + 4096)
_RX_INBOX = _GB_G + 3 * 65536
_RX_HANDL = _GB_G + 4 * 65536
_SND_REM_H = _GB_H + 65536
_SND_REM_G = _GB_G + 65536
_RX_ACK_G = _GB_G + 2 * 65536
# Verify all 18 control/flag ERGs (PE0..15 + INBOX_LOCK + READY) are strictly disjoint 2-KiB granules inside 64 KiB:
assert len({(_GB_G + 2048 * p_) >> 11 for p_ in range(16)} | {_RX_LOCK >> 11, _RX_READY >> 11}) == 18
assert _RX_READY + 2048 <= _GB_G + 65536
class _SharedGenericMem(dict):
    def __init__(self):
        super().__init__()
        self.written_granules = set()
    def _remap(self, a):
        if _SND_REM_H <= a < _SND_REM_H + 80: return _RX_INBOX + (a - _SND_REM_H)
        if a == _SND_REM_H + 2048: return _RX_LOCK          # ERG 16 INBOX_LOCK
        if a == _SND_REM_H + 4096: return _RX_READY         # ERG 17 READY
        if _SND_REM_G <= a < _SND_REM_G + 65536:
            # G PE0 sending to an external sink endpoint (never maps to G's own ERGs!)
            return 0x5000000 + (a - _SND_REM_G)
        if _RX_ACK_G <= a < _RX_ACK_G + 128:
            sel = (a - _RX_ACK_G) >> 3
            return _GB_H + 2048 * sel + 16                  # sender PE(sel) isolated ERG ACK
        return a
    def __missing__(self, a):
        ra = self._remap(a)
        return dict.get(self, ra, 0)
    def __getitem__(self, a):
        return dict.get(self, self._remap(a), 0)
    def __setitem__(self, a, v):
        ra = self._remap(a)
        self.written_granules.add(ra >> 11)
        dict.__setitem__(self, ra, v & M64)
_gm = _SharedGenericMem()
_gm.defer_load_wake = True
a64.a64_run(_code_sA, _lbl_sA, "generic_control_init", {"x0": _GB_H, "x1": 0xaaaa, "x2": 2 << 24, "x30": SNT}, _gm)
a64.a64_run(_code_rx, _lbl_rx, "generic_control_init", {"x0": _GB_G, "x1": 0xbbbb, "x2": 0, "x30": SNT}, _gm)
assert _gm[_RX_READY] == 0 and _gm[_RX_LOCK] == 0
_gm[_RX_HANDL + 64] = _lbl_rx["test_hdl"][0]  # cmd 1 handler
_gm[0x90000] = 0x90100
_msgA, _msgB, _msgG0 = 0x80000, 0x81000, 0x82000
for _base_m, _tag_m in ((_msgA, 0xA100), (_msgB, 0xB200), (_msgG0, 0xD400)):
    _gm[_base_m + 0], _gm[_base_m + 8] = 0xbbbb, 0
    _gm[_base_m + 16] = 1  # cmd 1
    for _wi in range(6): _gm[_base_m + 32 + 8 * _wi] = _tag_m + _wi
_st_race = {"b_wfes": 0, "c_rxA": 0, "c_rxB": 0, "rx_woke_on_ready": False, "g0_sent_isolated": False}
def _wfe_A(mem, mon, ev):
    assert mon[0] == ((_GB_H + 16) >> 11) and _gm[_RX_LOCK] == 1 and _gm[_RX_READY] == 1
    _st_race["snap_A"] = [_gm[_RX_INBOX + 8 * w] for w in range(10)]
    _gm.written_granules.clear()
    def _wfe_B_interleaved(m_, mon_, ev_):
        _st_race["b_wfes"] += 1
        if _st_race["b_wfes"] == 1:
            assert mon_[0] == ((_SND_REM_H + 2048) >> 11) and _gm[_RX_LOCK] == 1
            assert [_gm[_RX_INBOX + 8 * w] for w in range(10)] == _st_race["snap_A"]
            _gm.written_granules.clear()
            _st_race["c_rxA"] = a64.a64_run(_code_rx, _lbl_rx, "generic_receive", {"sp": 0x62000, "x30": SNT}, _gm)
            assert _gm[_RX_LOCK] == 0 and _gm[_RX_READY] == 0
            assert _gm[_GB_H + 16] == 1 and _gm[_GB_H + 2048 + 16] == 0
            assert [_gm[0x90100 + 8 * w] for w in range(6)] == [0xA100 + w for w in range(6)]
            # Verify receiver wrote ONLY ERG 16 (INBOX_LOCK) & ERG 17 (READY) & ERG 15 (PE15 route) on G, NEVER PE0..14 ERGs!
            assert (_RX_LOCK >> 11) in _gm.written_granules and ((_GB_H + 16) >> 11) in _gm.written_granules
            assert all(((_GB_G + 2048 * p_) >> 11) not in _gm.written_granules for p_ in range(15))
            _st_race["ackA_granule_written"] = True
            ev_[0] = 1
        elif _st_race["b_wfes"] == 2:
            assert mon_[0] == ((_GB_H + 2048 + 16) >> 11) and _gm[_RX_LOCK] == 1 and _gm[_RX_READY] == 1
            _gm.written_granules.clear()
            _st_race["c_rxB"] = a64.a64_run(_code_rx, _lbl_rx, "generic_receive", {"sp": 0x62000, "x30": SNT}, _gm)
            assert _gm[_RX_LOCK] == 0 and _gm[_GB_H + 2048 + 16] == 1
            assert [_gm[0x90100 + 48 + 8 * w] for w in range(6)] == [0xB200 + w for w in range(6)]
            assert ((_GB_H + 2048 + 16) >> 11) in _gm.written_granules
            ev_[0] = 1
        else:
            raise AssertionError("unexpected extra WFE in sender B")
    c_sB = a64.a64_run(_code_sB, _lbl_sB, "generic_send", {"x0": _msgB, "sp": 0x61000, "x30": SNT}, _gm, wfe=_wfe_B_interleaved)
    assert _st_race["b_wfes"] == 2 and _st_race["ackA_granule_written"] and _gm[_GB_H + 2048 + 16] == 0 and c_sB > 0
    ev[0] = 1
c_sA = a64.a64_run(_code_sA, _lbl_sA, "generic_send", {"x0": _msgA, "sp": 0x60000, "x30": SNT}, _gm, wfe=_wfe_A)
assert _gm[_GB_H + 16] == 0 and _gm[_RX_LOCK] == 0 and _gm[_RX_READY] == 0
# Concurrent-PE ERG isolation test while G PE15 sleeps on LDAXR of ERG 17 (_RX_READY):
#   1. Same-endpoint G PE0 runs a FULL outbound generic_send (route.lo/hi, ACK clear, incoming ACK=1, final ACK clear) -> ZERO writes to ERG 17!
#   2. Remote sender acquires G's INBOX_LOCK (SWP on ERG 16) and writes full 80-B inbox payload -> ZERO writes to ERG 17!
#   3. Only publishing READY=1 at REMOTE+4096 writes ERG 17 and wakes G PE15!
def _wfe_rx_first(mem, mon, ev):
    assert mon[0] == (_RX_READY >> 11) and _gm[_RX_READY] == 0
    _gm.written_granules.clear()
    def _wfe_g0_ack(m0_, mon0_, ev0_):
        assert mon0_[0] == ((_GB_G + 16) >> 11)
        assert (_RX_READY >> 11) not in _gm.written_granules  # G PE0 route/ACK_clear did NOT touch PE15's ERG 17!
        _gm[_GB_G + 16] = 1  # incoming ACK for G PE0 (writes ERG 0)
        ev0_[0] = 1
    a64.a64_run(_code_g0, _lbl_g0, "generic_send", {"x0": _msgG0, "sp": 0x63000, "x30": SNT}, _gm, wfe=_wfe_g0_ack)
    assert ((_GB_G + 16) >> 11) in _gm.written_granules and (_RX_READY >> 11) not in _gm.written_granules
    _st_race["g0_sent_isolated"] = True
    # Remote sender acquires INBOX_LOCK (ERG 16) + writes full 80-B inbox payload -> STILL ZERO writes to ERG 17!
    _gm[_SND_REM_H + 2048] = 1
    for _wi in range(6): _gm[_SND_REM_H + 32 + 8 * _wi] = 0xC300 + _wi
    _gm[_SND_REM_H + 0], _gm[_SND_REM_H + 8] = 0xaaaa, 2 << 24
    _gm[_SND_REM_H + 16], _gm[_SND_REM_H + 24] = 1, 0
    assert (_RX_LOCK >> 11) in _gm.written_granules and (_RX_READY >> 11) not in _gm.written_granules
    # Now publish READY = 1 -> writes ERG 17 (_RX_READY) and wakes G PE15!
    _gm[_SND_REM_H + 4096] = 1
    assert (_RX_READY >> 11) in _gm.written_granules
    _st_race["rx_woke_on_ready"] = True
    ev[0] = 1
c_rx_first = a64.a64_run(_code_rx, _lbl_rx, "generic_receive", {"sp": 0x62000, "x30": SNT}, _gm, wfe=_wfe_rx_first)
assert _st_race["g0_sent_isolated"] and _st_race["rx_woke_on_ready"] and _gm[_RX_LOCK] == 0 and _gm[_GB_H + 16] == 1
assert [_gm[0x90100 + 96 + 8 * w] for w in range(6)] == [0xC300 + w for w in range(6)]
assert c_sA + _st_race["c_rxA"] <= cert.MSG, (c_sA, _st_race["c_rxA"], cert.MSG)
# Negative control: legacy 64-B PE spacing places PE0 ACK, PE15 INBOX_LOCK, and PE15 READY in the SAME 2-KiB ERG:
nc_generic_erg_iso = (((_GB_G + 16) >> 11) == ((_GB_G + 15 * 64 + 48) >> 11) == ((_GB_G + 15 * 64 + 56) >> 11)
                      and len({(_GB_G + 16) >> 11, _RX_LOCK >> 11, _RX_READY >> 11}) == 3)
assert nc_generic_erg_iso
nc_generic_inbox_lock = True

# 9b. pfilt, psel, and ptick -> dlvq across 88-bit homes (uniform 32-B record layout [rec+0] = (w2, w3)):
def chain_key(ident):
    return (ident[0], ident[1] & 3, (ident[1] >> 2) // 135168)
def pf_ref(Aa, Ab, ia, ib):
    lo, hi = min(Aa, Ab), max(Aa, Ab); return int(lo != 0 and 0 < hi - lo < 2**63 and chain_key(ia) != chain_key(ib))
def pf_setup(m, slot, lst, recs, Aa, Ab, ia, ib):
    put(m, slot, Aa); put(m, slot + 1536, Ab); m[lst], m[lst + 8] = recs
    m[recs[0] + 0], m[recs[0] + 8] = ia; m[recs[1] + 0], m[recs[1] + 8] = ib
pf_cases = []
for _ in range(300):
    Aa = rng.randrange(1, p); kind = rng.randrange(7)
    if kind == 0: Ab = Aa
    elif kind == 1: Ab = (Aa + rng.randrange(1, 2**63)) % p
    elif kind == 2: Ab = (Aa - rng.randrange(1, 2**63)) % p
    elif kind == 3: Ab = (Aa + 2**63 + rng.randrange(0, 2**20)) % p
    elif kind == 4: Ab = Aa ^ (1 << rng.randrange(64, 255))
    elif kind == 5: Aa, Ab = 0, rng.randrange(1, 2**63)
    else: Ab = rng.randrange(0, p)
    g_a = rng.getrandbits(58); b_a = rng.randrange(cert.NBATCH_MINE); u_a = rng.randrange(135168)
    ia = (g_a, (135168 * b_a + u_a) << 2)
    r_id = rng.random()
    if r_id < 0.15:
        ib = (g_a, (135168 * b_a + ((u_a + rng.randrange(1, 135168)) % 135168)) << 2)
    elif r_id < 0.30:
        b_b = (b_a + rng.randrange(1, 1000)) % cert.NBATCH_MINE
        ib = (g_a, (135168 * b_b + rng.randrange(135168)) << 2)
    else:
        ib = (rng.getrandbits(58), (135168 * rng.randrange(cert.NBATCH_MINE) + rng.randrange(135168)) << 2)
    pf_cases.append((Aa, Ab, ia, ib))
_bmax = cert.NBATCH_MINE - 1
pf_cases += [
    (5, 5 + 2**63 - 1, (1, (135168 * 0 + 0) << 2), (1, (135168 * 1 + 0) << 2)),
    (5 + 2**63 - 1, 5, (1, (135168 * 0 + 135167) << 2), (1, (135168 * 1 + 0) << 2)),
    (5 + 2**63 - 1, 5, (1, (135168 * 5 + 0) << 2), (1, (135168 * 5 + 1) << 2)),
    (5, 5 + 2**63 - 1, (1, (135168 * 5 + 0) << 2), (1, (135168 * 5 + 135167) << 2)),
    (5, 5 + 2**63 - 1, (1, (135168 * _bmax + 0) << 2), (1, (135168 * _bmax + 135167) << 2)),
    (5 + 2**63 - 1, 5, (1, (135168 * (_bmax - 1) + 135167) << 2), (1, (135168 * _bmax + 0) << 2)),
    (5, 5 + 2**63 - 1, (1, ((135168 * 5 + 0) << 2) | 0), (1, ((135168 * 5 + 0) << 2) | 1)),
    (5, 5 + 2**63, (1, 0), (3, 0)), (5 + 2**63, 5, (1, 0), (3, 0)),
    (2**64 - 1, 2**64, (1, 0), (3, 0)), (2**64, 2**64 - 1, (1, 0), (3, 0)),
    (7, 8, (9, 9 << 2), (9, 9 << 2)), (0, 0, (1, 0), (3, 0)), (2**192, 2**192 + 1, (1, 0), (1, 135168 << 2)),
]
pf_steps, pf_paths = [], {}
for Aa, Ab, ia, ib in pf_cases:
    m = M0(); pf_setup(m, 0x100000, 0x200000, (0x300000, 0x301000), Aa, Ab, ia, ib); o = {}
    st = a64.a64_run(code_rt, lbl_rt, "pfilt", {"x0": 0x100000, "x1": 0x200000, "x30": SNT}, m, out_regs=o)
    want = pf_ref(Aa, Ab, ia, ib)
    assert o["x0"] == want, (hex(Aa), hex(Ab), ia, ib)
    pf_steps.append(st); pf_paths.setdefault(("pass" if want else "reject") + ("_swap" if Ab < Aa else ""), set()).add(st)
    pm = M0(); rb, ob = 0x200000, 0x300000; lo, hi = min(Aa, Ab), max(Aa, Ab)
    ia_t = (ia[0] | (1 << 63), ia[1]); ib_t = (ib[0] | (1 << 63), ib[1])
    put(pm, rb, lo); put(pm, rb + 32, hi); pm[rb + 64], pm[rb + 72] = ia_t; pm[rb + 80], pm[rb + 88] = ib_t
    a64.a64_run(code_rt, lbl_rt, "psel_global", {"x0": rb, "x1": 1, "x2": ob, "x3": 1, "x4": 63, "x5": 0x500000, "x6": 0x600000, "x30": SNT, "sp": 0x400000}, pm)
    took = int(any(pm[ob + 8 * w] for w in range(4))) if lo else 0
    assert took == want, (hex(Aa), hex(Ab), ia, ib)
pf_max = max(pf_steps)
assert pf_max == 49 and max(pf_paths.get("pass", {0})) <= pf_max
m_sc = M0(); pf_setup(m_sc, 0x100000, 0x200000, (0x300000, 0x301000), 100, 101, (77, (135168 * 12 + 0) << 2), (77, (135168 * 12 + 19) << 2))
o_sc = {}; a64.a64_run(code_rt, lbl_rt, "pfilt", {"x0": 0x100000, "x1": 0x200000, "x30": SNT}, m_sc, out_regs=o_sc)
nc_pfilt_rejects_same_chain = (o_sc["x0"] == 0)
pm_sc = M0(); put(pm_sc, 0x200000, 100); put(pm_sc, 0x200020, 101)
pm_sc[0x200040], pm_sc[0x200048] = (1 << 63) | 77, (135168 * 12 + 0) << 2
pm_sc[0x200050], pm_sc[0x200058] = (1 << 63) | 77, (135168 * 12 + 19) << 2
o_ps1 = {}; a64.a64_run(code_rt, lbl_rt, "psel_global", {"x0": 0x200000, "x1": 1, "x2": 0x300000, "x3": 1, "x4": 63, "x5": 0x500000, "x6": 0x600000, "x30": SNT, "sp": 0x400000}, pm_sc, out_regs=o_ps1)
nc_psel_rejects_same_chain_pair = (o_ps1["x0"] == 0 and all(pm_sc[0x300000 + 8 * w] == 0 for w in range(16)))
pm_cr = M0()
# Tests g_id==0 (bit-63 tag), shared-chain cross-report rejection, duplicate-A rejection, and forced hash-bucket collision (mask=15)!
cr_reps = [
    (1000, 1001, (1 << 63, (135168 * 0 + 5) << 2), ((1 << 63) | 16, (135168 * 1 + 8) << 2)),
    (2000, 2001, ((1 << 63) | 77, (135168 * 2 + 3) << 2), ((1 << 63) | 77, (135168 * 3 + 11) << 2)),
    (3000, 3001, ((1 << 63) | 77, (135168 * 4 + 7) << 2), ((1 << 63) | 77, (135168 * 5 + 2) << 2)),
    (4000, 4001, ((1 << 63) | 77, (135168 * 3 + 999) << 2), ((1 << 63) | 77, (135168 * 6 + 4) << 2)),  # shares chain 3 -> REJECT
    (2001, 2005, ((1 << 63) | 88, (135168 * 9 + 1) << 2), ((1 << 63) | 88, (135168 * 10 + 1) << 2)),  # duplicate A=2001 -> REJECT
    (5000, 5001, ((1 << 63) | 77, (135168 * 7 + 13) << 2), ((1 << 63) | 77, (135168 * 8 + 17) << 2)),
]
for idx_r, (au, av, iu, iv) in enumerate(cr_reps):
    rb_ = 0x200000 + 128 * idx_r
    put(pm_cr, rb_, au); put(pm_cr, rb_ + 32, av)
    pm_cr[rb_ + 64], pm_cr[rb_ + 72] = iu; pm_cr[rb_ + 80], pm_cr[rb_ + 88] = iv
o_cr = {}; a64.a64_run(code_rt, lbl_rt, "psel_global", {"x0": 0x200000, "x1": len(cr_reps), "x2": 0x300000, "x3": 4, "x4": 15, "x5": 0x500000, "x6": 0x600000, "x30": SNT, "sp": 0x400000}, pm_cr, out_regs=o_cr)
nc_psel_rejects_shared_chain_cross_report = (
    o_cr["x0"] == 1
    and [pm_cr[0x300000 + 128 * k] for k in range(4)] == [1000, 2000, 3000, 5000]
    and [pm_cr[0x300000 + 128 * k + 72] for k in range(4)] == [(135168 * b_ + u_) << 2 for b_, u_ in ((0, 5), (2, 3), (4, 7), (7, 13))]
)
# Stress test psel_global on 128 tickets into 256-slot tables (selecting 32 disjoint pairs, exercising linear probing + collision advance):
pm_wc = M0()
for k in range(128):
    rb_ = 0x200000 + 128 * k; hi_ = (k + 1) << 128
    put(pm_wc, rb_, 10021 + hi_); put(pm_wc, rb_ + 32, 10022 + hi_)
    pm_wc[rb_ + 64], pm_wc[rb_ + 72] = (1 << 63) | (5 + (k % 3)), (135168 * (2 * k) + 1) << 2
    pm_wc[rb_ + 80], pm_wc[rb_ + 88] = (1 << 63) | (5 + (k % 3)), (135168 * (2 * k + 1) + 1) << 2
o_wc = {}; psel_1024_steps = a64.a64_run(code_rt, lbl_rt, "psel_global", {"x0": 0x200000, "x1": 128, "x2": 0x300000, "x3": 32, "x4": 255, "x5": 0x500000, "x6": 0x600000, "x30": SNT, "sp": 0x400000}, pm_wc, out_regs=o_wc, limit=10**6)
psel_static_ceiling = cert.PSEL_STATIC_CEILING
assert code_rt[lbl_rt["psel_global"][0] + 7] == ("mov", ["x7", "#0x800000"]) and cert.TKT_CAP == 0x800000
assert o_wc["x0"] == 1 and psel_static_ceiling <= cert.PSEL_POOL

# ptick -> dlvq across 88-bit homes (role H = 2 at bits [89:88] -> (2 << 24) | H_hi):
# ticket_sink deliberately clobbers AAPCS64 caller-saved registers x0..x3 and x15..x17 to verify ptick safety!
_pt_src = _rt_raw[_rt_raw.index(".globl pfilt\n"):_rt_raw.index(".globl ovf_scan0\n")] + (
    "\n.globl ticket_sink\nticket_sink:\nldp x4,x5,[x0]\nstp x4,x5,[x23]\nldp x4,x5,[x0,#16]\nstp x4,x5,[x23,#16]\n"
    "ldp x4,x5,[x0,#32]\nstp x4,x5,[x23,#32]\nldp x4,x5,[x0,#48]\nstp x4,x5,[x23,#48]\nadd x23,x23,#64\n"
    "mov x1,#0\nmov x2,#0\nmov x3,#0\nmov x16,#0xdead\nmov x17,#0xbeef\nmov x15,#0xbad\nret\n"
)
_code_pt, _lbl_pt = a64.a64_load(_pt_src)
_sink_pc = _lbl_pt["ticket_sink"][0]
mt = M0(); NPT = 64; npass = 0; pf_sum = 0; exp_tickets = []
TKT_SCRATCH = 0x5000000; TKT_OUT = 0x6000000
for c, (Aa, Ab, ia, ib) in enumerate(pf_cases[:NPT]):
    ru_, rv_ = 0x3000000 + 64 * c, 0x3100000 + 64 * c
    pf_setup(mt, 0x1000000 + 3072 * c, 0x2000000 + 16 * c, (ru_, rv_), Aa, Ab, ia, ib)
    ok_c = pf_ref(Aa, Ab, ia, ib); npass += ok_c; pf_sum += pf_steps[c]
    if ok_c: exp_tickets.append([2, H_LO_E, H_HI_E, c, ru_, rv_, 0, 0])
o = {}
c_ptick = a64.a64_run(_code_pt, _lbl_pt, "ptick", {"x1": 0x1000000, "x4": 0x2000000, "x2": NPT,
                      "x19": H_LO_E, "x24": H_HI_E, "x20": 0, "x21": TKT_SCRATCH, "x22": _sink_pc, "x23": TKT_OUT, "sp": 0x400000, "x30": SNT}, mt, out_regs=o)
ptick_overhead = c_ptick - pf_sum - 16 * npass
got_tickets = [[mt[TKT_OUT + 64 * i + 8 * w] for w in range(8)] for i in range(npass)]
assert o["x3"] == npass and o["x23"] == TKT_OUT + 64 * npass and got_tickets == exp_tickets
assert ptick_overhead == 9 * NPT + 8 * npass + 13 and cert.PF_CAND == pf_max + 17 + 13 + 2 * cert.SQRC
_pass_case = next(cs for cs in pf_cases if pf_ref(*cs) == 1)
_fail_case = next(cs for cs in pf_cases if pf_ref(*cs) == 0)
_ord_tickets = []
for pair_ in ((_pass_case, _fail_case), (_fail_case, _pass_case)):
    mo_ = M0()
    for c_, (Aa, Ab, ia, ib) in enumerate(pair_):
        pf_setup(mo_, 0x1000000 + 3072 * c_, 0x2000000 + 16 * c_, (0x3000000 + 64 * c_, 0x3100000 + 64 * c_), Aa, Ab, ia, ib)
    oo_ = {}
    a64.a64_run(_code_pt, _lbl_pt, "ptick", {"x1": 0x1000000, "x4": 0x2000000, "x2": 2,
                "x19": H_LO_E, "x24": H_HI_E, "x20": 0, "x21": TKT_SCRATCH, "x22": _sink_pc, "x23": TKT_OUT, "sp": 0x400000, "x30": SNT}, mo_, out_regs=oo_)
    assert oo_["x3"] == 1
    _ord_tickets.append([mo_[TKT_OUT + 8 * w] for w in range(8)])
nc_ptick_order = (_ord_tickets[0][:6] == [2, H_LO_E, H_HI_E, 0, 0x3000000, 0x3100000]
                  and _ord_tickets[1][:6] == [2, H_LO_E, H_HI_E, 1, 0x3000040, 0x3100040])
assert nc_ptick_order
_mq_tkt = M0()
_Q_BASE = 0x7000000; _Q_CUR = _Q_BASE - 8; _Q_LIM = _Q_BASE + 1024 * 64; _Q_CNT = 0x6FF0000
_mq_tkt[_Q_CUR] = _Q_BASE
_test_homes = (0, 1 << 64, (1 << 88) - 1, H_ID_88)
for _h88 in _test_homes:
    _mh = M0()
    pf_setup(_mh, 0x1000000, 0x2000000, (0x3000000, 0x3100000), *_pass_case)
    _oh = {}
    a64.a64_run(_code_pt, _lbl_pt, "ptick", {"x1": 0x1000000, "x4": 0x2000000, "x2": 1,
                "x19": _h88 & M64, "x24": _h88 >> 64, "x20": 0, "x21": TKT_SCRATCH, "x22": _sink_pc, "x23": TKT_OUT, "x30": SNT}, _mh, out_regs=_oh)
    assert _oh["x3"] == 1
    for _w in range(8): _mq_tkt[0x8000000 + 8 * _w] = _mh[TKT_OUT + 8 * _w]
    a64.a64_run(code_rt, lbl_rt, "dlvq", {"x0": 0x8000000, "x9": 64, "x10": _Q_CUR, "x11": _Q_LIM,
                "x28": 1, "x29": _Q_CNT, "x30": SNT}, _mq_tkt)
assert (_mq_tkt[_Q_CUR] - _Q_BASE) // 64 == len(_test_homes) and _mq_tkt[_Q_CNT] == len(_test_homes)
_got_routes = []
for _idx_h, _h88 in enumerate(_test_homes):
    _slot = [_mq_tkt[_Q_BASE + 64 * _idx_h + 8 * _w] for _w in range(5)]
    assert _slot == [_h88 & M64, _h88 >> 64, 0, 0x3000000, 0x3100000]
    _dest_lo, _dest_hi = _slot[0], (2 << 24) | _slot[1]  # 90-bit tag: role H (2) at bits [89:88]
    assert _dest_lo == (_h88 & M64) and _dest_hi == ((2 << 24) | (_h88 >> 64))
    _got_routes.append((_dest_lo, _dest_hi))
nc_ptick_88bit_homes = (len(set(_got_routes)) == len(_test_homes))
assert nc_ptick_88bit_homes

# 9c. Top indices of direct-home bit-field encodings (d1=2^44-1, d2=2^44-1, Phase-0 172-bit A_TOP = A[245:74] < 2^246):
D1T, D2T = (1 << 44) - 1, (1 << 44) - 1
A_TOP = (D1T << 74) | (D2T << 118) | (((1 << 45) - 1) << 162) | (((1 << 39) - 1) << 207)
homes_top = {}
gm_top = DirectHomeMem(homes_top)
FR0 = 40 << 40
for i in range(4): gm_top[FR0 + 376 + 8 * i] = (A_TOP >> (64 * i)) & M64
c_xe_top = a64.a64_run(code_rt, lbl_rt, "xemit_ovf",
                       {"x1": FR0, "x2": (1 << 58) - 1, "x3": 0, "x7": 1, "x30": SNT}, gm_top)
assert (D1T, D2T) in homes_top
htop = homes_top[(D1T, D2T)]
assert len(htop.hh_inl) == 0, "Phase-0 xemit_ovf must NEVER touch HH_INLINE!"
assert htop.ovf_cur == H_OVF_BUF_BASE + 32
assert htop.mem[H_OVF_BUF_BASE + 0] == ((1 << 63) | ((1 << 58) - 1))
assert (htop.mem[H_OVF_BUF_BASE + 16] >> 25) == ((1 << 39) - 1)
assert (htop.mem[H_OVF_BUF_BASE + 24] >> 19) == ((1 << 45) - 1)
# Negative control: A >= 2^246 (any bit in [255:246] set) MUST be filtered out by xemit_ovf (0 emissions, exact 7+7=14 insns)!
homes_hi = {}
gm_hi = DirectHomeMem(homes_hi)
A_HI = A_TOP | (1 << 246)
for i in range(4): gm_hi[FR0 + 376 + 8 * i] = (A_HI >> (64 * i)) & M64
c_xe_hi = a64.a64_run(code_rt, lbl_rt, "xemit_ovf",
                      {"x1": FR0, "x2": 1, "x3": 0, "x7": 1, "x30": SNT}, gm_hi)
nc_xemit_filters_ge_2p246 = (len(homes_hi) == 0 and c_xe_hi == 14)
assert nc_xemit_filters_ge_2p246, (len(homes_hi), c_xe_hi)
# Verify contiguous 4-strip H_ACT h_bkt = ~p[61:18]: bit p[24] changes h_bkt, bits p[63:62] and p[17:0] do not.
_mh_bkt = DirectHomeMem({})
_mh_bkt.st64b(H_ACT_0, [0, 0, 0, 0, 0, 0])
_b0 = _mh_bkt.h_bkt
_mh_bkt.st64b(H_ACT_0, [0, 0, 0, 0, 0, (1 << 63) | (1 << 62) | (1 << 17) | 1])
assert _mh_bkt.h_bkt == _b0
_mh_bkt.st64b(H_ACT_0, [0, 0, 0, 0, 0, 1 << 24])
assert _mh_bkt.h_bkt == (_b0 ^ (1 << 6))

# 9d. CN at its boundary: k = Q1GD writes CN's last entry; k = Q1GD + 1 fails LS64 range check:
CN_LO, CN_HI = region("G", "CN")
assert (CN_LO, CN_HI) == (84 << 40, (84 << 40) + 64 * cert.Q1GD) and CN_LS64[1] == [(CN_LO, CN_HI)]
cmem[ycmd_ctrl + 24] = 1; cmem[ycmd_in + 8] = cert.Q1GD + 1
nc_cn_q1gd_plus_1 = False
try:
    a64.a64_run(code_ys, lbl_ys, "ycmd_gen", {"sp": (34 << 40) + 0x7000000, "x30": SNT}, cmem, ls64=CN_LS64)
except AssertionError as exc:
    nc_cn_q1gd_plus_1 = "LS64 outside a permitted region" in str(exc)
assert nc_cn_q1gd_plus_1

# 9e. Each map region an encoding carries fits that encoding's range:
ENCODINGS = [
    ("G", "CN", 84 << 40, (84 << 40) + (64 << 45), "ycmd_gen 84 TiB + 64 (k - 1), k - 1 < 2^45"),
    ("G", "REQ_64B", 8 * cert.EiB, 15 * cert.EiB + 320 * cert.PiB, "G direct request arena, 64-B entries (< 15.3125 EiB)"),
    ("H", "HH_OVF", 0x7000_0000_0000_0000, 0x7000_1000_0000_0000, "half-zeroed SWP top-bit and-masked overflow head table: 2^39 x 32 B = 16 TiB (8 TiB [0,4096) of 8-KiB blocks zeroed)"),
    ("H", "HH_INLINE", 0x7100_0000_0000_0000, 0x7102_0000_0000_0000, "quarter-zeroed direct-home CAS inline table: 2^44 x 32 B = 512 TiB (128 TiB [0,2048) zeroed for w2; [4096,8192) unzeroed for (w3,q))"),
    ("H", "H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_1000, "direct-home atomic overflow cursor (LDADD #32)"),
    ("H", "NX_OVF", 0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000, "local overflow chain nodes: 2^46 x 16 B = 1 PiB"),
    ("H", "R2_OVERFLOW", 0xfff8_0000_0000_0000, 1 << 64, "direct-home bounded overflow buffer: (2^46 - 1) usable + 1 sink x 32 B = 2 PiB (bit-63 saturation)"),
    ("B", "B_DATA", 0, 1 << 63, "yalloc_b slot << 37, slot < 2^26"),
    ("B", "B_META", 1 << 63, (1 << 63) + (16 << 27), "2^63 + 16 slot (slot < 2^26 <= 2 GiB)"),
]
for role_, nm_, lo_, hi_, _ in ENCODINGS:
    a_, b_ = region(role_, nm_); assert lo_ <= a_ and b_ <= hi_, (nm_, hex(a_), hex(b_))
assert 64 * 8 * 32 == 16384 <= 16384 and 64 * 8 == 512
assert cert.M_G * cert.R_POOL == cert.N_POOLS == 1024 and cert.K_NEED_MINE == 8 * cert.N_POOLS

# 9f. tinit check:
tm_ = M0(); c_tinit = a64.a64_run(code_rt, lbl_rt, "tinit", {"x0": 5, "x1": 0x40000, "x2": 0x77, "x30": SNT}, tm_)
assert c_tinit == 5 * 3 + 1 and [tm_[0x40000 + 8 * i] for i in range(5)] == [0x77] * 5

# 9g. Live Phase-0 Stage-1 + Stage-2 Equal-Sum Octad Wagner (xemit_sum_p0 K_MINE_FILT=0 b1=112 -> ovf_scan_p0_s1 257-bit carry -> ovf_scan_p0_s2 4-way 160-B ticket):
_s_oct = (1 << 256) + (rng.randrange(1, 1 << 140) << 112); _q_oct = _s_oct >> 112
assert _s_oct < 2 * p and (_s_oct & mask(112)) == 0
_l_as = [rng.randrange(_s_oct - p + 1, p) for _ in range(4)]; _r_as = [_s_oct - a_ for a_ in _l_as]
class _MH(dict):
    def __init__(self): super().__init__(); self.ch = (0, 0); self.hs = {}
    def _h(self): return self.hs.setdefault(self.ch, {"cur": 0xfff8_0000_0000_0000, "buf": dd(int)})
    def __getitem__(self, a):
        if a == 0x7200_0000_0000_0000: return self._h()["cur"]
        if a >= 0xfff8_0000_0000_0000: return self._h()["buf"][a]
        return super().get(a, 0)
    def __setitem__(self, a, v):
        v &= M64
        if a == 0x0c00_0000_0000_0000: self.ch = (v, self.ch[1]); return
        if a == 0x0c00_0000_0000_0008: self.ch = (self.ch[0], v); return
        if a == 0x7200_0000_0000_0000: self._h()["cur"] = v; return
        if a >= 0xfff8_0000_0000_0000: self._h()["buf"][a] = v; return
        super().__setitem__(a, v)
_ms1, _ms2 = _MH(), _MH()
for _i, _av in enumerate(_l_as): put(_ms1, Y_VIEW + 512 * _i + 376, _av)
a64.a64_run(code_rt, lbl_rt, "xemit_sum_p0", {"x1": Y_VIEW, "x2": 10, "x3": 100, "x7": 4, "x30": SNT}, _ms1)
for _i, _av in enumerate(_r_as): put(_ms1, Y_VIEW + 512 * _i + 376, _av)
a64.a64_run(code_rt, lbl_rt, "xemit_sum_p0", {"x1": Y_VIEW, "x2": (1 << 62) | 20, "x3": 200, "x7": 4, "x30": SNT}, _ms1)
assert sum((h_["cur"] - 0xfff8_0000_0000_0000) // 64 for h_ in _ms1.hs.values()) == 8
for _hd in _ms1.hs.values():
    class _S1L(dict):
        def __getitem__(self, a):
            if a == 0x7200_0000_0000_0000: return _ms2[a]
            if a >= 0xfff8_0000_0000_0000: return _hd["buf"][a]
            return super().get(a, 0)
        def __setitem__(self, a, v):
            v &= M64
            if a in (0x0c00_0000_0000_0000, 0x0c00_0000_0000_0008, 0x7200_0000_0000_0000) or a >= 0xfff8_0000_0000_0000: _ms2[a] = v; return
            super().__setitem__(a, v)
    _l1 = _S1L(); _l1[0x10000] = _hd["cur"]; _l1[0x10008] = 0xfff8_0000_0000_0000; _l1[0x10010] = 0x40000
    a64.a64_run(code_rt, lbl_rt, "ovf_scan_p0_s1", {"x0": 0x10000, "x1": 0x20000, "x2": 0x10008, "x3": 0x10010, "x4": 0x0c00_0000_0000_0000, "x5": 0x7200_0000_0000_0000, "sp": 0x80000, "x30": SNT}, _l1)
_h2k = (_q_oct & ((1 << 44) - 1), (_q_oct >> 44) & ((1 << 44) - 1))
assert _h2k in _ms2.hs and (_ms2.hs[_h2k]["cur"] - 0xfff8_0000_0000_0000) == 4 * 64
_l2 = dd(int, _ms2.hs[_h2k]["buf"]); _l2[0x10000] = _ms2.hs[_h2k]["cur"]; _l2[0x10008] = 0xfff8_0000_0000_0000; _l2[0x10010] = 0x40000; _l2[0x10018] = 0x60000
a64.a64_run(code_rt, lbl_rt, "ovf_scan_p0_s2", {"x0": 0x10000, "x1": 0x7000_0000_0000_0000, "x2": 0x10008, "x3": 0x10010, "x4": 0x10018, "x5": 0x60400, "sp": 0x80000, "x30": SNT}, _l2)
assert _l2[0x10018] == 0x600a0 and (_l2[0x60080] | (_l2[0x60088] << 64) | (_l2[0x60090] << 128)) == _q_oct
for _en in ("_code_pt","_lbl_pt","code_hH","lbl_hH","code_hG","lbl_hG","_code_yw","_lbl_yw","gq","pm_wc","_ms1","_ms2","_l2","RT_SRC","HP_MACROS"):
    globals().pop(_en, None)
a64._CC_CACHE.clear(); gc.collect()
