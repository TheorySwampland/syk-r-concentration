# Septic thirteen-variable torus obstruction

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Status: proved obstruction to the specified weight-zero coefficient family, with a conditional local repair analysis. The parent identified the explicit monomial after a separately authorized exact diagnostic; this contributor independently checked the subset argument and the perturbation consequence below. This contributor performed no coefficient selection, matrix construction, determinant calculation, rank trial, or exact-kernel computation, and used no child agent.

The [retained extension source](septic-thirteen-fifteen-auxiliary-extension.md) and [thirteen-variable output](septic-auxiliary13-torus.json) describe the original candidate. Its isolated modular failure is explained here by a characteristic-zero identity valid for every coefficient choice in the same torus family. This note does not alter those frozen artifacts or assert an obstruction outside that family.

## Explicit kernel

Give $X=\langle e_0,\ldots,e_{12}\rangle$ weights $w(e_j)=j-6$, and let

\[
R_3=\mathbf C[t]/(t^3),\qquad |t|=2,\qquad
\delta=\sigma+t\rho+t^2\Psi,
\]

where $\sigma\in\Lambda^7X$, $\rho\in\Lambda^5X$, and $\Psi\in\Lambda^3X$ all have torus weight zero. The degree-five, weight-zero source is

\[
E_0=(\Lambda^5X)_0\oplus t(\Lambda^3X)_0\oplus t^2X_0,
\qquad \dim E_0=73+18+1=92.
\]

Set

\[
\alpha=e_4e_5e_6e_7e_8.
\tag{1}
\]

Its weights are $-2,-1,0,1,2$, so $\alpha$ is a nonzero element of $E_0$. Its complementary coordinate set $Y$ has weights

\[
\{-6,-5,-4,-3,3,4,5,6\}.
\tag{2}
\]

There is no weight-zero odd subset of this set:

* A singleton cannot have weight zero.
* A zero-sum triple would have two weights of one sign and one of the other. Their positive magnitudes would satisfy $a+b=c$, with distinct $a,b\in\{3,4,5,6\}$ and $c\in\{3,4,5,6\}$. But $a+b\ge3+4=7>6$.
* The total weight of $Y$ is zero. A zero-sum five- or seven-subset would therefore have a zero-sum complementary three- or one-subset, which has just been excluded.

Every weight-zero monomial of exterior degree $3$, $5$, or $7$ consequently meets the support of $\alpha$. Exterior multiplication gives the coefficient-independent identities

\[
\sigma\alpha=\rho\alpha=\Psi\alpha=0,
\qquad \delta\alpha=0.
\tag{3}
\]

Thus the length-three map $T_{3,13}$ is singular for every actual triple in the stated torus family. This is an exact identity over the integers, not a modular accident or an Euler-identity heuristic. The weighted source degree is five, less than the differential degree seven, so $\alpha$ also represents a nonzero class in $H^5(R_3\otimes\Lambda X,\delta)$: there is no incoming degree.

## Forced corank

Let $\lambda$ extract $t^2e_0\cdots e_{12}$. The pairing

\[
B(u,v)=\lambda(u\delta v)
\]

is alternating on degree five. Its restriction to $E_0$ is an alternating $92\times92$ matrix. Equation (3) puts $\alpha$ in its radical. An alternating matrix over a field of characteristic different from two has even rank, so

\[
\operatorname{corank} B|_{E_0}\ge2,
\qquad \operatorname{rank}B|_{E_0}\le90.
\tag{4}
\]

The identity supplies one fixed radical vector; parity supplies at least one further radical direction, which need not be independent of the coefficients. It does not prove that the universal corank is exactly two. The parent separately reports exact nullity two for the retained candidate; this note does not independently reproduce that arithmetic.

In particular, changing the seed while keeping all three forms weight zero cannot repair the failed criterion. The thirteen-variable application remains unavailable through this coefficient family. This conclusion concerns the specified family and criterion; it neither excludes unrestricted thirteen-variable triples nor affects the fifteen-variable candidate and its separate review.

## First-order repair limitation

The same subset argument is stronger than (3). Every monomial in a weight-zero source component has exterior degree $5$, $3$, or $1$. If such a monomial were disjoint from $\alpha$, its support would be a zero-sum odd subset of (2). Hence

\[
\alpha v=0\qquad\text{for every }v\in E_0.
\tag{5}
\]

Let $\dot\delta=\dot\sigma+t\dot\rho+t^2\dot\Psi$ be an arbitrary coefficient perturbation, with no torus restriction. Its pairing variation satisfies

\[
\dot B(\alpha,v)=\lambda(\alpha\dot\delta v)=0
\qquad(v\in E_0),
\tag{6}
\]

because $\alpha v=0$. The coefficient degrees and exterior signs do not change this vanishing.

Suppose now that the full retained pairing has a two-dimensional radical $K\subseteq E_0$, as follows if the parent's reported exact nullity-two diagnostic is combined with the nonzero determinants of all other weight blocks. Write $K=\langle\alpha,\beta\rangle$. Equation (6) kills the $\alpha$ row of $\dot B|_K$, and alternation kills its diagonal. Therefore

\[
\dot B|_K=0
\quad\text{for every allowed exterior coefficient variation.}
\tag{7}
\]

Consequently, first-order restriction to the existing two-dimensional kernel cannot certify a repair, even when coefficients of nonzero torus weight are allowed.

For precision, choose a complementary subspace on which the original pairing is nonsingular. A linear perturbation has block form

\[
M(\varepsilon)=
\begin{pmatrix}
A_0+\varepsilon A_1&\varepsilon C\\
-\varepsilon C^{\mathsf T}&\varepsilon D
\end{pmatrix},
\qquad A_0\text{ invertible},\quad D=0.
\]

The effective alternating form on $K$ is its Schur complement

\[
S(\varepsilon)
=\varepsilon^2C^{\mathsf T}(A_0+\varepsilon A_1)^{-1}C.
\tag{8}
\]

It starts at second order. Thus the Pfaffian along a linear perturbation vanishes to order at least two and the determinant to order at least four. No nonzero second-order coefficient is asserted here.

Weight bookkeeping further constrains a possible repair. Both endpoints in $K$ have weight zero, and the original pairing couples opposite weights. A second-order passage through a nonzero weight block therefore requires perturbing coefficient weights $w$ and $-w$. At higher order, the inserted coefficient weights must sum to zero. Perturbations remaining entirely in weight zero preserve the exact vector (1) at every order. Balanced nonzero weights can permit a repair through (8), but their sufficiency has not been established.

## Scope

The proven result is a uniform torus-family obstruction, together with the vanishing of the first-order kernel restriction under the stated nullity-two premise. No additional arithmetic, coefficient trial, or concentration dimension is claimed. An unrestricted repair would require a separate argument or separately authorized certificate.
