# Same macroscopic bath, different heat costs

Take inverse temperature and Boltzmann constant equal to one. All logarithms are natural. Write $`a=\ln 2`$, $`k=\lfloor N^{2/3}\rfloor`$. A degenerate memory starts maximally mixed on $`2^k`$ labels independently of a Gibbs bath. Apply any unitary to this pair only. Require probability at least $`1-N^{-3}`$ of the all-zero label. Let Q be the minimum increase in bath mean energy. There are no fresh systems, records or extra entropy sinks.

The bath consists of N spins with gap a and a register with the following spectrum, for $`1\le j\lt N`$.

```math
f(x)=x^{12}(1-x)^{12},\quad
E_j=aj-\ln f(j/N),\quad g_j=2^j .
```

The dense register includes every j. The sparse one uses multiples of $`L=\lceil N^{4/5}\rceil`$. Conditional on j, the excited spin count has law Bin(N,1/3). The register weight is proportional to f because its degeneracy cancels the linear energy. Consequently, in both cases energy divided by N converges in distribution to $`a(1/3+X)`$, with X of density proportional to f on (0,1). This follows by Riemann sums, since the log correction is uniformly O(log N). Energy divided by N is bounded, so both heat capacities are asymptotic to $`a^2 N^2\mathrm{Var}(X)`$. The register itself costs N+o(N) qubits of dimension in both cases.

**Theorem.** For all sufficiently large N reset is feasible. The optimal excess satisfies

```math
Q-ak=
\begin{cases}
\Theta(N^{-2/3}) & \text{dense},\\
(9/4+o(1))N^{1/3} & \text{sparse}.
\end{cases}
```

## Dense register

When j+k is available, append the k-bit memory label to the j-bit degeneracy label and zero the memory. This injection on basis states extends to a permutation. Complete it arbitrarily on the remaining mass $`O((k/N)^{13})`$, which is below the error tolerance and contributes $`O(N(k/N)^{13})`$ to excess heat.

On the injection, the excess equals $`\ln f(j/N)-\ln f((j+k)/N)`$. Write $`h=k/N`$. On $`2h\le x\le1-2h`$ its first-order term integrates to zero even in the discrete weighted sum, by reflection. The remainder is bounded by a constant times $`h^2(x^{-2}+(1-x)^{-2})`$, integrable against the sampled density with uniformly bounded average. The omitted boundary strips contribute $`O(h^{13}\ln N)`$. Thus the upper bound is O(h²).

For necessity, the output memory entropy is at most $`e=H_2(N^{-3})+akN^{-3}`$, with binary entropy in nats. By subadditivity, bath entropy rises by at least ak−e. For final bath state σ and initial Gibbs state τ, relative entropy satisfies $`D(\sigma\Vert\tau)=Q-\Delta S_B`$. By Pinsker and the O(N) spectral range, this is at least a positive constant times $`(Q/N)^2`$. Since Q ≥ ak−e and e=o(h²), the lower bound follows.

**Continue with [Why the sparse register cannot absorb the string cheaply](isolated-bands.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
