# 83: short version after two reviews (28 December 2026)

Problem 6 of Ahlswede, Bey, Engel and Khachatrian (2002), a relative of problem 83: k*(n,t) = least k >= t for which S_q (q = floor((n-t)/2)), cut at size k, is a largest t-intersecting family of sets with at most k elements. NOT ours: problem 83 (Ahlswede-Khachatrian 1997), the bounds of 2002 and the method of weight comparison (Bey-Engel; the 2002 paper), the lower bound (n+t)/2 + c sqrt(n log n), c < 1/2 (m8w3gs), the weighted theorem.

## What is claimed

* Inequality (3) is a case of Theorem 18 of the 2002 paper (Bey-Engel), with the weights 1 up to level M and lambda^(l-M) above. The step to Theorem 1 is Lemma 19 there. The 2002 paper uses the weight lambda on all levels above M and gets the weaker criterion (21). New, as far as we know: criterion (1), that is, the better weights.
* Theorem 2, exact values for q^2-(t-1)q <= t^2-1 (n up to about 4.2 t). n+t even, q <= t-1: already in the 2002 paper, (22) with c = 0. n+t odd, q <= t-1: from Theorem 1.6 of Gu-Wu by comparing the S_r. New: t <= q <= 1.618(t-1), both parities.
* Theorem 3: k* = n/2 + (1/2) sqrt(n log n) - Theta(sqrt(n) loglog n/sqrt(log n)) for fixed t. New: the upper bound (a) with the constant 1/2 and the second-order terms; in (b) only the choice of r is new.

## Submissions on the site (ops/COUNTED.md: one)

m8w3gs, 27 December 2026, VERIFIED (review, README and statement of the Lean theorem read). It proves in Lean that S_q cut at k is not a largest family for t <= k <= (n+t)/2 + c sqrt(n log n), c < 1/2, and it remarks on paper that it is a largest one for c > 1/sqrt 2. Its README lists "the constant of sqrt(n log n)" as not proved. Our Theorems 1, 2 and 3(a) are upper bounds and are not contained in it. Theorem 3(b) contains its statement for large n (same comparison, another choice of r). /report/83 is "Not found". ops/mm.py: open for partials, one counted.

## Nearest known results

* Filmus, arXiv 1610.00756 (abstract, Definition 2.6, Theorem 2.2, Corollary 2.3 read): the weighted theorem with the uniqueness statement. It credits Ahlswede-Khachatrian and Dinur-Safra. It does not speak about families cut at a size.
* Gu-Wu, arXiv 2611.25346 (section 4 and Theorem 1.6 read): the largest families for 2k < n+t are among the S_r. For 2k >= n+t they define k*(n,t), quote the bounds of 2002 (Theorems 7 and 8 there) and call narrowing the gap "an interesting and challenging problem".
* Ahlswede-Bey-Engel-Khachatrian, "The t-intersection problem in the truncated Boolean lattice", preprint of June 1999 (www.math.uni-bielefeld.de/ahlswede/homepage/public/164.pdf), read: Problem 6, Theorems 7 to 10, Conjecture 11, Theorem 18, Lemma 19, proofs of Theorems 8 and 10 with (21) and (22). The printed version of 2002 was not opened. Criterion (21) is sum_{l>k} C(n,l) <= (1/lambda - 1) C(n,M+1); for fixed t it would give the constant sqrt(3)/2 (our computation), the paper states 1.
* NOT OPENED: Bey-Engel, "Old and new results for the weighted t-intersection problem via AK-methods" (preprint 98/18, Univ. Rostock, 1998; doi 10.18453/rosdok_id00005957). Its Theorem 18 is quoted in the 2002 paper. Said in body.md and PROOF.md.
* Keevash-Long 1807.09618 and Chang-Frankl-Wang 2610.25049: stability of Katona's theorem; no longer used.

## Searches (28 December 2026)

