# What the frame lifetime changes

The experiment in the [model](model.md) describes a source with unknown Gaussian mode alignment. The alignment is shared among specimens from the same preparation batch and independently randomized between batches. The two hypotheses have the same single-specimen covariance in each shared alignment. The difference is a specific four-point correlation, with its sign reversed relative to the Gaussian prediction. In a calibrated frame, measuring that correlator directly gives a single-copy signal. Without the frame, the [twirl](twirl.md) preserves the first difference as a contraction of two quadratic factors and one quartic factor across three copies.

| Access per frame | Optimal fixed-error batches | Receiver attaining the rate |
| --- | ---: | --- |
| At most two copies | No finite number suffices | The two averaged states are equal |
| Three copies, joint readout | $`\Theta_\kappa(m^4/(ab)^4)`$ | Fixed commuting cross-copy parity measurement |
| Three copies, consumed individually with classical memory | $`\Theta_\kappa(m^6/(ab)^4)`$ | Fixed occupation measurement on each copy |

The first row holds even if the receiver stores all the specimens from different batches and makes a collective measurement on them. The second row also permits such a receiver in its lower bound. The third row permits arbitrary single-specimen POVMs and classical adaptation. The resulting $`m^2`$ batch saving comes from coherent access to the three aligned copies. Since each successful protocol uses exactly three specimens per batch and no postselection, the same scaling holds in prepared specimens. [Joint receiver](joint-receiver.md) · [Classical-memory receiver](classical-memory.md)

## Why the pair matters

Let $`\rho_-`$ be the interacting input, and let $`\sigma`$ be an arbitrary fermionic Gaussian state on the same modes. Write $`\delta=\frac12\lVert\rho_- -\sigma\rVert_1`$. Each Majorana correlator of norm one differs by at most $`2\delta`$ between the states. A four-point Wick expression is a signed sum of three products of two-point correlators, with each factor in $`[-1,1]`$. Therefore changing its six correlators changes that expression by at most $`12\delta`$. Gaussianity makes the quartic correlator of $`\sigma`$ equal to its Wick expression. The interacting input has Wick residual of magnitude $`2ab`$, so $`2ab\leq14\delta`$. In particular its distance from the Gaussian set is at least $`ab/7`$ even with the maximally mixed spectator modes present.

Both hypotheses also have equal purity $`(1+a^2+b^2+a^2b^2)/d`$. Haug, Turkeshi and Sierant's mixed-state witness compares covariance-based antiflatness with purity and hence gives the same value on the two inputs. The identical averaged two-copy densities establish more in this access model. The receiver cannot repair that ambiguity by changing its two-copy measurement or collecting independent batches. [Haug, Turkeshi and Sierant, *Practical Tests and Witnesses of Fermionic non-Gaussianity*, Theorem 4](https://arxiv.org/abs/2605.26218)

Pure-state Gaussianity tests based on two aligned copies exploit a separate promise. Both hypotheses here are full-rank mixed states, and the receiver has access to raw copies. A purification or vectorized representation would change the access model. Group commutants and Bell-style Majorana measurements supply tools for the analysis and readout. The contribution is the exact two-copy obstruction for the thermal pair, the optimal three-copy rate with a fixed readout, and the matched rate for a receiver limited to classical memory across copies. [Briët et al., *Testing bosonic and fermionic Gaussian states with a constant number of copies*](https://arxiv.org/abs/2610.06794) · [Tarabunga, *Fermionic Non-Gaussianity via Bell Sampling*](https://arxiv.org/abs/2606.05066) · [Theory of the Matchgate Commutant](https://arxiv.org/abs/2603.12392)

## Physical assumptions

- The hidden basis is a full parity-preserving Gaussian rotation, allowing Bogoliubov mixing. If the frames are restricted to number-preserving rotations, measuring total occupation is already informative on one copy. In the source basis let $`A_j=2n_j-1`$ with $`A_1=A`$ and $`A_2=B`$. Then $`N_{\mathrm{tot}}=(m+\sum_j A_j)/2`$. The means of $`N_{\mathrm{tot}}`$ agree, but the difference of its second moments is $`ab`$ from the coefficient $`A_1A_2/2`$. Total occupation survives every number-preserving frame.
- The joint receiver needs mode access across the three copies and parity-preserving Gaussian control on the specified pairs. The stated gate count assumes these pair interactions are available. Hardware routing, gate noise, and number-conservation restrictions would change the implementation analysis.
- The algebra and statistical bounds assume exact alignment inside each batch, independent Haar draws between batches, known positive $`a,b`$, and the density margin $`a+b+ab\leq1-\kappa`$. Tests for partially aligned batches, unknown parameters, and intermediate coherent memory require additional bounds. The experiment makes a binary decision for this explicit thermal pair.

[Model](model.md) · [References](../references/README.md)
