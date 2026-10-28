# Finite free convolution and the actual rectangle operator

Date: 2026-10-28. Status: exact operator identifications and theorems below, with independent review pending. The actual boundary scalar, full rectangle injectivity, and RC remain unresolved. The unit [entry](../ENTRY.md) was read in full; no finite parameter enumeration or numerical rank certificate is used.

The reciprocal-binomial coefficients in the actual rectangle map are precisely the finite-free multiplicative-convolution normalization. More strongly, the whole actual map is a polarization followed by repeated diagonal specialization. It therefore preserves nonzero upper-half-plane stability. This does not prove full linear injectivity: every nonconstant homogeneous highest vector is already outside that stable cone. A separate third-cumulant identity excludes uniform membership of the actual moment kernel in the multilinear log-concave class from the recent convolution source.

## Source and normalization

The imported normalization is Thomas Sinclair, [Finite free convolution via reproducing kernels and squarefree algebras, arXiv:2606.10870v2](https://arxiv.org/html/2606.10870v2), Definition 2.4 and Lemma 3.8. Its coefficient convention is related by reversal and alternating signs to Marcus, Spielman, and Srivastava, [Finite free convolutions of polynomials](https://doi.org/10.1007/s00440-021-01105-w), Definition 1.4. The polarization-stability input is the Grace–Walsh–Szegő theorem in Borcea, Brändén, and Liggett, [Theorem 4.6 and Corollary 4.7](https://arxiv.org/html/0707.2340v2). The coefficient identifications and cumulant calculation below are given directly.

Put $n=p-1\ge2$, $D=2n$, and

$$
V_n=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le n}.
$$

For $Y=(y_1,\ldots,y_n)$, write $Y^{[2]}=(y_1,y_1,\ldots,y_n,y_n)$ and

$$
\mu_r(Y)=\frac{e_r(Y^{[2]})}{\binom Dr},\qquad
Q_{P,Y}(x)=P(Y,x).
$$

The actual map, as fixed in the [rectangle and apolar note](dirichlet-structure.md), is

$$
\Psi_pP(Y)=\sum_{r=0}^{n}\mu_r(Y)[x^r]Q_{P,Y}(x).
\tag{1}
$$

For $A(t)=\sum_{r=0}^D a_rt^r$ and $B(t)=\sum_{r=0}^D b_rt^r$, define the increasing-index finite-free product by

$$
(A\boxtimes_D B)(t)=\sum_{r=0}^D\frac{a_rb_r}{\binom Dr}t^r.
\tag{2}
$$

This is exactly Sinclair's convention. Extend the definition bilinearly over complex coefficients and any coefficient ring in which the displayed binomial coefficients are invertible. No monicity is needed for this formula.

## Exact convolution identity

Define the degree-D polynomial

$$
K_Y(t)=\prod_{i=1}^n(1+y_it)^2
=\sum_{r=0}^D e_r(Y^{[2]})t^r.
$$

Then the actual moment functional is

$$
\boxed{\Psi_pP(Y)=(K_Y\boxtimes_D Q_{P,Y})(1).}
\tag{3}
$$

This follows term by term from (1)--(2). In the characteristic-polynomial convention of Marcus–Spielman–Srivastava, put

$$
F_Y(t)=\prod_i(t-y_i),\qquad
G_{P,Y}(t)=t^D Q_{P,Y}(1/t).
$$

The same identity is

$$
\Psi_pP(Y)=(F_Y^2\boxtimes_D^{\mathrm{MSS}}G_{P,Y})(1).
\tag{4}
$$

Indeed $F_Y^2=\sum_r(-1)^re_r(Y^{[2]})t^{D-r}$, whereas the standard signed coefficient of $G_{P,Y}$ is $(-1)^r[x^r]Q_{P,Y}$. The two signs cancel in the multiplicative convolution formula.

For fixed positive Y, every $\mu_r(Y)$ is positive, so the full map $Q\mapsto K_Y\boxtimes_D Q$ is an invertible coefficientwise operator on univariate polynomials of degree at most D. Equation (3), however, then evaluates its output at one point. Its pointwise kernel is large; for example $Q(x)=x-\mu_1(Y)$ is killed. This polynomial need not satisfy the required symmetry in all $n+1$ original variables. Thus the frozen-Y inverse convolution is not an inverse of the actual rectangle map or of its stable lift.

## Polarization theorem

Let $\operatorname{Pol}_D$ be the nominal-degree-D polarization

$$
\operatorname{Pol}_D(x^r)(u_1,\ldots,u_D)
=\frac{e_r(u_1,\ldots,u_D)}{\binom Dr},
\qquad 0\le r\le D.
$$

Applying it only to the last input variable gives the exact full-operator identity

$$
\boxed{\Psi_pP(Y)=
\left.\operatorname{Pol}_{D,x}P(Y,x)\right|_{(u_1,\ldots,u_D)=Y^{[2]}}.}
\tag{5}
$$

The original separate-degree condition is retained. Each output variable has degree at most $n+2$: it has degree at most n in a coefficient of $P(Y,x)$ and appears in at most two of the polarization slots. The identity does not require original-input symmetry; symmetry is used to specify the actual rectangle source.

**Theorem.** Suppose $P$ is nonzero whenever all its $n+1$ arguments belong to an open convex circular domain $\Omega$ (an open disk or affine half-plane). Then $\Psi_pP$ is nonzero whenever all n output arguments belong to $\Omega$.

**Proof.** Fix $Y\in\Omega^n$. The polynomial $Q(x)=P(Y,x)$ has no zero in $\Omega$. Its nominal polarization is symmetric and multiaffine in D variables, with diagonal $Q(x)$. Since $\Omega$ is convex, Grace–Walsh–Szegő applies even though $\deg Q\le n<D$. For any $U\in\Omega^D$ it gives $\zeta\in\Omega$ with

