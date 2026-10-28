# A graded family with an active highest carrier

Date: 2026-10-28. Status: the complete linear family classification below is proved, including every term on the kernel of the highest component. The proof is new and has not received a separate independent review. It is a pure support theorem; the actual endpoint and Cartan equations are not imposed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior matrix, parameter-instance enumeration, or numerical rank certificate is used.

## Setup

Let $p\ge4$, put $q=p+2$, and let $V,K$ be vector spaces over a characteristic-zero field. Consider a linear map

$$
\lambda=(\lambda_a,\lambda_b,\lambda_c,\lambda_d):
K\longrightarrow
\Lambda^{q-2}V\oplus(\Lambda^{q-1}V)^2\oplus\Lambda^qV.
$$

Assume that the joint essential support of every tuple has dimension at most $q$, and that $\lambda_d\ne0$. Whenever $\lambda_d(k)\ne0$, it is a decomposable $q$-form and determines a unique carrier

$$
S(k)=\operatorname{supp}\lambda_d(k),\qquad
\lambda_g(k)\in\Lambda^{a_g}S(k),\qquad
(a_a,a_b,a_c,a_d)=(q-2,q-1,q-1,q).
\tag{1}
$$

Put $r=\operatorname{rank}\lambda_d$ and $K_0=\ker\lambda_d$. There is a fixed-carrier case for $r=1$, and an alpha or beta case for $r\ge2$.

## The highest kernel has a fixed common support

For every lower component,

$$
\boxed{\lambda_g(K_0)\subseteq\Lambda^{a_g}B,\qquad
B=\bigcap_{\lambda_d(k)\ne0}S(k).}
\tag{2}
$$

Indeed, if $z\in K_0$ and $\lambda_d(k)\ne0$, then $k+tz$ has the same highest component and carrier for every scalar $t$. Subtracting two values of the lower linear map puts $\lambda_g(z)$ in $\Lambda^{a_g}S(k)$.

The identity $\bigcap_i\Lambda^aS_i=\Lambda^a(\bigcap_iS_i)$ is literal. For two subspaces, choose complements to their intersection and compare exterior multidegrees; then iterate a finite family with the same intersection. Thus (2) retains every kernel term.

## Rank one: one fixed carrier

If $r=1$, there are a fixed $q$-plane $S$, a volume $\nu_S\in\Lambda^qS$, and a nonzero $f\in K^*$ such that

$$
\boxed{\lambda_d(k)=f(k)\nu_S,\qquad
\lambda_g:K\longrightarrow\Lambda^{a_g}S
\ \text{arbitrary}\quad(g=a,b,c).}
\tag{3}
$$

The lower maps have image in this fixed space on the dense set $f(k)\ne0$, hence everywhere. Conversely every family (3) has the required joint-support bound.

The lower maps on $\ker f$ need not vanish or lie in a smaller $(q-1)$-plane. This case cannot be replaced by the moving-carrier formula below.

## The alpha highest image

Suppose $r\ge2$ and the decomposable linear space $\operatorname{im}\lambda_d$ is alpha type. Choose a fixed $(q-1)$-plane $R\subset V$, a volume $\nu_R$, and a complement to $R$. There is a linear map $t:K\to V/R$, lifted into that complement and of rank $r$, such that

$$
\lambda_d(k)=\nu_R\wedge t(k).
\tag{4}
$$

The active carrier is $R\oplus\mathbf kt(k)$ and the common intersection is $B=R$.

**Theorem.** The lower components are exactly

$$
\boxed{
\lambda_g(k)=A_g(k)+t(k)\wedge\omega_g,\qquad
A_g:K\to\Lambda^{a_g}R\text{ linear},\qquad
\omega_g\in\Lambda^{a_g-1}R\text{ fixed}.}
\tag{5}
$$

Each $A_g$ is arbitrary on the full $K$, including $\ker t$.

For necessity, decompose a lower map by exterior degree in the complement of $R$. Every component of degree at least two vanishes on the dense active set and hence identically. The degree-one component is a linear map

$$
G_g:K\longrightarrow t(K)\otimes\Lambda^{a_g-1}R
$$

with $G_g(k)\in t(k)\otimes\Lambda^{a_g-1}R$. Formula (2) makes it zero on $\ker t$, so it descends to $t(K)$. A linear map $u\mapsto G(u)$ with $G(u)\in u\otimes M$ is $u\mapsto u\otimes\omega$ when $\dim t(K)\ge2$: compare two independent vectors and their sum, then every further vector. This gives the fixed $\omega_g$. The degree-zero component is the arbitrary $A_g$.

Conversely, (5) is supported on $R+\mathbf kt(k)$ when $t(k)\ne0$, and on $R$ at the highest kernel. Thus (4)--(5) are sufficient.

In the original degrees, $\dim R=p+1$ and

$$
\begin{aligned}
\lambda_a(k)&=A_a(k)+t(k)\wedge\omega_a,
&A_a(k)&\in\Lambda^pR,&\omega_a&\in\Lambda^{p-1}R,\\
\lambda_b(k)&=b(k)\nu_R+t(k)\wedge\omega_b,
&&&\omega_b&\in\Lambda^pR,\\
\lambda_c(k)&=c(k)\nu_R+t(k)\wedge\omega_c,
&&&\omega_c&\in\Lambda^pR.
\end{aligned}
\tag{6}
$$

A different linear lift of $t$ changes only $A_g$ by the corresponding $R$-valued wedge term.

## The beta highest image

Suppose instead that $\operatorname{im}\lambda_d$ is beta type. Fix a $(q+1)$-plane $H\subset V$ and a volume $\Omega_H$. There is a linear map

$$
x:K\longrightarrow H^*,\qquad U=x(K),\qquad\dim U=r,
$$

such that

