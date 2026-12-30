from math import comb, exp, log, lgamma, isclose

for n in (18, 31):
    for stride in (1, 4):
        for j in range(stride, n, stride):
            f = (j / n * (1 - j / n)) ** 12
            e = j * log(2) - log(f)
            assert isclose(2**j * exp(-e), f)
            assert sum(comb(n, m) for m in range(n+1)) == 2**n

for b in (100, 500, 2000):
    n, k = b**3, b**2
    m = n // 3
    def size(x):
        return lgamma(n+1)-lgamma(x+1)-lgamma(n-x+1)
    lo, hi = 0, 2*k
    for _ in range(60):
        mid = (lo+hi)/2
        if size(m+mid)-size(m) < k*log(2):
            lo = mid
        else:
            hi = mid
    ratio = (hi-k)*log(2)/b
    print(b, round(ratio, 3))
assert abs(ratio-2.25) < 0.05
