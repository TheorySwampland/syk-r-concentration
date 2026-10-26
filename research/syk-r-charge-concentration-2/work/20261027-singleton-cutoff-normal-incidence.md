# Singleton cutoff for the forced normal map

Date: 2026-10-27. Author: Lacia research team.

Status: one actual odd coefficient generically detects the full source below an explicit singleton cutoff in the positive-power normal map. This includes a linearly growing cutoff: at most $2\lfloor s/16\rfloor+1$ singleton pairs for every $s\ge128$. The proof retains cross-type cancellations through a sparse incidence estimate. It gives an exact restriction on the full forced kernel modulo its constant part, but does not eliminate a general forced source or establish a balanced witness in the power family.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Actual coefficient and source

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,
$$

and put

$$
L=\sum_i z_i,\qquad A=\sum_i\lambda_i z_i,
\qquad D=L^s,\qquad \alpha=A^{s+1},
$$

with positive pairwise distinct $\lambda_i$. Set $\mu_i=\lambda_i^{-1}$. Retain the primitive maps and actual-image projection from the [full primitive radical theorem](20261027-full-power-primitive-radical.md):

$$
P=P_L^{2s+4}W,\qquad
S_\alpha=C_\alpha(\Lambda^{2s}W/\mathbb CD),\qquad
\Pi:P\longrightarrow S_\alpha^{\perp_J},
$$

and

$$
\boxed{
Q_\beta=A^s\Pi C_\beta:
V=\Lambda^{2s-1}W\longrightarrow\Lambda^{4s+4}W.
}
\tag{1}
$$

The coefficient is the single actual form $\beta\in\Lambda^qW$, with the retained quotient by $D\Lambda^3W+\alpha W$.

For $0\le a_*\le s-1$, let

$$
V_{\le a_*}=
\bigoplus_{a=0}^{a_*}\ \bigoplus_{|J|=2a+1}
\left(\bigotimes_{i\in J}\langle e_i,f_i\rangle\right)
\otimes(T_{J^c})_{s-a-1}
\subset V.
\tag{2}
$$

This contains all source vectors supported on at most $2a_*+1$ singleton pairs, with arbitrary orientations and paired coefficients. Restrict the odd coefficient initially to

$$
\mathcal Z_0=
\bigoplus_{|K|=q}\bigotimes_{i\in K}\langle e_i,f_i\rangle
\subset\Lambda^qW.
\tag{3}
$$

Every monomial in $\mathcal Z_0$ has $q$ singleton pairs and no full pair.

Let $\mathcal H_{\rm top}$ be the output sector with exactly $q-1=2s+2$ singleton pairs. Its remaining $s+1$ pairs are all full. The corresponding primitive sector is absent from $S_\alpha$, so $\Pi$ acts as the identity there. We use only the actual projection

$$
Q_\beta^{\rm top}:V_{\le a_*}\longrightarrow\mathcal H_{\rm top}.
$$

## Incidence theorem

Define

$$
\begin{aligned}
d_{s,a_*}
&=\sum_{a=0}^{a_*}
2^{2a+1}\binom{s+1}{a+1}\binom{2s+2}{a},\\
\Delta_{s,a_*}
&=\sum_{a=0}^{a_*}
2^a\binom{2s+3}{a+1}\binom{s}{a},\\
\theta_{s,a_*}
&=\frac{d_{s,a_*}\Delta_{s,a_*}}{2^{2s+2-a_*}}.
\end{aligned}
\tag{4}
$$

**Theorem.** For every positive distinct weight configuration, if $\theta_{s,a_*}\le1$, then

$$
\boxed{
Q_\beta^{\rm top}|_{V_{\le a_*}}
\text{ is injective for generic }\beta\in\mathcal Z_0.
}
\tag{5}
$$

The same restricted-source injection consequently holds on a nonempty open in the full actual odd coefficient space. This continuation varies $\beta$ with the positive-power $\alpha$ fixed.

The sufficient inequality covers $a_*=0$ for $s\ge2$, $a_*=1$ for $s\ge14$, and

$$
\boxed{a_*=\lfloor s/16\rfloor\qquad(s\ge128).}
\tag{6}
$$

## Actual detector block

Fix an output singleton set $H$ of size $2s+2$ and put $U=H^c$, so $|U|=s+1$. A source of singleton size $2a+1$ contributes to this output under an all-singleton coefficient precisely through

