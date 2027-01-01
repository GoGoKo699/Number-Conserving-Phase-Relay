# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Two one-particle links give visibility 0.250000`  
> `Walsh readout, prefix increments and interval widths verified`

The readout test coherently accumulates amplitudes for both signs, retaining every row of each padded Walsh transform. It compares the resulting total variation to the predicted cosine power for one to three links and one to four particles per link. It also checks that discarding the row labels gives identical distributions.

A separate simulation applies two staggered layers of two-site rotations to a 20-site product branch. At budget four the increments at cuts 5 and 13 factor and have the same joint law for either endpoint occupation. Moving the second cut to 6 produces correlated increments. This small example tests the independence lemma outside the large-chain regime of the scaling bounds. The layout checks cover all final gap sizes at budgets 24 through 120 and several particle caps.

Absolute numerical tolerance is 10⁻¹¹. The tests use small circuits and sampled parameters. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
