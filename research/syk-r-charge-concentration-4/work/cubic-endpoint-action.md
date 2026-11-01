# An actual quadratic-action bound at the odd cubic endpoint

Date: 2026-11-01. Status: the hyperplane action theorem, cubic rank bound, and moving rank-one curl incidence below have complete derivations; independent review is pending. The rank bound is an actual realization constraint, with no hypothesis on the endpoint multiplicity. It does not exclude every higher-rank curl relation or settle RC.

The [entry](../ENTRY.md) was reread in full. The accepted hyperplane cone sequence and [lower-gap action theorem](../../syk-r-charge-concentration-3/work/radical-action-stratum.md) are inputs. The stronger cubic strata come from [the actual quotient-incidence theorem](../../syk-r-charge-concentration-3/work/radical-annihilator-incidence.md). No finite physical rank is computed.

## A general odd-endpoint action bridge

Let q be odd, let \(\dim V=2b+q-1\), and let \(C_0\in\Lambda^qV\) have cohomology supported in degrees b through b+q−1. Add an exterior generator z and an arbitrary actual even form \(B\in\Lambda^{q-1}V\):

\[
W=V\oplus\mathbb Cz,\qquad C=C_0+zB.
\]

Write \(H_0=H_{C_0}(V)\), \(H=H_C(W)\), and \(A=H^b\). The cone sequence gives the actual module sequence in each degree k,

\[
0\longrightarrow
z\,\operatorname{coker}\bigl(B:H_0^{k-q}\to H_0^{k-1}\bigr)
\longrightarrow H^k
\longrightarrow
\ker\bigl(B:H_0^k\to H_0^{k+q-1}\bigr)
\longrightarrow0.
\tag{1}
\]

Since \(H_0^{b-1}=0\), projection is an injection

\[
\pi:A\hookrightarrow H_0^b.
\tag{2}
\]

At degree \(k=b+q-1\), the incoming source of the left cokernel in (1) is again \(H_0^{b-1}=0\). Therefore multiplication by z gives an injection

\[
z:H_0^{b+q-2}\hookrightarrow H^{b+q-1}.
\tag{3}
\]

Let \(0\ne a\in A\), and put \(a_0=\pi(a)\ne0\). A cycle representative of a is \(\alpha_0+z\alpha_1\). For every \(D\in\Lambda^{q-2}V\), multiplication by the actual even coefficient zD gives

\[
(zD)a=z(Da_0)
\quad\text{under the injection (3).}
\tag{4}
\]

All incoming boundaries are accounted for by (1); no representative-level injection of the original C-multiplication is assumed. Hence

\[
\boxed{
\operatorname{rank}\bigl(\Lambda^{q-1}W\to H^{b+q-1},\ \Gamma\mapsto\Gamma a\bigr)
\ge
\operatorname{rank}\bigl(\Lambda^{q-2}V\to H_0^{b+q-2},\ D\mapsto Da_0\bigr).
}
\tag{5}
\]

The inequality is supplied by a literal coefficient subspace z\(\Lambda^{q-2}V\), not by freely positioned matrices.

## The cubic endpoint has a growing action rank

Apply (5) with q=3, b=p−1, and \(\dim W=2p+1\). This is the odd predecessor in the [quotient-plane first-failure setup](all-dimension-plane.md). The even component has dimension 2p and bottom degree p−1.

The accepted lower-gap factor theorem gives, for every nonzero \(a_0\in H_0^{p-1}\),

\[
\dim\operatorname{Ann}_V(a_0)\le p-1.
\]

Thus its vector-action rank is at least \(2p-(p-1)=p+1\). Equation (5) proves the actual uniform bound

\[
\boxed{
0\ne a\in H_C^{p-1}(W)
\quad\Longrightarrow\quad
m(a):=\operatorname{rank}\bigl(\Lambda^2W\to H_C^{p+1}(W),\ B'\mapsto B'a\bigr)
\ge p+1.
}
\tag{6}
\]

For a full generic odd C, its even quotient component \(C_0\) is full generic. In a first-failure argument, the required concentration in dimension 2p is already known by minimality. All conditions are simultaneously valid on a nonempty full-coefficient open. The bound imposes no upper bound or parity-minimal hypothesis on \(\dim H_C^{p-1}\).

In particular, for the uncovered first-failure range p at least four, collective quadratic-image ranks one and two are impossible. The previously investigated cyclic inverse-two-form realization is therefore absent for actual generic endpoint classes. A Jacobian-compatible abstract level module would not have supplied (2)–(4), which are the essential additional constraints.

