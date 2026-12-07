# Project understanding map

The 12 background milestones connect the state, frame, measurement, and statistical notions needed to pose the experiment. The 18 narrative milestones develop the copy threshold, the joint receiver, and the classical-memory comparison before joining them into one resource account. The [Watrous bridge](ANCHOR.md) links the quantum-information prerequisites to the fermionic derivations.

| Route | Milestones |
| --- | --- |
| States, fermionic observables, and frames | [M01](#m01-density-operators-and-reference-state)–[M07](#m07-hiding-a-shared-frame) |
| Measurement, statistics, and the promised experiment | [M08](#m08-measurement-effects-and-records)–[M12](#m12-the-experiment-and-its-resources) |
| The exact three-copy threshold and information scale | [M13](#m13-the-two-thermal-matrices)–[M19](#m19-a-lower-bound-for-joint-receivers) |
| Attaining the joint receiver bound | [M20](#m20-commuting-cross-copy-bridges)–[M23](#m23-from-bridge-parities-to-occupation-readout) |
| Attaining and proving the classical-memory cost | [M24](#m24-adaptive-effects-under-a-uniform-reference)–[M28](#m28-a-matching-occupation-receiver) |
| Scope and synthesis | [M29](#m29-where-the-frame-promise-matters)–[M30](#m30-the-complete-readout-account) |

## Phase I · Background and preliminaries

### M01 Density operators and reference state

**Central question.** What object fully describes a specimen, and what does the maximally mixed reference mean?

**Understanding target.** Interpret a positive trace-one matrix, distinguish the ordinary trace from the normalized trace, and recognize that a density-ratio bound controls expectations of positive operators.

**Dependencies and derivation.** Starting from a register of dimension $`d`$, verify $`\operatorname{Tr}(I/d)=1`$ and derive $`\operatorname{Tr}(\rho F)\ge\kappa\operatorname{Tr}(F)/d`$ for $`F\ge0`$ and $`\rho\ge\kappa I/d`$. This connects spectral bounds to outcome probabilities. [Watrous bridge](ANCHOR.md) · [Model](../science/model.md)

### M02 Independent specimens and shared latent variables

**Central question.** When does a batch distribution factor?

**Understanding target.** Recognize conditional independence of specimens with a fixed frame and the correlations created by forgetting that common frame. Identify the independent unit when the frame refreshes.

**Dependencies and derivation.** Use M01 to write the conditional tensor power and compare its average with the tensor power of the one-copy average. A two-point scalar example gives the discrepancy $`\mathbb E[X^2]-(\mathbb E[X])^2`$. [Model](../science/model.md) · [Twirl](../science/twirl.md)

### M03 Majorana operators and the CAR

**Central question.** Where do the signs in a fermionic product come from?

**Understanding target.** Use the canonical anticommutation relations (CAR) to order products and cancel repeated indices. Connect the signs to physical parity operators.

**Dependencies and derivation.** Starting from M01, use $`\gamma_i\gamma_j+\gamma_j\gamma_i=2\delta_{ij}I`$ to show that $`i\gamma_i\gamma_j`$ is Hermitian and squares to identity for distinct indices. [Model](../science/model.md)

### M04 Degree sectors and trace orthogonality

**Central question.** Why can squared coefficient lengths replace traces of squared operators?

**Understanding target.** Identify ordered Majorana monomials by their index sets and separate the quadratic and quartic sectors. Explain trace orthogonality under the normalized trace.

**Dependencies and derivation.** Use M01 and M03 to reduce a product of two monomials to its symmetric-difference support. Exhibit a Majorana conjugation that flips a nonidentity monomial and use trace invariance to prove its trace vanishes. [Model](../science/model.md) · [Twirl](../science/twirl.md)

### M05 Covariance and Wick factorization

**Central question.** What can covariance tell us about a four-point expectation?

**Understanding target.** Translate two-point expectations into the antisymmetric covariance matrix and recognize Wick factorization as a property of Gaussian states.

**Dependencies and derivation.** Use M03–M04 to expand the four-index Pfaffian in pairings. When only the $`12`$ and $`34`$ entries are active, show that the expected product of their bilinears is $`ab`$ in the Gaussian case. [Model](../science/model.md)

### M06 Gaussian rotations and mode access

**Central question.** What transformations does a parity-preserving Gaussian receiver have available?

**Understanding target.** Connect quadratic generators to real orientation-preserving rotations of Majoranas. Identify why some available rotations mix creation and annihilation operators.

**Dependencies and derivation.** Use M03 to compute the commutator of a quadratic generator with one Majorana and derive the two-dimensional plane rotation. Apply it to a pair of modes residing in different copies. [Model](../science/model.md) · [Joint receiver](../science/joint-receiver.md)

### M07 Hiding a shared frame

**Central question.** Why is a Haar average the state available to a receiver with no frame label?

**Understanding target.** Treat random conjugation as a quantum channel, and connect Haar invariance to the idempotence of averaging. Keep the shared action on all copies explicit.

**Dependencies and derivation.** Combine M02 and M06. Insert a common rotation inside the frame integral and change variables to show that the averaged batch is invariant. [Watrous bridge](ANCHOR.md) · [Twirl](../science/twirl.md)

### M08 Measurement effects and records

**Central question.** How does a measured state become a classical transcript?

**Understanding target.** Identify POVM effects as positive operators summing to identity. Distinguish the choices available to a jointly measured batch from choices available after each copy has been consumed.

**Dependencies and derivation.** Use M01–M02 to derive $`\operatorname{Tr}(\rho E_y)`$ for one outcome and a product of history-dependent effects for one fully specified sequential transcript. [Watrous bridge](ANCHOR.md) · [Classical-memory proof](../science/classical-memory.md)

### M09 Trace norm and binary decision

**Central question.** What is the strongest success probability any joint measurement can achieve?

**Understanding target.** Relate equal-prior binary success to the trace norm of the state difference. Explain why equality of averaged states defeats even a collective measurement.

**Dependencies and derivation.** Use M08 to express success via a single decision effect. Maximize its pairing with the state difference by selecting the positive spectral subspace and obtain the equal-prior Holevo–Helstrom formula. [Watrous bridge](ANCHOR.md) · [Joint receiver](../science/joint-receiver.md)

### M10 A score as a measured operator

**Central question.** What controls the noise of a scalar score built from a detailed record?

**Understanding target.** Associate a score with an operator when it is a function of commuting observables. Use orthogonality to compute its reference second moment.

**Dependencies and derivation.** Use M04 and M08 to expand the square of a sum of distinct normalized Hermitian monomials. Under the maximally mixed state, every cross term vanishes. Use M01 to transfer the second-moment estimate to the promised states. [Joint receiver](../science/joint-receiver.md)

### M11 Divergence of adaptive records

**Central question.** How do per-batch information limits add when a receiver adapts its choices?

**Understanding target.** Track the likelihood of a whole record through conditional distributions. Connect the classical KL chain rule and total variation to a lower bound on the number of independent batches.

**Dependencies and derivation.** Use M02, M08, and M09 to factor a transcript likelihood ratio into conditional ratios. Taking an expectation of its logarithm gives the sum of conditional KL divergences. [Watrous bridge](ANCHOR.md) · [Classical-memory proof](../science/classical-memory.md)

### M12 The experiment and its resources

**Central question.** What must a fair comparison of the two receivers keep fixed?

**Understanding target.** State the two promised hypotheses, shared hidden frame within a batch, independent refresh across batches, equal priors, and the two kinds of receiver access. Distinguish copies per frame, total specimens, and coherent storage between arrivals.

**Dependencies and derivation.** Combine M02, M05–M09, and M11. Show how a lower bound in three-copy batches translates into a specimen bound while preserving the frame lifetime promise. [Model](../science/model.md) · [Interpretation](../science/interpretation.md)

## Phase II · Narrative and innovation

### M13 The two thermal matrices

**Central question.** Why are both signed quartic constructions well-defined mixed states?

**Understanding target.** Simultaneously diagonalize the commuting active bilinears and connect their joint signs to the density-ratio promise. Recognize the spectator modes as maximally mixed.

**Dependencies and derivation.** Use M01, M03, and M12 to list the four active weights $`1+ax+by\pm abxy`$ for $`x,y\in\{-1,1\}`$. Bound each between $`\kappa`$ and $`2-\kappa`$. [Model](../science/model.md)

### M14 Quadratic thermal preparation and quartic coupling

**Central question.** How can the two states agree on covariance yet correspond to different Hamiltonian terms?

**Understanding target.** Relate the positive quartic coefficient to the product of independent thermal factors. Infer a quartic term in the other log density from its nontrivial odds ratio and identify the Wick violation.

**Dependencies and derivation.** Use M05 and M13 to factor the positive weights and compare the two products of opposite diagonal weights for the negative hypothesis. Recover the covariance equality and the $`2ab`$ difference of the four-point expectations. [Model](../science/model.md)

### M15 Signed permutations as a parity filter

**Central question.** How can a finite subgroup eliminate large parts of a Haar twirl calculation?

**Understanding target.** Identify the determinant-positive signed-permutation subgroup and its independent signs on the active support. Connect parity of index incidence to survival in the subgroup average.

**Dependencies and derivation.** Use M04, M06, and M07 to choose the signs on all four active labels freely and use a spectator label to fix the determinant. Average a monomial with one active label of odd incidence and obtain zero. [Twirl](../science/twirl.md)

### M16 One and two copies are blind

**Central question.** Why does matching covariance here imply much more than blindness of a covariance measurement?

**Understanding target.** Recognize that the difference of the twirled density matrices vanishes, and use this to rule out all measurements on these short batches.

**Dependencies and derivation.** Use M09 and M13–M15 to expand the difference of tensor powers for one and two copies. Every term with an odd number of quartic factors has an odd index incidence. Independent repetitions leave equality unchanged. [Twirl](../science/twirl.md) · [Verification](../verification/README.md)

### M17 The first surviving three-copy signal

**Central question.** Which terms can carry a frame-independent interaction signal once there are three copies?

**Understanding target.** Identify one quartic factor and two complementary quadratic factors as the surviving difference. Track the three placements of the quartic copy and the six ordered splits of every support.

**Dependencies and derivation.** Extend M15–M16 to three copies. Enumerate the surviving placements of $`A\otimes B\otimes C`$ and count $`18\binom{2m}{4}`$ distinct monomials in the resulting tensor. [Twirl](../science/twirl.md)

### M18 Exterior-product invariance and the signal norm

**Central question.** Why does the finite-subgroup result survive the full frame average?

**Understanding target.** Identify the surviving tensor as a signed pairing of two exterior two-forms with a four-form. Connect invariance of the exterior product to exact coefficient normalization.

**Dependencies and derivation.** Use M04, M06–M07, and M17 to read each sign from ordered concatenation and compute the normalized squared gap $`8(ab)^4/\binom{2m}{4}`$ by orthogonality. [Twirl](../science/twirl.md) · [Verification](../verification/README.md)

### M19 A lower bound for joint receivers

**Central question.** How many independent three-copy batches are necessary even with unrestricted joint measurement?

**Understanding target.** Relate the squared difference to a weighted quadratic divergence. Explain why multiplicativity of one plus this divergence controls cumulative trace-norm separation.

**Dependencies and derivation.** Use M01, M09, M13, and M18 to bound the inverse reference density and reproduce the weighted Cauchy–Schwarz trace-norm bound. Tensorizing over independent batches yields the order $`\binom{2m}{4}/(ab)^4`$ converse. [Joint receiver](../science/joint-receiver.md)

### M20 Commuting cross-copy bridges

**Central question.** How can one Gaussian setting measure many useful correlations at once?

**Understanding target.** Identify bridge parities as bilinears joining corresponding Majoranas of different copies. Connect the split of the index labels into two mode groups to disjoint supports.

**Dependencies and derivation.** Use M03, M06, and M17. Show that exchanging the order of disjoint bridge bilinears gives four Majorana swaps, so the bilinears commute and admit a joint record. [Joint receiver](../science/joint-receiver.md)

### M21 Correct fermionic signs in the bridge score

**Central question.** Why does the physical score add a subset of wedge-tensor terms with the desired signs?

**Understanding target.** Track products across copies in one common CAR algebra. See how a score computed from parity signs corresponds to an operator in the degree pattern $`(2,2,4)`$.

**Dependencies and derivation.** Use M03, M17–M18, and M20 to reorder four distinct bridges into their copy-ordered products. Expand each squared sum of signs minus the group size into twice the sum over unordered pairs. [Joint receiver](../science/joint-receiver.md) · [Verification](../verification/README.md)

### M22 Mean and variance of the joint score

**Central question.** How does a single score attain the information scale of the joint converse?

**Understanding target.** Connect the number of selected terms to both the signal gap and the reference variance. Use the known midpoint of the means to convert repeated scores into a decision.

**Dependencies and derivation.** Combine M10, M18–M19, and M21. Count the selected terms as the product of the two within-group pair counts, compute the gap from their common coefficient, and apply Chebyshev's inequality to the sample mean. [Joint receiver](../science/joint-receiver.md)

### M23 From bridge parities to occupation readout

**Central question.** Which laboratory operations implement the mathematical bridge measurement?

**Understanding target.** Relate the bridge signs to occupation parities after signed Gaussian Majorana exchanges. Identify how splitting by whole modes makes the gate pairs disjoint.

**Dependencies and derivation.** Use M06 and M20–M22 to trace the two bridges at one mode through the exchange. Repeat the count over modes to recover $`m`$ two-mode gates, $`2m`$ occupation reports and the linear-time score. [Joint receiver](../science/joint-receiver.md)

### M24 Adaptive effects under a uniform reference

**Central question.** How can arbitrary history-dependent POVMs be bounded without listing them?

**Understanding target.** Treat each normalized positive effect as a state and each outcome weight as its reference probability. Connect conditional reference averaging to bounds on projected coefficient vectors.

**Dependencies and derivation.** From M04, M08, and M11, verify $`\sum_y (\operatorname{Tr}E_y/d) (E_y/\operatorname{Tr}E_y)=I/d`$. Apply Cauchy–Schwarz to a test operator to bound the conditional matrix of second moments by identity. [Classical-memory proof](../science/classical-memory.md)

### M25 Quadratic and quartic coefficient bounds

**Central question.** Why are the coefficient arrays of one measured copy constrained despite the size of the raw Hilbert space?

**Understanding target.** Use skew normal form to control degree-two coefficient length and identify the degree-four estimate as a separate inherited theorem.

**Dependencies and derivation.** Use M04, M06, and M24 to diagonalize a normalized quadratic test operator into a sum of commuting bilinears. Bound its operator norm by $`\sqrt m`$ via Cauchy–Schwarz, then dualize to an effect coefficient bound. Locate the quartic bound in [related work](../references/README.md). [Classical-memory proof](../science/classical-memory.md)

### M26 All three positions of the quartic copy

**Central question.** Why does the quartic term's position matter to a sequential receiver bound?

**Understanding target.** Track which coefficient arrays are fixed at each conditional expectation. Distinguish the wedge estimate, contraction norm, and middle-slot anticommutator argument.

**Dependencies and derivation.** Use M17–M18 and M24–M25. For the leading quartic slot, count the six ordered quadratic splits in the contraction norm. For the middle slot, derive the subtracted scalar term in the anticommutator and then average the middle effect before applying the final second-moment bound. [Classical-memory proof](../science/classical-memory.md)

### M27 The adaptive classical converse

**Central question.** Why does an unlimited classical record fail to remove the additional sample cost?

**Understanding target.** Convert the uniform-reference second moment into a single-batch KL bound that holds for each history. See how the analytic bound stays valid across adaptive batches.

**Dependencies and derivation.** Combine M11, M13, M18, and M24–M26. Use the positive density lower bound to dominate the target likelihood denominator, apply the KL chain rule, and recover the order $`m^6/(ab)^4`$ batch lower bound. [Classical-memory proof](../science/classical-memory.md)

### M28 A matching occupation receiver

**Central question.** Which substantial part of the three-copy signal is accessible without cross-copy coherence?

**Understanding target.** Use one fixed common occupation matching in every copy and retain all outcomes. Connect the matching's signal terms to a score with a tractable second moment.

**Dependencies and derivation.** Use M10, M17, M22, and M27 to count the $`m(m-1)`$ ordered assignments of distinct occupation pairs with the third copy quartic. Substitute the score gap and reference second moment to recover the matching order $`m^6/(ab)^4`$ upper bound. [Classical-memory proof](../science/classical-memory.md)

### M29 Where the frame promise matters

**Central question.** Which changes to the experiment could change the copy threshold or separate the two sample costs differently?

**Understanding target.** Identify common-frame lifetime, fresh frame randomness, full Gaussian mixing, and the ability to couple copies as distinct assumptions. Relate the finite checks to the exact proof and its imported ingredients.

**Dependencies and derivation.** Use M02, M05–M07, M16, and M23–M28. Explain which common-frame expectation generates the wedge signal and which part of the derivation would change for frames that drift within a batch. [Interpretation](../science/interpretation.md) · [Related work](../references/README.md) · [Verification](../verification/README.md)

### M30 The complete readout account

**Central question.** What is the scientific and operational consequence of the exact threshold and the two tight sample laws?

**Understanding target.** Explain how a quartic thermal interaction becomes detectable through the shared three-copy frame, and how fast joint Gaussian readout can distinguish the promised states compared with a sequential receiver that keeps outcomes only.

**Dependencies and derivation.** Join M12, M14, M16, M18–M19, M23, and M27–M29. Derive the factor of order $`m^2`$ in samples between the two receiver models by comparing their tight batch laws with the same $`a,b`$, then identify the detector operation that achieves it. [Model](../science/model.md) · [Interpretation](../science/interpretation.md)
