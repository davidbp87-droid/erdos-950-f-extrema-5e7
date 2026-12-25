#!/usr/bin/env python3
"""Erdos #950: f(n)=sum_{p<n} 1/(n-p) for 3<=n<=N via blocked FFT convolution.
a_j = isprime(j), b_k = 1/k (k>=1); f = a*b evaluated at n.
Screening in float64 (memmap output); extrema candidates recomputed exactly
(scaled integers) by verify950.py. Usage: census950.py N BLOCK outfile.npy
"""
import sys, time, math
import numpy as np

def sieve(n):
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]:
            bs[i*i::i] = b"\x00" * len(bs[i*i::i])
    return np.frombuffer(bytes(bs), dtype=np.uint8)

def main():
    N = int(sys.argv[1]); B = int(sys.argv[2]); out = sys.argv[3]
    t0 = time.time()
    a = sieve(N)                      # uint8 a[j], j=0..N
    f = np.memmap(out, dtype=np.float64, mode="w+", shape=(N + 1,))
    f[:] = 0.0
    size = 2 * B
    nblocks = (N + 1 + B - 1) // B
    # precompute b-block FFTs one row at a time is memory-heavy; recompute per pair
    for i in range(nblocks):
        ab = a[i*B:(i+1)*B].astype(np.float64)
        if len(ab) < B: ab = np.pad(ab, (0, B - len(ab)))
        Fa = np.fft.rfft(ab, size)
        for j in range(nblocks):
            lo_k = j * B; hi_k = min(lo_k + B, N + 1)
            bb = np.zeros(B)
            ks = np.arange(max(lo_k, 1), hi_k)
            if len(ks): bb[ks - lo_k] = 1.0 / ks
            conv = np.fft.irfft(Fa * np.fft.rfft(bb, size), size)
            lo = (i + j) * B
            hi = min(lo + 2 * B - 1, N + 1)
            if lo < N + 1:
                f[lo:hi] += conv[:hi - lo]
        f.flush()
        print(f"a-block {i+1}/{nblocks} elapsed {time.time()-t0:.1f}s", flush=True)
    seg = np.asarray(f[3:N+1])
    imin = int(np.argmin(seg)) + 3; imax = int(np.argmax(seg)) + 3
    print(f"N={N} BLOCK={B} MIN n={imin} f={f[imin]:.15f} MAX n={imax} f={f[imax]:.15f}")
    for name, val in [("MIN", f[imin]), ("MAX", f[imax])]:
        cand = np.nonzero(np.abs(seg - val) < 1e-6)[0] + 3
        print(name, "candidates<1e-6:", len(cand), cand[:50].tolist())
    srt = np.sort(seg)
    print("second smallest", repr(srt[1]), "gap", repr(srt[1] - srt[0]))
    print("second largest", repr(srt[-2]), "gap", repr(srt[-1] - srt[-2]))
    # extrema in dyadic ranges
    lo = 3
    while lo <= N:
        hi = min(lo * 2, N + 1)
        s = np.asarray(f[lo:hi])
        print(f"RANGE [{lo},{hi-1}] min n={int(np.argmin(s))+lo} f={s.min():.15f} "
              f"max n={int(np.argmax(s))+lo} f={s.max():.15f}")
        lo = hi
    print(f"elapsed {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
