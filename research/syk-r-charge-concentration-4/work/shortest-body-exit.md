# The first balanced exit of an unequal body component

Date: 2026-11-01. Status: complete symbolic derivation, pending independent review. The shortest positive or negative partial-body exit has rank one, and its translates by the actual ratio operator jointly detect the whole originating CI component. The statement retains the specified balanced quotient; it is not a full corrected-normal or compound-injection theorem.

The [entry](../ENTRY.md) governs this continuation. The complete [CI basis and third-operator formula](ci-mixed-body.md) are used with their exact normalization and boundary convention. No physical parameter instance, sample rank, or numerical calculation is used.

## The actual partial operator and its exit quotient

Fix the complete body module $M_{s,2c}$, with $c\ge1$. Its CI component $(m,j)$ has

$$
c\le m\le s+c,\qquad -c\le j\le c,
\qquad A=m+j,\quad B=m-j.
$$

Write $b_{i,k}^{m,j}$ for the normalized CI monomial basis of [ci-mixed-body.md](ci-mixed-body.md), so $x,z$ raise $i,k$ with coefficient one and a vector outside its rectangle is zero. The critical and middle levels of this component have respectively $i+k=m-1$ and $i+k=m$.

Let $V_+$ and $W_+$ be the sums of these critical and middle levels over $j>0$, and let $V_0,W_0$ be their balanced counterparts $j=0$. Multiplication by $x$ gives an actual isomorphism

$$
x_+:V_+\xrightarrow{\sim}W_+.
$$

Indeed, for $j>0$, the two degrees lie on the plateau of the CI with $A=m+j>B=m-j$: the critical basis has $i=j-1,\ldots,m-1$, and multiplication by $x$ takes it bijectively to the middle basis with $i=j,\ldots,m$.

Using the complete CI projections, define

$$
\boxed{
C_+=x_+^{-1}\operatorname{pr}_{W_+}y|_{V_+},
\qquad
E_+=\pi_x\operatorname{pr}_{W_0}y|_{V_+},}
\tag{1}
$$

where

$$
\pi_x:W_0\longrightarrow W_0/xV_0
=\bigoplus_{m=c}^{s+c}\mathbb C\,[z^m].
\tag{2}
$$

Here $[z^m]$ means the balanced component's normalized monomial $b_{0,m}^{m,0}$ modulo $xV_0$. The inverse in (1) is only the displayed graded isomorphism. It is not localization of the body algebra. The exit quotient removes precisely the balanced middle vectors that can already be repaired by an $x$ multiple from the critical level.

The negative construction is analogous. On the sums $V_-,W_-$ with $j<0$, multiplication by $z$ is an isomorphism, and

$$
C_-=z_-^{-1}\operatorname{pr}_{W_-}y|_{V_-},
\qquad
E_-=\pi_z\operatorname{pr}_{W_0}y|_{V_-},
\tag{3}
$$

with $W_0/zV_0=\bigoplus_m\mathbb C[x^m]$.

## A unique shortest positive exit

Fix a source component $(m,d)$, with $1\le d\le c$. Its critical basis is

$$
e_k=b_{m-1-k,k}^{m,d},\qquad 0\le k\le m-d.
\tag{4}
$$

The actual third operator changes the CI label only by

$$
(m,j)\longmapsto(m+1,j),(m,j+1),(m,j-1),(m-1,j).
$$

The intervening inverse of $x$ preserves the component label. Therefore fewer than $d$ applications of $y$ cannot reach $j=0$ from $j=d$:

$$
\boxed{E_+C_+^r|_{V_{m,d}}=0\qquad(0\le r<d-1).}
\tag{5}
$$

At exactly $d$ applications, every step must decrease $j$ by one. There is only one component path,

$$
(m,d)\to(m,d-1)\to\cdots\to(m,1)\to(m,0),
\tag{6}
$$

and $m$ stays fixed. No upward, downward, or $j$-increasing term of $y$ can contribute at this order.

The coefficient of the $j$-decreasing body map is

$$
l_{m,j}=-\frac{c+j}{2(m+j)}.
$$

Before the last step, $x^{-1}y$ along (6) sends $b_{i,k}^{m,j}$ to $l_{m,j}b_{i-1,k+1}^{m,j-1}$. All these intermediate inverses are unique. After $d-1$ such steps and the final $y$, the exponent pair is $(i-d+1,k+d)$. Quotient (2) keeps it only when $i=d-1$, equivalently $k=m-d$ in (4).

Consequently the entire shortest-exit map is

