# Reading a distant phase with conserved charge

Can a single delocalized excitation reveal its sign in a shallow number-conserving experiment with unrestricted processing of the final counts?

Reading the relative sign of one excitation shared by the ends of an n-site chain takes a circuit budget of order n^(1/3) at fixed nonzero advantage below perfect readout. Two layers of number-conserving interval gates suffice when each layer costs its width and each site has bounded charge.

1. [The signal and its readout](model.md) — how local counts reveal a relative sign
2. [Why separated cuts constrain the signal](cuts.md) — a product law for overlapping prefix counts and a quantitative converse
3. [Building and reading short phase references](relay.md) — a two-layer circuit with exact visibility and fully local final measurements
4. [How many auxiliary particles are needed?](particles.md) — the tradeoff between propagation and a sparse background

Each layer costs the width of its widest gate. All auxiliary particles start at known sites. Every site has a bounded charge capacity, including the auxiliary systems. The sign is read from one preparation by processing the complete record of local charge measurements. This model allows arbitrary number-conserving unitaries within each interval and no intermediate feedback.

[Overview](../README.md) · [Related work](../references/README.md) · [Checks](../verification/README.md)
