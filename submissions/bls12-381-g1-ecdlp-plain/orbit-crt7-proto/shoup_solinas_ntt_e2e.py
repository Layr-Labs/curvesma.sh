"""End-to-end Shoup-Solinas CRT7 NTT benchmark:
  - Builds radix-2 iterative NTT / INTT over all 7 m<=127 Solinas trinomial primes (876-bit product)
  - Uses exact Shoup-Solinas fixed-twiddle mul (30.00 insns avg, 28 on 2^124 - 2^64 + 1) inside butterflies
  - Verifies exact deg-16 poly mul, subproduct tree, Newton inverse, and CRT7 reconstruction on BLS12-381 F_p
  - Compares measured instruction counts head-to-head against Proth-122 (424 fwd, 31 Shoup) & #1 (433 fwd)
"""
import math
import random
import time

from crandall_solinas7_bench import BLS12_P, MASK128, fwd_mod_solinas_counted, is_prime
from shoup_solinas7_bench import SHOUP_SOLINAS_CRT7, shoup_solinas_mul


def find_primitive_root_2pow(q: int, k: int) -> int:
    """Find a primitive 2^k-th root of unity mod q = 2^m - 2^k + 1."""
    exp = (q - 1) >> k
    g = 2
    while True:
        w = pow(g, exp, q)
        if pow(w, 1 << (k - 1), q) == q - 1:
            return w
        g += 1


