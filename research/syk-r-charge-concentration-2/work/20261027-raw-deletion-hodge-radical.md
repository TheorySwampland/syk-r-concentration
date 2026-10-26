# Raw deletion and its Hodge radical

Date: 2026-10-27. Author: Lacia research team.

Status: an exact deletion identity and a uniform obstruction to pointwise raw-to-strong implication, awaiting independent review. On the established deleted-injection open for every \(s\ge3\), the fixed pure-Hodge raw condition has a radical of dimension at least \(\binom{3s+2}{s}^2-1\) after the strong directions are removed. This does not construct a full linear family solving the raw cubic identity. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Full coefficient deletion

Let \(q=2s+3\), \(\dim W=6s+6\), and split off a symplectic pair

\[
W=V\oplus\langle e,f\rangle,\qquad
L_W=L+ef,\qquad \dim V=6s+4=2m,
\qquad m=3s+2.
\]

Take \(e\) of Hodge type \((1,0)\), \(f\) of type \((0,1)\), and put

\[
D_W=L_W^s,\qquad D=L^s,\qquad
M=(D_W:\Lambda^{2s+3}W\longrightarrow\Lambda^{4s+3}W)^{-1}.
\tag{1}
\]

Retain the full actual even coefficient and source:

\[
\begin{aligned}
\alpha&=A+eC+fB+efH,\\
u&=u_0+eu_e+fu_f+efu_{ef},
\end{aligned}
\tag{2}
\]

where \(\deg\alpha=2s+2\), \(\deg u=2s\), and all displayed coefficients belong to \(\Lambda V\). If \(\alpha\) is primitive of Hodge type \((s+1,s+1)\), then

\[
B\in P^{s+1,s},\quad C\in P^{s,s+1},\quad H\in P^{s,s},
\qquad A=A_{\rm prim}-\frac{L H}{s+2},
\tag{3}
\]

with \(A_{\rm prim}\in P^{s+1,s+1}\). Indeed, global primitivity says \(\Lambda_VA=-H\) and \(\Lambda_VB=\Lambda_VC=\Lambda_VH=0\), while \(\Lambda_V(LH)=(s+2)H\). In particular, the actual deleted coefficient \(A\) need not itself be primitive.

## Exact raw operator

Set

\[
a=Au_0,\qquad b=Au_f+Bu_0.
\]

There is a unique decomposition

\[
b=Dr+L^{s-1}h,
\qquad r\in\Lambda^{2s+1}V,\quad h\in P_V^{2s+3}.
\tag{4}
\]

Write \(h=\pi(b)\) for this top primitive extraction. Also set

\[
M_V=(D:\Lambda^{2s+2}V\longrightarrow\Lambda^{4s+2}V)^{-1}.
\]

**Proposition.** For the full coefficient (2),

\[
\boxed{\quad
M((e\alpha)u)=\frac hs+eM_V(a)+efr,
\qquad
(e\alpha)M((e\alpha)u)=\frac1s(eA+efB)h.
\quad}
\tag{5}
\]

To verify the first identity, note that \((e\alpha)u=ea+efb\), \(Dh=0\), and

\[
D_W=D+sefL^{s-1}.
\]

Multiplication of the proposed inverse by \(D_W\) gives \(ea+ef(Dr+L^{s-1}h)\), which is the required input. Uniqueness follows from the central Lefschetz isomorphism (1). Multiplying the inverse by \(e\alpha=eA+efB\) kills its terms containing \(e\), leaving the second identity.

Thus the pointwise raw and strong conditions are respectively

\[
\boxed{\qquad
(e\alpha)M((e\alpha)u)=0
\ \Longleftrightarrow\ Ah=Bh=0,
\qquad
\alpha u\in(e,D_W)
\ \Longleftrightarrow\ h=0.
\qquad}
\tag{6}
\]

For the strong equivalence, after quotienting by \(e\), the part \(Au_0\) has degree \(4s+2\), above the top degree \(4s+1\) of \(\Lambda V/(D)\). The remaining top component is exactly \(fL^{s-1}h\).

## Actual alternating radical

On \(P=P_V^{2s+3}\), use the nondegenerate alternating pairing

\[
J(h,h')=\operatorname{top}_V(L^{s-1}hh').
\tag{7}
\]

It is alternating because \(2s+3\) is odd. Let

\[
\mathcal S=\operatorname{im}\left[
\Lambda^{2s-1}V\oplus
(\Lambda^{2s}V/\mathbb CD)
\xrightarrow{\ (u_f,u_0)\mapsto\pi(Au_f+Bu_0)\ }P
\right].
\tag{8}
\]

Perfect exterior pairing and \(Dh=0\) show that

\[
Ah=Bh=0\quad\Longleftrightarrow\quad h\in\mathcal S^{\perp_J}.
\]

Consequently the nonstrong part of the pointwise raw kernel maps exactly onto

