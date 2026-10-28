# Generic contraction retains the full remaining support

Date: 2026-10-28. Status: the uniform joint-support theorem below is proved. It extends the one-dimensional double-contraction intersection from the support-\((p+2)\) classification to every graded tuple of joint support dimension below \(2p\). The bound is sharp.

This is a geometric theorem for the same simultaneous contractions used by the actual omitted coefficients. It does not assume decomposability or a fixed coefficient slot, and does not itself prove a Cartan or global-section exclusion.

## Uniform statement

Let \(V\) be a finite-dimensional vector space over an algebraically closed field of characteristic zero. Let

$$
0\ne\lambda=(\lambda_g)_g,\qquad
\lambda_g\in\Lambda^{a_g}V,\qquad a_g\ge p\ge3.
$$

Let \(S\subset V\) be the joint essential support of the tuple and put \(m=\dim S\). Assume

$$
\boxed{m<2p.}
\tag{1}
$$

For \(v\in S^*\), put \(\alpha(v)=\iota_v\lambda\), contracting every component with the same vector.

**Theorem.** For generic \(v\),

$$
\boxed{
\operatorname{Supp}\alpha(v)=\ker(v:S\to\mathbf k),
\qquad \dim\operatorname{Supp}\alpha(v)=m-1.}
\tag{2}
$$

Equivalently,

$$
\boxed{
\{u\in S^*:\iota_u\iota_v\lambda_g=0\ \forall g\}
=\mathbf kv.}
\tag{3}
$$

Thus the generic double-contraction kernel is exactly the unavoidable one-dimensional line, for arbitrary graded tuples satisfying (1).

The actual coefficient degrees are \(p,p+1,p+1,p+2\). All these slots are permitted, including zero components and nondecomposable forms.

## A dimension bound for a non-scalar joint centroid

Let \(\alpha=(\alpha_g)\) be a jointly concise tuple on a space \(H\), with every nonzero component of degree at least \(q\ge2\). A joint centroid endomorphism \(A\in\operatorname{End}(H^*)\) means that \(A\) can be transferred between any two argument slots of every alternating form \(\alpha_g\).

**Lemma.** If \(A\) is not scalar, then

$$
\boxed{\dim H\ge2q.}
\tag{4}
$$

If \(A\) has two or more eigenvalues, polynomial spectral projections are also transferable. Hence each \(\alpha_g\) decomposes as a sum of forms supported separately on the generalized eigenspaces. Joint conciseness makes every nonzero generalized eigenspace occur in at least one component. Each such component has degree at least \(q\), so each eigenspace has dimension at least \(q\). This proves (4).

If \(A\) has one eigenvalue, subtract it and obtain a nonzero nilpotent centroid element \(N\), of index \(e\ge2\). Joint conciseness implies that insertion of \(N^{e-1}\) into some component \(\alpha_g\) is nonzero. Transfer between slots makes that insertion an alternating form that descends through \(\ker N^{e-1}\) in every argument. Therefore

$$
\operatorname{rank}N^{e-1}\ge\deg\alpha_g\ge q.
$$

The number of Jordan blocks of length \(e\) is \(\operatorname{rank}N^{e-1}\). Thus

$$
\dim H\ge e\,\operatorname{rank}N^{e-1}\ge2q.
$$

This proves the lemma, including non-semisimple endomorphisms. The tuple need only be jointly concise; its individual components may have smaller supports.

## Constant-rank differentiation produces a centroid

Choose generic \(v\) such that the joint support dimension

$$
r=\dim\operatorname{Supp}\alpha(v)
$$

is maximal, and write this support as \(H\subset S\). Because \(\iota_v^2=0\), one has \(H\subseteq\ker v\) and \(r\le m-1\).

The joint contraction matrix of \(\alpha(v)\),

$$
C_{\alpha(v)}:S^*\longrightarrow
\bigoplus_g\Lambda^{a_g-2}S,
\qquad u\longmapsto(\iota_u\alpha_g(v))_g,
$$

has rank \(r\). Its kernel is \(\operatorname{Ann}(H)\).

For \(z\in\operatorname{Ann}(H)\), vary \(v\) in an arbitrary direction \(w\in S^*\). The derivative of a matrix at a point of maximal rank takes its kernel into its image. Thus

