# Infinitesimal symmetry of the critical quotient product

Date: 2026-10-28. Status: the full infinitesimal symmetry algebra of the critical multiplication tensor is classified. This is a new application of the completed normal-order and endpoint theorems, not a rank-locus reconstruction or an independent review.

This note addresses the exact product-factorization condition supplied by the global-section branch. It does not assume that an arbitrary transport satisfies that condition.

## Exact product identity

Put

$$
p=2s\ge4,\qquad \dim W=3p+2,\qquad
D=\omega^s,\qquad
V=E_p/\mathbb CD,\qquad T=E_{2p}/DE_p.
$$

Let

$$
\mu:\operatorname{Sym}^2V\longrightarrow T,\qquad
\mu(\alpha,\beta)=[\alpha\beta]
$$

be the actual critical multiplication tensor. It is surjective, since every exterior monomial of degree \(2p\) is the product of two monomials of even degree \(p\).

**Theorem.** Suppose \(A\in\operatorname{End}(V)\) and \(\Delta\in\operatorname{End}(T)\) satisfy

$$
\boxed{
\mu(A\alpha,\beta)+\mu(\alpha,A\beta)
=\Delta\mu(\alpha,\beta)
\quad(\alpha,\beta\in V).}
\tag{1}
$$

Then there are a scalar \(a\) and a symplectic derivation \(\delta\in\mathfrak{sp}(W,\omega)\) such that

$$
\boxed{
A=a\,\mathrm{id}_V+\delta^{(p)},\qquad
\Delta=2a\,\mathrm{id}_T+\delta^{(2p)}.}
\tag{2}
$$

Equivalently, \(A\) is induced by a conformally symplectic derivation of the exterior algebra. Conversely every pair (2) satisfies (1).

The scalar and symplectic summands in (2) are unique. Thus the full symmetry algebra is \(\mathbb C\oplus\mathfrak{sp}(W)\).

## The exact normal-order representative

For every decomposable \(\rho\in E_p\), one has \(\rho^2=0\). Equation (1) therefore gives

$$
[\rho A(\rho)]=0\quad\text{in }T.
$$

The full classification in [shared-response-classification.md](shared-response-classification.md) supplies a unique raw representative

$$
O\in F_{p-1}\subset\operatorname{End}(E_p),
\qquad O(D)\in\mathbb CD,
\tag{3}
$$

where \(F_j\) is the normal-order space of contraction order at most \(j\). This is the full space; no bounded-order or equivariant restriction has been imposed.

We will apply the raw pair test and Lefschetz endpoint exclusion from [principal-order-descent.md](principal-order-descent.md). The argument stops at \(F_1\), because pairs with disjoint support have a nonzero product and cannot be used as zero-product tests.

## Descent through every order above one

Suppose \(O\in F_t\), where \(t\ge3\) is odd. Put

$$
c=t-1,\qquad m=p-t,\qquad d=p-c=m+1.
$$

Then \(c\ge2\) and both \(c,d\) are even. Choose decomposable \(p\)-forms

$$
\alpha=\rho A_0,\qquad \beta=\rho B_0
$$

whose supports intersect in the \(c\)-plane of \(\rho\). Because \(c>0\),

$$
\alpha\beta=0.
$$

Equation (1) therefore implies

$$
\mathcal R_O(\alpha,\beta)
:=\alpha O(\beta)+\beta O(\alpha)\in DE_p.
\tag{4}
$$

On the other hand, the order bound \(t=c+1\) places the raw response in the exact carrier

$$
Q_m^{\mathrm{raw}}
=
\rho\left(
\Lambda^{2d-1}K\,\Lambda^tX
\oplus
\Lambda^{2d}K\,\Lambda^{t-1}X
\right),
\tag{5}
$$

where \(K\) is the \(2d\)-dimensional sum of the two tails and \(X\) is a complement. The reason is literal factor counting: each surviving operator term must contract all common factors, and has at most one contraction left for the tail.

For the nonempty dense pair open with symplectic common space and symplectic orthogonal tail sum, the exact endpoint theorem gives

$$
Q_m^{\mathrm{raw}}\cap DE_p=0.
\tag{6}
$$

It retains all primitive components of \(\omega^s\). Combining (4)--(6) makes the response zero in the raw exterior algebra on that dense pair family, hence on every pair with intersection dimension \(c\).

The full raw pair-test lemma gives

$$
\boxed{O\in F_{t-2}.}
\tag{7}
$$

Its representation-theoretic content is that \(F_t/F_{t-2}\) consists of the two multiplicity-one constituents of orders \(c\) and \(c+1\). The first is detected by contracting the common carrier and appending an outside \(c\)-form; the second by additionally contracting one tail factor and appending an outside \((c+1)\)-form. Since \(c\) and the tail degree are even, the first test adds rather than cancels.

Starting at \(t=p-1\) and iterating (7) gives

$$
\boxed{O\in F_1.}
\tag{8}
$$

No actual base avoidance estimate is needed in this descent: equation (1) already puts the zero-product response in \(DE_p\). The same \(D\) stays fixed while the carrier pair varies.

## The remaining derivation

The normal-order space \(F_1\) is exactly the image of \(\mathfrak{gl}(W)\) acting by derivations on \(E_p\); its scalar constituent is the Euler operator. Thus

$$
O=\widetilde\delta^{(p)}
\qquad\text{for some }\widetilde\delta\in\mathfrak{gl}(W).
$$

The line-preservation condition in (3) says

$$
s\,\omega^{s-1}\widetilde\delta(\omega)
=\widetilde\delta(D)\in\mathbb CD.
$$

Multiplication by \(\omega^{s-1}\) is injective on \(E_2\). Therefore

$$
\widetilde\delta(\omega)\in\mathbb C\omega,
$$

so \(\widetilde\delta\) is conformally symplectic. Split its scalar part off to obtain \(A=a\,\mathrm{id}+\delta^{(p)}\) with \(\delta\in\mathfrak{sp}(W)\).

The Leibniz identity gives

$$
\mu(A\alpha,\beta)+\mu(\alpha,A\beta)
=(2a\,\mathrm{id}+\delta^{(2p)})\mu(\alpha,\beta).
$$

The symplectic derivation preserves \(D\), so its target action descends to \(T\). Surjectivity of \(\mu\) makes \(\Delta\) unique, proving (2). The converse follows from the same identity.

## Scope for the global obstruction

The input needed from the global-section branch is the literal factorization (1) **before** the actual base quotient. A statement only modulo \(CZ\), or only on diagonal common-factor inputs, is not itself the hypothesis of this theorem.

Once that factorization has been proved and all noncritical transport blocks have been removed, (2) reduces the transport to the complete conformally symplectic derivation family. The separate actual derivation-transport exclusion may then be applied with its own hypotheses. The present note does not identify a moving polynomial family of invisible pencil kernels with one fixed transport.

The remaining coefficient-quadratic syzygy problem in [coefficient-polynomial-module.md](coefficient-polynomial-module.md) is likewise not solved by (2): its cubic polarization is different from the product-factorization identity (1).
