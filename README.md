# Erdős Problem #711 — M(27) >= 64, beyond the extrapolated formula

## Problem

For f(n,m) = least L such that the open interval (m, m+L) contains distinct
integers a_k with k | a_k for all 1 <= k <= n, Erdős Problem #711 asks to
prove max_m f(n,m) <= n^{1+o(1)} (Part 1, open; ₹1000 prize) and
max_m (f(n,m) - f(n,n)) -> infinity (Part 2, solved 2026 by van Doorn).
Finite exact values are not prize-eligible. This package is a finite partial
result only.

Define M(n) = max_m f(n,m) (open-interval convention; the half-open
convention differs by 1). An open interval (m, m+L) contains t = L-1
integers; a deficient window of t consecutive integers proves M(n) >= t+2.

## Prior state

A Dec 2026 erdosproblemaday submission (PARTIAL, ~21 Dec 2026) certified
exact M(1..26) = 2,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,34,35,40,43,43,
49,52,52,58,61, matching M(n) = max(2n-1, 3n-17-3*[3|n]) for 2 <= n <= 26,
with general lower-bound constructions M(n) >= 3n-17 (3 ∤ n), >= 3n-20
(3 | n) for n >= 11. Extrapolating the formula predicts M(27) = 61.
(OEIS A390246 is the diagonal f(n,n) of Problem #710, not M(n).)

## Result (25 December 2026)

**M(27) >= 64**, exceeding the extrapolated formula value 61 by 3.

Explicit deficient window of t = 62 consecutive integers starting at
a = 37550594908: the 7 moduli S = {21,22,23,24,25,26,27} have multiples in
the window only at the 6 positions H = {17,18,20,41,42,44} (position j =
a+j), a Hall deficiency, so no system of distinct multiples for k = 1..27
exists in this window. Deficient windows of t = 60 and t = 61 with the same
Hall set are also recorded in `data/witness.json` (giving M(27) >= 62, 63).
Exact M(27) is not determined here (t = 63 was still undecided at packaging;
see logs).

## Method

Hall-deficiency SAT encoding: one-hot residue of the window start a modulo
each maximal prime power Q = p^e <= n (CRT-consistent across composite
moduli), Hall-set variables s_k, hit variables h_j, clause
¬s_k ∨ (a mod Q inconsistent with a multiple of k at j) ∨ h_j, totalizer
cardinality sum h <= sum s - 1, sum s >= 2. CaDiCaL 1.9.5 via python-sat,
phase hints preferring large k in S (correctness-neutral). Encoding
validated by reproducing M(17) = 34 (t=32 SAT, t=33 UNSAT).

## Verification

- `code/verify.py` (stdlib only): checks each witness from the definition
  (listed multiples, Hall deficiency, independent maximum bipartite
  matching = 26 < 27) plus negative controls (a+1 fails the same check).
- `code/search.py n t`: reproduces SAT/UNSAT queries (needs python-sat).
- The lower bound rests only on the explicit witness, not on the solver.

## Novelty check (25 December 2026)

- erdosproblemaday #711 submissions: exact M(n) only to n = 26; other
  Dec 2026 submissions are asymptotic bounds. No M(27) >= 64 (or exact
  M(27)) found.
- Zenodo/DataCite by problem number; OEIS A390246 is f(n,n), not M(n).
- The formula M(n) = max(2n-1, 3n-17-3*[3|n]) was only asserted for
  n <= 26; this result shows it does not extend to n = 27.

## Disclosure

Work produced with AI assistance (Muse (Meta) Spark 1.3) under the direction
of David Balsa, who authorized publication and did not personally check the
mathematics. Not peer reviewed. Partial finite result; not a complete
solution and not a prize claim.
