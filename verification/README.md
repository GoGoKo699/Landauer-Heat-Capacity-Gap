# Reproducing the finite checks

Python 3.10 or later, standard library. Run from the project root.

```sh
python3 verification/check.py
```

The first checks recover thermal weights and spin dimensions. Each printed row gives the cube root of N and the excess divided by that root from a continuous log-factorial interpolation of one central shell. This independent curvature check omits rounding and foreign bands.

Expected output, allowing rounding in the last digits where applicable

```text
100 2.396
500 2.277
2000 2.257
```

[Read the argument](../science/isolated-bands.md) · [Overview](../README.md)
