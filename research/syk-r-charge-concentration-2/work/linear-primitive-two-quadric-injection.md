# Linear primitive injection modulo two quadrics

Date: 2026-10-25. Author: Lacia research team. Status: uniform analytical proof, awaiting independent review.

The unit [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. This note resolves the linear-primitive injection requested in the common-line residual of [the odd-base continuation](continuation-20261023-odd-base.md).

## Statement

Let $q=2s+3\ge5$, let $\dim W=3q-3=2n$ with $n=3s+3$, and fix a symplectic bivector $X\in\Lambda^2W$.

**Theorem.** For generic actual coefficients $Y\in\Lambda^2W$ and $\eta\in\Lambda^qW$, multiplication induces an injection

$$
\boxed{\qquad
\eta:W\hookrightarrow \bigl(\Lambda W/(X,Y)\bigr)^{q+1}.
\qquad}
\tag{1}
$$

In fact, for every $Y$ for which the alternating pencil $(X,Y)$ has $n$ distinct characteristic roots, the good coefficients $\eta$ form a nonempty Zariski open in $\Lambda^qW$.

The proof works in the wider range $2\le q\le n-1$. Here this inequality holds because $n-q=s\ge1$.

## Coordinate quotient

Choose a decomposition

$$
W=\bigoplus_{i=1}^n(\mathbb Ce_i\oplus\mathbb Cf_i),
\qquad
J=(e_1f_1,\ldots,e_nf_n)\subset\Lambda W.
\tag{2}
$$

The quotient $B=\Lambda W/J$ has a basis consisting of those exterior coordinate monomials that use at most one of $e_i,f_i$ for each $i$. In particular it retains the direct grading by the number of $e$ variables and the number of $f$ variables.

Choose

$$
\alpha\in\Lambda^q\langle e_1,\ldots,e_n\rangle,
\qquad
\beta\in\Lambda^q\langle f_1,\ldots,f_n\rangle
\tag{3}
$$

such that every coordinate restriction $\alpha_{\widehat i}$ obtained by setting $e_i=0$, and every restriction $\beta_{\widehat i}$ obtained by setting $f_i=0$, is nonzero. Such choices exist whenever $q\le n-1$: one may take the sum, with coefficient one, of all increasing coordinate $q$-wedges in each of the two spaces. Put

$$
\eta=\alpha+\beta.
\tag{4}
$$

For

$$
v=\sum_{i=1}^n a_i e_i+\sum_{i=1}^n b_i f_i,
\tag{5}
$$

the component of $\eta v$ in $B^{q+1}$ with exactly one $e$ variable and $q$ $f$ variables is

$$
(-1)^q\sum_{i=1}^n a_i e_i\beta_{\widehat i}.
\tag{6}
$$

Its summands for different $i$ have disjoint coordinate supports because their unique $e$ variable has different index. Each summand's fixed factor $e_i\beta_{\widehat i}$ is nonzero in $B$. Thus vanishing of (6) implies $a_i=0$ for every $i$.

Similarly, the component with $q$ $e$ variables and exactly one $f$ variable is

$$
\sum_{i=1}^n b_i\alpha_{\widehat i}f_i.
\tag{7}
$$

Its summands are nonzero and have disjoint coordinate supports, so its vanishing implies $b_i=0$ for every $i$. The two components (6) and (7) are different because $q\ge2$; they also differ from the all-$e$ and all-$f$ components.

Consequently the actual coefficient (4) satisfies

$$
\boxed{\eta:W\hookrightarrow B^{q+1}.}
\tag{8}
$$

This argument uses only two actual exterior forms. It does not replace their multiplication map by a freely chosen matrix.

## Alternating pencil

Suppose now that

$$
X=\sum_{i=1}^n e_if_i,
\qquad
Y=\sum_{i=1}^n\lambda_i e_if_i.
\tag{9}
$$

Then $(X,Y)\subseteq J$, so the quotient map

$$
\Lambda W/(X,Y)\longrightarrow\Lambda W/J
\tag{10}
$$

shows that (8) implies (1), for every choice of the scalars $\lambda_i$.

For completeness, the pairs in (9) with distinct $\lambda_i$ exhaust a nonempty Zariski open of $Y$ for the fixed symplectic $X$, up to a change of symplectic basis. Indeed, writing the bivectors as skew matrices, let $\omega=X^{-1}$ and $A=Y\omega$. Then $A^t\omega=\omega A$, so $A$ is self-adjoint for the alternating form $\omega$. The characteristic polynomial is the square of the characteristic Pfaffian polynomial of the pencil. Distinct roots of that degree-$n$ polynomial give mutually orthogonal, nondegenerate generalized eigenspaces of dimension two. A self-adjoint endomorphism of a two-dimensional symplectic space is scalar. Thus these are ordinary eigenspaces and give (9). The distinct-root condition is open and nonempty, as the displayed diagonal pencil already witnesses.

For each such fixed $Y$, (8) gives a coefficient $\eta$ satisfying (1). Since the quotient by $(X,Y)$ is fixed, injectivity is a matrix-rank open condition in $\eta$. This proves the fiberwise assertion of the theorem.

## Joint genericity

The rank of the ideal component must be retained when passing from a special pencil to a joint generic statement. Set

$$
M_Y:(\Lambda^{q-1}W)^2\longrightarrow\Lambda^{q+1}W,
\qquad
(a,b)\longmapsto Xa+Yb,
\tag{11}
$$

and let $\rho$ be its largest rank as $Y$ varies. Its rank-$\rho$ locus is a nonempty Zariski open. Intersect it with the nonempty regular-pencil open just described, and choose $Y_0$ there. The coordinate construction gives an actual $\eta_0$ for which the augmented map

$$
[M_{Y_0},\eta_0]:
(\Lambda^{q-1}W)^2\oplus W\longrightarrow\Lambda^{q+1}W
\tag{12}
$$

has rank $\rho+2n$.

The nonvanishing of a corresponding minor, together with the rank-$\rho$ condition on $M_Y$, defines a nonempty joint open of $(Y,\eta)$ on which (1) holds. This avoids any inference from a rank drop of the ideal at a special dependent pair of quadrics. The theorem follows for each fixed symplectic $X$, and hence also on a nonempty joint open when $X$ varies among symplectic forms.

## Common-line consequence

In the notation of the common-line residual, suppose a preceding argument has reduced the actual principal chain equations to

$$
Xu_0+Yu_1=\eta v_0,
\qquad
Xu_1+Yu_2=\eta v_1,
\qquad v_0,v_1\in W.
\tag{13}
$$

On the open supplied by (1), reduction modulo $(X,Y)$ forces

$$
v_0=v_1=0.
\tag{14}
$$

Thus this particular residual primitive is completely removed. No cycle hypothesis is needed for the implication from (13) to (14).

The argument does not prove the preceding minimal-kernel assertion for $\eta(X^{s-1})^{-1}\eta$, nor does it establish generation of the remaining exterior quadratic-chain kernel. Those are separate requirements in the common-line strategy. In particular, this theorem alone neither excludes all common-line chains nor proves the RC proposition.