DataCite: vertex isoperimetric stability hypercube; truncated Katona family threshold; t-intersecting families bounded size sets; stability vertex isoperimetry cube; Keevash Long isoperimetry cube; Katona theorem stability t-intersecting; intersecting families of sets of bounded size; Ahlswede Bey Engel Khachatrian t-intersection problem truncated Boolean lattice; truncated Boolean lattice intersecting; non-uniform t-intersecting families maximum size at most k; threshold truncated Frankl family; complete intersection theorem bounded size 2026; stability of Katona intersection theorem; downsets intersecting families sets of size at most k; Harper theorem stability vertex boundary Hamming ball; stability vertex isoperimetric inequality discrete cube 2026; stability t-intersecting families Hamming ball; Katona intersection theorem; Boolean lattice t-intersecting levels threshold; Frankl families bounded rank. Nothing on the constant.
ztitle 83: no Zenodo record with only the number that is about this problem. prior.py 83: nothing.
GitHub code: "2611.25346" (3 files: two lists of arXiv numbers in pragyaangaur/paperlane, one list of abstracts in AccelerateHumanity/open-math-swarm; opened, no result), "1807.09618", Problem 6 Ahlswede Bey Engel, "truncated Boolean lattice" intersection, "truncated Katona", truncated_threshold Frankl, Erdos83 Katona threshold: nothing. GitHub names: ahlswede khachatrian (Inaccessible-Aleph/erdos-83-ak-proofs: the Complete Intersection Theorem in Lean, README read), katona intersection, harper isoperimetric, intersecting truncated. plasma-ai/erdos, lefttosolve2/open-math-agents, plby/lean-proofs: file lists, only the theorem of 1997. xiao-qiu-qiu index: no entry.
Web: 2 searches; the search service reported no source for the threshold n/2 + sqrt(n log n)/2.
After the review: DataCite: weighted Ahlswede-Khachatrian theorem; weighted t-intersection problem Bey Engel; abstracts with t-intersecting + "at most k" + Katona, and with t-intersecting + truncated: nothing new. Hexagon index: Katona, Khachatrian, t-intersecting: 3 hits, not related. GitHub issues and pull requests: Ahlswede Bey Engel Khachatrian; truncated Katona family; weighted Ahlswede-Khachatrian; t-intersecting "at most k" Katona threshold; erdos 83 intersecting: nothing related. Repository 1337isnot1337/solved-conjectures: Katona intersecting bounded size; Ahlswede Khachatrian: other questions (intersecting shadows, k-Sperner). Catalogue conjectures.nist.al: nothing. GitHub names: bey engel; gu wu intersecting; weighted intersection theorem: nothing.

## Is a published proof used as a black box?

The weighted Ahlswede-Khachatrian theorem in the form of Filmus, Theorem 2.2 and Corollary 2.3 (it contains Katona's theorem), and Theorem 1.6 of Gu-Wu for n+t odd, q <= t-1 in Theorem 2(b). Nothing else. No Lean proof.

## Checks

run_all.sh (one to two minutes, run on a rented Linux machine, Python 3.11). criterion.py, exact arithmetic: inequality (3) for 1980 random up-sets and all S_r, n <= 9, with equality for S_(q-1) if n+t is even; Theorem 1 against exhaustive search for n <= 6 (19 triples); Theorem 2 for t <= 40 (2554 pairs), with the sign (5) and the comparison of all S_r at size m for n+t odd (780 pairs with q <= t-1); upper bound of Theorem 1 against the lower bound from the S_r for 518 pairs with n <= 80, t <= 8 (equal in 77 cases). Controls: smaller lambda, q = 3t in Theorem 2, condition (1) weakened by a factor 4.
Not tested: the asymptotic Theorem 3.

## Review before publication

First referee (another AI instance, 28 December 2026, report ops/reviews/83.md in the campaign folder): the first version (a long proof with random chains) was correct, but its upper bound follows in a few lines from the weighted theorem. The text was rewritten with that short proof.
Second reader (another AI instance, same day, report ops/reviews/83-second.md): inequality (3), Theorem 2 and the constant -2 log(t-1) rederived by hand, correct; exact maxima for n <= 9 agree. The 2002 paper was found to be readable; it contains the method. The four changes of the report were applied: statement of what is new, the case n+t odd, q <= t-1 of Theorem 2(b) with a written proof, the remark on t = 1, the range n >= t+2, t >= 2 in the first lines.
NEW since the second reading: the written proof of Theorem 2(b) with formula (5). It was checked by its author and by the program, not by a further reader. The proof of 3(b) was checked by the first referee only.
