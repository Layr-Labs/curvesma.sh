"""Exact-rational pointwise storage certificate for BN254 v48 S3a-C6 Single-Stride k_s=52 (N_SC=2^36, 64 KiB link pages)."""
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt, log2

G = [
    [753729, 251243, 251243, 251244, 251242, 251244],
    [251243, 1163069, -455913, -455913, 517661, 517662],
    [251243, -455913, 1163069, 189495, 189494, -455913],
    [251244, -455913, 189495, 1542060, 127747, -394165],
    [251242, 517661, 189494, 127747, 1542058, 455914],
    [251244, 517662, -455913, -394165, 455914, 1542060],
]
S = [
    [1, 0, 1, 0, 1, 0],
    [0, 0, -1, 0, -1, 1],
    [0, 1, -1, 0, 0, 1],
    [0, 0, 0, 0, -1, 0],
    [0, 0, 0, 0, 0, -1],
    [0, 0, 0, 1, 0, 0],
]
G_SC = 196608
R_A_MAX = F(5695, 10)
W_A, s = 1764, 1000
DELTA = F(36, 10000)
EPS_OR_MAX = F(35, 10000)
QA_MAX, QB_MAX = F(17, 20), F(17, 20)
SHELL_Q = (F(17, 20),)
K_STRIDES = (52,)
K_MIN_STRIDE = 52
N_SEC = 423
SEC_ALIGN = 128
SEC_PAD = 1 + N_SEC * SEC_ALIGN
BLK = 38
J = 8
N_SC = 1 << 36
Y = 1 << 36
P = 65600  # 64 KiB (65,536 B) + 64 B guard slot/alignment for 8,185-entry 64B-header link pages
k = (402, 374, 350, 266, 266, 266)
l = (534, 497, 465, 354, 354, 354)
v = tuple(2 * A + 1 for A in k)
w = tuple(2 * A + 1 for A in l)
Q = 1
for W_ in v:
    Q *= W_
Z = 1
for W_ in w:
    Z *= W_
m = 3 * Z  # 3-plane C_3-rotation B_TAB[0..2]
a = 1 << 52
y = (1 << 37) * 8
WHEEL_TABS = 1 << 31
STAGEB = 1 << 25
B = 13
STAGEB_G_SP = 64388
E = 50
F_NODE_SP = 5880868228802566
z = 1 << 60
A0 = 57.5
A9, AA, AB = 63.42, 62.5, 59.5
_PREC = 96
X = F(355, 113)


