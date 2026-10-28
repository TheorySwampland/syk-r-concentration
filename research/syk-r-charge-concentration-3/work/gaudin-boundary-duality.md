# The actual boundary scalar in its Hermitian duality

Date: 2026-10-28. Status: the duality identities, the Hermitian signature calculation, and the indefiniteness statement below are proved; independent review is pending. They identify the actual inverse-functional pair but do not show that it is nonzero. The critical block and RC remain unresolved.

The unit [entry](../ENTRY.md), [signed alternant pairing](gaudin-alternant-pairing.md), and [finite screening projection](gaudin-screening-projection.md) were read in full. This note concerns the first uncovered actual block. Earlier tau and geometric notes remain frozen. No finite parameter enumeration or numerical rank calculation is used.

## Exact boundary data

Put $n=p-1$, $p\ge2$, and let $\Lambda_p$ be the degree-$p$ stable symmetric functions. Write $s_m$ for the power sums, to distinguish them from the integer $p$. The positive Fock form is

$$
\langle s_\lambda,s_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda,
\tag{1}
$$

antilinear in the first argument. All the operators and distinguished vectors below have real coefficients.

Retain the actual truncated stable lift

$$
\mathcal T_n
=\sum_{r=0}^{n}
\frac1{\binom{2n}{r}}
M_{e_r[2X]}\,D_r^+,
\qquad
D_r^+F=[u^r]F[X+u].
\tag{2}
$$

In particular the $r=p=n+1$ term is absent. Adding that term would be a different extension on $\Lambda_p$, even though it agrees on the source hyperplane below. Use the accepted strict stable accretivity at this first boundary, with some $c_n>0$:

$$
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge c_n\|F\|_{1/2}^2
\qquad(F\in\Lambda_p).
\tag{3}
$$

Thus $\mathcal T_n$ is invertible on this finite-dimensional homogeneous space.

Define

$$
q_p=h_p[2X],\qquad e=e_p,
\qquad\ell(F)=F[1]=\langle q_p,F\rangle_{1/2}.
\tag{4}
$$

The actual admissibility scalar is

$$
\boxed{
\gamma_n=\ell(\mathcal T_n^{-1}e)
=\langle q_p,\mathcal T_n^{-1}e_p\rangle_{1/2}.}
\tag{5}
$$

The finite geometry fixes two different boundary data. The source is

$$
K=\ker\ell=q_p^\perp,
\qquad
P_qF=F-\frac{F[1]}{p+1}q_p,
\tag{6}
$$

where $P_q=\pi_p^\dagger$ is the actual finite primitive-adjoint projector at this degree. The output is the finite-variable evaluation quotient

$$
\Lambda_p/\mathbb Ce_p.
\tag{7}
$$

Equations (6)--(7) are the exact spaces identified by the Grassmannian trace adjunction, not chosen equal-dimensional replacements. The scalar (5) is nonzero exactly when the induced map from $K$ to (7) is invertible. Under the signed alternant theorem, this is exactly the corresponding full constant block.

One may represent (7) by its Fock-orthogonal complement $e_p^\perp$, but its orthogonal projection is different from $P_q$. Indeed

$$
\ell(e_p)=0,\qquad
\langle q_p,e_p\rangle_{1/2}=0,
\qquad P_qe_p=e_p,quad P_qq_p=0.
\tag{8}
$$

This distinction is essential in interpreting (5).

## The canonical row-to-column conversion is indefinite

Let $\omega$ be the standard involution on symmetric functions,

$$
\omega(s_m)=(-1)^{m-1}s_m,
\qquad \omega(h_p)=e_p.
$$

Let $S_2$ be plethystic scaling, $S_2(s_m)=2s_m$, and put $J_2=S_2\omega$. The generating functions for $e_p$ and $h_p$ give

$$
\boxed{J_2e_p=h_p[2X]=q_p.}
\tag{9}
$$

Both $\omega$ and $S_2$ are selfadjoint in (1), and they commute. Therefore the exact scalar (5) can be written as

$$
\gamma_n=B(e_p,\mathcal T_n^{-1}e_p),
\qquad
B(F,G)=\langle J_2F,G\rangle_{1/2}.
\tag{10}
$$

This does place the same vector in the two slots, but the form is not positive. On power sums,

$$
B(s_\lambda,s_\mu)
=\delta_{\lambda\mu}(-1)^{p-\ell(\lambda)}z_\lambda.
\tag{11}
$$

If $\langle\ ,\ \rangle_{\mathrm H}$ denotes the Hall form with power-sum norm $z_\lambda$, then

$$
\boxed{B(F,G)=\langle\omega F,G\rangle_{\mathrm H}.}
\tag{12}
$$

