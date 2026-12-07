# Fermionic Interaction Readout

**How long must an unknown fermionic mode frame stay fixed before a receiver can detect an interaction?**

A free thermal state and an interacting thermal state can have the same two-point covariance. Even a joint measurement on two copies is blind to the difference when each batch has a hidden random Gaussian frame. Three copies sharing a frame reveal the interaction through a correlation between the two-point and four-point moments.

## Exact threshold and sample cost

Use $`m`$ fermionic modes per copy and positive, known parameters $`a,b`$ with $`a+b+ab\leq 1-\kappa`$ for a fixed $`\kappa>0`$. Each independent batch draws a new hidden Haar Gaussian rotation, shared by all copies in that batch.

| Receiver | Copies sharing a frame | Batches for constant error |
| --- | --- | --- |
| Any receiver | One or two | Indistinguishable |
| Fixed joint Gaussian readout | Three | $`\Theta(m^4/(ab)^4)`$, optimal among unrestricted joint receivers |
| Adaptive single-copy measurements with classical memory | Three | $`\Theta(m^6/(ab)^4)`$, optimal in this access model |

Here $`m\geq 3`$. Every specimen counts, including every specimen in an uninformative batch. The second and third rows differ by a factor of order $`m^2`$ in specimens at the same decision error.

## Run the joint receiver

1. Split the mode positions into two comparable groups. In the first group, pair Majorana coordinates across copies one and three. In the second, pair them across copies two and three.
2. Map the commuting pair parities to occupations with a fixed Gaussian gate between the selected copy modes at each position. Read the occupation parities.
3. Sum the signs within each group. The product of the two sums over same-group pairs is the score. Compare the sample mean with the calibrated threshold.

For aligned cross-copy controls, one batch uses $`m`$ two-mode Gaussian gates, $`2m`$ occupation reports and $`O(m)`$ classical arithmetic. The protocol uses every batch and requires the three input copies to be available together for readout.

## Read the science

| Question | Source |
| --- | --- |
| Which states and frame assumptions define the experiment? | [Thermal hypotheses and access model](science/model.md) |
| Why do two copies fail while three copies work? | [Exact frame averages](science/twirl.md) |
| What does the fixed circuit measure, and why is it optimal? | [Joint Gaussian receiver](science/joint-receiver.md) |
| What if only classical information survives between copies? | [Classical-memory receiver](science/classical-memory.md) |
| Where does the distinction have physical consequences? | [Interpretation and limits](science/interpretation.md) |
| How does the result relate to existing work? | [Primary comparisons](references/README.md) |

The result is a binary test between two explicit thermal families, with independent frames across batches. The full Gaussian frame can mix particles and holes. A static frame, a supplied frame estimate or number-conserving drift leads to a different experiment.

## Learn and reproduce

Use the [learning route](learning/README.md), [Watrous bridge](learning/ANCHOR.md) and [30-milestone map](learning/MILESTONES.md) to follow the proof. The [reader guide](llms.txt) maps questions to the scientific sources.

Run the exact checks with Python 3.

```bash
python3 verification/run_all.py
```

See the [verification guide](verification/README.md) for the scope and expected output.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