def up(q):
    q = F(q)
    return F(-((-q.numerator << _PREC) // q.denominator), 1 << _PREC)


def dn(q):
    q = F(q)
    return F((q.numerator << _PREC) // q.denominator, 1 << _PREC)


def sqrt_up(q):
    q = F(q)
    assert q >= 0
    C = (q.numerator << (2 * _PREC)) // q.denominator + 1
    Bv = isqrt(C)
    Bv += Bv * Bv < C
    return F(Bv, 1 << _PREC)


def sqrt_dn(q):
    q = F(q)
    return F(isqrt((q.numerator << (2 * _PREC)) // q.denominator), 1 << _PREC)


def det(M):
    M = [[F(ab) for ab in aa] for aa in M]
    n_ = len(M)
    D = F(1)
    for A in range(n_):
        E_ = next(B_ for B_ in range(A, n_) if M[B_][A] != 0)
        if E_ != A:
            M[A], M[E_] = M[E_], M[A]
            D = -D
        D *= M[A][A]
        for G_ in range(A + 1, n_):
            I = M[G_][A] / M[A][A]
            M[G_] = [M[G_][ac] - I * M[A][ac] for ac in range(n_)]
    return D


def inv(M):
    D = len(M)
    A = [[F(M[aa][ad]) for ad in range(D)] + [F(int(aa == ae)) for ae in range(D)] for aa in range(D)]
    for B_ in range(D):
        G_ = next(C_ for C_ in range(B_, D) if A[C_][B_] != 0)
        A[B_], A[G_] = A[G_], A[B_]
        J_ = A[B_][B_]
        A[B_] = [ac / J_ for ac in A[B_]]
        for E_ in range(D):
            if E_ != B_ and A[E_][B_]:
                K_ = A[E_][B_]
                A[E_] = [A[E_][af] - K_ * A[B_][af] for af in range(2 * D)]
    return [ab[D:] for ab in A]


mm = lambda A, B_: [[sum(A[aa][C] * B_[C][ab] for C in range(len(B_))) for ab in range(len(B_[0]))] for aa in range(len(A))]
L = lambda A: [list(aa) for aa in zip(*A)]


def _half_diag_sq(M):
    n_ = len(M)
    return max(F(sum(bv[d] * M[d][e] * bv[e] for d in range(n_) for e in range(n_)), 4) for bv in product((1, -1), repeat=n_))


b = {6: up(X ** 3 / 6), 5: up(8 * X ** 2 / 15), 4: up(X ** 2 / 2), 3: up(4 * X / 3), 2: up(X)}


class c:
    def __init__(self, M):
        self.n = len(M)
        self.h = sqrt_up(_half_diag_sq(M))
        self.isd = up(1 / sqrt_dn(det(M)))

    def vol(self, R2, pad=True):
        Bv = sqrt_up(R2) + (self.h if pad else 0)
        return up(b[self.n] * Bv ** self.n * self.isd)


assert mm(L(S), mm(G, S)) == G, "G not S-invariant"
A1 = mm(S, S)
assert mm(S, A1) == [[int(ab == af) for af in range(6)] for ab in range(6)]
for O_ in ([1, 2, 3, 4, 5, 6], [0, 0, 0, 7, -2, 5]):
    d_ = (O_[3], -O_[4], O_[5])
    f_ = [sum(S[ac][A] * O_[A] for A in range(6)) for ac in range(6)]
    assert (f_[3], -f_[4], f_[5]) == (d_[1], d_[2], d_[0])
assert DELTA >= EPS_OR_MAX
T12_MAX = W_A * G_SC * R_A_MAX ** 2
assert (1 + EPS_OR_MAX) * W_A * G_SC * F(5690, 10) ** 2 <= (1 + DELTA) * T12_MAX
R = T12_MAX / W_A
B2 = T12_MAX / s
E6 = c(G)


def e(i):
    return [int(i == aa) for aa in range(6)]


def add(*A):
    return [sum(aa) for aa in zip(*A)]


def neg(v_):
    return [-aa for aa in v_]


A2 = {
    "s_x=0": ([0, 0, 0, 1, -1, 1], [e(0), e(1), e(2), add(e(3), e(4)), add(e(4), e(5))]),
    "x0=x1": ([0, 0, 0, 1, 1, 0], [e(0), e(1), e(2), add(e(3), neg(e(4))), e(5)]),
    "x1=x2": ([0, 0, 0, 0, 1, 1], [e(0), e(1), e(2), e(3), add(e(4), neg(e(5)))]),
    "x2=x0": ([0, 0, 0, 1, 0, -1], [e(0), e(1), e(2), add(e(3), e(5)), e(4)]),
}
n = []
for _, (o_, g_) in A2.items():
    assert all(sum(x1 * x2 for x1, x2 in zip(o_, vec)) == 0 for vec in g_)
    A3 = next(e(idx) for idx in range(6) if abs(sum(x1 * x2 for x1, x2 in zip(o_, e(idx)))) == 1)
    assert abs(det(L(g_ + [A3]))) == 1
    p_ = L(g_)
    n.append(c(mm(L(p_), mm(G, p_))))
A4 = c([ad[:3] for ad in G[:3]])
E5_B0 = c([ad[1:] for ad in G[1:]])


def cnt_a_up(sv):
    A = sv * R
    return up((E6.vol(A) + sum(Bv.vol(A) for Bv in n) + A4.vol(A)) / 6)


def cnt_b_up(sv):
    A = sv * B2
    return up((E6.vol(A) + E5_B0.vol(A) + 2) / 2)


def CB(u):
    return int(cnt_b_up(min(u, QB_MAX) + DELTA)) + 1 + SEC_PAD


S5 = [[F(G[aa][ae]) - F(G[aa][0] * G[0][ae], G[0][0]) for ae in range(1, 6)] for aa in range(1, 6)]
A6 = up(1 / sqrt_dn(det(S5)))
E5_S5 = c(S5)
A2_5 = []
for _, (o_, g_) in A2.items():
    g5 = [vec[1:] for vec in g_ if vec[0] == 0]
    assert len(g5) == 4
    p5 = L(g5)
    A2_5.append(c(mm(L(p5), mm(S5, p5))))
A4_5 = c([ad[:2] for ad in S5[:2]])


def SA(sv):
    A = sv * R
    C5 = up((E5_S5.vol(A) + sum(Bv.vol(A) for Bv in A2_5) + A4_5.vol(A)) / 6)
    return up(cnt_a_up(sv) / J + C5)


def SB(sv):
    return SA(sv)


def main():
    c0 = CB(SHELL_Q[0])
    k0 = K_STRIDES[0]
    assert c0 <= (1 << k0)
    s0_cap = 1 << k0
    O = SA(QA_MAX)
    L_rows = up(J * O * F(s0_cap))
    o_slab = J << k0
    H_b = int(cnt_b_up(QB_MAX + DELTA)) + 1
    Ha = int(cnt_a_up(QA_MAX + DELTA)) + 1
    S_inv = inv(G)
    A1_b = [sqrt_up((QA_MAX + DELTA) * R * S_inv[aa][aa]) for aa in range(6)]
    A2_b = [sqrt_up((QB_MAX + DELTA) * B2 * S_inv[ab][ab]) for ab in range(6)]
    A3_b = [sqrt_up((F(1) + DELTA) * R * S_inv[ac][ac]) for ac in range(6)]
    A4_b = [sqrt_up((F(1) + DELTA) * B2 * S_inv[ad][ad]) for ad in range(6)]
    p_ok = all(A3_b[idx] < F(k[idx] + 1) for idx in range(6)) and all(A4_b[idx] < F(l[idx] + 1) for idx in range(6)) and 64 * Q < (1 << 64) and Z < (1 << 59)
    q_ok = c0 <= a and c0 <= (1 << k0) and H_b < a
    T = 79 * (1 << 20)  # 79 MiB = 10,354,688 slots per score node across N_SC = 2^36 -> 4.9375 EiB
    r_sc = N_SC - 1
    A5 = int(J * O // r_sc) + 1 + 16 * J
    s_loc = H_b + 16 * H_b
    t_g = 8 * (1 << B)
    u_g = STAGEB_G_SP * 8 + (B + 1) * t_g * 8 + sum((1 << (B - idx)) * (8 * (1 << idx) + B + 4) for idx in range(B + 1)) * 8 + 8 * max(STAGEB_G_SP, t_g) * 8 + 24 * (1 << B)
    v_f = 7 * (1 << E)
    e_f = F_NODE_SP * 8 + (E + 1) * v_f * 8 + sum((1 << (E - idx)) * (7 * (1 << idx) + E + 4) for idx in range(E + 1)) * 8 + 8 * max(F_NODE_SP, v_f) * 8 + 24 * (1 << E) + N_SC * P
    W_sc = up(L_rows / r_sc + 16 * o_slab + a + (Y + 1) * P + T + STAGEB + s_loc)
    X_blk = -(-W_sc.numerator // W_sc.denominator >> BLK) + 1
    f_emit = 64 * Q + 8 * m + N_SC * (T + 8) + 32 * H_b + P + y + WHEEL_TABS
    A6_l = F(2) ** 58 if A0 <= 58 else None
    g_list = z + A6_l + N_SC * (P + 16) + 1072 * O
    w_mach = up(L_rows + N_SC * (16 * o_slab + (Y + 1) * P + T + STAGEB + a + s_loc) + Y * g_list + f_emit + e_f + F(2) ** 64 + F(2) ** 64 + F(2) ** 60)
    lg2 = lambda x: float(log2(F(x).numerator) - log2(F(x).denominator)) + 5e-7
    lev = [(k0, round(float(SHELL_Q[0] + DELTA), 7), round(lg2(O), 4))]
    h = dict(
        T12_MAX_log2=lg2(T12_MAX),
        corner_h_a=float(E6.h / sqrt_dn(R)),
        corner_h_b=float(E6.h / sqrt_dn(B2)),
        CB0_log2=lg2(c0),
        CB1_log2=lg2(c0),
        kappa_max=k0,
        Ea_plus_log2=lg2(Ha),
        Eb_plus_log2=lg2(H_b),
        SA1_log2=lg2(O),
        SB1_log2=lg2(O),
        max_rows_per_Cs=A5,
        epoch_buf_bytes=T,
        link_page_bytes=P,
        stageb_g_L=B,
        stageb_g_bytes=u_g,
        stageb_cap_bytes=STAGEB,
        f_node_L=E,
        f_node_log2=lg2(e_f),
        levels=lev,
        score_rows_total_log2=lg2(L_rows),
        score_node_log2=lg2(W_sc),
        score_node_blocks_log2=lg2(X_blk),
        emitter_log2=lg2(f_emit),
        list_node_log2=lg2(g_list),
        machine_total_log2=lg2(w_mach),
        box_ok=p_ok,
        sink_ok=q_ok,
        amax=[round(float(ah), 2) for ah in A1_b],
        bmax=[round(float(ai), 2) for ai in A2_b],
    )
    chk = dict(
        delta_ge_eps_or=DELTA >= EPS_OR_MAX,
        box_ok=p_ok,
        sink_ok=q_ok,
        single_stride_52_ok=c0 <= (1 << k0),
        stageb_g_fits_ok=u_g <= STAGEB,
        f_node_lt_2_64=e_f < (1 << 64),
        score_node_lt_2_64=W_sc < F(2) ** 64,
        row_block_fits_26_bits=X_blk < (1 << 26),
        row_block_fits_29_bits=X_blk < (1 << 29),
        max_rec_addr_lt_2_64=((X_blk - 1) << BLK) + H_b + 1 < (1 << 64),
        a_tab_64b_and_3plane_btab_ok=64 * Q + 8 * m < (1 << 64),
        emitter_lt_2_64=f_emit < (1 << 64),
        list_node_lt_2_64=g_list < (1 << 64),
        machine_lt_2_100=w_mach < F(2) ** 100,
    )
    h["checks"] = chk
    h["ok"] = all(chk.values())
    return h


def ko(p):
    import io
    return io.StringIO(
        "\n".join(
            A if A == "" or A[:2] == "//" or A[-1] == ":" or A[0] == " " else " " + A.replace(",", ", ")
            for A in open(p, encoding="ascii").read().split("\n")
        )
    )


if __name__ == "__main__":
    import json, time as q_t
    t0 = q_t.time()
    res = main()
    res["seconds"] = round(q_t.time() - t0, 3)
    print(json.dumps(res, indent=1, default=str))
    sys.exit(0 if res["ok"] else 1)