There is also a higher-q consequence of the same bridge. When the even predecessor is bottom-two-degree generated, the accepted stronger rank theorem gives a lower bound q on the right side of (5) whenever \(a_0\) is outside its common even radical \(P_0(C_0)\), and collective faithfulness gives at least one on that radical. Thus, if \(P_0(C_0)=0\), every nonzero odd endpoint class has collective even-action rank at least q. No claim that this removes the higher-q primitive branch is made.

## Stronger cubic floor and retained low strata

For p at least seven, the even predecessor bottom b=p−1 is at least six. The accepted cubic quotient-incidence theorem gives the stronger vector-action floor b+5 on every nonzero \(a_0\). Hence

\[
\boxed{p\ge7:\qquad m(a)\ge p+4\quad(0\ne a\in A).}
\tag{7}
\]

For p at least five, its small-rank strata can also be retained, rather than demanding the later uniform floor. Put b=p−1. On the generic even predecessor open, the vector-action ranks below b+5 satisfy

\[
\begin{array}{c|c}
\text{rank}&\text{upper bound on projective stratum dimension}\\ \hline
b+2&d_0(b)=\dfrac{b(b+2)(5-b)}6,\\[5pt]
b+3&\text{absent},\\[2pt]
b+4&d_2(b)=\dfrac{-b^3-3b^2+40b-18}{6}.
\end{array}
\tag{8}
\]

Here \(d_0(b)<b+2\) and \(d_2(b)<b+4\) for b at least four. The injection (2) and inequality (5) imply that, for every possible actual odd quadratic-action rank m below p+4, its projective stratum in \(\mathbb P(A)\) has dimension strictly less than m. For example, m=b+3 can occur as an odd quadratic rank even though the corresponding even vector rank is absent; it is then contained in the even rank-(b+2) stratum. No new missing-rank assertion is inferred.

This gives the useful exact dichotomy:

\[
\boxed{p\ge5:\quad
\text{each stratum with }m(a)<p+4\text{ has dimension}<m(a),
\quad\text{all other classes have }m(a)\ge p+4.}
\tag{9}
\]

The complete actual B term in C is retained throughout; it only selects the subspace \(A\hookrightarrow H_0^{p-1}\). The rank and dimension estimates hold on that subspace simultaneously.

## Moving rank-one cubic curl sources

Choose three independent generic actual quadratic coefficients \(B_1,B_2,B_3\in\Lambda^2W\). The pure quotient-plane relation space is

\[
K_L^0=
\{(a_1,a_2,a_3)\in A^3:
B_i a_j=B_j a_i\text{ for every }i<j\}.
\tag{10}
\]

A coefficient-rank-one relation has \(a_i=\lambda_i a\) with \(0\ne a\in A\). It exists exactly when the three vectors \(B_i a\) are collinear, including the possibility that they are all zero. For fixed a, each coefficient evaluation is onto its actual m(a)-dimensional image, and the three coefficients vary independently. The rank-at-most-one condition on the resulting m(a)-by-three matrix has exact coefficient codimension

\[
2(m(a)-1).
\tag{11}
\]

Let \(r_A=\dim A\). Combining (6) with projective incidence over the moving a gives

\[
\boxed{r_A\le2p
\quad\Longrightarrow\quad
K_L^0\text{ contains no nonzero coefficient-rank-one tensor generically}.}
\tag{12}
\]

Indeed the incidence has parameter dimension at most \(r_A-1<2p\), whereas (11) is at least 2p.

For p at least five, (9) strengthens the criterion:

\[
\boxed{r_A\le2p+6
\quad\Longrightarrow\quad
K_L^0\text{ contains no nonzero coefficient-rank-one tensor generically}.}
\tag{13}
\]

The low-m strata have dimension less than m, which is at most \(2(m-1)\) because m is at least two. The other strata have coefficient codimension at least \(2(p+3)=2p+6\), strictly larger than \(\dim\mathbb P(A)\). Thus every stratum has a proper coefficient-incidence image. This proof retains moving source vectors and does not substitute an expected general position of the three multiplier images.

## What the bound does and does not close

The unconditional actual gain in the first-failure setting is (6), strengthened by (7)–(9). It excludes the entire low collective-quadratic-image realization that an abstract cyclic-module model would permit.

The curl criteria (12)–(13) concern coefficient-rank-one relation tensors. Rank-two and rank-three curl tensors remain. Even after a pure quotient-plane relation is found, the actual ambient class must satisfy the retained third correction from [the plane transfer](all-dimension-plane.md). The free quadratic and cubic coefficients do not license dropping the transferred primitive terms. No all-dimension cubic RC conclusion is asserted.