$$
\operatorname{Pol}_D Q(U)=Q(\zeta)\ne0.
$$

Take $U=Y^{[2]}$ and use (5). This also rules out the identically zero output. $\square$

In particular, the actual map sends every nonzero upper-half-plane-stable input to a nonzero stable output. This is a property of the fixed map $\Psi_p$, rather than only of its full covariant family.

There is an explicit algebraic symbol for the extension of (1) to the full bounded-degree input space. With independent variables $Z_1,\ldots,Z_{n+1}$,

$$
\boxed{
\Psi_X\prod_{i=1}^{n+1}(X_i+Z_i)^n
=\prod_{i=1}^n(y_i+Z_i)^n\,
\frac{e_n(Y^{[2]}+Z_{n+1})}{\binom{2n}{n}}.}
\tag{6}
$$

Here $Y^{[2]}+b$ means adding b to each of the D alphabet entries. For its verification, expand the last factor and use

$$
\frac{\binom{D-r}{n-r}}{\binom Dn}
=\frac{\binom nr}{\binom Dr}.
$$

Thus (6) also retains the precise degree elevation in the polarization; replacing D by n would change the actual operator.

## Why stability does not remove the highest kernel

The exact kernel reduction in the inherited rectangle note allows any nonzero kernel to be represented by a nonzero homogeneous highest vector

$$
P\in V_n,\qquad \sum_i\partial_{X_i}P=0.
$$

Such a vector has positive total degree, because constants are not killed by (1). It is invariant under simultaneous translation, so

$$
P(t,\ldots,t)=P(0,\ldots,0)=0
\qquad(t\in\mathbb C).
\tag{7}
$$

Every nonempty domain $\Omega$ contains a diagonal point $(t,\ldots,t)$, so this P is not $\Omega$-stable. Consequently the nonvanishing theorem above does not test the very highest vectors that remain in the kernel problem. It supplies a correct cone-preservation statement, but no new whole-source rank bound or sign of $\gamma_n$ is inferred from it.

## Cumulant boundary for the actual kernel

The multilinear lift of $K_Y$ to the squarefree algebra on D slots is

$$
\mathcal M_Y(t_1,\ldots,t_D)
=\sum_{S\subseteq[D]}\mu_{|S|}(Y)t_S,
\qquad t_i^2=0.
\tag{8}
$$

Its constant coefficient is one. For any three different slots i,j,k, the coefficient of $t_it_jt_k$ in the nilpotent logarithm is

$$
\kappa_{ijk}=\mu_3-3\mu_2\mu_1+2\mu_1^3.
\tag{9}
$$

Let

$$
\bar y=\frac1n\sum_i y_i,\qquad
m_a=\frac1n\sum_i(y_i-\bar y)^a.
$$

Newton's elementary identities on the duplicated D-entry population give

$$
\boxed{\kappa_{ij}=-\frac{m_2}{2n-1},\qquad
\kappa_{ijk}=\frac{2m_3}{(2n-1)(2n-2)}.}
\tag{10}
$$

For a direct derivation, let $r_a=D^{-1}\sum_{u\in Y^{[2]}}u^a$. Then

$$
\mu_1=r_1,\qquad
\mu_2=\frac{Dr_1^2-r_2}{D-1},\qquad
\mu_3=\frac{D^2r_1^3-3Dr_1r_2+2r_3}{(D-1)(D-2)}.
$$

Substitution in (9) leaves $2(r_3-3r_1r_2+2r_1^3)/((D-1)(D-2))$, proving the second formula. The first follows similarly.

The second cumulant is the already known negative-variance obstruction. The third has no uniform sign, even with positive Y. Uniformly for every $n\ge3$, take

$$
y_1=m+(n-1)t,\qquad y_2=\cdots=y_n=m-t,
\qquad m>0,\quad0<|t|<m/(n-1).
$$

All entries are positive, and

$$
m_3=(n-1)(n-2)t^3,\qquad
\boxed{\kappa_{ijk}=\frac{n-2}{2n-1}t^3.}
\tag{11}
$$

For $t>0$, this is positive. The strict inequality persists under small perturbations making the entries of Y pairwise distinct. Sinclair's class $\mathcal{LC}_D$ requires every cumulant of order at least two to be nonpositive (Definition 5.1 of the cited source). Therefore the actual kernel (8) does not belong uniformly to that class on the positive distinct-weight locus. Its closure and sign results cannot be applied to the entire actual family through this direct identification.

No matrix example or instance enumeration is involved in (11): it is one formula in the arbitrary parameter n. No claim is made that every Y fails the class condition, or that no different useful convolution representation exists.

## Remaining implication

The finite-free connection is exact, and it identifies a strong stability-preserving fixed operator with explicit symbol. It does not supply the inverse of the stable symmetric-function operator

$$
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}e_r[2X]h_r^\perp.
$$

That operator appends a variable, contracts it using a kernel depending on the same remaining alphabet, and then sums the resulting terms. A fixed-Y coefficientwise convolution inverse omits this shared dependence and the evaluation in (3).

The unresolved scalar $\gamma_n=(T_{n,n+1}^{-1}e_{n+1})[1]$ would need additional control of the actual inverse or a class containing its preimage. The present stability cone excludes the unresolved highest vectors by (7), while the natural squarefree cumulant kernel fails the stronger uniform sign condition by (11). Thus no boundary-scalar nonvanishing, complete rectangle injection, projected-power determinant theorem, or new RC range is claimed.