$$
\boxed{
E_+C_+^{d-1}\left(\sum_{k=0}^{m-d}a_ke_k\right)
=\gamma^+_{m,d}\,a_{m-d}[z^m],}
\tag{7}
$$

where

$$
\boxed{
\gamma^+_{m,d}
=\prod_{j=1}^{d}l_{m,j}
=\frac{(-1)^d(c+1)_d}{2^d(m+1)_d}\ne0.}
\tag{8}
$$

Rising factorials are denoted by $(a)_d$. Every factor is nonzero because $m\ge c\ge d\ge1$. Thus this is a rank-one exit, including the one-dimensional source boundary $m=d$.

## The ratio translates detect every positive coefficient

On the same positive component define the actual graded ratio

$$
N_+=x^{-1}z:V_{m,d}\longrightarrow V_{m,d}.
$$

The CI normalization gives

$$
N_+e_k=e_{k+1}\quad(k<m-d),\qquad N_+e_{m-d}=0.
\tag{9}
$$

Combining (7) and (9), for $0\le a\le m-d$,

$$
\boxed{
E_+C_+^{d-1}N_+^a\left(\sum_k a_ke_k\right)
=\gamma^+_{m,d}\,a_{m-d-a}[z^m].}
\tag{10}
$$

The complete family in (10) is therefore a scaled coordinate-dual basis. In particular

$$
\boxed{
\bigcap_{a=0}^{m-d}\ker(E_+C_+^{d-1}N_+^a|_{V_{m,d}})=0.}
\tag{11}
$$

The assertion concerns these actual operators and the actual quotient (2), not independent replacement observations.

## The negative exit and its exact coefficient

For a source component $(m,-d)$, again $1\le d\le c$, take the critical basis

$$
\widetilde e_k=b_{k,m-1-k}^{m,-d},\qquad0\le k\le m-d.
$$

Fewer than $d$ steps cannot reach $j=0$. At exactly $d$ steps the only path is $-d\to-d+1\to\cdots\to0$, with $m$ fixed. It uses the actual $j$-increasing coefficients $r_{m,j}$ from the third-operator theorem. The result is

$$
\boxed{
E_-C_-^{d-1}\left(\sum_{k=0}^{m-d}a_k\widetilde e_k\right)
=\gamma^-_{m,d}\,a_{m-d}[x^m].}
\tag{12}
$$

Put $L=s+c$. Substituting $j=-a$ into the complete coefficient gives

$$
r_{m,-a}
=-\frac{(c+a)(L-a+2)(L+a+1)}
{2(m+a)(m-a+2)(m+a+1)}.
$$

Hence

$$
\boxed{
\begin{aligned}
\gamma^-_{m,d}
&=\prod_{a=1}^d r_{m,-a}\\
&=\frac{(-1)^d(c+1)_d}{2^d(m+1)_d}
\frac{(L+1)_{\underline d}(L+2)_d}
{(m+1)_{\underline d}(m+2)_d}\ne0.
\end{aligned}}
\tag{13}
$$

Falling factorials are denoted by $(a)_{\underline d}$. Every included term has a nonzero denominator and numerator in the actual range. The asymmetric scalar between (8) and (13) comes from the fixed highest-vector normalization in the CI model; it is not an independent choice of the two body maps.

The negative ratio $N_-=z^{-1}x$ sends $\widetilde e_k$ to $\widetilde e_{k+1}$ until the last basis vector, which it kills. Therefore

$$
\boxed{
\bigcap_{a=0}^{m-d}\ker(E_-C_-^{d-1}N_-^a|_{V_{m,-d}})=0,}
\tag{14}
$$

with the same explicit coefficient selection as (10), replacing $\gamma^+,[z^m]$ by $\gamma^-,[x^m]$.

## The correction retained and the remaining distinction

Before the shortest exit, every encountered component has a unique inverse for the chosen larger-variable action. At the exit, the quotient by $xV_0$ or $zV_0$ removes exactly its balanced image repair. Thus (7) and (12) are well-defined first-exit coefficients of the specified positive or negative partial-body recursion, with no arbitrary inverse or missing CI boundary.

A full auxiliary compound deformation can have additional source corrections outside this partial-body recursion, as well as cancellations between different leading components. Those corrections have not been identified with or eliminated by (1)--(3). In particular, (11) and (14) are joint detection statements; they do not assert that one actual net deformation realizes all of the observations independently, or that the full corrected normal has the same kernel as the displayed exit quotient.

The new result supplies an exact nonzero shortest balanced response and its complete ratio translates. Applying it to an actual Pfaffian lift or mixed normal still requires the corresponding actual transfer and repair space to be retained.
