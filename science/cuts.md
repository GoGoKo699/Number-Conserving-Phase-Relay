# Why separated cuts constrain the signal

[Science guide](README.md) · [Next](relay.md)

## First compare the two branches

Write U for the circuit and let a(y) and b(y) be the complex amplitudes of record y from L and R separately. From the [two sign inputs](model.md), the difference in record probabilities equals twice the real part of the complex conjugate of a(y) times b(y). Thus for any grouping z of the final records,

> V ≤ Σ\_y \|a(y) b(y)\| ≤ Σ\_z √(P\_L(z) P\_R(z)).

Here P_L and P_R are **branch** probabilities. The second inequality is Cauchy–Schwarz within each group. In particular, a count that would reveal the initial endpoint in a branch experiment limits the interference available in the sign experiment. No intermediate measurement of a branch is required.

Use as z the final values of several prefix counts Qⱼ = N₁ + ⋯ + Nⱼ. Choose cuts after sites

> j = D + 1 + 2Dh,    h = 0,1,…,    j ≤ n − D − 1.

There are M such cuts as defined in the model, with M ≥ n/(4D) in the stated range. Their windows Bⱼ from j−D+1 through j+D are disjoint and contain neither endpoint. The prefixes themselves overlap.

## A local change in each count

For one layer of width ℓ, only a gate crossing cut j can change Qⱼ. The difference between the conjugated and original prefix is supported on that gate. It commutes with total charge and has norm at most qℓ, since the partial count on that gate and its conjugate both lie between 0 and qℓ times the identity.

Conjugate each layer's difference by the product of all earlier layers and sum the resulting terms. The sum telescopes to

> Jⱼ = U† Qⱼ U − Qⱼ.

Earlier layers can enlarge the support on either side by at most the sum of their widths. Thus Jⱼ is supported in Bⱼ, commutes with total charge, and has norm at most qD.

The initial and final count operators need not commute. To control the distribution, introduce the unitary

> Fⱼ(t) = exp(it(Qⱼ+Jⱼ)) exp(−itQⱼ).

Split Qⱼ into its parts inside and outside Bⱼ. The outside part commutes with everything in the window and cancels, so Fⱼ(t) is supported inside Bⱼ. It commutes with total charge and hence with the charge of its own window. Every other selected prefix includes either this whole window or none of it. Consequently Fⱼ(t) commutes with Qₖ for every other selected cut k.

## Exact independence

In branch X let xⱼ denote the initial eigenvalue of Qⱼ. Let Zⱼ be its measured final value. The joint characteristic function of the changes is

> E\_X exp(i Σ\_j tⱼ(Zⱼ−xⱼ))  
>   = exp(−i Σ\_j tⱼ xⱼ) ⟨X\| ∏\_j exp(itⱼ U† Qⱼ U) \|X⟩  
>   = ⟨X\| ∏\_j Fⱼ(tⱼ) \|X⟩  
>   = ∏\_j ⟨X\| Fⱼ(tⱼ) \|X⟩.

For the middle equality, replace each exponential by Fⱼ(tⱼ) exp(itⱼQⱼ), then move all the initial-count exponentials to the right. The last equality uses the product branch on disjoint windows. Setting all other angles to zero identifies each factor with the corresponding marginal. Fourier inversion on these finite integer supports proves independence. The two branches agree throughout the windows, so the change laws are identical between branches. Their initial prefix counts differ by one at every cut. This proves the simultaneous translation of a product distribution.

## How far can the count move?

Expand an amplitude through product charge bases between layers. For a nonzero amplitude there must be at least one sequence of basis words with nonzero transition elements. At each gate the input and output charges sum to the same integer. Pair the individual units of input charge in that interval with its output units in any order. Carry idle units forward. This counting device assigns paths along which the displacement of each unit is at most D. It requires no particle labels in the physical state.

Let lⱼ and rⱼ be the initial charges in the left and right halves of Bⱼ. Any unit that ends across cut j must have started in that window. It follows that

> −lⱼ ≤ Zⱼ − xⱼ ≤ rⱼ,    lⱼ + rⱼ ≤ 2qD.

This argument establishes hard support even if the initial and conjugated counts fail to commute. A small operator norm of their difference alone would be insufficient.

## A path eigenvalue

For a probability law on d consecutive positions, allowing zero entries, let v be the vector of square roots of its masses. The overlap with a unit translate is

> Σ\_\{k=1\}\^\{d−1\} vₖ vₖ₊₁ = vᵀ T v,

where T has entries 1/2 just above and below its diagonal and all other entries zero. The d vectors with entries sin(khπ/(d+1)), for k = 1,…,d and h = 1,…,d, have eigenvalues cos(hπ/(d+1)) by the sine addition formula and the zero boundary values. Distinct eigenvalues give a basis. Since v has norm one the maximum is cos(π/(d+1)), attained by the normalized first vector.

The sum of square roots of products of branch probabilities factors over the selected cuts by independence. At cut j use d = lⱼ + rⱼ + 1. Hence

> V ≤ ∏\_j cos(π/(lⱼ+rⱼ+2)) ≤ cos(π/(2qD+2))\^M.

A window with no initial charge gives zero visibility. More generally, log cos x ≤ −x²/2 for 0 ≤ x < π/2, by integrating tan x ≥ x. Together with the count of cuts this yields

> V ≤ exp(−π² n / (32 (q+1)² D³)).

The [construction](relay.md) uses the maximizing vector in each link. Keeping the individual window charges gives the additional [bound for a sparse background](particles.md).
