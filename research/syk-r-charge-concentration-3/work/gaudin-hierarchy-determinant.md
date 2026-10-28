# Actual determinant at a hierarchical Gaudin boundary

Date: 2026-10-28. Status: the one-site pencil, Bethe correction, path-overlap discrepancy, and determinant-valuation identities below are proved. They obstruct a leading-path-only determinant argument. They do not prove that the first permitted determinant coefficient is nonzero; the full projected-power determinant and RC remain unresolved.

The unit entry and exact input were reread in full. Existing current and pinned hierarchy, Gaudin, and collision notes were searched before this continuation. The general principle that the inherited Vandermonde identity forces a determinant valuation is already known from the collision work. The new calculation here is at the one-site Gaudin boundary, with the actual Bethe-column normalization and every multiplication block retained. No finite-instance rank or numerical Bethe calculation is used.

## Source boundary and actual pencil

Fix $p\ge2$, $N=3p-1$, and write

$$
T_N=T'\otimes\mathbb C[z]/(z^2),\qquad
T'=T_{3p-2},\qquad z=z_N,
$$

$$
L'=\sum_{i<N}z_i,\quad f'=\sum_{i<N}f_i,\quad
W'=\sum_{i<N}a_i z_i,\qquad A=a_N.
$$

Primes on primitive spaces and projectors refer to $T'$. Set

$$
q=z-\frac{L'}p.
$$

The orthogonal branching decomposition is

$$
\boxed{P_p(T_N)=P'_p\oplus qP'_{p-1}.}
\tag{1}
$$

Indeed $f'(L'v)=pv$ for $v\in P'_{p-1}$, so $qv$ is primitive. The two summands are orthogonal and their dimensions add to $\dim P_p(T_N)$. Their induced norms satisfy

$$
\langle qv,qw\rangle=\frac{p+1}{p}\langle v,w\rangle.
\tag{2}
$$

Define three actual old-site coefficients

