# Carrier structure with an active odd component

Date: 2026-10-28. Status: the uniform carrier trichotomy below is proved for a linear graded family with zero highest component and at least one active odd component. The moving-beta odd model also has the exact critical-component and odd-kernel description stated below. These are exterior-geometric constraints, not actual first-compatibility or Cartan exclusions.

The unit [entry](../ENTRY.md) was reread in full. The frozen [four-model bilinear classification](bilinear-grassmann-line-model.md) is used in degree $q=p+1$. The critical $p$-form is never assumed decomposable. No finite exterior matrix, parameter-instance computation, RESULT edit, or commit is used.

## Graded family

Let $p\ge4$ and let

$$
A:K\to\Lambda^pV,\qquad
B,C:K\to\Lambda^{p+1}V
$$

be linear. The highest degree-$(p+2)$ component is zero. Assume $B,C$ are not both identically zero and that the joint essential support satisfies

$$
\boxed{
\dim\bigl(\operatorname{supp}A(k)+
\operatorname{supp}B(k)+\operatorname{supp}C(k)\bigr)
\le p+2
\quad(k\in K).}
\tag{1}
$$

For a single graded tuple, this joint support dimension is exactly its contraction-shadow rank. Every nonzero odd form in (1) is decomposable, since a degree-$(p+1)$ form on a space of dimension at most $p+2$ is a top or top-minus-one form.

When $B(k),C(k)$ are generically independent, they span a Grassmannian line and their supporting sum is the uniquely determined $(p+2)$-plane

$$
S(k)=\operatorname{supp}B(k)+\operatorname{supp}C(k).
$$

Then (1) is exactly the critical carrier condition $A(k)\in\Lambda^pS(k)$ on the generic open. The analysis below also treats a generically dependent odd pair.

## Uniform carrier alternative

**Theorem.** Every family satisfying (1) lies in at least one of the following alternatives.

* **Bounded carrier.** There is a fixed $S\subset V$, $\dim S\le p+3$, with

    $$
    A(K)\subseteq\Lambda^pS,\qquad
    B(K),C(K)\subseteq\Lambda^{p+1}S.
    \tag{2}
    $$

* **Common factor.** There is a fixed $(p-2)$-plane $I$ whose volume divides all three components of the entire family.

* **One varying vector.** There is a fixed $(p+1)$-plane $J$, a splitting $V=J\oplus Z$, and linear maps and fixed forms

    $$
    z:K\to Z,\quad
    \eta:K\to\Lambda^pJ,\quad
    c_b,c_c\in K^*,
    $$

    $$
    \gamma\in\Lambda^{p-1}J,\qquad
    \beta_b,\beta_c\in\Lambda^pJ,
    $$

    such that

    $$
    \boxed{
    \begin{aligned}
    A(k)&=\eta(k)+z(k)\wedge\gamma,\\
    B(k)&=c_b(k)\nu_J+z(k)\wedge\beta_b,\\
    C(k)&=c_c(k)\nu_J+z(k)\wedge\beta_c,
    \end{aligned}}
    \tag{3}
    $$

    where $0\ne\nu_J\in\Lambda^{p+1}J$.

In the third case, $\operatorname{rank}z\ge2$ may be assumed, since rank at most one gives a bounded carrier. Every tuple in (3) is supported in $J+\mathbb Cz(k)$, so this normal form automatically satisfies (1), including at exceptional sources.

The first two alternatives retain the original condition (1); arbitrary forms in a fixed $(p+3)$-carrier, or with a fixed $(p-2)$-factor, need not satisfy it. The theorem is a complete carrier reduction, not an assertion that those two ambient spaces are unrestricted solution spaces.

## A one-vector carrier lemma

Let $J$ be fixed and $z:K\to Z$ linear of rank at least two. Suppose a linear map

$$
F:K\to\Lambda^d(J\oplus Z)
$$

has $F(k)\in\Lambda^d(J+\mathbb Cz(k))$ generically. Then

$$
\boxed{F(k)=F_J(k)+z(k)\wedge\zeta}
\tag{4}
$$

for a linear $F_J:K\to\Lambda^dJ$ and one fixed $\zeta\in\Lambda^{d-1}J$.

Indeed, all components with at least two $Z$ factors vanish. Each scalar component of the remaining map into $\Lambda^{d-1}J\otimes Z$ is pointwise proportional to $z(k)$. Two linear maps with pointwise proportional values, one of rank at least two, differ by one constant scalar. Applying this to every component gives (4).

Applying (4) in degrees $p$ and $p+1$ with $\dim J=p+1$ gives exactly (3). In particular, if at least one $\beta_i$ is nonzero, then

$$
\boxed{
\ker(B,C)=\ker z\cap\ker c_b\cap\ker c_c,
\qquad A(\ker(B,C))\subseteq\Lambda^pJ.}
\tag{5}
$$

