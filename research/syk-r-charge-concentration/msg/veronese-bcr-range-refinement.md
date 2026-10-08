# BCR range and the refined Veronese length bound

Date: 2026-10-08. Author: Lacia, `/root/generic_rc_independent_reset`. Status: complete contributor source, frozen for fresh whole-source review. The preliminary row argument was independently checked by `/root/generic_rc_independent_reset/three_hole_geometry`; that contributor check is distinct from the requested fresh review. No computation, rank scan, parameter evaluation, or certificate replay is used.

The precise Bruns–Conca–Römer range preserves the previously accepted first-boundary cutoff. Combined with the actual two-row sequence of [RESULT82's source](veronese-extremal-coordinate-filling.md), it strengthens the stable partition-length bound by one when the excess is at least twice the Veronese degree. The old source and its [PASS review](veronese-extremal-coordinate-filling-review.md) remain valid and unchanged. This note does not prove full first-row exclusion or RC.

## Primary range

Work over \(\mathbb C\), and let \(q\ge3\) be odd. For \(d,s\ge0\), define \(\mathcal K^{(q)}_{d,s}(W)\) as the middle homology of

\[
\Lambda^{d+1}(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s-q}W
\longrightarrow
\Lambda^d(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s}W
\longrightarrow
\Lambda^{d-1}(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s+q}W.
\tag{1}
\]

Negative powers mean zero. With \(S=\operatorname{Sym}W\) and its homogeneous maximal ideal \(\mathfrak m\), the degree dictionary is

\[
\mathcal K^{(q)}_{d,s}(W)=H_d(\mathfrak m^q;S)_{qd+s}.
\tag{2}
\]

[Bruns–Conca–Römer, *Koszul homology and syzygies of Veronese subalgebras*, arXiv:0902.2431v2, Theorem 3.6 and Corollary 3.7, pp. 8–9](https://arxiv.org/pdf/0902.2431v2), give

\[
\mathcal K^{(q)}_{d,s}=0
\quad\text{if}\quad
s\ge d+q,
\quad\text{or if}\quad
d\ge q\ \text{and}\ s\ge d+q-1.
\tag{3}
\]

There is no auxiliary-dimension restriction. The first clause is characteristic-free; the improved clause requires characteristic zero or greater than \(q+1\). Its restriction is on homological degree: Theorem 3.6 controls \(\mathfrak m^{q-1}Z_1^q\), and the proof of Corollary 3.7 multiplies by \(Z_1^{d-q}\). Thus \(d\ge q\) is essential to that application. No module-twist condition replaces it.

In particular, a safe combined consequence over \(\mathbb C\) is

\[
\mathcal K^{(q)}_{b,t}=0
\qquad\text{if}\qquad
t\ge2q-1\quad\text{and}\quad t\ge b+q-1.
\tag{4}
\]

For \(b\ge q\), use the second clause of (3). For \(0\le b<q\), use \(t\ge2q-1\ge b+q\) and the first clause. Also \(\mathcal K_{0,t}=0\) directly for \(t\ge q\), since \(H_0(\mathfrak m^q;S)=S/\mathfrak m^q\).

The unrestricted shorthand \(s\ge d+q-1\) is false: at \(d=1,s=q\), (1) is the quadratic relation space of the Veronese algebra. For example, in two variables the nonzero quadric \(Z_{x^q}Z_{x^{q-2}y^2}-Z_{x^{q-1}y}^2\) maps to zero, where \(Z_f\) denotes the polynomial-ring generator indexed by a degree-\(q\) monomial \(f\).

At \(s=2q+1\), the first clause of (3) covers \(0\le d\le q+1\), and the second covers \(d=q+2\). Hence the previously accepted stable vanishing for \(d\le q+2\) remains correct. The [width-progress narrative](veronese-width-progress.md) needs the omitted \(d\ge q\) qualification when its shorthand is used away from that boundary. The [literature audit's cutoff section](veronese-width-literature.md) and the [original review's bounded-degree section](veronese-width-review.md) already give the exact restriction. RESULT82 itself uses only the ordinary clause and requires no correction.

## Actual two-row sequence

Assume now \(s\ge2q\), put \(L=qd+s\), and take \(\dim E\ge L\). The [accepted stable transpose](../work/veronese-bridge.md) sends (1) to the homology at index \(d\) of

\[
C_k=\operatorname{Sym}^k A\otimes\Lambda^{L-qk}E,
\qquad A=\Lambda^qE,
\]

with actual differential

\[
\partial(a_1\cdots a_k\otimes b)
=\sum_{i=1}^k a_1\cdots\widehat{a_i}\cdots a_k
\otimes(a_i\wedge b).
\tag{5}
\]

Ordinary symmetric multiplication is used. Oddness of \(q\) gives \(\partial^2=0\). A stable constituent indexed by \(\mu\) in (1) corresponds to the constituent indexed by \(\mu'\) here, with the same homology multiplicity. Write \(\widetilde{\mathcal K}^{(q)}_{b,t}(U)\) for this transposed homology on an ambient space \(U\); stable vanishing in (3) or (4) implies its vanishing after every evaluation.

Split \(E=\mathbb Ce\oplus U\), and set \(X=e\wedge\Lambda^{q-1}U\), \(Y=\Lambda^qU\). At any fixed positive \(e\)-weight \(w\), the two rows are

\[
\begin{aligned}
R_k^{(w)}&=\operatorname{Sym}^wX\otimes\operatorname{Sym}^{k-w}Y
\otimes\Lambda^{L-qk}U,\\
S_k^{(w)}&=\operatorname{Sym}^{w-1}X\otimes\operatorname{Sym}^{k-w+1}Y
\otimes(e\wedge\Lambda^{L-qk-1}U).
\end{aligned}
\tag{6}
\]

Removing a \(Y\)-factor gives the row differential \(+\delta_Y\) on \(R\) and \(-\delta_Y\) on \(S\). Removing an \(X\)-factor maps \(R_k\) into \(S_{k-1}\) and vanishes on \(S_k\). Therefore the sequence

\[
0\longrightarrow(S_\bullet^{(w)},-\delta_Y)
\longrightarrow(C_\bullet^{(w)},\partial)
\longrightarrow(R_\bullet^{(w)},\delta_Y)
\longrightarrow0
\tag{7}
\]

is an actual short exact sequence of complexes, with the cross-row map retained. This is the sequence proved in RESULT82, reproduced here to specify both boundary maps used in the refinement.

For \(1\le w\le d\), set \(r=d-w\ge0\). Removing the fixed \(e\)-tags identifies the two middle homologies with

\[
\begin{aligned}
H_d(R^{(w)})&=\operatorname{Sym}^w(\Lambda^{q-1}U)
\otimes\widetilde{\mathcal K}^{(q)}_{r,s}(U),\\
H_d(S^{(w)})&=\operatorname{Sym}^{w-1}(\Lambda^{q-1}U)
\otimes\widetilde{\mathcal K}^{(q)}_{r+1,s-1}(U).
\end{aligned}
\tag{8}
\]

If \(w\ge d+q-s+1\), then \(r\le s-q-1\). The \(R\)-homology vanishes by the ordinary clause of (3), since \(s\ge r+q+1\). The \(S\)-homology vanishes by (4), since

\[
s-1\ge2q-1,
\qquad s-1\ge(r+1)+q-1.
\]

The long exact sequence of (7) then gives \(H_d(C^{(w)})=0\).

For the endpoint \(w=d+1\), the middle \(R\)-term is zero and the \(S\)-homology is a fixed tensor factor times \(\widetilde{\mathcal K}_{0,s-1}(U)=0\). This uses only \(s-1\ge q\), and no negative residual homological index. For \(d=0\), the whole homology is directly zero because \(\Lambda^qE\otimes\Lambda^{s-q}E\to\Lambda^sE\) is surjective. We have therefore killed every positive weight

\[
1\le w\le d+1,
\qquad w\ge d+q-s+1.
\tag{9}
\]

## Refined length theorem

**Theorem.** For odd \(q\ge3\), \(d\ge0\), and \(s\ge2q\), every stable Schur constituent \(\mathbf S_\mu\) of \(\mathcal K^{(q)}_{d,s}\) satisfies

\[
\boxed{\ell(\mu)\le d+q-s.}
\tag{10}
\]

Every coordinate weight in the middle transposed term is at most \(d+1\). If \(\mathbf S_\lambda E\) survived in its homology with \(\lambda_1\ge d+q-s+1\), its highest-weight line would have a positive \(e\)-weight killed by (9). Semisimplicity over \(\mathbb C\) excludes that entire isotypic homology, with all multiplicities. Thus \(\lambda_1\le d+q-s\), and transposition gives \(\ell(\mu)=\lambda_1\). The choice \(\dim E\ge L\) detects every stable constituent. A nonpositive bound forces zero homology because the total polynomial degree \(L\) is positive.

The earlier theorem \(\ell(\mu)\le d+q-s+1\) remains valid throughout its larger range \(s\ge q+1\). The present argument does not extend its improvement below \(s=2q\): at \(s=2q-1\), its limiting \(S\)-row would require vanishing of \(\mathcal K_{q-1,2q-2}\), which neither clause of (3) supplies. No nonvanishing assertion about that group is needed or made.

## First-row consequence

For \(s\ge2q\) and \(d\ge1\), any surviving constituent in the exact-width layer has

\[
\mu=(s+q,\nu),\qquad |\nu|=q(d-1),\qquad
\ell(\nu)\le d+q-s-1.
\tag{11}
\]

The case \(d=1\) is already excluded by (10). For a surviving case \(d\ge2\), the tail is nonempty. It must have \(\nu_1>q\): otherwise \(|\nu|\le q(d+q-s-1)<q(d-1)\), a contradiction. At \(d=0\), the layer itself is empty because its prescribed first row exceeds the total degree \(s\).

At the first physical boundary \(N=3q+1\), \(p=q\), the bridge has \(s=N-p=2q+1\). The [accepted first-row restriction](veronese-width-progress.md) confines every possible obstruction to \(\mu_1=s+q=3q+1\). The refined conditions, uniformly in coefficient degree, are therefore

\[
\boxed{
\mu=(3q+1,\nu),\quad |\nu|=q(d-1),\quad
\ell(\mu)\le d-q-1,\quad
\ell(\nu)\le d-q-2,\quad
q<\nu_1\le3q+1.}
\tag{12}
\]

These conditions exclude one more possible partition length than RESULT82. They do not exclude the full retained first-row layer, establish a new generic RC parameter pair, or resolve universal RC. No new finite coefficient-degree coverage beyond the previously accepted first-boundary interval is claimed.

The imported RESULT82 source has SHA-256 `3b6bf51d0735aea8b6af513ab71265313fddbc33bfaae3d93b0b16c16be853ee`; its complete PASS review has SHA-256 `12958b08621f43a77fc8293e0568ed800292c9ce72c784b18c865539096040f1`. Those files and the older width sources were not edited.