$$
H=\pi'_p(W'^p),\qquad
G=\pi'_{p-1}(W'^{p-1}),\qquad
Q=\pi'_{p-1}f'(W'^p).
$$

Projection onto (1), using (2), gives the exact identity

$$
\boxed{h(a)=H+qB(A),\qquad
B(A)=\frac{p^2}{p+1}AG-\frac{Q}{p+1}.}
\tag{3}
$$

For example, pairing $W'^p+pAzW'^{p-1}$ with $qv$ gives

$$
pA\langle G,v\rangle-\frac1p\langle Q,v\rangle.
$$

Dividing by the norm factor $(p+1)/p$ gives exactly (3). Thus $H,G,Q$ are correlated projections of one $W'$, not independent primitive coefficients.

Write a source vector as $u+qv$. Multiplication by (3) first gives

$$
\begin{aligned}
[z^0]h(u+qv)&=Hu-\frac{L'}p(Hv+Bu)+\frac{L'^2}{p^2}Bv,\\
[z^1]h(u+qv)&=Hv+Bu-\frac{2L'}pBv.
\end{aligned}
$$

Apply the fixed invertible target operation $(y_0,y_1)\mapsto(y_0+L'y_1/p,y_1)$. The complete critical square becomes

$$
\boxed{
\mathcal M(A)=
\begin{pmatrix}
M_H&-p^{-2}M_{L'^2B(A)}\\
M_{B(A)}&M_{H-2L'B(A)/p}
\end{pmatrix}:
P'_p\oplus P'_{p-1}\longrightarrow
T'_{2p}\oplus T'_{2p-1}.}
\tag{4}
$$

This is an exact affine pencil in $A$, with no omitted product or projection term. In particular its leading coefficient is the actual multiplication by $qG$, up to the fixed scalar $p^2/(p+1)$.

## The two Bethe branches

Choose the old sites in the common generic open where the two old singular sectors $P'_p$ and $P'_{p-1}$ have regular Bethe bases with nonzero norms. The [source-checked Bethe theorem and norm normalization](gaudin-mechanism.md#setup-and-source) apply to both sectors. Mukhin–Varchenko, [Theorem 6.1(ii)--(iv)](https://arxiv.org/html/math/0402349v1#S6.Thmtheorem6.1), explicitly gives nondegenerate critical points and the eigenbasis on this generic open. The implicit function theorem therefore gives the branches described below. Put $\epsilon=A^{-1}$.

For an old regular $p$-root solution $t^0$, all roots remain finite. Let

$$
u=\prod_{\alpha=1}^pB'(t^0_\alpha),\qquad
S_{p-1}=\sum_{\alpha=1}^p\prod_{\beta\ne\alpha}B'(t^0_\beta),
\quad
B'(t)=\sum_{i<N}\frac{z_i}{t-a_i}.
$$

The old on-shell equations imply $S_{p-1}\in P'_{p-1}$. One direct proof sums the ordinary off-shell deletion identity over the omitted root: the remaining ordered root-pair terms cancel in pairs.

Since $(t_\alpha-A)^{-1}=-\epsilon+O(\epsilon^2)$, the $z$ coefficient of the full vector is $-\epsilon S_{p-1}+O(\epsilon^2)$. In the decomposition (1), therefore,

$$
\boxed{v_+(A)=u_+(\epsilon)-\epsilon qS_{p-1}+O(\epsilon^2),
\qquad u_+(\epsilon)\in P'_p,\quad u_+(0)=u.}
\tag{5}
$$

The remainder in the second summand is $O(\epsilon^2)$; the first summand generally also has an $O(\epsilon)$ correction. Neither correction is being set to zero.

For an old regular $(p-1)$-root solution, there is one large root $t_*=Ax+O(1)$. Its scaled Bethe equation is

$$
\frac p x+\frac1{x-1}=0,
$$

so $x=p/(p+1)$. The derivative of this equation at that root is $-(p+1)^3/p\ne0$. The finite equations tend to the old $(p-1)$-root equations, and their Jacobian is nonsingular, proving existence of this branch. If $v\in P'_{p-1}$ is its old Bethe vector, then

$$
B(t_*)=-\frac{p+1}{A}q+O(A^{-2}),
$$

$$
\boxed{v_-(A)=-(p+1)\epsilon qv+O(\epsilon^2).}
\tag{6}
$$

The dimensions of these branches are

$$
d=\binom{3p-1}{p-1},\qquad
\nu=\binom{3p-2}{p-2},
$$

$$
\boxed{d_+=\dim P'_p=2\nu,\qquad
d_-=\dim P'_{p-1}=d-2\nu.}
\tag{7}
$$

The branches in (5) and (6) therefore supply all $d$ columns. If $V(A)$ is their coefficient matrix in any fixed source basis, then

$$
\boxed{\det V(A)=\epsilon^{d_-}\eta(\epsilon),\qquad\eta(0)\ne0.}
\tag{8}
$$

After dividing the second set of columns by $\epsilon$, their limits are the two old Bethe bases in the direct sum (1). This proves (8), including the nonzero unit.

## Half of the constant overlap is a transverse correction

The exact overlap from [the cyclic-vector calculation](gaudin-mechanism.md#an-exact-overlap) is

$$
c=(-1)^p(2p)!.
$$

On the finite-root branch (5), the old $p$-root overlap gives

$$
\langle H,u\rangle=(-1)^pp!(p)_p
=(-1)^pp(2p-1)!=\frac c2.
\tag{9}
$$

The partial-vector contraction recurrence in that same note, now with $N'=3p-2$ and $p$ roots, gives

$$
\langle G,S_{p-1}\rangle
=(-1)^{p-1}p!(p+1)_{p-1}
=(-1)^{p-1}(2p-1)!.
\tag{10}
$$

Combining (2), (3), and (5), the product of the growing coefficient with the small transverse Bethe component is

$$
\left\langle\frac{p^2}{p+1}AqG,-A^{-1}qS_{p-1}\right\rangle
=-p\langle G,S_{p-1}\rangle=\frac c2.
\tag{11}
$$

All other terms tend to zero or to (9). Hence the actual constant overlap is recovered as $c/2+c/2$. Replacing the finite-root Bethe column by its limiting coupling vector $u$ loses exactly half the overlap, for every regular old solution and every $p\ge2$.

On the large-root branch, the old overlap is

$$
\langle G,v\rangle
=(-1)^{p-1}(p-1)!(p+2)_{p-1}
=\frac{(-1)^{p-1}(2p)!}{p(p+1)}.
$$

The leading terms of (3) and (6), with the norm factor (2), give $-p(p+1)\langle G,v\rangle=c$. Thus the discrepancy is specific to how the finite and large branches mix with the growing coefficient, not a missing overall scalar normalization.

## The full form-factor determinant has a forced zero

Take the fixed monomial row basis $\beta_J=z_J$ of $T_{p-1}$, $|J|=p-1$, and let

$$
\mathcal F(A)_{J,\lambda}=[z_1\cdots z_N]\,h(a)\beta_Jv_\lambda(A).
\tag{12}
$$

This is the complete square matrix of actual form factors. In fixed bases it is $\star M_h$ times $V(A)$, up to a fixed row ordering. Define the bounded column normalization

$$
\widehat{\mathcal F}(\epsilon)
=\mathcal F(\epsilon^{-1})
\operatorname{diag}(\epsilon I_{d_+},I_{d_-}).
\tag{13}
$$

Equations (3), (5), and (6) show that all entries are holomorphic at $\epsilon=0$: finite-root columns grow by at most $A$, while large-root columns remain bounded.

Retain the inherited [exact Vandermonde identity](../../syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md):

$$
\det M_h=c_p\Delta(a)^\kappa,\qquad
\kappa=\frac1{2p-1}\binom{3p-3}{p-1}.
$$

Here $c_p$ may be zero. The degree in $A$ is at most

$$
K=\kappa(3p-2)=d-\nu.
$$

Combining this identity with (8) and (13) yields the exact determinant identity, after absorbing a fixed nonzero sign in $c_p$,

$$
\boxed{
\det\widehat{\mathcal F}(\epsilon)
=c_p\Delta(a_1,\ldots,a_{N-1})^\kappa
\epsilon^\nu\eta(\epsilon)
\prod_{i<N}(1-a_i\epsilon)^\kappa,
\qquad\eta(0)\ne0.}
\tag{14}
$$

In particular,

$$
[\epsilon^j]\det\widehat{\mathcal F}=0\quad(0\le j<\nu),
$$

and

$$
\boxed{
[\epsilon^\nu]\det\widehat{\mathcal F}\ne0
\quad\Longleftrightarrow\quad c_p\ne0.}
\tag{15}
$$

The leading path matrix $\widehat{\mathcal F}(0)$ is therefore always singular. The naive column bound would permit growth $A^{d_+}=A^{2\nu}$ in (12); the first permitted determinant growth is only $A^\nu$. A hierarchy argument must retain the correlated corrections that realize (15). The number $\nu$ is an aggregate determinant valuation; it is not asserted to be the nullity of the leading matrix or the necessary jet depth in each individual column.

Equation (14) is a new normalization of the actual full square at this Gaudin boundary. It does not assert a new general Vandermonde-divisibility principle, and it does not prove that its order-$\nu$ coefficient survives.

## Every coupling path has an explicit overlap deficit

The preceding one-step phenomenon persists through a full hierarchy. In the ordered region $a_1\ll a_2\ll\cdots\ll a_N$, interpreted by successive asymptotic limits, the permutation-normalized Gaudin operators satisfy

$$
a_jG_j\longrightarrow\sum_{i<j}\sigma_{ij}.
$$

These are the Jucys–Murphy limits, whose relation to the Gaudin and Gelfand–Tsetlin algebras is established in Chervov–Falqui–Rybnikov, [Section 5](https://arxiv.org/html/0710.4971#S5). Only this basis identification is used here; their simple-spectrum result does not address multiplication by $h$.

Let a ballot coupling path have its $r$th down step at site $j_r$, $1\le r\le p$. Before that down step its height is

$$
h_r=j_r-2r+1\ge1.
$$

Starting from one, keep the current primitive vector at each up step and apply

$$
z_{j_r}-\frac{L_{j_r-1}}{h_r}
$$

at a down step. Denote the final fixed primitive path vector by $b_\tau$. The same one-large-root calculation as (6), at the current site count and particle number, gives the literal leading Bethe approximation

$$
v^{\mathrm{path}}_\tau(a)
=(-1)^p\frac{\prod_{r=1}^p(h_r+1)}{\prod_{r=1}^p a_{j_r}}\,b_\tau.
\tag{16}
$$

The leading hierarchical monomial of $b_\tau(a)$ is $\prod_r a_{j_r}$ with coefficient one: at each down step its newest-variable term is $z_{j_r}$ times the preceding primitive vector, and at each up step the new variable is absent. The reproducing identity $\langle h,b\rangle=p!b(a)$ consequently gives

$$
\boxed{
\lim_{\mathrm{hier}}\langle h(a),v^{\mathrm{path}}_\tau(a)\rangle
=(-1)^pp!\prod_{r=1}^p(j_r-2r+2).}
\tag{17}
$$

Compared with the exact overlap $c$, the retained fraction is

$$
\boxed{
R_\tau=\frac{\prod_{r=1}^p(j_r-2r+2)}{(p+1)_p},
\qquad 0<R_\tau\le1.}
\tag{18}
$$

Indeed $j_r\le N-p+r=2p+r-1$, so each numerator factor is at most $2p-r+1$. Equality in their product holds only for the unique path whose down steps are the last $p$ sites. Every other coupling path loses a strictly positive part of the constant overlap when all transverse corrections are discarded. These missing terms have small Bethe-vector coefficients but survive multiplication by the growing projected power.

Thus one cannot combine the constant-overlap theorem with bare limiting path vectors and infer a nonzero diagonal form-factor matrix. The issue already occurs in each finite-root branch of the first peeling step, and (17) quantifies it on every path.

## Remaining exact obligation

The full pencil (4) supplies a compact entrywise object for a hierarchical determinant proof. Such a proof must show nonvanishing of the coefficient (15), or provide source and target eliminations whose corrected leading matrix has that same determinant. Its blocks must retain the common $H,G,Q$ of (3), and the Bethe normalization must retain the transverse correction (5).

Neither generic Bethe completeness, simple Jucys–Murphy spectrum, nor detection of every limiting path settles that coefficient. No corrected triangular matrix with nonzero determinant has been established here. The completed contribution is the exact full-square boundary model and the explicit obstruction to its uncorrected path truncation.
