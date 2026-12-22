# Apolar reconstruction and invariant rectangle injection

Date: 2026-10-28. Status: proved by the argument below; independent review remains pending. This note proves that the actual covariant rectangle family has zero common kernel, and uses that fact to inject the entire source invariant subspace at the middle degree. It does not prove injectivity of the fixed rectangle operator on its whole source or settle RC.

## Setup

Put $n=p-1\ge2$ and

$$
V_n=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le n},
\qquad
W_n=\mathbb C[Y_1,\ldots,Y_n]^{S_n}_{\deg_{Y_i}\le n+2}.
$$

The [pinned actual rectangle formula](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-rectangle-operator.md) supplies the covariant family

$$
\mu_j(Y)=\frac{e_j(Y\sqcup Y)}{\binom{2n}{j}},\qquad
\Psi^{(k)}P(Y)=\sum_{r=0}^{n}\mu_{r+k}(Y)[x^r]P(Y,x),
\qquad 0\le k\le n.
\tag{1}
$$

The actual fixed map is $\Psi_p=\Psi^{(0)}$. Its restriction corresponds exactly to the inherited rational-Vandermonde primitive source at every distinct ambient-weight configuration. No stable lift is substituted for (1).

The same source proves the exact identities

$$
\mathsf e_Y\Psi^{(k)}-\Psi^{(k)}\mathsf e_X=k\Psi^{(k-1)},
\qquad
\mathsf f_Y\Psi^{(k)}-\Psi^{(k)}\mathsf f_X=-(n-k)\Psi^{(k+1)},
\tag{2}
$$

where

$$
\mathsf e_X=\sum_{i=1}^{n+1}\partial_{X_i},\qquad
\mathsf f_X=\sum_{i=1}^{n+1}(X_i^2\partial_{X_i}-nX_i),
$$

$$
\mathsf e_Y=\sum_{i=1}^{n}\partial_{Y_i},\qquad
\mathsf f_Y=\sum_{i=1}^{n}(Y_i^2\partial_{Y_i}-(n+2)Y_i).
$$

Thus $P\otimes R\mapsto\Psi_RP:=\sum_k[x^k]R\,\Psi^{(k)}P$ is the specific $\mathrm{SL}_2$-equivariant map

$$
V_n\otimes\operatorname{Sym}^n\mathbb C^2\longrightarrow W_n.
\tag{3}
$$

The argument below retains this actual family. It does not use the ordinary-multiplication factorization excluded by the [pinned symmetrization obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/rectangle-symmetrization-obstruction.md).

## Apolar reconstruction

Define the $(n+1)\times(n+1)$ moment matrix

$$
H_n(Y)=\bigl(\mu_{r+k}(Y)\bigr)_{0\le r,k\le n}.
\tag{4}
$$

It is the middle catalecticant of the binary square

$$
F_Y(u,v)^2,\qquad F_Y(u,v)=\prod_{i=1}^{n}(u-Y_i v),
$$

with the apolar normalization. More precisely, the bilinear form $B_F(Q,R)=\langle F^2,QR\rangle_{\mathrm{ap}}$ on degree-$n$ binary forms has matrix (4) in the basis $u^r v^{n-r}$: the coefficient of $u^{2n-j}v^j$ in $F_Y^2$ is $(-1)^je_j(Y\sqcup Y)$, and the apolar coefficient is divided by $\binom{2n}{j}$ with the same sign.

**Theorem.** The polynomial $\det H_n(Y)$ is nonzero for every $n\ge2$. Consequently,

$$
\bigcap_{k=0}^{n}\ker\Psi^{(k)}=0.
\tag{5}
$$

**Proof.** Choose the $n$ distinct roots of $t^n-1$ as $Y$. Then

$$
F_Y(t)^2=t^{2n}-2t^n+1,
$$

so the only nonzero moments are

$$
\mu_0=\mu_{2n}=1,\qquad
\mu_n=a_n:=\frac{2(-1)^{n+1}}{\binom{2n}{n}}.
$$

