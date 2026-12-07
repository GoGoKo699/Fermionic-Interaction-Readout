# Finite verification

From the repository root, run the checker with Python 3.10 or later. It uses the standard library and exact arithmetic for the reported gaps.

```sh
python3 verification/run_all.py
```

The checker sets $a=1/4$, $b=1/5$ and verifies the four diagonal thermal weights, the common quadratic expectations, the Wick defect and the Gibbs odds ratio. For three, four and six modes it enumerates the determinant-positive signed-permutation average and compares the full coefficient dictionary with the signed wedge formula. It checks one- and two-copy equality, the normalized squared three-copy gap and all bridge products in the shared Majorana algebra.

For the sequential receiver it projects the twirled difference onto the occupation basis and evaluates the likelihood difference over every three-copy outcome by a Walsh transform. It verifies that the score has zero mean and second moment $m(m-1)$ under the uniform reference distribution and reproduces the mean gap between the two hypotheses.

| Modes | Three-copy terms | Normalized squared gap | Bridge terms | Bridge score gap | Sequential terms | Sequential score gap |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 270 | 1/300000 | 6 | 1/1500 | 6 | 1/1500 |
| 4 | 1260 | 1/1400000 | 36 | 3/3500 | 12 | 1/3500 |
| 6 | 8910 | 1/9900000 | 225 | 1/1320 | 30 | 1/9900 |

The [twirl proof](../science/twirl.md) explains why the finite group gives the exact Haar-averaged difference. The [joint receiver](../science/joint-receiver.md) and [classical-memory receiver](../science/classical-memory.md) arguments establish the asymptotic bounds.

Add `--check-links` to verify local file destinations of relative inline Markdown links in the checkout.
