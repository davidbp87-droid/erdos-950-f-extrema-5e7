# Submission — Erdős Problem #950 (partial, finite extrema)

Repository: https://github.com/davidbp87-droid/erdos-950-f-extrema-5e7

**Author:** David Balsa <davidbp87@gmail.com>
**Consent to publish:** yes.
**AI disclosure:** Muse (Meta) Spark 1.3 wrote and ran the code and the
checks, commissioned and authorized by David Balsa. David Balsa authorized
this work and did not personally verify the mathematics. No peer review;
no professional mathematician has checked this.

## Claim (partial result; does not solve #950)

For f(n) = Σ_{p<n} 1/(n−p) and 3 ≤ n ≤ 50,000,000: unique minimum
f(223) = 0.601780537802728… and unique maximum
f(8573450) = 2.631519860579449…, extending the exact extrema through
2·10⁶ from July 2026 (min n=223, max n=1,954,370) by a factor 25.
Gaps to second extrema: 2.734·10⁻⁴ (min, at n=1361) and 3.158·10⁻³
(max, at n=6561020).

Method: blocked float64 FFT convolution screening; exact scaled-integer
interval certification of extrema and runners-up (verify950.py, stdlib);
FFT-vs-exact sample agreement ≲10⁻¹⁵. The screening caveat is stated
explicitly in README.md/ADVERSARIAL.md. Code census950.py.

Finite data only; liminf/limsup questions remain open.

— David Balsa <davidbp87@gmail.com>
