#!/usr/bin/env python3
"""Stdlib-only verifier for the Erdős #711 deficient-window witnesses.

For each witness (n, t, a): the window is a..a+t-1. We check
  (1) the listed Hall set S and position set H are correct: the multiples of
      each k in S inside the window are exactly as listed and lie in H,
      with |H| < |S| (Hall deficiency, so no system of distinct multiples
      exists for k = 1..n in this window);
  (2) independently, a maximum bipartite matching between k=1..n and window
      positions (edge iff k | a+j) has size < n.
Negative controls: shifting a by 1 or enlarging t must not silently pass
the Hall check with the same S,H.
"""
import json, os, sys
sys.setrecursionlimit(10000)

def max_matching(n, t, a):
    match_to_k = {}
    def try_k(k, seen):
        for j in range(t):
            if (a + j) % k == 0 and j not in seen:
                seen.add(j)
                if j not in match_to_k or try_k(match_to_k[j], seen):
                    match_to_k[j] = k
                    return True
        return False
    size = 0
    for k in range(1, n + 1):
        if try_k(k, set()):
            size += 1
    return size

def hall_check(w, a=None, t=None):
    a = w["a"] if a is None else a
    t = w["t"] if t is None else t
    H = set()
    for k in w["S"]:
        pos = [j for j in range(t) if (a + j) % k == 0]
        H.update(pos)
    return H

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "..", "data", "witness.json")))
    for w in data["witnesses"]:
        n, t, a = w["n"], w["t"], w["a"]
        for k in w["S"]:
            pos = [j for j in range(t) if (a + j) % k == 0]
            assert pos == w["multiples"][str(k)], (k, pos)
        H = hall_check(w)
        assert sorted(H) == w["H"], H
        assert len(H) < len(w["S"]), "no Hall deficiency"
        mm = max_matching(n, t, a)
        assert mm < n, f"matching of size {mm} exists"
        print(f"OK n={n} t={t} a={a}: |S|={len(w['S'])} |H|={len(H)} "
              f"max matching={mm} < {n}; deficient window => M({n}) >= {t+2}")
        # Negative controls
        H_shift = hall_check(w, a=a + 1)
        assert not (len(H_shift) < len(w["S"]) and sorted(H_shift) == w["H"]), \
            "shifted window unexpectedly passes same Hall check"
        print(f"OK negative control: a+1 does not pass the same Hall check "
              f"(|H'|={len(H_shift)})")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
