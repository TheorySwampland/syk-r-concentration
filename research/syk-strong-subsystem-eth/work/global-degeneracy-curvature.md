# Global absence of singular spectral curvature

Status: for every $N=8k+2\ge10$, the selected-sector quartic degeneracy set has real codimension at least two. Consequently every singular Ky Fan Hessian mass $\sigma_r$ vanishes. The argument also proves that, for any fixed Hermitian source $A$, almost surely the entire pencil $H(J)+tA$ has simple selected-sector spectrum for every real $t$. This removes a qualitative branch-simplicity hypothesis from the source route, but gives no quantitative lower gap bound, polynomial susceptibility estimate, or strong-ETH conclusion. The new derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. The decisive input is the local [virtual quartic unfolding theorem](virtual-quartic-unfolding.md), now combined with the exact multiplicity of the diagonal discriminant. No irreducibility assumption on the full discriminant is needed.

The subsequent [Gaussian cutoff theorem](ou-degeneracy-cutoff.md) turns codimension two into vanishing generator cutoffs for bounded smooth dephased moments and pathwise OU noncollision. The separate [codimension limitation](codimension-and-squared-gap.md) shows why the existing algebraic data and absence of singular curvature do not imply codimension three or squared-gap integrability.

## A discriminant restriction lemma

Let $L:\mathbb R^m\to\operatorname{Herm}(D)$ be real linear and let

$$
\Delta(x)=\operatorname{disc}_u\det(uI-L(x))
=\prod_{i<j}(\lambda_i(x)-\lambda_j(x))^2.
$$

Thus $\Delta$ is a homogeneous nonnegative real polynomial. Suppose there is a linear parameter subspace $\mathcal A$ such that

$$
\Delta|_{\mathcal A}=c\prod_{\alpha=1}^K\ell_\alpha^2\ne0,
\tag{1}
$$

where the $\ell_\alpha$ are nonzero pairwise nonproportional real linear forms. Suppose also that, on each hyperplane $\ell_\alpha=0$, a relatively open dense algebraic subset consists of points where the full real zero set of $\Delta$ has local dimension at most $m-2$.

**Proved.** Under these assumptions,

$$
\boxed{\dim_{\mathbb R}\{\Delta=0\}\le m-2.}
\tag{2}
$$

Factor $\Delta=c_0\prod_bq_b^{e_b}$ into distinct irreducible real polynomials. Every $q_b$ is homogeneous: the lowest and highest nonzero homogeneous degrees of factors add under multiplication, so their spreads must vanish when the product is homogeneous. Equation (1) implies $q_b|_{\mathcal A}\ne0$. Since $q_b$ has positive homogeneous degree, its restriction is nonconstant.

Suppose the real zero set of one factor $q=q_b$ has dimension $m-1$. A square-free polynomial's singular locus and its intersections with distinct irreducible factors have dimension at most $m-2$. Hence there is a regular real point of $q=0$ avoiding every other factor. In a small neighborhood of that point, $q$ changes sign and the other factors stay nonzero. Nonnegativity of $\Delta$ forces its exponent $e=e_b$ to be even.

On $\mathcal A$, unique factorization and (1) give

$$
q|_{\mathcal A}=c_1\prod_\alpha\ell_\alpha^{d_\alpha},
\qquad d_\alpha\in\mathbb Z_{\ge0},
\qquad \sum_\alpha d_\alpha>0.
$$

Every diagonal linear factor has total multiplicity exactly two in (1). Thus $ed_\alpha\le2$. Since $e\ge2$ is even and at least one $d_\alpha$ is positive, necessarily

$$
e=2,\qquad d_\alpha\in\{0,1\}.
\tag{3}
$$

Choose a factor with $d_\alpha=1$. At a generic real point of $\ell_\alpha=0$ avoiding the other diagonal hyperplanes, $q|_{\mathcal A}$ has nonzero derivative tangent to $\mathcal A$. Therefore $q$ itself has nonzero ambient gradient there, and its real zero set is an ambient hypersurface contained in $\{\Delta=0\}$. The point can also be chosen outside the proper algebraic exceptional set in the local hypothesis. This contradicts that hypothesis. No factor has a real hypersurface component, proving (2).

