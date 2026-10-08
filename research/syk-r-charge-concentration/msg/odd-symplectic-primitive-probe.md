# Primitive Schur formula for an odd-dimensional strong seed

This note extends the dimension-dependent calculation in the upstream [symplectic Schur source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and [its independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md). Those sources treat the boundary \(m=3k\); the calculation below allows every \(m\ge3k\). No numerical certificate was replayed or enlarged, and no accepted source was changed.

The conclusions concern this special symplectic ansatz. They neither prove universal strong-seed existence nor refute generic RC.

## Setup and convention

Let

\[
p=2k\ge2,\qquad
N=2m+1,\qquad
q=N-2p>p.
\]

The last condition is equivalent to \(m\ge3k\). Write \(V=W\oplus\mathbb CZ\), let \(z(Z)=1\), and take a symplectic covector form \(\omega\in\Lambda^2W^*\), with \(\dim W=2m\). Consider

\[
F=\omega^p+z\wedge\eta,\qquad
\eta\in\Lambda^{2p-1}W^*.
\]

Use Darboux covectors \(a_i,b_i\), dual vectors \(e_i,f_i\), and the conventions

\[
\omega=\sum_i a_i\wedge b_i,\qquad
\Pi=\sum_i e_i\wedge f_i,\qquad
\iota_{\sharp\alpha}\omega=\alpha,
\]

so \(\sharp a_i=-f_i\), \(\sharp b_i=e_i\), and \(\sharp\omega=\Pi\). Set

\[
L=\omega\wedge-,\qquad
\Lambda=\iota_\Pi,\qquad
\mathrm{vol}_W=\frac{\omega^m}{m!},
\qquad
\mathcal F(\alpha)=\iota_{\sharp\alpha}\mathrm{vol}_W.
\]

Contraction of a wedge uses \(\iota_{u\wedge v}=\iota_v\iota_u\).

The contraction middle map \(T_F:\Lambda^pV\to\Lambda^pV^*\) is symmetric because \(p\) is even. In the decomposition \(\Lambda^pW\oplus Z\wedge\Lambda^{p-1}W\), its matrix is

\[
T_F=
\begin{pmatrix}
A&B_\eta\\
B_\eta^t&0
\end{pmatrix},
\qquad
A(u)=\iota_u\omega^p,\qquad
B_\eta(v)=\iota_v\eta.
\tag{1}
\]

The sign in the second block is positive: contraction by \(Z\) first in \(z\eta\) gives \(\eta\), and moving an even number \(p\) of old contractions past \(z\) gives the same sign in the transposed block.

## General primitive eigenvalue

Identify the source of \(A\) with \(\Lambda^pW^*\) by \(\sharp\), and write

\[
A_J(\alpha)=\iota_{\sharp\alpha}\omega^p.
\]

The primitive decomposition is

\[
\Lambda^pW^*
=\bigoplus_{j=0}^k L^jP^{p-2j}.
\]

On the \(j\)-th summand the eigenvalue is

\[
\boxed{\displaystyle
\lambda_j
=(-1)^{k-j}p!\binom{m-p+j}{j}.}
\tag{2}
\]

Here is a direct contraction check. Let \(\rho_\ell\) be primitive, with \(\ell=p-2j\). On the primitive highest-weight vector \(a_1\wedge\cdots\wedge a_\ell\), direct contraction gives

\[
\iota_{\sharp\rho_\ell}\omega^p
=
(-1)^{\ell(\ell-1)/2}
\frac{p!}{(p-\ell)!}\,
L^{p-\ell}\rho_\ell.
\]

Equivariance extends the identity to the primitive summand. Since \(p-\ell=2j\), applying \(\Lambda^j\) and using the symplectic lowering identity gives

\[
\Lambda^j(L^{2j}\rho_\ell)
=
\frac{(2j)!}{j!}
\frac{(m-p+j)!}{(m-p)!}\,
L^j\rho_\ell.
\]

Combining the factors, and noting \((-1)^{\ell(\ell-1)/2}=(-1)^{k-j}\), yields (2). Every eigenvalue is nonzero.

The same calculation is consistent with the star formula

\[
\mathcal F(L^a\rho_\ell)
=
(-1)^{\ell(\ell-1)/2}
\frac{a!}{(m-\ell-a)!}\,
L^{m-\ell-a}\rho_\ell
\tag{3}
\]

and the operator identity

\[
A_J=\frac{p!}{(m-p)!}\,\mathcal F L^{m-p}.
\tag{4}
\]

In (4), applying (3) to \(L^{m-p+j}\rho_\ell\) returns \(L^j\rho_\ell\), with the factorial ratio in (2). Thus the star convention and the direct contraction computation agree.

For example, the formulas at \(p=2\) are \(-2\) and \(2(m-1)\); at \(p=4\) they are \(24\), \(-24(m-3)\), and \(24\binom{m-2}{2}\). At \(m=3k\), (2) reduces exactly to the upstream formula.

## Exact Schur criterion

On the same source summands, \(L\Lambda\) has distinct eigenvalues

\[
\mu_j=j(m-p+j+1).
\]

Hence the projectors \(P_j\) are the corresponding Lagrange interpolation polynomials in \(L\Lambda\). With the degree-\(p\) symplectic pairing

\[
b_\omega(\alpha,\beta)=\beta(\sharp\alpha),
\]

the Lefschetz summands are orthogonal and this pairing is symmetric. The exact residual form is therefore

\[
\boxed{\displaystyle
S_\eta(v,w)
=\frac1{p!}\sum_{j=0}^k
\frac{(-1)^{k-j}}{\binom{m-p+j}{j}}\,
b_\omega\!\left(
P_j\iota_v\eta,\,
P_j\iota_w\eta
\right).}
\tag{5}
\]

The Schur complement itself is \(-S_\eta\). In particular,

\[
\operatorname{nullity}T_F
=\operatorname{nullity}S_\eta.
\]

The exact analytic condition is that \(B_\eta\) be injective and its image be nondegenerate for the \(A^{-1}\) pairing. Injectivity alone is insufficient. The alternating primitive coefficients in (5) do not supply a positivity argument.

## General primitive obstruction

The complete Lefschetz decomposition of \(\eta\) can be written

\[
\eta=\sum_{h=0}^{H}
L^{p-h-1}\rho_{2h+1},
\qquad
H=\min(p-1,m-p),
\qquad
\rho_{2h+1}\in P^{2h+1}.
\tag{6}
\]

All factorials and Lefschetz powers below are nonnegative in this range. Formula (3) gives

\[
\mathcal F\!\left(L^{p-h-1}\rho_{2h+1}\right)
=
(-1)^h
\frac{(p-h-1)!}{(m-p-h)!}
L^{m-p-h}\rho_{2h+1}.
\tag{7}
\]

Using \(\mathrm{vol}_V=z\wedge\mathrm{vol}_W\), and identifying old vectors and covectors by \(\sharp\), the odd form volume-dual to \(F\) is

\[
\widetilde C
=
\frac{p!}{(m-p)!}\,z\wedge L^{m-p}
-\mathcal F\eta.
\tag{8}
\]

In (8), \(L^a\) in a form denotes \(\omega^a\). The minus sign occurs because the old component has odd degree and its contraction passes through \(z\). With these conventions \(\mathcal F^2=1\), so (8) also follows by applying (3) twice.

If the largest nonzero \(h\) in (6) is \(h_0\le k-1\), then

\[
\widetilde C
=\omega^{m-p-h_0}\wedge\kappa_{2h_0+1},
\qquad
\kappa_{2h_0+1}\ne0.
\tag{9}
\]

The \(z\)-component ensures that the remaining odd factor is nonzero. Its degree is at most \(p-1\), and its square is zero. Thus its products into degree \(p\) are annihilators of \(\widetilde C\).

It follows that a necessary condition for a strong seed in this ansatz is a nonzero primitive component of order at least \(p+1\):

\[
\rho_{2h+1}\ne0\quad\text{for some }h\ge k.
\tag{10}
\]

At the boundary \(m=3k\), the largest available \(h\) is \(k\), so (10) reduces to the upstream top-primitive condition. In larger dimensions it is the lower bound (10), not a demand that the absolute highest available primitive component be nonzero. If \(\eta=0\), the leading form in (8) already has a linear odd factor and is singular.

## Cubic-power specialization

Suppose

\[
\eta=L^{p-2}\alpha_3,\qquad
\alpha_3=\rho_3+L\ell,
\]

where \(\rho_3\) is primitive. Then (3) gives

\[
\mathcal F\eta
=
-\frac{(p-2)!}{(m-p-1)!}\,L^{m-p-1}\rho_3
+
\frac{(p-1)!}{(m-p)!}\,L^{m-p}\ell.
\]

Consequently (8) has the exact form

\[
\widetilde C
=
\omega^{m-p-1}\wedge\kappa_3
=
\omega^{(q-3)/2}\wedge\kappa_3,
\tag{11}
\]

where

\[
\kappa_3=
\frac{p!}{(m-p)!}\,z\wedge\omega
+
\frac{(p-2)!}{(m-p-1)!}\rho_3
-
\frac{(p-1)!}{(m-p)!}\,\omega\wedge\ell
\ne0.
\]

For \(p\ge4\), the subspace \(\kappa_3\wedge\Lambda^{p-3}V\) lies in the degree-\(p\) kernel. Its dimension is at least \(\binom{N-3}{p-3}\). Indeed, fix a nonzero monomial coefficient \((\kappa_3)_I\), and restrict the multiplication matrix to columns \(J\subset[N]\setminus I\), \(|J|=p-3\), and rows \(I\cup J\). This is a diagonal square minor with nonzero diagonal entries: a cross-incidence would require \(J'\subseteq J\), hence \(J'=J\).

Thus the uniform quantitative obstruction is

\[
\boxed{\displaystyle
\operatorname{nullity}T_F
=\operatorname{nullity}S_\eta
\ge\binom{N-3}{p-3}
\qquad(p\ge4).}
\tag{12}
\]

At \(p=2\), the cubic factor has degree larger than the source, and this argument supplies no kernel. No assertion for that case is inferred from (12).

## A separate mixed-input obstruction

A high primitive component does not remove every structural obstruction. Let \(W=X\oplus Y\), and suppose

\[
\eta=\eta_X+\eta_Y,\qquad
\eta_X\in\Lambda^{2p-1}X^*,\qquad
\eta_Y\in\Lambda^{2p-1}Y^*.
\tag{13}
\]

Any \((p-1)\)-vector using at least one vector from each block contracts both summands to zero. Hence it lies in \(\ker B_\eta\subseteq\ker S_\eta\). If \(\dim X=\dim Y=m\), this gives

\[
\boxed{\displaystyle
\operatorname{nullity}S_\eta
\ge
\binom{2m}{p-1}-2\binom m{p-1}.}
\tag{14}
\]

For \(p\ge4\), the right side is positive. This includes zero pure components; if a block is too small for a nonzero \((2p-1)\)-form, its component is simply zero.

In the symplectic type splitting where \(\omega\) has bidegree \((1,1)\), nonzero pure-type components in (13) are primitive. When \(m\ge2p-1\), they can therefore have primitive order \(2p-1>p\), satisfying (10), while the mixed-input obstruction (14) still forces singularity. This supplies a failure mechanism beyond the low-primitive common-factor test.

## Invariance under the linear primitive component

There is an exact invariance that can be useful when testing candidates. For any \(\ell\in W^*\), adding \(L^{p-1}\ell\) to \(\eta\) leaves \(S_\eta\) unchanged.

To see this with constants, take \(w\in W\), set \(\ell=\iota_w\omega\), and apply the shear \(Z\mapsto Z+w\), fixing \(W\). Its pullback sends

\[
\omega^p+z\eta
\longmapsto
\omega^p+z\bigl(\eta+pL^{p-1}\ell\bigr).
\]

On the middle source, the shear has block matrix

\[
G=
\begin{pmatrix}I&T_w\\0&I\end{pmatrix},
\qquad
T_w(v)=w\wedge v.
\]

Thus \(B_\eta\) changes to \(B_\eta+AT_w\). The lower-right block in \(G^tT_FG\) remains zero because both source vectors contain the same vector \(Z+w\). Separately \(T_w^tAT_w=0\) because both contractions contain \(w\). It follows that

\[
T_w^tB_\eta+B_\eta^tT_w=0,
\]

and therefore

\[
(B_\eta+AT_w)^tA^{-1}(B_\eta+AT_w)
=B_\eta^tA^{-1}B_\eta.
\tag{15}
\]

Since \(\omega\) is nondegenerate and \(p\ne0\), this proves the asserted invariance for arbitrary \(L^{p-1}\ell\). In particular, adding such a component cannot repair either the cubic-power obstruction or the mixed-input obstruction after the latter has been established.

The unresolved analytic step remains finding a family whose constrained image is nondegenerate in (5); the formulas and exclusions above do not provide that family.
