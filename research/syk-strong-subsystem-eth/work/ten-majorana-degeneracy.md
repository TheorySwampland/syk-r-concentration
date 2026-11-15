# Ten Majorana degeneracy and curvature

Status: for the $N=10$ positive-parity quartic family, every eigenvalue-degeneracy stratum has real codimension at least three. Therefore every Ky Fan Hessian has zero singular part, and the reduced curvature budget is exactly the expected quartic row susceptibility. The dimension-specific compression argument fails for every $N=8k+2\ge18$; no general-$N$ singular-curvature claim is made. The derivation has not received independent review.

The later [global discriminant argument](global-degeneracy-curvature.md) proves codimension at least two and vanishing singular curvature at every specified size. The stronger codimension-three statement and the failure of this particular first-order compression mechanism remain specific findings of the present note.

The [entry](../ENTRY.md) was read in full. This note supplies a finite-size specialization of the singular-curvature question retained in [adjacent-cut-cancellation.md](adjacent-cut-cancellation.md). The coefficient normalization has no effect on the geometry below.

## A rank two obstruction in the quadratic space

For $N=10$, the positive-parity sector has dimension $D=16$. Its real Hermitian matrix space has the orthogonal Clifford decomposition

$$
\operatorname{Herm}(16)
=\mathbb RI\oplus\mathcal C_2\oplus\mathcal C_4,
\qquad
1+\binom{10}{2}+\binom{10}{4}=1+45+210=256.
\tag{1}
$$

Here $\mathcal C_2$ is spanned by $i\gamma_a\gamma_b$, and $\mathcal C_4$ by Hermitian quartic monomials. Orthogonality follows from the selected-sector Clifford trace: a product of two monomials of degrees at most four has nonzero trace only when their supports coincide, since their symmetric difference cannot have degree ten. The dimension count then proves completeness.

Every nonzero $Q\in\mathcal C_2$ obeys

$$
\boxed{\operatorname{rank}Q\ge4.}
\tag{2}
$$

Indeed, orthogonal canonical form of its real antisymmetric coefficient matrix writes $Q$, after a parity-preserving spin transformation, as $\sum_{s=1}^5b_s i\gamma_{2s-1}\gamma_{2s}$. A possible orientation correction changes one sign but not the following bounds:

$$
\|Q\|^2\le\left(\sum_s|b_s|\right)^2\le5\sum_sb_s^2,
\qquad
\operatorname{Tr}_+(Q^2)=16\sum_sb_s^2.
$$

Consequently $\operatorname{rank}Q\ge\operatorname{Tr}_+(Q^2)/\|Q\|^2\ge16/5>3$. In particular a nonzero traceless rank-two Hermitian matrix cannot lie in $\mathcal C_4^\perp$: by (1), such a matrix would have to belong to $\mathcal C_2$.

## Full two dimensional compression

**Proved.** For every two-dimensional subspace $U\subset\mathcal H_+$, the map

$$
\mathcal C_4\longrightarrow\operatorname{Herm}_0(U),
\qquad
V\longmapsto P_UVP_U-\frac{\operatorname{Tr}_U(P_UVP_U)}2I_U
\tag{3}
$$

is onto the three-dimensional real space of traceless Hermitian $2\times2$ matrices.

Otherwise some nonzero traceless Hermitian $X$ supported on $U$ would annihilate its range in the trace pairing. Such an $X$ has eigenvalues $\pm a$ on $U$, hence rank two, and $\operatorname{Tr}_+(XV)=0$ for all $V\in\mathcal C_4$. This contradicts (2).

The conclusion is uniform over all subspaces, including subspaces selected from a degenerate eigenspace. It uses the entire quartic coefficient space, rather than a genericity assertion about a single perturbation direction.

## Codimension of every multiplicity stratum

Let $J_0\in\mathbb R^{210}$ and suppose $H(J_0)$ has an eigenvalue of multiplicity $m\ge2$. Isolate that eigenvalue from the other distinct eigenvalues by a contour. Its rank-$m$ spectral projector is real analytic near $J_0$, and an analytic orthonormal frame identifies the corresponding spectral cluster with an analytic Hermitian $m\times m$ matrix $B(J)$. At $J_0$, $B(J_0)=E I_m$.

The first derivative of $B$ is the compression of the coefficient perturbation to this eigenspace. Terms from differentiating the frame cancel because the unperturbed block is scalar. Thus the differential of

