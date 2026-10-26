# Hodge-band obstruction in the endpoint cone

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform obstruction for an actual coefficient family, awaiting independent review. A perturbation supported entirely on one side of the middle Hodge weight leaves an exponentially large full endpoint kernel. In particular, a perturbation of any single bidegree cannot give endpoint nullity at most three. The argument does not exclude perturbations containing both signs of Hodge weight and does not establish a bounded-nullity construction.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Setup

Let \(q=2m+1\ge5\), and set

\[
R=W\oplus\mathbb Cz,
\qquad W=P\oplus Q,
\qquad \dim P=\dim Q=h=3m-1.
\]

Choose dual bases \(e_i\) and \(f_i\) of the two isotropic halves, and write

\[
\omega=\sum_{i=1}^{h}e_if_i,
\qquad
\eta=z\omega^m+\beta,
\qquad \beta\in\Lambda^{2m+1}W.
\tag{1}
\]

The bidegree records exterior degree in \(P\) and \(Q\). Write \(\beta_r\) for the component of bidegree \((r,2m+1-r)\).

The endpoint source is \(\Lambda^{2m-1}R\). Its decomposition by the separate vector \(z\) has the form

\[
\Lambda^{2m-1}W\oplus z\Lambda^{2m-2}W.
\]

The map

\[
D=\omega^m\wedge-:
\Lambda^{2m-1}W\longrightarrow\Lambda^{4m-1}W
\tag{2}
\]

is an isomorphism by symplectic Lefschetz theory, since \((2m-1)+m=h\).

## A full-kernel inclusion

**Theorem.** If \(\beta_r=0\) for every \(r\le m\), then every coefficient (1) satisfies

\[
\boxed{
\dim\ker\!\left[
\eta:\Lambda^{q-2}R\longrightarrow\Lambda^{2q-2}R
\right]
\ge
\binom{h}{2m-2}
=\binom{(3q-5)/2}{q-3}.
}
\tag{3}
\]

The same assertion holds if \(\beta_r=0\) for every \(r\ge m+1\).

**Proof.** First assume every nonzero component of \(\beta\) has \(P\)-degree at least \(m+1\). Take an arbitrary

\[
a\in\Lambda^{2m-2}P.
\]

In the product \(\beta a\), every component with \(r\ge m+2\) vanishes by \(P\)-degree. The remaining component has bidegree

\[
(3m-1,m)=(h,m).
\]

The isomorphism (2), restricted to bidegree \((2m-1,0)\), is an isomorphism onto bidegree \((h,m)\). Consequently there is a unique

\[
u=D^{-1}(\beta a)\in\Lambda^{2m-1}P.
\]

Every component of \(\beta u\) has \(P\)-degree at least

\[
(m+1)+(2m-1)=3m>h,
\]

so \(\beta u=0\). Using \(\deg\beta=2m+1\), one obtains

\[
\eta(u+za)
=\beta u+z(\omega^m u-\beta a)=0.
\tag{4}
\]

The map \(a\mapsto u+za\) is injective because its \(z\)-component is \(a\). Its domain has dimension \(\binom h{2m-2}\), proving (3). Interchanging \(P\) and \(Q\) proves the other case. \(\square\)

The proof uses actual kernel vectors of the full multiplication map. In particular, it does not identify a restricted first-order radical with the full kernel.

The vector \(u=D^{-1}(\beta a)\) generally varies with the coefficient. Thus the theorem is a pointwise nullity statement and does not assert a common constant kernel section for the whole half-band family. If its boundary component \(\beta_{m+1}\) is also absent, then \(\beta a=0\) and the displayed subspace simplifies to the common literal kernel \(z\Lambda^{2m-2}P\). These two situations should not be conflated with a separate assertion about reduced constant sections.

## A single bidegree

Since \(q=2m+1\) is odd, every bidegree \((r,q-r)\) lies in exactly one of the two half-ranges in the theorem. Thus (3) applies to every single-bidegree perturbation, without any assumption about its coefficients within that bidegree.

The same obstruction can be seen in the exact alternating Schur form on

\[
A=\Lambda^{q-3}W=\Lambda^{2m-2}W.
\]

Up to an immaterial global sign, this is the pullback of the alternating Lefschetz pairing on \(\Lambda^{2m-1}W\) by

\[
T_\beta:A\longrightarrow\Lambda^{2m-1}W,
\qquad T_\beta(a)=D^{-1}(\beta a).
\]

This is an exact full-kernel reduction. The equations in (4), without the half-band hypothesis, require \(u=T_\beta(a)\) and \(\beta T_\beta(a)=0\). Pairing the latter equation against every \(b\in A\) identifies it with the radical equation of

\[
S_\beta(a,b)=\int_W\omega^m T_\beta(a)T_\beta(b).
\]

Hence the full endpoint nullity equals \(\dim\operatorname{rad}S_\beta\).

For a single bidegree \((r,q-r)\), two source bidegrees with \(P\)-degrees \(a,c\) can pair only if

\[
a+c=2q-3-2r.
\tag{5}
\]

The right side is odd, while the largest source \(P\)-degree \(q-3\) is even. If the right side is below \(q-3\), the entire pure-\(P\) component has no partner. If it is above \(q-3\), the entire pure-\(Q\) component has no partner. Both components have the dimension in (3).

For a perturbation containing several bidegrees, the pair of components \(\beta_r,\beta_s\) instead contributes only when

\[
a+c=2q-3-r-s.
\tag{6}
\]

If all \(r,s\ge m+1\), this sum is at most \(q-4\), and if all \(r,s\le m\), it is at least \(q-2\). This recovers the two half-band obstructions.

## A stronger half-band bound

The complete Schur grading gives a stronger quantitative conclusion than the explicit pure-component inclusion (3): under either half-band hypothesis,

\[
\boxed{
\dim\ker\!\left[
\eta:\Lambda^{q-2}R\longrightarrow\Lambda^{2q-2}R
\right]
\ge
\binom{h}{m-1}^{\!2}
=\binom{(3q-5)/2}{(q-3)/2}^{\!2}.
}
\tag{7}
\]

For the positive half-band, define

\[
J=\bigoplus_{a=m-1}^{2m-2}
\Lambda^aP\otimes\Lambda^{2m-2-a}Q
\subseteq A.
\]

Every pair of its \(P\)-degrees has sum at least \(2m-2=q-3\), whereas (6) permits sums only at most \(q-4\). Therefore \(S_\beta|_{J\times J}=0\). The dimensions of the bidegree pieces are symmetric under \(a\leftrightarrow2m-2-a\), and the middle piece has dimension \(\binom h{m-1}^2\). Consequently

\[
2\dim J-\dim A=\binom h{m-1}^2.
\]

The map \(J\to(A/J)^*\) induced by \(S_\beta\) has a kernel lying in the full radical, because \(J\) is isotropic. Its kernel dimension is at least \(2\dim J-\dim A\), proving (7). Exchange \(P,Q\) for the negative half-band. This proof retains the entire source decomposition and the actual common coefficient \(\beta\).

## Remaining family

A construction in the form (1) must contain both positive and negative Hodge weights relative to this splitting. The first unexcluded band consists of bidegrees \((m+1,m)\) and \((m,m+1)\). Their cross term in (6) has \(a+c=q-3\), so the extreme source components can acquire partners.

That possible pairing is not a nondegeneracy proof. The same actual components occur throughout the Schur form, and no independent choice of its blocks is available. No full endpoint rank bound for this mixed band is established here.
