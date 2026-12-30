# When does a large heat capacity help erase a memory?

Two reservoirs have the same limiting distribution of energy per spin and the same leading heat capacity. One resets a growing memory with vanishing excess heat. In the other, even the best unrestricted unitary dissipates a diverging excess.

At unit inverse temperature, reset ⌊N²ᐟ³⌋ fair bits with error at most N⁻³. Both reservoirs combine N independent thermal spins with an engineered register. The difference lies in the spacing between populated bands.

| Register | Excess above the Landauer cost |
| --- | --- |
| Every integer band | Order N⁻²ᐟ³ |
| Bands separated by about N⁴ᐟ⁵ | Asymptotic to 2.25 N¹ᐟ³ |

The dense register absorbs the bit string directly into its degeneracy. In the sparse register, the spin distribution has to move within each band. The work source can drive the unitary freely. No gate or locality constraint enters.

## Read and reproduce

- [Model and theorem](science/results.md) · [Why the sparse register cannot absorb the string cheaply](science/isolated-bands.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
