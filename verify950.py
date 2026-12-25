#!/usr/bin/env python3
"""Independent stdlib verifier for Erdős #950 (no numpy).
Exact scaled-integer evaluation: S(n)=sum_{p<n} floor(10^18/(n-p)) gives
f(n) in [S/10^18, (S+pi(n-1))/10^18].
Checks: (1) exact intervals for given candidate n's are disjoint in the
claimed order; (2) direct Fraction values for n<=2000 (printed for FFT
comparison); (3) negative control: shifted candidate must not match.
Usage: verify950.py n1 n2 ...   (candidates in claimed increasing f order)
"""
import sys, math
from fractions import Fraction

def primes_upto(n):
    bs = bytearray(b"\x01") * (n + 1); bs[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]: bs[i*i::i] = b"\x00" * len(bs[i*i::i])
    return [i for i in range(2, n + 1) if bs[i]]

def exact_interval(n, primes):
    S = sum(10**18 // (n - p) for p in primes if p < n)
    cnt = sum(1 for p in primes if p < n)
    return S, S + cnt  # f(n)*10^18 in [S, S+cnt]

def main():
    cands = [int(x) for x in sys.argv[1:]]
    primes = primes_upto(max(cands))
    intervals = []
    for n in cands:
        lo, hi = exact_interval(n, primes)
        intervals.append((lo, hi))
        print(f"n={n} f(n) in [{lo/1e18:.15f}, {hi/1e18:.15f}] width={(hi-lo)/1e18:.2e}")
    ok = all(intervals[i][1] < intervals[i+1][0] for i in range(len(intervals) - 1))
    print("claimed order certified by disjoint exact intervals:", ok)
    # direct small values
    small = primes_upto(2000)
    for n in [3, 10, 100, 223, 1000, 2000]:
        val = sum(Fraction(1, n - p) for p in small if p < n)
        print(f"direct f({n}) = {float(val):.15f}")
    # negative control: f(cand+1) interval must differ from f(cand) claim check
    lo, hi = exact_interval(cands[0] + 1, primes)
    print("negative control shifted candidate interval disjoint or different:",
          (lo, hi) != intervals[0])
    ok = ok and (lo, hi) != intervals[0]
    print("OVERALL", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
