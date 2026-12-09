"""Exact scalar AArch64 (ARMv8.7-A +ls64 +lse +rng) flat 64-bit simulator.

Models standard flat 64-bit byte-addressed local RAM in [0, 2^64) per node,
plus five physically separate bounded 1-packet hardware FIFO ports mapped in a
standard 4 KiB MMIO window [PORT_BASE, PORT_BASE + 0x1000):
  - PORT_COL     (PORT_BASE + 0x000): 65-line (4,160 B) TX + 65-line (4,160 B) RX
  - PORT_ROW     (PORT_BASE + 0x100): 65-line (4,160 B) TX + 65-line (4,160 B) RX
  - PORT_YPIPE   (PORT_BASE + 0x200):  9-line (  576 B) TX +  9-line (  576 B) RX
  - PORT_BAR_COL (PORT_BASE + 0x300):  1-line (   64 B) TX +  1-line (   64 B) RX
  - PORT_BAR_ROW (PORT_BASE + 0x400):  1-line (   64 B) TX +  1-line (   64 B) RX
Total bounded FIFO storage per node: 18,048 B (17.75 KiB).

Each port supports BOTH single-instruction 64B FEAT_LS64 access (st64b at +0x40,
ld64b at +0xC0) AND the no-LS64 sequential scalar 8-word subaccess protocol
(four stp/str across +0x40..+0x78 committing the 64B line on +0x78; four ldp/ldr
across +0xC0..+0xF8 popping the 64B line on +0xF8).

Each core implements the standard ARMv8 1-bit Event Register + WFE wakeup
semantics driven solely by 0->1 transitions of RX_READY or TX_READY on its own
5 local ports (zero spurious wakeups, zero external barrier magic, zero races).
"""

from __future__ import annotations
import re
from collections import deque
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Tuple

MASK64 = (1 << 64) - 1
PORT_BASE = 0xFFFA_0000_0000_0000
PORT_END = PORT_BASE + 0x1000

PORT_COL_BASE = PORT_BASE + 0x000
PORT_ROW_BASE = PORT_BASE + 0x100
PORT_YPIPE_BASE = PORT_BASE + 0x200
PORT_BAR_COL_BASE = PORT_BASE + 0x300
PORT_BAR_ROW_BASE = PORT_BASE + 0x400

# Shared-T & Direct-Home MMIO latch registers inside [PORT_BASE + 0x800, PORT_BASE + 0x1000):
MMIO_LATCH_BASE = PORT_BASE + 0x800
H_LATCH_LO = PORT_BASE + 0x800       # 64b destination home node low word
H_LATCH_HI = PORT_BASE + 0x808       # 8b destination home node high word (bits [7:0])
H_LATCH_MODE = PORT_BASE + 0x810     # 1 = route HH & R2_OVERFLOW to latched home; 0 = local
H_OVF_CUR_REM = PORT_BASE + 0x840    # remote atomic LDADD cursor on latched home's R2_OVERFLOW
H_OVF_CUR_LOC = PORT_BASE + 0x848    # local R2_OVERFLOW cursor (byte offset / VA in [R2_OVF_BASE, R2_OVF_END))
POOL_LANE_LATCH = PORT_BASE + 0x880  # fixed (pool_id << 16) | lane_id written at boot
K6_LATCH_BASE = PORT_BASE + 0x900    # 16 x 64b bank-latch words for K6_96[0..7] and K6_103[0..4]
SQ_LATCH_MMIO = PORT_BASE + 0x980    # 3 x 64b scalar no-LS64 bank-latch words for SQ_0, SQ_1, SQ_2
Z5_LATCH_MMIO_BASE = 0xFFFA_0000_0000_8000  # 32 KiB scalar no-LS64 bank-latch window (64B/slot j: Z_0, Z_1, ZZ2_W2, Z2_0, Z2_1)
Z5_LATCH_MMIO_END = Z5_LATCH_MMIO_BASE + 512 * 64

# Shared-T flat-64 decode apertures & R2_OVERFLOW region:
HH_AP_END = 0xF800_0000_0000_0000
SQ0_AP_BASE = 0xF800_0000_0000_0000
SQ0_AP_END = 0xF880_0000_0000_0000
SQ1_AP_BASE = 0xF880_0000_0000_0000
SQ1_AP_END = 0xF900_0000_0000_0000
SQ2_AP_BASE = 0xF900_0000_0000_0000
SQ2_AP_END = 0xFA00_0000_0000_0000
K6_96_AP_BASE = 0xFA00_0000_0000_0000
K6_96_WIN_BYTES = 1 << 46            # 64 TiB/window (2^32 rows x 16 KiB)
K6_96_AP_END = K6_96_AP_BASE + 8 * K6_96_WIN_BYTES
K6_103_AP_BASE = 0xFA10_0000_0000_0000
K6_103_WIN_BYTES = 1 << 51           # 2 PiB/window (2^39 rows x 4 KiB)
K6_103_AP_END = K6_103_AP_BASE + 5 * K6_103_WIN_BYTES
Z5_AP_BASE = 0xFB00_0000_0000_0000
Z5_SLOT_BYTES = 1 << 47              # 128 TiB per X_j (j = 0..479): Z0(+0,32T), Z20(+32T,32T), Z1(+64T,16T), Z21(+80T,16T), ZZ2(+96T,16T)
Z5_MAX_SLOTS = 512
Z5_AP_END = Z5_AP_BASE + Z5_MAX_SLOTS * Z5_SLOT_BYTES
R2_OVF_BASE = 0xFFB0_0000_0000_0000
R2_OVF_END = 0xFFC0_0000_0000_0000
TBLD_AP_BASE = 0xFFD0_0000_0000_0000
TBLD_AP_END = 0xFFE0_0000_0000_0000

# Per-port register offsets within each 0x100-byte aperture:
#   +0x00 TX_PEER : 64b write starts a TX packet to 48b peer = val & 0xFFFFFFFFFFFF with
#                   n_lines = (val >> 48) or default_lines (asserts TX_READY == 1).
#   +0x10 STATUS  : 64b read returns bit0=TX_READY | (bit1=RX_READY << 1).
#   +0x40 TX_DATA : 64B st64b pushes one 64B line into the 1-packet TX FIFO.
#   +0x80 RX_PEER : 64b read returns sender peer id for the resident RX packet.
#   +0xC0 RX_DATA : 64B ld64b pops one 64B line from the 1-packet RX FIFO.
OFF_TX_PEER = 0x00
OFF_STATUS = 0x10
OFF_TX_DATA = 0x40
OFF_RX_PEER = 0x80
OFF_RX_DATA = 0xC0

PORT_TX_PEER = PORT_COL_BASE + OFF_TX_PEER
PORT_STATUS = PORT_COL_BASE + OFF_STATUS
PORT_TX_DATA = PORT_COL_BASE + OFF_TX_DATA
PORT_RX_PEER = PORT_COL_BASE + OFF_RX_PEER
PORT_RX_DATA = PORT_COL_BASE + OFF_RX_DATA