class SolinasNTTPrime:
    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k
        self.q = (1 << m) - (1 << k) + 1
        assert is_prime(self.q) and 2 * self.q < (1 << 128)
        self.root_2k = find_primitive_root_2pow(self.q, k)
        self._tw_cache = {}

    def _twiddles(self, n: int, inv: bool):
        key = (n, inv)
        if key not in self._tw_cache:
            assert n & (n - 1) == 0 and n <= (1 << self.k)
            step = pow(self.root_2k, 1 << (self.k - n.bit_length() + 1), self.q)
            if inv:
                step = pow(step, self.q - 2, self.q)
            ws, wshs = [], []
            length = 2
            while length <= n:
                wlen = pow(step, n // length, self.q)
                half = length // 2
                w = 1
                lvl_w, lvl_sh = [], []
                for _ in range(half):
                    lvl_w.append(w)
                    lvl_sh.append((w << 128) // self.q)
                    w = (w * wlen) % self.q
                ws.append(lvl_w)
                wshs.append(lvl_sh)
                length <<= 1
            self._tw_cache[key] = (ws, wshs)
        return self._tw_cache[key]

    def ntt_counted(self, a: list[int], inv: bool, cnt: dict) -> list[int]:
        """Iterative radix-2 NTT/INTT using exact Shoup-Solinas butterflies (zero `% q` inside loop!)."""
        n = len(a)
        res = list(a)
        # Bit-reversal permutation
        j = 0
        for i in range(1, n):
            bit = n >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
            if i < j:
                res[i], res[j] = res[j], res[i]

        ws, wshs = self._twiddles(n, inv)
        q = self.q
        length = 2
        lvl = 0
        while length <= n:
            half = length >> 1
            lvl_w, lvl_sh = ws[lvl], wshs[lvl]
            for i in range(0, n, length):
                for off in range(half):
                    u = res[i + off]
                    v_in = res[i + off + half]
                    v, c_mul = shoup_solinas_mul(v_in, lvl_w[off], lvl_sh[off], self.m, self.k, q)
                    s = u + v
                    if s >= q:
                        s -= q
                    d = u - v
                    if d < 0:
                        d += q
                    res[i + off] = s
                    res[i + off + half] = d
                    cnt["bfly"] += 1
                    cnt["shoup_insns"] += c_mul
                    cnt["add_sub_insns"] += 10  # 2 add + 2 sub + 2 cmp/csel + 2 load/store margin
            length <<= 1
            lvl += 1

        if inv:
            n_inv = pow(n, q - 2, q)
            n_inv_sh = (n_inv << 128) // q
            for i in range(n):
                res[i], c_mul = shoup_solinas_mul(res[i], n_inv, n_inv_sh, self.m, self.k, q)
                cnt["scale_mul"] += 1
                cnt["shoup_insns"] += c_mul
        return res

    def poly_mul(self, a: list[int], b: list[int], cnt: dict) -> list[int]:
        need = len(a) + len(b) - 1
        n = 1
        while n < need:
            n <<= 1
        fa = self.ntt_counted(a + [0] * (n - len(a)), False, cnt)
        fb = self.ntt_counted(b + [0] * (n - len(b)), False, cnt)
        fc = [(fa[i] * fb[i]) % self.q for i in range(n)]
        cnt["pw_mul"] += n
        out = self.ntt_counted(fc, True, cnt)
        return out[:need]

    def subprod_tree(self, roots: list[int], cnt: dict):
        """Build monic subproduct tree prod_{r in roots} (X - r) mod q."""
        leaves = [[(-r) % self.q, 1] for r in roots]
        tree = [leaves]
        while len(tree[-1]) > 1:
            prev = tree[-1]
            nxt = []
            for i in range(0, len(prev), 2):
                if i + 1 < len(prev):
                    nxt.append(self.poly_mul(prev[i], prev[i + 1], cnt))
                else:
                    nxt.append(prev[i])
            tree.append(nxt)
        return tree

    def poly_inv_mod_xn(self, f: list[int], n: int, cnt: dict) -> list[int]:
        """Newton inversion: compute g(X) such that f(X) * g(X) == 1 (mod X^n) in F_q[X]."""
        assert f[0] != 0
        g = [pow(f[0], self.q - 2, self.q)]
        m = 1
        while m < n:
            m2 = min(2 * m, n)
            f_cut = f[:m2]
            fg = self.poly_mul(f_cut, g, cnt)[:m2]
            # 2 - f*g
            two_m_fg = [(-c) % self.q for c in fg]
            two_m_fg[0] = (two_m_fg[0] + 2) % self.q
            g = self.poly_mul(g, two_m_fg, cnt)[:m2]
            m = m2
        return g


def crt_reconstruct(residues: list[int], moduli: list[int]) -> int:
    x = 0
    M = 1
    for r, q in zip(residues, moduli):
        t = ((r - x) * pow(M, -1, q)) % q
        x += t * M
        M *= q
    return x


def main():
    t0 = time.perf_counter()
    engines = [SolinasNTTPrime(m, k) for m, k in SHOUP_SOLINAS_CRT7]
    moduli = [e.q for e in engines]
    rng = random.Random(20261218)

    # 1. Exact deg-16 poly mul over BLS12-381 F_p via CRT7 (7 Shoup-Solinas NTTs!)
    a_fp = [rng.randrange(BLS12_P) for _ in range(16)]
    b_fp = [rng.randrange(BLS12_P) for _ in range(16)]
    exp_fp = [0] * 31
    for i, ai in enumerate(a_fp):
        for j, bj in enumerate(b_fp):
            exp_fp[i + j] += ai * bj  # exact integer convolution (< 16 * P^2 < 2^766 << 2^876!)

    cnt_mul = {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0, "fwd_insns": 0}
    res_per_prime = []
    for e in engines:
        a_q = []
        for x in a_fp:
            r, cf = fwd_mod_solinas_counted(x, e.m, e.k, e.q)
            cnt_mul["fwd_insns"] += cf
            a_q.append(r)
        b_q = []
        for x in b_fp:
            r, cf = fwd_mod_solinas_counted(x, e.m, e.k, e.q)
            cnt_mul["fwd_insns"] += cf
            b_q.append(r)
        res_per_prime.append(e.poly_mul(a_q, b_q, cnt_mul))

    for idx in range(31):
        rec = crt_reconstruct([res_per_prime[p][idx] for p in range(7)], moduli)
        assert rec == exp_fp[idx], f"CRT7 mismatch at coeff {idx}"

    # 2. Exact subproduct tree (16 roots) + Newton inversion mod X^16 on all 7 primes
    roots_fp = [rng.randrange(BLS12_P) for _ in range(16)]
    cnt_tree = {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0, "fwd_insns": 0}
    cnt_inv = {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0, "fwd_insns": 0}
    for e in engines:
        roots_q = []
        for r in roots_fp:
            rq, cf = fwd_mod_solinas_counted(r, e.m, e.k, e.q)
            cnt_tree["fwd_insns"] += cf
            roots_q.append(rq)
        tree = e.subprod_tree(roots_q, cnt_tree)
        top = tree[-1][0]
        assert len(top) == 17 and top[-1] == 1
        # Verify root evaluation
        for rq in roots_q:
            acc = 0
            for c in reversed(top):
                acc = (acc * rq + c) % e.q
            assert acc == 0
        # Newton inverse of top(X) mod X^16
        inv_top = e.poly_inv_mod_xn(top, 16, cnt_inv)
        chk = e.poly_mul(top[:16], inv_top, {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0})[:16]
        assert chk[0] == 1 and all(c == 0 for c in chk[1:])

    # Compare butterfly + fwd cost vs Proth-122 (31-insn Shoup, 424-insn fwd_modq7)
    def summarize(label, c, n_fwd_vals):
        tot_shoup = c["shoup_insns"]
        tot_proth_shoup = (c["bfly"] + c["scale_mul"]) * 31
        proth_fwd = n_fwd_vals * 424 // 7
        rank1_fwd = n_fwd_vals * 433 // 7
        print(f"  {label:14s}: bfly={c['bfly']:4d} | shoup_solinas={tot_shoup:6d} vs proth122={tot_proth_shoup:6d} ({tot_shoup-tot_proth_shoup:+d}) | fwd={c['fwd_insns']:5d} vs #1={rank1_fwd:5d} ({c['fwd_insns']-rank1_fwd:+d})")

    print(f"Shoup-Solinas CRT7 E2E verified in {time.perf_counter() - t0:.3f}s (CRT={sum(m for m, _ in SHOUP_SOLINAS_CRT7)} bits)")
    summarize("deg16_poly_mul", cnt_mul, 32 * 7)
    summarize("subprod_tree16", cnt_tree, 16 * 7)
    summarize("newton_inv_16", cnt_inv, 0)


if __name__ == "__main__":
    main()
