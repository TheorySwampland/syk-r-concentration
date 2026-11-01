# The unavoidable quotient divisor and the actual endpoint sheaf

Date: 2026-11-01. Status: the quotient-divisor theorem and the corrected determinant formula below have complete derivations; independent mathematical review is pending. They do not prove or refute generic RC. No finite parameter enumeration or numerical rank calculation is used.

The [entry](../ENTRY.md) was read in full. The exact target is the [specified RC proposition](../input/39-syk-r-charge-concentration.md). The preceding unit's [first-failure theorem](../../syk-r-charge-concentration-3/work/all-dimension-cartan-obstruction.md) is an accepted input only for the final first-failure application. The quotient-divisor theorem itself applies to every coefficient, with no genericity assumption.

## A tied quotient complex cannot be exact in every direction

Let q be odd, let N be even with N at least q+1, and put

\[
m=N-1=2b+q,\qquad q=2s+1,\qquad b\ge0.
\]

On P=\(\mathbb P(V)\), with \(\dim V=N\), let Q be the universal quotient bundle:

\[
0\longrightarrow\mathcal O_P(-1)\longrightarrow V\otimes\mathcal O_P
\longrightarrow Q\longrightarrow0.
\tag{1}
\]

For any fixed \(C\in\Lambda^qV\), quotient projection gives a section \(\bar C\in H^0(P,\Lambda^qQ)\). Its multiplication complex in the residue of b is

\[
\mathcal K_C:\quad\cdots\longrightarrow\Lambda^{b-q}Q
\xrightarrow{\bar C}\Lambda^bQ
\xrightarrow{\bar C}\Lambda^{b+q}Q
\xrightarrow{\bar C}\Lambda^{b+2q}Q\longrightarrow\cdots,
\tag{2}
\]

with zero terms outside degrees 0 through m. At the line \(\ell\subset V\), its fiber is exactly the tied, zero-index residue complex for \(C\bmod\ell\in\Lambda^q(V/\ell)\).

Orient its virtual class so that the degree-b term has positive sign:

\[
\mathsf K=\sum_{j\in\mathbb Z}(-1)^j[\Lambda^{b+jq}Q].
\tag{3}
\]

Only finitely many summands are nonzero. Pairing degree k with m-k gives \(\operatorname{rank}\mathsf K=0\). Nevertheless, if \(H=c_1(\mathcal O_P(1))\), then

\[
\boxed{c_1(\mathsf K)=-D_{N,q}H,\qquad D_{N,q}>0,}
\tag{4}
\]

where

\[
D_{N,q}=\sum_{j\in\mathbb Z}(-1)^j
\binom{N-2}{b+q-1+jq}
=\left|\chi_{\,b-1\bmod q}(N-2,q)\right|.
\tag{5}
\]

Exterior powers and binomial coefficients outside their ranges are zero throughout.

To compute (4), the splitting principle gives

\[
c_1(\Lambda^kQ)=\binom{m-1}{k-1}H.
\]

Substitution in (3), followed by shifting j by one, gives precisely minus the sum in (5).

Here is a direct positivity argument, including the lowest ambient dimension. Define

\[
g_t(k)=\sum_{j\in\mathbb Z}(-1)^j\binom{2t}{t+k+jq}.
\]

Binomial symmetry gives \(g_t(-k)=g_t(k)\), and shifting j gives \(g_t(k+q)=-g_t(k)\). Pascal's identity twice therefore gives the following recurrence on \(0\le k\le s\):

\[
\begin{aligned}
g_{t+1}(0)&=2g_t(0)+2g_t(1),\\
g_{t+1}(k)&=g_t(k-1)+2g_t(k)+g_t(k+1) &&(1\le k<s),\\
g_{t+1}(s)&=g_t(s-1)+g_t(s).
\end{aligned}
\tag{6}
\]

Its initial vector is \((1,0,\ldots,0)\), and every coefficient in the recurrence is nonnegative. The path from 0 to s followed by holding at s proves \(g_t(s)>0\) whenever \(t\ge s\). Since \(N-2=2(b+s)\), the sum in (5) is \(g_{b+s}(s)>0\). Its absolute-index interpretation follows by comparing the residue representatives; no concentration assumption enters this argument.

Let \(Z_C\subset P\) be the locus where the fiber of (2) has nonzero cohomology. It is closed by the finite rank conditions.

**Quotient-divisor theorem.** For every C, \(Z_C\) meets every projective line in P. In particular, either \(Z_C=P\), or \(Z_C\) has a codimension-one component.

