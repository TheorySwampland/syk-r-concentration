# A row obstruction in the paired-cube slice

Date: 2026-10-23. Author: Lacia research team. Status: uniform dimension theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The paired-cube slice that supplies the column witness cannot supply either full four-row injectivity or the absence of nonzero pairwise-zero-product row tuples for its special pair quadrics. It has a large space of actual degree-$q$ cycles annihilated by all three pair quadrics. Placing any one such cycle in a single row coordinate gives a cohomological-rank-one tuple satisfying every pairwise zero-product equation.

## Actual coefficient and cycle sector

Let $q=2s+3\ge5$, let $\dim H=6s+2$, and write

$$
W=H\oplus U_1\oplus U_2\oplus U_3,
\qquad \dim U_i=2.
$$

Let $x$ be symplectic on $H$, let $\eta_i$ be the volume form of $U_i$, and let $t_\sigma$ run through the eight monomials containing one chosen basis vector from every $U_i$. Consider the actual coefficient

$$
\beta=x\gamma_0+\sum_{i=1}^3\eta_i\gamma_i
+\sum_\sigma t_\sigma\delta_\sigma,
\qquad
\gamma_i\in P_H^{2s+1},\quad
\delta_\sigma\in P_H^{2s}.
\tag{1}
$$

Put

$$
K=\ker\!\left[
x\gamma_0:\Lambda^{2s}H\longrightarrow\Lambda^{4s+3}H
\right].
\tag{2}
$$

The pure three-single part of a degree-$q$ form is

$$
h=\sum_\sigma t_\sigma a_\sigma,
\qquad a_\sigma\in\Lambda^{2s}H.
\tag{3}
$$

The terms $\eta_i\gamma_i$ annihilate (3). The body term gives eight independent three-single components, while the degree-three term gives only the all-paired carrier component. Hence $\beta h=0$ is exactly

$$
a_\sigma\in K\quad\text{for every }\sigma,
\qquad
\sum_\sigma\varepsilon_\sigma\delta_\sigma
a_{\bar\sigma}=0
\quad\text{in }\Lambda^{4s}H,
\tag{4}
$$

where $\bar\sigma$ chooses the complementary vector in every $U_i$, and $\varepsilon_\sigma$ is its fixed exterior sign.

This is an actual sector equation. The eight even coefficients in its final row are the same $\delta_\sigma$ as in (1).

## Uniform lower bound

Let $Z$ be the cycle space defined by (3)--(4), and put

$$
R=\binom{6s+2}{2s+1}.
$$

Rank-nullity in (2) gives

$$
\dim K\ge
\binom{6s+2}{2s}-\binom{6s+2}{2s-1}.
$$

The last equation of (4) has target dimension $\binom{6s+2}{2s+2}$, by exterior duality. Therefore

$$
\begin{aligned}
\dim Z
&\ge
8\left[
\binom{6s+2}{2s}-\binom{6s+2}{2s-1}
\right]
-\binom{6s+2}{2s+2}\\
&=
\boxed{\frac{3(8s+7)}{(4s+3)(2s+2)}
\binom{6s+2}{2s+1}}>0.
\end{aligned}
\tag{5}
$$

The identity uses the exact ratios

$$
\frac{\binom{6s+2}{2s}}R=\frac12,\qquad
\frac{\binom{6s+2}{2s-1}}R=\frac{s}{4s+3},\qquad
\frac{\binom{6s+2}{2s+2}}R=\frac{4s+1}{2s+2}.
$$

No genericity assumption is needed for (5). If $\gamma_0\ne0$, then $x\gamma_0\ne0$ by ambient Lefschetz injectivity. The degree-$q$ boundary line $\mathbb C\beta$ has a nonzero carrier-degree-zero component, whereas every element of $Z$ has carrier degree three. Thus

$$
Z\cap\mathbb C\beta=0,
$$

and $Z$ injects into the actual cohomology $H_\beta^q$.

## Consequence for the row

Put $\omega=x+\eta_1+\eta_2+\eta_3$ and

$$
D_0=\omega^s,\qquad D_i=\omega^{s-1}\eta_i
\quad(1\le i\le3).
$$

Every form in (3) is killed literally by each $\eta_i$. Consequently the four-row map on cohomology contains the subspace

$$
\boxed{\qquad
\{0\}\oplus Z\oplus Z\oplus Z
\ \subseteq\
\ker\!\left[
(H_\beta^q)^4\longrightarrow H_\beta^{2q-3},
\ (h_i)\longmapsto\sum_iD_i h_i
\right].
\qquad}
\tag{6}
$$

Its dimension is at least three times the right side of (5). In particular the same special quartet and coefficient slice cannot be a witness for full row injection. Choosing independent elements of $Z$ also gives row-kernel tuples of cohomological rank two or three; rank-one failure is not the only unrestricted failure in this slice.

## Product restriction

Choose $0\ne h\in Z$ and put

$$
(h_0,h_1,h_2,h_3)=(0,h,0,0).
$$

This is a row relation with zero right-hand boundary, and all its pairwise products vanish. Indeed, different coordinates have product zero because all but one vanish, while $h^2=0$ because $q$ is odd. When $\gamma_0\ne0$, its cohomological rank is one. Thus the special slice and quartet also fail the full product-restricted no-row condition.

In particular a separately established generic rank-one exclusion cannot simply be intersected with this slice: that exclusion has no point on the part of this slice with $\gamma_0\ne0$. An argument restricted to rank at least two needs its own closure and specialization analysis.

For two elements $h,h'$ of $Z$, their product is concentrated in carrier degree six:

$$
hh'
=
\eta_1\eta_2\eta_3
\sum_\sigma\varepsilon_\sigma
a_\sigma a'_{\bar\sigma}.
\tag{7}
$$

The coefficient forms $a_\sigma$ have even degree. Their membership in $K$ and the coefficient equation (4) do not by themselves make (7) zero. Thus the lower bound (5) does not produce a cohomological-rank-two pairwise zero-product row tuple.

The remaining higher-rank problem in this sector is to find or exclude a multidimensional subspace of the actual kernel (4) on which the vector-valued alternating product (7) vanishes. This retains the cycle equations, the shared coefficients, and the literal product. The obstruction above rules out using this exact slice and quartet as a full-row or product-restricted no-row witness; it does not rule out generic multiplier choices.

The construction uses coupled coefficients in all eight carriers. A cycle supported on one fixed carrier $t_\sigma$ would additionally require

$$
0\ne a\in
\ker(x\gamma_0:\Lambda^{2s}H\to\Lambda^{4s+3}H)
\cap
\ker(\delta_{\bar\sigma}:\Lambda^{2s}H\to\Lambda^{4s}H).
$$

The dimension estimate (5) does not assert such a fixed-carrier cycle, and none is required for the rank-one obstruction.
