# Why the sparse register cannot absorb the string cheaply

The spin bands overlap in energy. The quantity that matters for a unitary is their **number of available states below the destination energy**.

## Counting one band against all others

Let $`C(m)=\sum_{r=0}^m\binom Nr`$, and write $`Z_s=(3/2)^N`$ for the spin partition function. At threshold $`y=E_j+am`$ the count from j is $`2^jC(m)`$. Uniformly for integer $`|m-N/3|\le4k`$, this single contribution is at least

```math
e^y f(j/N) Z_s \exp[-O(k^2/N+\log N)].
```

Indeed take the shell at m alone and use Stirling on its binomial probability. Every other register value i is separated in register energy by at least aL−O(log N). Split its states below y into those below y−aL/4 and those in the last aL/4. The first count is at most $`e^{y-aL/4}f(i/N)Z_s`$. In the last interval the spin energy differs from its equilibrium mean by at least aL/2 for large N. Hoeffding's inequality bounds that count by

```math
2 e^y f(i/N) Z_s \exp[-L^2/(2N)] .
```

Summing over i still gives o(1) times the j count, because f on this grid is at least polynomially small, and $`L^2/N`$ dominates $`k^2/N+\log N`$. Thus the **global** cumulative bath count is $`(1+o(1))2^j C(m)`$ throughout the stated window.

## Ranking the input and output

Add a penalty BN to every nonzero output memory label, with constant B larger than the bath spectral range divided by N. The minimum final penalized expectation pairs descending input probabilities with ascending penalized energies. Indeed squared unitary entries form a doubly stochastic matrix, and exchanging two reversed assignments cannot increase the cost. Any admissible final bath energy is at least this minimum minus $`BN^{-2}`$.

Take an initial spin weight m within $`\sqrt N\log N`$ of N/3. Its complement has probability smaller than every inverse polynomial. Even with ties, each associated input rank lies between $`2^{j+k}C(m-1)`$ and $`(1+o(1))2^{j+k}C(m)`$, using the previous threshold one shell down for the lower bound. The first full bath dimension of output ranks costs no penalty. The following comparison locates all these input ranks there.

For $`s=k+O(k^2/N)`$, uniformly after integer rounding, Stirling and Taylor expansion of binary entropy at 1/3 give

```math
\ln C(m+s)-\ln C(m)
=as-\frac{9s^2}{4N}+o(k^2/N).
```

Here log cumulative counts differ from log final shell sizes by O(log N) since the shells increase. The linear slope error costs $`O(k\log N/\sqrt N)`$ and the cubic remainder is $`O(k^3/N^2)`$. The replacement m by m−1 in the initial count also costs only O(log N).

Choose s by rounding $`k+(9/4\pm\eta)k^2/(aN)`$ for any fixed positive η. The two global output counts at $`E_j+a(m+s)`$ bracket **every** rank above, since their logarithms differ from the input log rank by $`\pm\eta k^2/N+o(k^2/N)`$. In particular no penalized slot can be used on this typical set. Each typical energy increase is squeezed between the corresponding two shifts up to rounding. Atypical costs are bounded by O(N), negligible in expectation. Sending η to zero gives the lower bound. The same sorting permutation has negligible failure and attains it. Sorting independently within each band also works by the identical one-band count.

The spin entropy curvature sets the price even though the register dominates the heat capacity. Equality of macroscopic fluctuations gives no guarantee of enough microscopic states within one reset displacement.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
