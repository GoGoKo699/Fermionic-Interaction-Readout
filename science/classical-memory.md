# Optimal readout with classical memory

For each three-copy batch in the [model](model.md), the receiver consumes the copies one at a time. For each copy it can choose an arbitrary POVM using the complete classical transcript, including earlier outcomes in the same batch. It retains only classical data from that copy. A batch is completed before the next begins. This receiver can use arbitrary classical computation and randomness.

**Theorem.** For $`m\geq 3`$ and any fixed target error strictly between zero and one half, the optimal number of three-copy batches for these receivers is $`\Theta_\kappa(m^6/(ab)^4)`$. Constants can also depend on the target error. The lower bound covers classical adaptation both within and between batches. The upper bound uses a fixed occupation measurement on each copy and charges every specimen.

## Reference measure and operator moments

Let $`d=2^m`$, $`N=\binom{2m}{4}`$, and $`\omega=I/d`$. Let $`P_I=i^{|I|/2}\prod_{i\in I}\gamma_i`$ for even $`I`$ with the indices in increasing order. Write $`T=T_1+T_2+T_3`$ for the wedge statistic in the [twirl calculation](twirl.md), where copy $`r`$ carries its quartic factor in $`T_r`$. Set $`\lambda=2(ab)^2/(3N)`$, so the three-copy density difference is $`d^{-3}\lambda T`$.

Run the same receiver on the maximally mixed reference $`\omega^{\otimes 3}`$ and call its outcome law $`q`$. At any step and conditional on its history, an effect $`E`$ of positive trace has reference weight $`\mathrm{Tr}(E)/d`$ and normalized effect $`\sigma=E/\mathrm{Tr}(E)`$. The conditional average of $`\sigma`$ under the reference weights is $`\omega`$. The expectation of a Hermitian operator $`H`$ then satisfies
```math
\mathbb E_q\!\left[\mathrm{Tr}(\sigma H)^2\mid\mathrm{history}\right]
\leq \mathrm{Tr}(\omega H^2).
```
The inequality is the variance bound in each normalized effect, averaged using POVM completeness. For a real coefficient vector in an orthonormal Majorana sector, it bounds the conditional second moment of the corresponding linear form by the squared Euclidean length of the vector. The formulas also hold for a POVM with a general outcome space by using its trace measure as reference and integrating.

