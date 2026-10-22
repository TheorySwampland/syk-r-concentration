# Contraction rigidity for a lower-regular exterior coefficient

Date: 2026-10-22. Author: Lacia research team.

Status: complete direct derivation, not independently reviewed. This note proves a scalar-centroid theorem and two obstructions to compressing the critical kernel into a smaller physical space. It proves no bound on the critical kernel dimension or on zero-product incidence.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, coefficient matrix, numerical rank, or orbit classification was used.

## Setup

Let \(q\ge5\) be odd, let \(W=\mathbb C^{3q}\), and let \(0\ne\beta\in\Lambda^qW\). Assume that both maps

\[
W^*\longrightarrow\Lambda^{q-1}W,
\qquad \xi\longmapsto\iota_\xi\beta,
\tag{1}
\]

\[
m_\beta:\Lambda^{q-1}W\longrightarrow\Lambda^{2q-1}W
\tag{2}
\]

are injective. Condition (1) is concision. Condition (2) implies the full lower gap: multiplication by \(\beta\) is injective on every \(\Lambda^jW\), \(0\le j<q\).

Indeed, every nonzero homogeneous \(u\in\Lambda^jW\) can be multiplied nontrivially to any degree between \(j\) and \(\dim W\). To see this, choose a nonzero coordinate coefficient \(u_I\) and a disjoint coordinate set \(J\) of the required complementary size. The coefficient of \(e_{I\cup J}\) in \(u e_J\) is \(\pm u_I\). Thus a nonzero lower-degree annihilator of \(\beta\) would yield a nonzero annihilator in degree \(q-1\), contradicting (2).

