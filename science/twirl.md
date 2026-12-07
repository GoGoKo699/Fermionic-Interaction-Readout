# Exact copy threshold under fresh Gaussian frames

The [source model](model.md) gives two mixed thermal states with the same covariance. Their averages over a common random frame agree for batches of one or two copies. At three copies the difference is an explicit quartic–quadratic correlation across the registers.

## A finite sign and permutation average

For an ordered pair $`I=\{i,j\}`$ with $`i<j`$, write $`P_I=i\gamma_i\gamma_j`$. For $`S=\{i<j<k<l\}`$, write $`P_S=-\gamma_i\gamma_j\gamma_k\gamma_l`$. If $`I,J`$ are disjoint pairs then $`P_I P_J=s(I,J)P_{I\cup J}`$, where the sign $`s(I,J)`$ is the parity of the permutation that sorts their concatenation.

First use the determinant-positive signed permutations of the $`2m`$ labels. On the four active labels the signs are independently uniform. A spectator label can absorb the determinant constraint. A monomial term in the tensor expansion therefore survives exactly when each active label appears an even number of times across its factors. The one-copy difference has one quartic factor. The two-copy difference has one quartic factor and at most one quadratic factor. Neither can survive. At three copies, the only sign-sensitive terms that survive have one quartic factor and one occurrence of each quadratic factor on the other two copies. In particular, a term with three quartic factors has odd multiplicity on each active label and averages to zero.

Let $`N=\binom{2m}{4}`$ and let $`T_r`$ put the quartic factor on copy $`r`$. With $`s,t`$ the other two ranks in increasing order, define

```math
T_r=\sum_{\substack{|I|=|J|=2\,;\ I\cap J=\varnothing}}
P_I^{(s)}P_J^{(t)}(P_I P_J)^{(r)},
\qquad T=T_1+T_2+T_3 .
```

The sum is over ordered pairs of subsets. Each four-set is uniformly selected and has six ordered two-pair partitions. The two constituent quadratic factors can appear in either order. The sign-symmetric part cancels in the difference. The coefficient of each oriented term is thus $`2(ab)^2/(3N)`$ before dividing by $`d^3`$. This gives

```math
\sigma_{+,1}=\sigma_{-,1},\qquad
\sigma_{+,2}=\sigma_{-,2},\qquad
\sigma_{+,3}-\sigma_{-,3}=\frac{2(ab)^2}{3N d^3}T .
```

## Extension to continuous Gaussian rotations

For two ranks $`p,q`$, the quadratic contraction

```math
D_{pq}=\sum_{|I|=2}P_I^{(p)}P_I^{(q)}
```

is invariant under simultaneous rotations. The Majorana bilinears span the exterior square of the real mode representation, and these rotations act orthogonally on that basis. The three-copy polynomial has the expression

```math
T_r=\frac{D_{sr}D_{tr}+D_{tr}D_{sr}}{2}-D_{st}.
```

Indeed, equal pairs in the symmetrized product contribute $`D_{st}`$. Pairs that intersect in one index anticommute on rank $`r`$ and cancel. Disjoint pairs contribute the desired quartic on that rank. Hence the signed-permutation average of the difference is already invariant under $`SO(2m)`$. Haar averaging after the subgroup average gives exactly the Haar average, proving the displayed identities for the continuous source.

Any number of independently rotated batches of at most two copies has the same received state under the two hypotheses. This holds even for a joint measurement with access to every batch or a protocol that uses previous outcomes to decide whether to take the second copy.

## Lower bound at three copies

The tensor Majorana monomials in $`T`$ are orthogonal in normalized Hilbert–Schmidt inner product. There are $`18N`$ terms, one for each quartic rank and ordered partition of each four-set. Writing $`\Delta=\sigma_{+,3}-\sigma_{-,3}`$, this implies

```math
\frac{\operatorname{Tr}(T^2)}{d^3}=18N,
\qquad d^3\operatorname{Tr}(\Delta^2)=\frac{8(ab)^4}{N}.
```

For density operators $`\xi,\zeta`$ with $`\zeta`$ invertible, use the quantum chi-square quantity

```math
\chi^2(\xi\|\zeta)
=\operatorname{Tr}[(\xi-\zeta)\zeta^{-1}(\xi-\zeta)].
```

Since $`\sigma_{-,3}\ge \kappa^3 I/d^3`$, the single-batch value is at most $`8(ab)^4/[\kappa^3 N]`$. The identity $`1+\chi^2(\xi\|\zeta)=\operatorname{Tr}(\xi\zeta^{-1}\xi)`$ gives exact multiplicativity on tensor products. Cauchy–Schwarz gives $`\|\xi-\zeta\|_1\le\sqrt{\chi^2(\xi\|\zeta)}`$. The equal-prior error for distinguishing the full transcript state is therefore bounded away from $`1/3`$ if the number of batches is a sufficiently small constant times $`N/(ab)^4`$. This proves a lower bound even with joint measurements across batches. The [fixed Gaussian receiver](joint-receiver.md) attains its order.

General replica-invariant machinery for Gaussian unitaries is developed in *Theory of the Matchgate Commutant* and *The Commutant of Fermionic Gaussian Unitaries*. The calculation here picks out the specific surviving invariant and its norm for the two thermal hypotheses. [Matchgate commutant](https://arxiv.org/abs/2603.12392) · [Gaussian-unitary commutant](https://arxiv.org/abs/2603.19210)
