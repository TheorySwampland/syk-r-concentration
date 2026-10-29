# Exact pole elimination for an intermediate prime

Date: 2026-10-28. Status: the residue, its integral kernel and image lattices, the separated-channel isomorphism, the correlated endpoint cancellation, and the exact next-coefficient formula below are proved; independent review pending. The remaining coefficient is not shown to be nonzero.

The completed zero-mode congruence in [gaudin-gamma-prime-congruence.md](gaudin-gamma-prime-congruence.md) is accepted as input. This note treats a different prime range and keeps every actual pole channel of

\[
T=T_{p-1}
=\sum_{r=0}^{p-1}
\binom{2p-2}{r}^{-1}M_{E_r}d_r,
\qquad E_r=e_r[2X],\qquad
d_rF=[x^r]F[X+x].
\]

The input remains \(e_p\), the output remains \(\lambda(F)=F[1]\), and the scalar remains \(\gamma_{p-1}=\lambda(T^{-1}e_p)\).

## Prime range and full residue

Let \(\ell\) be an odd prime satisfying

\[
p<\ell<2p-1.
\]

Put

\[
s=2p-2-\ell,\qquad m=s+1,\qquad t=p-m=\ell-p+1.
\]

Then \(s\) is odd, \(m\) is even, and \(2\le m<p-1\). Work over \(R=\mathbb Z_{(\ell)}\).

For \(0\le r\le s\), the actual denominator is an \(\ell\)-adic unit and

\[
\binom{\ell+s}{r}^{-1}\equiv\binom{s}{r}^{-1}\pmod\ell.
\]

For every \(m\le r\le p-1\), it has valuation exactly one. Removing the unique factor \(\ell\) from its numerator gives

\[
\frac1\ell\binom{\ell+s}{r}
\equiv
(-1)^{r-m}\frac{s!(r-m)!}{r!}\pmod\ell.
\]

Consequently,

\[
\boxed{
\overline{\ell T}
=
\mathcal R
=
\sum_{r=m}^{p-1}a_rM_{E_r}d_r,
\qquad
a_r=(-1)^{r-m}m\binom rm\in\mathbb F_\ell^\times.
}
\tag{1}
\]

All pole channels are present in (1). In particular, the residue is not a single top channel except in a different limiting prime range.

If \(D_0(z)=\sum_{r=0}^{p}(-1)^rz^rM_{E_r}d_r\), the completed residue is the \(m\)-th Hasse derivative of this zero-mode polynomial at \(z=1\), multiplied by \(m\), since \(m\) is even. The actual residue (1) omits its \(r=p\) rank-one term. This interpretation does not imply invertibility of the derivative.

## The two integral lattices

Let \(\Lambda_{R,p}\) be the degree-\(p\) integral symmetric-function lattice. Define

\[
K=\bigcap_{r=m}^{p-1}\ker d_r
\]

and

\[
W=(E_m,E_{m+1},\ldots,E_{p-1})_p
\subseteq\Lambda_{R,p}.
\]

The first has the exact monomial basis

\[
\boxed{
K=
\operatorname{span}_R\{m_\mu:\mu\vdash p,\ \mu_1<m\}
\ \oplus\ R\,p_p.
}
\tag{2}
\]

Indeed, \(d_r m_\mu\) is \(m_{\mu\setminus r}\) if \(\mu\) contains a part \(r\), and is zero otherwise. For fixed \(r\), the nonzero images of the relevant monomial basis vectors are distinct. The only allowed part at least \(m\) outside the tested range is the single part \(p\).

The \(E_r\) form polynomial generators over \(R\): \(E_r=2e_r+\) a polynomial in lower \(e_i\), and \(2\) is a unit. Therefore the quotient

\[
Q=\Lambda_{R,p}/W
\]

has the integral basis

\[
\boxed{
\{E_\mu:\mu\vdash p,\ \mu_1<m\}\ \cup\ \{E_p\}.
}
\tag{3}
\]