Indeed, if a projective line avoided \(Z_C\), the restriction of (2) to that line would be an exact complex of vector bundles. Its determinant line would be trivial. Formula (4) instead makes that determinant line \(\mathcal O_{\mathbb P^1}(-D_{N,q})\), a contradiction. A proper closed subset of codimension at least two in projective space admits a disjoint projective line, proving the second assertion.

Equivalently, if (2) is generically acyclic, its canonical acyclic determinant trivialization gives a rational section of \(\mathcal O_P(D_{N,q})\) whose divisor is supported on \(Z_C\) and has degree \(D_{N,q}\). In general this is a **signed divisor**: jumps at different cohomological positions can give zeros or poles. No effective divisor of exactly that degree is asserted without controlling those other positions.

This is an obstruction to demanding acyclicity of the tied residue in every quotient direction. It is compatible with RC, which leaves that residue free in each odd-dimensional quotient. It also does not say that the quotient has off-window cohomology at any point.

## The first-failure endpoint bundle retains a divisor correction

Now assume the accepted first-failure setup for the original all-dimension problem:

\[
N=2p+q+1,\qquad p\ge q+1,
\qquad A=H_C^p,
\tag{7}
\]

where C is full generic and RC holds in every smaller dimension. Apply (2) with b=p. For a generic quotient line, predecessor concentration says that its only cohomology in this residue is in degrees p and p+q. Let r be their common generic dimension. Write \(\mathcal H_j\) for the actual cohomology sheaf of (2), with j=0 at physical degree p. Thus only \(\mathcal H_0\) and \(\mathcal H_1\) can have positive rank.

Put

\[
F=(\mathcal H_0/\operatorname{tors}\mathcal H_0)^{**},
\qquad \operatorname{rank}F=r,
\qquad c_1(F)=aH.
\tag{8}
\]

These are sheaf cohomology and reflexive hulls; their fibers must not automatically be identified with the fiber cohomology at rank-jump points.

Top-wedge duality of the entire complex gives

\[
(\mathcal H_1/\operatorname{tors}\mathcal H_1)^{**}
\simeq F^*\otimes\mathcal O_P(1),
\tag{9}
\]

up to the harmless constant line \(\det V\). To see the assertion at the level needed for determinants, localize at a codimension-one point. Over that discrete valuation ring, split the free complex into free one-term cohomology pieces and elementary two-term complexes. Duality pairs the free pieces in degrees 0 and 1. Their pairing is valued in \(\det Q=\det V\otimes\mathcal O_P(1)\). Hence (9) holds in codimension one and extends to the reflexive hulls.

For each j, let \(T_j\) be the torsion subsheaf of \(\mathcal H_j\), and let \(\delta_j\) be the degree of its codimension-one cycle, namely the sum of its generic lengths along prime divisors times the degrees of those divisors. Torsion supported in codimension at least two contributes zero. Set

\[
\Delta=\sum_j(-1)^{j+1}\delta_j.
\tag{10}
\]

The determinant identity for the actual complex is then

\[
\boxed{2a=r-D_{N,q}+\Delta.}
\tag{11}
\]

Indeed its two free cohomology contributions give

\[
c_1(F)-c_1(F^*\otimes\mathcal O(1))=(2a-r)H,
\]

while its torsion contributions give \(\sum_j(-1)^j\delta_jH=-\Delta H\). Equating their sum with (4) proves (11). The signed correction is part of the actual quotient complex, rather than an optional compactification choice.

If every cohomology sheaf outside the two endpoint positions vanishes in codimension one, the lower endpoint has no codimension-one torsion. One way to check this is the same discrete-valuation decomposition: selfduality pairs torsion in position j with torsion in position \(2-j\), so torsion in position 0 would require torsion in position 2. Only the self-paired torsion in position 1 remains. In this case

\[
\Delta=\delta_1\ge0.
\tag{12}
\]

The next section proves that this condition actually follows in the first-failure setup. Even then the correction need not vanish. When r=0, equation (11) forces \(\Delta=D_{N,q}\). Thus the generically acyclic case of the quotient-divisor theorem is already an instance where dropping endpoint torsion gives a false determinant equation.

## A general line gives an actual linear pencil

Choose a general two-plane L in V and a complement W, so \(\dim W=N-2\). On \(\mathbb P(L)\subset P\), the quotient bundle splits as

\[
Q|_{\mathbb P(L)}\simeq W\otimes\mathcal O\oplus\mathcal O(1).
\tag{12a}
\]

