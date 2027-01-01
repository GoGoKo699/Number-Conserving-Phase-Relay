# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 9 questions build the model needed to understand the result. The remaining 21 follow its proof and implications, from how local counts reveal a relative sign to the tradeoff between propagation and a sparse background. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | Which two states encode the question? | A single particle occupies the two endpoint modes coherently with relative sign plus or minus. |
| M02 | M01 | Why can a relative sign survive global number conservation? | The two signal branches have the same total number. A global phase shift multiplies both by the same phase. |
| M03 | M02 | What can one local charge readout see? | The two occupation words are distinct. Measuring directly reveals occupations with probabilities independent of the sign. |
| M04 | M03 | What does the source mean by a relational phase? | Changing the signal occupation can be paired with an opposite reference change to keep their joint charge fixed. |
| M05 | M04 | How can a reference have a sharp total? | A balanced one-particle link has uncertain half-counts that sum to one. |
| M06 | M05 | When can two local words mix? | Equal total charge permits a Hadamard on 01 and 10 within the one-particle sector. |
| M07 | M06 | Where does the sign appear after three such gates? | In the common sector the parity of three row labels distinguishes the signs perfectly. |
| M08 | M07 | Why does the six-site visibility fall to one quarter? | Only one sector is shared between branches, with weight one quarter. All other outcomes are sign-blind. |
| M09 | M04, M05 | Which source recurrence will reappear? | The sine profile solves the three-term recurrence on a finite path with zero boundary values. |

## Results · [The signal and its readout](../science/model.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M10 | M01, M06 | What does the experiment charge for? | Sum the maximum gate widths of the successive layers. Classical processing of final counts is unrestricted. |
| M11 | M10 | Which auxiliary resources are available? | Definite local charges and neutral labels start in a product state, so every nonlocal reference must be built within the budget. |
| M12 | M08, M10 | How does one score all outcomes? | The optimum equal-prior success is half of one plus the total variation of the sign distributions. |

## Results · [Why separated cuts constrain the signal](../science/cuts.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M13 | M03, M12 | Why compare endpoint branches separately? | The sign contrast is the real cross term of the branch amplitudes. Its absolute sum is bounded by an overlap. |
| M14 | M13 | Why may one group the fine records? | Cauchy–Schwarz bounds each group's interference by the square root of the product of its branch probabilities. |
| M15 | M14 | Which records give many constraints? | The prefix counts at cuts spaced by 2D are known from the final local charge labels. |
| M16 | M15 | How does a single layer change a prefix? | Only its crossing interval contributes. Telescoping places the entire change within D sites on each side. |
| M17 | M16 | Why introduce a product of exponentials? | The initial and final counts may fail to commute. Cancelling the common exterior isolates a neutral operator in each window. |
| M18 | M17 | How does neutrality help with overlapping prefixes? | Each other selected prefix sees all or none of a window, allowing the initial exponentials to move to the right. |
| M19 | M11, M18 | Why are the changes independent and shared? | Each branch is product on the separated windows and has the same interior input. Their joint characteristic functions therefore factor identically. |
| M20 | M19 | How far can a count move? | Following charge along a nonzero sequence of gate transitions bounds the possible change by the initial window occupations. |
| M21 | M09, M20 | Where do two powers of D enter? | The path eigenvalue loses order one over the square of the available count range under a unit shift. |
| M22 | M19, M21 | Where does the third power come from? | Multiplying over order n/D independent windows gives exponential suppression in n/D³. |

## Results · [Building and reading short phase references](../science/relay.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M23 | M05, M09, M11 | How does the circuit prepare its internal references? | A gate on each 2b-site link creates sine amplitudes on complementary unary words in a fixed-number sector. |
| M24 | M23 | How are the links read in parallel? | Group facing halves into disjoint nodes, including the endpoint signals and any remaining empty gap. |
| M25 | M24 | Why does one neutral bit suffice? | A sector with d used input words gains d copies for padding to the next power of two, allowing a real Walsh transform. |
| M26 | M08, M24 | Which pairs of link words can interfere? | Reconstruct successive counts from the node totals. Every R index must exceed its L index by one. |
| M27 | M13, M25, M26 | Why does the decoder attain the product of overlaps? | Real signs and flat Walsh magnitudes recover the entire cross term on summing over final rows. |
| M28 | M22, M27 | How does the link choice give a cube root? | Order n/D links each cost order D⁻² in negative log visibility, matching the converse in order. |

## Results · [How many auxiliary particles are needed?](../science/particles.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M29 | M20, M22 | What if the initial chain holds few particles? | Disjoint windows share a total of at most m particles. Convexity forces suppression of order at least M³/m² in negative log visibility whenever visibility is positive. |
| M30 | M23, M28, M29 | How can a sparse background reach the bound? | Divide available particles among the links, cap each amount at b, and use a full-chain gate if the resulting budget is already linear. |