class BoundedPort:
    """Strict 1-packet TX / 1-packet RX bounded hardware FIFO channel."""

    def __init__(
        self,
        default_lines: int,
        max_lines: int,
        name: str = "port",
        tx_sink: Optional[List[Tuple[int, List[Tuple[int, ...]]]]] = None,
    ) -> None:
        assert 1 <= default_lines <= max_lines
        self.default_lines = default_lines
        self.max_lines = max_lines
        self.name = name
        # Optional immediate sink ONLY for standalone single-kernel arithmetic tests.
        # Concurrent mesh simulations ALWAYS use tx_sink=None (strict 1-packet backpressure).
        self.tx_sink = tx_sink

        # TX 1-packet FIFO state: "empty" | "building" | "committed"
        self.tx_state: str = "empty"
        self.tx_peer: int = 0
        self.tx_expected_lines: int = 0
        self.tx_buf: List[Tuple[int, ...]] = []

        # RX 1-packet FIFO state
        self.rx_occupied: bool = False
        self.rx_peer: int = 0
        self.rx_buf: deque[Tuple[int, ...]] = deque()

        # Sequential 8-word scalar subaccess staging (no-LS64 protocol on +0x40..+0x78 / +0xC0..+0xF8)
        self._tx_sub_words: List[int] = []
        self._rx_sub_idx: int = 0

        # Accounting
        self.tx_packets_sent: int = 0
        self.rx_packets_recvd: int = 0
        self.tx_transitions: int = 0
        self.rx_transitions: int = 0

    @property
    def tx_ready(self) -> bool:
        return self.tx_state == "empty"

    @property
    def tx_committed(self) -> bool:
        return self.tx_state == "committed"

    @property
    def rx_ready(self) -> bool:
        return self.rx_occupied

    def can_accept_rx(self) -> bool:
        return not self.rx_occupied

    def total_fifo_bytes(self) -> int:
        return 2 * self.max_lines * 64

    def status(self) -> int:
        return (2 if self.rx_occupied else 0) | (1 if self.tx_state == "empty" else 0)

    def set_tx_peer(self, raw_val: int) -> None:
        assert self.tx_state == "empty", (
            f"{self.name}: TX FIFO overflow (tx_state={self.tx_state}, "
            f"peer={self.tx_peer}, lines={len(self.tx_buf)}/{self.tx_expected_lines})"
        )
        raw_val &= MASK64
        peer = raw_val & 0xFFFF_FFFF_FFFF
        n_lines = (raw_val >> 48) & 0xFFFF
        if n_lines == 0:
            n_lines = self.default_lines
        assert 1 <= n_lines <= self.max_lines, (
            f"{self.name}: invalid packet length {n_lines} (max {self.max_lines})"
        )
        self.tx_peer = peer
        self.tx_expected_lines = n_lines
        self.tx_buf = []
        self._tx_sub_words = []
        self.tx_state = "building"

    def push_tx_64b(self, words: Tuple[int, ...]) -> None:
        assert len(words) == 8
        assert not self._tx_sub_words, f"{self.name}: st64b mixed with partial scalar TX subaccess"
        assert self.tx_state == "building", (
            f"{self.name}: TX data push when tx_state={self.tx_state}"
        )
        assert len(self.tx_buf) < self.tx_expected_lines, (
            f"{self.name}: TX line overflow ({len(self.tx_buf)} >= {self.tx_expected_lines})"
        )
        self.tx_buf.append(tuple(w & MASK64 for w in words))
        if len(self.tx_buf) == self.tx_expected_lines:
            self.tx_state = "committed"
            if self.tx_sink is not None:
                pkt = self.take_committed_tx()
                self.tx_sink.append(pkt)

    def push_tx_word(self, word_idx: int, val: int) -> None:
        """no-LS64 scalar TX subaccess: sequential writes to +0x40..+0x78; word 7 commits line."""
        assert self.tx_state == "building", f"{self.name}: scalar TX word in tx_state={self.tx_state}"
        assert word_idx == len(self._tx_sub_words), (
            f"{self.name}: out-of-order scalar TX subaccess word {word_idx} != expected {len(self._tx_sub_words)}"
        )
        self._tx_sub_words.append(val & MASK64)
        if len(self._tx_sub_words) == 8:
            words = tuple(self._tx_sub_words)
            self._tx_sub_words = []
            self.push_tx_64b(words)

    def take_committed_tx(self) -> Tuple[int, List[Tuple[int, ...]]]:
        assert self.tx_state == "committed", f"{self.name}: take_committed_tx in state {self.tx_state}"
        peer = self.tx_peer
        lines = self.tx_buf
        self.tx_buf = []
        self.tx_expected_lines = 0
        self.tx_state = "empty"
        self.tx_packets_sent += 1
        self.tx_transitions += 1
        return peer, lines

    def deliver_rx(self, src_peer: int, lines: List[Tuple[int, ...]]) -> None:
        assert not self.rx_occupied, f"{self.name}: RX FIFO overflow (already occupied)"
        assert 1 <= len(lines) <= self.max_lines, (
            f"{self.name}: RX packet length {len(lines)} exceeds max {self.max_lines}"
        )
        self.rx_peer = src_peer & 0xFFFF_FFFF_FFFF
        self.rx_buf = deque(tuple(w & MASK64 for w in ln) for ln in lines)
        self.rx_occupied = True
        self.rx_packets_recvd += 1
        self.rx_transitions += 1

    def read_rx_peer(self) -> int:
        assert self.rx_occupied, f"{self.name}: RX_PEER read on empty RX FIFO"
        return self.rx_peer

    def pop_rx_64b(self) -> Tuple[int, ...]:
        assert self.rx_occupied and self.rx_buf, f"{self.name}: RX_DATA underflow"
        assert self._rx_sub_idx == 0, f"{self.name}: ld64b mixed with partial scalar RX subaccess"
        ln = self.rx_buf.popleft()
        if not self.rx_buf:
            self.rx_occupied = False
        return ln

    def pop_rx_word(self, word_idx: int) -> int:
        """no-LS64 scalar RX subaccess: sequential reads from +0xC0..+0xF8; word 7 pops line."""
        assert self.rx_occupied and self.rx_buf, f"{self.name}: scalar RX underflow"
        assert word_idx == self._rx_sub_idx, (
            f"{self.name}: out-of-order scalar RX subaccess word {word_idx} != expected {self._rx_sub_idx}"
        )
        val = self.rx_buf[0][word_idx]
        self._rx_sub_idx += 1
        if self._rx_sub_idx == 8:
            self._rx_sub_idx = 0
            self.pop_rx_64b()
        return val


class PortBank:
    """Five physically separate bounded-FIFO ports in [PORT_BASE, PORT_BASE+0x1000)."""

    def __init__(
        self,
        tx_sinks: Optional[Dict[str, List[Tuple[int, List[Tuple[int, ...]]]]]] = None,
    ) -> None:
        sinks = tx_sinks or {}
        self.col = BoundedPort(64, 65, "PORT_COL", tx_sink=sinks.get("col"))
        self.row = BoundedPort(64, 65, "PORT_ROW", tx_sink=sinks.get("row"))
        self.yp = BoundedPort(9, 9, "PORT_YPIPE", tx_sink=sinks.get("yp"))
        self.bar_col = BoundedPort(1, 1, "PORT_BAR_COL", tx_sink=sinks.get("bar_col"))
        self.bar_row = BoundedPort(1, 1, "PORT_BAR_ROW", tx_sink=sinks.get("bar_row"))
        self._by_base: Dict[int, BoundedPort] = {
            PORT_COL_BASE: self.col,
            PORT_ROW_BASE: self.row,
            PORT_YPIPE_BASE: self.yp,
            PORT_BAR_COL_BASE: self.bar_col,
            PORT_BAR_ROW_BASE: self.bar_row,
        }

    def all_ports(self) -> Tuple[BoundedPort, ...]:
        return (self.col, self.row, self.yp, self.bar_col, self.bar_row)

    def total_fifo_bytes(self) -> int:
        return sum(p.total_fifo_bytes() for p in self.all_ports())

    def _resolve(self, addr: int) -> Tuple[BoundedPort, int]:
        base = addr & ~0xFF
        off = addr & 0xFF
        assert base in self._by_base, f"Bad port MMIO address {hex(addr)}"
        return self._by_base[base], off

    def load64(self, addr: int) -> int:
        port, off = self._resolve(addr)
        if off == OFF_STATUS:
            return port.status()
        if off == OFF_RX_PEER:
            return port.read_rx_peer()
        if OFF_RX_DATA <= off < OFF_RX_DATA + 64 and (off & 7) == 0:
            return port.pop_rx_word((off - OFF_RX_DATA) >> 3)
        raise AssertionError(f"Bad port load64 {hex(addr)}")

    def store64(self, addr: int, val: int) -> None:
        port, off = self._resolve(addr)
        if off == OFF_TX_PEER:
            port.set_tx_peer(val)
            return
        if OFF_TX_DATA <= off < OFF_TX_DATA + 64 and (off & 7) == 0:
            port.push_tx_word((off - OFF_TX_DATA) >> 3, val)
            return
        raise AssertionError(f"Bad port store64 {hex(addr)}")

    def load64b(self, addr: int) -> Tuple[int, ...]:
        port, off = self._resolve(addr)
        assert off == OFF_RX_DATA, f"Bad port ld64b {hex(addr)}"
        return port.pop_rx_64b()

    def store64b(self, addr: int, vals: Tuple[int, ...]) -> None:
        port, off = self._resolve(addr)
        assert off == OFF_TX_DATA, f"Bad port st64b {hex(addr)}"
        port.push_tx_64b(vals)


