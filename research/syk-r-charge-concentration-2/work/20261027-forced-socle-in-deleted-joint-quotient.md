# Forced socle in the deleted joint quotient

Date: 2026-10-27. Author: Lacia research team.

Status: a generic obstruction to the proposed deleted-socle vanishing statement on the fixed symplectic-power family, awaiting independent review. It also forces penultimate socle in sufficiently large polynomial degrees of the Cartan quotient. It does not settle polynomial degree two or the original concentration conjecture.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The sole coefficient-rank input is the established one-deletion top joint injection. No second-deletion top injection, finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement and scope

Let

\[
q=2s+3\ge7,\qquad N=\dim W=3q-3,
\qquad E=\Lambda W,\qquad D=L^s,
\]

where \(L\) is symplectic. For actual coefficients

\[
\alpha\in E_{q-1},\qquad \beta\in E_q,
\qquad Q=E/(D,\alpha,\beta),
\]

put

\[
T=2q-4,\qquad t=T-1=2q-5.
\]

**Theorem.** For every fixed nonzero vector \(e\in W\), on the nonempty actual coefficient open supplied by the one-deletion joint injection,

\[
\boxed{\qquad
\dim\operatorname{Soc}(Q/(e))_t
\ge \binom N{q-3}-1>0.
\qquad}
\tag{1}
\]

Thus the proposed generic vanishing of this deleted penultimate socle is false. The statement concerns generic \((\alpha,\beta)\) with \(D=L^s\) fixed. No promotion of this positive-kernel result to generic unrestricted \(D\) is claimed.

## Odd extension after deletion

Choose the symplectic partner \(f\) of \(e\), and write

\[
W=U\oplus\langle e,f\rangle,
\qquad L=L_U+ef,
\qquad \dim U=N-2.
\]

After killing \(e\), define

\[
B=\Lambda U/(L_U^s),\qquad
A=B\oplus fB=B\otimes\Lambda(f).
\]

The symplectic half-dimension of \(U\) is \(3s+2\), so Lefschetz decomposition gives

\[
B_{>t}=0,\qquad t=4s+1=2q-5,
\qquad A_T=fB_t.
\tag{2}
\]

Write the actual deleted coefficients, with \(f\) on the left, as

\[
\overline\alpha=\alpha_0+f\alpha_1,
\qquad
\overline\beta=\beta_0+f\beta_1.
\tag{3}
\]

Their respective coefficient degrees in \(B\) are

\[
\deg(\alpha_0,\alpha_1,\beta_0,\beta_1)
=(q-1,q-2,q,q-1).
\]

Let \(\mathfrak a=(\overline\alpha,\overline\beta)\subset A\) and

\[
C=A/\mathfrak a=Q/(e).
\]

Set \(h=q-4\), so \(q-3=h+1\). In the degrees below \(q-3\), \(B\) agrees with \(\Lambda U\), while

\[
B_{q-3}=\Lambda^{q-3}U/\mathbb C L_U^s.
\tag{4}
\]

## The existing top injection

