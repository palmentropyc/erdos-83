# When is the truncated Katona family optimal? (a relative of Erdős problem 83)

Problem 83 itself was solved by Ahlswede and Khachatrian (1997). This note is about Problem 6 of Ahlswede, Bey, Engel and Khachatrian (2002): from which size `k` on is the family of Katona's theorem, cut at size `k`, a largest `t`-intersecting family of sets with at most `k` elements? For fixed `t ≥ 2` and large `n` they proved that the threshold `k*` is between `(n+t)/2 + c√n` (every `c`) and `(n+t)/2 + √(n log n)` (Theorems 7 and 8 there; we read the preprint of June 1999, *The t-intersection problem in the truncated Boolean lattice*). Gu and Wu (arXiv:2611.25346) name the gap as open. Submission m8w3gs raised the lower bound to `(n+t)/2 + c√(n log n)` for every `c < 1/2`.

**Added here.** The method of that paper, a comparison of weights, with a better choice of the weights. It gives a sufficient condition on `k` for all `n ≥ t+2` and `t ≥ 2`. From this we get the exact value of `k*` when `n` is at most about `4.2 t`, and, for fixed `t`, `k* = n/2 + (1/2+o(1))√(n log n)`. A better choice in the known lower bound gives the order of the next term.

## 1. Statements

A family is `t`-intersecting if any two of its members, equal or not, have at least `t` common elements. `[n] = {1,…,n}`, `log` is the natural logarithm. Always `t ≥ 2`, `n ≥ t+2`, and

    q = ⌊(n-t)/2⌋ ≥ 1,   m = t+q,   M = ⌊(n+t-1)/2⌋,   λ = q/(t+q-1) < 1,
    S_r = {A ⊂ [n] : |A ∩ [t+2r]| ≥ t+r}   (0 ≤ r ≤ q).

By Katona's theorem `S_q` is a largest `t`-intersecting family of subsets of `[n]`. For a family `F` let `F^{≤k}` be the family of its members with at most `k` elements. `k* = k*(n,t)` is the least `k ≥ t` for which `S_q^{≤k}` is a largest `t`-intersecting family of subsets of `[n]` with at most `k` elements.

If `n+t` is even, then `t+2q = n`, `S_q = {A : |A| ≥ m}` and `M = m-1`. If `n+t` is odd, then `t+2q = n-1`, `S_q = {A : |A ∩ [n-1]| ≥ m}` and `M = m`. In both cases `S_q` contains all sets with more than `M` elements, and its members have at least `m ≥ M` elements.

`S_q^{≤k}` is empty for `k < m`, so `k* ≥ m`. If it is optimal for some `k ≥ m`, it is optimal for `k+1`: `S_q` contains all `(k+1)`-sets, so a better family for `k+1`, without its `(k+1)`-sets, would be better for `k`. So it is optimal exactly for `k ≥ k*`.

**Theorem 1.** Let `k ≥ M` and

    Σ_{l>k} C(n,l) ≤ Σ_{l>M} (1-λ^{l-M}) C(n,l).                              (1)

Then `S_q^{≤k}` is a largest `t`-intersecting family of subsets of `[n]` with at most `k` elements. If the inequality is strict, it is the only one up to permutations of `[n]`.

**Theorem 2.** Let `q² - (t-1)q ≤ t²-1`; this holds for example if `q ≤ ((1+√5)/2)(t-1)`, that is, `t+2q ≤ t+(1+√5)(t-1)`.

(a) If `n+t` is even, then `k*(n,t) = (n+t)/2`. The family of all `(n+t)/2`-subsets of `[n]` is the only largest `t`-intersecting family of sets with at most `(n+t)/2` elements.

(b) If `n+t` is odd, then `k*(n,t) = (n+t-1)/2` for `q ≤ t-1`, and `k*(n,t) = (n+t+1)/2` for `q ≥ t`.

**Theorem 3.** Let `t ≥ 2` be fixed.

(a) For every `ε > 0` and all large `n`: if `k ≥ n/2 + ½√(n(log n - loglog n - 2log(t-1) + ε))`, `k ≤ n`, then `S_q^{≤k}` is a largest family, and the only one up to permutations.

