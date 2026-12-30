# Reset heat when neighboring bands overlap

**With band spacing 2k the optimal limiting excess heat is approximately 0.53948439. With spacing k it vanishes.** Both baths have the same leading heat capacity. The jump comes from shifting a periodic distribution by one unit and sorting discrete ranks inside its peaks.

## Model and formula

At inverse temperature one let a = ln 2 and k = ⌊√N⌋. Use N independent spins of gap a and the [engineered register](https://github.com/GoGoKo699/Landauer-Heat-Capacity-Gap/blob/886df43ff81f746abe08ada7667bfbd6d782d836/science/results.md) with labels j the positive multiples of integer L below N. Its degeneracy is 2ʲ, energy aj − ln f(j/N) and f(y) = [y(1 − y)]¹². Both parts start in their joint Gibbs state. A single externally driven unitary on the bath and an independent k-qubit degenerate memory must reset the memory to joint vacuum at half-diamond error at most N⁻³. The input may have a reference. Q is the least worst-input energy gain of the complete bath. No other system, measurement or work constraint enters.

Suppose L/k tends to p in (0,∞). Define the following functions, with j ranging over all integers in the sum.

> S(x) = Σⱼ exp[−9(x − jp)²/4]  
> v(x) = log₂[S(x)/S(x+1)]  
> g(y) = ⌊y⌋ + 2 − 2^(1 − {y}), with {y} = y − ⌊y⌋.

Let X on any period have density proportional to S. Then

> Q − ak → a E g(v(X)).

The [growing-memory spin result](https://github.com/GoGoKo699/Landauer-Bath-Threshold/blob/9cbda1c4fa0acbec84066d0b97dea2d97596c742/science/growing_memory.md) supplies the rank comparison and the within-shell function g. Here the relevant shells combine different register labels with slightly split energies. Sorting the bands independently misses the improvement.

| L | Replacing g by the identity | Exact limiting expression, numerically |
|---|---:|---:|
| k | 0 | 0 |
| 2k | 0.50224643 | 0.53948439 |

The smooth value a E v(X) is a relative entropy, hence nonnegative. The difference g(y) − y is positive off the integers by strict concavity between successive integers. Equality to zero of the limiting heat excess therefore requires S(x+1) = S(x), which holds precisely when 1/p is an integer. Indeed S has a nonzero first Fourier coefficient by integrating the Gaussian against exp(−2πix/p) on the real line. Otherwise v is continuous and nonconstant and the discrete cost strictly exceeds the smooth value. This smooth comparison keeps the periodic envelope, unlike a heat-capacity estimate alone.

## Exact sorting and a channel bound

Write d = 2ᵏ. Order bath microstates by **actual** energy, breaking ties once. List all d memory labels consecutively for each. On the maximally mixed memory this orders joint eigenvalues from largest to smallest. Map the first bath dimension of this list into memory vacuum in bath energy order and complete to a permutation. For comparison only, assign the maximum bath energy to overflow ranks.

For any unitary and any energy threshold, the probability of reset and output energy below the threshold is at most the sum of the largest input eigenvalues up to the dimension of that subspace. Expand its projector in the rotated eigenbasis to obtain weights in [0,1] summing to its rank. Adding the reset error and integrating the resulting cumulative bound lower-bounds worst-input heat by the sorted comparison on the maximally mixed input minus O(N) N⁻³. The bath energy range is O(N).

The bath dimension is divisible by d because of the spin factor. Every nonoverflow bath microstate therefore resets the entire input space, even with a reference. The error is at most the Gibbs overflow probability. In the successful part of the list the sum of the output energy ranges over all consecutive d-tuples is at most the bath energy range. Each input microstate has probability at most (2/3)ᴺ from the spins. Thus changing the memory input affects the comparison by at most O(N) times the sum of (2/3)ᴺ and the overflow probability. Off-diagonal memory entries never affect mean energy for a permutation. It remains to locate typical ranks and bound overflow.

## Counting despite the energy splittings

Let h be the excited spin count and r = j + h the nominal shell. The Gibbs variables j and h are independent with weights proportional to f(j/N) and the binomial law P = Bin(N,1/3), respectively. Write Z = (3/2)ᴺ. The number of microstates with shell r is exactly

> Cᵣ = 2ʳ Z Σⱼ P(r − j),

now summing over the register labels. Call spins typical if |h − N/3| ≤ √N ln N. Their complement has superpolynomially small probability by Hoeffding. Work with input shells for which u = r − N/3 is in [2N^(2/3), N − 2N^(2/3)]. Outside this interior the input probability is O(N^(−13/3)) plus a superpolynomial tail. Indeed typical spins then require j in an endpoint strip of width at most 3N^(2/3), whose normalized register mass obeys that bound by summing the twelfth powers.

Put x = u/k modulo L/k, choosing a representative in [0,L/k). For every fixed B, uniformly for integers |s| ≤ Bk,

> Cᵣ₊ₛ = 2^(r+s) Z [3/(2√(πN))] [S(x + s/k) + o(1)].

To derive it, apply Stirling to P(h) in the typical window. The relative error in its Gaussian approximation is O((1 + ln³ N)/√N). The omitted probabilities sum to less than any inverse power of N. In the resulting Gaussian sum the grid spacing on the k scale is L/k and k/√N tends to one. The endpoint truncation recedes uniformly. Gaussian tails permit taking the limit first on any fixed number of neighboring labels, then on the full sum. S is bounded above and bounded away from zero.

For any fixed integer s and l equal to r+s or r+k+s, define the nominal level

> H(l) = al − ln f(u/N).

Every typical-spin state in shell l has actual energy within δ = N^(−1/8) of H(l) for large N. The derivative of ln f(j/N) with respect to j is O(N^(−2/3)) here and |j−u| = O(√N ln N). The same holds within O(log N) shells of l. More distant shells cannot cross this level once the constant in O(log N) is large, because the global log-envelope variation is O(log N).

Atypical spins also cannot spoil the **count** at either threshold H(l) ± δ. Their count below that energy is bounded by

> exp[H(l)+δ] Z Σⱼ f(j/N) Pr(spins atypical) = o(Cₗ).

This follows by multiplying their unnormalized Gibbs mass by the exponential cutoff. All prefactors relative to Cₗ are at most polynomial. The same negligible-count bound holds within any one indicated shell directly from the formula for Cₗ.

Finally Σ over i below l of Cᵢ equals (1 + o(1)) Cₗ. The ratios Cₗ₋ₕ/Cₗ approach 2^(−h) for fixed h ≥ 1. They are bounded by a constant times 2^(−h) through h = k by the uniform expansion and by O(√N) times 2^(−h) thereafter since the probability sum is at most one. Thus the true cumulative counts at H(l) − δ and H(l) + δ are respectively (1 + o(1)) Cₗ and (2 + o(1)) Cₗ. The order of states inside the narrow interval is immaterial.

## From counts to heat

Condition on an interior shell r with typical spins. Gibbs weights per microstate there differ by a factor 1 + o(1), and their ordered ranks, allowing all d labels, fill the interval from d Cᵣ to 2d Cᵣ up to o(d Cᵣ) endpoints and holes. Hence a random input rank divided by d Cᵣ has limiting law 1 + U, with U uniform on (0,1), uniformly in the shell. The phase x converges modulo the period to X by the spin central limit theorem, since j is a multiple of L. Thus U is independent of X in the limit.

The upper cumulative count at output level H(r+k+s) + δ divided by d Cᵣ is

> 2^(1+s) S(x+1)/S(x) + o(1).

The lower cutoff has half that leading value. Since S is bounded above and below, two fixed integers s of opposite signs bracket **every** typical interior input rank. In particular none overflows. The exceptional input probability is o(N⁻³), proving the channel requirement and making its O(N) energy contribution negligible. For the bracketed ranks the excess is uniformly bounded. Gaps between successive narrow output intervals account for o(d Cᵣ) ranks by the matching cumulative bounds, and the limiting rank has no atoms at their endpoints. Therefore the excess heat converges in mean to a times the expectation of

> ⌈v(X) + log₂((1+U)/2)⌉.

Conditionally on v(X) = y, this rounds up from ⌊y⌋ with probability 2 − 2^(1−{y}). This proves the formula. At spacing k one may also append the memory label directly to the register degeneracy at j+k, except at the final label, which has weight O((k/N)¹³).

For background, [Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), §§3.3 and 4.3, explains channel distance and majorization. [Lipka-Bartosik and Perarnau-Llobet](https://arxiv.org/abs/2411.00944) study interacting reservoirs, and [Richens, Alhambra and Masanes](https://arxiv.org/abs/1702.03357) give finite-bath corrections. The periodic rank law here uses this specified spectrum and a growing memory.

Run `python3 verification/check_periodic_shells.py` from the repository root for the [companion checks](../verification/check_periodic_shells.py).

[Overview](../README.md)