$$
I\subset U,\quad |I|=a+1,\qquad
B_1\subset H,\quad |B_1|=a,\qquad
J=I\sqcup B_1,\qquad K=(H\setminus B_1)\sqcup I.
\tag{7}
$$

Here $J$ is the source singleton set and $K$ is the coefficient singleton set. Their overlap is $I$, whose orientations must be opposite. Source orientations on $B_1$ become output orientations, while the coefficient supplies those on $H\setminus B_1$.

Write the corresponding source component as $h_{J,\tau}f_{J,\tau}$, with $f_{J,\tau}\in(T_{J^c})_{s-a-1}$. Put $R=U\setminus I$, of size $s-a$, and define

$$
\boxed{
\mathcal D_{U;I,B_1,\tau}(f)=
\operatorname{top}_{T_R}
\left[
\left(\sum_{r\in R}(\mu_r-\overline\mu_U)z_r\right)
f_{J,\tau}|_R
\right],
\qquad
\overline\mu_U=\frac1{s+1}\sum_{i\in U}\mu_i.
}
\tag{8}
$$

This is the actual scalar matrix entry of $Q_\beta^{\rm top}$, after a fixed nonzero output rescaling and its exterior orientation sign. Indeed, the paired product on $U$ is $z_I f|_R$, of degree $s$. The [highest-singleton projection formula](20261027-full-power-primitive-radical.md#universal-actual-coefficient-detector) sends a degree-$s$ polynomial $b$ to a nonzero common multiple of

$$
\sum_{i\in U}(\mu_i-\overline\mu_U)b_{U\setminus\{i\}}.
$$

For $b=z_If|_R$, only $i\in R$ contributes, giving (8). The common multiplier depends only on $U$, and is nonzero.

Let $\mathcal D_U$ collect all entries (8) with $a\le a_*$. Its block dimension is at most $d_{s,a_*}$: choose $I$, choose $B_1$, and choose the $2^{2a+1}$ source orientations. The combined detector $\mathcal D=\bigoplus_U\mathcal D_U$ is linear in the source.

## Universal detector injection

For every positive distinct weight configuration,

$$
\boxed{\ker(\mathcal D|_{V_{\le a_*}})=0.}
\tag{9}
$$

Fix a source set $J$, its orientation, and its polynomial $f$ of degree $j=s-a-1$. For every $I\subset J$ of size $a+1$ and $R\subset J^c$ of size $j+1$, vanishing of (8) gives

$$
(s+1)\sum_{r\in R}\mu_r f_{R\setminus\{r\}}
-\left(\sum_{i\in I}\mu_i+\sum_{r\in R}\mu_r\right)
\sum_{r\in R}f_{R\setminus\{r\}}=0.
\tag{10}
$$

If $a\ge1$, vary $I$ by exchanging one index inside $J$. Distinctness of the weights changes its sum. Subtraction forces $\sum_{r\in R}f_{R\setminus\{r\}}=0$ for every $R$, or $L_{J^c}f=0$. Boolean Lefschetz is injective in this degree because $|J^c|=3s+2-2a>2j$, so $f=0$.

If $a=0$, write $J=\{j_0\}$. On the remaining $m=3s+2$ variables, put $L_\mu=\sum_i\mu_i z_i$ and $N_\mu=\sum_i\mu_i z_i\partial_i$. Equations (10) become

$$
L N_\mu f+\mu_{j_0}Lf=sL_\mu f,
\qquad \deg f=s-1.
\tag{11}
$$

More generally, for a degree-$r$ polynomial with right coefficient $r+1$, reduction modulo $L$ and the [linear quotient injection](20261025-two-power-universal-row-radical.md#linear-quotient-lemma) give divisibility by $L$. Its condition $m\ge3r+3$ holds throughout the descent. Write $f=Lg$. The derivation identity for $N_\mu$ and Lefschetz cancellation of the outer $L$ give the same equation for $g$, with the right coefficient decreased by one. At degree zero it is $c(\mu_{j_0}L-L_\mu)=0$. The remaining weights differ from $\mu_{j_0}$, hence $c=0$.

All source sets and orientations are retained separately by the detector, proving (9). In particular, even the all-singleton coefficient family (3), as a family of actual coefficients, has zero common kernel for these highest-output tests on the entire source $V$. This universal statement alone does not give injection for one coefficient on $V$.

## Sparse coefficient matrix

Fix $\xi\in V_{\le a_*}$ and let $c(\xi)$ be the rank of

$$
\mathcal Z_0\longrightarrow\mathcal H_{\rm top},
\qquad \beta\longmapsto Q_\beta^{\rm top}(\xi).
$$

If $\mathcal D_U(\xi)\ne0$, some source-size-$2a+1$ detector is nonzero. It prescribes the output orientations only on the $a$ indices $B_1$. The other $2s+2-a$ orientations are arbitrary, so this block supplies at least $2^{2s+2-a_*}$ nonzero rows.

A fixed coefficient column has support $K$ of size $q$. A source of size $2a+1$ reaching the highest output chooses $a+1$ overlap indices inside $K$ and $a$ outside indices inside $K^c$, whose size is $s$. The overlap orientations are forced opposite, while the outside orientations have $2^a$ choices. Hence the column meets at most $\binom{q}{a+1}\binom{s}{a}2^a$ rows from that source size, and at most $\Delta_{s,a_*}$ rows in total.

For a fixed row and column, $I=K\setminus H$ and $B_1=H\setminus K$ are determined, as is the source orientation. Thus distinct source sectors cannot cancel a nonzero detector in that same matrix entry. A column basis covers every nonzero row, giving

$$
\boxed{
c(\xi)\ge
\frac{2^{2s+2-a_*}}{\Delta_{s,a_*}}
\#\{U:\mathcal D_U(\xi)\ne0\}.
}
\tag{12}
$$

This estimates the actual coefficient matrix with its cross-type entries.

Since $\mathcal D$ is an injection, the projective locus $c(\xi)\le r$ has dimension at most

$$
\boxed{
d_{s,a_*}
\left\lfloor\frac{r\Delta_{s,a_*}}{2^{2s+2-a_*}}\right\rfloor-1
\le\theta_{s,a_*}r-1.
}
\tag{13}
$$

Its detector image lies in a finite union of coordinate block spaces with at most the indicated number of nonzero blocks. At a fixed source of evaluation rank $r$, vanishing imposes $r$ independent linear coefficient conditions. If $\theta_{s,a_*}\le1$, every bad-coefficient incidence has dimension strictly below the coefficient space. A finite rank stratification and projection over the projective source prove (5).

## Fixed cutoff

For the one-singleton source,

$$
\theta_{s,0}=\frac{2(s+1)(2s+3)}{2^{2s+2}}<1
\qquad(s\ge2).
\tag{14}
$$

The inequality holds at the starting integer $s=2$ and persists because its numerator grows by less than the denominator's factor four. Thus one actual coefficient detects this entire source for every odd $q\ge7$.

For the combined one- and three-singleton source,

$$
\begin{aligned}
d_{s,1}&=2(s+1)\bigl(1+4s(s+1)\bigr),\\
\Delta_{s,1}&=(2s+3)\bigl(1+2s(s+1)\bigr),
\end{aligned}
$$

so

$$
\theta_{s,1}
<\frac{16(s+2)(s+1)^5}{4^s}<1
\qquad(s\ge14).
\tag{15}
$$

At the initial integer, $16\cdot16\cdot15^5<2^{28}=4^{14}$. The numerator's successive ratio is $((s+3)/(s+2))((s+2)/(s+1))^5<4$ throughout this range. This proves the assertion for every odd $q\ge31$.

For every fixed $a_*$,

$$
\boxed{
\theta_{s,a_*}
=O_{a_*}\!\left(\frac{s^{4a_*+2}}{4^s}\right)\longrightarrow0.
}
\tag{16}
$$

## Proportional cutoff

Set $a_*=\lfloor s/16\rfloor$ and assume $s\ge16$. Each summand in either sum (4) increases through this cutoff. Bounding a sum by $(a_*+1)$ times its final term gives

$$
\theta_{s,a_*}\le
(a_*+1)^2\,2^{4a_*-2s-1}
\binom{s+1}{a_*+1}
\binom{2s+2}{a_*}
\binom{2s+3}{a_*+1}
\binom{s}{a_*}.
\tag{17}
$$

Write $a=a_*$ and $k=a+1$. Since $16a\le s\le16a+15$, the elementary bound $\binom nk\le(en/k)^k$ yields

$$
\begin{aligned}
\binom{s+1}{a+1}&\le(16e)^{a+1},&
\binom{2s+3}{a+1}&\le e^{1/32}(32e)^{a+1},\\
\binom{s}{a}&\le e^{15/16}(16e)^a,&
\binom{2s+2}{a}&\le e(32e)^a.
\end{aligned}
\tag{18}
$$

For example, $(2s+3)/(a+1)\le32+1/(a+1)$ and $(1+x)^k\le e^{kx}$ give the first small exponential correction. Substitution into (17), followed by $a\le s/16$, gives

$$
\begin{aligned}
\log\theta_{s,a}
&\le
2\log(a+1)+(22a-2s+8)\log2+4a+\frac{127}{32}\\
&\le
2\log s+8\log2+\frac{127}{32}
+s\left(\frac14-\frac58\log2\right)\\
&\le
2\log s+8\log2+\frac{127}{32}-\frac s6.
\end{aligned}
\tag{19}
$$

The last inequality uses $\log2\ge2/3$, obtained by applying the midpoint bound to the convex function $1/x$ on $[1,2]$. The corresponding trapezoid bound gives $\log2\le3/4$.

At $s=128$, the final expression in (19) is at most

$$
22\log2+\frac{127}{32}-\frac{64}{3}
\le-\frac{83}{96}<0.
$$

It decreases for all $s\ge128$, because $2\log s-s/6$ has negative derivative there. Consequently

$$
\boxed{
\theta_{s,\lfloor s/16\rfloor}<1\qquad(s\ge128).
}
\tag{20}
$$

These are estimates of the symbolic incidence bound, not finite exterior instances or numerical rank certificates. Thus for every odd $q=2s+3\ge259$, one actual coefficient detects the entire source with at most $2\lfloor s/16\rfloor+1$ singleton pairs.

The associated entropy exponent is also transparent. For a fixed fraction $0<\varepsilon<1/2$ and $a_*=\lfloor\varepsilon s\rfloor$,

$$
\limsup_{s\to\infty}\frac1s\log\theta_{s,a_*}
\le
4\varepsilon\log2+2H(\varepsilon)
+4H(\varepsilon/2)-2\log2,
$$

where $H(x)=-x\log x-(1-x)\log(1-x)$. At $\varepsilon=1/16$, the bound $H(x)\le x\log(e/x)$ makes this at most $1/4-(5/8)\log2<-1/6$, in agreement with the explicit estimate.

## Full forced-kernel consequence

Let $\mathcal F_{\alpha,\beta}$ be the full solution space, with $u_0\in\Lambda^{2s}W/\mathbb CD$ and $\xi\in V$, of

$$
u(\tau,v)=\tau u_0+v\xi,\qquad
a=\alpha u_0+\beta\xi,\quad b=M(\beta u_0),
$$

$$
\beta b=0,\qquad
\beta M(va)+(v\alpha)b=0,\qquad
(v\alpha)M(va)=0
\quad\text{for every }v.
\tag{21}
$$

Let $\mathcal C_{\alpha,\beta}$ be its subspace with $\xi=0$, exactly the reduced constant-kernel space in the $u_0$ coordinate. At the fixed positive-power coefficient, the [exact normal reduction](20261027-full-power-primitive-radical.md#exact-forced-normal-equation) makes $Q_\beta(\xi)=0$ necessary for (21).

For every coefficient satisfying (5), projection gives

$$
\boxed{
\mathcal F_{\alpha,\beta}/\mathcal C_{\alpha,\beta}
\hookrightarrow V/V_{\le a_*},
\qquad [(u_0,\xi)]\longmapsto[\xi].
}
\tag{22}
$$

Its kernel before quotient consists of solutions with $\xi\in V_{\le a_*}$. The necessary normal equation and (5) force $\xi=0$, leaving exactly $\mathcal C_{\alpha,\beta}$. The full middle and quadratic equations remain part of the solution space in (22); they have not been replaced by sufficient normal conditions.

## Scope

The result excludes a nonzero normal kernel vector contained entirely in the indicated source slice. It does not eliminate that slice's component inside an arbitrary kernel vector, whose higher-singleton components may cancel it. Equation (22) records the precise full-system consequence.

The coefficient open varies $\beta$ with the positive-power $\alpha$ fixed. No intersection with a balanced or constant-kernel-free open inside this constrained power family is asserted. Nor is a kernel-inclusion statement promoted to arbitrary diagonal $\alpha$ by unrestricted openness. The highest output has insufficient total dimension to inject the full source for large $s$, as quantified in the [normal target note](20261027-forced-normal-target-dimension.md#consequence-for-the-detector). The remaining general forced normal map must retain lower output singleton sectors or use the additional equations in (21).