The Cauchy identity makes the Schur functions orthonormal for the Hall form, and the dual Jacobi--Trudi identity gives $\omega s_\lambda=s_{\lambda'}$. Hence

$$
B(s_\lambda,s_\mu)=\delta_{\lambda',\mu}.
\tag{13}
$$

In particular,

$$
B(e_p,e_p)=0,\qquad
B(h_p+e_p,h_p+e_p)=2,\qquad
B(h_p-e_p,h_p-e_p)=-2.
\tag{14}
$$

These are uniform identities for every $p\ge2$. Thus the canonical row/column conversion in (9) produces a nondegenerate indefinite form with an isotropic distinguished vector. It does not convert the admissibility scalar into a positive diagonal Fock norm.

## An actual Hermitian operator with controlled signature

The exact adjoint identity proved in [the boundary screening note](gaudin-boundary-screening-pair.md) is

$$
\boxed{\mathcal T_n^*=\omega\mathcal T_n\omega.}
\tag{15}
$$

It uses the truncation in (2) and the actual Fock form. It implies that

$$
H=\omega\mathcal T_n
\tag{16}
$$

is Hermitian. This is a genuine Hermitian operator attached to the actual stable lift, rather than a proposed substitute.

Decompose $\Lambda_p=\Lambda_p^+\oplus\Lambda_p^-$ into the orthogonal $\omega$-eigenspaces. Write

$$
H=\begin{pmatrix}A&C\\ C^*&D\end{pmatrix}.
$$

Since $\mathcal T_n=\omega H$, its Hermitian part is

$$
\frac{\mathcal T_n+\mathcal T_n^*}{2}
=\begin{pmatrix}A&0\\0&-D\end{pmatrix}.
\tag{17}
$$

The inherited accretivity (3) therefore gives

$$
A\ge c_n I,\qquad D\le-c_n I.
\tag{18}
$$

The Schur complement $D-C^*A^{-1}C$ is strictly negative. Congruence by the usual invertible block elimination shows that $H$ has exactly $\dim\Lambda_p^+$ positive and $\dim\Lambda_p^-$ negative eigenvalues.

Let $\operatorname{part}(p)$ count partitions of $p$, and let $\operatorname{sc}(p)$ count the self-conjugate ones. The involution permutes the Schur basis by conjugation, so its trace is $\operatorname{sc}(p)$. Thus

$$
\boxed{
\operatorname{inertia}(H)
=\left(
\frac{\operatorname{part}(p)+\operatorname{sc}(p)}2,
\frac{\operatorname{part}(p)-\operatorname{sc}(p)}2
\right).}
\tag{19}
$$

There is no zero eigenvalue. This establishes the full signature without evaluating any finite block matrix.

Because $e_p=\omega h_p$ and $H^{-1}=\mathcal T_n^{-1}\omega$, the scalar itself is

$$
\boxed{\gamma_n=\langle q_p,H^{-1}h_p\rangle_{1/2}.}
\tag{20}
$$

Equation (20) is an exact cross pairing for a Hermitian inverse. Its two vectors are distinct: $q_p=S_2h_p$, and $S_2$ has different eigenvalues $2^{\ell(\lambda)}$ on the power-sum terms of $h_p$ for $p\ge2$. Nothing in (18) makes this cross pairing a diagonal term in either sign-definite block. In particular (19) is not a nonvanishing theorem for (20).

The finite block has transformed compatibly: composing its output with $\omega$ gives $H:q_p^\perp\to\Lambda_p/\mathbb Ch_p$. Thus it is still a map between two different hyperplane models. Hermiticity of $H$ on $\Lambda_p$ does not make this cross compression Hermitian. Replacing its source normal $q_p$ by $h_p$ would change the actual boundary projection.

## The diagonal inverse expression has mixed signs as well

The same limitation can be stated directly for the diagonal expression (10), using the actual inverse rather than a comparison operator. The inverse of a strictly accretive finite-dimensional operator is strictly accretive: for $v=\mathcal T_nu\ne0$,

$$
\operatorname{Re}\langle v,\mathcal T_n^{-1}v\rangle_{1/2}
=\operatorname{Re}\langle\mathcal T_nu,u\rangle_{1/2}>0.
\tag{21}
$$

Consider the Hermitian quadratic form

$$
Q(v)=\operatorname{Re}
\langle J_2v,\mathcal T_n^{-1}v\rangle_{1/2}.
\tag{22}
$$

If $J_2v=jv$ with real nonzero $j$, then the sign of $Q(v)$ is the sign of $j$, by (21). The power-sum vectors indexed by $(1^p)$ and $(2,1^{p-2})$ have respectively positive and negative $J_2$ eigenvalues. Consequently (22) is indefinite for every $p\ge2$.

All coefficients are real, so $\gamma_n$ is real and $Q(e_p)=\gamma_n$. Thus the literal same-vector rewrite is a value of an explicitly indefinite Hermitian quadratic form. A Hodge--Riemann argument could still work on a proved appropriate primitive subspace, but no such subspace containing the required boundary data has been identified here.

## The finite projection has not disappeared

The identities above are performed on the accepted stable space only to interpret its inverse functional. The actual finite source still uses (6), and the actual output still uses (7). The [boundary Hodge note](gaudin-boundary-hodge-pair.md) gives their precise Grassmannian and Riesz interpretation and proves that no positive metric can make $e_p$ the Riesz vector of evaluation while preserving these data.

The [boundary screening note](gaudin-boundary-screening-pair.md) gives a distinct two-screening expression for the same scalar and keeps the finite generator exchange. In that expression a complete-function class vanishes in the finite Grassmannian quotient; moving the expression into that quotient before taking its pairing would erase the very boundary line being tested.

The genuine Hermitian structure obtained here is (16)--(20), with mixed signature and a cross pairing. The canonical same-vector form (10) is also indefinite, as (22) shows for the actual inverse. Neither construction proves that $\gamma_n$ is nonzero or zero. A geometric proof must still control this specific cross term, or supply a compatible primitive subspace and polarization that preserve (6)--(7); ordinary stable accretivity does not supply that missing assertion.
