# Quadratic universal cubic cycle exactness

The support-range gluing assertion passes an exhaustive weight calculation for cubic forms in coefficient degree two at \(N=p+5\), for every exterior degree \(p\ge0\). All 15 possible reduced weight complexes are exact over \(\mathbb F_{1000003}\); consequently they are exact over characteristic zero. This includes \(p=4,5\) and the zero-weight \(p=6,N=11\) strand, whose matching-complex \(H^1\) vanishes. The calculation does not address coefficient degree three or higher, other odd interaction degrees, or generic cohomology beyond this polynomial degree bound.

The independently developed [Veronese bridge](../work/veronese-bridge.md), presently submitted for fresh review, gives the stronger general support-range vanishing \(\mathcal H_{d,p}=0\) for odd \(q\) whenever \(d\le N-p-q\), through its matching-complex identification and Raicu's Theorem 2.2. The calculation below is a separate finite cross-check of its quadratic cubic specialization. It proves no new RC parameter; cubic RC in every dimension is already part of the accepted upstream scope.

## Statement

Let \(V=\mathbb C^{p+5}\), let \(R=\mathbb C[c_I:|I|=3]\), and put \(\mathcal C=\sum_Ic_Ie_I\). The following sequence is exact at its middle term for every integer \(p\ge0\):

\[
R_1\otimes\Lambda^{p-3}V
\xrightarrow{\mathcal C\wedge}
R_2\otimes\Lambda^pV
\xrightarrow{\mathcal C\wedge}
R_3\otimes\Lambda^{p+3}V.
\]

Here a negative exterior power is zero. Thus every homogeneous quadratic universal cycle \(T(\mathcal C)\in\Lambda^pV\) has the form \(\mathcal C\wedge\beta(\mathcal C)\), where \(\beta\) is homogeneous linear in the coefficients.

## Weight reduction

Give the polynomial/exterior basis the multigrading

\[
\deg c_I=-\mathbf1_I,\qquad \deg e_i=\mathbf1_i.
\]

The differential preserves this weight. In the middle term, a weight coordinate belongs to \(\{-2,-1,0,1\}\). Let \(a,b,c,z\) count the coordinates of weights \(1,-1,-2,0\), respectively. Since \(a-b-2c=p-6\) and \(a+b+c+z=p+5\),

\[
a=p-6+b+2c,\qquad z=11-2b-3c.
\]

A middle basis element exists exactly when

\[
b,c\ge0,\quad b+2c\le6,\quad 2b+3c\le11,\quad a\ge0.
\]

Necessity of \(b+2c\le6\) follows from the total coefficient incidence count. For sufficiency, set \(t=6-b-2c\). The inequalities imply \(b+c\le5\), hence \(z-t=5-b-c\ge0\). Select \(t\) zero-weight vertices as residual exterior support, place each of the \(c\) weight-\(-2\) vertices in both coefficient triples, and partition the remaining \(b+t=6-2c\) selected vertices equally between the two triples. Adjoin the \(a\) positive vertices to the exterior support.

Every positive vertex lies in the exterior support and in no coefficient factor at every coefficient degree of the fixed-weight complex. Deleting all positive vertices therefore identifies the strand, up to its determinant line and a common differential sign \((-1)^{3a}\), with a complex on

\[
n=11-b-2c\le11
\]

vertices. This reduced complex depends only on \((b,c)\). There are 15 types. Every type occurs once \(p\ge6\); \(p=4\) uses 13 types and \(p=5\) uses 14. Smaller \(p\) use further subsets. Permuting coordinates identifies all weights with the same type.

## Matrix construction

The reduced weight is \((-2)^c(-1)^b0^z\). For a coefficient monomial \(M=\prod_{r=1}^s c_{I_r}\), the exterior support is uniquely determined by

\[
\mathbf1_K=w+\sum_{r=1}^s\mathbf1_{I_r}.
\]

The monomial defines a basis element precisely when every coordinate on the right is 0 or 1. The source and middle bases enumerate all coefficient monomials of degrees one and two with this property. In every middle basis element, the exterior complement has size five. Thus all nonzero outgoing entries are obtained by adjoining each of its ten triples, using the usual ascending-basis wedge sign. Rows are indexed by the resulting degree-three coefficient monomial; it already determines the exterior support. Rows absent from this construction are identically zero and do not affect rank.

Repeated coefficient factors have no factorial or derivative multiplicity: multiplication by \(\mathcal C\) contributes each coefficient variable once. A weight-\(-2\) vertex can occur three times in a target monomial, in which case it belongs to the target exterior support; the generator allows this case.

The code verifies \(D_{\mathrm{out}}D_{\mathrm{in}}=0\) over the integers for every type. It computes both ranks by sparse Gaussian elimination modulo the prime \(1000003\), whose primality was checked by trial division. Matrix entries are integers, so each rational rank is at least its modular rank. Since the two rational ranks sum to at most the middle dimension and the modular ranks already sum to that dimension, characteristic-zero exactness follows.

## Rank table

| \(b\) | \(c\) | Reduced \(n\) | Source dimension | Middle dimension | Target nonzero row count | Incoming rank | Outgoing rank |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 11 | 165 | 4620 | 15400 | 164 | 4456 |
| 1 | 0 | 10 | 36 | 1638 | 6300 | 36 | 1602 |
| 2 | 0 | 9 | 7 | 581 | 2590 | 7 | 574 |
| 3 | 0 | 8 | 1 | 206 | 1075 | 1 | 205 |
| 4 | 0 | 7 | 0 | 72 | 450 | 0 | 72 |
| 5 | 0 | 6 | 0 | 25 | 190 | 0 | 25 |
| 0 | 1 | 9 | 0 | 210 | 1260 | 0 | 210 |
| 1 | 1 | 8 | 0 | 75 | 480 | 0 | 75 |
| 2 | 1 | 7 | 0 | 27 | 189 | 0 | 27 |
| 3 | 1 | 6 | 0 | 9 | 73 | 0 | 9 |
| 4 | 1 | 5 | 0 | 3 | 30 | 0 | 3 |
| 0 | 2 | 7 | 0 | 10 | 80 | 0 | 10 |
| 1 | 2 | 6 | 0 | 4 | 34 | 0 | 4 |
| 2 | 2 | 5 | 0 | 1 | 10 | 0 | 1 |
| 0 | 3 | 5 | 0 | 1 | 10 | 0 | 1 |

Every row has middle dimension equal to the sum of its two ranks.

## Reproduction and review

The matrix generator and exact finite-field elimination are in [quadratic-check.py](../work/quadratic-check.py); the complete recorded rank data are in [quadratic-check.json](../work/quadratic-check.json). From the repository root, run:

```sh
uv run research/syk-r-charge-concentration/work/quadratic-check.py --output research/syk-r-charge-concentration/work/quadratic-check.json
```

The original run used separate zero-weight and nonzero-weight invocations, preserving their output in [quadratic-check-zero.json](../work/quadratic-check-zero.json) and [quadratic-check-nonzero.json](../work/quadratic-check-nonzero.json). Each matrix was computed once. An independent agent reviewed the weight stabilization, the matrix basis coverage, polynomial multiplicities, wedge signs, and the characteristic-zero rank implication without finding an issue.