$$
B(J)-\frac{\operatorname{Tr}B(J)}mI_m
\tag{4}
$$

has rank at least three: choose any two-dimensional $U$ inside the eigenspace and compose (4) with its traceless two-dimensional compression; (3) makes this composition surjective.

Choose three independent real components of (4). Their joint differential has rank three, so their common zero set is a smooth codimension-three submanifold near $J_0$. The locus on which this entire cluster remains an $m$-fold eigenvalue lies inside that zero set.

To apply this to all degeneracies, decompose coefficient space into the finitely many ordered eigenvalue-multiplicity patterns, and then into smooth semialgebraic strata. The eigenvalue equality conditions are semialgebraic because the matrix entries depend linearly on $J$ and ordered real roots of its characteristic polynomial are semialgebraic. On a fixed multiplicity stratum, each repeated cluster remains scalar as in (4). The preceding local rank argument bounds the dimension of each such stratum by $210-3$. It does not assume that a higher-multiplicity cluster stays unsplit off its own stratum.

Hence the whole degeneracy set $\mathcal Z$ satisfies

$$
\boxed{\dim_{\mathbb R}\mathcal Z\le207.}
\tag{5}
$$

This proves an actual codimension statement for this particular quartic family. Almost-sure simplicity by itself would only give a proper algebraic set and would not imply (5).

## No singular Ky Fan curvature

Let $f_r(J)=-\sum_{i\le r}\lambda_i(J)$, and let $\mathsf H_r$ be its positive semidefinite distributional Hessian. The function $f_r$ is globally Lipschitz, with some finite Lipschitz constant $L_r$. It is analytic off $\mathcal Z$, so any singular Hessian mass is supported on $\mathcal Z$.

Here is a direct reason that such a measure cannot charge (5). For any ball $B(x,a)$, choose a smooth nonnegative cutoff equal to one on that ball, supported in $B(x,2a)$, and with gradient at most $C/a$. Positivity and integration by parts give the local estimate

$$
\operatorname{Tr}\mathsf H_r(B(x,a))
\le C_{210}L_r a^{209}.
\tag{6}
$$

On every compact set, (5) implies that $\mathcal Z$ has zero $209$-dimensional Hausdorff measure. Cover it by balls whose sum of radii to the power $209$ is arbitrarily small. Equation (6) shows that $\operatorname{Tr}\mathsf H_r$ gives it zero mass. Exhausting coefficient space by compact sets proves

$$
\boxed{(\mathsf H_r)_{\mathrm{sing}}=0,\qquad 0\le r\le16.}
\tag{7}
$$

No level-repulsion estimate or inverse-gap moment is required for this conclusion. The constants in (6) need not be uniform in matrix size, because the theorem is a fixed-$N=10$ statement.

In the notation of the adjacent-cut record, $\sigma_r=0$ and therefore

$$
\boxed{
\mathcal B_j
=2\mathbb E\sum_{k\ne j}
\frac{c_{jk}}{|\lambda_j-\lambda_k|},
\qquad N=10,
}
\tag{8}
$$

with $c_{jk}=\sum_I|\langle j|V_I|k\rangle|^2$. Thus the full-coefficient row-susceptibility quantity at this size has no additional singular-curvature contribution. Estimating its numerical mean still does not prove an asymptotic bound.

## Why the argument does not extend to larger size

For every $N=8k+2\ge18$, there are at least nine complex fermion modes. Choose two positive-parity occupation basis vectors differing in exactly six occupations. A quartic Majorana monomial changes at most four occupations, so every quartic has zero matrix element between these two vectors. Its compression to their span is diagonal.

The compressed traceless quartic span is exactly one-dimensional, rather than three-dimensional. To see that it is nonzero, take a diagonal quartic $Z_aZ_b$ with $a$ among the six changed occupations and $b$ outside them. Its two diagonal values have opposite signs. Both vectors have the same positive parity because six is even.

Thus (3) fails for every larger size in the specified subsequence. These two vectors can be placed at a crossing in a diagonal quartic subfamily, but the remaining perturbation directions can couple them through intermediate states. The example therefore does not prove that the full quartic family has a codimension-one degeneracy component or nonzero singular curvature. It identifies the exact failure of the uniform first-order transversality mechanism used here.

The general-$N$ problem remains to exclude hypersurface crossings through higher-order coupling or another feature of the full coefficient family. The $N=10$ result should not be extrapolated to that problem.