After applying the same permutation to rows and columns, (4) is the direct sum of

$$
\begin{pmatrix}1&a_n\\a_n&1\end{pmatrix}
\quad\text{and}\quad a_nJ_{n-1},
$$

where $J_{n-1}$ reverses the standard basis. Therefore

$$
\det H_n(Y)
=(-1)^{(n-1)(n-2)/2}a_n^{n-1}(1-a_n^2)\ne0,
\tag{6}
$$

since $\binom{2n}{n}>2$ for $n\ge2$. This is one symbolic construction for every $n$, not a finite enumeration.

For arbitrary $Y$, write $P(Y,x)=\sum_{r=0}^n c_r(Y)x^r$. Equation (1) gives

$$
\begin{pmatrix}\Psi^{(0)}P\\ \vdots\\ \Psi^{(n)}P\end{pmatrix}
=H_n(Y)\begin{pmatrix}c_0(Y)\\ \vdots\\ c_n(Y)\end{pmatrix}.
\tag{7}
$$

If all outputs vanish, the invertibility over $\mathbb C(Y)$ proved in (6) gives every $c_r=0$. Hence $P=0$. In fact symmetry of $P$ is unnecessary for this common-kernel conclusion. $\square$

On the open set $\det H_n(Y)\ne0$, (7) supplies the explicit rational reconstruction

$$
P(Y,x)=\sum_{r,k=0}^{n}x^r(H_n(Y)^{-1})_{rk}\,\Psi^{(k)}P(Y).
\tag{8}
$$

Thus the negative-Dirichlet moments in the actual operator have a faithful apolar *family*. Faithfulness of the one fixed component does not follow from (8).

## Middle invariant injection

Let

$$
V_n^{\mathrm{inv}}=\ker\mathsf e_X\cap\ker\mathsf f_X.
$$

This is the full $\mathrm{SL}_2$-invariant source subspace. Put $D=n(n+1)$; every member is homogeneous of degree $D/2$.

**Theorem.** The actual fixed operator is injective on this entire space:

$$
\boxed{\Psi_p\big|_{V_n^{\mathrm{inv}}}\text{ is injective for every }n\ge2.}
\tag{9}
$$

**Proof.** Suppose $P\in V_n^{\mathrm{inv}}$ and $\Psi^{(0)}P=0$. Since $\mathsf f_XP=0$, the second identity in (2) gives successively

$$
0=\mathsf f_Y\Psi^{(k)}P=-(n-k)\Psi^{(k+1)}P
\qquad(0\le k<n).
$$

All components vanish. Equation (5) then forces $P=0$. $\square$

There is also an explicit differential left inverse on this sector. For $P\in V_n^{\mathrm{inv}}$, (2) gives

$$
\Psi^{(k)}P=(-1)^k\frac{(n-k)!}{n!}\,\mathsf f_Y^k\Psi_pP.
\tag{10}
$$

Substituting (10) into (8) reconstructs $P$ from the fixed output and its first $n$ raising derivatives. The resulting identity is rational on the open in (8) and proves polynomial equality everywhere. It does not require the output configuration itself to lie on that open to establish injectivity.

The exact dimension of the newly detected source is

$$
\boxed{
m_n=[t^{D/2}](1-t)\begin{bmatrix}2n+1\\n\end{bmatrix}_t.}
\tag{11}
$$

Indeed, the source Schur basis is indexed by the rectangle $(n^{n+1})$, so its degree enumerator is the displayed Gaussian binomial. In every nontrivial even highest-weight $\mathrm{SL}_2$ summand, weights zero and two each have multiplicity one. The trivial summands contribute only at weight zero. Subtracting dimensions in degrees $D/2$ and $D/2-1$ proves (11). This includes a zero value when no invariant exists; no positivity or asymptotic estimate for $m_n$ is assumed.

The full covariant image of $V_n^{\mathrm{inv}}\otimes\operatorname{Sym}^n\mathbb C^2$ is a copy of that representation, of dimension $(n+1)m_n$. For (9) itself the detected source dimension is $m_n$, not $(n+1)m_n$.

