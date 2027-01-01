# The signal and its readout

[Science guide](README.md) · [Next](cuts.md)

## One signal

The chain has n sites, numbered from 1 to n. The signal is one excitation delocalized across the endpoints, with a relative sign s chosen uniformly from +1 and −1. Write its state, including the auxiliary systems, as

> `|ψₛ⟩ = (|L⟩ + s |R⟩)/√2.`

The two branches have the same product background of local charge eigenstates. In L the left signal mode is occupied and the right empty. In R the occupations are reversed. All charges are nonnegative integers. Each site has a finite-dimensional Hilbert space with total charge operator Nᵢ of spectrum in {0,…,q}, including every auxiliary degree of freedom. The fixed integer q is at least one. Degeneracies of the charge are permitted, for example a neutral bit. The designer can choose the local spaces, background and gates under these restrictions. The protocol below needs only charge zero or one per site. The readout bounds also apply to local mixtures supported at one charge, by decomposing each site into pure states in that sector and using convexity of total variation.

The background may contain many particles, each initially at a known site. Its preparation supplies no entanglement or uncertain local charge. The relative phase defining the two promised inputs and the convention for specifying the gates are fixed. There is no additional phase standard. The [particle budget](particles.md) treats a further cap on the number of background particles.

## Cost and observations

An interval gate is any unitary commuting with the sum of the charges on its supporting interval. One layer consists of gates on disjoint intervals. Its cost is the largest number of sites in any of those intervals. The sum of all layer costs is at most D. The gates are fixed in advance. There are no intermediate observations or controls conditioned on outcomes.

Finally measure each site in a local charge eigenbasis. Keep the full basis label, including any degeneracy label. All classical processing of those labels is free. Any circuit randomization independent of s can be conditioned on before applying the bounds below.

For a fixed experiment let p₊ and p₋ be the distributions of the full record y for the two signs. Define the visibility V by

> `V = ½ Σ_y |p₊(y) − p₋(y)|.`

Guess the more likely sign at each record. Adding the larger of the two probabilities at each y, with prior weight 1/2, gives success (1+V)/2. This is a single-use decision. No conditioning on successful runs is allowed in the score.

## Visibility law

Let Vopt be the supremum of V over allowed experiments. For integer 24 ≤ D ≤ n/16, take

> `M = 1 + floor((n − 2D − 2)/(2D)),`  
> `b = floor(D/12),     K = floor((n − 2)/(2b)).`

Then

> `cos(π/(b+2))^K  ≤  Vopt  ≤  cos(π/(2qD+2))^M.`

Both bounds have negative logarithm of order n/D³ at fixed q. One factor of D comes from the number of well-separated places where a count can expose which endpoint held the particle. The other two come from the penalty for shifting a count distribution of width D by one. The [cut argument](cuts.md) controls arbitrary allowed circuits. The [readout construction](relay.md) makes the count penalty attainable on independent links.

A gate spanning all n sites could rotate the two signs into the two occupation words within a single charge sector. Its cost is n. The smaller budget above exploits the ability to compare classical data from the entire chain after the last measurement. The result gives neither a time for transmitting an unknown state between endpoints nor a synthesis bound for implementing a wide gate with nearest-neighbor two-site operations.
