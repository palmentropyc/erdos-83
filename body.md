Problem 83 itself was solved by Ahlswede and Khachatrian (1997). This is a partial result on a relative of it, Problem 6 of Ahlswede, Bey, Engel and Khachatrian (2002); the lower bound with every constant below 1/2 is due to submission [m8w3gs](https://erdosproblemaday.com/submission/m8w3gs).
**Added here: the weight comparison of that paper with better weights. It gives an explicit upper bound for the threshold for all `n ≥ t+2` and `t ≥ 2`, the exact threshold for `n` up to about `4.2 t` (known before for `n ≤ 3t-2`, `n+t` even), and the matching constant 1/2 for fixed `t`.**

## The question

A family of sets is `t`-intersecting if any two members, equal or not, share at least `t` elements. Let `t ≥ 2`, `q = ⌊(n-t)/2⌋ ≥ 1` and `S_r = {A ⊂ [n] : |A ∩ [t+2r]| ≥ t+r}`. By Katona's theorem (1964) `S_q` is a largest `t`-intersecting family of subsets of `[n]`. Problem 6 asks for which `k` its members with at most `k` elements form a largest `t`-intersecting family of sets with at most `k` elements. Let `k*(n,t)` be the least such `k ≥ t`; then all larger `k` have the property, too.

For every fixed `t ≥ 2`, every constant `c > 0` and all large `n`, the paper of 2002 ([preprint](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/164.pdf), Theorems 7 and 8) gives `(n+t)/2 + c√n < k* ≤ (n+t)/2 + √(n log n)`. [Gu and Wu](https://arxiv.org/abs/2611.25346) call narrowing the gap "an interesting and challenging problem". Submission m8w3gs proved `k* > (n+t)/2 + c√(n log n)` for every `c < 1/2`.

## Results

**Theorem 1.** Let `M = ⌊(n+t-1)/2⌋` and `λ = q/(t+q-1)`. If `k ≥ M` and

`Σ_{l>k} C(n,l) ≤ Σ_{l>M} (1-λ^{l-M}) C(n,l)`,

then `k* ≤ k`. If the inequality is strict, the largest family is unique up to permutations.

**Theorem 2.** Let `q²-(t-1)q ≤ t²-1`, for example `q ≤ 1.618·(t-1)`. If `n+t` is even, `k*(n,t) = (n+t)/2`. If `n+t` is odd, `k*(n,t)` is `(n+t-1)/2` for `q ≤ t-1` and `(n+t+1)/2` for `q ≥ t`.

**Theorem 3.** For fixed `t ≥ 2`,

`k*(n,t) = n/2 + ½√(n log n) - Θ(√n · loglog n / √(log n))`.

More precisely, `½√(n(log n - 2loglog n - C)) < k* - n/2 ≤ ½√(n(log n - loglog n - 2log(t-1) + ε)) + 1` for large `n`, with `C = C(t)` and any `ε > 0`.

## Method

The weighted theorem (Ahlswede and Khachatrian; Dinur and Safra; used in the form of [Filmus](https://arxiv.org/abs/1610.00756), Corollary 2.3) says that `S_q` has the largest measure `μ_p` for all `p ≥ q/(t+2q-1)`. For the smallest such `p`, comparing weights gives `|S_q| - |U| ≥ Σ_{l>M} (1-λ^{l-M}) miss(l)` for every `t`-intersecting `U`, where `miss(l)` is the number of `l`-sets not in `U`. This is an equality for `S_{q-1}` if `n+t` is even. As the missing part of a level does not increase with `l` for an up-set, Theorem 1 follows. Theorems 2 and 3 are estimates of binomial sums; for `n+t` odd and `q ≤ t-1` we use a theorem of Gu and Wu for `2k < n+t`. The lower bound in Theorem 3 compares `S_q` with `S_r`, as in the 2002 paper and m8w3gs, with `t+2r` close to `n/log n`.

## What is not claimed

* The inequality above is a case of a theorem of Bey and Engel (Theorem 18 in the 2002 paper), and the step to Theorem 1 is Lemma 19 there. That paper uses the weight `λ` on all levels above `M` and gets a weaker criterion, (21), which already gives `k* = (n+t)/2` for `n+t` even, `q ≤ t-1`; its Theorem 10 gives `k* ≤ (n+t)/2 + c(δ)` for `t ≥ δn` and large `n`. New here, as far as we know, are the weights `λ^{l-M}`, and with them the range `t ≤ q ≤ 1.618(t-1)` in Theorem 2 and the constant 1/2 in Theorem 3. We did not read the original paper of Bey and Engel (1998).
* The leading term of the lower bound is from m8w3gs.
* For `n+t` odd, `q ≤ t-1`, the value in Theorem 2 follows from Theorem 1.6 of Gu and Wu by comparing the families `S_r`.
* Open: the exact value of `k*` outside the range of Theorem 2, and the coefficient of the second term in Theorem 3 (if it exists, it is between 1/4 and 1/2).

## Files

`PROOF.md` has the full proof. `sh run_all.sh` tests the inequality, Theorem 1 (exhaustive search for `n ≤ 6`) and Theorem 2 (`t ≤ 40`) in exact arithmetic; wrong versions are rejected as controls.

## Use of AI

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