In particular \(K\) and \(Q\) are free of the same rank. Both sublattices and both quotients used here are saturated; no rational splitting has been substituted for an integral one.

The residue (1) annihilates \(K\) and takes values in \(W\). It thus induces a square map

\[
\Lambda_{\mathbb F_\ell,p}/\overline K
\longrightarrow \overline W.
\tag{4}
\]

Equations (2)--(4) hold throughout the stated prime interval. An extra kernel of (4) is not excluded by this factorization alone.

## A range with a proved fast isomorphism

Assume now that

\[
\boxed{2m>p,}
\tag{5}
\]

equivalently \(p<\ell<3p/2-1\).

Every partition of \(p\) then has at most one part at least \(m\). Let \(F\) be the monomial complement of \(K\), with basis

\[
m_{(r,\nu)},\qquad
m\le r\le p-1,\quad \nu\vdash p-r.
\]

There are two exact integral isomorphisms:

\[
\begin{aligned}
\mathscr D:F&\longrightarrow
\bigoplus_{r=m}^{p-1}\Lambda_{R,p-r},
&F_0&\longmapsto(d_rF_0)_r,\\
\mathscr U:\bigoplus_{r=m}^{p-1}\Lambda_{R,p-r}
&\longrightarrow W,
&(G_r)_r&\longmapsto\sum_{r=m}^{p-1}E_rG_r.
\end{aligned}
\tag{6}
\]

For \(\mathscr D\), the displayed monomial basis maps to the ordinary monomial basis in exactly one summand. For \(\mathscr U\), use the \(E\)-generator basis. Each image monomial has exactly one high generator \(E_r\), and its remaining degree is less than \(m\), so different summands cannot overlap.

Since every \(a_r\) in (1) is a unit, (6) proves

\[
\boxed{
\mathcal R:\overline F\xrightarrow{\ \sim\ }\overline W.
}
\tag{7}
\]

Thus the full pole part has a proved invertible quotient in this range, with kernel exactly \(\overline K\) and image exactly \(\overline W\). The proof does not infer rank from the presence of individual channels.

## The regular quotient is an actual square operator

Split the actual operator into

\[
T=L+\ell^{-1}\mathscr U A\mathscr D,
\]

where

\[
L=\sum_{r=0}^{m-1}\binom{\ell+s}{r}^{-1}M_{E_r}d_r
\]

is integral over \(R\), and \(A\) is the diagonal unit operator with blocks
\(\ell\binom{\ell+s}{r}^{-1}I\)
on the summands of (6).

Choose the domain decomposition \(F\oplus K\) and the target decomposition \(W\oplus Q\), using the basis lift in (3). In these actual integral coordinates,

\[
\boxed{
T=
\begin{pmatrix}
\ell^{-1}A+B&C\\
D&E
\end{pmatrix},
}
\tag{8}
\]

where \(B,C,D,E\) are the corresponding blocks of the full regular operator \(L\). The fast block has the exact inverse

\[
(\ell^{-1}A+B)^{-1}
=\ell(A+\ell B)^{-1},
\]

with \(A+\ell B\) invertible over \(R\).

The remaining Schur operator is therefore

\[
\boxed{
S=E-\ell D(A+\ell B)^{-1}C,
\qquad
\overline S
=
\overline{\pi L|_K}.
}
\tag{9}
\]

Here \(\pi:\Lambda_{R,p}\to Q\) is the actual quotient map. Explicitly, the reduced regular operator is

\[
\boxed{
S_0:
\overline K\longrightarrow\overline Q,
\qquad
S_0=
\left.
\pi\sum_{r=0}^{m-1}
\binom{m-1}{r}^{-1}M_{E_r}d_r
\right|_{\overline K}.
}
\tag{10}
\]

