"""Independent Apple Clang AArch64 reassembly of a decoded CurveSmash package.

This verifies encoding and section byte counts. It does not validate the custom
fabric, execution model, algorithmic success, or full production computation.
"""

import hashlib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
K = ROOT / "kernels"
sys.path.insert(0, str(K))
import a64

BASES = {
    0: 34 * (1 << 40) + 0x7800000,
    1: 192 * (1 << 40) + (20 << 20),
    2: (1 << 55) - (32 << 20),
    3: (1 << 63) + (1 << 34),
}


def materialize(text, role=2, pe=0):
    base = BASES[role]
    vals = {16: base + 2048 * pe, 32: base + 65536, 40: base + 2 * 65536,
            48: base + 3 * 65536, 64: base + 4 * 65536}

    def sub(match):
        reg, kind = match.group(1), int(match.group(2))
        v = vals[kind]
        return "\n".join(
            ("mov" if j == 0 else "movk") + " " + reg + ",#" + str((v >> (16 * j)) & 65535)
            + ("" if j == 0 else ",lsl #" + str(16 * j))
            for j in range(4)
        )

    return re.sub(r"^CONST (x\d+),(\d+)\s*$", sub, text, flags=re.M)


def elf_sections(path):
    b = path.read_bytes()
    assert b[:5] == b"\x7fELF\x02" and b[5] == 1, "Expected 64-bit little-endian ELF"
    shoff = struct.unpack_from("<Q", b, 0x28)[0]
    entsize, n, stridx = struct.unpack_from("<HHH", b, 0x3A)
    assert entsize == 64 and 0 < stridx < n
    entries = [struct.unpack_from("<IIQQQQIIQQ", b, shoff + i * entsize) for i in range(n)]
    string_entry = entries[stridx]
    names = b[string_entry[4]:string_entry[4] + string_entry[5]]
    result = {}
    for e in entries:
        end = names.find(b"\0", e[0])
        name = names[e[0]:end].decode()
        result[name] = {"size": e[5], "flags": e[2], "type": e[1]}
    return result


def assemble(name, text, expected_sha=None, expected_bytes=None):
    expanded = a64.expand(text)
    digest = hashlib.sha256(expanded.encode()).hexdigest()
    if expected_sha is not None:
        assert digest == expected_sha, (name, digest, expected_sha)
    source = OUT / (name + ".s")
    obj = OUT / (name + ".o")
    source.write_text(expanded + "\n")
    cmd = ["clang", "-cc1as", "-triple", "aarch64-none-elf"]
    for feature in ("+lse", "+rand", "+ls64", "+rcpc-immo", "+cmpbr"):
        cmd += ["-target-feature", feature]
    cmd += ["-filetype", "obj", "-o", str(obj), str(source)]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    (OUT / (name + ".stderr")).write_text(proc.stderr)
    assert proc.returncode == 0, (name, proc.stderr[:2000])
    sections = elf_sections(obj)
    text_bytes = sum(v["size"] for v in sections.values() if v["flags"] & 4)
    if expected_bytes is not None:
        assert text_bytes == expected_bytes, (name, text_bytes, expected_bytes)
    return {"name": name, "expanded_source_sha256": digest,
            "expanded_source_bytes": len(expanded), "text_bytes": text_bytes,
            "object_bytes": obj.stat().st_size, "stderr_bytes": len(proc.stderr),
            "relocation_sections": {k: v["size"] for k, v in sections.items() if k.startswith(".rela")}}


audit = json.loads((ROOT / "encoding-audit.json").read_text())
raw_route = (K / "route.s").read_text()
raw_generic = (K / "generic.s").read_text()
sources = {
    "leaf": (K / "leaf.s").read_text(),
    "secp_fe": (K / "secp_fe.s").read_text(),
    "pointer_init": (K / "pointer_init.s").read_text(),
    "ystage_ytransport": (K / "ystage.s").read_text() + "\n" + (K / "ytransport.s").read_text(),
    "generic_route": materialize(raw_generic + "\n" + raw_route),
}
results = []
for template in audit["templates"]:
    name = template["name"]
    results.append(assemble(name, sources[name], template["source_sha256"], template["executable_bytes"]))

bindings = audit["generic_bindings"]
for role in range(4):
    for pe in range(16):
        name = f"r{role}_p{pe}"
        results.append(assemble("generic_" + name, materialize(raw_generic, role, pe),
                                bindings["binding_source_sha256"][name], bindings["bytes_each"]))

assert len(results) == 69
assert sum(x["text_bytes"] for x in results[:5]) + 15 * bindings["bytes_each"] == audit["assembled_bytes_per_endpoint"]
report = {"all_checks_pass": True, "assembler": "Apple Clang integrated assembler 21.0.0",
          "target": "aarch64-none-elf", "features": ["lse", "rand", "ls64", "rcpc-immo", "cmpbr"],
          "templates": len(results[:5]), "generic_bindings": len(results[5:]),
          "assembled_bytes_per_endpoint": audit["assembled_bytes_per_endpoint"],
          "results": results}
(OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k != "results"}))