The established [fixed-vector joint injection](20261027-joint-strong-symbol-socle.md#fixed-vector-divisibility) is exactly injectivity of

\[
\Psi:
B_{q-3}\oplus B_{q-4}\oplus B_{q-4}\oplus B_{q-5}
\longrightarrow B_t,
\]

\[
\Psi(r,a,u,b)=
\alpha_1r+\alpha_0a+\beta_1u-\beta_0b.
\tag{5}
\]

Indeed, multiplying (3) by \(r+fa\) and \(u+fb\), respectively, gives in degree \(T\)

\[
\overline\alpha(r+fa)+\overline\beta(u+fb)
=f\bigl(\alpha_1r+\alpha_0a+\beta_1u-\beta_0b\bigr).
\tag{6}
\]

The terms without \(f\) lie in \(B_T=0\). The minus sign comes from the odd degree of \(\beta_0\). The scalar \(L_U^s\) ambiguity in the first source is already removed by (4). Equation (5) is the top injection after deleting \(e\), not an injection after a further vector deletion.

Let

\[
V=\operatorname{im}\Psi\subset B_t.
\tag{7}
\]

The four displayed images in (5) are therefore independent.

## Basic forced socle

Every element of \(B_t\) is annihilated by \(U\), already in \(A\). For \(r\in B_{q-3}\) and \(u\in B_{q-4}\), equation (2) gives

\[
f\alpha_1r=\overline\alpha r\in\mathfrak a,
\qquad
f\beta_1u=\overline\beta u\in\mathfrak a.
\]

Thus \(\alpha_1B_{q-3}+\beta_1B_{q-4}\) consists of pure-\(B\) socle representatives in degree \(t\).

If such a representative were zero in \(C_t\), its component without \(f\) would belong to

\[
\alpha_0B_{q-4}+\beta_0B_{q-5}.
\]

The independence in (5) excludes this unless the representative is zero. Consequently the basic mechanism already proves

\[
\dim\operatorname{Soc}(C)_t
\ge\binom{N-2}{q-3}-1+\binom{N-2}{q-4}.
\tag{8}
\]

The next step shows that all four summands of \(V\), not just these two, survive in the socle.

## Injection of the whole base top

**Lemma.** Under (5),

\[
\mathfrak a_t\cap B_t=0.
\tag{9}
\]

In particular, the entire base-top space \(B_t\) injects into \(C_t\).

To prove this, write a general degree-\(t\) relation as

\[
\overline\alpha(a+fb)+\overline\beta(c+fd),
\]

where

\[
a\in\Lambda^hU,\qquad
b,c\in\Lambda^{h-1}U,\qquad
d\in\Lambda^{h-2}U.
\]

Its coefficient of \(f\) is

\[
\Psi_{\mathrm{low}}(a,b,c,d)
=\alpha_1a+\alpha_0b+\beta_1c-\beta_0d
\in B_{t-1}.
\tag{10}
\]

Suppose (10) vanishes. For every \(x\in U\), multiplying on the left and retaining the exterior signs gives

\[
0=x\Psi_{\mathrm{low}}(a,b,c,d)
=\Psi(-xa,xb,xc,-xd).
\tag{11}
\]

Injectivity of (5) implies

\[
xa\in\mathbb C L_U^s,
\qquad xb=xc=xd=0.
\tag{12}
\]

For each nonzero \(x\), write \(xa=\lambda_xL_U^s\). Wedge once more with \(x\):

\[
0=\lambda_x xL_U^s.
\]

Lefschetz injectivity in degree one gives \(xL_U^s\ne0\), so \(\lambda_x=0\). Hence every vector annihilates each of \(a,b,c,d\) in the ordinary exterior algebra of \(U\). All their degrees are below \(\dim U\), so all four are zero. Thus \(\Psi_{\mathrm{low}}\) is injective.

If a relation in \(\mathfrak a_t\) lies in the pure base \(B_t\), its \(f\)-coefficient (10) is zero. The just-proved injection makes the entire relation zero, proving (9).

## Strengthened socle bound

For every \(z\in V\), equation (6) gives \(fz\in\mathfrak a\). Also \(Uz=0\) by (2). Therefore the injection (9) restricts to

\[
\boxed{\qquad V\hookrightarrow\operatorname{Soc}(C)_t.\qquad}
\tag{13}
\]

Its dimension is determined by the source of (5):

\[
\begin{aligned}
\dim V
&=\binom{N-2}{q-3}-1
+2\binom{N-2}{q-4}
+\binom{N-2}{q-5}\\
&=\binom N{q-3}-1.
\end{aligned}
\tag{14}
\]

This proves (1). The obstruction is forced by the same actual injection that controls the top coefficient images; it does not require a new coefficient witness.

## Generic vector and polynomial degree

The forced socle also has a consequence for the entire polynomially graded Cartan quotient. Fix coefficients in a nonempty open for which (5) holds at a chosen nonzero vector \(e_0\). The relevant deleted matrix can be written rationally in the vector on a suitable coordinate chart. A maximal minor nonzero at \(e_0\) is not identically zero as a function of the vector. Therefore the same coefficient pair satisfies the injection for a generic vector. This deduction requires neither a common open for every nonzero vector nor an intersection of infinitely many vector-dependent opens.

Let

\[
S=\operatorname{Sym}(W^*),\qquad
\mathbb K=\operatorname{Frac}(S),\qquad
v\in S_1\otimes W,
\]

and form the finite bigraded \(S\)-module

\[
\mathcal M=(S\otimes Q)/v(S\otimes Q).
\tag{15}
\]

Its polynomial-degree-\(d\) part is \(C_d(Q)\), and localization gives

\[
\mathcal M\otimes_S\mathbb K
\cong Q_{\mathbb K}/(v).
\tag{16}
\]

Define the exterior-degree-\(t\) socle module

\[
\mathcal N_t=
\ker\bigl[\mathcal M_t
\longrightarrow W^*\otimes\mathcal M_{t+1}\bigr],
\tag{17}
\]

where the map records multiplication by every vector of \(W\). Localization is exact and commutes with this finite kernel. Applying (13)--(14) over \(\mathbb K\) therefore gives the canonical rank bound

\[
\boxed{\qquad
\operatorname{rank}_S\mathcal N_t
=\dim_{\mathbb K}\operatorname{Soc}(Q_{\mathbb K}/(v))_t
\ge\binom N{q-3}-1.
\qquad}
\tag{18}
\]

A positive-rank finite graded \(S\)-module has a homogeneous element with zero annihilator. Multiplying such an element by powers of any fixed nonzero linear polynomial produces a nonzero element in every sufficiently large polynomial degree. Consequently there is an integer \(d_0\), not bounded by this argument, such that

\[
\boxed{\qquad
\operatorname{Soc}(C_d(Q))_{T-1}\ne0
\quad\text{for every }d\ge d_0.
\qquad}
\tag{19}
\]

Thus Cartan levelness in degree \(T\) for all polynomial degrees is generically false on the fixed symplectic-power family.

## Consequence and limitation

The deleted-socle criterion in the [symplectic quotient Cartan-level note](20261027-symplectic-quotient-cartan-level.md) is a sufficient condition. Its failure in (1) is not a converse argument proving failure of \(C_2(Q)\) levelness. Equation (19) supplies a separate localization argument for large polynomial degrees, but its threshold is uncontrolled.

In particular, this note does not prove \(\operatorname{Soc}(C_2(Q))_{T-1}\ne0\), does not locate the actual quadratic normal-form image inside a socle obstruction, and is not a counterexample to the original R-charge concentration conjecture. The established full linear resolution of the joint annihilator is compatible with these results: it permits the penultimate socle of the Cartan quotient. The remaining degree-two normal-detection problem is unchanged by a generic large-degree obstruction alone.

The [symplectic-contraction theorem](20261027-symplectic-contraction-penultimate-module.md) from this research batch sharpens the polynomial-degree conclusion. For \(k\in(\alpha,\beta)F_T\), the linear potential \(v\mapsto\iota_{\lambda(v)}k\), with \(\iota_{\lambda(v)}L=v\), defines a penultimate socle class in \(C_1(Q)\). Its evaluation at the deleted vector is the negative of the corresponding element of \(V\); the injection (9) supplies the survival step. Thus that construction gives a submodule of the socle module generated in polynomial degree one and of rank at least (18), including nonzero degree-two socle classes. The same theorem proves the full injective contraction map in every polynomial and exterior degree. It still does not place an actual quadratic residual in that submodule.
