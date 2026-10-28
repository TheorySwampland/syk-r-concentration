# Exact screening adjoint and the finite primitive projection

Date: 2026-10-28. Status: the finite adjoint, controlled projection, and stable Fock-adjoint identities below are proved; independent review pending. The full actual block rank is not inferred from them. The accompanying [signed alternant theorem](gaudin-alternant-pairing.md) proves the entire upper band of blocks by a separate actual pairing.

This note supplies the second exact vertex mode associated with the primitive projection. It keeps the finite Grassmannian quotients and gives an explicit inverse for the factor removed by that projection. This is not a substitution of another map between equal-dimensional spaces.

## Finite space and trace convention

Put \(N=3p-1\), \(p\ge2\), \(r=p-1\), and

\[
\mathcal G_k=
\mathbb C[X]^{S_k}/(h_{N-k+1}(X),\ldots,h_N(X)).
\]

Its top degree is \(D_k=k(N-k)\). Let \(\int_k\) assign value one to the top Schur class. It is useful to absorb the rational-Vandermonde sign into the trace:

\[
\widehat{\int}_k=(-1)^{\binom k2}\int_k.
\tag{1}
\]

Adjoints below use these oriented Poincaré pairings. They are bilinear pairings between complementary grades, not positive Hermitian forms.

Under the selected-subset realization, the actual Boolean maps are

\[
E_0:\mathcal G_r\longrightarrow\mathcal G_p,
\qquad
F_0:\mathcal G_p\longrightarrow\mathcal G_r.
\]

The [full dual-test calculation](gaudin-alternant-pairing.md) proves

\[
E_0^\dagger=\mathcal D_p,\qquad
\mathcal D_pP(Y)
=[x^{3p-2}]\prod_{y\in Y}(x-y)^2P(Y,x).
\tag{2}
\]

The corresponding formula with the ordinary traces has the factor \((-1)^{p-1}\).

## The exact opposite adjoint

Write \(H_X(t)=\prod_{x\in X}(1-xt)^{-1}\). For a symmetric-function lift \(g\) of a class in \(\mathcal G_r\), define

\[
\boxed{
\mathcal V_pg(X)
=[t^p]H_X(t)^2\,g[X-t^{-1}].
}
\tag{3}
\]

The plethystic notation means that every power sum \(s_m\) in \(g\) is replaced by \(s_m(X)-t^{-m}\). Then

\[
\boxed{F_0^\dagger=\mathcal V_p.}
\tag{4}
\]

The operator has parameter-degree shift \(p\), descends to the finite quotient, and is independent of the chosen symmetric-function lift after that quotient.

Here is a direct derivation. Use distinct auxiliary roots \(a_1,\ldots,a_N\) for localization and fix a \(p\)-subset \(I\), with \(X=a_I\). Reindexing the adjoint of the literal deletion sum gives

\[
\mathcal V_pg(X)=
\sum_{i\in I}
\frac{\prod_{j\notin I}(a_i-a_j)}
{\prod_{\substack{j\in I\\j\ne i}}(a_i-a_j)}
\,g(X\setminus\{a_i\})
\tag{5}
\]

after taking the oriented traces (1). In ordinary top-Schur normalization this expression has an additional factor \((-1)^{p-1}\). The signs follow by comparing the two localization Euler products.

In coinvariants, the complementary elementary functions satisfy
\(e_j(a_{I^c})=(-1)^jh_j(X)\). Therefore

\[
\prod_{j\notin I}(v-a_j)
=\sum_{j=0}^{2p-1}h_j(X)v^{2p-1-j}.
\]

Expand \(g[X-v]=\sum_{k\ge0}g_k(X)v^k\). The elementary Lagrange identity

\[
\sum_{i\in I}
\frac{a_i^m}{\prod_{j\in I\setminus\{i\}}(a_i-a_j)}
=h_{m-p+1}(X)
\]

uses \(h_\ell=0\) for \(\ell<0\). Applying it to (5) gives

