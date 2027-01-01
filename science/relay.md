# Building and reading short phase references

[Science guide](README.md) · [Next](particles.md)

## Place the links

Use b and K from the [model](model.md). Reserve the first and last sites for the signal. Place K contiguous links, each of length 2b, starting at site 2. A gap of g = n−2−2bK sites, with 0 ≤ g < 2b, remains just before the right endpoint. Leave it empty.

Choose an integer r with 1 ≤ r ≤ b. The main result uses r = b. Write uⱼ for a word of length b containing j ones followed by zeros. Start every link in the product word uᵣ u₀. One gate per link prepares

> Σ\_\{j=0\}\^r cⱼ \|uⱼ⟩ \|uᵣ₋ⱼ⟩,  
> cⱼ = √(2/(r+2)) sin((j+1)π/(r+2)).

The squared sines sum to (r+2)/2 by summing the corresponding cosine progression. Both initial and target vectors are normalized in the r-particle sector, so a unitary there can make the transformation by completion of orthonormal bases. Extend by the identity on all other sectors. All links are prepared in parallel at cost 2b.

## Regroup and mix locally

The next layer partitions the chain into K+1 disjoint intervals called nodes.

| Node | Registers whose counts can vary | Width including padding |
| --- | --- | --- |
| Left end | signal, first link's left half | b+1 |
| Interior | previous link's right half, next link's left half | 2b |
| Right end | last link's right half, signal | b+g+1 |

Either register may be empty. Each register's count specifies its entire input word. At one node fix the total t of its two counts. Let d be the number of admissible pairs with this total, using capacities 1 for the signal and r for each half-link. Order pairs by their first count. These d orthogonal input words are the local possibilities over both branches.

Add one neutral bit in state zero at one site of each node, present from the start. There are now at least 2d distinct basis words in this same sector. Use the original d words, followed by enough copies with bit one, to form a list of size h, the least power of two at least d. Number the list from 0. On it apply the real Walsh matrix

> H\[row,column\] = (−1)\^(binary dot product of row and column) / √h.

Each pair of different columns has cancelling signs under the sum over rows, so H is orthogonal. The unused basis words are left fixed. Taking the direct sum over totals makes a single charge-conserving gate, with no measurement of t in advance. The final local charge basis labels reveal the total and the row of each node, including the neutral bit. Every node has width at most 3b. The total cost is at most 5b ≤ D.

## What can interfere?

For branch L let jᵢ be the left count in link i. Before the node gates the node totals in order are

> 1 + j₁,   r − j₁ + j₂,   …,   r − j\_\{K−1\} + j\_K,   r − j\_K.

For branch R call the corresponding counts kᵢ. The totals are

> k₁,       r − k₁ + k₂,   …,   r − k\_\{K−1\} + k\_K,   r − k\_K + 1.

The left total and then successive interior totals recover all the link indices for each hypothesized branch. Reject a hypothesis if a recovered count leaves the allowed interval or the last total fails. The same totals arise from both branches exactly when kᵢ = jᵢ+1 for every link. The formula also covers K = 1 with no interior nodes.

Fix common totals. The two branch amplitudes of a fine output have magnitudes

> (∏\_i c\_\{jᵢ\}) / √(∏\_nodes h)    and    (∏\_i c\_\{jᵢ+1\}) / √(∏\_nodes h).

Their signs follow from the Walsh columns of the recovered local words. Guess plus when the signs agree and minus otherwise. If only one branch can produce the totals, guess at random. All amplitudes are real, so the absolute interference equals the product of the two magnitudes for every fine output. Summing over the ∏ h row choices cancels the denominator exactly. Keeping just the node totals would erase these signs.

Summing over all common totals gives

> V = Σ\_\{j₁,…,j\_K=0\}\^\{r−1\} ∏\_i c\_\{jᵢ\} c\_\{jᵢ+1\}  
>   = (Σ\_\{j=0\}\^\{r−1\} cⱼ cⱼ₊₁)\^K  
>   = cos(π/(r+2))\^K.

The last line uses the [path eigenvalue](cuts.md). It also proves optimality of the choice of amplitudes within this family of independent links, since grouping by node totals bounds the visibility by the product of their individual translation overlaps. This need not be the exact finite optimum over all circuits.

## Exponential scale

Take r = b ≥ 2. For 0 ≤ x ≤ π/4, integrating the bound on the derivative of tan x gives tan x ≤ 2x and then −log cos x ≤ x². With b ≥ D/24 and K ≤ n/(2b),

> −log V ≤ π² K/(b+2)² ≤ (π² 24³/2) n/D³.

Together with the converse, this locates the crossover at D of order n^(1/3). For any fixed target in (0,1) a large enough constant times the cube root suffices for large n. A small enough constant fails by the converse, and smaller budgets fail by monotonicity. The constants in this layout leave slack. For instance the same gates work for any b ≥ 2 with 5b ≤ D and 2b ≤ n−2.