Writing a basis of L as x,y, decompose the actual coefficient as

\[
C=C_0+xB_0+yB_1+xyE,
\qquad C_0\in\Lambda^qW,\quad B_i\in\Lambda^{q-1}W.
\tag{12b}
\]

For full generic C and general L, \(C_0\) is a concentrated coefficient on W. The xy term vanishes in every quotient by a line in L. After choosing homogeneous coordinates s,t on \(\mathbb P(L)\), the remaining differential is the cone of the **actual** even multiplier pencil \(sB_0+tB_1\) on the fixed \(C_0\)-complex, with the new exterior generator valued in \(\mathcal O(1)\).

Choose a vector-space contraction of the fixed \(C_0\)-complex onto its cohomology and tensor it with the two bundles in (12a). The perturbation contains the new exterior generator, so every term with two perturbations vanishes. Consequently this transfer is exact globally on the projective line and retains the actual incoming boundaries.

Predecessor concentration gives

\[
\operatorname{supp}H_{C_0}\subseteq[p,p+q-1],\qquad
U=H_{C_0}^p,\qquad \dim U=D_{N,q}.
\]

Thus the entire residue complex (2), restricted to this line, is homotopy equivalent to

\[
\boxed{M(s,t):U\otimes\mathcal O
\longrightarrow U^*\otimes\mathcal O(1),\qquad
M(s,t)=s\overline B_0+t\overline B_1.}
\tag{12c}
\]

The two terms are in physical degrees p and p+q. The pencil is \((-1)^p\)-symmetric under top-wedge pairing. Its entries are not independent variables: both maps are the actual even exterior action on the same \(H_{C_0}\).

In particular, every point of this general projective line has no quotient cohomology outside those two endpoints in the indicated residue. The off-endpoint bad-quotient locus therefore has codimension at least two; a divisor would meet every projective line. This proves the premise of (12), so in the first-failure setup

\[
\Delta=\delta:=\delta_1\ge0.
\tag{12d}
\]

Choose the line generally enough also to avoid the codimension-at-least-two singular and embedded-support loci of the finitely many cohomology sheaves. Along its remaining divisor intersections, the local elementary-complex decomposition over a discrete valuation ring shows that restriction commutes with the relevant kernel and free cohomology. Hence

\[
F|_{\mathbb P(L)}\simeq\ker M(s,t).
\tag{12e}
\]

The kernel is a subbundle of \(U\otimes\mathcal O\). By the splitting theorem for bundles on the projective line, write

\[
F|_{\mathbb P(L)}\simeq\bigoplus_{i=1}^{r}\mathcal O(-a_i),
\qquad a_i\ge0.
\tag{12f}
\]

Nonnegativity follows directly from the embedding in a trivial bundle: a positive-degree line summand has no nonzero map to \(\mathcal O\). In particular, \(a=-\sum_i a_i\). Equation (11) now strengthens to

\[
\boxed{\delta=D_{N,q}-r-2\sum_{i=1}^{r}a_i,
\qquad 0\le\delta\le D_{N,q}-r.}
\tag{12g}
\]

This gives an actual sign and upper bound for the divisor correction, without a stability hypothesis. It also retains the obstruction to sections: from (12c),

\[
H^0(\mathbb P(L),F|_{\mathbb P(L)})
=\ker\overline B_0\cap\ker\overline B_1\subseteq U,
\tag{12h}
\]

and its dimension is the number of zero indices \(a_i\). The positive indices account for moving polynomial pencil kernels, while zero indices are actual constant common-kernel vectors.

## Actual global sections and a rank-one criterion

Every ambient degree-p cycle projects to a global section of \(\mathcal H_0\); an ambient boundary projects to a boundary. Composition with (8) therefore supplies a natural map

\[
A\longrightarrow H^0(P,F).
\tag{13}
\]

This map is injective. At a generic quotient line \(\ell\), write \(C=Y+\ell B\). The actual hyperplane cohomology sequence has kernel of the projection \(H_C^p\to H_Y^p\) coming from a quotient of \(H_Y^{p-1}\). Predecessor concentration gives \(H_Y^{p-1}=0\), hence this projection is injective. A nonzero class in A therefore gives a section nonzero at the generic point, which cannot be killed by passing to the torsionfree quotient or its reflexive hull.

In particular,

\[
\boxed{\dim A\le r,\qquad A\ne0\Longrightarrow H^0(P,F)\ne0.}
\tag{14}
\]

There is also the predecessor bound