class FlatMemory:
    """Standard flat 64-bit byte-addressed local memory in [0, 2^64)."""

    def __init__(self, ports: Optional[PortBank] = None) -> None:
        self.words: Dict[int, int] = {}  # 8-byte aligned addr -> uint64
        self.ports = ports
        self.zva_count = 0
        self.ld64b_count = 0
        self.st64b_count = 0
        self.ldadd_count = 0
        self.casp_count = 0

    def _check_addr(self, addr: int, align: int) -> int:
        addr &= MASK64
        assert addr % align == 0, f"Unaligned access {hex(addr)} (align {align})"
        return addr

    def load64(self, addr: int) -> int:
        a = self._check_addr(addr, 8)
        if PORT_BASE <= a < PORT_END:
            assert self.ports is not None, f"Port MMIO access {hex(a)} with no PortBank"
            return self.ports.load64(a)
        return self.words.get(a, 0)

    def store64(self, addr: int, val: int) -> None:
        a = self._check_addr(addr, 8)
        v = val & MASK64
        if PORT_BASE <= a < PORT_END:
            assert self.ports is not None, f"Port MMIO access {hex(a)} with no PortBank"
            self.ports.store64(a, v)
            return
        if v == 0:
            self.words.pop(a, None)
        else:
            self.words[a] = v

    def load64b(self, addr: int) -> Tuple[int, ...]:
        a = self._check_addr(addr, 64)
        self.ld64b_count += 1
        if PORT_BASE <= a < PORT_END:
            assert self.ports is not None, f"Port MMIO access {hex(a)} with no PortBank"
            return self.ports.load64b(a)
        return tuple(self.words.get((a + 8 * i) & MASK64, 0) for i in range(8))

    def store64b(self, addr: int, vals: Tuple[int, ...]) -> None:
        a = self._check_addr(addr, 64)
        assert len(vals) == 8
        self.st64b_count += 1
        if PORT_BASE <= a < PORT_END:
            assert self.ports is not None, f"Port MMIO access {hex(a)} with no PortBank"
            self.ports.store64b(a, vals)
            return
        for i, v in enumerate(vals):
            self.store64((a + 8 * i) & MASK64, v)

    def ldadd64(self, addr: int, delta: int) -> int:
        a = self._check_addr(addr, 8)
        assert not (PORT_BASE <= a < PORT_END), "ldadd forbidden on MMIO port"
        self.ldadd_count += 1
        old = self.words.get(a, 0)
        new = (old + delta) & MASK64
        if new == 0:
            self.words.pop(a, None)
        else:
            self.words[a] = new
        return old

    def casp128(self, addr: int, exp0: int, exp1: int, new0: int, new1: int) -> Tuple[int, int]:
        a = self._check_addr(addr, 16)
        assert not (PORT_BASE <= a < PORT_END), "casp forbidden on MMIO port"
        self.casp_count += 1
        cur0 = self.words.get(a, 0)
        cur1 = self.words.get((a + 8) & MASK64, 0)
        if cur0 == (exp0 & MASK64) and cur1 == (exp1 & MASK64):
            self.store64(a, new0)
            self.store64((a + 8) & MASK64, new1)
        return cur0, cur1

    def dc_zva_2048(self, addr: int) -> None:
        a = (addr & MASK64) & ~2047
        assert not (PORT_BASE <= a < PORT_END), "dc zva forbidden on MMIO port"
        self.zva_count += 1
        for off in range(0, 2048, 8):
            self.words.pop((a + off) & MASK64, None)

    def write_u256(self, addr: int, val: int) -> None:
        for i in range(4):
            self.store64(addr + 8 * i, (val >> (64 * i)) & MASK64)

    def read_u256(self, addr: int) -> int:
        out = 0
        for i in range(4):
            out |= self.load64(addr + 8 * i) << (64 * i)
        return out

    def write_node_ctx(
        self,
        ctx_addr: int,
        h2_ptrs: int = 0,
        hh_base: int = 0,
        cand_base: int = 0,
        cand_cnt_ptr: int = 0,
        cand_cap: int = 0,
    ) -> None:
        """Populate the uniform 64B NodeCtx structure expected by all assembled kernels."""
        fields = (
            PORT_COL_BASE,
            PORT_ROW_BASE,
            PORT_YPIPE_BASE,
            h2_ptrs,
            hh_base,
            cand_base,
            cand_cnt_ptr,
            cand_cap,
        )
        for i, v in enumerate(fields):
            self.store64(ctx_addr + 8 * i, v)


class SharedTBankStore:
    """Sparse backing store + strict builder provenance tracker for passive shared-T table banks."""

    def __init__(self, require_provenance: bool = False) -> None:
        self.data: Dict[Tuple[str, int, int], int] = {}
        self.built: set[Tuple[str, int, int]] = set()
        self.require_provenance = require_provenance
        self.reads_by_family: Dict[str, int] = {}
        self.writes_by_family: Dict[str, int] = {}

    def write_word(self, fam: str, bank: int, byte_off: int, val: int, mark_built: bool = True) -> None:
        assert (byte_off & 7) == 0
        key = (fam, bank, byte_off)
        v = val & MASK64
        if v == 0:
            self.data.pop(key, None)
        else:
            self.data[key] = v
        if mark_built:
            self.built.add(key)
            self.writes_by_family[fam] = self.writes_by_family.get(fam, 0) + 1

    def read_word(self, fam: str, bank: int, byte_off: int) -> int:
        assert (byte_off & 7) == 0
        key = (fam, bank, byte_off)
        if self.require_provenance:
            assert key in self.built, f"Unbuilt shared-T word read: fam={fam} bank={hex(bank)} off={hex(byte_off)}"
        self.reads_by_family[fam] = self.reads_by_family.get(fam, 0) + 1
        return self.data.get(key, 0)


