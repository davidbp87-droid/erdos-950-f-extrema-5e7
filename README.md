# Erdős Problem #950 — extrema of f(n) = Σ_{p<n} 1/(n−p) for n ≤ 5·10⁷

**Partial result only (finite data).** This does not solve Erdős Problem
#950 and is not a prize claim.

## Problem

Let f(n) = Σ_{p<n} 1/(n−p) over primes p. Is liminf f(n) = 1?
Is limsup f(n) = ∞? Is f(n) = o(log log n) for all n?
(erdosproblems.com/950, checked 2026-12-24; open. December 2026 work:
composite blocks with f ≤ 1+o(1) on Zenodo; a second-moment bound
reviewed 2026-12-22; neither decides the pointwise questions.)

## Result

For **3 ≤ n ≤ 50,000,000**:

- **Unique minimum at n = 223**, f(223) = 0.601780537802728…
  (second smallest f(1361) = 0.602053939206691…, gap 2.734·10⁻⁴).
- **Unique maximum at n = 8,573,450**, f(8573450) = 2.631519860579449…
  (second largest f(6561020) = 2.628361857935442…, gap 3.158·10⁻³).

This extends the July 2026 exact extrema through 2·10⁶ (unique minimum
n = 223, unique maximum n = 1,954,370, f = 2.568366825150723…) by a
factor 25 in range. The global minimum over the whole range is still
the small value at n = 223; dyadic-range minima rise from ≈0.602 at
n ≈ 10³ to ≈0.687 at n ≈ 2.5·10⁷ (full table in `results.log`),
consistent with liminf f(n) = 1 but far from proving it.

## Method and exactness

f is the convolution of a_j = 1_{j prime} with b_k = 1/k, computed for
all n ≤ 5·10⁷ by blocked float64 FFT (block 2²², overlap-add; array
SHA-256 in `final950.npy.sha256`, array itself not included, 400 MB).
Screening is floating point, so the extrema claim rests on the gap
versus FFT error, checked three ways:

1. Exact scaled-integer intervals (verify950.py, stdlib only):
   S(n) = Σ_{p<n} ⌊10¹⁸/(n−p)⌋ gives f(n) ∈ [S/10¹⁸, (S+π(n−1))/10¹⁸].
   For n = 223, 1361, 6561020, 8573450 the exact intervals are pairwise
   disjoint in the claimed order, with widths ≤ 5.8·10⁻¹³.
2. FFT values at those candidates and at 8 random n ∈ [10⁶, 5·10⁷]
   lie inside the exact intervals (max deviation outside an interval:
   1.1·10⁻¹⁶). Observed FFT error ≲ 10⁻¹⁵, versus gaps ≥ 2.7·10⁻⁴.
3. At N = 2·10⁶ the same code reproduces the July 2026 extrema
   locations (223 and 1,954,370) and values.

Caveat, stated plainly: the screening step is float64 FFT, not exact
integer arithmetic over the full range. The margin (gap/error ≳ 10¹¹)
and the exact candidate/sample checks make a missed extremum
implausible, but this is not a formal interval-arithmetic certificate
over all 5·10⁷ values.

## Reproduce

```
nice -n 10 python3 census950.py 50000000 4194304 final950.npy
python3 verify950.py 223 1361 6561020 8573450
```

## Novelty check (2026-12-24)

erdosproblems.com/950 open; Formal Conjectures research-open (three
parts). Zenodo December 2026: composite-block results (f ≤ 1+o(1) on
blocks), not extrema tables. No OEIS sequence for these extrema was
found. No exact extrema beyond 2·10⁶ found in OEIS, Zenodo/DataCite,
or December 2026 claims. Search report, not a proof of priority.

## Disclosure

Computed with AI assistance: Muse (Meta) Spark 1.3 wrote and ran the code
and checks, commissioned and authorized by David Balsa, who did not
personally verify the mathematics. No peer review. See SUBMISSION.md.
