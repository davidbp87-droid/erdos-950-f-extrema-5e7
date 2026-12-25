# Adversarial review — Erdős #950 extrema to 5·10⁷

## Objections considered

1. **FFT screening error (main caveat).** The full-range scan is float64
   blocked FFT convolution, not exact arithmetic. Mitigations: gaps to
   second extrema are 2.734·10⁻⁴ (min) and 3.158·10⁻³ (max); exact
   scaled-integer intervals at both extrema and both runners-up are
   disjoint in the claimed order; FFT values at 12 sampled n (including
   all four candidates) lie within exact intervals of width ≤ 2.5·10⁻¹²,
   max outside deviation 1.1·10⁻¹⁶; July 2026 extrema to 2·10⁶ are
   reproduced exactly. A missed extremum would require FFT error
   > 1.3·10⁻⁴ at some n, eleven orders above observed error. This is
   overwhelming evidence, honestly labeled as screening + exact
   candidate certification rather than a full interval-arithmetic proof.
2. **Convolution indexing.** f(n) = Σ_j a_j b_{n−j} with a_j = 1_{j prime},
   b_k = 1/k for k ≥ 1, b_0 = 0. Direct Fraction values f(3)=1,
   f(10)=0.801190476190476, f(223)=0.601780537802728 match the array.
   Block overlap-add boundaries: dyadic-range extrema at block edges
   (e.g. n = 4,194,304 region) show no anomalies; July range reproduced
   with a different block size (2¹⁸) in the pilot.
3. **Range convention.** n from 3 (f(2) = 1/1? p<2 none, f(2)=0 by empty
   sum; the July report and we use 3 ≤ n, where f(3)=1). Minimum over
   n ≥ 3 is the meaningful statement; including n=2 would trivialize.
4. **Overclaim.** Finite extrema do not decide liminf/limsup. The rising
   dyadic minima are reported as data, not as a trend proof.

## Verdict

Finite claim stands with the stated screening caveat: unique minimum
f(223) and unique maximum f(8573450) over 3 ≤ n ≤ 5·10⁷, exact values
certified by scaled-integer intervals.
Class: **partial (finite census, FFT-screened with exact candidate
certification)**.