\[
\mathcal V_pg
=\sum_{k\ge0}g_k(X)
\sum_{j=0}^{2p-1}h_j(X)h_{p+k-j}(X).
\]

In \(\mathcal G_p\), \(h_j(X)=0\) for every \(j\ge2p\), by the defining relations and the complete-function recurrence. The inner sum is thus the coefficient of \(t^{p+k}\) in \(H_X(t)^2\), proving (3).

The argument establishes polynomial divided symmetrization before passage to coinvariants. It does not invert pair differences in a nilpotent quotient.

## A controlled finite projection

Put

\[
\mathcal Q=\mathcal D_p\mathcal V_p:\mathcal G_r\longrightarrow\mathcal G_r.
\]

It is invertible in every grade. More precisely, all its eigenvalues belong to

\[
\boxed{
\lambda_j=(p-j)(2p-j),\qquad 0\le j\le p-1,
}
\tag{6}
\]

and each is positive and nonzero.

Indeed, \(\mathcal Q=(F_0E_0)^\dagger\). On the ordinary Boolean Lefschetz summand
\(E_0^{p-1-j}P_j\subset (T_N)_{p-1}\),

\[
F_0E_0=(p-j)(2p-j)I.
\]

This decomposition is constant and \(S_N\)-equivariant, so it remains valid on covariants and their coinvariant quotient. Taking the perfect Poincaré adjoint preserves the eigenvalues. It can reverse which grades contain a given summand; no vacuum-grade identification is assumed.

An explicit inverse, with no rank assumption about \(A_h\), is

\[
\boxed{
\mathcal Q^{-1}
=
\sum_{j=0}^{p-1}\frac1{\lambda_j}
\prod_{\substack{\ell=0\\\ell\ne j}}^{p-1}
\frac{\mathcal Q-\lambda_\ell I}{\lambda_j-\lambda_\ell}.
}
\tag{7}
\]

The eigenvalues in (6) are pairwise distinct. Formula (7) is therefore a polynomial identity in the actual finite operator.

The Poincaré adjoint of the actual primitive projector is exactly

\[
\boxed{
\pi_p^\dagger
=
I-\mathcal V_p\mathcal Q^{-1}\mathcal D_p.
}
\tag{8}
\]

Its image is \(\ker\mathcal D_p\), and its kernel is \(\operatorname{im}\mathcal V_p\). To see this, the original projector has image \(\ker F_0\) and kernel \(E_0\mathcal G_r\). Taking adjoints gives the stated image and kernel, while (7) proves that their sum is direct. Thus

\[
\mathcal G_p
=
\ker\mathcal D_p\oplus\operatorname{im}\mathcal V_p
\tag{9}
\]

with the actual canonical splitting, rather than an arbitrary vector-space complement.

Together with the complete remainder operator \(\mathfrak B_p\) in [gaudin-alternant-pairing.md, equation (7)](gaudin-alternant-pairing.md), formula (8) describes every correction when an arbitrary selected-root class is used as a test:

\[
\boxed{
\mathfrak B_p\pi_p^\dagger P
=
\mathfrak B_pP
-
\mathfrak B_p\mathcal V_p
\mathcal Q^{-1}\mathcal D_pP.
}
\tag{10}
\]

The nonzero overall trace sign is fixed in that note's equation (9). The full actual dual map is \(\mathfrak B_p|_{\ker\mathcal D_p}\); it is not \(\mathfrak B_p\) on an unrestricted polynomial space.

Equivalently, the stacked finite map
\(P\mapsto(\mathcal D_pP,\mathfrak B_pP)\)
has, under (9), the block form

\[
\begin{pmatrix}
\mathcal Q&0\\
\mathfrak B_p\mathcal V_p&
\mathfrak B_p|_{\ker\mathcal D_p}
\end{pmatrix}.
\tag{11}
\]

Only the first diagonal factor is settled by (6). The second is the actual unknown determinant problem; the block form does not prove it nonsingular.

## Stable Fock adjoint and its finite boundary

For this paragraph only, work in the stable ring
\(\Lambda=\mathbb C[s_1,s_2,\ldots]\), without taking a finite-variable quotient. Define formal fields

