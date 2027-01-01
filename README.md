# Reading a distant phase with conserved charge

Can a single delocalized excitation reveal its sign in a shallow number-conserving experiment with unrestricted processing of the final counts?

**Reading the relative sign of one excitation shared by the ends of an n-site chain takes a circuit budget of order n^(1/3) at fixed nonzero advantage below perfect readout. Two layers of number-conserving interval gates suffice when each layer costs its width and each site has bounded charge.**

| Regime | Result |
| --- | --- |
| Propagation budget D with 24 ≤ D ≤ n/16 | Optimal visibility exp(−Θ(n/D³)) |
| At most m auxiliary particles, fixed target visibility in (0,1) | Required budget Θ(max{n^(1/3), n/(m+1)^(2/3)}) |
| A single gate spanning the chain | Perfect readout without auxiliary particles |

Each layer costs the width of its widest gate. All auxiliary particles start at known sites. Every site has a bounded charge capacity, including the auxiliary systems. The sign is read from one preparation by processing the complete record of local charge measurements. This model allows arbitrary number-conserving unitaries within each interval and no intermediate feedback.

## Reading routes

- [Scientific account](science/README.md) · [The signal and its readout](science/model.md) · [Why separated cuts constrain the signal](science/cuts.md) · [Building and reading short phase references](science/relay.md) · [How many auxiliary particles are needed?](science/particles.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The readout test coherently accumulates amplitudes for both signs, retaining every row of each padded Walsh transform. It compares the resulting total variation to the predicted cosine power for one to three links and one to four particles per link. It also checks that discarding the row labels gives identical distributions.

A separate simulation applies two staggered layers of two-site rotations to a 20-site product branch. At budget four the increments at cuts 5 and 13 factor and have the same joint law for either endpoint occupation. Moving the second cut to 6 produces correlated increments. This small example tests the independence lemma outside the large-chain regime of the scaling bounds. The layout checks cover all final gap sizes at budgets 24 through 120 and several particle caps.

Absolute numerical tolerance is 10⁻¹¹. The tests use small circuits and sampled parameters.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