These source invariants can be combined with any already injected source $\mathrm{SL}_2$ submodule whose chosen highest spaces have degrees different from $D/2$. The combined highest images have distinct total degrees, and any nonzero kernel of the combined submodule would contain a highest vector by the first identity in (2). Thus the new multiplicity may be added once to such a source-string bound. The argument does not assert independence from arbitrary already detected middle-degree spaces.

## A uniform rank consequence

Choose $n+1$ distinct scalars $b_0,\ldots,b_n$ and the degree-$n$ pure binary forms represented affinely by $R_j(x)=(x-b_j)^n$. They form a basis of $\operatorname{Sym}^n\mathbb C^2$, by the Vandermonde determinant. Therefore (5) also says

$$
\bigcap_{j=0}^{n}\ker\Psi_{R_j}=0.
$$

Each $R_j$ lies in the $\mathrm{SL}_2$ orbit of the nonzero pure binary form represented by $1$, up to a nonzero scalar. Equivariance (3) shows that every $\Psi_{R_j}$ has the same rank as $\Psi_p$. Stacking these $n+1$ maps gives

$$
\boxed{
\operatorname{rank}\Psi_p\ge
\left\lceil\frac{1}{n+1}\binom{2n+1}{n+1}\right\rceil.}
\tag{12}
$$

This bound holds for the whole actual rectangle map. It is independent of the stable accretivity estimate and does not identify a whole-source injective member. It transfers to the actual rational-Vandermonde rectangle restriction at every distinct ambient-weight configuration through the pinned identification.

Equation (5) also excludes any nonzero $\mathrm{SL}_2$-invariant source submodule contained entirely in $\ker\Psi_p$. It does not make that kernel $\mathsf f_X$-invariant. For source highest weight greater than zero, the lower Clebsch–Gordan channels can be nonzero while the Cartan channel is zero; controlling those channels remains necessary.

## The reconstruction divisor has a genuine boundary

The word “generic” in the invertibility of (4) cannot be replaced by “every distinct complex $Y$” when $n\ge4$.

To see this without an instance computation, let $\mathcal D_n(F)$ be the determinant of the middle apolar form of an arbitrary degree-$n$ binary form squared. It is nonzero by (6), is $\mathrm{SL}_2$-invariant, and is homogeneous of degree $2(n+1)$ in the coefficients of $F$. The binary discriminant $\Delta_n(F)$ is irreducible of degree $2n-2$: its hypersurface is the irreducible locus parametrized by $F=L^2G$, and its reduced defining polynomial is the discriminant.

If every zero of $\mathcal D_n$ had a repeated root, unique factorization over $\mathbb C$ would give $\mathcal D_n=c\Delta_n^a$ for a positive integer $a$. Homogeneity would force

$$
a=\frac{n+1}{n-1},
$$

which is not an integer for $n\ge4$. Hence $\mathcal D_n$ has a zero at a form with distinct roots. An $\mathrm{SL}_2$ change of coordinate puts those roots in the finite affine chart while preserving both vanishing statements, yielding a distinct $Y$ with $\det H_n(Y)=0$.

This is a limitation of pointwise apolar reconstruction. It neither produces a polynomial common kernel nor contradicts (5), (9), or the inherited constant-rank statement for the fixed rectangle restriction.

## Continuation boundary

The completed gain is full-family apolar faithfulness, an explicit rational reconstruction, injection of the entire middle invariant sector with exact multiplicity, and the independent rectangle-rank bound (12). The unresolved fixed-map kernel must have a nontrivial source highest weight; its Cartan coefficient is still not controlled by common-family faithfulness. In particular the first stable candidate scalar, the remaining finite-variable rectangle, the full projected-power determinant, and RC remain unresolved by this argument.

No external theorem about Dunkl or Jack operators is used. The algebraic Dirichlet interpretation leads here to the exact apolar matrix; it is not treated as a positive probability measure or as a proved conjugacy to an invertible Dunkl intertwiner.
