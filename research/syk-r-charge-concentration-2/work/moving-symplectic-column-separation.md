# Separation by moving symplectic powers

Date: 2026-10-23. Author: Lacia research team.

Status: a new uniform column-separation theorem and a precise limitation of the available rank argument, not independently reviewed. Separation by four actual multipliers remains unproved. No new RC range is claimed.

The unit [entry](../ENTRY.md) was reread in full. This note continues [the four-variable cubic extension](four-variable-cubic-extension.md). No finite exterior-complex instance, numerical rank calculation, or enumeration was used.

## Statement

Let \(q\ge5\) be odd, put \(m=3q-1\), and let \(W=\mathbb C^m\). Suppose \(\beta\in\Lambda^qW\) has injective multiplication through degree \(q-1\). Set \(s=(q-3)/2\).

**Theorem.** The whole family of symplectic powers separates the column cohomology:

\[
\boxed{\quad
\bigcap_{\omega\ {\rm symplectic}}
\ker\!\left(
\omega^s:H_\beta^{q+1}\longrightarrow H_\beta^{2q-2}
\right)=0.
\quad}
\tag{1}
\]

No square-zero hypothesis on a representative is required.

Equivalently, the following actual colon statement holds:

\[
a\in\Lambda^{q+1}W,\qquad
a\Lambda^{q-3}W\subseteq\beta\Lambda^{q-2}W
\quad\Longrightarrow\quad
a\in\beta W.
\tag{2}
\]

The equality in (2) concerns the original boundary space. No quotient boundary is replaced by an independent subspace.

## Divisibility proof

First, the powers \(\omega^s\), with \(\omega\) symplectic, span \(\Lambda^{2s}W=\Lambda^{q-3}W\). A linear functional vanishing on these powers vanishes on powers of every two-form, because the symplectic forms constitute a dense open set. Polarization then makes it vanish on every product of \(s\) two-forms. Such products include every decomposable \(2s\)-form, so the functional is zero.

Suppose \(a\) satisfies the left side of (2), and put \(p=q-3\). Injectivity of multiplication by \(\beta\) on \(\Lambda^{p+1}W\) gives unique primitives, defining a linear map

\[
L:\Lambda^pW\longrightarrow\Lambda^{p+1}W,
\qquad ax=\beta Lx.
\tag{3}
\]

Let \(x\) be a nonzero decomposable \(p\)-form, with support \(P\). For \(w\in P\), one has \(xw=0\), hence

\[
\beta(Lx)w=0.
\]

The form \((Lx)w\) has degree \(p+2=q-1\). The lower gap therefore gives \((Lx)w=0\) for every \(w\in P\). The common annihilator of \(P\) in the exterior algebra is its volume ideal, so

\[
Lx=x\wedge v(x)
\tag{4}
\]

for some \(v(x)\in W\).

The linearity of \(L\) makes the vector in (4) independent of \(x\), modulo terms already killed by \(x\). Here is a coordinate proof. For an ordered \(p\)-subset \(I\) of a basis, write

\[
L(e_I)=e_I\wedge\sum_{j\notin I}c_{I,j}e_j.
\]

If \(I,J\) differ by exchanging one basis vector, apply (4) to the decomposable sum formed by replacing that vector by the sum of the two exchanged vectors. Comparison of the coefficients outside \(I\cup J\) gives \(c_{I,j}=c_{J,j}\) for \(j\notin I\cup J\). For each fixed \(j\), the graph of \(p\)-subsets avoiding \(j\), joined by single exchanges, is connected. Thus \(c_{I,j}\) depends only on \(j\). These common coefficients define one vector \(v\), and

\[
Lx=x\wedge v\qquad\text{for all }x\in\Lambda^pW.
\tag{5}
\]

Since \(p=q-3\) is even, (3) becomes \((a-\beta v)x=0\) for every \(x\in\Lambda^pW\). Multiplication against all \(p\)-forms detects every form of degree \(q+1\), because \((q+1)+p=2q-2\le m\). Hence \(a=\beta v\), proving (2), and the spanning argument proves (1).

## A finite bound

For a single symplectic \(\omega\), ambient Hard Lefschetz is an isomorphism

\[
\omega^s:\Lambda^{q+1}W\xrightarrow{\;\sim\;}\Lambda^{2q-2}W.
\]

The target boundary has dimension \(\binom m{q-2}\), while the source boundary has dimension \(m\). Therefore

