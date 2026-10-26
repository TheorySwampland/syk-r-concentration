# Rotation slice for the actual normal map

Date: 2026-10-27. Author: Lacia research team.

Status: a single real primitive odd coefficient can satisfy compact positivity and the sparse normal-map injection on the same coefficient family. The injection includes all source vectors with at most $2\lfloor s/16\rfloor+1$ singleton pairs for every $s\ge256$. The zero-image detector is independent of the actual diagonal even coefficient: its positive power can be auxiliary. Combined with the same-family primitive-paired constant witness, the full forced solution space injects into the quotient by this source slice, without a constant-kernel quotient. A general higher-singleton forced source is not eliminated.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The argument refines the [singleton-cutoff incidence theorem](20261027-singleton-cutoff-normal-incidence.md) on the coefficient family from the [compact orbit positivity theorem](compact-orbit-forced-image-positivity-20261027.md#larger-rotation-family).

## Same coefficient family

Retain

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,
$$

$$
L=\sum_i z_i,\qquad D=L^s,\qquad
A=\sum_i\lambda_i z_i,\qquad \alpha=A^{s+1},
$$

where the $\lambda_i$ are positive and pairwise distinct. Let

$$
\mathsf J=\sum_i(f_i\partial_{e_i}-e_i\partial_{f_i}),
\qquad
x_i=\frac{e_i-if_i}{\sqrt2},\qquad
y_i=\frac{-i(e_i+if_i)}{\sqrt2}.
\tag{1}
$$

Then $x_iy_i=z_i$, $\mathsf Jx_i=ix_i$, and $\mathsf Jy_i=-iy_i$. Thus this is again a symplectic basis with the same diagonal $L$ and $A$.

Write the total rotation weight of a monomial in the $x_i,y_i$ as its number of $x$ factors minus its number of $y$ factors. Consider the complex coefficient space

$$
\boxed{
\mathcal Z_{\pm1}=
\bigoplus_{|K|=q}
\left(\bigotimes_{i\in K}\langle x_i,y_i\rangle\right)_{\text{weight }\pm1}.
}
\tag{2}
$$

Each coefficient monomial has $q$ singleton pairs and no full pair. Consequently every coefficient in (2) is primitive, and $\mathsf J^2\beta=-\beta$. The quotient by $D\Lambda^3W+\alpha W$ identifies no nonzero vector in (2): those two discarded spaces have at most three singleton pairs, whereas $q\ge5$.

Let ordinary conjugation fix $e_i,f_i$, and let $\mathcal Z_{\pm1}(\mathbb R)$ be its fixed locus in (2). Ordinary conjugation interchanges the two rotation weights, since

$$
\overline{x_i}=iy_i,\qquad \overline{y_i}=ix_i.
$$

This is a real form of $\mathcal Z_{\pm1}$, so its real points are Zariski dense in that complex space. For the compact conjugation $\sigma(e_i)=f_i$, $\sigma(f_i)=-e_i$, the positivity note proves

$$
\boxed{
\beta\in\mathcal Z_{\pm1}(\mathbb R)
\quad\Longrightarrow\quad
\sigma\beta=\mathsf J\beta.
}
\tag{3}
$$

Thus every real coefficient in this family satisfies the compact positivity hypothesis, with no rank-open intersection outside the family.

## Restricted incidence theorem

Use the actual primitive multiplication maps

$$
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod{L^s},\qquad
\beta\xi\equiv L^{s-1}C_\beta(\xi)\pmod{L^s}.
$$

Let $P=P_L^{2s+4}W$, $S_\alpha=\operatorname{im}C_\alpha$, and let $\Pi:P\to S_\alpha^{\perp_J}$ be the actual-image projection from the [full power-radical note](20261027-full-power-primitive-radical.md). Retain

$$
Q_\beta=A^s\Pi C_\beta,\qquad
V=\Lambda^{2s-1}W,
$$

and the source slice

$$
V_{\le a_*}=
\bigoplus_{a=0}^{a_*}\ \bigoplus_{|J|=2a+1}
\left(\bigotimes_{i\in J}\langle x_i,y_i\rangle\right)
\otimes(T_{J^c})_{s-a-1},\qquad 0\le a_*\le s-1.
\tag{4}
$$

This is the same singleton slice as in the real Darboux basis; it includes all orientations. Let $Q_\beta^{\rm top}$ project to the output sector with $2s+2$ singleton pairs and all its remaining $s+1$ pairs full.

Define

$$
\begin{aligned}
d_{s,a_*}&=\sum_{a=0}^{a_*}
2^{2a+1}\binom{s+1}{a+1}\binom{2s+2}{a},\\
\Delta_{s,a_*}&=\sum_{a=0}^{a_*}
2^a\binom{2s+3}{a+1}\binom{s}{a},\\
B_{s,a_*}&=\binom{2s+3-a_*}{s+2},\qquad
\vartheta_{s,a_*}=\frac{d_{s,a_*}\Delta_{s,a_*}}{B_{s,a_*}}.
\end{aligned}
\tag{5}
$$

**Theorem.** For every fixed positive distinct weight configuration, if $\vartheta_{s,a_*}\le1$, then

$$
\boxed{
Q_\beta^{\rm top}|_{V_{\le a_*}}
\text{ is injective for generic }\beta\in\mathcal Z_{\pm1}.
}
\tag{6}
$$

The nonempty rank open contains a relatively Zariski-open dense set of real coefficients $\beta\in\mathcal Z_{\pm1}(\mathbb R)$. Each such coefficient simultaneously satisfies (3). In particular, the theorem applies for

$$
\boxed{
\begin{array}{c|c}
a_*&\text{sufficient range}\\ \hline
0&s\ge3\quad(q\ge9)\\
1&s\ge18\quad(q\ge39)\\
\lfloor s/16\rfloor&s\ge256\quad(q\ge515).
\end{array}
}
\tag{7}
$$

## Orientation count

The detector from the unrestricted all-singleton incidence proof is unchanged in the symplectic basis (1). For completeness, fix a highest-output singleton set $H$ with $|H|=2s+2$, and put $U=H^c$. A source singleton set of size $2a+1$ contributes through

$$
I\subset U,\quad |I|=a+1,\qquad
B_1\subset H,\quad |B_1|=a,\qquad
J=I\sqcup B_1,\quad K=(H\setminus B_1)\sqcup I.
\tag{8}
$$

The source and coefficient orientations on $I$ must be opposite. The source fixes the output orientations on $B_1$. For a source component $h_{J,\tau}f_{J,\tau}$, put $R=U\setminus I$ and $\mu_i=\lambda_i^{-1}$. Its actual scalar detector is

$$
\mathcal D_{U;I,B_1,\tau}(f)=
\operatorname{top}_{T_R}
\left[
\left(\sum_{r\in R}(\mu_r-\overline\mu_U)z_r\right)
f_{J,\tau}|_R
\right],\qquad
\overline\mu_U=\frac1{s+1}\sum_{i\in U}\mu_i.
\tag{9}
$$

Apart from a fixed nonzero output rescaling and its exterior sign, (9) is a matrix entry of $Q_\beta^{\rm top}$. The [universal detector proof](20261027-singleton-cutoff-normal-incidence.md#universal-detector-injection) gives

$$
\ker\left(\mathcal D=
\bigoplus_U\mathcal D_U:V_{\le a_*}\longrightarrow
\bigoplus_U\mathbb C^{d_{s,a_*}}\right)=0.
\tag{10}
$$

This uses only the positive distinct diagonal weights, so it also applies after the basis change (1).

Suppose one entry (9) of source size $2a+1$ is nonzero. Let $t_I$ be the source rotation weight on $I$; then $|t_I|\le a+1$ and $t_I\equiv a+1\pmod2$. There are $N=2s+2-a$ free output orientations on $H\setminus B_1$. Their rotation weight must be $t_I+1$ or $t_I-1$, precisely because the coefficient's total weight is $\pm1$. The number of allowed output rows is therefore

$$
\begin{aligned}
\binom{N}{(N+t_I+1)/2}
+\binom{N}{(N+t_I-1)/2}
&=\binom{N+1}{(N+t_I+1)/2}\\
&\ge\binom{2s+3-a}{s+2}
\ge B_{s,a_*}.
\end{aligned}
\tag{11}
$$

The first inequality uses the extremal values $t_I=\pm(a+1)$ and binomial unimodality. The second follows from $a\le a_*$.

A fixed coefficient column still meets at most $\Delta_{s,a_*}$ output rows: restricting its allowed orientation cannot increase the support bound from the unrestricted proof. For a fixed row and column, $I=K\setminus H$, $B_1=H\setminus K$, and the source orientation are determined. Consequently distinct source components cannot cancel the entry (9) within that matrix entry. All cross-type cancellations in the complete map remain present.

For fixed $\xi\in V_{\le a_*}$, let $c(\xi)$ be the rank of the actual coefficient evaluation map $\mathcal Z_{\pm1}\to\mathcal H_{\rm top}$, $\beta\mapsto Q_\beta^{\rm top}\xi$. A column basis covers every nonzero row, giving

$$
c(\xi)\ge
\frac{B_{s,a_*}}{\Delta_{s,a_*}}
\#\{U:\mathcal D_U(\xi)\ne0\}.
\tag{12}
$$

By (10), the projective rank-at-most-$r$ stratum embeds into a finite union of detector block spaces, so

$$
\dim\{[\xi]:c(\xi)\le r\}
\le d_{s,a_*}
\left\lfloor\frac{r\Delta_{s,a_*}}{B_{s,a_*}}\right\rfloor-1
\le\vartheta_{s,a_*}r-1.
\tag{13}
$$

At a fixed source of rank $r$, vanishing imposes $r$ independent linear conditions on this very coefficient space. The incidence projection therefore proves (6) when $\vartheta_{s,a_*}\le1$.

The two weight spaces were independent only in the complexification of the real family. This is legitimate: any nonzero maximal minor defining (6) remains a nonzero polynomial on the real form. Thus some real coefficient satisfies it, even though the two weight components of an individual real coefficient are conjugately linked. No independent real prescription of those components is made.

## Uniform cutoff

For $a_*=0$,

$$
\vartheta_{s,0}=
\frac{2(s+1)(2s+3)}{\binom{2s+3}{s+2}},
\qquad
\frac{\vartheta_{s+1,0}}{\vartheta_{s,0}}
=\frac{(s+2)(s+3)}{2(s+1)(2s+3)}<1.
$$

Since $\vartheta_{3,0}=4/7$, the first range in (7) follows.

For the other ranges, compare with the old parameter

$$
\theta_{s,a}=\frac{d_{s,a}\Delta_{s,a}}{2^{2s+2-a}}.
$$

Put $t=s+1-a$. Since $B_{s,a}=\binom{2t+a+1}{t}\ge\binom{2t}{t}\ge 4^t/(2t+1)$,

$$
\boxed{
\vartheta_{s,a}\le(2s+3)2^a\theta_{s,a}.
}
\tag{14}
$$

For $a=1$, the previous bound $\theta_{s,1}<16(s+2)(s+1)^5/4^s$ yields

$$
\vartheta_{s,1}<\frac{64(s+2)^2(s+1)^5}{4^s}<1
\qquad(s\ge18).
\tag{15}
$$

At the initial integer, $64\cdot20^2\cdot19^5<4^{18}$. The numerator's successive ratio is at most $(20/19)^7<4$ throughout this range, proving the inequality for all $s\ge18$.

For $a=\lfloor s/16\rfloor$, the previous symbolic estimate was

$$
\log\theta_{s,a}
\le2\log s+8\log2+\frac{127}{32}-\frac s6
\qquad(s\ge16).
$$

Use (14), $\log(2s+3)\le\log s+2\log2$, and $\log2\le3/4$. Then

$$
\log\vartheta_{s,a}
\le3\log s+10\log2+\frac{127}{32}-\frac{23s}{192}.
\tag{16}
$$

At $s=256$, the right side is at most

$$
34\log2+\frac{127}{32}-\frac{92}{3}
\le-\frac{115}{96}<0.
$$

It decreases for every $s\ge256$, because the derivative of $3\log s-23s/192$ is negative there. This proves the proportional range in (7). For any fixed $a$, the same estimates give $\vartheta_{s,a}\to0$ as $s\to\infty$.

These are scalar estimates of a uniform symbolic incidence bound, not finite exterior instances or rank certificates.

## Actual zero-image injection

Write

$$
\mathcal B=\Lambda^{2s}W/\mathbb CD,
\qquad \mathcal K_\alpha=\ker(C_\alpha:\mathcal B\to P).
$$

For every coefficient satisfying (6), the actual map

$$
\boxed{
(\mathcal B/\mathcal K_\alpha)\oplus V_{\le a_*}
\longrightarrow P,
\qquad ([u],\xi)\longmapsto C_\alpha(u)+C_\beta(\xi)
\quad\text{is injective}.
}
\tag{17}
$$

Indeed, a zero image gives $\Pi C_\beta\xi=0$, hence $Q_\beta^{\rm top}\xi=0$. Equation (6) forces $\xi=0$, and then $u\in\mathcal K_\alpha$. In particular,

$$
\ker\left[(u,\xi)\mapsto C_\alpha(u)+C_\beta\xi:
\mathcal B\oplus V_{\le a_*}\to P\right]
=\mathcal K_\alpha\oplus0.
\tag{18}
$$

This conclusion holds on the same real family as compact positivity. It does not quotient the actual odd coefficient or source by an unrelated generic open.

## Full forced solution

Let $\mathcal F_{\alpha,\beta}$ be the full solution space, with $(u_0,\xi)\in\mathcal B\oplus V$, of

$$
u(\tau,v)=\tau u_0+v\xi,\qquad
a=\alpha u_0+\beta\xi,\qquad b=M(\beta u_0),
$$

$$
\beta b=0,\qquad
\beta M(va)+(v\alpha)b=0,\qquad
(v\alpha)M(va)=0\quad\text{for every }v.
\tag{19}
$$

For the fixed power $\alpha$, the [exact forced normal reduction](20261027-full-power-primitive-radical.md#exact-forced-normal-equation) makes the actual primitive image

$$
p=C_\alpha(u_0)+C_\beta\xi
$$

lie in the full power radical and satisfy $\beta\rho(\mathfrak{sp}(W))p=0$. For every real coefficient in (2), equations (3) and primitivity allow the compact positivity theorem to conclude

$$
\boxed{
\mathcal F_{\alpha,\beta}\subset
\ker\bigl[(u_0,\xi)\mapsto C_\alpha(u_0)+C_\beta\xi\bigr].
}
\tag{20}
$$

The sign convention in the positivity theorem is immaterial, since its odd source can be replaced by its negative. The actual relation between $p$, $\beta$, and $\xi$ is retained.

Choose a real coefficient in the nonempty open (6), and let $\mathcal C_{\alpha,\beta}\subset\mathcal F_{\alpha,\beta}$ be its constant part $\xi=0$. Combining (18) and (20) gives the exact same-family restriction

$$
\boxed{
\mathcal F_{\alpha,\beta}\cap
(\mathcal B\oplus V_{\le a_*})
=\mathcal C_{\alpha,\beta}
\subset\mathcal K_\alpha\oplus0,
\qquad
\mathcal F_{\alpha,\beta}/\mathcal C_{\alpha,\beta}
\hookrightarrow V/V_{\le a_*}.
}
\tag{21}
$$

Equation (19), including its middle and quadratic conditions, is retained in both spaces in (21). The proof does not assert that every vector in $\mathcal K_\alpha\oplus0$ satisfies those remaining equations.

## Auxiliary power and actual primitive coefficient

The positive-power specialization of the actual even coefficient is unnecessary once the primitive image is zero. To make this distinction explicit, retain the fixed positive distinct diagonal form $A$ only as an auxiliary form, and let $\Gamma\in(T_{[n]})_{s+1}\subset\Lambda^{2s+2}W$ be an arbitrary actual diagonal coefficient.

Let $\operatorname{pr}_{\rm top}^{P}$ project a primitive form to its $2s+2$-singleton sector. Define

$$
\mathscr R_\beta^A=
A^s\operatorname{pr}_{\rm top}^{P}C_\beta:
V\longrightarrow\mathcal H_{\rm top}.
\tag{22}
$$

This is exactly $Q_\beta^{\rm top}$ from (6): for the auxiliary power $A^{s+1}$, the image $S_{A^{s+1}}$ has no such singleton sector, so its projection $\Pi$ is the identity there. Thus every incidence statement above concerns the map (22), which does not involve $\Gamma$.

Multiplication by a paired coefficient preserves the singleton sector. Every source in $\Lambda^{2s}W$ has at most $2s$ singleton pairs, and Lefschetz projection also preserves those sectors. Therefore

$$
\operatorname{pr}_{\rm top}^{P}C_\Gamma(u)=0
\qquad\text{for every }u\in\mathcal B
\quad\text{and every diagonal }\Gamma.
\tag{23}
$$

If $C_\Gamma(u)+C_\beta\xi=0$, equations (22)--(23) give $\mathscr R_\beta^A\xi=0$. For a coefficient in (6), this proves the actual zero-image statement

$$
\boxed{
\ker\left[(u,\xi)\mapsto C_\Gamma(u)+C_\beta\xi:
\mathcal B\oplus V_{\le a_*}\longrightarrow P\right]
=\ker C_\Gamma\oplus0.
}
\tag{24}
$$

This holds simultaneously for every actual diagonal $\Gamma$, with the auxiliary $A$ and the good coefficient $\beta$ fixed. It is therefore not a continuation of a rank statement from a power family of actual even coefficients.

Now require the actual $\Gamma$ to be real and primitive. The [full forced primitive identities](20261025-fixed-column-linear-primitive-symbol.md) give

$$
\Gamma\rho(\mathfrak{sp}(W))p=0,
\qquad \beta\rho(\mathfrak{sp}(W))p=0,
\qquad p=C_\Gamma(u_0)+C_\beta\xi.
$$

The even-irreducible version of [compact positivity](compact-orbit-forced-image-positivity-20261027.md#actual-image-theorem) applies: $\Gamma$ lies in the primitive coefficient summand and satisfies $\sigma\Gamma=\Gamma$, while $\beta$ is primitive and obeys (3). Hence

$$
\boxed{
\mathcal F_{\Gamma,\beta}\subset
\ker\bigl[(u_0,\xi)\mapsto C_\Gamma(u_0)+C_\beta\xi\bigr].
}
\tag{25}
$$

Here $\mathcal F_{\Gamma,\beta}$ retains all three equations (19), with actual coefficient $\Gamma$ in place of $\alpha$. With $\mathcal C_{\Gamma,\beta}$ its actual constant part, equations (24)--(25) give

$$
\boxed{
\mathcal F_{\Gamma,\beta}\cap
(\mathcal B\oplus V_{\le a_*})
=\mathcal C_{\Gamma,\beta}
\subset\ker C_\Gamma\oplus0,
\qquad
\mathcal F_{\Gamma,\beta}/\mathcal C_{\Gamma,\beta}
\hookrightarrow V/V_{\le a_*}.
}
\tag{26}
$$

The remaining zero-image full forced kernel is the actual space in the [cohomological row sequence](20261027-zero-primitive-forced-row-sequence.md). Its constant part and higher-singleton source require their own control; neither is discarded in (26).

## Constant-free same-family corollary

The [primitive-paired constant witness](20261027-primitive-paired-constant-witness.md#constant-kernel-in-the-same-family), equation (11), supplies nonempty coefficient opens with $\mathcal C_{\Gamma,\beta}=0$ inside the exact spaces

$$
\Gamma\in\mathcal P_{s+1}(T_{[n]}),\qquad
\beta\in\mathcal Z_{\pm1}.
$$

Its odd-coefficient open and the open (6) are nonempty opens in the same irreducible complex linear space $\mathcal Z_{\pm1}$. Their intersection has real points. The even-coefficient open also has real points, and compact positivity holds at every real pair in these spaces.

Consequently, for each sufficient range in (7), there are nonempty real coefficient opens in this same primitive-paired and compact all-singleton family such that

$$
\boxed{
\mathcal F_{\Gamma,\beta}\longrightarrow V/V_{\le a_*},
\qquad (u_0,\xi)\longmapsto[\xi]
\quad\text{is injective}.
}
\tag{27}
$$

In particular, every full forced solution whose $\xi$ lies entirely in $V_{\le a_*}$ is zero. Equation (27) retains the full actual zero-image row, and the simultaneous witness uses no intersection with an unrestricted coefficient open outside the displayed family.

## Scope

The compact positivity condition, normal injection, and zero-image injection (17) are established on one and the same real coefficient family. Equations (24)--(27) extend the zero-image and full forced restriction to actual real primitive paired even coefficients, using the positive power only as an auxiliary detector. Equation (27) also removes the constant part on that primitive-paired family. The earlier actual-power statement (21) retains its constant part; no balanced or constant-kernel-free witness on the constrained power family is claimed.

For a general forced source on the family of (27), the primitive image vanishes and the remaining source is determined by its class modulo $V_{\le a_*}$. Higher-singleton components can still cancel lower ones in the zero-image equation. Eliminating those general sources requires the actual cohomology row or another same-family argument. No full forced-kernel vanishing, arbitrary-even-coefficient continuation, or new RC range is asserted.