class SharedTDirectHomeMemory(FlatMemory):
    """Flat-64 node memory with passive shared-T decode apertures and H_LATCH direct-home atomics."""

    def __init__(
        self,
        t_store: SharedTBankStore,
        home_mems: Optional[Dict[Tuple[int, int], "SharedTDirectHomeMemory"]] = None,
        self_home_id: Tuple[int, int] = (0, 0),
        pool_lane: int = 0,
        ports: Optional[PortBank] = None,
    ) -> None:
        super().__init__(ports=ports)
        self.t_store = t_store
        self.home_mems = home_mems if home_mems is not None else {}
        self.self_home_id = self_home_id
        self.home_mems.setdefault(self_home_id, self)
        self.pool_lane = pool_lane
        self.h_latch_lo = self_home_id[0]
        self.h_latch_hi = self_home_id[1]
        self.h_latch_mode = 0
        self.ovf_cur = R2_OVF_BASE
        self.k6_latches = [0] * 16
        self.sq_latches = [0, 0, 0]
        self.z_latches: Dict[Tuple[int, str], int] = {}
        self._tbld_binding: Optional[Tuple[str, int, int]] = None  # (fam, bank_key, base_byte_off)

    def bind_builder_aperture(self, fam: str, bank_key: int, base_byte_off: int = 0) -> int:
        """Map [TBLD_AP_BASE, TBLD_AP_END) to (fam, bank_key, base_byte_off + (a - TBLD_AP_BASE)) for T builders."""
        self._tbld_binding = (fam, bank_key, base_byte_off)
        return TBLD_AP_BASE

    def unbind_builder_aperture(self) -> None:
        self._tbld_binding = None

    def _target_home(self) -> "SharedTDirectHomeMemory":
        if self.h_latch_mode == 0:
            return self
        hid = (self.h_latch_lo & MASK64, self.h_latch_hi & 0xFF)
        if hid not in self.home_mems:
            self.home_mems[hid] = SharedTDirectHomeMemory(
                self.t_store, home_mems=self.home_mems, self_home_id=hid
            )
        return self.home_mems[hid]

    def _decode_t_aperture(self, a: int) -> Optional[Tuple[str, int, int]]:
        if SQ0_AP_BASE <= a < SQ0_AP_END:
            return ("SQ_0", self.sq_latches[0], a - SQ0_AP_BASE)
        if SQ1_AP_BASE <= a < SQ1_AP_END:
            return ("SQ_1", self.sq_latches[1], a - SQ1_AP_BASE)
        if SQ2_AP_BASE <= a < SQ2_AP_END:
            return ("SQ_2", self.sq_latches[2], a - SQ2_AP_BASE)
        if K6_96_AP_BASE <= a < K6_96_AP_END:
            off = a - K6_96_AP_BASE
            w = off // K6_96_WIN_BYTES
            roff = off % K6_96_WIN_BYTES
            return (f"K6_96_{w}", (self.pool_lane << 64) | self.k6_latches[w], roff)
        if K6_103_AP_BASE <= a < K6_103_AP_END:
            off = a - K6_103_AP_BASE
            w = off // K6_103_WIN_BYTES
            roff = off % K6_103_WIN_BYTES
            return (f"K6_103_{w}", (self.pool_lane << 64) | self.k6_latches[8 + w], roff)
        if Z5_AP_BASE <= a < Z5_AP_END:
            off = a - Z5_AP_BASE
            j = off // Z5_SLOT_BYTES
            sub = off % Z5_SLOT_BYTES
            if sub < (1 << 45):
                sub_name, roff = "Z_0", sub
            elif sub < (1 << 46):
                sub_name, roff = "Z2_0", sub - (1 << 45)
            elif sub < (1 << 46) + (1 << 44):
                sub_name, roff = "Z_1", sub - (1 << 46)
            elif sub < (1 << 46) + (2 << 44):
                sub_name, roff = "Z2_1", sub - ((1 << 46) + (1 << 44))
            elif sub < (1 << 46) + (3 << 44):
                sub_name, roff = "ZZ2_W2", sub - ((1 << 46) + (2 << 44))
            else:
                raise AssertionError(f"Unmapped Z5 sub-offset {hex(sub)} in slot j={j}")
            bval = self.z_latches.get((j, sub_name), 0)
            return (sub_name, (((self.pool_lane << 16) | j) << 64) | bval, roff)
        return None

    def load64(self, addr: int) -> int:
        a = self._check_addr(addr, 8)
        if MMIO_LATCH_BASE <= a < PORT_END:
            if a == H_LATCH_LO:
                return self.h_latch_lo
            if a == H_LATCH_HI:
                return self.h_latch_hi
            if a == H_LATCH_MODE:
                return self.h_latch_mode
            if a == H_OVF_CUR_LOC:
                return self.ovf_cur
            if a == POOL_LANE_LATCH:
                return self.pool_lane
            if K6_LATCH_BASE <= a < K6_LATCH_BASE + 128:
                return self.k6_latches[(a - K6_LATCH_BASE) >> 3]
            if SQ_LATCH_MMIO <= a < SQ_LATCH_MMIO + 24:
                return self.sq_latches[(a - SQ_LATCH_MMIO) >> 3]
            raise AssertionError(f"Bad latch MMIO load64 {hex(a)}")
        if Z5_LATCH_MMIO_BASE <= a < Z5_LATCH_MMIO_END:
            off = a - Z5_LATCH_MMIO_BASE
            j, widx = off >> 6, (off & 63) >> 3
            names = ("Z_0", "Z_1", "ZZ2_W2", "Z2_0", "Z2_1")
            assert widx < 5, f"Unmapped Z5_LATCH_MMIO word {widx} at {hex(a)}"
            return self.z_latches.get((j, names[widx]), 0)
        t_dec = self._decode_t_aperture(a)
        if t_dec is not None:
            return self.t_store.read_word(*t_dec)
        if TBLD_AP_BASE <= a < TBLD_AP_END:
            assert self._tbld_binding is not None, "TBLD aperture read while unbound"
            fam, bkey, boff = self._tbld_binding
            return self.t_store.read_word(fam, bkey, boff + (a - TBLD_AP_BASE))
        if a < HH_AP_END or R2_OVF_BASE <= a < R2_OVF_END:
            hm = self._target_home()
            if hm is not self:
                return FlatMemory.load64(hm, a)
        return super().load64(a)

    def store64(self, addr: int, val: int) -> None:
        a = self._check_addr(addr, 8)
        v = val & MASK64
        if MMIO_LATCH_BASE <= a < PORT_END:
            if a == H_LATCH_LO:
                self.h_latch_lo = v
                return
            if a == H_LATCH_HI:
                self.h_latch_hi = v & 0xFF
                return
            if a == H_LATCH_MODE:
                self.h_latch_mode = v
                return
            if a == H_OVF_CUR_REM:
                hm = self._target_home()
                hm.ovf_cur = v
                return
            if a == H_OVF_CUR_LOC:
                self.ovf_cur = v
                return
            if a == POOL_LANE_LATCH:
                self.pool_lane = v
                return
            if K6_LATCH_BASE <= a < K6_LATCH_BASE + 128:
                self.k6_latches[(a - K6_LATCH_BASE) >> 3] = v
                return
            if SQ_LATCH_MMIO <= a < SQ_LATCH_MMIO + 24:
                self.sq_latches[(a - SQ_LATCH_MMIO) >> 3] = v
                return
            raise AssertionError(f"Bad latch MMIO store64 {hex(a)}")
        if Z5_LATCH_MMIO_BASE <= a < Z5_LATCH_MMIO_END:
            off = a - Z5_LATCH_MMIO_BASE
            j, widx = off >> 6, (off & 63) >> 3
            names = ("Z_0", "Z_1", "ZZ2_W2", "Z2_0", "Z2_1")
            assert widx < 5, f"Unmapped Z5_LATCH_MMIO store word {widx} at {hex(a)}"
            self.z_latches[(j, names[widx])] = v
            return
        if TBLD_AP_BASE <= a < TBLD_AP_END:
            assert self._tbld_binding is not None, "TBLD aperture write while unbound"
            fam, bkey, boff = self._tbld_binding
            self.t_store.write_word(fam, bkey, boff + (a - TBLD_AP_BASE), v, mark_built=True)
            return
        assert self._decode_t_aperture(a) is None, f"Illegal scalar store64 into read-only T aperture {hex(a)}"
        if a < HH_AP_END or R2_OVF_BASE <= a < R2_OVF_END:
            hm = self._target_home()
            if hm is not self:
                FlatMemory.store64(hm, a, v)
                return
        super().store64(a, v)

    def load64b(self, addr: int) -> Tuple[int, ...]:
        a = self._check_addr(addr, 64)
        t_dec = self._decode_t_aperture(a)
        if t_dec is not None:
            self.ld64b_count += 1
            fam, bkey, roff = t_dec
            return tuple(self.t_store.read_word(fam, bkey, roff + 8 * i) for i in range(8))
        if a < HH_AP_END or R2_OVF_BASE <= a < R2_OVF_END:
            hm = self._target_home()
            if hm is not self:
                self.ld64b_count += 1
                return tuple(FlatMemory.load64(hm, a + 8 * i) for i in range(8))
        return super().load64b(a)

    def store64b(self, addr: int, vals: Tuple[int, ...]) -> None:
        a = self._check_addr(addr, 64)
        assert len(vals) == 8
        # Multi-latch ST64B writes on SQ0_AP_BASE, Z_0(j) base, Z2_0(j) base, and K6_LATCH_BASE:
        if a == SQ0_AP_BASE:
            self.st64b_count += 1
            self.sq_latches[0] = vals[0] & MASK64
            self.sq_latches[1] = vals[2] & MASK64
            self.sq_latches[2] = vals[4] & MASK64
            return
        if Z5_AP_BASE <= a < Z5_AP_END:
            off = a - Z5_AP_BASE
            j = off // Z5_SLOT_BYTES
            sub = off % Z5_SLOT_BYTES
            if sub == 0:
                self.st64b_count += 1
                # Tri-latch Z_0(j)=w0, Z_1(j)=w3, ZZ2_W2(j)=w4!
                self.z_latches[(j, "Z_0")] = vals[0] & MASK64
                self.z_latches[(j, "Z_1")] = vals[3] & MASK64
                self.z_latches[(j, "ZZ2_W2")] = vals[4] & MASK64
                return
            if sub == (1 << 45):
                self.st64b_count += 1
                # Bi-latch Z2_0(j)=w0, Z2_1(j)=w3!
                self.z_latches[(j, "Z2_0")] = vals[0] & MASK64
                self.z_latches[(j, "Z2_1")] = vals[3] & MASK64
                return
            raise AssertionError(f"Illegal ST64B offset {hex(sub)} in Z5 slot j={j}")
        if K6_LATCH_BASE <= a <= K6_LATCH_BASE + 64:
            self.st64b_count += 1
            base_idx = (a - K6_LATCH_BASE) >> 3
            for i in range(8):
                self.k6_latches[base_idx + i] = vals[i] & MASK64
            return
        if TBLD_AP_BASE <= a < TBLD_AP_END:
            assert self._tbld_binding is not None, "TBLD aperture st64b while unbound"
            self.st64b_count += 1
            fam, bkey, boff = self._tbld_binding
            roff = boff + (a - TBLD_AP_BASE)
            for i in range(8):
                self.t_store.write_word(fam, bkey, roff + 8 * i, vals[i], mark_built=True)
            return
        super().store64b(a, vals)

    def ldadd64(self, addr: int, delta: int) -> int:
        a = self._check_addr(addr, 8)
        if a == H_OVF_CUR_REM:
            self.ldadd_count += 1
            hm = self._target_home()
            old = hm.ovf_cur
            if old < R2_OVF_END:
                hm.ovf_cur = min(R2_OVF_END, (old + (delta & MASK64)) & MASK64)
            return old
        return super().ldadd64(a, delta)

    def casp128(self, addr: int, exp0: int, exp1: int, new0: int, new1: int) -> Tuple[int, int]:
        a = self._check_addr(addr, 16)
        if a < HH_AP_END:
            hm = self._target_home()
            if hm is not self:
                self.casp_count += 1
                cur0 = FlatMemory.load64(hm, a)
                cur1 = FlatMemory.load64(hm, a + 8)
                if cur0 == (exp0 & MASK64) and cur1 == (exp1 & MASK64):
                    FlatMemory.store64(hm, a, new0)
                    FlatMemory.store64(hm, a + 8, new1)
                return cur0, cur1
        return super().casp128(a, exp0, exp1, new0, new1)