$$
\lambda_d(k)=\iota_{x(k)}\Omega_H.
\tag{7}
$$

The active carrier is $\ker x(k)\subset H$, and the common carrier is

$$
B=\operatorname{Ann}_H U,\qquad \dim B=q+1-r.
\tag{8}
$$

Choose $K=K_0\oplus K_1$ with $x:K_1\xrightarrow{\sim}U$, and let $z(k)$ be the resulting projection to $K_0$.

**Theorem.** The lower components are exactly

$$
\boxed{
\lambda_g(k)=\iota_{x(k)}\Omega_g+Q_g(z(k)),\qquad
\Omega_g\in\Lambda^{a_g+1}H,\qquad
Q_g:K_0\to\Lambda^{a_g}B\text{ linear}.}
\tag{9}
$$

For the chosen splitting, $\Omega_g$ is unique modulo $\Lambda^{a_g+1}B$, while $Q_g=\lambda_g|_{K_0}$ is intrinsic.

All lower images lie in $\Lambda^{a_g}H$ by density of the active set. Formula (2) gives the asserted kernel restriction. On the complement, a linear map $G_g:U\to\Lambda^{a_g}H$ must satisfy

$$
\boxed{\iota_uG_g(u)=0\qquad(u\in U),}
\tag{10}
$$

because a form is supported on $\ker u$ exactly when contraction by $u$ kills it. The following calculation proves that every such map is a contraction of one fixed form.

## The linear Koszul calculation

Split $H=B\oplus C$, with $U=C^*$. Let $c_i$ be a basis of $C$ and $x_i$ the corresponding coordinate functions on $U$. Regard $G(u)$ as a polynomial of degree one, and decompose by its $C$ exterior degree:

$$
G=\sum_jG_j,\qquad
G_j\in\mathbf k[x]_1\otimes\Lambda^jC\otimes\Lambda^{a-j}B.
$$

Set

$$
d=\sum_i x_i\iota_{c_i^*},\qquad
\varepsilon=\sum_i c_i\wedge\partial_{x_i}.
$$

The contraction/wedge identities and the polynomial product rule give

$$
d\varepsilon+\varepsilon d
=(\text{polynomial degree}+\text{$C$ exterior degree})\,\mathrm{id}.
\tag{11}
$$

Equation (10) gives $dG_j=0$ separately. Therefore

$$
\Omega_j=\frac{1}{j+1}\varepsilon G_j
$$

is constant in the polynomial variables and satisfies $d\Omega_j=G_j$. Summing proves

$$
\boxed{G(u)=\iota_u\Omega,\qquad
\Omega=\sum_j\frac{1}{j+1}\varepsilon G_j\in\Lambda^{a+1}H.}
\tag{12}
$$

Two primitives differ by a form killed by every $u\in U$, namely a form in $\Lambda^{a+1}B$. This proves (9), including uniqueness, without an additional generic-rank or exactness assumption.

Conversely, both terms of (9) are killed by $x(k)$: contraction squares to zero, and $B\subseteq\ker x(k)$. At $k\in K_0$, all lower values are supported on $B$, whose dimension is at most $q-1$ because $r\ge2$. Thus (7)--(9) satisfy the joint-support bound at every point.

## Exact kernel term in the relevant degrees

For the beta family, $\dim H=p+3$ and $\dim B=p+3-r$.

* If $r\ge4$, then $\dim B\le p-1$, so every lower kernel term is zero. All four graded components factor through $x:K\to U$.
* If $r=3$, then $\dim B=p$. Only $Q_a:K_0\to\Lambda^pB$ can remain, and its target is a line. Both middle kernel terms vanish.
* If $r=2$, then $\dim B=p+1$. One retains $Q_a:K_0\to\Lambda^pB$ and both $Q_b,Q_c:K_0\to\Lambda^{p+1}B$. The critical target has dimension $p+1$, and each middle target is a line.

The primitives are unique in these cases except that at $r=2$, $\Omega_a$ is defined modulo the line $\Lambda^{p+1}B$. The middle primitives have no ambiguity.

These are genuine terms on the kernel of the highest component. A choice of complement does not remove a nonzero $Q_g$. Changing that complement changes the complementary primitive by a contraction representing the transferred $B$-valued map; it leaves the original family unchanged.

## Exhaustion and overlap

The image of $\lambda_d$ is a linear space consisting entirely of decomposable $q$-forms, so the elementary alpha/beta classification exhausts the alternatives. Two independent supporting $q$-planes meet in dimension $q-1$. A further support adjacent to both either contains that intersection or lies in their $(q+1)$-dimensional sum; the two exclusive alternatives cannot coexist.

At rank two, the alpha and beta descriptions overlap: the common $(q-1)$-plane is the intersection of the two supports, and the beta $(q+1)$-plane is their sum. Both lower normal forms describe the same support-preserving families in different coordinates.

At rank at least three, the highest alternatives are distinct, since an alpha space and a beta space meet in vector-space dimension at most two. A beta highest image has $r\le q+1=p+3$; an alpha rank is limited only by the available quotient $V/R$.

The classification permits arbitrary dependence on the actual coefficient field. Over an infinite characteristic-zero field the polynomial support identities persist after algebraic closure, and the support flags and the linear Koszul construction are defined over the original field once the highest-image type is chosen.

## Actual-use boundary

An active highest component forces every lower component into its carrier, but does not force it to vanish. The alpha case retains arbitrary $R$-supported maps on all of $K$; the beta case retains exactly the kernel terms listed above. Both classes satisfy the joint-support bound.

Ineffective coefficient annihilation, actual paired-source transport, and the Cartan equations can impose additional constraints. None is inserted here without proof. This note supplies the complete active-highest support-preserver classification for those subsequent equations; it does not eliminate either family or establish RC.
