# A fixed Gaussian receiver for three copies

The [three-copy difference](twirl.md) is visible using disjoint Majorana pair measurements across the three received registers. A single static measurement per batch and classical scoring attain the unrestricted batch-count lower bound.

## Circuit

Split the Majorana labels into two contiguous sets $`L,R`$ by allocating $`\lfloor m/2\rfloor`$ whole physical modes to $`L`$ and the remaining modes to $`R`$. Use physical Majoranas $`c_i^{(r)}`$ on the concatenated three registers, anticommuting across all modes. For each label measure the indicated bilinear

```math
B_i=
\begin{cases}
 i c_i^{(1)}c_i^{(3)} & i\in L,\\
 i c_i^{(2)}c_i^{(3)} & i\in R.
\end{cases}
```

Every bilinear uses a disjoint pair of Majoranas, so the readouts commute. The unused Majoranas can be paired within each physical site. A signed Majorana permutation maps the resulting perfect matching to the occupation basis. Its determinant can be chosen positive, and known signs are attached to the readouts. On hardware with the three copies of each mode co-located, one signed Majorana exchange per physical mode interchanges one coordinate of copy 3 with one coordinate of copy 1 on $`L`$ or copy 2 on $`R`$. A quadratic quarter turn implements this exchange. All exchanges use disjoint coordinates. The measurement takes $`O(m)`$ local Gaussian operations and $`O(m)`$ occupation outcomes in this layout.

The cross-copy anticommutation signs cancel when two bridges of each kind are multiplied. For $`i\lt j`$ in $`L`$ and $`k\lt l`$ in $`R`$,

```math
B_i B_j B_k B_l
=P_{\{i,j\}}^{(1)} P_{\{k,l\}}^{(2)}
 (P_{\{i,j\}} P_{\{k,l\}})^{(3)}.
```

For example, $`B_iB_j=-P_{\{i,j\}}^{(1)}P_{\{i,j\}}^{(3)}`$ on $`L`$, and $`B_kB_l=-P_{\{k,l\}}^{(2)}P_{\{k,l\}}^{(3)}`$ on $`R`$. Even Majorana monomials within a register agree with the tensor-copy convention used to compute the twirl.

## Score and batch count

For bridge outcomes $`b_i\in\{-1,1\}`$, compute the score

```math
X
=\frac{(\sum_{i\in L} b_i)^2-|L|}{2}
 \frac{(\sum_{k\in R} b_k)^2-|R|}{2}.
```

This uses $`O(m)`$ classical operations. Let $`M=\binom{|L|}{2}\binom{|R|}{2}`$. Expanding the product gives one summand for every pair of indices from each set. Each summand corresponds to one of the terms of $`T_3`$. The common part of the two twirled states has no component with grades $`(2,2,4)`$ on the respective copies. A rotation preserves each grade, and every source term of that grade pattern changes sign with the quartic coefficient. The coefficient of each score monomial in the difference is given by [the twirl](twirl.md). The score means are therefore

```math
\mathbb{E}_{\pm}X=\pm\frac{(ab)^2 M}{3N}.
```

The operator measured by the score has normalized second moment $`M`$, because its $`M`$ traceless tensor monomials are distinct and orthogonal. The bound $`\sigma_{\pm,3}\le(2-\kappa)^3 I/d^3`$ then gives

```math
\mathrm{Var}_{\pm}(X)\le (2-\kappa)^3 M .
```

Decide by the sign of the batch-average score. Chebyshev's inequality yields error at most $`1/3`$ after $`O(N^2/[M(ab)^4])`$ batches. Since $`M=\Theta(N)`$, this is $`O(m^4/(ab)^4)`$. Every batch enters the average, using all its measurement outcomes. A median of independent block averages gives confidence $`1-\delta`$ with an additional $`O(\log(1/\delta))`$ factor.

As a small exact example, take $`m=3`$, $`a=b=1/3`$, $`|L|=2`$ and $`|R|=4`$. Then $`N=15`$, $`M=6`$, and the score means are $`\pm 2/1215`$.