\[
\begin{aligned}
\mathsf V(t)
&=
\exp\left(2\sum_{m\ge1}\frac{s_mt^m}{m}\right)
\exp\left(-\sum_{m\ge1}t^{-m}\partial_{s_m}\right),\\
\mathsf D(z)
&=
\exp\left(-2\sum_{m\ge1}\frac{s_mz^m}{m}\right)
\exp\left(\sum_{m\ge1}z^{-m}\partial_{s_m}\right).
\end{aligned}
\tag{12}
\]

Equations (2)--(3) are respectively the finite evaluations of
\([z^{-p}]\mathsf D(z)\) and \([t^p]\mathsf V(t)\), with their specified source and target alphabets.

Use the positive stable Fock form

\[
\langle s_\lambda,s_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
\]

Multiplication by \(s_m\) has adjoint \((m/2)\partial_{s_m}\). Taking adjoints in reverse order in (12) therefore proves

\[
\boxed{\mathsf V(t)^*=\mathsf D(t^{-1}).}
\tag{13}
\]

Hence the two corresponding stable modes are adjoints. Their same-charge normal-ordering factor is \((1-z/t)^2\), and their opposite-charge factor is \((1-z/t)^{-2}\), obtained directly by commuting the two exponentials. This is a literal lattice-vertex relation; no representation-theoretic rank theorem is imported from it.

The finite ideals remain essential. For example, for every \(s\ge0\), the actual finite formulas give the generator exchange

\[
\boxed{
\mathcal V_p(e_{p+s})=(-1)^{p+s}h_{2p+s},
\qquad
\mathcal D_p(h_{2p+s})=(-1)^{p+s}e_{p+s},
}
\tag{14}
\]

with each expression evaluated in its indicated number of variables. In the first identity, expand
\(e_{p+s}[X-t^{-1}]\), use \(e_k(X)=0\) for \(k>p\), and apply
\(E_X(-t)H_X(t)^2=H_X(t)\).
The second follows from
\(E_Y(-t)^2H_Y(t)=E_Y(-t)\).
Both sides become zero in the corresponding finite Grassmannian spaces. The relation exchanges a variable-count boundary with a complete-function boundary; discarding either one would change the map.

The positive stable Fock form cannot simply be declared a form on the finite quotient: those finite ideals contain nonzero vectors of positive Fock norm. A valid positive model would need an explicit identification with a subspace, or a compatible orthogonal projection, while preserving the actual remainder operator and (10).

At the first boundary \(d=p\), the finite projector is particularly concrete. Put \(q_p=h_p[2X]\). Then

\[
\mathcal D_pP=P[1],\qquad
\mathcal V_p1=q_p,\qquad
\mathcal D_pq_p=p+1,
\]

so

\[
\pi_p^\dagger P
=P-\frac{P[1]}{p+1}q_p.
\tag{15}
\]

This is also the stable Fock orthogonal projection onto the hyperplane \(P[1]=0\), because
\(\langle q_p,P\rangle_{1/2}=P[1]\) and
\(\|q_p\|_{1/2}^2=p+1\).
It does not remove the distinct finite-output line \(\mathbb Ce_p\) of the actual rectangle map. The remaining scalar test is exactly the \(\gamma_{p-1}\) in [gaudin-alternant-pairing.md, equation (14)](gaudin-alternant-pairing.md).

## Rank conclusion and remaining task

The actual signed pairing already proves every whole constant block with top deficit \(0\le d\le p-1\) invertible. That result is [gaudin-alternant-pairing.md, equations (11)--(13)](gaudin-alternant-pairing.md), and transfers inherited rectangle detection rather than adding another independent rank sector.

The new identities here give the exact opposite screening, the finite inverse factor (7), and all projection corrections (10). They do not establish nondegeneracy of the remaining second diagonal block in (11). A full continuation must control the actual weighted vertex/remainder operator on \(\ker\mathcal D_p\), including the finite ideal exchange in (14); stable Fock positivity by itself is insufficient.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
