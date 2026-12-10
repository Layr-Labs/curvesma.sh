"""Recount expanded source and hash changed templates in isolated runner."""
import gc
import hashlib
import json
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here / "kernels"))
import a64

K = here / "kernels"

def materialize(text, role=2, pe=0):
    base = {0: 34 * (1 << 40) + 0x7800000, 1: 192 * (1 << 40) + (20 << 20), 2: (1 << 55) - (32 << 20), 3: (1 << 63) + (1 << 34)}[role]
    vals = {16: base + 2048 * pe, 32: base + 65536, 40: base + 2 * 65536, 48: base + 3 * 65536, 64: base + 4 * 65536}
    def sub(m):
        reg, kind = m.group(1), int(m.group(2)); v = vals[kind]
        return "\n".join(("mov" if j == 0 else "movk") + " " + reg + ",#" + str((v >> (16 * j)) & 65535) + ("" if j == 0 else ",lsl #" + str(16 * j)) for j in range(4))
    return re.sub(r"^CONST (x\d+),(\d+)\s*$", sub, text, flags=re.M)

texts = {
    "leaf": (K / "leaf.s").read_text(),
    "secp_fe": (K / "secp_fe.s").read_text(),
    "pointer_init": (K / "pointer_init.s").read_text(),
    "ystage_ytransport": (K / "ystage.s").read_text() + "\n" + (K / "ytransport.s").read_text(),
    "generic_route": materialize((K / "generic.s").read_text() + "\n" + (K / "route.s").read_text()),
}
templates = {}
for k, t in list(texts.items()):
    templates[k] = dict(insns=len(a64.a64_load(t)[0]), sha256=a64.expand_sha256(t))
    del texts[k]
    a64._CC_CACHE.clear(); a64._TG_CACHE.clear(); gc.collect()
g = materialize((K / "generic.s").read_text())
gc_cnt = len(a64.a64_load(g)[0])
a64._CC_CACHE.clear(); a64._TG_CACHE.clear(); gc.collect()
total = 4 * (sum(v["insns"] for v in templates.values()) + 15 * gc_cnt)
print(json.dumps(dict(templates=templates, generic_count=gc_cnt, total_bytes=total,
                      changed_inputs={f: hashlib.sha256((K / f).read_bytes()).hexdigest()
                                      for f in ("leaf.s", "pointer_init.s", "route.s", "secp_fe.s")})))