Both hypotheses matter. In particular, a homogeneous factor can meet a chosen subspace only through lower-dimensional real zeros while having a hypersurface elsewhere. The multiplicity-two restriction in (1), combined with nonnegativity, is what rules out that possibility here.

## Distinct diagonal gaps in positive parity

For the quartic family, take $n=N/2$ odd and $\mathcal A$ to be the diagonal coefficient subspace

$$
H_{\mathrm d}(K)=\sum_{a<b}K_{ab}Z_aZ_b.
$$

Its selected eigenvalues are the linear forms

$$
E_z(K)=\sum_{a<b}K_{ab}z_az_b,
\qquad z\in\{\pm1\}^n,\quad\prod_a z_a=1.
$$

Every unordered selected pair gives a nonzero gap form, and no two different unordered pairs give proportional gap forms. To verify the latter for all pairs, let $w=z\chi_S$, where $S$ is the nonempty even difference set. Its gap has coefficient support exactly the cut $S\times S^c$, and all nonzero coefficients have equal absolute value.

If another gap is proportional, its cut support must agree. A complete-graph cut determines its two parts up to complementation. Since $n$ is odd, exactly one part is even, so the other pair also differs on $S$. Proportionality of the signed coefficients says that the ratio of the two initial labels is constant on $S$ and constant on $S^c$. The four possibilities give $z,w,-z,-w$. The last two have negative parity, and the first two are the original unordered pair.

Consequently

$$
\boxed{
\Delta|_{\mathcal A}
=\prod_{\{z,w\}}(E_z-E_w)^2,
\quad\text{with every distinct linear factor occurring exactly twice.}
}
\tag{4}
$$

The normalization of the Hamiltonian only multiplies this identity by a nonzero constant. It also proves that $\Delta$ is not the zero polynomial.

## Global application to quartic SYK

The virtual-unfolding theorem proves the other hypothesis of the restriction lemma for every hyperplane in (4). For each occupation pair, it constructs a nonzero effective off-diagonal coefficient at order $\lceil|S|/4\rceil$. A ferromagnetic diagonal witness makes all virtual denominators have one sign, proving that this coefficient is a nonzero rational function on the pair-crossing hyperplane. Its zero numerator and the other crossing hyperplanes form only a proper algebraic exceptional set. The Schur-complement implicit-function argument then gives local codimension at least two in the full quartic coefficient space.

Applying (2) yields

$$
\boxed{
\dim_{\mathbb R}\mathcal Z_N\le M-2,
\qquad
\mathcal Z_N=\{J:H_+(J)\text{ has a repeated eigenvalue}\},
\quad M=\binom N4.
}
\tag{5}
$$

The global step does not assert that an arbitrary degeneracy component physically deforms to a diagonal crossing. Instead, a putative real hypersurface factor would have to restrict simply to one diagonal gap by (3), which forces an actual regular hypersurface at a generic diagonal crossing. That contradicts the already established local unfolding.

## Elimination of singular curvature

Let $f_r(J)=-\sum_{i\le r}\lambda_i(J)$ and let $\mathsf H_r$ be its positive semidefinite distributional Hessian measure. These convex functions are globally Lipschitz and analytic off $\mathcal Z_N$. Their singular Hessian parts are therefore supported on $\mathcal Z_N$.

For a globally $L_r$-Lipschitz convex function, a nonnegative cutoff on a ball and integration by parts give

$$
\operatorname{Tr}\mathsf H_r(B(x,a))\le C_ML_r a^{M-1}.
\tag{6}
$$

The algebraic dimension bound (5) implies that $\mathcal Z_N$ has zero $(M-1)$-dimensional Hausdorff measure on every compact set. A covering by balls in (6), followed by compact exhaustion, proves

$$
\boxed{
(\mathsf H_r)_{\mathrm{sing}}=0,
\qquad \sigma_r=0,
\qquad 0\le r\le D,
\qquad N=8k+2\ge10.
}
\tag{7}
$$

The constants in (6) need not be uniform in $N$ for this qualitative conclusion.

