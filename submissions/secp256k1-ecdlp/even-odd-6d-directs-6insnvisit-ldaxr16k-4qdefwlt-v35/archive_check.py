"""Finite Card66 archive/record boundary checks; no production-scale run claim.
Real emitted ystage routines are executed on sparse full-width memory. The sweep
probe substitutes only its initial owner counter with the last valid owner; it
executes every active bank of that owner, including begin/send/ACK/tail control.
Network ACKs are deterministic test fixtures, not a fabric-correctness proof.
"""
import json, pathlib, re, sys
from collections import defaultdict


def check(root=None):
    root = pathlib.Path(root) if root is not None else next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path('/snapshot/files'), pathlib.Path.cwd()) if (p / 'kernels/ystage.s').is_file())
    sys.path.insert(0, str(root / 'kernels'))
    import a64
    source = (root / 'kernels/ystage.s').read_text() + '\n' + (root / 'kernels/ytransport.s').read_text()
    code, labels = a64.a64_load(source)
    U = 1 << 63; META = U; INBOX = U + (1 << 32); CTRL = U + (1 << 33)
    CMDIN = INBOX + 65536; CMDCTRL = CTRL + 4096
    G = 34 << 40; SRC = G + 0x7200000; CMDSRC = G + 0x7600000
    SP = G + 0x7000000; CB = G + 0x2000000; FRAME = 40 << 40
    SENT = 0x51515151; CAP = 1 << 26; QMAX = 308619651
    TAG = 1 << 63; ROLE_B_HI = 0x3000000  # 90-bit fabric tag: role B = 3 at bits [89:88]
    result = {}; controls = {}
    class Mem(dict):
        def __init__(self):
            super().__init__()
            self.written_granules = set()
        def __missing__(self, k):
            return 0
        def __setitem__(self, k, v):
            self.written_granules.add(k >> 11)
            super().__setitem__(k, v)
    def run(entry, mem, regs=None, dev=None, stop=None, alternate=None, limit=2000000, wfe=None, ev0=0):
        rr = {'sp': SP, 'x30': SENT}; rr.update(regs or {})
        co, la = alternate or (code, labels)
        n = a64.a64_run(co, la, entry, rr, mem, dev=dev, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), out_regs=rr, stop_pc=stop, limit=limit, wfe=wfe, ev0=ev0)
        return n, rr
    def ack_device(mem, ctrl, save=None):
        def wr(off, value):
            if off == 12288 and value:
                if save is not None: save.append((mem[ctrl], mem[ctrl + 8], [mem[ctrl + 8192 + 8 * i] for i in range(16)]))
                mem[ctrl + 16] = 1
        return (ctrl, 16384, wr, lambda: None, lambda: True)
    COMPACT_WORDS = tuple(i for i in range(8, 248) if (64 + 8 * i) in range(128, 640)
                          or (64 + 8 * i) in range(768, 896) or (64 + 8 * i) in range(1088, 1280))
    assert len(COMPACT_WORDS) == 104
    def put_payload(mem, base, seed):
        for i in COMPACT_WORDS: mem[base + 64 + 8 * i] = seed + i
    for n in (0, 1, 3, 17):
        mm = Mem(); steps, _ = run('ybank_begin', mm, {'x0': (1 << 44) + 19, 'x1': n})
        assert all(mm[META + 16 * i] == 0 and mm[META + 16 * i + 8] == TAG + (1 << 44) + 19 + i for i in range(n))
        assert mm[CTRL + 104] == 0 and steps == 4 * n + 9, (n, steps)
    result['bank_begin_per_slot'] = 4; result['bank_begin_fixed'] = 9
    mm = Mem(); steps, _ = run('yboot_bank', mm, {'x0': (1 << 58) - 1, 'x1': 0})
    assert mm[CTRL + 224] == (1 << 58) - 1 and mm[CTRL + 232] == 0 and mm[CTRL + 104] == 2
    result['bank_boot'] = steps
    receiver_steps = []
    slots = (0, (1 << 19) - 1, 1 << 19, (1 << 26) - 1, QMAX % CAP)
    for slot in slots:
        mm = Mem(); tag = TAG + (1 << 44) + slot
        mm[CTRL + 2048] = 1; mm[CTRL + 96] = 0; mm[META + 16 * slot + 8] = tag
        mm[INBOX] = slot; mm[INBOX + 8] = tag; mm[INBOX + 16] = 7; mm[INBOX + 24] = 0
        for _ro in (32, 40, 48, 56): mm[INBOX + _ro] = 0xdeadbeefcafebabe
        put_payload(mm, INBOX, 0xA100 + slot)
        steps, _ = run('yreceive', mm); receiver_steps.append(steps)
        assert mm[CTRL + 12296] == 1 and mm[META + 16 * slot] == 1
        target = slot << 37
        assert target + 2048 <= 1 << 63
        assert all(mm[target + 64 + 8 * i] == 0xA100 + slot + i for i in COMPACT_WORDS)
    for count in ((1 << 26) - 2, (1 << 26) - 1):
        mm = Mem(); slot = CAP - 1; tag = TAG + 91
        mm[CTRL + 2048] = 1; mm[META + 16 * slot] = count; mm[META + 16 * slot + 8] = tag
        mm[INBOX] = slot; mm[INBOX + 8] = tag; put_payload(mm, INBOX, 0xE500)
        steps, _ = run('yreceive', mm); receiver_steps.append(steps)
        target = (slot << 37) + (count << 11)
        assert target + 2048 <= 1 << 63
        assert mm[CTRL + 12296] == 1 and mm[META + 16 * slot] == min(count + 1, (1 << 26) - 1)
        assert all(mm[target + 64 + 8 * i] == 0xE500 + i for i in COMPACT_WORDS)
    result['receiver_cases'] = len(receiver_steps); result['receiver_insns'] = receiver_steps
    # Verify owner-side receive (yreceive_owner + COPY832_EXPAND): copies 13 compact lines and expands
    # dup A^6 (+896..+927), K6_16/K6_4 col 1 (+928..+1023), and K6_16 cols 2..7 (+1280..+1663).
    OCTRL, OINBOX, OMETA = G + 0x7500000, G + 0x7510000, G + 0x7520000
    mmo = Mem(); oslot = 0; otag = TAG + (1 << 44) + 55
    mmo[OCTRL + 2048] = 1; mmo[OCTRL + 96] = FRAME; mmo[OCTRL + 104] = 0; mmo[OMETA + 16 * oslot + 8] = otag
    mmo[OINBOX] = oslot; mmo[OINBOX + 8] = otag; mmo[OINBOX + 16] = 9; mmo[OINBOX + 24] = 0
    put_payload(mmo, OINBOX, 0xF100)
    for _k6 in range(7): mmo[OINBOX + 800 + 8 * _k6] = (0x0100000000000000 * (_k6 + 1)) | (0x1234 << 9)
    for _k4 in range(5): mmo[OINBOX + 856 + 8 * _k4] = (0x0a00000000000000 + (1 << 56) * _k4) | (0x5678 << 7)
    owner_steps, _ = run('yreceive_owner', mmo)
    assert mmo[OCTRL + 12296] == 1 and mmo[OMETA + 16 * oslot] == 1
    assert all(mmo[FRAME + 64 + 8 * i] == mmo[OINBOX + 64 + 8 * i] for i in COMPACT_WORDS)
    for _w in range(4): assert mmo[FRAME + 896 + 8 * _w] == mmo[OINBOX + 768 + 8 * _w]
    for _k6 in range(7):
        _b6 = mmo[OINBOX + 800 + 8 * _k6]
        assert mmo[FRAME + 928 + 8 * _k6] == _b6 + 64
        for _c6 in range(2, 8): assert mmo[FRAME + 1280 + 64 * (_c6 - 2) + 8 * _k6] == _b6 + 64 * _c6
    for _c6 in range(2, 8): assert mmo[FRAME + 1280 + 64 * (_c6 - 2) + 56] == 0
    for _k4 in range(5): assert mmo[FRAME + 984 + 8 * _k4] == mmo[OINBOX + 856 + 8 * _k4] + 64
    result['owner_receiver_insns'] = owner_steps
    # Verify yreceive_owner rejects nonzero slot (enforcing 256-B owner_metadata slot-0 bound):
    mmo_bad = Mem(); mmo_bad[OCTRL + 2048] = 1; mmo_bad[OINBOX] = 1; mmo_bad[OINBOX + 8] = otag; mmo_bad[OMETA + 16 + 8] = otag
    run('yreceive_owner', mmo_bad); assert mmo_bad[OCTRL + 12296] == 2
    controls['owner_receiver_rejects_nonzero_slot'] = True
    for slot, wrong, sealed in [(1 << 26, False, False), (1 << 25, True, False), (1 << 25, False, True)]:
        mm = Mem(); tag = TAG + 42; mm[CTRL + 2048] = 1; mm[CTRL + 104] = int(sealed)
        mm[INBOX] = slot; mm[INBOX + 8] = tag; mm[META + slot * 16 + 8] = tag + int(wrong)
        run('yreceive', mm); assert mm[CTRL + 12296] == 2
    controls['receiver_rejects_oob_stale_sealed'] = True
    old = a64.a64_load(source.replace('lsr x8,x19,#26', 'lsr x8,x19,#19'))
    mm = Mem(); slot = 1 << 19; mm[CTRL + 2048] = 1; mm[INBOX] = slot; mm[INBOX + 8] = TAG + 7; mm[META + 16 * slot + 8] = TAG + 7
    run('yreceive', mm, alternate=old); assert mm[CTRL + 12296] == 2
    controls['old_receiver_rejects_valid_new_slot'] = True
    producer_steps = []
    for rel in (0, (1 << 19), 1 << 29, QMAX - 1, (1 << 32) - 1):
        mm = Mem(); first = 123456; k = first + rel; c = (1 << 52) - 1; u = (1 << 21) - 1
        mm[CB + 2240] = FRAME + 2048; mm[CB + 2248] = k; mm[CB + 2256] = c
        mm[CB + 2264] = u; mm[CB + 2272] = first; mm[CB + 2280] = (1 << 58) - 1
        mm[FRAME + 56] = c >> 10; put_payload(mm, FRAME, 0xB200)
        packets = []; steps, rr_prod = run('yproduce', mm, {'x29': CB, 'x4': 0x1000003d1, **{f'x{r_}': 0x8000 + r_ for r_ in range(19, 29)}}, dev=ack_device(mm, SRC, packets)); producer_steps.append(steps)
        assert rr_prod['x4'] == 0x1000003d1 and rr_prod['x29'] == CB and rr_prod['x30'] == SENT and rr_prod['sp'] == SP and all(rr_prod[f'x{r_}'] == 0x8000 + r_ for r_ in range(19, 29))
        expected = (rel >> 26, rel & (CAP - 1))
        assert packets[0][:2] == (c, expected[0])
        assert packets[0][2][0:2] == [expected[1], TAG | k]
        expectw3 = (c >> 10) | (u << 42)
        assert mm[FRAME + 1248] == expectw3 and mm[SRC + 8192 + 1248] == expectw3
        assert mm[CB + 2264] == u + 1
    result['producer_cases'] = 5; result['producer_insns'] = producer_steps
    old = a64.a64_load(source.replace('ubfx x9,x8,#26,#6', 'ubfx x9,x8,#19,#6').replace('and x8,x8,#0x3ffffff', 'and x8,x8,#0x7ffff'))
    mm = Mem(); mm[CB + 2240] = FRAME + 2048; mm[CB + 2248] = (1 << 29) + 1; mm[CB + 2272] = 1
    packets = []; run('yproduce', mm, {'x29': CB}, dev=ack_device(mm, SRC, packets), alternate=old)
    assert packets[0][1] == 0 and packets[0][2][0] == 0
    controls['old_producer_aliases_2p29_with_zero'] = True
    mm = Mem(); slot = CAP - 1; tag = TAG + (1 << 44) + 17; owner = (1 << 52) - 1; target = slot << 37
    mm[CTRL + 104] = 1; mm[CTRL + 224] = (owner << 6) | 63; mm[CTRL + 232] = 0
    mm[META + 16 * slot] = 1; mm[META + 16 * slot + 8] = tag; put_payload(mm, target, 0xC300)
    packets = []; steps, rr_rep = run('yreplay_request', mm, {'x0': slot, 'x1': tag, 'x2': owner, **{f'x{r_}': 0x9000 + r_ for r_ in range(19, 30)}}, dev=ack_device(mm, CTRL, packets))
    assert rr_rep['x30'] == SENT and rr_rep['sp'] == SP and all(rr_rep[f'x{r_}'] == 0x9000 + r_ for r_ in range(19, 30))
    assert packets[0][:2] == (owner, 0) and packets[0][2][:2] == [0, tag]
    assert all(mm[CTRL + 8192 + 64 + 8 * i] == 0xC300 + i for i in COMPACT_WORDS)
    assert mm[CTRL + 128] == target + 2048 and mm[CTRL + 56] == 1 and mm[CTRL + 192] == 0
    rep_aff = [None, steps, None, None]
    for _np in (0, 2, 3):
        _m2 = Mem(); _m2[CTRL + 104] = 1; _m2[CTRL + 224] = (owner << 6) | 63; _m2[CTRL + 232] = 0
        _m2[META + 16 * slot] = _np; _m2[META + 16 * slot + 8] = tag
        for _j in range(_np): put_payload(_m2, target + 2048 * _j, 0xD400 + 0x100 * _j)
        _pk2 = []; _st2, _r2 = run('yreplay_request', _m2, {'x0': slot, 'x1': tag, 'x2': owner, **{f'x{r_}': 0x9000 + r_ for r_ in range(19, 30)}}, dev=ack_device(_m2, CTRL, _pk2))
        _want_st = 34 if _np == 0 else (52 + 65 * _np)
        assert _st2 == _want_st and len(_pk2) == _np and _m2[CTRL + 56] == 1 and _r2['x30'] == SENT and _r2['sp'] == SP and all(_r2[f'x{r_}'] == 0x9000 + r_ for r_ in range(19, 30)), (_np, _st2, _want_st)
        rep_aff[_np] = _st2
    result['replay_one_payload_insns'] = steps; result['replay_affine_0_1_2_3'] = rep_aff
    # Verify ARMv8 LDAXR exclusive-monitor arming + 2-cycle WFE waits (1 stale ev0=1 + 1 monitor-clear wait = +8 insns)
    # on all 4 handshakes plus ycmd_bank replay command-4 dispatch (86 for n=0, 169 for n=1, 234 for n=2, +2 dispatch = 106 + 65*n):
    def _wfe_mon_wake(flag_addr):
        def _cb(mem_, a8_, ev_):
            assert a8_[0] == (flag_addr >> 11), (a8_[0], flag_addr >> 11)
            mem_.written_granules.clear()
            mem_[flag_addr] = 1
            assert (flag_addr >> 11) in mem_.written_granules
            ev_[0] = 1
        return _cb
    _mpw = Mem(); _mpw.defer_load_wake = True
    _mpw[CB + 2240] = FRAME + 2048; _mpw[CB + 2248] = 123456; _mpw[CB + 2256] = 7; _mpw[CB + 2264] = 0; _mpw[CB + 2272] = 123456; _mpw[CB + 2280] = 1
    _st_pw, _ = run('yproduce', _mpw, {'x29': CB, 'x4': 0x1000003d1}, wfe=_wfe_mon_wake(SRC + 16), ev0=1)
    assert _st_pw == max(producer_steps) + 8
    _mrw = Mem(); _mrw.defer_load_wake = True; _mrw[META + 8] = TAG + 1; _mrw[INBOX] = 0; _mrw[INBOX + 8] = TAG + 1
    _st_rw, _ = run('yreceive', _mrw, wfe=_wfe_mon_wake(CTRL + 2048), ev0=1)
    assert _st_rw == max(receiver_steps) + 8
    _mow = Mem(); _mow.defer_load_wake = True; _mow[OCTRL + 96] = FRAME; _mow[OMETA + 8] = otag; _mow[OINBOX] = 0; _mow[OINBOX + 8] = otag
    _st_ow, _ = run('yreceive_owner', _mow, wfe=_wfe_mon_wake(OCTRL + 2048), ev0=1)
    assert _st_ow == owner_steps + 8
    _mrpw1 = Mem(); _mrpw1.defer_load_wake = True; _mrpw1[CTRL + 104] = 1; _mrpw1[CTRL + 224] = (owner << 6) | 63; _mrpw1[META + 16 * slot] = 1; _mrpw1[META + 16 * slot + 8] = tag
    _st_rpw1, _ = run('yreplay_request', _mrpw1, {'x0': slot, 'x1': tag, 'x2': owner}, wfe=_wfe_mon_wake(CTRL + 16), ev0=1)
    assert _st_rpw1 == 52 + (65 + 8), _st_rpw1
    _mrpw = Mem(); _mrpw.defer_load_wake = True; _mrpw[CTRL + 104] = 1; _mrpw[CTRL + 224] = (owner << 6) | 63; _mrpw[META + 16 * slot] = 2; _mrpw[META + 16 * slot + 8] = tag
    _st_rpw2, _ = run('yreplay_request', _mrpw, {'x0': slot, 'x1': tag, 'x2': owner}, wfe=_wfe_mon_wake(CTRL + 16), ev0=1)
    assert _st_rpw2 == 52 + (65 + 8) + (65 + 4) and _st_rpw2 <= 52 + 2 * (65 + 8), _st_rpw2
    # Interleaved end-to-end receiver-sleeps-first ARMv8 LDAXR monitor-clear transport tests + concurrent-PE ERG isolation:
    # (A) yreceive (B) arms LDAXR on ERG-1 READY (+2048) & sleeps; yproduce (G) stamps w3, delivers via Page-3 doorbell (+12288) -> READY=1,
    #     arms LDAXR on ERG-0 ACK (+16) & sleeps; yreceive wakes, copies 13 compact lines into B_DATA[0], writes ACK_OUT (+12296) -> ACK=1, waking yproduce:
    _im_tag = TAG + 123456; _im_st = {'prod_done': False, 'rx_woke': False, 'prod_woke': False}
    _im_rx_sleep = Mem(); _im_rx_sleep.defer_load_wake = True
    _im_rx_sleep[CB + 2240] = FRAME + 2048; _im_rx_sleep[CB + 2248] = 123456; _im_rx_sleep[CB + 2256] = (1 << 10) | 7; _im_rx_sleep[CB + 2264] = 5; _im_rx_sleep[CB + 2272] = 123456; _im_rx_sleep[CB + 2280] = 1
    _im_rx_sleep[META + 8] = _im_tag; put_payload(_im_rx_sleep, FRAME, 0x7700)
    def _wfe_rx_clean(m_, mon_, ev_):
        assert mon_[0] == ((CTRL + 2048) >> 11) and m_[CTRL + 2048] == 0
        m_.written_granules.clear()
        def _b_p2b(off, val):
            if off == 12288 and val:
                for _w in range(256): m_[INBOX + 8 * _w] = m_[SRC + 8192 + 8 * _w]
                m_[CTRL + 2048] = 1
        def _b_b2p(off, val):
            if off == 12296 and val: m_[SRC + 16] = val
        def _wfe_prod_cb(mp_, monp_, evp_):
            assert monp_[0] == ((SRC + 16) >> 11) and mp_[SRC + 16] == 0
            assert ((CTRL + 2048) >> 11) in mp_.written_granules and mp_[CTRL + 2048] == 1
            _im_st['rx_woke'] = True
            mp_.written_granules.clear()
            run('yreceive', mp_, dev=(CTRL, 16384, _b_b2p, lambda: None, lambda: True))
            # Verify yreceive NEVER touched Bank B's ERG-0 ACK granule ((CTRL + 16) >> 11):
            assert ((CTRL + 16) >> 11) not in mp_.written_granules
            assert ((SRC + 16) >> 11) in mp_.written_granules and mp_[SRC + 16] == 1
            _im_st['prod_woke'] = True
            evp_[0] = 1
        run('yproduce', m_, {'x29': CB, 'x4': 0x1000003d1}, dev=(SRC, 16384, _b_p2b, lambda: None, lambda: True), wfe=_wfe_prod_cb)
        _im_st['prod_done'] = True
        m_[META + 0] = 0; m_[CTRL + 2048] = 1; ev_[0] = 1
    run('yreceive', _im_rx_sleep, dev=(CTRL, 16384, lambda off, val: None, lambda: None, lambda: True), wfe=_wfe_rx_clean)
    assert _im_st['rx_woke'] and _im_st['prod_woke'] and _im_st['prod_done']
    assert _im_rx_sleep[1248] == (1 | (5 << 42)) and all(_im_rx_sleep[64 + 8 * i] == 0x7700 + i for i in COMPACT_WORDS if i != 148)
    # (B) Interleaved yreplay_request (B) <-> yreceive_owner (G) monitor-clear + Bank-B ERG-1 isolation verification:
    _io = Mem(); _io.defer_load_wake = True; _io_st = {'rx_woke': False, 'rep_woke': False}
    _io[CTRL + 104] = 1; _io[CTRL + 224] = (owner << 6) | 63; _io[META + 16 * slot] = 1; _io[META + 16 * slot + 8] = tag
    _io[OCTRL + 96] = FRAME; _io[OMETA + 8] = tag; put_payload(_io, target, 0x6600)
    def _wfe_owner_clean(m_, mon_, ev_):
        assert mon_[0] == ((OCTRL + 2048) >> 11) and m_[OCTRL + 2048] == 0
        m_.written_granules.clear()
        def _b_b2o(off, val):
            if off == 12288 and val:
                for _w in range(256): m_[OINBOX + 8 * _w] = m_[CTRL + 8192 + 8 * _w]
                m_[OCTRL + 2048] = 1
        def _b_o2b(off, val):
            if off == 12296 and val: m_[CTRL + 16] = val
        def _wfe_rep_cb(mp_, monp_, evp_):
            assert monp_[0] == ((CTRL + 16) >> 11) and mp_[CTRL + 16] == 0
            # Verify yreplay_request NEVER wrote Bank B's sleeping yreceive ERG-1 READY granule ((CTRL + 2048) >> 11):
            assert ((CTRL + 2048) >> 11) not in mp_.written_granules
            assert ((OCTRL + 2048) >> 11) in mp_.written_granules and mp_[OCTRL + 2048] == 1
            _io_st['rx_woke'] = True
            mp_.written_granules.clear()
            run('yreceive_owner', mp_, dev=(OCTRL, 16384, _b_o2b, lambda: None, lambda: True))
            assert ((OCTRL + 16) >> 11) not in mp_.written_granules
            assert ((CTRL + 16) >> 11) in mp_.written_granules and mp_[CTRL + 16] == 1
            _io_st['rep_woke'] = True
            evp_[0] = 1
        run('yreplay_request', m_, {'x0': slot, 'x1': tag, 'x2': owner}, dev=(CTRL, 16384, _b_b2o, lambda: None, lambda: True), wfe=_wfe_rep_cb)
        assert ((CTRL + 2048) >> 11) not in m_.written_granules
        m_[OMETA + 0] = 0; m_[OCTRL + 2048] = 1; ev_[0] = 1
    run('yreceive_owner', _io, dev=(OCTRL, 16384, lambda off, val: None, lambda: None, lambda: True), wfe=_wfe_owner_clean)
    assert _io_st['rx_woke'] and _io_st['rep_woke'] and all(_io[FRAME + 64 + 8 * i] == 0x6600 + i for i in COMPACT_WORDS)
    # (B2) Concurrent-PE ERG isolation on G's command_source (ERG-2 CMD_READY +4120 vs ERG-3 DRIVER_FLAG +6144) and owner_receiver (ERG-0 vs ERG-1):
    assert len({(CTRL + 16) >> 11, (CTRL + 2048) >> 11, (CMDCTRL + 24) >> 11, (CMDCTRL + 2048) >> 11}) == 4
    _cg = Mem(); _GCMD = CMDSRC + 4096; _GCMDIN = G + 0x7610000
    _cg[_GCMD + 24] = 1; _cg[_GCMDIN + 0] = 6; _cg[_GCMDIN + 8] = 4; _cg[_GCMDIN + 16] = 11; _cg[_GCMDIN + 24] = 22
    _cg.written_granules.clear()
    run('ycmd_gen', _cg)
    assert ((_GCMD + 2048) >> 11) in _cg.written_granules and _cg[_GCMD + 2048] == 4 and _cg[_GCMD + 8208] == 1
    assert ((CMDSRC + 16) >> 11) not in _cg.written_granules and ((CMDSRC + 2048) >> 11) not in _cg.written_granules
    # Verify yworker_once clearing ERG-3 DRIVER_FLAG NEVER touches ERG-2 CMD_READY ((_GCMD + 24) >> 11):
    _cg.written_granules.clear()
    run('yworker_once', _cg, dev=ack_device(_cg, CMDSRC))
    assert ((_GCMD + 24) >> 11) not in _cg.written_granules and _cg[_GCMD + 2048] == 0
    controls['concurrent_pe_erg_isolation'] = True
    # (C) Negative control: ordinary LDR without LDAXR fails ARMv8 exclusive-monitor assertion:
    _no_ldaxr = a64.a64_load(source.replace('ldaxr x8,[x14]', 'ldr x8,[x14]', 2))
    _mbad = Mem(); _mbad.defer_load_wake = True
    _mbad[CB + 2240] = FRAME + 2048; _mbad[CB + 2248] = 123456; _mbad[CB + 2256] = 7; _mbad[CB + 2264] = 0; _mbad[CB + 2272] = 123456; _mbad[CB + 2280] = 1
    _ldr_failed = False
    try: run('yproduce', _mbad, {'x29': CB, 'x4': 0x1000003d1}, wfe=_wfe_mon_wake(SRC + 16), alternate=_no_ldaxr)
    except AssertionError: _ldr_failed = True
    assert _ldr_failed
    controls['ldr_without_ldaxr_fails_monitor_check'] = True
    controls['interleaved_ldaxr_archive_monitor_wakeups'] = True
    _cmd_rep = []
    for _np in (0, 1, 2):
        _mc = Mem(); _mc[CMDCTRL + 24] = 1; _mc[CTRL + 104] = 1; _mc[CTRL + 224] = (owner << 6) | 63
        _mc[META + 16 * slot] = _np; _mc[META + 16 * slot + 8] = tag
        for _o, _v in ((0, 4), (8, slot), (16, tag), (24, owner)): _mc[CMDIN + _o] = _v
        _sc, _ = run('ycmd_bank', _mc, dev=ack_device(_mc, CTRL))
        _cmd_rep.append(_sc)
    assert _cmd_rep == [86, 169, 234] and (_cmd_rep[1] - 65) + 2 == 106, _cmd_rep
    result['wfe_2cycle_insns'] = dict(yproduce=_st_pw, yreceive=_st_rw, yreceive_owner=_st_ow, yreplay_2=_st_rpw2)
    result['cmd_replay_0_1_2_insns'] = _cmd_rep
    assert steps == 52 + 65 and _st_pw + 1 + _st_rw + _st_ow + (65 + 8) + 4 <= 464, (_st_pw, _st_rw, _st_ow)
    mm = Mem(); mm[CMDCTRL + 24] = 1; mm[CTRL + 104] = 2
    for off, v in [(0, 1), (8, 1 << 44), (16, 3), (24, 99), (32, 1 << 58), (40, 0)]: mm[CMDIN + off] = v
    steps, _ = run('ycmd_bank', mm)
    assert mm[CTRL + 112] == 99 and mm[CMDCTRL + 8208] == 1
    assert [mm[META + 16 * i + 8] for i in range(3)] == [TAG + (1 << 44) + i for i in range(3)]
    result['command_begin3_insns'] = steps
    a, b = labels['yowner_round'][0], labels['yowner_group'][0]
    stop = next(i for i in range(a, b) if code[i] == ('ldr', ['x3', '[sp,#16]']))
    for rel in (1 << 29, QMAX - 1):
        mm = Mem(); packets = []; steps, _ = run('yowner_round', mm, {'x0': 123 + rel, 'x1': 123, 'x2': (1 << 52) - 1}, dev=ack_device(mm, CMDSRC, packets), stop=stop)
        expected_bank, expected_slot = divmod(rel, CAP)
        assert packets[0][:2] == ((((1 << 52) - 1) << 6) | expected_bank, ROLE_B_HI)
        assert packets[0][2][0:4] == [4, expected_slot, TAG | (123 + rel), (1 << 52) - 1]
    result['owner_request_prefix_insns'] = steps
    class SweepMem(Mem):
        def instruction(self, pc, op, args, regs, event):
            if pc == labels['ybs_owner'][0]: self[regs['sp'] + 48] = (1 << 52) - 1
    for q in (QMAX, 1 << 32):
        mm = SweepMem(); packets = []; first = (1 << 44) + 1
        steps, _ = run('ybank_sweep', mm, {'x0': 1, 'x1': first, 'x2': first + q - 1}, dev=ack_device(mm, CMDSRC, packets))
        nb = (q + CAP - 1) // CAP
        assert len(packets) == nb
        for i, (lo, hi, packet) in enumerate(packets):
            assert (lo, hi) == ((((1 << 52) - 1) << 6) | i, ROLE_B_HI)
            assert packet[:4] == [1, first + i * CAP, min(CAP, q - i * CAP), first]
            assert packet[4:6] == [1 << 58, 0]
        result['sweep_%s_banks_insns' % nb] = steps
    mm = Mem(); trapped = False
    try: run('ybank_sweep', mm, {'x0': 1, 'x1': 1, 'x2': (1 << 32) + 1})
    except AssertionError as e: trapped = 'UDF' in str(e)
    assert trapped; controls['sweep_rejects_over_2p32'] = True
    # Direct H -> G request decoders (reqh ordinary + reqh0 Phase 0) extracted unchanged from route.s.
    route = (root / 'kernels/route.s').read_text()
    H_BASE = (1 << 55) - (32 << 20)
    def materialize_h(txt):
        vals = {16: H_BASE, 32: H_BASE + 65536, 40: H_BASE + 2 * 65536, 48: H_BASE + 3 * 65536, 64: H_BASE + 4 * 65536}
        def sub(m):
            reg, kind = m.group(1), int(m.group(2)); v = vals[kind]
            return "\n".join(("mov" if j == 0 else "movk") + " " + reg + ",#" + str((v >> (16 * j)) & 65535) + ("" if j == 0 else ",lsl #" + str(16 * j)) for j in range(4))
        return re.sub(r"^CONST (x\d+),(\d+)\s*$", sub, txt, flags=re.M)
    macro = route[:route.index('.endm') + len('.endm')]
    req_start = route.index('.macro REQPUT_P4')
    req_end = route.index('.globl sendh')
    stub = """\n.text\ngeneric_send:\nmov x10,#0x10000\nldp x11,x12,[x0]\nstp x11,x12,[x10]\nldp x11,x12,[x0,#40]\nstp x11,x12,[x10,#16]\nldp x11,x12,[x0,#56]\nstp x11,x12,[x10,#32]\nret\n"""
    rq_prog = a64.a64_load(materialize_h(macro + '\n' + route[req_start:req_end] + stub))
    def decode_req(entry, w2_tagged, w3, alt=rq_prog):
        mm = Mem()
        mm[H_BASE + 24] = 0x123456789abcdef0; mm[H_BASE + 32] = 0xabcdef
        mm[0x20000] = 0x21000; mm[0x20008] = 0x21000
        mm[0x21000] = w2_tagged; mm[0x21008] = w3
        run(entry, mm, {'x0': 0x30000, 'x12': 0x20000, 'x9': 1, 'x13': 0x90000}, alternate=alt)
        assert mm[0x10010] == 0x123456789abcdef0 and mm[0x10018] == 0xabcdef
        assert mm[0x10020] == w2_tagged and mm[0x10028] == w3
        return mm[0x10000], mm[0x10008], mm[0x10020], mm[0x10028]
    count = 0
    for c in (0, 1023, 1024, (1 << 52) - 1):
        for member in (0, 63):
            for k in (1, 1 << 44, (1 << 44) + 1, 29952000000000, 1 << 45):
                for u in (0, (1 << 21) - 1):
                    w2 = (member << 3) | ((c & 1023) << 9) | (((k - 1) & ((1 << 45) - 1)) << 19)
                    w3 = (c >> 10) | (u << 42)
                    w2_emitted = w2 | 1  # bit-0 ordinary occupancy marker (preserves bit 63 = bit 44 of k-1!)
                    g_lo, g_hi, q_w2, q_w3 = decode_req('reqh', w2_emitted, w3)
                    assert (g_lo, g_hi) == (64 * c + member, 0)
                    # Decode k, c, member, u EXCLUSIVELY from the emitted bit-0-tagged (q_w2, q_w3)!
                    w2_clean = q_w2 & ~1
                    assert ((w2_clean >> 19) + 1) == k
                    assert (((w2_clean >> 9) & 1023) | ((q_w3 & ((1 << 42) - 1)) << 10)) == c
                    assert ((w2_clean >> 3) & 63) == member and (q_w3 >> 42) == u
                    count += 1
    oldrq = a64.a64_load(materialize_h((macro + '\n' + route[req_start:req_end] + stub).replace('ubfx x17,x3,#0,#42', 'ubfx x17,x3,#7,#35')))
    assert decode_req('reqh', 1, 128, oldrq)[:2] == (1 << 16, 0)
    controls['old_ordinary_decoder_wrong_value'] = True
    mining_max = 235600000 * 256 * 32736 - 1
    mining_stress = 256 * 23750000 * 256 * 32736 - 1
    for g in (0, (1 << 58) - 1):
        for idx in (0, 1 << 54, mining_max, mining_stress):
            assert decode_req('reqh0', g | (1 << 63), idx << 2)[:2] == (g, 0)
    result['ordinary_request_cases'] = count
    result['mining_request_cases'] = 8
    result['maximum_mining_index'] = mining_max
    result['stress_mining_index'] = mining_stress
    result['controls'] = controls; result['all_checks_pass'] = True
    return result

if __name__ == '__main__': print(json.dumps(check(), sort_keys=True))
