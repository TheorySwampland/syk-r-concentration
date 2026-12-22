# The scalar depth three determinant and a forced rank drop

Date: 2026-11-01. Status: the symbolic determinant and rank-drop theorem below have complete derivations; independent review is pending. They constrain a possible rank-three raw source and do not establish its exclusion, eta injection, or RC.

The accepted [scalar body presentation](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/scalar-shadow.md) identifies the depth-three critical source with ternary quadratics and its target with quartics modulo the harmonic Cartan summand. This note uses that complete quotient. It does not sample physical parameter pairs or numerical exterior ranks.

## The actual multiplication operator

Choose orthogonal coordinates $u_1,u_2,u_3$ in which the invariant quadratic is $Q=u_1^2+u_2^2+u_3^2$. This is a complex linear change from the usual discriminant $xz-y^2$. Put $S=\mathbb C[u_1,u_2,u_3]$ and let $\mathcal H_j$ be its degree-$j$ harmonic subspace for the Laplacian $\mathcal L=\sum_i\partial_{u_i}^2$.

The critical scalar source and target are

$$
(A_3)_2=S_2,\qquad (A_3)_4=S_4/\mathcal H_4.
$$

Harmonic decomposition gives

$$
S_4=\mathcal H_4\oplus Q\mathcal H_2\oplus Q^2\mathbb C.
$$

Consequently multiplication by $Q$ identifies $S_2$ with the target. Identify a quadratic $\alpha$ with a symmetric matrix $A$ by $\alpha(u)=u^{\mathsf T}Au$. If another quadratic is represented by $B$, write $R_A(B)$ for its actual product by $\alpha$, followed by this inverse of multiplication by $Q$.

**Operator formula.** With $\operatorname{sym}(AB)=(AB+BA)/2$,

$$
\boxed{
R_A(B)=\frac17\left[
(\operatorname{tr}A)B+(\operatorname{tr}B)A+4\operatorname{sym}(AB)
-\frac{\operatorname{tr}A\operatorname{tr}B+2\operatorname{tr}(AB)}5 I
\right].}
\tag{1}
$$

To derive it, write the degree-four product as $P=H_4+QH_2+Q^2H_0$. Then

$$
\mathcal L P=14H_2+20QH_0,
\qquad \mathcal L^2P=120H_0,
\qquad R_A(B)=H_2+QH_0.
$$

On the other hand, direct differentiation of the two quadratics gives

$$
\mathcal L P=2(\operatorname{tr}A)\beta+2(\operatorname{tr}B)\alpha
+8u^{\mathsf T}\operatorname{sym}(AB)u,
$$

$$
\mathcal L^2P=8\operatorname{tr}A\operatorname{tr}B+16\operatorname{tr}(AB).
$$

Substitution proves (1). In particular $R_I$ is the identity, fixing the normalization.

## Exact determinant factorization

Put

$$
t=\operatorname{tr}A,\qquad e_2=\frac{t^2-\operatorname{tr}(A^2)}2,
\qquad e_3=\det A.
$$

**Theorem.** The determinant of the complete six-dimensional multiplication map is

$$
\boxed{
\det R_A=
\frac{(9t^3+12te_2-8e_3)(3t^3+12te_2+56e_3)}{84035}.}
\tag{2}
$$

In particular its degree-six discriminant is the product of two invariant cubics. Neither factor is to be discarded at repeated eigenvalues or singular matrices.

For the proof, first take $A=\operatorname{diag}(a_1,a_2,a_3)$ with distinct eigenvalues. The diagonal and off-diagonal subspaces of symmetric matrices are preserved by (1). The three off-diagonal eigenvalues are

$$
\frac{t+2(a_i+a_j)}7=\frac{3t-2a_k}7,
\qquad \{i,j,k\}=\{1,2,3\}.
$$

Their product is

$$
\det(R_A|_{\mathrm{off}})=\frac{9t^3+12te_2-8e_3}{343}.
\tag{3}
$$

On the diagonal subspace, seven times the matrix is

$$
M_{ij}=(t+4a_i)\delta_{ij}+a_i-\frac t5-\frac{2a_j}5.
$$

Set $d_i=t+4a_i$. This is a rank-two update of $\operatorname{diag}(d_i)$. Where each $d_i\ne0$, the matrix determinant lemma gives

$$
\det M=\frac7{40}\left(7\prod_i d_i-t\sum_i\prod_{j\ne i}d_j\right).
$$

Here