The [reduced curvature budget](adjacent-cut-cancellation.md) is consequently exactly

$$
\boxed{
\mathcal B_j
=2\mathbb E\sum_{k\ne j}\frac{c_{jk}}{|\lambda_j-\lambda_k|},
\qquad
c_{jk}=\sum_I|\langle j|V_I|k\rangle|^2.
}
\tag{8}
$$

There is no remaining singular-curvature term. This does not improve the previously proved magnitude bound on the right side.

## A fixed source has no crossing at any real parameter

The same algebraic argument survives a Hermitian linear extension of the quartic family. Retain the quartic coefficients as independent parameters and append a fixed Hermitian direction. The diagonal restriction (4) is unchanged. If the enlarged discriminant had a factor with a real hypersurface, its even multiplicity would again force a simple diagonal gap factor in its restriction. At a generic point of that gap hyperplane, the factor would have nonzero derivative in a diagonal direction. Restricting the factor to the original quartic slice, with the new source parameter set to zero, would therefore already produce a real hypersurface of quartic degeneracies. This contradicts (5), or directly the local virtual-unfolding theorem. Thus the contradiction does not require a new transversality assumption in the enlarged space.

In particular, for any fixed Hermitian $A$ on the selected sector, define

$$
\widetilde{\mathcal Z}_A
=\{(J,t)\in\mathbb R^{M+1}:H_+(J)+tA\text{ has a repeated eigenvalue}\}.
$$

Even if $A$ is already in the quartic span, the parameter argument is valid; linear independence of the appended direction is unnecessary. It gives $\dim\widetilde{\mathcal Z}_A\le M-1$. Projection to the $J$ coordinates is semialgebraic and cannot increase dimension, so its image has Lebesgue and Gaussian measure zero. Therefore

$$
\boxed{
\Pr_J[H_+(J)+tA\text{ has simple spectrum for every }t\in\mathbb R]=1.
}
\tag{9}
$$

This includes fixed even local Clifford sources of any degree, including bilinears outside the quartic coefficient space. It holds simultaneously for any finite predetermined source family. It is not a simultaneous no-degeneracy assertion for all points of a multi-parameter source space. The ordered eigenvalue branches are consequently real analytic on the whole real source axis. Their gaps have a positive minimum on each compact source interval for each realization in this full-probability event, but no $N$-uniform or probabilistic lower bound on that minimum is supplied.

Thus the simple-branch assumption in [the source-curvature criterion](source-curvature.md) is automatic for the fixed sources under consideration. Its quantitative signed-curvature or absolute-susceptibility condition remains unresolved.

## First derivative regularity and mean drift

The vanished singular measure also upgrades the coefficient-space regularity. Each ordered eigenvalue belongs to Gaussian $W^{2,1}$, and each quartic diagonal $a_{I,j}=\sqrt M\partial_I\lambda_j$ belongs to Gaussian $W^{1,1}$. The weak Hessian is the ordinary eigenvalue Hessian almost everywhere, with no jump measure. Integrability follows from the positive Ky Fan Hessian budgets and (7).

Gaussian integration by parts can therefore be applied to the eigenvalue Hessian itself. Euler homogeneity gives the exact unconditional mean-drift identity

$$
\boxed{
2\mathbb E\sum_{k\ne j}\frac{c_{jk}}{\lambda_j-\lambda_k}
=\mathbb E\Delta_J\lambda_j
=\mathbb E[J\cdot\nabla\lambda_j]
=\mathbb E\lambda_j.
}
\tag{10}
$$

The sum is absolutely integrable by (8). Likewise the positive cut identity has no singular remainder:

$$
\mathbb E f_r
=2\mathbb E\sum_{i\le r<k}\frac{c_{ik}}{\lambda_k-\lambda_i}.
\tag{11}
$$

These are statements about weighted first inverse gaps. They do not assert $W^{1,2}$ regularity of quartic diagonals, justify differentiating eigenprojectors twice, establish integrability of squared inverse gaps, or discard boundaries in the dephased convex-moment generator. The unresolved quantitative target is now the small-gap row susceptibility itself, rather than an additional singular spectral-curvature mass.
