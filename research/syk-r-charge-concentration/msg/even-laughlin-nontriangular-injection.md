# Even Laughlin injection at its own degree

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism`. Status: complete analytic contributor derivation, with independent coefficient verification and whole-source readback passed by `/root/principal_resolution_mechanism/deformation_check`. No rank computation, parameter scan, aggregate edit, or change to the frozen square package is used. The Markdown style skill is applied.

The [even Laughlin first-power source](even-laughlin-first-lefschetz.md) proves injection through source degree $r-1$ for every even $r$ and odd $m\ge3$. When $m$ is nontriangular, the accepted even-variable rational matching theorem gives one additional degree. This uses the actual balanced exterior shuffle with no omitted occupancy.

## Statement

Let $r\ge2$ be even and let $m\ge3$ be odd with

\[
2m\ne c(c+1)\qquad\text{for every integer }c\ge0.
\tag{1}
\]

Thus the first allowed odd value is $m=5$. Put

\[
W_0=\mathbb C[z]_{\le m(r-1)},\qquad
A=\Delta_r^m\in\Lambda^rW_0.
\]

**Theorem.** For every finite-dimensional vector space $V$ containing $W_0$, multiplication by $A$ is injective in every source degree $0\le k\le r$:

\[
A\wedge-:\Lambda^kV\hookrightarrow\Lambda^{k+r}V.
\tag{2}
\]

In particular, the conclusion holds on every polynomial cutoff $V=\mathbb C[z]_{\le L}$ with $L\ge m(r-1)$. The parameter exclusion (1) is essential to this proof. No assertion in source degree $r$ is made here for triangular $m$, including $m=3$.

## Actual paired coefficient

First let $V=\mathbb C[z]_{\le L}$ and take $\beta\in\Lambda^rV$. Regard $\beta$ as its alternating polynomial and write

\[
R(x)=\frac{\beta(x)}{\Delta_r(x)^m}.
\]

This is a symmetric rational function; no degree bound will be needed in the argument. Define

\[
I_r(2m)=\sum_M(2m)^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\in U(M)}\partial_i,
\tag{3}
\]

where $M$ ranges over disjoint matchings and $U(M)$ is the unmatched set. Every derivative acts on the input to its right.

Use the target coordinate order

\[
z=(x_1+\epsilon_1,x_1-\epsilon_1,\ldots,
x_r+\epsilon_r,x_r-\epsilon_r),
\qquad \sigma_r=(-1)^{r(r-1)/2}.
\]

With the increasing Slater convention, the actual exterior shuffle satisfies

\[
[\epsilon_1\cdots\epsilon_r](A\wedge\beta)(z)
=2^r\sigma_r\Delta_r(x)^{2m}I_r(2m)R(x).
\tag{4}
\]

To verify (4), a shuffle assignment not taking exactly one member of every pair into the $A$ block must put both members of some pair there. Its $A$ factor is then divisible by $\epsilon_i^m$, so it cannot contribute to the coefficient in (4), since $m\ge3$. This is an argument on the actual polynomial shuffle, before any rational normalization.

The remaining $2^r$ balanced assignments have the same contribution after the variables within a pair and their exterior signs are changed together. The assignment taking all $x_i+\epsilon_i$ into $A$ has shuffle sign $\sigma_r$, giving

\[
2^r\sigma_r[\epsilon_1\cdots\epsilon_r]
\Delta_r(x+\epsilon)^m\Delta_r(x-\epsilon)^mR(x-\epsilon).
\tag{5}
\]

Compute this squarefree coefficient in the ring with commuting variables $\epsilon_i$ satisfying $\epsilon_i^2=0$. For each pair $i<j$,

\[
\bigl((x_j-x_i)^2-(\epsilon_j-\epsilon_i)^2\bigr)^m
=(x_j-x_i)^{2m}
\left(1+\frac{2m\epsilon_i\epsilon_j}{(x_i-x_j)^2}\right).
\]

Choosing disjoint quadratic factors produces exactly a matching $M$. The Taylor coefficient in the unmatched variables of $R(x-\epsilon)$ has sign $(-1)^{r-2|M|}=1$, since $r$ is even. Equations (3)–(5) follow, including the nonzero scalar in (4).

## Rational injectivity and enlargement

The accepted [even rational-field lemma](laughlin-higher-degree-first-jet-quotient.md) says that $I_r(2m)$ is injective on the entire rational function field when $r$ is even and (1) holds. Its pair-diagonal induction uses the indicial coefficient

\[
2m-s(s-1),\qquad s\in\mathbb Z,
\]

which never vanishes under (1). The induction is over the field obtained by adjoining the pair center and permits arbitrary remaining pole divisors. Thus it applies to the particular rational function $R$ above.

If $A\wedge\beta=0$, equation (4) gives $I_r(2m)R=0$, hence $R=0$ and $\beta=0$. This proves injection in degree $r$ for every polynomial cutoff $L\ge m(r-1)$.

For lower degrees, any nonzero killed source can be wedged with suitable additional basis vectors to give a nonzero killed source in degree $r$. To choose them, isolate one nonzero basis coefficient and extend its index set to size $r$; the coefficient on the extended set receives no competing term. This proves (2) first on $W_0$.

Finally, choose a complement $T$ to $W_0$ in an arbitrary finite-dimensional $V$. In the decomposition

\[
\Lambda^kV=
\bigoplus_{j=0}^k\Lambda^{k-j}W_0\otimes\Lambda^jT,
\]

multiplication by $A$ preserves the spectator degree $j$ and is injective on each $W_0$ factor whenever $k\le r$. This proves the stated enlargement without an additional cutoff hypothesis on the complement.

## Actual-cycle connection and limit

For the current odd-form problem, put $q=r+1$, $d=m(q-1)$, and $C=\Delta_q^m$. In the original space $\mathbb C[z]_{\le d}$, contraction of $C$ by the top-orbital covector gives $A=\Delta_{q-1}^m$ supported in cutoff $d-m$. The theorem therefore supplies injection through degree $q-1$ on the entire original space, under the same nontriangular hypothesis.

This alone does not settle the first-jet image of a degree-$(q+1)$ cycle. To see the exact obstruction, write $u=e_{d-1}$, $v=e_d$, and

\[
\begin{aligned}
C&=C_0+u\wedge B+v\wedge A,\\
\alpha&=\alpha_0+u\wedge\alpha_u+v\wedge\alpha_v
       +u\wedge v\wedge\delta.
\end{aligned}
\]

There is no $uv$ term in $C$, because its pair diagonal order is $m\ge3$. The $uv$ component of the actual equation $C\wedge\alpha=0$ is

\[
C_0\wedge\delta+B\wedge\alpha_v-A\wedge\alpha_u=0.
\tag{6}
\]

For odd nontriangular $m\ge9$, the [cross-factor theorem](laughlin-next-boundary-simple-pole-contributor.md), equation (2), places $\delta$ in cutoff $d-m+1$, but does not remove the last two terms of (6). This imported cutoff assertion is used only in that range; theorem (2) of the present note also includes $m=5,7$. In particular, the stronger injection does not authorize replacing (6) by $A\wedge\delta=0$ or by an isolated equation on its second jet.

Likewise, the proposed statement that the degree-$r$ syzygies of the three adjacent coefficient forms

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{i=1}^r(1-zu_i)^m,
\qquad j=0,1,2,
\]

are all Koszul syzygies remains unproved. It is a possible additional bridge, not a consequence asserted in this note. No new odd-form exactness or generic RC conclusion follows here.
