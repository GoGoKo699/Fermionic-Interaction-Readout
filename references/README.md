# Related work

## What changes with a drifting frame?

Sierant, Turkeshi and Tarabunga describe the matchgate commutant and its representation by bridge operators, including higher-replica invariants. Braccia and coauthors provide a complementary description of fermionic Gaussian-unitary commutants. These works give the invariant setting for the frame average. The [exact twirl calculation](../science/twirl.md) selects an explicit mixed thermal pair whose first two averaged states coincide and identifies and normalizes its first informative invariant. This lets the [joint](../science/joint-receiver.md) and [classical-memory](../science/classical-memory.md) analyses give matching sample bounds in their respective receiver models. [Theory of the Matchgate Commutant](https://arxiv.org/abs/2603.12392) · [The commutant of fermionic Gaussian unitaries](https://arxiv.org/abs/2603.19210)

Haug, Turkeshi and Sierant give a mixed-state witness combining a function of covariance with purity. The two thermal hypotheses here match both quantities. The common-frame twirl strengthens that example to an obstruction for arbitrary measurements on at most two copies. Pure-state Gaussianity tests use a different promise, and the Bell-sampling mixed-state extension of Tarabunga uses a vectorized density operator as its input. This experiment gives the receiver ordinary full-rank mixed specimens. [Practical Tests and Witnesses of Fermionic non-Gaussianity](https://arxiv.org/abs/2605.26218) · [Constant-copy Gaussianity tests](https://arxiv.org/abs/2610.06794) · [Bell sampling](https://doi.org/10.1103/1bkz-7wf2)

Coffman, Smith and Gao characterize the fermionic Gaussian state with the same covariance, and relate Wick violations to non-Gaussianity. Here matching covariance identifies the free comparator, while the operational question is how many copies must see one unobserved frame before the sign of the Wick defect can be recovered. [Fermionic convolution and Wick violation](https://arxiv.org/abs/2501.06179)

## Ingredients used in the proofs

- Wan, Huggins, Lee and Babbush develop fermionic shadow measurements using random matchgates. The joint protocol here needs a single fixed setting on three co-located copies. Its score uses selected characters of the three-copy invariant and requires no estimate of the hidden frame. [Matchgate shadows](https://arxiv.org/abs/2207.13723)
- Hastings and O'Donnell's Corollary 4.15 supplies the quartic squared-moment bound for the classical-memory lower bound. The conditional POVM argument uses that estimate in one copy position and separate second-moment bounds for the other two. [Optimizing Strongly Interacting Fermionic Hamiltonians](https://arxiv.org/abs/2110.10701)

The [BibTeX bibliography](references.bib) records these sources. [The Watrous bridge](../learning/ANCHOR.md) gives the educational reading route.