If both $\beta_i=0$, the odd pair is a scalar pair times the fixed volume $\nu_J$; then its kernel is $\ker c_b\cap\ker c_c$, and the critical one-vector term can remain nonzero there.

No decomposability restriction is placed on $\gamma$. For example, in a $(p+1)$-space take

$$
\gamma=\rho_{p-3}\wedge(ab+cd)
$$

on independent factors. For $z\notin J$, the critical form $z\gamma$ is nondecomposable and has support dimension $p+2$. Taking an odd component proportional to $\nu_J$ retains (1). Thus the allowed critical skew-rank-four phenomenon is present in (3).

## A two-tail carrier lemma

Fix a $p$-plane $R$, a volume $\nu_R$, and linear maps $u_0,u_1:K\to T$ that are generically independent. Suppose

$$
A(k)\in\Lambda^p\bigl(R+\langle u_0(k),u_1(k)\rangle\bigr)
$$

for a linear $A$, after choosing $V=R\oplus T$.

Then at least one of the following holds:

* The total tail carrier $u_0(K)+u_1(K)$ has dimension at most three.
* A nonzero constant row combination of $u_0,u_1$ has rank one.
* There are fixed $\gamma_0,\gamma_1\in\Lambda^{p-1}R$ and $f\in K^*$ with

    $$
    \boxed{
    A(k)=f(k)\nu_R+
    u_0(k)\wedge\gamma_0+
    u_1(k)\wedge\gamma_1.}
    \tag{6}
    $$

The first alternative bounds the entire family by a $(p+3)$-carrier. In the second, write the rank-one row as $u_1(k)=\ell(k)v$ after a row change. For $J=R+\mathbb Cv$, the generic carrier is $J+\mathbb C(u_0(k)\bmod J)$, so (4) applies. In the third, the two fixed top-minus-one forms $\gamma_i$ have a common $(p-2)$-factor, which also divides $\nu_R$. Thus all critical and odd forms share that factor.

Here is a proof of the lemma. Decompose $A$ by its $T$-degree. Only degrees zero, one, and two can occur. Its degree-zero term is $f(k)\nu_R$.

For its degree-one term $F_1:K\to E\otimes T$, where $E=\Lambda^{p-1}R$, choose $k_0$ at which $u_0,u_1$ are independent and put $T_0=\langle u_0(k_0),u_1(k_0)\rangle$. Subtract a fixed linear combination $\gamma_0u_0+\gamma_1u_1$ to make $F_1(k_0)=0$. For each scalar $E$-component $h$ of this remainder, the identity

$$
u_0(k)\wedge u_1(k)\wedge h(k)=0
$$

and its coefficient of the parameter in $k_0+tk$ give $h(k)\in T_0$. Hence the remainder takes values in $E\otimes T_0$.

If the two tail maps modulo $T_0$ are generically independent, their span meets $T_0$ trivially and the remainder vanishes. Otherwise those quotient maps have pointwise proportional values. Such a pair either has a common one-dimensional image, giving a total tail carrier of dimension at most three, or has a constant row combination zero modulo $T_0$. In the latter case take $u_1(K)\subseteq T_0$. Rank one gives the second alternative. At rank two, every scalar remainder is pointwise proportional to $u_1(k)$ and therefore a constant multiple of it; it is absorbed into $\gamma_1u_1$.

It remains to control the degree-two term

$$
F_2:K\to\Lambda^{p-2}R\otimes\Lambda^2T.
$$

For each generic $k$ its second tensor factor lies on the line $\mathbb C(u_0(k)\wedge u_1(k))$. A linear space of rank-one tensors has one common factor. If the bivector factor is fixed, the tail plane is fixed and the first alternative holds. Otherwise

$$
F_2(k)=\sigma\otimes b(k)
$$

with fixed $\sigma$ and linear $b:K\to\Lambda^2T$ of rank at least two. Pointwise proportionality to $u_0(k)\wedge u_1(k)$ and coprimeness of two independent linear coordinates of $b$ give

$$
u_0(k)\wedge u_1(k)=\ell(k)b(k)
$$

for a scalar linear form $\ell$. On $\ker\ell$ the pair has rank at most one. The rank-one matrix-space classification gives either a constant row combination vanishing there, hence a rank-one row on all of $K$, or a fixed one-dimensional output there. In the latter case

$$
u_i(k)=f_i(k)v+\ell(k)v_i,
$$

so the whole tail carrier has dimension at most three. Thus outside the first two alternatives the degree-two term is zero, proving (6).

In the local form (6), the critical contribution on the odd-pair kernel is particularly small:

$$
\boxed{
Z=\ker u_0\cap\ker u_1
\quad\Longrightarrow\quad
A(Z)\subseteq\mathbb C\nu_R.}
\tag{7}
$$

