#!/usr/bin/env python3
"""Tests for PROOF.md in exact arithmetic (Python 3, standard library only).

 1. inequality (3) for random t-intersecting up-sets, 4 <= n <= 9; equality for S_{q-1} if n+t is even
    control: with the smaller number q/(t+q) in place of lambda = q/(t+q-1) it must fail for S_{q-1}
 2. Theorem 1 against the definition: largest t-intersecting families with sets of at most k elements, n <= 6
 3. Theorem 2 for all t <= 40, with the sign (5) and the comparison of the S_r for n+t odd; control: the criterion must fail at the same size for q = 3t
 4. Theorem 1 against the families S_r: bounds for k*(n,t), n <= 80, t <= 8, and some larger n
    control: with the criterion weakened by the factor 4 the bounds must contradict each other
"""
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import comb, log, sqrt
def pc(x): return bin(x).count("1")
def par(n, t):
    q = (n - t) // 2; return q, t + q, (n + t - 1) // 2, Fr(q, t + q - 1)
def S(n, t, r): return {a for a in range(1 << n) if pc(a & ((1 << (t + 2 * r)) - 1)) >= t + r}

def loss(n, t, U, lam):
    """right-hand side of (3)"""
    q, m, M, _ = par(n, t); cnt = [0] * (n + 1)
    for a in U: cnt[pc(a)] += 1
    return sum((1 - lam ** (l - M)) * (comb(n, l) - cnt[l]) for l in range(M + 1, n + 1))

