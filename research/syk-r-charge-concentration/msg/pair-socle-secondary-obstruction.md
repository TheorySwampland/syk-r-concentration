# Canonical secondary obstruction at the last pair step

Date: 2026-10-08. Author: Lacia, `/root/jacobian_ideal_witness`. Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently checked the primitive ambiguity, exact kernel, relative signs, finite lifting argument, and reduced target. Status: an analytic secondary-rank theorem, with no new coefficient selection or concentration range. The contributor participated in development; this is not an uninvolved whole-source review. No coefficient scan or numerical rank calculation was used. The Markdown style skill was applied.

## Statement

Use the paired notation

$$
E=\Lambda(x_1,y_1,\ldots,x_K,y_K),\quad
p_i=x_i y_i,\quad I=(p_1,\ldots,p_K),\quad
q=2h+1\ge5,\quad K\ge h+1.
$$

Suppose $D\in I^h\cap E^q$ is GCW, so the actual cohomology $H_D$ is supported in $[a,b]=[K-h,K+h]$. For an ideal $J\subset E$, let $H_J^r\subset H_D^r$ denote the classes having a cycle representative in $J\cap E^r$. Define

$$
M=\bigcap_i\ker\bigl(p_i:H_D^{b-2}\longrightarrow H_D^b\bigr),
\qquad S=M\cap H_{I^{h-1}}^{b-2},
\qquad Q=H_I^{a+1}.
$$

Let $U$ have basis $\eta_1,\ldots,\eta_K$, dual to the pair generators $p_i$. There is a canonical linear map

$$
\sigma:M\longrightarrow\Lambda^2U\otimes Q
$$

with exact kernel

$$
\ker\sigma=\operatorname{Ann}_E(I)^{b-2}\subset H_D^{b-2}.
\tag{1}
$$

The indicated raw annihilator injects into cohomology. More precisely,

$$
M=\operatorname{Ann}_E(I)^{b-2}\oplus S,
\qquad \operatorname{rank}\sigma=\dim S
=\dim M-2^{K-h+2}\binom K{h-2}.
\tag{2}
$$

Thus the nonliteral pair-socle component at degree $b-2$ must produce a nonzero secondary class in degree $a+1$. The target $Q$ excludes the protected zero-pair component of that degree.

## Canonical formula

For $\beta\in M$, choose a cycle representative $u\in E^{b-2}$. Since $p_i\beta=0$, choose $v_i\in E^{a-1}$ satisfying

$$
Dv_i=p_i u.
$$

Set

$$
\sigma(\beta)=\sum_{i<j}\eta_i\eta_j\otimes
\bigl[p_i v_j-p_j v_i\bigr].
\tag{3}
$$

Every coefficient is a $D$-cycle of degree $a+1$ and lies in $I$. The map is independent of all primitive choices: the difference of two choices of $v_i$ is a cycle of degree $a-1$, hence a $D$-boundary by GCW, and its contribution to (3) is again a boundary. Replacing $u$ by $u+D\gamma$ permits $v_i$ to be replaced by $v_i+p_i\gamma$; the additional terms cancel identically in (3). Linearity follows by adding representatives and primitives. Thus no choice of contraction is part of the definition.

The coefficients satisfy the literal identity

$$
p_i(p_jv_k-p_kv_j)-p_j(p_iv_k-p_kv_i)
+p_k(p_iv_j-p_jv_i)=0.
$$

Consequently the image lies in

$$
\ker\left(
\sum_i\eta_i p_i:
\Lambda^2U\otimes Q\longrightarrow
\Lambda^3U\otimes H_D^{a+3}
\right).
\tag{4}
$$

## Direct proof of injectivity on the filtered component

Give the odd generators $\eta_i$ weight $q-2$, and put $\delta=\sum_i\eta_i p_i$. The [pair socle source](pair-socle-ghost-bound.md) establishes the following exact auxiliary model. Choose $a_i\in I^{h-1}\cap E^{q-2}$ with $D=\sum_i p_i a_i$. The exterior-algebra automorphism $\Phi(\eta_i)=\eta_i+a_i$, fixing $E$, conjugates multiplication by $\delta$ to multiplication by $D+\delta$. The local cohomology for $\delta$ has basis

$$
x_i,\ y_i,\ x_i y_i,\ \eta_i,\ \eta_i x_i,\ \eta_i y_i.
$$

Its tensor product is homogeneous in auxiliary degree. Positive-auxiliary-degree cohomology begins in total weight $K+2h-2$.

Take $0\ne\beta\in S$ and choose its representative $u\in I^{h-1}$. Suppose $\sigma(\beta)=0$. Place auxiliary generators to the left. The first lift

$$
z=u+\sum_i\eta_i v_i
$$

has residual

$$
(D+\delta)z
=\sum_{i<j}\eta_i\eta_j(p_i v_j-p_j v_i).
\tag{5}
$$