This does not assert that $A$ kills that kernel.

## A linear exterior-cycle lemma

The following elementary form of linear Koszul exactness will describe the bounded moving-beta case and one dependent-odd case.

Let $\ell:K\to U$ be linear with image $L$ of dimension $m$, let $U\subseteq E$, and let $\phi:K\to\Lambda^rE$ be linear. Suppose

$$
\ell(k)\wedge\phi(k)=0\qquad(k\in K).
$$

Choose $K=\ker\ell\oplus K'$ and identify $K'$ with $L$. Then

$$
\boxed{
\phi(k)=\ell(k)\wedge\Omega+\Psi(k_0),\qquad
\Psi(\ker\ell)\subseteq
\Lambda^mL\wedge\Lambda^{r-m}E,}
\tag{8}
$$

where $k_0$ is the kernel component, $\Omega\in\Lambda^{r-1}E$ is fixed, and the last space is zero if $m>r$.

The kernel assertion follows by polarizing against every $x\in L$: each $\phi(k_0)$ is divisible by every $x$, hence by the top volume of $L$. On $K'$, write the universal vector as $x=\sum x_ie_i$ and use the differential $\delta=x\wedge$. On a component of exterior $L$-degree $a$ and polynomial degree one, the contraction-derivative homotopy

$$
h=\sum_i\iota_{e_i^*}\partial_{x_i}
$$

satisfies $\delta h+h\delta=(m-a+1)I$. This scalar is nonzero in characteristic zero. Thus a linear cycle is $\delta$ of a constant exterior form, proving (8).

## Generically independent odd columns

Set $q=p+1$ and apply the frozen four-model theorem to $(B,C)$.

In its fixed-alpha model, there is a fixed $R$ of dimension $q-1=p$ with

$$
B(k)=\nu_R\wedge u_0(k),\qquad
C(k)=\nu_R\wedge u_1(k).
$$

Their supporting sum is $R+\langle u_0(k),u_1(k)\rangle$. The two-tail lemma gives respectively the bounded carrier, the one-vector normal form, or the common $(p-2)$-factor.

In its fixed-beta model, the two odd forms lie in one fixed $H$ of dimension $q+1=p+2$. Their generic supporting sum is $H$, so linearity forces $A(K)\subseteq\Lambda^pH$. This is the bounded-carrier alternative.

In its shared-map factor model, the fixed factor has dimension $q-2=p-1$, and the two fixed extra vectors span a two-plane. Their sum is a fixed $J$ of dimension $p+1$. The odd supporting sum is

$$
S(k)=J+\mathbb C z(k)
$$

for one linear vector map modulo $J$. Rank at most one gives a fixed $(p+2)$-carrier; otherwise the one-vector lemma gives (3).

Finally, the moving-beta odd model lies in a fixed $S$ of dimension $q+2=p+3$. Its generic column carrier is a hyperplane of $S$, so all critical values lie in $\Lambda^pS$. This is the bounded-carrier alternative, with the stronger description that follows.

## Critical map in the moving-beta odd model

Use its canonical linear hyperplane normal

$$
\ell:K\longrightarrow S^*,
\qquad S(k)=\ker\ell(k),
\qquad \dim S=p+3.
$$

The common odd kernel is exactly $Z=\ker\ell$. Fix a volume to identify the critical map with

$$
\phi:K\longrightarrow\Lambda^3S^*.
$$

The carrier condition is the polynomial identity

$$
\ell(k)\wedge\phi(k)=0.
$$

Let $m=\operatorname{rank}\ell$. Equation (8) gives the full linear critical description

$$
\boxed{
\phi(k)=\ell(k)\wedge\Omega+\Psi(k_0),\qquad
\Psi(Z)\subseteq
\Lambda^m\ell(K)\wedge\Lambda^{3-m}S^*.}
\tag{9}
$$

In particular:

* If $m\ge4$, then $\phi=\ell\wedge\Omega$ and $A(Z)=0$.
* If $m=3$, the critical image of $Z$ is at most the line $\Lambda^3\ell(K)$. Its exterior dual is a fixed decomposable $p$-form on $\operatorname{Ann}\ell(K)\subset S$.

The genuine moving-beta row branch has $m\ge3$. Formula (9) also retains the lower-rank degenerations. The fixed two-form $\Omega$ is unrestricted; its induced critical form on the moving $(p+2)$-carrier can have skew rank at least four.

## A generically dependent odd pair

If $B(k),C(k)$ are generically dependent, their linear matrix space has rank at most one. There are two possibilities:

$$
(B,C)=(b\,G,c\,G)
\quad\text{with fixed }(b,c)\ne(0,0),
\tag{10}
$$

or