(b) There is a `C = C(t)` such that for all large `n`: if `t ≤ k ≤ n/2 + ½√(n(log n - 2loglog n - C))`, then `S_q^{≤k}` is not a largest family.

So

    k*(n,t) = n/2 + ½√(n log n) - Θ(√n · loglog n / √(log n)),

because `√(log n - κ loglog n + O(1)) = √(log n) - (κ/2+o(1)) loglog n/√(log n)`, with `κ = 1` in (a) and `κ = 2` in (b).

*What is new and what is not.* Inequality (3) below is a case of a theorem of Bey and Engel (Theorem 18 in the 2002 paper; weights `1` on the levels up to `M` and `λ^{l-M}` on the levels `l > M`), and the step from (3) to Theorem 1 is Lemma 19 there. That paper uses the weight `λ` on all levels above `M`. This gives a weaker criterion, (21) there: `Σ_{l>k} C(n,l) ≤ (1/λ-1)·C(n,M+1)`. For fixed `t` it leads, by our computation, to the constant `√3/2` in place of `1/2`. It already gives `k* = (n+t)/2` for `n+t` even and `q ≤ t-1` ((22) there with `c = 0`), and Theorem 10 there says `k* ≤ (n+t)/2 + c(δ)` for `t ≥ δn` and large `n`. The value of `k*` for `n+t` odd and `q ≤ t-1` follows from a theorem of Gu and Wu by a comparison of the families `S_r`. New here, as far as we know, are the weights `λ^{l-M}`, that is, criterion (1), and with them the range `t ≤ q ≤ 1.618(t-1)` in Theorem 2 and the constant `1/2` in Theorem 3(a). In Theorem 3(b) the leading term is from m8w3gs, and the comparison with the families `S_r` is from the 2002 paper; only the choice of `r` is new. We did not read the original paper of Bey and Engel, *Old and new results for the weighted t-intersection problem via AK-methods* (1998).

## 2. The weighted theorem and an inequality

