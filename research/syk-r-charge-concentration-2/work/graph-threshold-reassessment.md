# Graph threshold reassessment after quadratic-star reconstruction

Date: 2026-10-20. Author: Lacia research team.

Status: a new consequence of the accepted upstream results and two new exact character censuses, with no rank experiment and no new RC case. The old \(K_7-C_5\) graph family has \(d\ge463\), excluding its pure two-auxiliary construction even under the cubic-star threshold. Its earlier bounds \(d\ge43\) and \(d\ge71\) remain valid but weaker. The parallel-edge graph has \(d\ge87\), excluding the upstream quadratic-star threshold but remaining numerically compatible with the cubic-star threshold. The double-star candidate was not excluded by the counts in this note; the subsequent support calculation below changes that assessment.

Integration update: the [odd-star argument](higher-star-route.md) now supplies the cubic bound \(560\), with a complete derivation awaiting independent review. The word “prospective” below records the conditional comparison made while that derivation was in progress; the graph counts and their proofs do not depend on it.

Continuation: the [complete seven-vertex census](seven-vertex-graph-obstruction.md) excludes every simple seven-vertex, sixteen-edge graph when both wall coefficients retain the full root torus. The [residual-group support obstruction](graph-pairing-route.md) excludes the larger double-star family when both coefficients retain its residual group, with raw corank at least \(734\). The remaining paragraphs preserve the earlier dimension and resource assessment; their statements that this jointly invariant family is still a candidate are superseded. An unrestricted secondary coefficient is not excluded.

All upstream links below are pinned to commit `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`.

## Exact relaxed criterion

Let \(q\ge7\) be odd, \(\dim W=3q\), and let \(\beta\in\Lambda^qW\) satisfy the critical injection

\[
\beta:\Lambda^{q-1}W\longrightarrow\Lambda^{2q-1}W
\quad\text{injective}.
\]

The upstream argument states its hypotheses as the accepted critical open, including vanishing below degree \(q\) and this injection. Define

