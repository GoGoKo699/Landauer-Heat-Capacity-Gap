"""Periodic shell prediction and an independent finite sort of the split levels."""
from math import exp, floor, fsum, isqrt, log, log2
from bisect import bisect_left

a = log(2)


def S(x, period):
    return fsum(exp(-2.25*(x-period*j)**2) for j in range(-9, 10))


def g(y):
    k = floor(y)
    return k + 2 - 2**(1+k-y)


def integrate(period, n):
    vals = []
    for i in range(n):
        x = period*((i+.5)/n-.5)
        w = S(x, period)
        y = log2(w/S(x+1, period))
        vals.append((w, w*y, w*g(y)))
    z, smooth, sorted_cost = [fsum(col) for col in zip(*vals)]
    return a*smooth/z, a*sorted_cost/z


def finite(N, period):
    # Compute the maximally mixed sorted comparison. No Hilbert-space arrays.
    k = isqrt(N)
    d = 1 << k
    f = {j: (j*(N-j))**12 for j in range(period*k, N, period*k)}
    Z = sum(f.values()) * 3**N
    rows = []
    choose = 1
    for h in range(N+1):
        for j, fj in f.items():
            energy = (j+h)*a - log(fj)
            rows.append((energy, choose << j, (choose*fj << (N-h))/Z))
        choose = choose*(N-h)//(h+1)
    rows.sort()
    ranks = []
    total = 0
    for _, count, _ in rows:
        total += count
        ranks.append(total)
    value = overflow = 0.
    left = 0
    for E, count, prob in rows:
        right = left+d*count
        if prob:
            index = bisect_left(ranks, left+1)
            while left < right:
                edge = min(right, ranks[index]) if index < len(rows) else right
                w = prob*((edge-left)/(d*count))
                if index == len(rows):
                    overflow += w
                value += w*(rows[min(index,len(rows)-1)][0] - E - k*a)
                left = edge
                index += 1
        left = right
    return value, overflow


if __name__ == '__main__':
    for p in (1, 2):
        for n in (1000, 10000, 100000):
            smooth, sorted_cost = integrate(p,n)
            print(f'period={p} cells={n} smooth={smooth:.10f} sorted={sorted_cost:.10f}')
        assert abs(sorted_cost - (0 if p == 1 else .5394843901)) < 1e-8
        assert abs(smooth - (0 if p == 1 else .5022464251)) < 1e-8
        for N in (100,400,900,1600):
            value, tail = finite(N,p)
            print(f'period={p} N={N} finite comparison={value:.8f} overflow={tail:.3g}')