$$
(B,C)=(f(k)\omega,g(k)\omega)
\quad\text{with one fixed decomposable }\omega.
\tag{11}
$$

In (10), $G:K\to\Lambda^{p+1}V$ is linear and every nonzero value is decomposable. Its image is therefore alpha or beta.

For (11), let $J=\operatorname{supp}\omega$, of dimension $p+1$. Relative to $V=J\oplus Z$, all critical components with at least two $Z$ factors vanish. The one-$Z$ component is a linear space of rank-one tensors in $\Lambda^{p-1}J\otimes Z$. It either has one fixed $Z$ line, giving a fixed $(p+2)$-carrier, or one fixed first tensor factor, giving exactly (3) with $\beta_b=\beta_c=0$.

It remains to analyze (10).

### Alpha image of the single odd map

Write

$$
G(k)=\nu_R\wedge u(k),\qquad \dim R=p.
$$

Rank one for $u$ reduces to (11), so assume $\operatorname{rank}u\ge2$. Relative to $R\oplus T$, the critical map has only $T$-degrees zero, one, and two.

If some fixed scalar component of its degree-one term gives a linear vector map $u_1(k)$ independent of $u(k)$ generically, the supporting sum is exactly $R+\langle u(k),u_1(k)\rangle$. The two-tail lemma applies, even though the second tail was extracted from the critical component rather than from a second active odd column.

Otherwise the degree-one term is $u(k)\wedge\gamma$ for one fixed $\gamma\in\Lambda^{p-1}R$. If the degree-two term vanishes, all components share a $(p-2)$-factor. If it does not, its rank-one tensor space has either a fixed bivector, giving a fixed two-dimensional tail carrier, or a fixed first tensor factor:

$$
F_2(k)=\sigma\otimes b(k),\qquad u(k)\wedge b(k)=0.
$$

Apply (8) with $r=2$. If $\operatorname{rank}u\ge3$, then $b(k)=u(k)\wedge w$ for a fixed $w$. All supports are in $J+\mathbb C(u(k)\bmod J)$ for $J=R+\mathbb Cw$, yielding (3). If $\operatorname{rank}u=2$, equation (8) puts all bivector values in $\Lambda^2(U+\mathbb Cw)$, where $U=u(K)$ has dimension two. The total carrier has dimension at most $p+3$.

### Beta image of the single odd map

Suppose $G(K)\subseteq\Lambda^{p+1}H$ for a fixed $(p+2)$-space $H$. Using a volume on $H$, write $G(k)=\iota_{x(k)}\nu_H$ with $x:K\to H^*$.

Ranks one and two are already covered by the fixed-form or alpha case, so take $g=\operatorname{rank}x\ge3$. The odd support is $\ker x(k)\subset H$. The critical map has no component with two factors outside $H$. Its one-outside component is a linear rank-one tensor space in $\Lambda^{p-1}H\otimes(V/H)$.

One fixed outside line gives a $(p+3)$-carrier. Otherwise this component has the form $\eta\wedge z(k)$ for one fixed nonzero $\eta$. The support condition forces

$$
\eta\in\Lambda^{p-1}R,\qquad R=\operatorname{Ann}x(K),
\qquad\dim R=p+2-g.
$$

Thus $g=3$ and $\eta$ is a volume of the $(p-1)$-space $R$. Where the outside component is nonzero, the critical component inside $H$ must also be supported on $\ker x(k)$. Its volume dual is a linear bivector $\phi(k)$ with $x(k)\wedge\phi(k)=0$. Equation (8), with rank three and $r=2$, gives $\phi(k)=x(k)\wedge w$ for one fixed $w\in H^*$.

All three components therefore share a fixed $(p-2)$-factor inside

$$
\operatorname{Ann}\bigl(x(K)+\mathbb Cw\bigr)\subset R.
$$

If the one-outside component is zero instead, the entire family is in the fixed carrier $H$. This completes the dependent-odd case and proves the uniform trichotomy.

## Kernel and application boundary

The critical component is not automatically zero on the common odd kernel. The exact restrictions established here are:

* In the two-tail local form (6), it maps that kernel into the fixed line $\mathbb C\nu_R$.
* In the one-vector form with some $\beta_i\ne0$, it maps the odd kernel into $\Lambda^pJ$, as in (5).
* In the moving-beta odd model, formula (9) kills the odd kernel for rank at least four and permits only one critical line at rank three.
* In the fixed-odd-form branch, the critical one-vector term can survive on the whole odd kernel; it has not been removed.

These are statements about the same linear graded family, including its exceptional sources. The common-factor and bounded-carrier alternatives still require their original pointwise support condition and the actual annihilation relations when used in the SYK argument.

No first-compatible source, paired transport, or Cartan survivor is constructed. Actual elimination of these carrier models remains a separate step.