\[
d=\dim H_\beta^q,\qquad P=H_\beta^{q+1},\qquad
N_\theta:P\longrightarrow P^*,\quad
N_\theta([a])([a'])=\operatorname{top}_W(\theta aa'),
\]

where \(\theta\in\Lambda^{q-2}W\), and put \(e=\operatorname{corank}N_\theta\). For two new vectors \(x,y\), the actual coefficient \(B=\beta+xy\theta\) satisfies

\[
\dim H_B^{q+1}=2d+e,\qquad
\operatorname{corank}(B:\Lambda^{q+1}\to\Lambda^{2q+1})
=3q+2+2d+e.
\]

The injection makes the degree-\((q-1)\) primitive unique and makes \(B\) injective on vectors. Every incoming image is included in these formulas. No exactness of \(B\) in degree \(q\) is needed. This is the [exact two-auxiliary calculation, Section 3](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/critical-next-degree-pencil-blocks-and-reverse-transfer.md).

Combining it with the [new primary action bound](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-quadratic-star-sharp-primitive-rank.md) gives the sufficient criterion

\[
2d+e\le R_q,\qquad R_q=\binom{q+4}{2}.
\]

The former separate restriction \(d\le q+1\) is unnecessary for this direct raw-corank route. An actual witness supplies a nonempty full coefficient rank open, which intersects the generic coefficient open required by the primary action theorem; the graph family itself need not lie in that generic open.

At \(q=11\), \(R_q=105\) and the sufficient raw-corank threshold is \(140\). Necessarily \(d\le52\). The alternating critical pairing has even size \(\binom{33}{11}\), so nonzero \(\beta\) has odd \(d\), strengthening this to \(d\le51\). For comparison, a hypothetical pair with \(d=11\) would now be allowed \(e\le83\); one with \(d=43\) would be allowed \(e\le19\).

## The old seven-vertex graph is contained in the excluded family

The complement of a five-cycle on its five vertices is another five-cycle. Thus \(K_7-C_5\), with its two universal vertices, is isomorphic to \(K_2\mathbin{\mathrm{join}}C_5\). This identification is stated explicitly in [the two-universal-star construction, Section 1](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/double-universal-star-uniform-critical-rank-gain.md).

Let \(T\) be the full root torus of this graph and

\[
H=\ker\chi_{\nu_u}\cap\ker\chi_{\nu_v}\subset T
\]

be the full residual double-star group, including its finite component. Then

\[
(\Lambda^{11}W)^T\subset(\Lambda^{11}W)^H.
\]

The [extremal-character theorem, Section 1](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/double-star-uniform-extremal-character-obstruction.md) proves \(d(\beta)\ge71\) for **every** nonzero coefficient in the larger space. Consequently it also proves \(d\ge71\) in the old root-torus invariant family. Its older cut bound \(d\ge43\) is valid but weaker. The putative interval \(43\le d\le51\) is empty in this family.

On the critical injection locus, every such mixed coefficient has raw corank at least

\[
35+2\cdot71=177>140.
\]

The exclusion does not require that the graph family meet the critical injection locus. For arbitrary nonzero \(\beta\), the raw cycle space contains the direct sum

\[
x\ker(\beta:\Lambda^{11}W\to\Lambda^{22}W)
\;\oplus\;
y\ker(\beta:\Lambda^{11}W\to\Lambda^{22}W).
\]

Since each kernel has dimension \(d+1\), this already gives raw corank at least \(144>140\), independently of \(\theta\). This is also the raw version of the [unconditional vertical-cohomology injection, Section 5](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/graph-cut-global-critical-cohomology-obstruction.md).

No matrix computation in the retained invariant family can produce a witness meeting this **quadratic-star threshold**. To meet that threshold, a deformation must leave its full \(H\)-invariance, or change the pure \(xy\theta\) auxiliary architecture. This conclusion does not apply to a larger action-rank threshold.

## Uniform comparison

For the whole graph sequence \(q=4k+3\), \(k\ge2\), write

\[
D_k=(2k+1)\left[\binom{k}{2}(9\cdot2^{k-1}-8)+2^k\right]+1.
\]

The extremal-character theorem gives \(d\ge D_k\), while \(R_q=8k^2+26k+21\). Using \(9\cdot2^{k-1}-8\ge10\) and \(2^k\ge4\), and setting \(t=k-2\), gives

\[
2D_k-R_q\ge37+148t+102t^2+20t^3>0.
\]

Even without vector injection, the direct raw-cycle bound misses the new threshold:

\[
2(D_k+1)-(3q+2+R_q)
=2D_k-R_q-3q
\ge4+136t+102t^2+20t^3>0.
\]

Thus the entire full double-star family remains excluded from this direct mixed witness route for every \(q\) in the sequence.

## Distinct parallel-edge candidate

The graph \(K_6\) with one additional parallel edge is a different six-vertex multigraph. It does not meet the graph hypothesis \(K_2\mathbin{\mathrm{join}}C_{2k+1}\) of the preceding obstruction. No containment of its coefficient family in that obstructed family is established by the inspected sources, so the \(d\ge71\) bound cannot be transferred to it.

The [cut theorem, Section 4](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/graph-cut-global-critical-cohomology-obstruction.md) gives the older bound \(d\ge13\). By itself this would leave a possible quadratic-star range of odd \(13\le d\le51\), with \(e\le105-2d\). The new parallel-edge character census below supersedes that lower bound by \(d\ge87\), proving that this entire interval is empty in the root-torus invariant family.

For the specialized invariant contact-\(\theta\) setting, the existing [odd-cut endpoint obstruction](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/root-graph-odd-cut-endpoint-obstruction.md) has a conditional lower bound \(e\ge32\). Its additional critical and transfer hypotheses remain necessary, and the lower bound is not an upper bound on the actual pencil corank. It remains relevant if a stronger action theorem raises the allowed budget, as quantified below.

A computational continuation can use complete torus-weight blocks when both coefficients are invariant: the critical alternating map pairs opposite weights, and the same is true of \(N_\theta\) on the actual quotient cohomology. This avoids forming one enormous ambient matrix, but requires every occupied block, the weight-zero incoming line for \(d\), and the full incoming \(\beta W\) for \(P\). Block certificates must either use one actual coefficient tuple or define nonempty rank opens in one common coefficient space, whose finite intersection supplies simultaneous ranks. The known small local endpoint minors do not control the sum of the other coranks. The new dimension inventory excludes this candidate under \(R=105\) and identifies a large zero block that must be addressed before attempting the stronger prospective budget.

## Conditional larger action threshold and resource estimate

During this exploration, the parent route proposed an odd-star extension that, if established with the required generic quantifiers, would give \(R=560=\binom{16}{3}\) at \(q=11\), hence raw threshold \(595\). This note does not prove that extension. Under that additional theorem the criterion becomes

\[
2d+e\le560.
\]

The lower bound \(d\ge71\) would then be compatible with the criterion: at \(d=71\), it permits \(e\le418\). The necessary critical range would be odd \(71\le d\le279\). None of these compatibility statements proves an upper bound for either \(d\) or \(e\), and the old double-star coefficient space would no longer be excluded just by its known permanent classes.

The [saved full-character count](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/q11-full-two-star-character-deficit.json) already quantifies a computational bottleneck. There are \(94{,}937\) occupied full \(H\)-characters. In the critical degree-eleven source, its zero-character block has

\[
\dim X_0=74{,}748,\qquad
\dim Z_0=43{,}230,
\]

where \(X_0\subset\Lambda^{11}U\) and \(zZ_0\subset z\Lambda^{10}U\), \(\dim U=32\). Its complete matrix therefore has size \(117{,}978\). Dense storage at four bytes per entry already requires about \(51.85\) GiB, before elimination workspace, exceeding the stated local memory.

One actual subfamily has an analytic first elimination. Choose a nondegenerate pair form \(L\) on \(U\) and

\[
\beta=zL^5+\phi,\qquad \phi\in(\Lambda^{11}U)^H.
\]

The critical matrix has blocks

\[
\begin{pmatrix}A&F\\-F^t&0\end{pmatrix},
\qquad
A=L^5:\Lambda^{11}U\longrightarrow\Lambda^{21}U.
\]

Symplectic Lefschetz makes \(A\) invertible, so the remaining kernel is that of the actual Schur form \(F^tA^{-1}F\) on \(\Lambda^{10}U\). On zero character this still has size \(43{,}230\), requiring about \(6.96\) GiB for a dense four-byte matrix before workspace. Its entries remain coupled by the same \(\phi\); this elimination supplies no rank theorem. All other character blocks also remain.

Under critical degree-ten injection, the second pencil has total quotient dimension

\[
\dim P=\binom{33}{12}-\binom{33}{10}-33
=262{,}256{,}247.
\]

Its rank therefore also needs a structural or characterwise argument. A graph-automorphism reduction can identify equivalent block problems, and separate block witnesses can be combined through nonempty rank opens. The zero block remains a large individual problem. The stronger hypothetical threshold leaves an absolute allowance of only hundreds of classes, so a coarse fractional-rank bound on these large spaces is insufficient. A useful next step is an analytic block-matching or Schur-rank theorem with a summed residual bound; otherwise a sparse certificate strategy must first demonstrate that both its memory and arithmetic costs are manageable. No such upper bound or computational certificate is supplied here.

## New full-root-torus obstruction

The preceding resource estimate prompted an exact **dimension census**, without constructing any multiplication matrix. The [new source](graph-root-character-census.cpp) computes the coefficient of every root-torus character in \(\Lambda^{10}U\) and \(\Lambda^{11}U\), and the [saved record](graph-root-character-census.json) contains the resulting sums. The calculation retains all six independent root coordinates of \(T\), rather than passing to the smaller residual group \(H\).

The generating product is the actual exterior character

\[
\prod_{ij\in E(G)}(1+t\,e^{e_i-e_j})(1+t\,e^{e_j-e_i}).
\]

For the first five, cycle-vertex coordinates the ranges are \([-4,4]\); for one universal-vertex coordinate the range is \([-6,6]\). The last root coordinate is determined by the sum-zero condition. These ranges retain every exterior monomial because they are the actual vertex degrees. Dynamic programming in descending exterior degree therefore computes exact integer multiplicities on \(9^5\cdot13\) states. The degree sums agree with

\[
\binom{32}{11}=129{,}024{,}480,\qquad
\binom{32}{10}=64{,}512{,}240.
\]

Write \(X_\lambda=(\Lambda^{11}U)_\lambda\) and \(Z_\lambda=(\Lambda^{10}U)_\lambda\). The saved result is

| Quantity | Value |
|---|---:|
| Occupied characters | 202,635 |
| Characters with \(\dim Z_\lambda>\dim X_\lambda\) | 422 |
| Deficit-one characters | 382 |
| Deficit-two characters | 40 |
| Sum of positive deficits | 462 |
| \(\dim X_0\) | 74,420 |
| \(\dim Z_0\) | 43,008 |

For every \(T\)-invariant \(\beta\), the critical top pairing couples only opposite characters. Its restriction from \(zZ_\lambda\) can pair only with \(X_{-\lambda}\), because two \(z\)-factors give zero. Reversing every oriented edge identifies the dimensions of \(X_\lambda\) and \(X_{-\lambda}\). Consequently the full critical kernel has at least

\[
\max(0,\dim Z_\lambda-\dim X_\lambda)
\]

dimensions in each such character. This is a dimension obstruction on the **complete** character block, independent of every coefficient choice. All positive deficits occur at nonzero characters, because \(\dim Z_0<\dim X_0\), so none of these 462 classes is removed by the invariant incoming line \(\mathbb C\beta\).

The critical alternating matrix has even total size, making \(d=\dim\ker-1\) odd for nonzero \(\beta\). Therefore

\[
d(\beta)\ge463
\qquad\text{for every nonzero }\beta\in(\Lambda^{11}W)^T.
\]

For \(B=\beta+xy\theta\), the unconditional vertical injection gives

\[
\dim H_B^{12}\ge926.
\]

More directly, its raw kernel contains \(x\ker\beta\oplus y\ker\beta\), hence has dimension at least \(928>595\). On the critical injection locus the stronger incoming count gives raw corank at least \(35+926=961\). Thus this **full-root-torus invariant family** misses both the proven raw threshold \(140\) and the prospective raw threshold \(595\), without any premise on \(\theta\).

This conclusion must not be transferred to the larger \(H\)-invariant family. Passing from \(T\) to \(H\) merges root characters, and the earlier complete \(H\)-character census has only 70 positive deficits. Breaking the root-torus symmetry by the existing universal-star coefficients is therefore a concrete necessary change if one pursues this graph under the prospective \(560\) action allowance. No upper bound \(d\le279\), bound for \(e\), or witness in the enlarged family follows from the census.

## New parallel-edge census

The same [character source](graph-root-character-census.cpp), invoked with the `parallel` argument, computes the full root-torus character multiplicities for \(K_6\) with one extra parallel edge. The [saved parallel-edge record](graph-parallel-character-census.json) gives:

| Quantity | Value |
|---|---:|
| Occupied characters | 59,411 |
| Characters with \(\dim Z_\lambda>\dim X_\lambda\) | 84 |
| Deficit-one characters | 82 |
| Deficit-two characters | 2 |
| Sum of positive deficits | 86 |
| \(\dim X_0\) | 169,536 |
| \(\dim Z_0\) | 95,142 |
| Largest complete critical block | 264,678 |

The degree totals are again \(129{,}024{,}480\) and \(64{,}512{,}240\). The complete-block argument from the previous section applies unchanged. All positive deficits are nonzero characters; incoming removal preserves their 86 critical classes; odd parity then gives

\[
d(\beta)\ge87
\]

for every nonzero root-torus invariant coefficient on this graph. Thus every \(B=\beta+xy\theta\) has raw kernel dimension at least \(2(d+1)\ge176>140\), without a critical injection premise. On the critical injection locus, raw corank is at least \(35+174=209\). The graph therefore fails the proven quadratic-star witness criterion.

Under the additional prospective \(R=560\) theorem, this lower bound remains compatible with a witness. The necessary range would be odd \(87\le d\le279\), with \(e\le560-2d\); at \(d=87\), the allowance is \(e\le386\). If the specialized endpoint hypotheses also give \(e\ge32\), the necessary odd range narrows to \(87\le d\le263\). Neither range is an existence statement.

The contact Lefschetz elimination now leaves a zero-character Schur matrix of size \(95{,}142\). Dense storage at four bytes per entry requires about \(33.72\) GiB, exceeding the stated 24 GiB before workspace or other blocks. Consequently even the analytically reduced zero block cannot be handled by an ordinary dense matrix allocation on the local machine. A further exact decomposition, a symbolic rank argument, or a genuinely sparse certificate method is needed before a global upper-bound computation is practicable.

## Reproduction

From the repository root, compile the character counter and write fresh records to temporary files:

```sh
c++ -O2 -std=c++17 research/syk-r-charge-concentration-2/work/graph-root-character-census.cpp -o /tmp/syk-r2-graph-census
/tmp/syk-r2-graph-census > /tmp/syk-r2-cycle-character.json
/tmp/syk-r2-graph-census parallel > /tmp/syk-r2-parallel-character.json
```

The program checks both exact exterior dimension totals and rejects any nonzero partial state escaping the vertex-degree coordinate range. It stores character multiplicities as 64-bit unsigned integers. The JSON output has no stochastic input and no timing-dependent field.