\[
\dim\ker(\omega^s:H_\beta^{q+1}\to H_\beta^{2q-2})
\le k_0:=\binom m{q-2}-m.
\tag{6}
\]

Starting with one such multiplier, (1) allows another multiplier to reduce the current common kernel whenever it is nonzero. Each step decreases its dimension by at least one. Thus at most

\[
1+\binom{3q-1}{q-2}-(3q-1)
\tag{7}
\]

moving symplectic powers suffice. Joint injectivity is an open matrix-rank condition, so a generic tuple of this length also works.

This bound is exponential in \(q\). It does not fit the four available carrier coefficients.

## Why the present rank information does not give four

The induced operators in (1) are symmetric under the perfect pairing between \(H_\beta^{q+1}\) and \(H_\beta^{2q-2}\): both cycle degrees are even and the multiplier is even. Even within symmetric operator families, zero common kernel and high individual rank do not force four-member separation.

For an abstract illustration, let

\[
\mathcal H=Z\oplus\mathbb Ce_0\oplus F,
\qquad \dim F=b,\qquad \dim Z=6b,
\]

where \(b>4\), and consider the linear symmetric family

\[
M_{\lambda,v}
=\lambda I_Z\oplus
\begin{pmatrix}
0&v^{\mathsf T}\\
v&0
\end{pmatrix},
\qquad v\in F^*.
\tag{8}
\]

For \(\lambda\ne0\), \(v\ne0\), its kernel is \(\{0\}\oplus\{0\}\oplus\ker v\), of dimension \(b-1\). The full family has zero common kernel. Nevertheless four generic members have common kernel of dimension \(b-4>0\).

Its generic corank is approximately one seventh of \(\dim\mathcal H=7b+1\), the same asymptotic scale as the available single-multiplier estimate (6) relative to \(\dim H_\beta^{q+1}\). Enlarging \(Z\) can make the rank fraction arbitrarily close to one without changing the four-member obstruction.

This is an abstract operator family, not an exterior counterexample. It identifies a missing hypothesis: a four-multiplier theorem must use additional actual exterior multiplication structure, the geometry of square-zero classes, or stronger control of how the individual kernels move. Faithfulness, symmetry, and the current Lefschetz rank estimate alone are insufficient.

## Fixed symplectic factor

The exact kernel of a first multiplier also clarifies a limitation of quadratic variants. Fix \(D_0=\omega^s\). For each cycle representative \(a\) of a class in its column kernel, there is a unique primitive \(b\) with

\[
a=(\omega^s)^{-1}(\beta b),\qquad
b\in\Lambda^{q-2}W,\qquad \beta a=0,
\tag{9}
\]

where changing \(a\) by the boundary \(\beta v\) changes \(b\) by \(\omega^s v\). Thus the primitive parameter is \(b\) modulo \(\omega^sW\), with the displayed cycle equation still imposed. Square-zero representatives impose the further actual quadratic equation \(a^2=0\).

Define

\[
R=\omega^{s-1}(\omega^s)^{-1},\qquad
c=R(\beta b)=\omega^{s-1}a.
\tag{10}
\]

Then \(\beta c=0\), and \(\omega c=\beta b\). If \(\eta\) is decomposable of degree two, then \(\eta^2=0\), so

\[
(\omega+t\eta)^s=\omega^s+s t\,\omega^{s-1}\eta.
\]

For generic \(t\), the perturbed two-form is still symplectic. On the kernel of \(D_0\), its additional column condition is exactly

\[
\eta c\in\beta\Lambda^{q-2}W.
\tag{11}
\]

In particular, choices of the form \(D_i=\omega^{s-1}Q_i\), including these rank-one perturbations, all share the subspace

\[
\ker\!\left(
\omega^{s-1}:H_\beta^{q+1}\longrightarrow H_\beta^{2q-4}
\right).
\tag{12}
\]

Changing the quadrics \(Q_i\) cannot remove (12). No assertion that this subspace is nonzero is made. Its vanishing, or the absence of nonzero square-zero classes in it, remains an additional condition. Ambient Lefschetz injectivity does not supply that condition because the target boundary space changes.

## Remaining target

For the cubic-support construction, the column problem is now quantitative rather than a possible common-annihilator problem: every nonboundary class is detected by some moving symplectic power, but no uniform bound of four has been proved.

The constrained row map still retains the exact transformed boundary space from [the construction note](four-variable-cubic-extension.md#quadratic-reformulation). Neither (1) nor (6) removes that alignment condition. No statement here applies a generic-cycle square-zero identity to arbitrary cycles of a special coefficient.