def _parse_reg(tok: str) -> int:
    t = tok.strip().lower()
    if t in ("xzr", "wzr"):
        return 31
    if t == "sp":
        return 32
    if t == "lr":
        return 30
    assert t[0] in ("x", "w") and t[1:].isdigit(), f"Bad reg: {tok!r}"
    n = int(t[1:])
    assert 0 <= n <= 30, f"Reg out of range: {tok!r}"
    return n


def _parse_imm(tok: str) -> int:
    t = tok.strip()
    if t.startswith("#"):
        t = t[1:].strip()
    return int(t, 0)


def _split_ops(s: str) -> List[str]:
    out: List[str] = []
    depth = 0
    cur: List[str] = []
    for ch in s:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if ch == "," and depth == 0:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        out.append("".join(cur).strip())
    return out


@dataclass
class CoreState:
    """Architectural state of one scalar AArch64 core with ARMv8 Event Register."""

    mem: FlatMemory
    pc: int = MASK64
    regs: List[int] = field(default_factory=lambda: [0] * 33)
    N: int = 0
    Z: int = 0
    C: int = 0
    V: int = 0
    rndr_fn: Optional[Callable[[], int]] = None
    steps: int = 0
    wfe_count: int = 0
    wfe_sleeps: int = 0
    waiting_wfe: bool = False
    event_reg: bool = False
    halted: bool = False

    def signal_event(self) -> bool:
        """ARMv8 port 0->1 event: wakes sleeping core or sets 1-bit Event Register."""
        if self.waiting_wfe:
            self.waiting_wfe = False
            return True
        self.event_reg = True
        return False

    def regs_dict(self) -> Dict[str, int]:
        out = {f"x{i}": self.regs[i] for i in range(31)}
        out["sp"] = self.regs[32]
        return out


