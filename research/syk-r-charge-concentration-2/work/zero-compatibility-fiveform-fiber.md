# Five-form fiber of zero compatibility

Date: 2026-10-23. Author: Lacia research team.

Status: an exact coefficient-fiber reduction and a uniform bound on its remaining cycle kernel, not independently reviewed. The bound does not eliminate zero compatibility in general or prove four-column separation.

The separate [uniform witness](paired-cube-zero-compatibility-witness.md) now proves generic elimination of zero compatibility for every odd $q\ge5$. This note preserves an exact fiber identity and estimates that do not require that witness.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, numerical rank calculation, or enumeration was used. The calculation retains the actual cycle condition in [the zero-compatibility residual](four-column-compatibility-net.md#zero-compatibility-and-the-remaining-alternative).

## Fixed residual space

Write

\[
q=2s+3\ge7,\qquad m=3q-1=6s+8,\qquad n=m/2,
\]

and let \(L\) denote multiplication by a fixed symplectic two-form on \(W\). Put \(D_0=L^{s-1}\). The relevant ambient Lefschetz splitting is

\[
\Lambda^{2q-4}W
=D_0\Lambda^{q+1}W\oplus\mathcal K,
\qquad
\mathcal K=\ker(L:\Lambda^{2q-4}W\to\Lambda^{2q-2}W)
=L^{s-2}\mathcal P^{q+3}.
\tag{1}
\]

Here \(\mathcal P^j\) is the primitive degree-\(j\) representation for the fixed symplectic form. Let \(\pi_{\mathcal K}\) be the projection associated with (1).

Choose \(\beta_0\in\Lambda^qW\) on the almost-Lefschetz coefficient open, so the map

\[
F_{\beta_0}:\mathcal H\longrightarrow\mathcal K,
\qquad
\mathcal H=\Lambda^{q-4}W/D_0W,
\qquad
[h]\longmapsto-\pi_{\mathcal K}(\beta_0h)
\tag{2}
\]

is injective. Indeed, its kernel is exactly the boundary-alignment assertion for \(D_0\) in source degree \(q+1\).

Fix three further quadrics \(Q_2,Q_3,Q_4\). They need not have special rank for this note. The space of possible zero-compatibility residuals before imposing the cycle condition is the fixed linear space

\[
\mathcal R
=F_{\beta_0}(\mathcal H)
\cap\bigcap_{i=2}^4\operatorname{Ann}(Q_i)^{2q-4}
\subseteq\mathcal K.
\tag{3}
\]

Thus the actual lift condition is included in \(\mathcal R\); it is not replaced by the larger ambient joint-annihilator space.

For each \(r\in\mathcal R\), its class \([h]\in\mathcal H\) is unique. Choose a representative \(h\), and let \(a_0\in\Lambda^{q+1}W\) be the unique solution of

\[
r=D_0a_0-\beta_0h.
\tag{4}
\]

The map

\[
T_0:\mathcal R\longrightarrow\mathcal Y:=\Lambda^{2q+1}W,
\qquad T_0(r)=\beta_0a_0
\tag{5}
\]

is well-defined and linear. Changing \(h\) by \(D_0v\) changes \(a_0\) by \(\beta_0v\), which leaves (5) unchanged because \(\beta_0^2=0\).

## Exact coefficient fiber

For \(\gamma\in\Lambda^5W\), set

\[
\beta_\gamma=\beta_0+D_0\gamma.
\]

The map (2), and hence the entire residual space (3), is unchanged:

\[
F_{\beta_\gamma}=F_{\beta_0}.
\tag{6}
\]

Indeed, \(D_0\gamma h\) lies in the first summand of (1). With \(r,h,a_0\) as above, put

\[
a_\gamma=a_0+\gamma h.
\]

Then

\[
r=D_0a_\gamma-\beta_\gamma h,
\qquad
\boxed{\quad
\beta_\gamma a_\gamma=T_0(r)+\gamma r.
\quad}
\tag{7}
\]

To prove the second equality, expand the left side. Since \(\gamma\) is odd, \(\gamma^2=0\), and the two cross terms are

\[
\beta_0\gamma h+D_0\gamma a_0
=\gamma(D_0a_0-\beta_0h)=\gamma r.
\]

Thus the remaining **actual** cycle equation is an affine linear family on the fixed residual space:

\[
T_\gamma(r):=T_0(r)+\gamma r=0.
\tag{8}
\]

This is stronger than retaining only \(\beta_\gamma r=0\). In fact

\[
\beta_\gamma r=D_0T_\gamma(r),
\]

and multiplication by \(D_0\) on \(\mathcal Y\) need not be injective.

## Fixed output component

Because every \(r\in\mathcal R\) is annihilated by all four quadrics \(Q_1=L,Q_2,Q_3,Q_4\), all varying terms \(\gamma r\) lie in

\[
\mathcal J=\bigcap_{i=1}^4\operatorname{Ann}(Q_i)^{2q+1}.
\tag{9a}
\]

For the invariant tensor estimate below, this subspace is contained in the irreducible ambient space

\[
\mathcal T
=\ker(L:\Lambda^{2q+1}W\to\Lambda^{2q+3}W)
=L^{s+3}\mathcal P^{q-2}.
\tag{9}
\]

The image of (8) in \(\mathcal Y/\mathcal J\) is therefore independent of \(\gamma\). Define

\[
\mathcal R_0
=\ker\!\left(\mathcal R\xrightarrow{T_0}\mathcal Y/\mathcal J\right),
\qquad d_0=\dim\mathcal R_0.
\tag{10}
\]

Equivalently, \(\mathcal R_0\) is cut out by the four fixed equations \(Q_iT_0(r)=0\). These are linear in the residual and retain their actual dependence on \(\beta_0\). Every cycle residual belongs to \(\mathcal R_0\), and (8) restricts to an affine family \(\mathcal R_0\to\mathcal J\subseteq\mathcal T\). Using \(\mathcal J\) here retains the three additional fixed output constraints beyond the \(L\)-annihilator. The variation factors through

\[
\Gamma=\Lambda^5W/L\Lambda^3W\cong\mathcal P^5,
\tag{11}
\]

because \((L\xi)r=0\). These ineffective directions recover the larger-power coefficient invariance already present in the full middle operator.

Put

\[
C=\dim\mathcal K
=\binom m{q+3}-\binom m{q+1},
\qquad
t=\dim\mathcal T
=\binom m{q-2}-\binom m{q-4},
\qquad
R=\binom{q+3}{5}.
\tag{12}
\]

## Kernel bound

**Theorem.** For a generic five-form parameter \(\gamma\), let \(k=\dim\ker T_\gamma\). Then

\[
\boxed{\qquad
k\le\frac{C}{C+t}\,d_0<\frac{32}{33}\,d_0
\qquad(d_0>0).
\qquad}
\tag{13}
\]

If \(k>0\), there is also the bound

\[
\boxed{\qquad k\le d_0-\binom{q+3}{5}.\qquad}
\tag{14}
\]

In particular, \(d_0\le\binom{q+3}{5}\) is a sufficient condition for generic elimination of zero compatibility in this coefficient fiber.

Since \(d_0\le\dim\mathcal R\le\dim\mathcal H\), the uniform bound also gives

\[
\boxed{\qquad
k<\frac{32}{33}\left(\binom m{q-4}-m\right).
\qquad}
\tag{14a}
\]

The sharper parameter is \(d_0\), which retains both the three extra annihilator equations and the four fixed output equations.

To prove the theorem, first consider the actual equivariant multiplication tensor

\[
\Gamma\otimes\mathcal K\longrightarrow\mathcal T,
\qquad (\gamma,r)\longmapsto\gamma r.
\tag{15}
\]

Its three slots are irreducible symplectic representations. It is nonzero, as the explicit calculation below also shows. Invariant Hermitian inner products for a compact symplectic subgroup therefore give scalar Gram operators in all three slots.

Choose \(\gamma\) where the rank of the affine map (8) on \(\mathcal R_0\) is maximal, and put

\[
K_\gamma=\ker T_\gamma,
\qquad I_\gamma=\operatorname{im}(T_\gamma|_{\mathcal R_0}),
\qquad \rho=\dim I_\gamma=d_0-k.
\]

Differentiating a local kernel section in every direction \(\dot\gamma\in\Gamma\) gives

\[
\dot\gamma r+T_\gamma(\dot r)=0.
\]

The space \(\mathcal R_0\) is fixed over the fiber, so \(\dot r\in\mathcal R_0\). Consequently

\[
\boxed{\qquad \Gamma K_\gamma\subseteq I_\gamma.\qquad}
\tag{16}
\]

The tensor (15) vanishes on the full coefficient slot, \(K_\gamma\), and \(I_\gamma^\perp\). The scalar-Gram projection inequality gives

\[
1+\frac{k}{C}+\frac{t-\rho}{t}\le2,
\qquad\text{hence}\qquad \rho\ge\frac tC k.
\tag{17}
\]

Using \(\rho=d_0-k\) proves the first inequality of (13).

For the second estimate, every nonzero \(r\in\mathcal K\) satisfies

\[
\operatorname{rank}(\Gamma\xrightarrow{\,r\,}\mathcal T)
\ge\binom{q+3}{5}.
\tag{18}
\]

Indeed, irreducibility allows a projective symplectic orbit degeneration to

\[
r_* = L^{s-2}e_1\cdots e_{q+3}.
\]

For each five-subset \(J\subseteq\{1,\ldots,q+3\}\), take \(\gamma_J=f_J\), a primitive five-form. Up to a nonzero scalar and sign,

\[
\gamma_Jr_*=L^{s+3}e_{\{1,\ldots,q+3\}\setminus J}.
\tag{19}
\]

The five occupied pairs and the \(s-2\) pairs supplied by the power of \(L\) fill the complement of the displayed primitive \((q-2)\)-form. Distinct \(J\) give independent images. Rank can only decrease in the projective limit, proving (18). If \(k>0\), choose a nonzero \(r\in K_\gamma\); equations (16) and (18) imply \(\rho\ge R\), proving (14).

Finally, adjacent-binomial ratios simplify to

\[
\frac tC
=\frac{(q+5)(q-1)(q+2)(q+3)}
{4(q-5)(2q-1)(2q+1)(2q+3)}
>\frac1{32}.
\tag{20}
\]

After clearing positive denominators, the strict inequality is

\[
100q^3+230q^2-15q-255>0,
\]

which holds throughout \(q\ge7\). This gives the strict fraction in (13).

## Scope

On the lower-gap open, the actual zero-compatibility cohomology space for the coefficient \(\beta_\gamma\) is identified with \(\ker T_\gamma\): the residual determines \([h]\) and then \([a_\gamma]\) by (4) and (7), while a zero residual is a boundary by almost-Lefschetz alignment. Conversely, (7) gives a cycle, and \(Q_ir=0\) gives the actual division primitives \(Q_ih\), whose compatibility representatives vanish. If the starting coefficient fiber meets the other required coefficient opens, their intersection with the maximal-rank fiber open remains nonempty. In particular one may start with \(\beta_0\) on those opens.

When \(q=5\), the residual is already zero: its degree is six, and multiplication by a symplectic form is injective there. The construction above addresses the nontrivial range \(q\ge7\).

The theorem reduces a fixed positive fraction of the unresolved linear residual space and supplies the additional rank threshold (14). It does not bound \(d_0\) below that threshold. A full exclusion still requires control of the fixed component in (10), the stacked residual space in (3), or stronger rank information for the actual restricted five-form action.
