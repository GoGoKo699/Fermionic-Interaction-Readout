# From Watrous to fermionic interaction readout

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. Section numbers refer to the January 2018 author manuscript, available for personal reading from the author's site. [Author's chapter downloads](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

Read the indicated sections alongside the [30 milestones](MILESTONES.md).

| Project concept | Watrous sections | How it enters the project |
| --- | --- | --- |
| Operators, tensor products, and norms | [§§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Use the Hilbert–Schmidt inner product to count independent Majorana monomials. Use the trace norm to bound discrimination. |
| Physical states and joint registers | [§§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Regard one specimen as a density operator on a $`2^m`$-dimensional Fock space and represent a batch of aligned specimens on a joint register. |
| Channels and observed outcomes | [§§2.2.1–2.2.2 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Average unitary conjugations to model a hidden frame. Use effects and the Born rule to derive the receiver's full record, including conditional choices. |
| Binary discrimination | [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The Holevo–Helstrom theorem converts a trace-norm gap into maximum success probability under equal priors. |
| Classical relative entropy | [§§5.1.1–5.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Use relative entropy to study the distinguishability of two classical outcome laws when each new measurement may depend on previous outcomes. |
| Invariant averaging | [§7.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) | Use invariance of Haar measure to average over the actual orthogonal Majorana frame group. The choice of group and its action are specified in the [frame-averaging proof](../science/twirl.md). |

Watrous's density operator on a register becomes $`\rho_\pm`$ on one fermionic specimen or $`\sigma_{\pm,k}`$ on a batch. For a receiver outcome $`y`$, Watrous's effect $`\mu(y)`$ is the project effect $`E_y`$, with probability $`\operatorname{Tr}(E_y\sigma_{\pm,k})`$. The textbook trace $`\operatorname{Tr}`$ is the ordinary trace. The project also uses the normalized trace $`d^{-1}\operatorname{Tr}`$ on one specimen to give the Majorana monomials unit norm, with $`d=2^m`$.

## The fermionic ingredients

[The scientific model](../science/model.md) fixes the canonical anticommutation relations, covariance, and thermal hypotheses. [The twirl derivation](../science/twirl.md) uses those relations to identify the three-copy exterior-product invariant, and [the joint receiver](../science/joint-receiver.md) derives the signs of the bridge products using one common Majorana algebra across the copies. These are the steps that join the textbook foundations to the experiment.

The [classical-memory proof](../science/classical-memory.md) turns conditional measurement effects into coefficient arrays and uses a quartic expectation bound from Hastings and O'Donnell. [Related work](../references/README.md) identifies this imported bound and the accompanying fermionic literature. The [finite checks](../verification/README.md) give specific instances to work through alongside the analytic proofs.