$$
\iota_z\iota_w\lambda
=-\iota_w(\iota_z\lambda)
\in\partial\alpha(v)
\qquad(w\in S^*).
\tag{5}
$$

This elementary constant-rank statement follows directly by taking a Schur complement around a nonzero rank-\(r\) minor: its first derivative on the kernel and cokernel is zero.

Put \(\eta_z=\iota_z\lambda\). Equation (5) says that every contraction of every component of \(\eta_z\) lies in the simultaneous contraction image of \(\alpha(v)\). In particular all those components are supported on \(H\). Since \(\alpha(v)\) is jointly concise on \(H\), its contraction map on \(H^*\) is injective. There is therefore a unique endomorphism \(A_z\) of \(H^*\) satisfying

$$
\boxed{
\iota_u\eta_z=\iota_{A_z u}\alpha(v)
\qquad(u\in H^*),}
\tag{6}
$$

simultaneously in every slot.

Double contractions of (6) show that \(A_z\) is a joint centroid endomorphism of \(\alpha(v)\). Explicitly,

$$
\iota_w\iota_{A_z u}\alpha_g
+
\iota_u\iota_{A_z w}\alpha_g=0
$$

for every \(g,u,w\); this is precisely the transfer identity between two slots.

## Completion of the support theorem

Suppose \(r\le m-2\). Every nonzero component of \(\alpha(v)\) has degree at least \(p-1\). Under (1),

$$
r\le m-2\le2p-3<2(p-1).
$$

The centroid lemma therefore makes every \(A_z\) in (6) scalar. Equality of all first contractions then gives

$$
\eta_z=c(z)\alpha(v)
\qquad(z\in\operatorname{Ann}(H))
$$

for one linear scalar functional \(c\).

The original tuple \(\lambda\) is jointly concise on \(S\), so its contraction map is injective on \(S^*\). Consequently the map

$$
\operatorname{Ann}(H)\longrightarrow\mathbf k\alpha(v),
\qquad z\longmapsto\iota_z\lambda
$$

is injective. But its domain has dimension \(m-r\ge2\), while its target has dimension one. This is impossible.

Hence \(r=m-1\), proving (2). Since \(v\) is already in the double-contraction kernel, (3) follows.

The proof uses the actual simultaneous contraction image in (5)--(6). No sum of separate component ranks or separately chosen centroid maps is substituted for it.

## Sharpness at support \(2p\)

Let \(A,B\subset V\) be disjoint \(p\)-planes, with nonzero volumes \(\rho_A,\rho_B\), and take the pure tuple

$$
\lambda=\rho_A+\rho_B.
$$

Its support has dimension \(2p\). For generic \(v=v_A+v_B\), the contracted form is the sum of two nonzero \((p-1)\)-forms on disjoint \((p-1)\)-spaces. Since \(p\ge3\), its essential support has dimension \(2p-2\), rather than \(2p-1\). The double-contraction kernel has dimension two.

Thus the strict inequality \(m<2p\) in (1) cannot be replaced by \(m\le2p\).

## Actual affine-fiber consequence

For the actual graded tuple, write

$$
f_\lambda(\tau)(v)=\lambda(v\tau),\qquad
\rho_v(\tau)=v\tau.
$$

The simultaneous contraction shadow is the image of the dual of \(f_\lambda\), and its rank is \(m\). Equation (3) gives exactly

$$
\boxed{
\partial\lambda\cap\operatorname{ann}(\ker\rho_v)
=\mathbf k\,\iota_v\lambda}
\tag{7}
$$

for generic \(v\), whenever \(m<2p\).

The argument in [graded-shadow-next-support.md](graded-shadow-next-support.md#exact-affine-fiber-projection) then gives

$$
\boxed{
\rho_v(f_\lambda^{-1}(t))
=
\{\theta\in\operatorname{im}\rho_v:
\lambda(\theta)=t(v)\}.}
\tag{8}
$$

This holds before and after the prescribed ineffective-input quotient, provided \(\lambda\) annihilates those ineffective directions.

Hence the geometric affine-fiber projection used in the actual Cartan analysis is available for every rank-one tuple of shadow at most \(2p-1\), not only those of shadow \(p\), \(p+1\), or \(p+2\). Applying that identity to a moving global source still requires the actual common transport and density arguments; those are not supplied by a support calculation alone.
