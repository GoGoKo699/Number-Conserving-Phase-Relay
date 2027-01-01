# How many auxiliary particles are needed?

[Science guide](README.md) · [Checks](../verification/README.md)

Suppose at most m background particles are available, excluding the signal. Their sites and all other resources can be chosen as in the [model](model.md). At fixed q and target visibility v strictly between zero and one, the least budget scales uniformly in m as

> `Θ(max{ n^(1/3), n/(m+1)^(2/3) }).`

Here m is a nonnegative integer. In particular, achieving the cube-root propagation order requires a linear number of background particles. If only a bounded number are available, a budget linear in n is necessary.

## Necessity

For 24 ≤ D ≤ n/16 write aⱼ = lⱼ + rⱼ for each [cut window's initial charge](cuts.md). Disjointness gives Σ aⱼ ≤ m. If m < M one window is empty, forcing V = 0. Otherwise positive visibility requires aⱼ ≥ 1 at every selected cut. For any experiment achieving V ≥ v,

> `log(1/v) ≥ (π²/2) Σ_j 1/(aⱼ+2)²`  
> `         ≥ (π²/2) M³/(m+2M)²`  
> `         ≥ (π²/18) M³/m².`

Use convexity of the inverse square in the second inequality and M ≤ m in the last. Since M ≥ n/(4D), this gives the particle-dependent lower bound. The charge cap separately enforces the cube-root bound. These uniform visibility bounds hold for the supremum by continuity as well. For D above n/16 the claimed lower order is automatic. As n grows, even D = 24 fails at fixed v, covering smaller D by monotonicity.

## Sufficiency

Write A = max{n^(1/3), n/(m+1)^(2/3)}. Choose D = ceil(CA) for a large constant C depending only on v. Whenever this exceeds n/16, a single gate spanning the whole chain works at cost n ≤ 16(CA+1), including when m = 0. In the remaining case take n large enough that D ≥ 24. Then m ≥ 1. Use the [link layout](relay.md), for which K ≤ 12n/D. This yields

> `K ≤ (12/C)(m+1)^(2/3) ≤ (24/C) m.`

Taking C ≥ 48 ensures m ≥ 2K. Choose r = min{b, floor(m/K)}. This uses at most m particles, with r ≥ 2 and r ≥ min{D/24, m/(2K)}. The circuit has

> `−log V ≤ π² K/(r+2)²`  
> `       ≤ π² max{24² K/D², 4 K³/m²}.`

The first term inside the maximum is at most 24² · 12/C³ since D³ ≥ C³ n. The second is at most 4 · 12³ · 4/C³ by the bound on K and (m+1)² ≤ 4m². Choose C so the resulting upper bound on −log V is at most log(1/v). This proves sufficiency.

These estimates describe a fixed nonzero target strictly below one. They do not pin down the smallest particle count that gives any positive visibility for a particular finite D, or the leading constant of the propagation budget.