class AArch64Sim:
    """Instruction-exact scalar AArch64 interpreter over FlatMemory."""

    def __init__(self, asm_text: str) -> None:
        self.insns: List[Tuple[str, List[str], str]] = []
        self.labels: Dict[str, int] = {}
        self._parse(asm_text)

    def _parse(self, asm_text: str) -> None:
        for raw_line in asm_text.splitlines():
            line = raw_line.split("//", 1)[0].split(";", 1)[0].strip()
            if not line or line.startswith("."):
                continue
            while ":" in line:
                m = re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", line)
                if not m:
                    break
                lbl, line = m.group(1), m.group(2).strip()
                self.labels[lbl] = len(self.insns)
                if not line:
                    break
            if not line:
                continue
            parts = line.split(None, 1)
            mnem = parts[0].lower()
            ops = _split_ops(parts[1]) if len(parts) > 1 else []
            self.insns.append((mnem, ops, line))

    @staticmethod
    def _add64(a: int, b: int, c_in: int = 0) -> Tuple[int, int, int, int, int]:
        a &= MASK64
        b &= MASK64
        full = a + b + c_in
        res = full & MASK64
        n = (res >> 63) & 1
        z = 1 if res == 0 else 0
        c = 1 if full > MASK64 else 0
        sa = a >> 63
        sb = b >> 63
        sr = res >> 63
        v = 1 if (sa == sb and sr != sa) else 0
        return res, n, z, c, v

    @staticmethod
    def _cond_holds(cc: str, n: int, z: int, c: int, v: int) -> bool:
        if cc == "eq":
            return z == 1
        if cc == "ne":
            return z == 0
        if cc in ("cs", "hs"):
            return c == 1
        if cc in ("cc", "lo"):
            return c == 0
        if cc == "mi":
            return n == 1
        if cc == "pl":
            return n == 0
        if cc == "hi":
            return c == 1 and z == 0
        if cc == "ls":
            return c == 0 or z == 1
        if cc == "ge":
            return n == v
        if cc == "lt":
            return n != v
        if cc == "gt":
            return z == 0 and n == v
        if cc == "le":
            return z == 1 or n != v
        raise AssertionError(f"Unsupported cond: {cc}")

    @staticmethod
    def _parse_mem(op: str, regs: List[int]) -> Tuple[int, Optional[int], int]:
        """Parse [Xn], [Xn, #imm], [Xn, #imm]!, or [Xn], #imm. Returns (addr, wb_reg, wb_val)."""
        s = op.strip()
        if s.endswith("!"):
            inner = s[1:-2].strip()
            parts = _split_ops(inner)
            rn = _parse_reg(parts[0])
            off = _parse_imm(parts[1]) if len(parts) > 1 else 0
            addr = (regs[rn] + off) & MASK64
            return addr, rn, addr
        assert s.startswith("[") and s.endswith("]"), f"Bad mem op: {op!r}"
        parts = _split_ops(s[1:-1])
        rn = _parse_reg(parts[0])
        base = regs[rn]
        if len(parts) == 1:
            return base, None, 0
        if len(parts) == 2:
            if parts[1].startswith("#") or parts[1][0] in "-0123456789":
                return (base + _parse_imm(parts[1])) & MASK64, None, 0
            rm = _parse_reg(parts[1])
            return (base + regs[rm]) & MASK64, None, 0
        rm = _parse_reg(parts[1])
        sh_tok = parts[2].lower().split()
        assert sh_tok[0] == "lsl"
        sh = _parse_imm(sh_tok[1])
        return (base + ((regs[rm] << sh) & MASK64)) & MASK64, None, 0

    def init_core(
        self,
        entry: str,
        init_regs: Dict[str, int],
        mem: FlatMemory,
        rndr_fn: Optional[Callable[[], int]] = None,
        sp_init: int = 0xFFF9_000F_FF00_0000,
    ) -> CoreState:
        regs = [0] * 33
        regs[32] = sp_init & MASK64
        regs[30] = MASK64  # sentinel return PC
        for k, v in init_regs.items():
            idx = _parse_reg(k)
            if idx != 31:
                regs[idx] = v & MASK64
        return CoreState(mem=mem, pc=self.labels[entry], regs=regs, rndr_fn=rndr_fn)

    def reset_call(self, core: CoreState, entry: str, init_regs: Dict[str, int]) -> None:
        """Start a new kernel invocation on an existing CoreState (preserving sp & event_reg)."""
        core.regs[30] = MASK64
        for k, v in init_regs.items():
            idx = _parse_reg(k)
            if idx != 31:
                core.regs[idx] = v & MASK64
        core.pc = self.labels[entry]
        core.halted = False
        core.waiting_wfe = False

    def step_core(self, core: CoreState) -> None:
        """Retire exactly one scalar AArch64 instruction on core."""
        if core.halted or core.waiting_wfe:
            return
        pc = core.pc
        if pc == MASK64:
            core.halted = True
            return
        assert 0 <= pc < len(self.insns), f"PC out of bounds: {pc}"
        mnem, ops, raw = self.insns[pc]
        regs = core.regs
        mem = core.mem
        N, Z, C, V = core.N, core.Z, core.C, core.V
        core.steps += 1
        next_pc = pc + 1

        def rget(idx: int) -> int:
            return 0 if idx == 31 else regs[idx]

        def rset(idx: int, val: int) -> None:
            if idx != 31:
                regs[idx] = val & MASK64

        if mnem == "nop":
            pass
        elif mnem == "wfe":
            core.wfe_count += 1
            if core.event_reg:
                core.event_reg = False
            else:
                core.waiting_wfe = True
                core.wfe_sleeps += 1
        elif mnem == "ret":
            next_pc = regs[30]
        elif mnem == "bl":
            regs[30] = pc + 1
            next_pc = self.labels[ops[0]]
        elif mnem == "b":
            next_pc = self.labels[ops[0]]
        elif mnem.startswith("b."):
            if self._cond_holds(mnem[2:], N, Z, C, V):
                next_pc = self.labels[ops[0]]
        elif mnem == "cbz":
            if rget(_parse_reg(ops[0])) == 0:
                next_pc = self.labels[ops[1]]
        elif mnem == "cbnz":
            if rget(_parse_reg(ops[0])) != 0:
                next_pc = self.labels[ops[1]]
        elif mnem == "tbz":
            if ((rget(_parse_reg(ops[0])) >> _parse_imm(ops[1])) & 1) == 0:
                next_pc = self.labels[ops[2]]
        elif mnem == "tbnz":
            if ((rget(_parse_reg(ops[0])) >> _parse_imm(ops[1])) & 1) == 1:
                next_pc = self.labels[ops[2]]
        elif mnem == "mov":
            rd = _parse_reg(ops[0])
            if ops[1].startswith("#") or ops[1][0] in "-0123456789":
                rset(rd, _parse_imm(ops[1]))
            else:
                rset(rd, rget(_parse_reg(ops[1])))
        elif mnem == "movz":
            rd = _parse_reg(ops[0])
            imm = _parse_imm(ops[1])
            sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
            rset(rd, imm << sh)
        elif mnem == "movk":
            rd = _parse_reg(ops[0])
            imm = _parse_imm(ops[1]) & 0xFFFF
            sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
            cur = rget(rd) & ~(0xFFFF << sh)
            rset(rd, cur | (imm << sh))
        elif mnem == "movn":
            rd = _parse_reg(ops[0])
            imm = _parse_imm(ops[1])
            sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
            rset(rd, (~(imm << sh)) & MASK64)
        elif mnem in ("add", "adds", "sub", "subs"):
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            if ops[2].startswith("#") or ops[2][0] in "-0123456789":
                op2 = _parse_imm(ops[2])
                if len(ops) > 3:
                    st = ops[3].lower().split()
                    assert st[0] == "lsl"
                    op2 = (op2 << _parse_imm(st[1])) & MASK64
            else:
                op2 = rget(_parse_reg(ops[2]))
                if len(ops) > 3:
                    st = ops[3].lower().split()
                    sh = _parse_imm(st[1])
                    if st[0] == "lsl":
                        op2 = (op2 << sh) & MASK64
                    elif st[0] == "lsr":
                        op2 = op2 >> sh
                    else:
                        raise AssertionError(f"Unsupported shift in {raw}")
            if mnem in ("sub", "subs"):
                res, n, z, c, v = self._add64(rn, (~op2) & MASK64, 1)
            else:
                res, n, z, c, v = self._add64(rn, op2, 0)
            rset(rd, res)
            if mnem.endswith("s"):
                N, Z, C, V = n, z, c, v
        elif mnem in ("adc", "adcs", "sbc", "sbcs"):
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            rm = rget(_parse_reg(ops[2]))
            if mnem in ("sbc", "sbcs"):
                res, n, z, c, v = self._add64(rn, (~rm) & MASK64, C)
            else:
                res, n, z, c, v = self._add64(rn, rm, C)
            rset(rd, res)
            if mnem.endswith("s"):
                N, Z, C, V = n, z, c, v
        elif mnem in ("neg", "negs"):
            rd = _parse_reg(ops[0])
            rm = rget(_parse_reg(ops[1]))
            res, n, z, c, v = self._add64(0, (~rm) & MASK64, 1)
            rset(rd, res)
            if mnem == "negs":
                N, Z, C, V = n, z, c, v
        elif mnem in ("cmp", "cmn"):
            rn = rget(_parse_reg(ops[0]))
            op2 = _parse_imm(ops[1]) if (ops[1].startswith("#") or ops[1][0] in "-0123456789") else rget(_parse_reg(ops[1]))
            if mnem == "cmp":
                _, N, Z, C, V = self._add64(rn, (~op2) & MASK64, 1)
            else:
                _, N, Z, C, V = self._add64(rn, op2, 0)
        elif mnem in ("and", "ands", "orr", "eor", "bic", "tst"):
            if mnem == "tst":
                rd = 31
                rn = rget(_parse_reg(ops[0]))
                op_src = ops[1]
                rest = ops[2:]
            else:
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                op_src = ops[2]
                rest = ops[3:]
            op2 = _parse_imm(op_src) if (op_src.startswith("#") or op_src[0] in "-0123456789") else rget(_parse_reg(op_src))
            if rest:
                st = rest[0].lower().split()
                sh = _parse_imm(st[1])
                if st[0] == "lsl":
                    op2 = (op2 << sh) & MASK64
                elif st[0] == "lsr":
                    op2 = op2 >> sh
                else:
                    raise AssertionError(f"Unsupported shift in {raw}")
            if mnem in ("and", "ands", "tst"):
                res = (rn & op2) & MASK64
            elif mnem == "orr":
                res = (rn | op2) & MASK64
            elif mnem == "eor":
                res = (rn ^ op2) & MASK64
            else:
                res = (rn & (~op2)) & MASK64
            rset(rd, res)
            if mnem in ("ands", "tst"):
                N, Z, C, V = (res >> 63) & 1, 1 if res == 0 else 0, 0, 0
        elif mnem in ("lsl", "lsr", "asr"):
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            sh = (_parse_imm(ops[2]) if ops[2].startswith("#") else rget(_parse_reg(ops[2]))) & 63
            if mnem == "lsl":
                rset(rd, (rn << sh) & MASK64)
            elif mnem == "lsr":
                rset(rd, rn >> sh)
            else:
                sval = rn - (1 << 64) if (rn >> 63) else rn
                rset(rd, (sval >> sh) & MASK64)
        elif mnem == "extr":
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            rm = rget(_parse_reg(ops[2]))
            lsb = _parse_imm(ops[3])
            assert 0 <= lsb < 64
            comb = (rn << 64) | rm
            rset(rd, (comb >> lsb) & MASK64)
        elif mnem == "ubfx":
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            lsb = _parse_imm(ops[2])
            width = _parse_imm(ops[3])
            rset(rd, (rn >> lsb) & ((1 << width) - 1))
        elif mnem == "bfi":
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            lsb = _parse_imm(ops[2])
            width = _parse_imm(ops[3])
            mask = ((1 << width) - 1) << lsb
            cur = rget(rd) & ~mask
            rset(rd, cur | ((rn & ((1 << width) - 1)) << lsb))
        elif mnem == "bfxil":
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            lsb = _parse_imm(ops[2])
            width = _parse_imm(ops[3])
            mask = (1 << width) - 1
            cur = rget(rd) & ~mask
            rset(rd, cur | ((rn >> lsb) & mask))
        elif mnem == "mul":
            rset(_parse_reg(ops[0]), (rget(_parse_reg(ops[1])) * rget(_parse_reg(ops[2]))) & MASK64)
        elif mnem == "madd":
            rd = _parse_reg(ops[0])
            rn, rm, ra = rget(_parse_reg(ops[1])), rget(_parse_reg(ops[2])), rget(_parse_reg(ops[3]))
            rset(rd, (ra + rn * rm) & MASK64)
        elif mnem == "msub":
            rd = _parse_reg(ops[0])
            rn, rm, ra = rget(_parse_reg(ops[1])), rget(_parse_reg(ops[2])), rget(_parse_reg(ops[3]))
            rset(rd, (ra - rn * rm) & MASK64)
        elif mnem == "umulh":
            rset(_parse_reg(ops[0]), (rget(_parse_reg(ops[1])) * rget(_parse_reg(ops[2]))) >> 64)
        elif mnem == "csel":
            rd = _parse_reg(ops[0])
            v = rget(_parse_reg(ops[1])) if self._cond_holds(ops[3].lower(), N, Z, C, V) else rget(_parse_reg(ops[2]))
            rset(rd, v)
        elif mnem == "cinc":
            rd = _parse_reg(ops[0])
            rn = rget(_parse_reg(ops[1]))
            rset(rd, rn + (1 if self._cond_holds(ops[2].lower(), N, Z, C, V) else 0))
        elif mnem == "cset":
            rset(_parse_reg(ops[0]), 1 if self._cond_holds(ops[1].lower(), N, Z, C, V) else 0)
        elif mnem == "ldr":
            rt = _parse_reg(ops[0])
            if len(ops) == 3 and ops[1].startswith("[") and ops[1].endswith("]"):
                rn = _parse_reg(ops[1][1:-1])
                addr = regs[rn]
                rset(rt, mem.load64(addr))
                regs[rn] = (addr + _parse_imm(ops[2])) & MASK64
            else:
                addr, wb_r, wb_v = self._parse_mem(ops[1], regs)
                rset(rt, mem.load64(addr))
                if wb_r is not None:
                    regs[wb_r] = wb_v
        elif mnem == "str":
            rt = _parse_reg(ops[0])
            if len(ops) == 3 and ops[1].startswith("[") and ops[1].endswith("]"):
                rn = _parse_reg(ops[1][1:-1])
                addr = regs[rn]
                mem.store64(addr, rget(rt))
                regs[rn] = (addr + _parse_imm(ops[2])) & MASK64
            else:
                addr, wb_r, wb_v = self._parse_mem(ops[1], regs)
                mem.store64(addr, rget(rt))
                if wb_r is not None:
                    regs[wb_r] = wb_v
        elif mnem == "ldp":
            rt1, rt2 = _parse_reg(ops[0]), _parse_reg(ops[1])
            if len(ops) == 4 and ops[2].startswith("[") and ops[2].endswith("]"):
                rn = _parse_reg(ops[2][1:-1])
                addr = regs[rn]
                v1, v2 = mem.load64(addr), mem.load64((addr + 8) & MASK64)
                rset(rt1, v1)
                rset(rt2, v2)
                regs[rn] = (addr + _parse_imm(ops[3])) & MASK64
            else:
                addr, wb_r, wb_v = self._parse_mem(ops[2], regs)
                v1, v2 = mem.load64(addr), mem.load64((addr + 8) & MASK64)
                rset(rt1, v1)
                rset(rt2, v2)
                if wb_r is not None:
                    regs[wb_r] = wb_v
        elif mnem == "stp":
            rt1, rt2 = _parse_reg(ops[0]), _parse_reg(ops[1])
            if len(ops) == 4 and ops[2].startswith("[") and ops[2].endswith("]"):
                rn = _parse_reg(ops[2][1:-1])
                addr = regs[rn]
                mem.store64(addr, rget(rt1))
                mem.store64((addr + 8) & MASK64, rget(rt2))
                regs[rn] = (addr + _parse_imm(ops[3])) & MASK64
            else:
                addr, wb_r, wb_v = self._parse_mem(ops[2], regs)
                mem.store64(addr, rget(rt1))
                mem.store64((addr + 8) & MASK64, rget(rt2))
                if wb_r is not None:
                    regs[wb_r] = wb_v
        elif mnem == "ld64b":
            assert getattr(self, "allow_ls64", True), f"FEAT_LS64 disabled in no-LS64 mode: {raw}"
            rt = _parse_reg(ops[0])
            assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1], f"Bad ld64b addr: {raw}"
            rn = _parse_reg(ops[1][1:-1])
            assert 0 <= rt <= 22 and (rt % 2 == 0), f"Invalid LD64B Xt: {raw}"
            assert not (rt <= rn <= rt + 7), f"ARMv8.7-A LD64B overlap forbidden: {raw}"
            vals = mem.load64b(rget(rn))
            for i in range(8):
                rset(rt + i, vals[i])
        elif mnem == "st64b":
            assert getattr(self, "allow_ls64", True), f"FEAT_LS64 disabled in no-LS64 mode: {raw}"
            rt = _parse_reg(ops[0])
            assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1], f"Bad st64b addr: {raw}"
            rn = _parse_reg(ops[1][1:-1])
            assert 0 <= rt <= 22 and (rt % 2 == 0), f"Invalid ST64B Xt: {raw}"
            vals = tuple(rget(rt + i) for i in range(8))
            mem.store64b(rget(rn), vals)
        elif mnem == "ldadd":
            rs, rt = _parse_reg(ops[0]), _parse_reg(ops[1])
            assert ops[2].startswith("[") and ops[2].endswith("]") and "," not in ops[2], f"Bad ldadd addr: {raw}"
            rn = _parse_reg(ops[2][1:-1])
            old = mem.ldadd64(rget(rn), rget(rs))
            rset(rt, old)
        elif mnem in ("casp", "caspa", "caspl", "caspal"):
            rs1, rs2 = _parse_reg(ops[0]), _parse_reg(ops[1])
            rt1, rt2 = _parse_reg(ops[2]), _parse_reg(ops[3])
            assert 0 <= rs1 <= 30 and rs1 % 2 == 0 and rs2 == rs1 + 1, f"Bad CASP Xs pair: {raw}"
            assert 0 <= rt1 <= 30 and rt1 % 2 == 0 and rt2 == rt1 + 1, f"Bad CASP Xt pair: {raw}"
            assert ops[4].startswith("[") and ops[4].endswith("]") and "," not in ops[4], f"Bad CASP addr: {raw}"
            rn = _parse_reg(ops[4][1:-1])
            old0, old1 = mem.casp128(rget(rn), rget(rs1), rget(rs2), rget(rt1), rget(rt2))
            rset(rs1, old0)
            rset(rs2, old1)
        elif mnem in ("dsb", "dmb"):
            assert ops and ops[0].lower() in ("sy", "ish", "st", "ishst"), f"Bad barrier op: {raw}"
        elif mnem == "dc":
            assert ops[0].lower() == "zva", f"Unsupported dc: {raw}"
            mem.dc_zva_2048(rget(_parse_reg(ops[1])))
        elif mnem == "mrs":
            rd = _parse_reg(ops[0])
            assert ops[1].lower() == "rndr", f"Unsupported mrs: {raw}"
            assert core.rndr_fn is not None, "rndr_fn required for mrs Xd, rndr"
            # Declared ideal random-word model (machine.md Sec 2): always succeeds with Z=0.
            rset(rd, core.rndr_fn())
            N, Z, C, V = 0, 0, 0, 0
        else:
            raise AssertionError(f"Unsupported instruction: {raw}")

        core.N, core.Z, core.C, core.V = N, Z, C, V
        core.pc = next_pc
        if next_pc == MASK64:
            core.halted = True

    def run(
        self,
        entry: str,
        init_regs: Dict[str, int],
        mem: FlatMemory,
        rndr_fn: Optional[Callable[[], int]] = None,
        max_steps: int = 5_000_000,
    ) -> Tuple[Dict[str, int], int]:
        core = self.init_core(entry, init_regs, mem, rndr_fn=rndr_fn)
        while not core.halted:
            assert core.steps < max_steps, (
                f"Step cap {max_steps} exceeded at PC={core.pc}: {self.insns[core.pc][2]}"
            )
            self.step_core(core)
            assert not core.waiting_wfe, (
                f"Standalone core entered WFE at PC={core.pc} without concurrent fabric"
            )
        return core.regs_dict(), core.steps