It is square, with the bases (2) and (3). It is not identified with a smaller critical \(\gamma\), and no such identification is needed for (9).

If \(f=\operatorname{rank}F\), the exact determinant valuation is

\[
\boxed{
v_\ell(\det T)=-f+v_\ell(\det S).
}
\tag{11}
\]

Thus the entire forced pole valuation has been separated without assuming that the regular quotient is nonsingular.

## Both actual endpoints survive the reduction

Every monomial basis vector in \(F\) has at least two parts, so

\[
\lambda|_F=0.
\]

Likewise, every bounded-part monomial in the first summand of (2) has at least two parts. Therefore

\[
\boxed{
\lambda|_K
\text{ selects the coefficient of the exceptional }p_p\text{ direction.}
}
\tag{12}
\]

The original input \(e_p=m_{(1^p)}\) belongs to \(K\). As a target vector, write its actual decomposition under (3) as

\[
e_p=y_W+y_Q.
\]

The quotient component is explicit:

\[
\boxed{
y_Q=
\frac12E_p+
[z^p]\left(1+\sum_{j=1}^{m-1}E_jz^j\right)^{1/2}.
}
\tag{13}
\]

This follows from \(e(z)^2=\sum E_rz^r\), after the generators \(E_m,\ldots,E_{p-1}\) are set to zero. The square root is integral over \(R\), since \(2\) is a unit.

Solving the full block system (8) gives the exact endpoint formula

\[
\boxed{
\gamma_{p-1}
=
\lambda|_K\,
S^{-1}
\left(y_Q-\ell D(A+\ell B)^{-1}y_W\right).
}
\tag{14}
\]

All regular and inverse corrections are retained in (14). Characteristic-zero invertibility of the actual \(T\) makes \(S^{-1}\) well-defined over the fraction field, even if \(S_0\) is singular.

If \(S_0\) is invertible over \(\mathbb F_\ell\), then \(S^{-1}\) is integral and

\[
\boxed{
\gamma_{p-1}
\equiv
\lambda|_{\overline K}\,S_0^{-1}\overline y_Q
\pmod\ell.
}
\tag{15}
\]

Therefore a sufficient exact cofactor criterion is

\[
\det S_0\ne0
\quad\text{and}\quad
\lambda|_{\overline K}S_0^{-1}\overline y_Q\ne0.
\tag{16}
\]

Condition (16) is formally sufficient for an \(\ell\)-adic unit endpoint. However, the correlated identity (18) below shows that its second part always vanishes in the separated range. It is therefore not an available nonvanishing criterion here; the actual next coefficient is (21).

## Correlated endpoint cancellation and the next coefficient

In the separated range (5), one has \(4\le m\le p-2\). Therefore \(\lambda\) annihilates \(W\), because \(E_r[1]=\binom2r=0\) for every high generator \(r\ge m\). It descends to a functional \(\lambda_Q\) on \(Q\).

Let \(K_{\mathrm{low}}\) be the bounded-part summand in (2). The exact regular operator satisfies

\[
\lambda L F=0\quad(F\in K_{\mathrm{low}}),
\qquad Lp_p=p_p.
\]

For the first assertion, only \(r=0,1,2\) can survive evaluation of \(E_r\). On a monomial input of degree \(p\), the corresponding nonzero evaluation requires respectively the partition \((p)\), \((p-1,1)\), or \((p-2,2)\). None occurs in \(K_{\mathrm{low}}\), because all its parts are strictly below \(m\le p-2\). The second assertion follows from \(d_rp_p=0\) for \(0<r<p\).

Consequently,

\[
\boxed{
\lambda_QS_0=\lambda|_{\overline K},
\qquad
\lambda_Q\overline y_Q=0.
}
\tag{17}
\]

The last equality is \(\lambda(e_p)=0\), together with \(\lambda(W)=0\). If \(S_0\) is invertible, (17) forces