For an individual normalized effect, write its quadratic and quartic expectation arrays as $`x^{(2)}`$ and $`x^{(4)}`$. Their squared lengths satisfy
```math
\lVert x^{(2)}\rVert^2 \leq m,
\qquad
\lVert x^{(4)}\rVert^2 \leq C m^2
```
for an absolute constant $`C`$. The quadratic bound follows since the antisymmetric covariance matrix has singular values at most one. Equivalently, for $`H_z=\sum_{|I|=2}z_I P_I`$, put its real coefficient matrix in skew normal form. In the resulting basis, the operator is a weighted sum of $`m`$ commuting canonical parities. The weights have squared sum $`\lVert z\rVert^2`$, so $`\lVert H_z\rVert\leq \sqrt m\lVert z\rVert`$ in operator norm. For the quartic bound, Hastings and O'Donnell's Corollary 4.15 gives $`\lVert x^{(4)}\rVert^2\leq\binom{m}{2}`$ for $`2m\geq12`$ by duality. For $`3\leq m\leq5`$ use $`\lVert x^{(4)}\rVert^2\leq N`$ and absorb the finite ratios $`N/m^2`$ into $`C`$. [Hastings and O'Donnell, *Optimizing Strongly Interacting Fermionic Hamiltonians*](https://arxiv.org/abs/2110.10701)

## Adaptive lower bound

For a fixed transcript within a batch, let $`\sigma_1,\sigma_2,\sigma_3`$ be the normalized effects at its three steps. The joint effect for that transcript is their tensor product times its trace. The adaptive choices specify a distinct product effect for each transcript. If $`p_+`$ and $`p_-`$ are the resulting laws under the two hypotheses, set
```math
f_r=\mathrm{Tr}\bigl((\sigma_1\otimes\sigma_2\otimes\sigma_3)T_r\bigr),
\qquad
\frac{dp_+}{dq}-\frac{dp_-}{dq}=\lambda(f_1+f_2+f_3).
```
The density bounds in the model imply $`p_-\geq\kappa^3 q`$ from positivity of the transcript effects. We bound the reference second moments of the three terms separately.

### Quartic factor on the third copy

Condition on the first two effects. Let $`x,y`$ be their quadratic expectation arrays. The coefficient at a four-element set $`K`$ contracted into the third array is a signed sum of the six products $`x_I y_{K\setminus I}`$, one for each two-element subset of $`K`$. Cauchy–Schwarz followed by summing over $`K`$ gives squared length at most $`6\lVert x\rVert^2\lVert y\rVert^2\leq6m^2`$. The conditional second-moment bound for the third POVM therefore gives $`\mathbb E_q[f_3^2]\leq6m^2`$.

### Quartic factor on the first copy

Condition on its quartic array $`x^{(4)}`$. Define the real matrix $`M`$ between quadratic sectors with $`M_{IJ}=0`$ for overlapping pairs and $`M_{IJ}=\mathrm{sgn}(I,J)x^{(4)}_{I\cup J}`$ for disjoint pairs. Here $`\mathrm{sgn}(I,J)`$ is the sign of sorting the concatenated pairs. Each four-element set occurs in six matrix entries. For any second-copy quadratic array $`y`$, the third-copy second moment is at most $`\lVert M^{\mathsf T}y\rVert^2`$. Apply the conditional second-moment bound for the second-copy POVM to each column of $`M`$ and sum. The result is at most $`\lVert M\rVert_{\mathrm{HS}}^2=6\lVert x^{(4)}\rVert^2\leq6Cm^2`$.

### Quartic factor on the second copy

Condition on the first-copy quadratic array $`x`$. Let $`\sigma`$ be the normalized second-copy effect. The vector contracted into the third-copy quadratic array has entries
```math
v_J=\mathrm{Tr}\!\left(\sigma
\left[\frac{H_xP_J+P_JH_x}{2}-x_J I\right]\right).
```
Disjoint quadratic monomials commute and multiply to the signed quartic monomial. Pairs sharing one index anticommute. Identical pairs square to the identity, giving exactly the subtracted term. For any real unit vector $`z`$, the real part of $`\mathrm{Tr}(\sigma H_xH_z)`$ has absolute value at most
```math
\sqrt{\mathrm{Tr}(\sigma H_x^2)}\sqrt{\mathrm{Tr}(\sigma H_z^2)}
\leq \sqrt{m\,\mathrm{Tr}(\sigma H_x^2)}.
```
Consequently $`\lVert v\rVert^2\leq2m\,\mathrm{Tr}(\sigma H_x^2)+2\lVert x\rVert^2`$. The second-copy conditional average of the trace term is $`\mathrm{Tr}(\omega H_x^2)=\lVert x\rVert^2`$ by orthonormality. The third conditional second-moment bound then gives
```math
\mathbb E_q[f_2^2]\leq 2m^2+2m.
```

### Composition across batches

By the three estimates and $`(f_1+f_2+f_3)^2\leq3(f_1^2+f_2^2+f_3^2)`$, the classical chi-square divergence is bounded by
```math
\chi^2(p_+\Vert p_-)
\leq \frac{\lambda^2}{\kappa^3}
\mathbb E_q[(f_1+f_2+f_3)^2]
=O_\kappa\!\left(\frac{(ab)^4m^2}{N^2}\right).
```
This bound holds conditional on the preceding batches and any shared receiver randomness. Fresh frame draws make each new batch's three-copy state independent of that history within either hypothesis. Relative entropy is at most chi-square divergence. Its chain rule bounds total relative entropy for a budget of $`B`$ batches by $`B`$ times the displayed bound. Pinsker's inequality and the equal priors now give the lower bound $`\Omega_\kappa(N^2/(m^2(ab)^4))=\Omega_\kappa(m^6/(ab)^4)`$. An adaptive decision to finish early within a fixed budget can be padded by measurements whose results are ignored.

## Fixed occupation measurement

Measure all $`m`$ canonical parities $`P_{I_j}`$ with $`I_j=\{2j-1,2j\}`$ and denote their observed signs on copy $`r`$ by $`s_j^{(r)}`$. Score each batch by
```math
Z_{\mathrm{cl}}
=\sum_{i\ne j} s_i^{(1)}s_j^{(2)}s_i^{(3)}s_j^{(3)}.
```
The $`M=m(m-1)`$ summands are distinct $`T_3`$ terms. Their signs in the wedge are positive because the allocated pairs are contiguous and exchanging two pairs gives an even permutation. They are orthogonal under the maximally mixed reference, so the reference second moment of the score is $`M`$. Under either hypothesis the second moment is at most $`(2-\kappa)^3M`$, and the gap between the two means is $`\lambda M`$. A sample mean compared with the midpoint of the two known means therefore achieves fixed error with $`O_\kappa(M/(\lambda M)^2)=O_\kappa(m^6/(ab)^4)`$ batches by Chebyshev's inequality.

The score can be calculated in $`O(m)`$ classical arithmetic by multiplying the sums of $`s_i^{(1)}s_i^{(3)}`$ and $`s_j^{(2)}s_j^{(3)}`$ and subtracting the same-site contributions. Each batch uses three standard occupation measurements on $`m`$ modes and no cross-copy gates.

[Joint receiver](joint-receiver.md) · [Interpretation](interpretation.md) · [References](../references/README.md)