\[
r\le D_{N,q}.
\tag{15}
\]

To prove it, extend a concentrated coefficient in even dimension N−2 by one unused exterior generator. Its cohomology in degree p is exactly the degree-p cohomology in dimension N−2, whose dimension is \(D_{N,q}\) by duality and the Euler index. Upper semicontinuity gives (15) for the full generic odd-dimensional quotient coefficient. No assertion that a particular even multiplier has maximal rank is used.

The tempting argument that (15) alone makes F have nonpositive degree omits \(\Delta\) from (11). The actual pencil argument (12c) does establish nonpositive degree, and more precisely nonpositive splitting on a general line. It still allows zero summands; a negative average slope alone does not prohibit a section of a higher-rank sheaf. Restricting (13) to such a general line gives the concrete bound

\[
\boxed{\dim H_C^p\le
\dim(\ker\overline B_0\cap\ker\overline B_1)
=\#\{i:a_i=0\}.}
\tag{15a}
\]

There is a precise conclusion when r=1. A rank-one reflexive sheaf on projective space is a line bundle, so

\[
F\simeq\mathcal O_P(a),\qquad
a=\frac{1-D_{N,q}+\Delta}{2}.
\]

Consequently

\[
\boxed{r=1,\quad \Delta<D_{N,q}-1
\quad\Longrightarrow\quad H_C^p=0.}
\tag{16}
\]

Combining with (12g), a rank-one quotient endpoint supporting a first failure must satisfy the **equality** \(\delta=D_{N,q}-1\), and its general actual pencil must have a constant kernel. More generally, if \(\dim A=r>0\), the determinant of the generically injective map \(A\otimes\mathcal O_P\to F\) is a nonzero section of \(\det F\), so \(a\ge0\). The opposite inequality from (12g) forces \(a=0\), and therefore

\[
\boxed{\dim H_C^p=r>0\quad\Longrightarrow\quad
\delta=D_{N,q}-r,\qquad a_i=0\text{ for every }i.}
\tag{17}
\]

In this saturated case the global map \(A\otimes\mathcal O_P\to F\) has a nonzero constant determinant and is an isomorphism in codimension one. Both sheaves are reflexive, so \(F\simeq A\otimes\mathcal O_P\).

Formulae (11)–(17) are a corrected geometric interface, not a completed vanishing argument. In particular, the full actual coefficient also has the xyE term in (12b); it disappears from line quotients but can affect the ambient cohomology. A common pencil kernel is only a necessary condition for an ambient defect.

There is an inherited restriction stronger than (16) for the original first-failure problem. The preceding [cohomological-column theorem](../../syk-r-charge-concentration-3/work/cohomological-column.md) proves that the degree-(q−2) exterior action is collectively faithful on the bottom of a concentrated, bottom-two-degree-generated even-dimensional module. Such generation is available for the generic predecessor by the accepted [generator-gap theorem](../../syk-r-charge-concentration-3/work/generic-generator-gap.md). If the generic even multiplier B has radical dimension at most one, one actual degree-(q−2) multiplier injects that radical, and the exact common-variable extension supplies an RC witness in the next even dimension. Here that radical dimension is precisely r. Consequently a genuine first failure already requires

\[
\boxed{r\ge2.}
\tag{18}
\]

The rank-one discussion is retained as a transparent check of the divisor correction and as a pointwise geometric criterion. It is not presented as an uncovered first-failure branch. The unresolved new-line interface is the constant common kernel in (15a) for larger endpoint rank, together with the actual xyE correction.

## Route disposition

The quotient family has an unavoidable codimension-one phenomenon even when its generic tied complex is acyclic. It is therefore unsafe to promote generic hyperplane exactness to all-direction acyclicity or to discard torsion when computing the endpoint sheaf's determinant.

Two separate structural-family investigations from this branch are recorded in [the sharp original-support Morse obstruction](morse-route.md) and [the pure-bidegree obstruction](cartan-form.md). They constrain prospective witness constructions and do not establish generic failure.

An attempted arithmetic determinant route was stopped after locating the stronger pre-existing [generic defect divisibility theorem](../../syk-r-charge-concentration-2/work/generic-defect-divisibility.md). Its all-dimension divisor is retained as an input; no arithmetic bound is claimed as new here.

The remaining positive geometric question is now specific: exclude the constant common kernel of the actual even multiplier pencil, or control how the omitted xyE term acts on its surviving classes. The divisor and the nonnegative kernel indices give an exact account of the general-line geometry. They do not yet eliminate its zero indices.
