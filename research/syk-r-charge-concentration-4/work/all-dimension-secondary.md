# Joint primary and secondary incidence at a first failure

Date: 2026-11-01. Status: the incidence rank formula and sufficient repair theorem below are proved by the displayed derivation; independent review is pending. They retain the full two-variable extension and its primitive correction. They do not give a uniform upper bound on the actual predecessor radical and do not prove RC.

The unit entry was reread in full. The [cohomological column theorem](../../syk-r-charge-concentration-3/work/cohomological-column.md), its stronger [actual action-rank floor](../../syk-r-charge-concentration-3/work/radical-action-stratum.md#an-improved-actual-coefficient-rank-floor), [mixed induction](../../syk-r-charge-concentration-3/work/mixed-induction.md), and [secondary transfer](../../syk-r-charge-concentration-3/work/hyperplane-power-secondary.md) are accepted inputs. No finite parameter enumeration or exterior rank computation is used.

## Actual coefficient and primitive

At a possible first failure fix

$$
N=2p+q+1,\qquad q\ge3\text{ odd},\qquad p\ge q+1,
\qquad \dim W=N-2=2p+q-1.
\tag{1}
$$

Let $C_0\in\Lambda^qW$ have cohomology concentrated in $[p,p+q-1]$ and generated in degrees $p,p+1$. Put

$$
U=H_{C_0}^p,\quad J=H_{C_0}^{p+1},\quad
T=H_{C_0}^{p+q-2}\cong J^*,\quad
H_{C_0}^{p+q-1}\cong U^*.
$$

Fix an actual $B_0\in\mathcal B:=\Lambda^{q-1}W$ and set

$$
R=\ker(\overline B_0:U\to U^*).
$$

The remaining coefficients vary independently in their actual exterior spaces:

$$
B_1\in\mathcal B,\qquad E\in\mathcal E:=\Lambda^{q-2}W,
\qquad C=C_0+xB_0+yB_1+xyE.
\tag{2}
$$

For $a\in R\cap\ker\overline B_1$, choose a cycle representative $\alpha$ and primitives $u,v$ with

$$
C_0u=B_0\alpha,\qquad C_0v=B_1\alpha.
$$

Use the sign convention

$$
\delta_{B_0,B_1}(a)=[B_0v-B_1u]\in T.
\tag{3}
$$

This is the negative of the convention in the cited secondary note. With $x$ ordered before $y$, the coefficient of $xy$ in $C(\alpha+xu+yv+xyw)$ is

$$
C_0w+B_0v-B_1u+E\alpha.
$$

Consequently the exact bottom condition is

$$
\boxed{
H_C^p\cong
\ker\left[\delta_{B_0,B_1}+\overline E:
R\cap\ker\overline B_1\longrightarrow T\right].}
\tag{4}
$$

The lower cohomology vanishings remove all primitive and incoming-boundary ambiguities, exactly as in the accepted secondary transfer. In particular, neither summand of (3) nor the actual $xyE$ term is dropped.

## Exact codimension at one bottom class

For $0\ne a\in R$, define the actual ranks

$$
r_0(a)=\operatorname{rank}(\mathcal B\to U^*,\ B\mapsto\overline Ba),
\qquad
r_1(a)=\operatorname{rank}(\mathcal E\to T,\ E\mapsto\overline Ea).
\tag{5}
$$

Let

$$
\mathcal B_a=\{B\in\mathcal B:\overline Ba=0\},
\qquad I_a=\mathcal E a\subseteq T.
$$

For fixed $B_0,a$, the secondary map is linear in $B_1\in\mathcal B_a$. Thus it has a well-defined quotient rank

$$
\kappa_{B_0}(a)=
\operatorname{rank}\left[
\mathcal B_a\longrightarrow T/I_a,
\quad B_1\longmapsto\delta_{B_0,B_1}(a)\bmod I_a
\right].
\tag{6}
$$

It is independent of primitive choices by (3). No nonvanishing claim for $\kappa_{B_0}(a)$ is assumed.

**Exact rank theorem.** The coefficient pairs $(B_1,E)\in\mathcal B\times\mathcal E$ for which $a$ survives (4) form a linear subspace of codimension

$$
\boxed{r_0(a)+r_1(a)+\kappa_{B_0}(a).}
\tag{7}
$$

**Proof.** The primary condition first restricts $B_1$ to $\mathcal B_a$, of codimension $r_0(a)$. On $\mathcal B_a\times\mathcal E$ the remaining equation is the actual linear map

$$
(B_1,E)\longmapsto\delta_{B_0,B_1}(a)+\overline Ea.
$$

Its image is $\delta_{B_0,\mathcal B_a}(a)+I_a$, whose dimension is $r_1(a)+\kappa_{B_0}(a)$. This proves (7). In particular, using the affine freedom in $E$ loses no equation from the primary multiplier. The primitive correction can only increase this codimension through its image modulo $I_a$. $\square$

To regard (7) as an algebraic family in $[a]$, fix a linear cycle-representative section for $U$ and a linear right inverse of $C_0$ on its incoming boundary space. Extend these linear maps to the ambient finite-dimensional vector spaces. On the primary incidence $\overline B_1a=0$, formula (3) using those maps is bilinear in $B_1,a$ and represents the canonical secondary class. Stratifying by (5)–(6) therefore gives constructible rank strata and vector-bundle kernels. The extension of the linear maps outside the primary incidence has no effect on the result.

## Cartan shear and the cubic normal form

The quotient-secondary rank has an exact redundancy, which also gives a normal form in every cubic dimension. For $v\in W^*$, contraction of $C_0\alpha=0$ gives

$$
C_0\iota_v\alpha=(\iota_vC_0)\alpha.
$$

Hence every contraction $\iota_vC_0$ acts by zero on $U$ and belongs to $\mathcal B_a$ for every $a$. If $C_0u=B_0\alpha$, use $\iota_v\alpha$ as the primitive for $(\iota_vC_0)\alpha$. Contracting the equation for $u$ gives

$$
(\iota_vC_0)u-C_0\iota_vu
=(\iota_vB_0)\alpha+B_0\iota_v\alpha.
$$

By (3) this proves

$$
\boxed{\delta_{B_0,\iota_vC_0}(a)
=-(\iota_vB_0)a\in I_a.}
\tag{7a}
$$

Also $\delta_{B_0,B_0}=0$. Therefore the map defining $\kappa_{B_0}(a)$ factors through

$$
\mathcal B_a\big/\left(\mathbb CB_0+\{\iota_vC_0:v\in W^*\}\right).
\tag{7b}
$$

This factorization retains the actual correlated coefficient directions and does not identify the other directions with independent target entries.

The same identity is realized by an exact exterior-algebra automorphism. Send each $w\in W$ to $w+yv(w)$, fixing $x,y$. A form $F\in\Lambda W$ then goes to $F+y\iota_vF$, with no higher term because $y^2=0$. Applying this shear to (2) gives

$$
C\longmapsto
C_0+xB_0+y(B_1+\iota_vC_0)+xy(E+\iota_vB_0).
\tag{7c}
$$

Thus an $E$ in the image of $v\mapsto\iota_vB_0$ can be removed exactly, while the corresponding change in $B_1$ adds its action to the secondary map as in (7a).

**Cubic corollary.** When $q=3$ and $B_0\in\Lambda^2W$ is nondegenerate, contraction gives an isomorphism $W^*\to W=\mathcal E$. For every $E$, choose $v$ with $\iota_vB_0=-E$. Then (7c) removes the entire $xyE$ term and replaces $B_1$ by $B_1+\iota_vC_0$. The primary common kernel is unchanged, and its new secondary map equals the old $\delta_{B_0,B_1}+\overline E$.

This holds in every even predecessor dimension and for every actual $C_0$. Consequently, for a fixed nondegenerate cubic $B_0$, varying unrestricted $B_1$ with $E=0$ already has the same generic bottom-kernel question as the full $(B_1,E)$ family. It does not eliminate the secondary map or prove its injection. For $q\ge5$, only the contraction image in $\Lambda^{q-2}W$ is removed by this shear, so the general $E$ term remains essential.

## Incidence criterion retaining the correction

For nonnegative integers $i,j,k$, set

$$
\Sigma_{i,j,k}(B_0)=
\{[a]\in\mathbb P(R):r_0(a)=i,\ r_1(a)=j,
\ \kappa_{B_0}(a)=k\}.
$$

The exact codimension gives the sufficient condition

$$
\boxed{
\dim\Sigma_{i,j,k}(B_0)<i+j+k
\text{ for every nonempty stratum}
\quad\Longrightarrow\quad
H_C^p=0\text{ for generic actual }(B_1,E).}
\tag{8}
$$

Indeed, over each source stratum the bad coefficient incidence has dimension

$$
\dim\Sigma_{i,j,k}+\dim\mathcal B+\dim\mathcal E-(i+j+k),
$$

strictly below the coefficient dimension. There are finitely many strata. Their images have a proper union of closures. Equivalently, the complete primary-secondary map is an actual finite matrix on the fixed space $R$, so injectivity is an open rank condition. Equation (4) converts that injectivity into the desired bottom vanishing.

This counts the same $a$ simultaneously against the independently varying $B_1$ and $E$. Choosing $B_1$ first and then discarding its source codimension would lose the $i$ term in (8).

## Joint repair threshold

Let

$$
P_0=\bigcap_{B\in\mathcal B}\ker(\overline B|_U)
\subseteq R
$$

be the common radical of the entire even multiplication family. The accepted lower-gap support argument in [radical-action-stratum.md](../../syk-r-charge-concentration-3/work/radical-action-stratum.md#an-improved-actual-coefficient-rank-floor), together with two-degree generation, gives the stronger floor

$$
\begin{array}{ll}
a\notin P_0:&r_0(a)\ge1,\quad r_1(a)\ge q,\\[2pt]
0\ne a\in P_0:&r_0(a)=0,\quad r_1(a)\ge1.
\end{array}
\tag{9}
$$

These ranks are actual cohomological multiplication ranks, not ranks of independent replacement matrices. The stronger first line excludes the putative equality $r_1=q-1$: it would make the product-shadow space the contractions of one decomposable $(q-1)$-form, whose support is too small for the accepted lowest-degree factor theorem.

**Repair theorem.** Under the setup above, for odd $q\ge5$,

$$
\boxed{\dim R\le q+1,\qquad\dim P_0\le1
\quad\Longrightarrow\quad
H_{C_0+xB_0+yB_1+xyE}^p=0
\text{ for generic actual }(B_1,E).}
\tag{10}
$$

Outside $\mathbb P(P_0)$, (7) and (9) give coefficient codimension at least $q+1$, while the entire source has dimension at most $q$. The possible projective point $\mathbb P(P_0)$ has codimension at least one by the second line of (9). Thus (8) applies. This proof makes no hypothesis about the value of the secondary rank $\kappa$.

The common-variable threshold $\dim R\le q$ under the same $\dim P_0\le1$ hypothesis was already proved in [radical-action-stratum.md, equation (13)](../../syk-r-charge-concentration-3/work/radical-action-stratum.md#consequence-for-the-full-actual-radical). It is not a new result of this unit. The extra independently varying even multiplier in the full two-variable extension raises that accepted threshold to $q+1$. If $P_0=0$, the second hypothesis is automatic. The theorem does not assert either hypothesis for every concentrated predecessor.

The cubic case is kept separate. The exact codimension formula (7), the incidence criterion (8), and the cubic shear normal form remain valid there, but the preceding numerical theorem is not offered as a cubic improvement. The accepted [cubic annihilator-incidence corollary](../../syk-r-charge-concentration-3/work/radical-annihilator-incidence.md) already gives injection of one actual vector on every fixed subspace of dimension at most $p+5$, for $p\ge4$ on its stated generic lower-gap open, with no $P_0$ hypothesis. That stronger inherited criterion must be retained in any cubic comparison.

At a first failure, killing the bottom degree in (10) also kills its dual upper degree. The filtration by the number of new exterior variables has first page $H_{C_0}\otimes\Lambda(x,y)$, supported in $[p,p+q+1]$. It is finite and therefore gives this same support bound for every coefficient in (2). Its two outside-window degrees are precisely $p$ and $p+q+1$. Thus a witness from (10) is concentrated, and its vanishing transfers by semicontinuity to a nonempty open of the full actual coefficient space, ruling out that first failure.

## A rank-dependent exterior-shadow budget

There is a sharper version when the primary product space has dimension larger than one. With a top volume form on $W$, define

$$
W_0(a)=\{\star(ab):b\in U\}\subseteq\Lambda^{q-1}W^*,
\qquad
W_1(a)=\{\star(aj):j\in J\}\subseteq\Lambda^{q-2}W^*.
$$

The accepted product-space identity gives

$$
\dim W_0(a)=r_0(a),\qquad
\dim W_1(a)=r_1(a),\qquad
\partial W_0(a)\subseteq W_1(a).
\tag{11}
$$

Write $\operatorname{KK}_{q-1}(t)$ for the numerical first lower-shadow bound for a $t$-dimensional space of $(q-1)$-forms: in the canonical $(q-1)$-binomial expansion of $t$, lower every lower index by one and add the resulting binomial coefficients. Monomial degeneration and the exterior shadow bound give

$$
\boxed{r_0(a)=t>0\quad\Longrightarrow\quad
r_0(a)+r_1(a)+\kappa_{B_0}(a)
\ge t+\max\{q,\operatorname{KK}_{q-1}(t)\}+\kappa_{B_0}(a).}
\tag{12}
$$

In the explicit range $1\le t\le q$,

$$
\operatorname{KK}_{q-1}(t)
=\sum_{j=0}^{t-1}(q-1-j),
$$

so the budget becomes

$$
\boxed{\max\left\{t+q,\ tq-\frac{t(t-1)}2\right\}
+\kappa_{B_0}(a).}
\tag{13}
$$

For odd $q\ge5$, the first three budgets are $q+1$, $2q-1$, and $3q-3$, before any contribution from the primitive quotient. These are statements symbolic in $q$ and the product-space dimension; they are not physical-parameter rank checks. The cubic family has the stronger inherited vector-action bounds just noted.

Thus an actual classification showing that the low-$r_0$ source loci have small dimension would enlarge (10) substantially. The exact target is the dimension of their strata inside $\mathbb P(R)$, compared with (12), while preserving the quotient-secondary contribution (6). No such unrestricted classification is supplied here.

## Remaining obstruction

The full primitive term has not disappeared: its image modulo the available $E$ action is measured exactly by $\kappa_{B_0}(a)$. A new theorem proving this rank positive on a remaining large source stratum would add further codimension to (8). Conversely, even when $\kappa=0$, the independent primary equation supplies the new $r_0$ contribution.

The unresolved all-dimension step is to bound the actual radical and the dimensions of its low-product-rank strata, or to exploit nonzero quotient-secondary ranks there. A large common radical $P_0$ is especially separate: the primary contribution vanishes on it, and collective faithfulness of the $E$ action does not by itself make one $E$ injective. The present theorem records that limitation and does not replace it with a universal radical bound.
