# Coordinate filling and a stable Veronese length bound

Date: 2026-10-08. Author: Lacia, `/root/ballot_generic_multiplier/level_inverse`, with the two-row extension supplied by `/root/ballot_generic_multiplier` and independently checked by the author. Status: complete analytic derivation submitted for independent whole-source review. The parent independently derived the same extremal-weight surjection. No rank scan, parameter evaluation, or certificate replay is used. The Markdown style skill is applied.

For odd \(q\) and excess \(s\ge q+1\), every partition in stable Veronese homology at homological degree \(d\) has length at most \(d+q-s+1\). The proof uses a two-row decomposition of the actual transposed complex and the established stable vanishing input at bounded residual degree. Its extremal case has an explicit right inverse. In particular, it fills the complete zero-correction isotypic family exhibited in the [harmonic compatibility source](matching-harmonic-compatibility.md), including every multiplicity. This is an all-degree shape exclusion, not a full first-row exclusion or an RC theorem.

## Actual complex

Fix odd \(q\ge3\), \(d\ge0\), and \(s\ge q+1\), and put \(L=qd+s\). Write \(\mathcal K^{(q)}_{d,s}\) for the stable homology at the middle of

\[
\Lambda^{d+1}(\operatorname{Sym}^q W)\otimes\operatorname{Sym}^{s-q}W
\longrightarrow
\Lambda^d(\operatorname{Sym}^q W)\otimes\operatorname{Sym}^{s}W
\longrightarrow
\Lambda^{d-1}(\operatorname{Sym}^q W)\otimes\operatorname{Sym}^{s+q}W.
\tag{1}
\]

The [accepted stable-transpose bridge](../work/veronese-bridge.md) identifies its transposed multiplicity representations with the homology of the actual complex

\[
\operatorname{Sym}^{d+1}A\otimes\Lambda^{s-q}E
\xrightarrow{\partial}
\operatorname{Sym}^{d}A\otimes\Lambda^{s}E
\xrightarrow{\partial}
\operatorname{Sym}^{d-1}A\otimes\Lambda^{s+q}E,
\qquad A=\Lambda^qE.
\tag{2}
\]

Here \(E\) may have dimension at least \(L\), so all degree-\(L\) Schur functors are detected. Negative symmetric and exterior powers mean zero. Every term has total polynomial degree \(L\); moving a coefficient factor to the exterior factor decreases symmetric degree by one and increases exterior degree by \(q\). We use the ordinary symmetric-product normalization, in which

\[
\partial(a_1\cdots a_k\otimes b)
=\sum_{i=1}^k
a_1\cdots\widehat{a_i}\cdots a_k\otimes(a_i\wedge b).
\tag{3}
\]