For the intended application, a globally maximal-rank coefficient with the lower gap has a square-zero middle kernel. Its concision is already established in the [zero-product note](uniform-wall-zero-product.md#square-zero-refinement). The results below do not themselves require a square-zero middle kernel.

## Scalar centroid

Regard \(\beta\) as an alternating \(q\)-linear form on \(V=W^*\). Define its centroid by

\[
C(\beta)=\left\{R\in\operatorname{End}(V):
\beta(R\xi_1,\xi_2,\ldots,\xi_q)
=\beta(\xi_1,R\xi_2,\ldots,\xi_q)
=\cdots
=\beta(\xi_1,\ldots,R\xi_q)
\right\}.
\tag{3}
\]

**Proposition.** Under (1) and (2),

\[
\boxed{C(\beta)=\mathbb C I_V.}
\tag{4}
\]

**Proof.** We first show that the centroid is a commutative unital algebra. For \(R,S\in C(\beta)\), moving operators through three argument slots gives

\[
\begin{aligned}
\beta(RSx,y,z,\ldots)
&=\beta(Sx,Ry,z,\ldots)\\
&=\beta(x,Ry,Sz,\ldots)\\
&=\beta(Rx,y,Sz,\ldots)\\
&=\beta(SRx,y,z,\ldots).
\end{aligned}
\]

Concision gives \(RS=SR\). Moving the two operators between any pair of slots now shows that \(RS\) is also in the centroid. Linearity and the presence of the identity are immediate.

We next exclude a nonzero square-zero element \(N\in C(\beta)\). Write \(r=\operatorname{rank}N\), and choose a basis of \(V\) with

\[
Nx_i=y_i,\qquad Ny_i=Nz_j=0,
\qquad 1\le i\le r,\quad 1\le j\le 3q-2r.
\]

Let \(X,Y,Z\subset W\) be the spans of the respective dual basis vectors. Thus

\[
\dim X=\dim Y=r,\qquad \dim Z=3q-2r.
\]

If an argument belongs to \(\operatorname{im}N\) and another belongs to \(\ker N\), slot transfer makes the value of \(\beta\) zero. Therefore

\[
\beta=\beta_0+\sum_{i=1}^r y_i^*\gamma_i,
\qquad
\beta_0\in\Lambda^q(X\oplus Z),
\quad \gamma_i\in\Lambda^{q-1}X.
\tag{5}
\]

Also, the form

\[
(v_1,\ldots,v_q)\longmapsto\beta(Nv_1,v_2,\ldots,v_q)
\]

descends to a nonzero alternating \(q\)-form on \(V/\ker N\). Descent and alternation follow by transferring \(N\) between slots. Nonvanishing follows from \(N\ne0\) and concision. Hence

\[
q\le r\le\left\lfloor\frac{3q}{2}\right\rfloor.
\tag{6}
\]

All possibilities in (6) contradict (2), as follows.

* If \(r\ge q+2\), every \(\alpha\in\Lambda^{q-1}X\) annihilates both terms of (5). For the \(Y\)-term, its product with \(\alpha\) has \(X\)-degree \(2q-2>r\). For \(\beta_0\), the product has degree \(2q-1\) inside \(X\oplus Z\), whose dimension is \(3q-r\le2q-2\). Nonzero choices of \(\alpha\) exist.
* If \(r=q+1\), the \(Y\)-term again annihilates \(\Lambda^{q-1}X\), since \(2q-2>q+1\). Multiplication by \(\beta_0\) maps this space into \(\Lambda^{2q-1}(X\oplus Z)\), of dimension one. Its source has dimension \(\binom{q+1}{2}>1\), so a nonzero kernel exists.
* If \(r=q\), use the subspace \(D=\Lambda^{q-2}X\wedge Z\subset\Lambda^{q-1}W\). The \(Y\)-term annihilates \(D\), since the product has \(X\)-degree \(2q-3>q\). The remaining multiplication map has source dimension \(q\binom q2>2q\), while its image lies in \(\Lambda^{2q-1}(X\oplus Z)\), of dimension \(2q\). Again a nonzero kernel exists.

Thus the centroid contains no nonzero square-zero element. It consequently contains no nonzero nilpotent element: if \(R^m=0\) and \(R^{m-1}\ne0\), with \(m\ge2\), then \(R^{m-1}\) is a nonzero square-zero centroid element.

It remains to exclude a nontrivial idempotent. Such an idempotent splits \(V\) into two nonzero eigenspaces. Slot transfer kills every mixed component of \(\beta\), giving a dual decomposition

\[
W=W_1\oplus W_2,
\qquad \beta=\beta_1+\beta_2,
\qquad \beta_i\in\Lambda^qW_i.
\tag{7}
\]

Concision implies \(\beta_i\ne0\), so \(d_i=\dim W_i\ge q\), with \(d_1+d_2=3q\). Put

\[
p_i=\left\lfloor\frac{d_i-q}{2}\right\rfloor+1.
\]

The strict inequality \(p_i>(d_i-q)/2\) implies

\[
\binom{d_i}{p_i}>\binom{d_i}{p_i+q},
\tag{8}
\]

where the right side is zero when its lower index exceeds \(d_i\). For the remaining case, use binomial symmetry and strict increase below the middle degree: \(d_i-p_i-q<p_i\le d_i/2\).

Consequently there is a nonzero \(u_i\in\Lambda^{p_i}W_i\) satisfying \(u_i\beta_i=0\). The product \(u_1u_2\) is nonzero because the two factors belong to complementary exterior factors, and (7) gives \(u_1u_2\beta=0\). Since \(q\) is odd,

\[
p_1+p_2=\frac{q+3}{2}\le q-1.
\tag{9}
\]

This contradicts the lower gap deduced from (2).

Finally, elementary primary decomposition of a linear operator finishes the argument without any classification of forms or orbits. For \(R\in C(\beta)\), its nilpotent Jordan part is a polynomial in \(R\); the preceding exclusion makes that part zero. If this semisimple \(R\) had more than one eigenvalue, interpolation would give a nontrivial idempotent polynomial in \(R\), also excluded. Hence every \(R\) is scalar. \(\square\)

## First-contraction rigidity

Write

\[
D_\beta=\operatorname{span}\{\iota_\xi\beta:\xi\in W^*\}
\subset\Lambda^{q-1}W.
\]

**Corollary.** For any \(a\in\Lambda^qW\),

\[
\boxed{
\iota_\xi a\in D_\beta\text{ for every }\xi\in W^*
\quad\Longrightarrow\quad a\in\mathbb C\beta.
}
\tag{10}
\]

**Proof.** By concision, the assumed inclusion defines a unique \(R\in\operatorname{End}(W^*)\) with

\[
\iota_\xi a=\iota_{R\xi}\beta.
\]

Alternation of \(a\) permits moving \(R\) between any slots of \(\beta\), so \(R\in C(\beta)\). Proposition (4) gives \(R=cI\), and hence \(a=c\beta\). \(\square\)

In particular, the Grassmannian map

\[
J:\mathbb P(\Lambda^qW)\dashrightarrow
\operatorname{Gr}(3q,\Lambda^{q-1}W),
\qquad [\beta]\longmapsto D_\beta
\tag{11}
\]

has injective differential at every coefficient satisfying (1) and (2). Its differential sends the vector \(\iota_\xi\beta\) to the class of \(\iota_\xi a\) modulo \(D_\beta\). Equation (10) says that its only affine kernel direction is the scalar direction \(\mathbb C\beta\).

This is a rigidity statement for the first-contraction space, not a dimension bound for the critical kernel. In fact, if \(K=\operatorname{Ann}_q(\beta)\), then (10) gives an injection

\[
K/\mathbb C\beta\hookrightarrow
\operatorname{Hom}\bigl(W^*,\Lambda^{q-1}W/D_\beta\bigr).
\tag{12}
\]

The target in (12) is large. A nontrivial critical-kernel direction necessarily moves the contraction space; it cannot be represented merely by an endomorphism of the fixed \(3q\)-dimensional space \(D_\beta\).

## Lower-degree multiplication rigidity

There is a separate obstruction requiring only the lower gap. Let \(q\ge3\), let \(1\le p\le q-2\), and suppose that \(a\in\Lambda^qW\) and \(L_p\in\operatorname{End}(\Lambda^pW)\) satisfy

\[
a x=\beta L_p x\qquad\text{for every }x\in\Lambda^pW.
\tag{13}
\]

Then

\[
\boxed{a=c\beta,\qquad L_p=cI.}
\tag{14}
\]

To prove this, take decomposable \(x\) spanning a \(p\)-plane \(P\subset W\). For every \(w\in P\), wedging (13) with \(w\) gives \(\beta(L_px)w=0\). The lower gap in degree \(p+1\) implies \((L_px)w=0\). A \(p\)-form annihilated by every vector of \(P\) is a scalar multiple of its volume form, so \(L_p\) preserves every decomposable line.

It is therefore diagonal in a coordinate wedge basis. If two coordinate \(p\)-subsets differ in one element, the sum of their wedge vectors, with the appropriate sign, is decomposable. Its preserved line forces their two eigenvalues to coincide. Connectivity under such one-element replacements gives \(L_p=cI\). Now (13) says \((a-c\beta)\Lambda^pW=0\), which forces \(a=c\beta\) by the nonzero-product observation following (2).

For \(p=1\), this rules out the natural intertwiner \(a w=\beta Lw\) on \(W\). The proof stops precisely at \(p=q-1\), where it would require injectivity in degree \(q\), and the critical kernel is present.

## Kernel leaf and orbit direction

The map \(J\) in (11) must be distinguished from the middle-kernel map

\[
\kappa:\mathcal O\longrightarrow\operatorname{Gr}(k,\Lambda^qW),
\qquad \alpha\longmapsto K_\alpha,
\tag{15}
\]

where \(\mathcal O\) is the globally maximal-rank open and \(k\) is its constant kernel dimension. Use the accepted square-zero property \(K_\beta^2=0\) on this open. Its fiber is exactly

\[
\kappa^{-1}(K_\beta)=K_\beta\cap\mathcal O.
\tag{16}
\]

If \(K_\alpha=K_\beta\), then \(\alpha\in K_\alpha=K_\beta\). Conversely, \(\alpha\in K_\beta\) and square-zero imply \(K_\beta\subseteq K_\alpha\), and equality follows on \(\mathcal O\).

The [local kernel graph](critical-kernel-route.md#exact-local-identity) also gives

\[
d\kappa_\beta(v)(a)=S_a[v],
\qquad a\in K_\beta,
\tag{17}
\]

where \(S_a\) is the accepted quotient operator defined by \(\beta S_a[x]=a x\). Since \(S_\beta=I\),

\[
\ker d\kappa_\beta=K_\beta.
\tag{18}
\]

For \(D\in\mathfrak{gl}(W)\), equivariance gives the exact orbit identities

\[
S_a[D\beta]=[Da]\quad\text{in }\Lambda^qW/K_\beta,
\tag{19}
\]

\[
\{D:D\beta\in K_\beta\}
=\{D:D(K_\beta)\subseteq K_\beta\}.
\tag{20}
\]

Equation (19) also follows directly by differentiating \(\beta a=0\). Thus orbit differentiation alone reproduces compatibility already forced by exterior multiplication. To turn (20) into an upper bound for \(k\), one would still need control of leaf directions transverse to \(\mathfrak{gl}(W)\beta\). Neither (16) nor contraction rigidity supplies that control.

## Remaining gap

The scalar-centroid theorem (4), first-contraction rigidity (10), injectivity of the differential in (11), and lower-degree intertwiner obstruction (14) are exterior-specific consequences of concision and the lower gap. They explain why a nontrivial middle-kernel pencil cannot be compressed by the most direct contraction or multiplication constructions to \(W\), its fixed first-contraction space, or \(\Lambda^pW\) with \(p\le q-2\).

The first-contraction map moves along a nontrivial projective middle-kernel leaf, whereas the kernel map \(\kappa\) is constant there. Confusing these two maps would incorrectly turn (10) into a claim that \(K=\mathbb C\beta\).

No estimate \(\dim K\le3q-1\), no product estimate \(\dim K^2\ge\dim K-3q+1\), and no incidence estimate \(\dim Z_q\le\binom{3q}{q}+3q-1\) follows from the present argument.
