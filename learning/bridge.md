# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030). The review, arXiv version 3 (2007), explains the photon-number rule in Section II.B and relational phase in IV.A. Section V.D.1, especially Eqs. (5.62)–(5.65), gives the sine profile for phase alignment. The chain uses the same path matrix to quantify a unit shift of a count law at many separated cuts.

## Read the source in three passes

1. In Section II.B, track the total photon number under a common phase shift. A coherence between different totals acquires a nonconstant phase and averages away. Two configurations of the same total can still interfere. Here Nᵢ counts units at site i. A gate on an interval may mix configurations only within a sector of its summed Nᵢ.
2. In Section IV.A, include the reference as a physical system. A shift of one particle in the signal can be compensated by an opposite shift in the reference. The signal and reference together then occupy a fixed local sector. A link in our experiment starts with a definite total and uses a gate to make its two half-counts uncertain.
3. In Section V.D.1, compare the nearest-neighbor recurrence (5.64) with the [cut matrix](../science/cuts.md). Divide the source matrix by two. Its largest eigenvalue becomes cos(π/(N+2)) on N+1 positions. The source's phase-alignment fidelity is half of one plus this eigenvalue. Here the eigenvalue itself bounds a branch overlap. N corresponds to the supported count range d−1, or to r for one prepared link.

The spatial step needs an additional argument. Gates crossing cuts change the individual local counts. The proof pulls back each prefix count and separates its local change from the initial value. Only then do the overlapping prefix statistics reduce to a product of translation overlaps.

## Work through six sites

Use two links with b = r = 1. This small circuit illustrates the exact link calculation outside the asymptotic range of the main theorem. Put the signal at sites 1 and 6, and prepare balanced one-particle states on sites (2,3) and (4,5). The node gates mix sites (1,2), (3,4) and (5,6). Each layer costs two.

Let x,y be the particles on the left halves of the two links. Each pair has probability 1/4 in either branch. The three node totals are

| x,y | L | R |
| --- | --- | --- |
| 0,0 | 1,1,1 | 0,1,2 |
| 0,1 | 1,2,0 | 0,2,1 |
| 1,0 | 2,0,1 | 1,0,2 |
| 1,1 | 2,1,0 | 1,1,1 |

Only totals (1,1,1) occur on both sides. On that event the input word of each node is 10 in one branch and 01 in the other. A two-by-two Hadamard on this sector gives two output row labels, 0 and 1. The relative sign of the two branch amplitudes is the parity sign of the three row labels. Four rows have even parity and four have odd parity. For input plus only the even rows survive in this sector, and for input minus only the odd rows survive.

The common sector occurs with probability 1/4 under each sign. Elsewhere the sign is invisible. Hence visibility is 1/4 and success is 1/4 + (3/4)(1/2) = 5/8. Recording just the three totals loses the parity information and gives success 1/2. Giving the observer all final labels is therefore a substantive assumption.