There is no omission sign in (3). Oddness of \(q\) makes the two terms of \(\partial^2\) cancel. The stable-transpose bridge sends a Schur constituent indexed by \(\mu\) in (1) to the constituent indexed by \(\mu'\) in (2), preserving its homology multiplicity.

## Extremal weight

Split \(E=\mathbb Ce\oplus U\), and let the \(e\)-weight count occurrences of \(e\). Put

\[
X=e\wedge\Lambda^{q-1}U,
\qquad Y=\Lambda^qU,
\qquad A=X\oplus Y.
\]

The two summands have \(e\)-weights one and zero, respectively. The maximal \(e\)-weight in the middle term of (2) is \(d+1\), and its entire weight space is

\[
T=\operatorname{Sym}^{d}X\otimes
\bigl(e\wedge\Lambda^{s-1}U\bigr).
\tag{4}
\]

Every vector of \(T\) is a cycle: each coefficient factor and the exterior factor already contain \(e\), so every term of (3) wedges \(e\) twice. Equivalently, for \(d\ge1\), the outgoing term of (2) has maximal \(e\)-weight \(d\); for \(d=0\), it is zero.

The incoming \(e\)-weight-\(d+1\) space is exactly

\[
\begin{aligned}
&\operatorname{Sym}^{d+1}X\otimes\Lambda^{s-q}U\\
&\qquad\oplus
\operatorname{Sym}^{d}X\otimes Y\otimes
\bigl(e\wedge\Lambda^{s-q-1}U\bigr).
\end{aligned}
\tag{5}
\]

The second summand alone maps onto \(T\). Indeed, for \(P\in\operatorname{Sym}^{d}X\), \(\gamma\in\Lambda^qU\), and \(\eta\in\Lambda^{s-q-1}U\), multiplication of \(P\) and \(\gamma\) in \(\operatorname{Sym}^{d+1}A\) gives

\[
\partial\bigl(P\gamma\otimes(e\wedge\eta)\bigr)
=-P\otimes(e\wedge\gamma\wedge\eta).
\tag{6}
\]

All omissions of an \(X\)-factor vanish because of the repeated \(e\). The unique \(Y\)-factor contributes the minus sign \(\gamma\wedge e=(-1)^qe\wedge\gamma=-e\wedge\gamma\). There is no multiplicity factor: exactly one coefficient factor lies in \(Y\). Exterior multiplication

\[
\Lambda^qU\otimes\Lambda^{s-q-1}U
\longrightarrow\Lambda^{s-1}U
\]

is surjective because \(s-1\ge q\): every exterior basis monomial can be split into groups of these two sizes. Thus (6) fills every vector of (4).

There is also a canonical \(GL(U)\)-equivariant right inverse on \(T\). Let \(\Delta_{q,s-q-1}\) be the usual signed exterior comultiplication, and write \(\Delta_{q,s-q-1}\zeta=\sum\gamma\otimes\eta\), with its shuffle signs included in the sum. Its composition with wedge multiplication is \(\binom{s-1}{q}\operatorname{id}\). Therefore

\[
h\bigl(P\otimes(e\wedge\zeta)\bigr)
=-\binom{s-1}{q}^{-1}
\sum P\gamma\otimes(e\wedge\eta)
\quad\text{satisfies}\quad \partial h=\operatorname{id}_T.
\tag{7}
\]

No global contraction or assertion about the other weight spaces is used.

## Two-row reduction

Keep the total degree \(L\) fixed and write

\[
C_k=\operatorname{Sym}^kA\otimes\Lambda^{L-qk}E.
\]

For any fixed \(e\)-weight \(w\ge1\), its two rows at chain index \(k\) are

\[
\begin{aligned}
R_k^{(w)}
&=\operatorname{Sym}^wX\otimes\operatorname{Sym}^{k-w}Y
\otimes\Lambda^{L-qk}U,\\
S_k^{(w)}
&=\operatorname{Sym}^{w-1}X\otimes\operatorname{Sym}^{k-w+1}Y
\otimes\bigl(e\wedge\Lambda^{L-qk-1}U\bigr).
\end{aligned}
\tag{8}
\]

Thus \(C_k^{(w)}=R_k^{(w)}\oplus S_k^{(w)}\) as a vector space. Removing a \(Y\)-factor preserves the row. Its differential is \(+\delta_Y\) on \(R\) and \(-\delta_Y\) on \(S\), the latter sign coming from moving an odd \(q\)-form past the exterior \(e\). Removing an \(X\)-factor maps \(R_k^{(w)}\) to \(S_{k-1}^{(w)}\), and is zero on \(S_k^{(w)}\). In particular \(S\) is a subcomplex and \(R\) is the quotient complex:

\[
0\longrightarrow(S_\bullet^{(w)},-\delta_Y)
\longrightarrow(C_\bullet^{(w)},\partial)
\longrightarrow(R_\bullet^{(w)},\delta_Y)
\longrightarrow0.
\tag{9}
\]

The cross-row map does not need to vanish. The signs just described agree with \(\partial^2=0\) and make (9) an actual short exact sequence of complexes.

Let \(\widetilde{\mathcal K}^{(q)}_{b,t}(U)\) denote homology of the transposed complex (2) with coefficient degree \(b\), exterior degree \(t\), and ambient space \(U\). Set \(r=d-w\). If \(1\le w\le d\), the two row homologies at the middle index \(d\), after removing the fixed \(e\)-tags, are

\[
\begin{aligned}
H_d(R_\bullet^{(w)})
&=\operatorname{Sym}^w(\Lambda^{q-1}U)
\otimes\widetilde{\mathcal K}^{(q)}_{r,s}(U),\\
H_d(S_\bullet^{(w)})
&=\operatorname{Sym}^{w-1}(\Lambda^{q-1}U)
\otimes\widetilde{\mathcal K}^{(q)}_{r+1,s-1}(U).
\end{aligned}
\tag{10}
\]

These identifications retain the incoming and outgoing maps, not just their middle terms. The long exact homology sequence of (9) shows that vanishing of both terms in (10) implies \(H_d(C_\bullet^{(w)})=0\).

The only imported vanishing input is

\[
\mathcal K^{(q)}_{b,t}=0
\qquad\text{if }b\ge0\text{ and }t\ge q+b.
\tag{11}
\]

Indeed, [Raicu, Theorem 2.2 and its proof, pp. 1209–1210](https://ems.press/content/serial-article-files/32122?nt=1), gives \(\widetilde H_{b-1}(\mathsf M_q(n))=0\) for \(n\ge b(q+1)+q\). The matching identification with \(n=qb+t\) gives (11). Stable transposition and evaluation preserve this vanishing for \(\widetilde{\mathcal K}(U)\). The case \(b=0\) includes the augmented degree and requires \(t\ge q\).

For \(r\ge0\), the condition \(s\ge q+r+2\) makes both homologies in (10) zero: the second requires \(s-1\ge q+(r+1)\), and this also implies the first one's condition. For \(w=d+1\), so \(r=-1\), the middle \(R\)-term is absent and the other row has homology \(\widetilde{\mathcal K}^{(q)}_{0,s-1}(U)=0\) under \(s\ge q+1\). This is also the explicitly filled extremal case (7). No negative-index use of (11) is made.

Consequently the entire middle homology has zero \(e\)-weight-\(w\) space whenever

\[
1\le w\le d+1,\qquad w\ge d+q-s+2.
\]

## Stable length exclusion

**Theorem.** Every partition \(\mu\) occurring in \(\mathcal K^{(q)}_{d,s}\), for odd \(q\ge3\) and \(s\ge q+1\), satisfies

\[
\boxed{\ell(\mu)\le d+q-s+1.}
\tag{12}
\]

Every coordinate weight in the middle term of (2) is at most \(d+1\). Thus each of its Schur constituents \(\mathbf S_\lambda E\) has \(\lambda_1\le d+1\). If \(\lambda_1\ge d+q-s+2\), its highest-weight line has \(e\)-weight \(\lambda_1\), whose homology has just been proved zero. Equivariance and semisimplicity therefore exclude the entire \(\lambda\)-isotypic homology, with all multiplicities. All surviving \(\lambda\) have \(\lambda_1\le d+q-s+1\). Stable transposition gives \(\ell(\mu)=\mu'_1=\lambda_1\), proving (12). A nonpositive right side means that the homology is zero.

The choice \(\dim E\ge L\) is made only to detect all stable constituents. No finite-dimensional cutoff is imposed on the original Veronese partitions before transposition. In particular (12) implies the weaker bound \(\ell(\mu)\le d\). Equivalently, in the oriented matching complex on \(qd+s\) labels, the entire \(\mu\)-isotypic part of the \(d\)-block chain term is in the image of the actual upper boundary whenever \(\ell(\mu)=d+1\) and \(s\ge q+1\). The lower chain term has no such constituent, so all these vectors are cycles; equation (7) fills them.

## Exact-width consequence

The harmonic compatibility source constructs a nonzero isotypic cycle space for odd \(q\ge5\), \(s\ge2q+1\), and every \(d\ge2\), with

\[
\mu=(s+q,q^{d-2},q-1,1),
\qquad
\mu'=(d+1,d^{q-2},d-1,1^s).
\tag{13}
\]

Its lower boundary is zero, and its correction \(\partial Jv\) is zero on the whole isotypic component. Its length is \(d+1\), so the extremal filling, or (12), now proves that its entire chain isotypic component is an upper boundary in every \(d\ge2\). In particular it contains no harmonic vector. This addresses the full multiplicity space, rather than only the Pieri copy used to establish occurrence.

More generally, consider the exact-width layer

\[
\mu=(s+q,\nu),\qquad |\nu|=q(d-1),\qquad d\ge1.
\]

Any surviving homology constituent satisfies

\[
\ell(\nu)\le d+q-s.
\tag{14}
\]

For \(s\ge2q+1\), no such constituent can have \(\nu_1\le q\): that would give \(|\nu|\le q(d+q-s)<q(d-1)\), contradicting the fixed size. Thus the rectangular tail \((q^{d-1})\) is excluded as well as the family (13). For \(d=1\), the negative length bound already excludes the layer.

For the first physical boundary \(N=3q+1\), \(p=q\), the excess in the bridge is \(s=N-p=2q+1\), the matching ground-set size is \(qd+2q+1\), and the target first row is \(s+q=3q+1\). The remaining possible shapes therefore obey

\[
\mu=(3q+1,\nu),\qquad |\nu|=q(d-1),\qquad
\ell(\mu)\le d-q,\qquad \ell(\nu)\le d-q-1,\qquad \nu_1>q.
\]

This does not exclude the whole first-row layer. The general theorem also applies literally at \(s=3q+1\), but then the exact-width row is \(s+q=4q+1\) and the length bound is \(\ell(\mu)\le d-2q\).

## Source and scope

The complete stable bridge, width progress, row-boundary presentation, matching-channel compatibility, harmonic compatibility, and matching-Laplacian source were read before this derivation. The primary statement and proof supporting (11) were also checked directly. No stronger stable-vanishing shorthand is used. The known weighted-Laplacian and bounded-support limitations are not bypassed by calling a positive operator a contraction.

A bounded search of current matching, Veronese, and row sources and relevant archived Markdown sources found the family (13) and its stated unresolved upper boundary, but no preceding extremal-coordinate filling or two-row deduction (12). This is a local source comparison, not a literature novelty claim. The archived excess-one classes of length \(d+1\) are consistent with the hypothesis \(s\ge q+1\) of the present theorem.

The result supplies an all-degree representation exclusion and a complete filling of the specified zero-correction family. It adds no finite coefficient-degree coverage beyond the accepted first-boundary interval \(d\le6q-7\) for odd \(q\ge5\). The exact-width shapes still satisfying the displayed size, length, and second-row conditions remain uncontrolled. No new generic RC parameter pair is proved, and neither the first physical boundary nor universal RC is settled.