def random_upset(n, t, rng):
    U = set(); order = list(range(1 << n)); rng.shuffle(order); tries = rng.randint(1, 60)
    if rng.random() < .6: U = S(n, t, rng.randint(0, (n - t) // 2)); U = {a for a in U if rng.random() < .7}
    for a in order[:tries]:
        if pc(a) >= t and all(pc(a & b) >= t for b in U): U.add(a)
    up = set(U)
    for i in range(n): up |= {a | 1 << i for a in up}
    return up

def crit(n, t, k, factor=1):
    q, m, M, lam = par(n, t); a, b = lam.numerator, lam.denominator
    e = n - M                                               # everything times b^e
    right = sum((b ** e - a ** (l - M) * b ** (e - l + M)) * comb(n, l) for l in range(M + 1, n + 1))
    return sum(comb(n, l) for l in range(k + 1, n + 1)) * b ** e <= factor * right

def size(n, t, r, k):
    N = t + 2 * r
    return sum(comb(N, i) * sum(comb(n - N, j) for j in range(0, min(n - N, k - i) + 1)) for i in range(t + r, min(N, k) + 1))

def largest(n, t, k):
    """largest t-intersecting family of sets with at most k elements (branch and bound with greedy colouring)"""
    V = [a for a in range(1 << n) if t <= pc(a) <= k]; V.sort(key=lambda a: sum(pc(a & b) >= t for b in V), reverse=True)
    adj = [sum(1 << j for j, b in enumerate(V) if b != a and pc(a & b) >= t) for a in V]; best = 0; t0 = time.time()
    def rec(P, s):
        nonlocal best
        if time.time() - t0 > 120: raise TimeoutError
        order = []; Q = P; c = 0
        while Q:
            c += 1; R = Q
            while R:
                v = (R & -R).bit_length() - 1; Q &= ~(1 << v); R &= ~(1 << v) & ~adj[v]; order.append((v, c))
        for v, c in reversed(order):
            if s + c <= best: return
            if P & adj[v]: rec(P & adj[v], s + 1)
            elif s + 1 > best: best = s + 1
            P &= ~(1 << v)
    best = 0; rec((1 << len(V)) - 1, 0); return best

def main():
    rng = random.Random(83); t0 = time.time(); tests = eq = ctl = 0
    for n in range(4, 10):
        for t in range(2, n - 1):
            q, m, M, lam = par(n, t); K = len(S(n, t, q))
            for r in range(q + 1):
                U = S(n, t, r)
                if K - len(U) < loss(n, t, U, lam): print("FAIL (3)", n, t, "S", r); return 1
                if r == q - 1 and (n + t) % 2 == 0:
                    if K - len(U) != loss(n, t, U, lam): print("FAIL equality", n, t); return 1
                    eq += 1; ctl += K - len(U) < loss(n, t, U, Fr(q, t + q))
            for _ in range(120 if n < 9 else 30):
                U = random_upset(n, t, rng); tests += 1
                if any(pc(a & b) < t for a in list(U)[:40] for b in U): print("FAIL generator"); return 1
                if K - len(U) < loss(n, t, U, lam): print("FAIL (3)", n, t, sorted(U)); return 1
    print(f"(3): {tests} random up-sets and all S_r, n <= 9; equality for S_(q-1) in {eq} cases with n+t even")
    if ctl != eq: print("control NOT rejected"); return 1
    print(f"control: with q/(t+q) in place of lambda it fails in all {ctl} cases")
    c = nb = 0
    for n in range(4, 7):
        for t in range(2, n - 1):
            q, m, M, lam = par(n, t)
            for k in range(M, n + 1):
                if k < t: continue
                L = largest(n, t, k); s = size(n, t, q, k); c += 1
                if L < s: print("FAIL search"); return 1
                if crit(n, t, k) and L != s: print("FAIL Theorem 1", n, t, k, L, s); return 1
                if (n + t) % 2 and q <= t - 1 and L != s: print("FAIL Theorem 2(b), definition", n, t, k, L, s); return 1
                nb += L > s
    print(f"Theorem 1: {c} triples (n,t,k), n <= 6, compared with the definition; S_q is not largest in {nb} of them")
    if not nb: print("control: no case where S_q is not largest"); return 1
    c = c2 = c3 = bad = 0
    for t in range(2, 41):
        for q in range(1, 3 * t + 1):
            for n in (t + 2 * q, t + 2 * q + 1):
                k = (n + t + 1) // 2
                if q * q - (t - 1) * q <= t * t - 1:
                    if not crit(n, t, k): print("FAIL Theorem 2", n, t); return 1
                    c += 1
                    if (n + t) % 2 and q >= t:
                        if size(n, t, q - 1, k - 1) <= size(n, t, q, k - 1): print("FAIL Theorem 2, lower", n, t); return 1
                        c2 += 1
                    if (n + t) % 2:                         # formula (5) and, for q <= t-1, the maximum over r at k = m
                        v = [size(n, t, r, k - 1) for r in range(q + 1)]
                        for r in range(q):
                            s = q - r; d = (t - 1) * 4 ** (s - 1) - (r + 1) * comb(2 * s - 1, s); e = v[r + 1] - v[r]
                            if (d > 0) - (d < 0) != (e > 0) - (e < 0): print("FAIL (5)", n, t, r); return 1
                        if q <= t - 1:
                            if v[q] != max(v): print("FAIL Theorem 2(b)", n, t); return 1
                            c3 += 1
                elif q == 3 * t: bad += not crit(n, t, k)
    print(f"Theorem 2: {c} pairs (n,t), t <= 40; {c2} of them with n+t odd, q >= t (S_(q-1) is larger one size below)")
    print(f"Theorem 2(b): the sign (5) is right in all cases with n+t odd; S_q is largest among the S_r at size m for {c3} pairs with q <= t-1")
    if not bad: print("control NOT rejected"); return 1
    print(f"control: for q = 3t the criterion fails at this size in {bad} cases")
    def bounds(n, t, factor=1):
        q, m, M, lam = par(n, t); a, b = lam.numerator, lam.denominator; e = n - M
        right = factor * sum((b ** e - a ** (l - M) * b ** (e - l + M)) * comb(n, l) for l in range(M + 1, n + 1))
        k = n; tail = 0                                       # least k >= M with (1)
        while k > M and (tail + comb(n, k)) * b ** e <= right: tail += comb(n, k); k -= 1
        lo = M
        for j in range(k + 2, M - 1, -1):
            s = size(n, t, q, j)
            if any(size(n, t, r, j) > s for r in range(q)): lo = j + 1; break
        return lo, k
    ex = tot = 0; contra = 0
    for n in range(4, 81):
        for t in range(2, min(8, n - 2) + 1):
            lo, hi = bounds(n, t); tot += 1; ex += lo == hi
            if lo > hi: print("FAIL bounds", n, t, lo, hi); return 1
            if n % 8 == 0 and bounds(n, t, 4)[1] < lo: contra += 1
    print(f"k*(n,t): bounds from S_r and from Theorem 1 agree with each other for {tot} pairs, n <= 80, t <= 8; they are equal for {ex}")
    if not contra: print("control NOT rejected"); return 1
    print(f"control: with the factor 4 the bounds contradict each other in {contra} cases")
    for n, t in ((100, 2), (100, 5), (400, 2), (400, 5)):
        lo, hi = bounds(n, t); x = lambda k: (2 * k - n) ** 2 / n
        print(f"n={n} t={t}: {lo} <= k* <= {hi};  log n = {log(n):.2f}, (2k-n)^2/n = {x(lo):.2f} .. {x(hi):.2f};  (n+t)/2+sqrt(n log n) = {(n+t)/2+sqrt(n*log(n)):.1f}")
        if time.time() - t0 > 600: print("time limit"); return 1
    print("OK criterion"); return 0

if __name__ == "__main__":
    sys.exit(main())