$$
\prod_i d_i=5t^3+16te_2+64e_3,
\qquad \sum_i\prod_{j\ne i}d_j=11t^2+16e_2.
$$

Thus

$$
\det(R_A|_{\mathrm{diag}})=\frac{3t^3+12te_2+56e_3}{245}.
\tag{4}
$$

Equations (3) and (4) give (2) on a dense set. Complex symmetric matrices with distinct eigenvalues have an orthogonal eigenbasis, and (1) is orthogonally equivariant. Both sides of (2) are polynomials in the entries of $A$, so the identity extends to every symmetric $A$.

## Every coefficient three-space has a rank at most four member

**Theorem.** If $\mathcal S\subset(A_3)_2$ has dimension at least three, there is a nonzero $\alpha\in\mathcal S$ such that

$$
\boxed{\dim S_2\alpha=\operatorname{rank}R_A\le4.}
\tag{5}
$$

First, every traceless singular symmetric matrix satisfies $\operatorname{rank}R_A\le4$. On the open set where its eigenvalues are $a,-a,0$ with $a\ne0$, the off-diagonal block has a zero eigenvalue and the diagonal determinant (4) is zero. Their independent invariant subspaces give at least two kernel directions.

This extends to the entire traceless determinant hypersurface. Here is a justification that includes its nilpotent points. On the five-dimensional space of traceless symmetric matrices, the determinant is an irreducible cubic. If it factored, it would have a linear factor. The connected group $\operatorname{SO}_3$ preserves the determinant and cannot permute its finitely many irreducible factors nontrivially; that linear factor would be a semi-invariant. The group has no nontrivial characters, and its only invariant linear functional on all symmetric matrices is a multiple of trace. There is therefore no nonzero invariant linear functional on the traceless subspace, a contradiction. The determinant is nonzero on that subspace, as a nonsingular traceless diagonal matrix shows. Thus the hypersurface is irreducible. Its distinct-eigenvalue locus is nonempty, hence dense. Since rank at most four is a closed determinantal condition, it holds throughout that hypersurface.

Now choose a three-dimensional subspace of $\mathcal S$. Its intersection with the trace-zero hyperplane has vector dimension at least two. A homogeneous cubic on a complex vector space of dimension at least two has a nonzero zero; this remains true if its restriction is identically zero. Hence this intersection contains a nonzero matrix with determinant zero. The preceding paragraph proves (5).

The conclusion is stronger than merely observing that a determinant polynomial has a zero on a projective plane: it forces corank at least two. It also shows why a hypothetical coefficient plane of constant full quadratic rank cannot be enlarged to a three-space in this scalar depth.

## Consequence for an actual rank-three raw source

Let an actual rank-three raw source have its full body coefficient span $\mathcal S$ in one scalar depth-three channel, after fixing a symplectic multiplicity component. Write its auxiliary span as a three-space $K\subset\Lambda^2U$. For the same net, retain

$$
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,
\qquad D_a=\operatorname{im}m_{\mathcal S}^*\subseteq\ker C_K.
$$

On the inherited actual-net open the full quadratic shadow is at least six. This scalar target has dimension six, so $\sigma=6$ exactly. Choose $\alpha\in\mathcal S$ as in (5), and use a source-adapted basis whose complementary auxiliary plane is $L\subset K$. Projection of $D_a$ to the coordinate paired with $\alpha$ has rank $\rho(\alpha)\le4$. Consequently

$$
\dim\bigl(D_a\cap(L\otimes S_2^*)\bigr)
=6-\rho(\alpha)\ge2.
$$

Since $\dim(L\otimes S_2^*)=12$, the actual response on $L$ obeys

$$
\boxed{c(L)\le10.}
\tag{6}
$$

No equality between $D_a$ and $\ker C_K$ is needed for (6). In the equality branch $c(K)=12$, the [exact cokernel comparison](eta-higher-rank.md) additionally identifies the auxiliary degeneracy sextic with the restriction of (2) to $\mathbb P(\mathcal S)$. The two cubic factors, all rank-drop points, and their local cokernel data must be retained.

The theorem also applies to a nonzero scalar depth-three projection of a full rank-three raw source on the common generic open: the completed [rank-two exclusion](positive-label-rank-two.md) forces every such nonzero projected tensor to retain coefficient rank three. It does not assert that arbitrary body projections preserve eta cycles.

Low-response auxiliary planes are not themselves excluded here. Equation (6), the factorized determinant, and the full actual-net correlation are additional necessary data for the remaining rank-three incidence problem, not a generic kernel construction or a proof of nonexistence.