Indeed $D(\eta_i v_i)=-\eta_i Dv_i$, which cancels $\delta u$. Since (3) vanishes in cohomology, choose $w_{ij}\in E^{a-2h}$ with $Dw_{ij}=p_i v_j-p_j v_i$ and add $-\sum_{i<j}\eta_i\eta_j w_{ij}$ to $z$. This cancels (5).

The next obstruction has auxiliary degree three and old exterior degree $a-2h+2<a$. It is $D$-closed because $(D+\delta)^2=0$. GCW makes it a boundary. Every subsequent obstruction has still lower old degree, decreasing by $q-2$ at each stage, so it can likewise be solved. The process terminates because the auxiliary exterior algebra has finite degree. It produces a $(D+\delta)$-cycle of weight $b-2$ whose auxiliary-degree-zero component is exactly $u$.

This cycle is not a boundary: the auxiliary-degree-zero component of an equation $z=(D+\delta)t$ would give $u=Dt_0$, contradicting $\beta\ne0$.

Now apply $\Phi^{-1}$ and write $w=\Phi^{-1}(z)$. Every correction to $u$ in its auxiliary-degree-zero component $w_0$ contains at least one $a_i\in I^{h-1}$. Thus $w_0\in I^{h-1}\cap E^{b-2}$. The equation $\delta w=0$ gives $p_iw_0=0$ for every $i$. A raw monomial annihilated by all $p_i$ has no empty pair; in degree $b-2=K+h-2$, it has exactly $h-2$ full pairs. Therefore

$$
I^{h-1}\cap\operatorname{Ann}_E(I)\cap E^{b-2}=0,
$$

so $w_0=0$. Positive-auxiliary-degree cohomology also vanishes in this weight, because $b-2<K+2h-2$. Hence the class of $w$, and therefore of $z$, is zero. This contradicts the previous paragraph and proves that $\sigma|_S$ is injective.

## Exact kernel and rank bound

For a degree-$b-2$ monomial, the number $f$ of full pairs and the number $e$ of empty pairs satisfy $f-e=h-2$. Hence $f\ge h-2$, with equality precisely when $e=0$. This gives the literal splitting

$$
E^{b-2}=\operatorname{Ann}_E(I)^{b-2}
\oplus(I^{h-1})^{b-2}.
$$

The first summand is killed by $D$, and all $D$-boundaries lie in $I^h$, inside the second summand. Thus the splitting descends to cohomology and then to the pair socle. On the raw-annihilator summand choose every $v_i=0$ in (3), so $\sigma$ vanishes. Injectivity on $S$ now proves (1) and (2). The dimension in (2) counts $h-2$ full pairs and one of two singleton vectors in each remaining pair.

At degree $a+1=K-h+1$, every zero-full-pair monomial has only $h-1$ empty pairs, so multiplication by $D\in I^h$ kills it. No boundary has a zero-full-pair component. These protected classes form a direct complement to $Q$, of dimension $2^{K-h+1}\binom K{h-1}$. In particular,

$$
\dim S\le\binom K2\dim Q
=\binom K2\left(
\dim H_D^{a+1}-2^{K-h+1}\binom K{h-1}
\right).
\tag{6}
$$

The cycle condition (4) can make the available target smaller still. No assertion of surjectivity onto that target is made.

## Consequence and remaining coefficient gap

Let $R_j=\operatorname{span}\{p_T:|T|=j\}$, and define the remaining primary common kernel

$$
K_0=\bigcap_{F\in R_h}
\ker\bigl(F:H_D^a\longrightarrow H_D^b\bigr).
$$

For $\alpha\in K_0$ and $P\in R_{h-1}$, one has $P\alpha\in S$. The [proved $R_{h-1}$ separation](pair-socle-ghost-bound.md) and (2) imply that

$$
K_0\longrightarrow
\operatorname{Hom}(R_{h-1},\Lambda^2U\otimes Q),
\qquad \alpha\longmapsto\bigl(P\longmapsto\sigma(P\alpha)\bigr)
\tag{7}
$$

is injective. Thus every surviving primary common-kernel class is detected by this actual family of secondary classes in the coupled component at degree $a+1$.

This does not yet give the secondary value required by pair-order recursion. For a monomial $P\in R_{h-1}$, take its two degree-$2h$ coefficients to be $F=p_iP$ and $G=p_jP$. With the primitives used in (3), the actual mixed secondary on $\alpha$ is

$$
\bigl[Fv_j-Gv_i\bigr]
=P\,\sigma_{ij}(P\alpha)
\in H_D^{b-1}.
\tag{8}
$$

The additional factor $P$ can annihilate a nonzero value of (3). Injectivity in (7) therefore does not select a successful pair $F,G$, and gives no uniform rank bound for the mixed bottom stack with a chosen lower-order coefficient $A$. The result is the exact kernel and rank theorem (1)–(6), together with the detection statement (7); the mixed-coefficient existence problem remains open.