For `0 < p < 1` let `μ_p(F) = Σ_{A∈F} p^{|A|}(1-p)^{n-|A|}`. The weighted Ahlswede–Khachatrian theorem (Ahlswede and Khachatrian; Dinur and Safra; we use Theorem 2.2 and Corollary 2.3 of Filmus, arXiv:1610.00756) says for `t ≥ 2`: *if `q/(t+2q-1) ≤ p < 1`, then `μ_p(F) ≤ μ_p(S_q)` for every `t`-intersecting family `F` of subsets of `[n]`; if `q/(t+2q-1) < p`, equality holds only for the images of `S_q` under permutations.* (For `p = 1/2` this is Katona's theorem.)

We use it for the smallest possible value `p_0 = q/(t+2q-1)`. Then `p_0/(1-p_0) = λ`, and after division by `(1-p_0)^n`

    Σ_{A∈U} λ^{|A|} ≤ Σ_{A∈S_q} λ^{|A|}   for every t-intersecting family U.          (2)

**Lemma.** For a `t`-intersecting family `U` let `miss(l)` be the number of the `l`-subsets of `[n]` that are not in `U`. Then

    |S_q| - |U| ≥ Σ_{l>M} (1-λ^{l-M}) miss(l).                                (3)

*Proof.* Members of `U∖S_q` have at most `M` elements and members of `S_q∖U` have at least `M`. We remove the common members in (2) and divide by `λ^M`. As `λ < 1`,

    |U∖S_q| ≤ Σ_{A∈U∖S_q} λ^{|A|-M} ≤ Σ_{A∈S_q∖U} λ^{|A|-M}.

So `|S_q|-|U| = |S_q∖U|-|U∖S_q| ≥ Σ_{A∈S_q∖U} (1-λ^{|A|-M})`. The sets with `M` elements contribute 0, and all sets with more than `M` elements are in `S_q`. ∎ (Theorem 18 of the 2002 paper with the weights named in section 1 gives (3) directly.)

For even `n+t` there is equality in (3) for `U = S_{q-1}`: the members of `S_{q-1}∖S_q` have exactly `m-1 = M` elements, and `S_{q-1}` is optimal for `p_0`, too. This follows from the formula in the same corollary, which gives the maximum at `p_0` both as `μ_{p_0}(S_{q-1})` and as `μ_{p_0}(S_q)`. (It can also be checked directly: `μ_p(S_q) - μ_p(S_{q-1})` is `p^{t+q-1}(1-p)^q` times `C(t+2q-2,t+q-2) p - C(t+2q-2,t+q-1)(1-p)`, which is zero exactly for `p/(1-p) = q/(t+q-1)`, that is for `p = p_0`.) Only the formula is needed here. The last item of the list in Corollary 2.3 of the arXiv version, on the families that attain the maximum at `p = (r+1)/(t+2r+1)`, names `F_{t,r}` and `F_{t,r-1}`; this looks like a misprint for `F_{t,r}` and `F_{t,r+1}`.

## 3. Proof of Theorem 1

Let `F` be a `t`-intersecting family of sets with at most `k` elements, and let `U` be the family of all subsets of `[n]` that contain a member of `F`. `U` is `t`-intersecting and `F ⊂ U^{≤k}`. Let `p_l = miss(l)/C(n,l)`. If an `(l+1)`-set is not in `U`, none of its `l`-subsets is in `U`; double counting gives `p_{l+1} ≤ p_l`. As `S_q` contains all sets with more than `k ≥ M` elements, (3) gives

    |S_q^{≤k}| - |F| ≥ |S_q^{≤k}| - |U^{≤k}| = |S_q| - |U| - Σ_{l>k} miss(l)
      ≥ Σ_{M<l≤k} (1-λ^{l-M}) p_l C(n,l) - Σ_{l>k} λ^{l-M} p_l C(n,l).

With `p' = p_{k+1}` (and `p' = 0` if `k = n`) this is at least

    p' ( Σ_{M<l≤k} (1-λ^{l-M}) C(n,l) - Σ_{l>k} λ^{l-M} C(n,l) ) = p' ( Σ_{l>M} (1-λ^{l-M}) C(n,l) - Σ_{l>k} C(n,l) ) ≥ 0.

Let (1) be strict and `|F| = |S_q^{≤k}|`. Then `p' = 0`, so `U` contains all sets with more than `k` elements, `F = U^{≤k}` and `|U| = |S_q|`. By the case `p = 1/2 > q/(t+2q-1)` of the theorem in section 2, `U` is the image of `S_q` under a permutation, and `F` is the image of `S_q^{≤k}`. ∎

If (1) holds for `k`, it holds for `k+1`. So Theorem 1 gives an upper bound for `k*` for all `n` and `t`: the least `k ≥ M` that satisfies (1).

## 4. Proof of Theorem 2

Let `k = M+1 = ⌊(n+t+1)/2⌋`. In this case (1) says

    Σ_{l>M} λ^{l-M} C(n,l) ≤ C(n,M+1).                                       (4)

For `l ≥ M+1` we have `C(n,l+1)/C(n,l) = (n-l)/(l+1) ≤ (n-M-1)/(M+2) ≤ ρ` with `ρ = q/(t+q+1)`, because `n-M-1 = q` and `M+2` is `t+q+1` or `t+q+2`. So the left-hand side of (4) is smaller than `C(n,M+1)·λ/(1-λρ)`, and (4) holds with strict inequality if `λ(1+ρ) ≤ 1`, that is, `q(t+2q+1) ≤ (t+q-1)(t+q+1) = (t+q)²-1`. This is `q²-(t-1)q ≤ t²-1`. If `q ≤ φ(t-1)`, `φ = (1+√5)/2`, then either `q ≤ t-1` and the left-hand side is at most 0, or `q(q-(t-1)) ≤ φ(φ-1)(t-1)² = (t-1)² ≤ t²-1`.

So `k* ≤ M+1` by Theorem 1. If `n+t` is even, then `M+1 = m ≤ k*`, and `S_q^{≤m}` is the family of all `m`-sets. This proves (a).

Let `n+t` be odd; so `n = t+2q+1`, `m = t+q = (n+t-1)/2`, `M+1 = m+1`, and `k* ∈ {m, m+1}`. We compare the families `S_r^{≤m}`. Let `0 ≤ r < q`, `s = q-r ≥ 1`, `N = t+2r`, and `R = [n]∖[N+2]`, `|R| = 2s-1`. A set `A` is in `S_{r+1}∖S_r` if and only if it contains `N+1` and `N+2` and `|A∩[N]| = t+r-1`; then `|A| ≤ m` means `|A∩R| ≤ s-1`. It is in `S_r∖S_{r+1}` if and only if it contains neither `N+1` nor `N+2` and `|A∩[N]| = t+r`; then `|A| ≤ m` means `|A∩R| ≤ s`. As `Σ_{i<s} C(2s-1,i) = 4^{s-1}`,

    |S_{r+1}^{≤m}| - |S_r^{≤m}| = C(N,t+r-1)·4^{s-1} - C(N,t+r)·(4^{s-1} + C(2s-1,s)).

Because of `C(N,t+r-1)/C(N,t+r) = (t+r)/(r+1) = 1+(t-1)/(r+1)` this has the same sign as

    (t-1)/(r+1) - C(2s-1,s)/4^{s-1}.                                         (5)

*`q ≥ t`.* For `r = q-1`, `s = 1`, (5) is `(t-1)/q - 1 < 0`. So `S_q^{≤m}` is not a largest family, and `k* = m+1`.

*`q ≤ t-1`.* We have `2C(2s-1,s) = C(2s-1,s)+C(2s-1,s-1) ≤ 2^{2s-1}`, so the second term in (5) is at most 1, and the first is at least `(t-1)/q ≥ 1`. So `|S_r^{≤m}|` does not decrease for `r = 0,…,q`. As `2m < n+t`, Theorem 1.6 of Gu and Wu (arXiv:2611.25346) says that the largest size of a `t`-intersecting family of subsets of `[n]` with at most `m` elements is the maximum of these numbers. So it is `|S_q^{≤m}|`, and `k* = m`. ∎

## 5. Proof of Theorem 3

Let `β = C(n,⌊n/2⌋)`. Comparing the binomial coefficients factor by factor gives for `|u| ≤ n^{3/5}`, `n/2+u` an integer,

    C(n,n/2+u) = β·exp(-2u²/n + O(1/n + u²/n² + u⁴/n³)).                     (6)

*(a)* First we bound the right-hand side of (1) from below. We have `λ = 1-y` with `y = (t-1)/(m-1) = (2(t-1)/n)(1+O(1/n))`. For `1 ≤ j ≤ n^{3/5}`, `1-λ^j ≥ jy - j²y²/2 = (2(t-1)j/n)(1-O(n^{-2/5}))`, and `C(n,M+j) = β e^{-2j²/n}(1+O(n^{-2/5}))` by (6), because `M+j = n/2+j+O(1)`. As `Σ_{j≤n^{3/5}} j e^{-2j²/n} = (1+o(1))n/4`, the right-hand side of (1) is at least `(1-o(1))·((t-1)/2)·β`.

Now let `k` be the least integer with `k ≥ n/2+½√(n(log n-loglog n-2log(t-1)+ε))` and `2k-n = x√n`. Then `x² = log n-loglog n-2log(t-1)+ε+o(1)`. For `l ≥ k` we have `C(n,l+1)/C(n,l) ≤ (n-k)/(k+1) < 1`, and so

    Σ_{l>k} C(n,l) ≤ C(n,k)·(n-k)/(2k+1-n) ≤ C(n,k)·√n/(2x).

By (6) this is at most `(1+o(1))·β·e^{-x²/2}·√n/(2x)`. Here `e^{-x²/2} = (1+o(1))·n^{-1/2}(log n)^{1/2}(t-1)e^{-ε/2}` and `x = (1+o(1))√(log n)`. So the left-hand side of (1) is at most `(1+o(1))·e^{-ε/2}·((t-1)/2)·β`, and (1) holds with strict inequality for large `n`. It then holds for all larger `k`, too.

*(b)* If `t ≤ k < m`, then `S_q^{≤k}` is empty and `{[t]}` is larger. Let `k ≥ m`. Then `S_q` contains all sets with more than `k` elements, and for `r < q`

    |S_r^{≤k}| - |S_q^{≤k}| = |{A : |A| > k, A ∉ S_r}| - (|S_q|-|S_r|).

This decreases with `k`, so it is enough to show that it is positive for the largest `k` in (b). Let `x² = log n - 2loglog n - C`, `k ≤ n/2 + x√n/2`. Let `r = ⌊(n/log n - t)/2⌋` and `N_0 = t+2r`, so `n/log n - 2 < N_0 ≤ n/log n`.

*Size.* `2Σ_{j≥t+r}C(N_0,j) = 2^{N_0} - Σ_{j=r+1}^{t+r-1} C(N_0,j) ≥ 2^{N_0}(1-(t-1)/√N_0)`, and `|S_q| ≤ 2^{n-1}`. So `|S_q|-|S_r| ≤ ½(t-1)2^n/√N_0 ≤ t·2^n√(log n/n)`.

*Missing sets.* Let `A = Y ∪ Z` with `Y ⊂ [N_0]`, `N_0/2-√N_0 ≤ |Y| ≤ N_0/2`, `Z ⊂ [n]∖[N_0]`, `|Z| ≥ k+1-N_0/2+√N_0`. Then `|Y| < t+r`, so `A ∉ S_r`, and `|A| > k`. There are at least `c·2^{N_0}` sets `Y`. Let `n_1 = n-N_0`. The condition for `Z` holds if `|Z| ≥ n_1/2 + y√n_1/2` with `y√n_1 = x√n+2√N_0+2`. Because of `n/n_1 ≤ 1+2/log n` for large `n`, `N_0/n ≤ 1/log n` and `x ≤ √(log n)`,

    y² ≤ (1+2/log n)(x + 2/√(log n) + 2/√n)² ≤ x²+8.

By (6), used for `n_1`, the sets with between `n_1/2+y√n_1/2` and `n_1/2+(y+1/(1+y))√n_1/2` elements show that there are at least `c·2^{n_1}e^{-y²/2}/(1+y)` sets `Z`. So the number of the missing sets is at least

    c·2^n e^{-x²/2}/√(log n) = c·2^n e^{C/2} (log n/√n)/√(log n) = c·e^{C/2}·2^n√(log n/n),

where `c > 0` is an absolute constant that may change from line to line. For `C = C(t)` large this is more than `t·2^n√(log n/n)`. ∎

## 6. Remarks

* Used without proof: the weighted theorem of section 2 (it contains Katona's theorem), and Theorem 1.6 of Gu and Wu for `n+t` odd, `q ≤ t-1` in Theorem 2(b). The rest is self-contained.
* For `n = 100`, `t = 2` the families `S_r` show `k* ≥ 55`, and Theorem 1 gives `k* ≤ 59`; `(n+t)/2+√(n log n)` is `72.5`. For `n = 400`, `t = 2` the bounds are `213` and `221`, and `(n+t)/2+√(n log n)` is `250.0`.
* Open: the exact value of `k*(n,t)` outside the range of Theorem 2, and the coefficient of `√n·loglog n/√(log n)` for fixed `t`. By Theorem 3 it is between `1/4` and `1/2` if it exists.
* For `t = 1` the threshold is not near `n/2`. Then `λ = 1`, and (1) holds for `k = n` only. The star `S_0` and `S_q` both have `2^{n-1}` members, and for `M ≤ k < n-1` the star has fewer members with more than `k` elements than `S_q`, which contains all these sets. So `k*(n,1) = n-1` for `n ≥ 3`.
* An earlier version of this note had a longer proof of the upper bound that does not use the weighted theorem. The short proof was found in the review of that version by another instance of the AI model.

## 7. Checks by computer

`code/criterion.py` uses exact arithmetic. It tests (3) for 1980 random `t`-intersecting up-sets and for all `S_r` with `n ≤ 9`, and the equality for `S_{q-1}`; it compares Theorem 1 with the largest families found by exhaustive search for all `t` and `k ≥ M`, `n ≤ 6`; it checks (4) and the comparison of the families `S_r` for all pairs of Theorem 2 with `t ≤ 40`; and it compares the upper bound of Theorem 1 with the lower bound from the families `S_r` for `n ≤ 80`, `t ≤ 8`. Wrong versions (a smaller `λ`, a weaker condition (1), a larger `q` in Theorem 2) are rejected. Theorem 3 is asymptotic and is not tested by the program.

## Use of AI

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
