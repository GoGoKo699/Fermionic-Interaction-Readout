# Source and readout model

The source emits independently prepared specimens of a full-rank fermionic thermal state. Within one batch, all specimens share the same unknown Gaussian mode rotation. The frame is drawn afresh between batches. The task is to identify the sign of one quartic correlation in the source, which decides whether the source is Gaussian or interacting.

## Thermal pair

Take $`m\ge 3`$ fermionic modes with $`2m`$ Majorana operators $`\gamma_i`$, satisfying $`\{\gamma_i,\gamma_j\}=2\delta_{ij}I`$. The Fock-space dimension is $`d=2^m`$. Define

```math
A=i\gamma_1\gamma_2,\qquad B=i\gamma_3\gamma_4,\qquad C=AB,
\qquad \rho_\pm=\frac{I+aA+bB\pm abC}{d}.
```

The coefficients $`a,b`$ are known and positive, with $`a+b+ab\leq 1-\kappa`$ for fixed $`0\lt\kappa\lt 1`$. The two hypotheses have equal prior probability. The resource statements are uniform in this parameter range with constants that may depend on $`\kappa`$. Both source states commute with fermion parity and satisfy

```math
\kappa\,I/d\;\le\;\rho_\pm\;\le\;(2-\kappa)I/d.
```

The operators $`A,B`$ commute and square to the identity. The plus state factors as $`(I+aA)(I+bB)/d`$ and is the Gibbs state of a quadratic Hamiltonian. Its two active modes have known population biases and the remaining modes are maximally mixed. Both states have quadratic expectations $`\langle A\rangle=a`$ and $`\langle B\rangle=b`$, with all other quadratic expectations zero in this frame. Wick's theorem then predicts $`\langle C\rangle=ab`$, while the minus state has $`\langle C\rangle=-ab`$.

The minus state is itself a Gibbs state of a Hamiltonian with a nonzero quartic coefficient. To see this, its unnormalized eigenvalue on the joint eigenspace $`A=s, B=t`$ is $`w_{st}=1+as+bt-abst`$. The coefficient of $`AB`$ in $`\log\rho_-`$ is one quarter of the logarithm of $`w_{++}w_{--}/(w_{+-}w_{-+})`$. The numerator minus the denominator of that ratio is $`-8ab`$.

The separation from the full Gaussian family is uniform in the number of spectator modes. If $`\tau`$ is Gaussian and $`t=\|\rho_- -\tau\|_1/2`$, each normalized Majorana monomial expectation can change by at most $`2t`$. Bounding the three products in the four-point Wick identity gives

```math
2ab\le 2(1+a+b)t+12t^2.
```

In particular $`t\ge ab/8`$. Taking $`\tau=\rho_+`$ gives the upper bound $`ab`$. These bounds also hold after any common Gaussian mode rotation.

## Access and cost

For each batch, draw an independent Haar rotation $`R\in SO(2m)`$. Its Gaussian unitary representative $`U_R`$ implements the rotation of the Majorana coordinates. The global phase and the sign of its spin lift have no effect on density operators. A batch of $`k`$ copies under hypothesis $`\pm`$ has state

```math
\sigma_{\pm,k}
=\int_{SO(2m)}(U_R\rho_\pm U_R^\dagger)^{\otimes k}\,dR.
```

There is no record or side channel for $`R`$. The hypothesis is fixed across the run. The cost is the number of launched batches, with all measurement outcomes scored. Each three-copy batch uses three launched copies. The target is a constant error probability at most $`1/3`$.

The unrestricted model allows joint measurements of the complete received states, including across batches. The sequential comparison allows an arbitrary single-copy POVM chosen from the full classical history. Between copies the receiver keeps only classical records. Fresh within-copy work space is allowed. The joint receiver uses general parity-preserving Gaussian gates with pairing allowed, followed by occupation measurements.

A calibrated frame would allow measuring $`C`$ on each copy. A single fixed but uncalibrated frame would allow the receiver to accumulate covariance and fourth-moment estimates across batches. The exact copy threshold here concerns the independent batch rotations specified above. Under a particle-number-preserving subgroup the number statistics can themselves carry information about the interaction.
