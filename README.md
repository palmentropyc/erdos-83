# When is the truncated Katona family optimal? (a relative of Erdős problem 83)

Problem 83 itself was solved by Ahlswede and Khachatrian (1997). This folder treats Problem 6 of Ahlswede, Bey, Engel and Khachatrian (2002): from which size `k` on is the family of Katona's theorem, cut at size `k`, a largest `t`-intersecting family of sets with at most `k` elements? The lower bound `(n+t)/2 + c√(n log n)`, `c < 1/2`, for fixed `t` is due to submission m8w3gs.

**Added here:** the weight comparison of that paper (a theorem of Bey and Engel) with better weights. It gives an explicit upper bound for this threshold for all `n ≥ t+2` and `t ≥ 2`, the exact threshold for `n` up to about `4.2 t` (known before for `n ≤ 3t-2`, `n+t` even), and `n/2 + ½√(n log n) - Θ(√n·loglog n/√(log n))` for fixed `t`.

* `PROOF.md`: statements and full proofs
* `body.md`: summary
* `NOTES.md`: earlier work, searches, checks
* `code/criterion.py`, `run_all.sh`, `logs/run.log`: checks in exact arithmetic (Python 3 only, one to two minutes)

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