\[
\boxed{\qquad \operatorname{rad}_J\mathcal S
=\mathcal S\cap\mathcal S^{\perp_J}.\qquad}
\tag{9}
\]

On the [deleted joint-injection open](20261027-deleted-hodge-primitive-injection.md), which is nonempty for every \(s\ge3\), the source in (8) is isomorphic to \(\mathcal S\). The corresponding quotient of source values \(u\) by the strong directions \(e\Lambda^{2s-1}W+\mathbb CD_W\) therefore identifies with (9). All these spaces use the same actual coefficient \(\alpha\).

## Uniform Hodge imbalance

The fixed-point radical has a large lower bound independent of parity. Parameterize the Hodge components in (8) by \(a+b=2s\), \(0\le a\le2s\). The target component has type \((a+2,b+1)\), hence Hodge weight

\[
\ell_a=2a-2s+1.
\]

On the injection open, its image dimension is

\[
d_a=\binom ma\left[\binom mb+\binom m{b-1}\right]-\delta_{a,s}.
\tag{10}
\]

The subtraction retains the removed scalar \(D\). The pairing (7) couples only opposite Hodge weights. The component opposite to \(a\) is indexed by

\[
a'=2s-a-1.
\tag{11}
\]

Use dimension zero for the absent index \(-1\). Put \(u_a=\binom ma\binom m{2s-a}\). For \(a\ge s\), the positive-weight excess is

\[
d_a-d_{a'}=u_a-u_{a+1}-\delta_{a,s}\ge0.
\tag{12}
\]

Indeed, the cross term \(\binom ma\binom m{b-1}\) cancels between the two dimensions, and the binomial product decreases after its center. At the center its decrease before subtracting one is \(3\binom ms^2/(2s+3)>1\).

The radical inside each positive-weight component has dimension at least its excess over the opposite component. Summing (12) telescopes and proves

\[
\boxed{\qquad
\dim\operatorname{rad}_J\mathcal S
\ge\binom{3s+2}{s}^{\!2}-1
\qquad(s\ge3).
\qquad}
\tag{13}
\]

Thus a pointwise raw-to-strong implication at a pure Hodge vector is impossible throughout this same coefficient injection open.

There is also an explicit extreme subspace. Set \(u_f=0\) and take \(u_0\in\Lambda^{2s}X_V\). Then

\[
h=\pi(Bu_0)\in P^{2s+2,1}.
\]

Both \(Ah\) and \(Bh\) vanish because their \(X_V\)-degree is \(3s+3>m\). Injection of (8) gives an actual radical subspace of dimension \(\binom{3s+2}{2s}\). This literal construction explains the highest-weight part of the obstruction without relying only on the dimension comparison.

## Supplemental parity

The dimension of the same image is

\[
\dim\mathcal S=\binom{6s+5}{2s}-1.
\tag{14}
\]

An odd value already forces a nonzero radical of the alternating pairing. The exact parity criterion is

\[
\boxed{\quad
\dim\mathcal S\text{ is odd}
\quad\Longleftrightarrow\quad
s\mathbin{\&}(2s+2)\ne0,
\quad}
\tag{15}
\]

where \(\&\) denotes binary bitwise intersection. To see this directly, modulo two the polynomial \((1+t)^N\) is the product of \((1+t^{2^j})\) over the nonzero binary digits of \(N\). Thus \(\binom Nk\) is odd precisely when the digits of \(k\) are contained in those of \(N\). Removing the last binary digit gives

\[
\binom{6s+5}{2s}\equiv\binom{3s+2}{s}\pmod2.
\]

The latter binomial is odd exactly when adding \(s\) and \(2s+2\) has no binary carry, equivalently when their bitwise intersection is zero. This proves (15). Infinite parity-obstructed families include \(s\equiv2\pmod4\) and \(s\equiv5\pmod8\). Bound (13) is stronger and applies to every \(s\ge3\), irrespective of this parity.

## Scope for the raw linear family

The extreme component above is invisible to every pure-\(X\) point test: if \(u(e)\in\Lambda^{2s}X\), then the raw expression at \(e\in X\) would have Hodge type \((3s+4,s+2)\), exceeding \(\dim X=3s+3\). Its vanishing therefore places no condition on that source component.

For a mixed vector \(v=e+tf\), the first nontrivial polarization instead has type \((3s+3,s+3)\). It couples the cross operator applied to this \(u(e)\) with the pure-\(e\) operator applied to the \((2s-1,1)\)-component of \(u(f)\). The mixed equations are therefore essential.

Neither the radical bound nor its extreme subspace supplies a linear map \(v\mapsto u(v)\) satisfying the raw identity for every mixed vector \(v\). Such a family must obey the full polarization constraints as the deleted spaces and their radicals vary. This note rules out pointwise pure-Hodge injection as a route from raw to strong, and leaves that global compatibility question open.