\[
\lambda|_{\overline K}S_0^{-1}\overline y_Q
=\lambda_Q\overline y_Q=0.
\tag{18}
\]

Thus the reduced endpoint in (15) vanishes identically. The second part of the formal criterion (16) cannot hold in this separated range. Under the \(S_0\)-unit hypothesis, the actual conclusion is \(\gamma_{p-1}\in\ell R\).

There is an exact next-coefficient formula. Let

\[
\delta=(\lambda T)|_F.
\]

In the monomial basis of \(F\), its only nonzero coordinates are

\[
\boxed{
\delta(m_{(p-1,1)})=\frac1{p-1},
\qquad
\delta(m_{(p-2,2)})
=\frac1{(p-1)(2p-3)}.
}
\tag{19}
\]

The same evaluation argument proves (19), now retaining the two allowed fast basis vectors. Both scalars are \(\ell\)-adic units in the separated range.

Write the exact slow component of the solution as

\[
k=S^{-1}
\left(y_Q-\ell D(A+\ell B)^{-1}y_W\right).
\]

Its fast component is

\[
x=\ell(A+\ell B)^{-1}(y_W-Ck).
\]

Since \(\lambda|_F=0\), the original scalar is \(\gamma_{p-1}=\lambda|_Kk\). Applying \(\lambda\) to \(T(x+k)=e_p\), and using \((\lambda T)|_K=\lambda|_K\), gives \(0=\delta x+\gamma_{p-1}\). Hence the exact formula is

\[
\boxed{
\gamma_{p-1}
=
\ell\,\delta(A+\ell B)^{-1}(Ck-y_W).
}
\tag{20}
\]

Formula (20) is valid over the fraction field without an \(S_0\)-unit assumption. If \(S_0\) is a unit, then \(k\in K\), \(\gamma_{p-1}/\ell\in R\), and reduction yields

\[
\boxed{
\frac{\gamma_{p-1}}{\ell}
\equiv
\overline\delta\,\overline A^{-1}
\left(\overline C\,S_0^{-1}\overline y_Q-\overline y_W\right)
\pmod\ell.
}
\tag{21}
\]

The two terms on the right come from the same actual input decomposition and Schur solution. They cannot be assessed independently or replaced by a generic quotient functional. Nonvanishing of (21), together with the \(S_0\)-unit hypothesis, would prove \(v_\ell(\gamma_{p-1})=1\); no such nonvanishing is asserted here.

## The overlap outside the separated range

For general \(m\), the channel factorization still consists of \(\mathscr U\), a diagonal unit matrix, and \(\mathscr D\), and the forced lattices remain exactly (2)--(3). When two distinct high generator degrees \(r,u\) can satisfy \(r+u\le p\), the multiplication channels have genuine relations such as

\[
E_r(E_uG)-E_u(E_rG)=0.
\]

The deletion coordinates have the corresponding compatibility
\(d_ud_rF=d_rd_uF\). Thus treating the channel direct sum itself as a basis would discard actual relations. In this region, even the induced residue map (4) needs a transversality argument before the Schur reduction (8) can be asserted with a unit fast block.

The separated range (5) avoids these relations for a proved degree reason. It does not settle the rest of the interval by extrapolation.

## Remaining arithmetic question

The result is an exact prime-adic quotient mechanism, with a proved fast isomorphism in (5), rather than a residue-rank observation alone. The actual quotient endpoints cancel modulo \(\ell\), as (17)--(18) show. If the square quotient (10) is a unit, the remaining nonvanishing question is the correlated next coefficient (21).

Neither the required \(S_0\)-unit statement nor the nonvanishing of (21) has been proved here. In particular, the source bound and target quotient do not justify replacing (10) by a smaller critical determinant. No further nonzero \(\gamma_{p-1}\), full projected-power determinant theorem, or RC conclusion is asserted. No prime enumeration, finite-\(p\) instance, numerical rank, result-record edit, or repository commit is made.