class MeshClusterSim:
    """Concurrent multi-node AArch64 mesh simulator over strict 1-packet bounded FIFOs.

    Every node (r, c) has its own flat 64-bit memory and 5 physically separate
    1-packet hardware FIFO ports (PORT_COL, PORT_ROW, PORT_YPIPE, PORT_BAR_COL,
    PORT_BAR_ROW; 18,048 B total). A committed TX packet is transferred ONLY
    when the destination's matching 1-packet RX FIFO is empty; any circular wait
    immediately raises RuntimeError. Quiescence is established solely by the
    nodes' own distributed AArch64 barrier kernels (zero host-side shortcuts).
    """

    def __init__(
        self,
        sim: AArch64Sim,
        rows: int,
        cols: int,
        ypipe_route_fn: Optional[Callable[[int, int, int], Tuple[int, int]]] = None,
    ) -> None:
        self.sim = sim
        self.rows = rows
        self.cols = cols
        self.ypipe_route_fn = ypipe_route_fn
        self.ports: Dict[Tuple[int, int], PortBank] = {}
        self.mems: Dict[Tuple[int, int], FlatMemory] = {}
        self.cores: Dict[Tuple[int, int], CoreState] = {}
        self.tasks: Dict[Tuple[int, int], deque[Tuple[str, Dict[str, int]]]] = {}
        self.delivered_counts: Dict[str, int] = {
            "col": 0, "row": 0, "yp": 0, "bar_col": 0, "bar_row": 0,
        }
        self._rr_tick = 0

        for r in range(rows):
            for c in range(cols):
                pb = PortBank()
                mem = FlatMemory(ports=pb)
                core = CoreState(mem=mem, halted=True)
                core.regs[32] = 0xFFF9_000F_FF00_0000
                self.ports[(r, c)] = pb
                self.mems[(r, c)] = mem
                self.cores[(r, c)] = core
                self.tasks[(r, c)] = deque()

    def queue_call(self, coord: Tuple[int, int], entry: str, init_regs: Dict[str, int]) -> None:
        self.tasks[coord].append((entry, dict(init_regs)))

    def _start_next_task(self, coord: Tuple[int, int]) -> bool:
        core = self.cores[coord]
        if core.halted and self.tasks[coord]:
            entry, init_regs = self.tasks[coord].popleft()
            self.sim.reset_call(core, entry, init_regs)
            return True
        return False

    def _route_dest(
        self, src: Tuple[int, int], chan: str, dst_peer: int
    ) -> Tuple[Tuple[int, int], int]:
        r, c = src
        if chan in ("col", "bar_col"):
            assert 0 <= dst_peer < self.rows, f"{chan} dst_peer {dst_peer} out of [0, {self.rows})"
            return (dst_peer, c), r
        if chan in ("row", "bar_row"):
            assert 0 <= dst_peer < self.cols, f"{chan} dst_peer {dst_peer} out of [0, {self.cols})"
            return (r, dst_peer), c
        assert chan == "yp"
        if self.ypipe_route_fn is not None:
            dst = self.ypipe_route_fn(r, c, dst_peer)
        else:
            dst = (dst_peer // self.cols, dst_peer % self.cols)
            assert dst in self.ports, f"YPIPE dst_peer {dst_peer} -> {dst} out of mesh"
        return dst, r * self.cols + c

    def deliver_all_ready(self) -> int:
        """Transfer every committed TX packet whose target 1-packet RX FIFO is empty."""
        total = 0
        coords = list(self.ports.keys())
        n = len(coords)
        while True:
            moved = 0
            shift = self._rr_tick % n
            self._rr_tick += 1
            ordered = coords[shift:] + coords[:shift]
            for src in ordered:
                spb = self.ports[src]
                for chan, sport in (
                    ("row", spb.row), ("col", spb.col), ("yp", spb.yp),
                    ("bar_row", spb.bar_row), ("bar_col", spb.bar_col),
                ):
                    if not sport.tx_committed:
                        continue
                    dst, src_id = self._route_dest(src, chan, sport.tx_peer)
                    dport = getattr(self.ports[dst], chan)
                    if not dport.can_accept_rx():
                        continue
                    _, lines = sport.take_committed_tx()
                    dport.deliver_rx(src_id, lines)
                    self.cores[src].signal_event()
                    self.cores[dst].signal_event()
                    self.delivered_counts[chan] += 1
                    moved += 1
                    total += 1
            if moved == 0:
                break
        return total

    def has_pending_packets(self) -> bool:
        for pb in self.ports.values():
            for p in pb.all_ports():
                if p.tx_state != "empty" or p.rx_occupied:
                    return True
        return False

    def run_until_all_halted(
        self,
        quantum: int = 17,
        max_total_steps: int = 20_000_000,
    ) -> int:
        """Execute all queued AArch64 tasks concurrently until every core halts naturally.

        Performs ZERO host-side quiescence injection or RX servicing: nodes must
        drain channels and synchronize exclusively via their own AArch64 code.
        Raises RuntimeError immediately on any bounded-FIFO deadlock.
        """
        coords = list(self.cores.keys())
        for coord in coords:
            self._start_next_task(coord)

        total_steps = 0
        while True:
            delivered = self.deliver_all_ready()
            if all(self.cores[c].halted and not self.tasks[c] for c in coords):
                break

            progressed = 0
            for coord in coords:
                self._start_next_task(coord)
                core = self.cores[coord]
                for _ in range(quantum):
                    if core.halted or core.waiting_wfe:
                        break
                    self.sim.step_core(core)
                    progressed += 1
                    total_steps += 1
                    assert total_steps < max_total_steps, (
                        f"MeshClusterSim step cap {max_total_steps} exceeded"
                    )
                delivered += self.deliver_all_ready()
                self._start_next_task(coord)

            if progressed == 0 and delivered == 0:
                diag = []
                for coord in coords:
                    core = self.cores[coord]
                    pb = self.ports[coord]
                    diag.append(
                        f"{coord}: halted={core.halted} wfe={core.waiting_wfe} ev={core.event_reg} "
                        f"pc={core.pc} col=({pb.col.tx_state},{pb.col.rx_occupied}) "
                        f"row=({pb.row.tx_state},{pb.row.rx_occupied}) "
                        f"yp=({pb.yp.tx_state},{pb.yp.rx_occupied}) "
                        f"bc=({pb.bar_col.tx_state},{pb.bar_col.rx_occupied}) "
                        f"br=({pb.bar_row.tx_state},{pb.bar_row.rx_occupied})"
                    )
                raise RuntimeError("DEADLOCK DETECTED in MeshClusterSim:\n" + "\n".join(diag))

        return total_steps

    def verify_wfe_wakeup_bound(self) -> Dict[Tuple[int, int], Tuple[int, int]]:
        """Assert WFE_count <= sum(TX_transitions + RX_transitions) across all 5 ports on every node."""
        out: Dict[Tuple[int, int], Tuple[int, int]] = {}
        for coord, core in self.cores.items():
            pb = self.ports[coord]
            transitions = sum(p.tx_transitions + p.rx_transitions for p in pb.all_ports())
            assert core.wfe_count <= transitions, (
                f"WFE bound violated at {coord}: wfe={core.wfe_count} > trans={transitions}"
            )
            out[coord] = (core.wfe_count, transitions)
        return out
