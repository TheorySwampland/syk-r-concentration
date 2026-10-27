# Saturated source and mixed division certificate

Date: 2026-10-27. Author: Lacia research team. Status: a saturated-source annihilator theorem, a coefficient-rank exclusion, and a conditional positive mixed-division certificate, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation was used.

An actual source saturation $E^4b\subset K$ imposes more than the individual secondary equations: the lower source $b$ annihilates every corresponding output. This turns saturation into a linear constraint on the same actual odd coefficient. A shadow of the known coefficient Gram form gives a uniform rank of at least $\binom{q+7}{7}$ for this constraint. Consequently, mixed divisors in the explicit bounded-border-length family below must enlarge the annihilator beyond $K$. The existence of such a mixed divisor is not proved. A separate low-syzygy calculation shows that the entire present iteration is stationary when there is at most one extra source.

## Actual saturation

Let $q\ge29$ be odd, $N=3q-3$, $E=\Lambda W$, and

$$
h=q-5,\qquad k=q-4.
$$

Fix an even $H\in E^h$ with middle isomorphism

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

At a point of maximal secondary rank for variation of $\eta$, set

$$
K=\ker(\eta H^{-1}\eta),
\qquad d_c=H^{-1}(\eta c)\quad(c\in K).
\tag{2}
$$

The source conormal relation and its first exact correction consequence are

$$
c d_{c'}+c'd_c=0,\qquad K\Delta_1=0.
\tag{3}
$$

These use only maximal rank in the actual $\eta$ family with $H$ fixed. They are valid at a symplectic power as well as on a generic full-pair open.

**Saturation theorem.** If $b\in E^{q-8}$ satisfies $E^4b\subset K$, then

$$
\boxed{bH^{-1}(\eta tb)=0\qquad\text{for every }t\in E^4.}
\tag{4}
$$

Write $d_t=d_{tb}$. Take a decomposable $t$ and a vector $v$ in its four-dimensional factor space. Then $v(tb)=0$, so $vd_t$ is an exact first correction with zero boundary repair. Equation (3) gives

$$
(sb)vd_t=0\qquad(s\in E^4).
$$

The form $vbd_t$ has degree $2q-6$, and this degree plus four does not exceed $N$. Exterior nondegeneracy therefore gives

$$
vbd_t=0.
\tag{5}
$$

Thus $F(t)=bd_t$ is divisible by every factor of the decomposable $t$, and hence by $t$ itself.

We use the following elementary exterior column fact. If a linear map

$$
F:E^4\longrightarrow E^{4+s}
$$

satisfies $F(t)\in tE^s$ for every decomposable $t$, then $F(t)=ta$ for one fixed $a\in E^s$. To see this, choose a basis. For a four-set $I$, write $F(e_I)=e_Ia_I$ with $a_I$ supported on the complementary coordinates. Compare the decomposable vectors $e_J(e_i+e_j)$ with $|J|=3$. The coefficient of any $s$-set $A$ agrees in $a_{J\cup\{i\}}$ and $a_{J\cup\{j\}}$ whenever $A$ is disjoint from the union. For fixed $A$, the graph of four-subsets of its complement, joined when one index changes, is connected. Those coefficients therefore define a single $a$. This proves the assertion on a basis and hence everywhere. In the present application, the complement has $q+8$ coordinates, so there is no endpoint issue in this argument.

Apply the fact with $s=2q-11$. It gives

$$
bd_t=ta\qquad(a\in E^{2q-11}).
\tag{6}
$$

The source conormal relation for $sb,tb$ now becomes

$$
0=sb\,d_t+tb\,d_s=st a+ts a=2st a.
$$

Products of two four-forms span $E^8$, and $(2q-11)+8\le N$. Another application of exterior nondegeneracy gives $a=0$, proving (4).

The proof uses the actual family of outputs $d_t$, the same $b$ in every source, and the exact first correction $vd_t$. It does not assume that the individual outputs are divisible by the source factors.

## Linear coefficient constraint and its rank

For fixed $H$ and nonzero $b\in E^{q-8}$, define a symmetric coefficient Gram form on the larger coefficient space $E^{q+4}$:

$$
\mathscr D_b(\zeta,\zeta')
=\int_W(\zeta b)H^{-1}(\zeta'b).
\tag{7}
$$

Identify its image, by exterior duality, with a subspace

$$
U_b=\operatorname{im}\mathscr D_b\subset E^{2q-7}.
$$

The saturation theorem is equivalently the linear coefficient condition

$$
\boxed{
E^4\eta\subset\operatorname{rad}\mathscr D_b,
\qquad
\mathcal L_b(\eta)=0,
}
\tag{8}
$$

where

$$
\mathcal L_b:E^q\longrightarrow\operatorname{Hom}(E^4,E^{2q-7}),
\qquad
\eta\longmapsto\bigl(t\longmapsto bH^{-1}(\eta tb)\bigr).
\tag{9}
$$

The adjoint image of (9) is exactly $E^4U_b$: pairing its output against $\zeta'\in E^{q+4}$ gives $\mathscr D_b(\eta t,\zeta')$, which, by symmetry of the Gram form, pairs $\eta$ against $t\mathscr D_b(\zeta')$. Hence

$$
\boxed{\operatorname{rank}\mathcal L_b=\dim(E^4U_b).}
\tag{10}
$$

First take $H_0=X^{(q-5)/2}$, with $X$ symplectic. Multiplication by any nonzero $b\in E^{q-8}$ has

$$
\dim(E^4b)\ge\binom{2q+5}{4}>N.
$$

The first inequality follows by selecting a nonzero coordinate of $b$ and multiplying by four-forms on its complementary coordinates. Since $\dim H_0W=N$, there is a $t\in E^4$ with $c=tb\notin H_0W$. Restriction of (7) along $\zeta=t\theta$ is the previously proved source Gram form $\mathscr D_c$ on $E^q$. The [global source Gram bound](global-source-dual-gram-exclusion.md#global-coefficient-form) therefore gives

$$
\operatorname{rank}\mathscr D_b\ge\operatorname{rank}\mathscr D_c
\ge G_q:=\binom{q+5}{4}.
\tag{11}
$$

Apply the exterior shadow bound to $U_b\subset E^{2q-7}$. Taking complements converts multiplication by $E^4$ into the $q$-shadow of a family of $(q+4)$-sets. Thus

$$
\operatorname{rank}\mathcal L_b
\ge\operatorname{Sh}_{q+4,q}(G_q).
\tag{12}
$$

A convenient explicit bound is

$$
\boxed{\operatorname{rank}\mathcal L_b\ge R_q:=\binom{q+7}{7}.}
\tag{13}
$$

Indeed, $G_q\ge\binom{q+7}{3}=\binom{q+7}{q+4}$ for $q\ge29$. Clearing the positive denominators reduces this comparison to

$$
q^3+5q^2-26q-144>0.
$$

The exact shadow of that binomial family is $\binom{q+7}{q}=R_q$. Equations (10)--(13) are uniform over every nonzero lower source $b$ at the fixed power. No numerical exterior ranks are used.

## Exclusion and positive enlargement certificate

Let $Z\subset\mathbb P(E^{q-8})$ be any fixed closed projective family of dimension $D<R_q$. For fixed $[b]\in Z$, the actual linear coefficient condition $\mathcal L_b\eta=0$ has codimension at least $R_q$. Proper projective incidence therefore gives a closed coefficient bad image of codimension at least $R_q-D>0$. Intersect its complement with the maximal-secondary-rank open. The saturation theorem proves

$$
\boxed{
E^4b\not\subset K\qquad\text{for every }[b]\in Z
}
\tag{14}
$$

on one nonempty coefficient open at $H_0$.

This exclusion promotes to a nonempty full-pair open. The condition $E^4b\subset\ker(\eta H^{-1}\eta)$ is closed over the middle-isomorphism open and homogeneous in $b$. Its incidence over $Z$ has proper coefficient projection, and the fixed-power witness misses that image. This promotion uses the actual saturation equations; it does not specialize a full-$H$ conormal theorem to the power.

For a concrete family, let $Z_T$ be the projective closure of sums of at most $T$ decomposable $(q-8)$-forms. The affine decomposable cone has dimension

$$
d_q=(q-8)(2q+5)+1,
\qquad\dim Z_T\le Td_q-1.
$$

Consequently (14) holds simultaneously for every nonzero $b$ of exterior border length at most

$$
\boxed{
T_q=\left\lfloor\frac{\binom{q+7}{7}}{(q-8)(2q+5)+1}\right\rfloor
=\Theta(q^5).
}
\tag{15}
$$

Now use the actual mixed division space and enlargement from [mixed-division-secondary-shadow.md](mixed-division-secondary-shadow.md):

$$
Q_0=\{b\in E^{q-8}:\eta b\in K^2+H E^{q-3}\},
\qquad
\epsilon_0=\dim\bigl((K+E^4Q_0)/K\bigr).
\tag{16}
$$

The exclusion gives the positive certificate

$$
\boxed{
Q_0\text{ contains a nonzero form of border length }\le T_q
\quad\Longrightarrow\quad\epsilon_0\ge1.
}
\tag{17}
$$

More generally, any nonzero intersection with a fixed family $Z$ as above gives the same conclusion. Equation (17) is an implication on the actual generic pair, not an existence theorem for that intersection. No bound on the border length of an arbitrary member of $Q_0$ is established.

## Low syzygy of the coefficient pair

There is a further auxiliary row theorem on a nonempty full-pair open:

$$
\boxed{
Ha=\eta b,\quad a\in E^q,\quad b\in E^h
\quad\Longrightarrow\quad (a,b)=\lambda(\eta,H).
}
\tag{18}
$$

At $H_0=X^p$, $q=2p+5$, this is exactly the degree-$q$ case of [secondary almost Lefschetz injection](secondary-almost-lefschetz-injection.md#statement), followed by the ordinary lower gap. That theorem gives $a=\lambda\eta$; then $\eta(b-\lambda H)=0$ and injectivity in degree $h$ gives $b=\lambda H$. The block row $(a,b)\mapsto Ha-\eta b$ always has the forced line $(\eta,H)$. Its attaining exactly that kernel at the fixed-power witness is a rank-open condition, proving (18) for generic full pairs.

This also removes every lower-degree relation. If $Ha=\eta b$ with $\deg b=s<h$ and $\deg a=s+5$, multiply by all $u\in E^{h-s}$ and apply (18). It follows that $E^{h-s}b\subset\mathbb CH$. A nonzero $b$ would instead have multiplication rank at least $\binom{N-s}{h-s}>1$. Thus $b=0$, and low-degree injectivity of $H$ gives $a=0$. In particular,

$$
\boxed{
\{b\in E^{q-8}:\eta b\in H E^{q-3}\}=0.
}
\tag{19}
$$

Thus, through total degree $q+h=2q-5$, the only relation between the two coefficient generators is their scalar Koszul relation.

## One extra source gives stationary iteration

Suppose $r=\dim(K/HW)\le1$. Odd source parity gives

$$
K^2\subset HW\cdot K.
\tag{20}
$$

Together with (19), this already implies $Q_0=0$. More strongly, set $I=(H,K,\eta,d(K))$ as in the conormal-iteration note. In every degree $t\le2q-5$ one has

$$
(I^2)^t=(HI)^t.
\tag{21}
$$

Indeed, the only eligible generator products are $H^2$, $HK$, $K^2$, and $H\eta$. Equation (20) places the third in $HI$; every product involving $d(K)$, or $K\eta$, is already above the cutoff.

Consider any first-stage relation $Ha+\eta b\in(I^2)^t$. Write it as $Hf$ with $f\in I$. The low-syzygy theorem gives $b=0$ below the top eligible degree, or $b=\lambda H$ at the top; it then gives $a=f-\lambda\eta\in I$. Both projected coefficients are already in $I$. The first stage therefore adds nothing, and neither does any later stage:

$$
\boxed{
r\le1\quad\Longrightarrow\quad J_*=I,\qquad\epsilon=0.
}
\tag{22}
$$

This is stationarity for the iteration acting on $\Delta_1$, not the separate terminal-degree argument. It proves that growth in this mechanism must use genuinely collective extra-source products. The saturation theorem and certificate (17) supply a way to detect such growth once an eligible mixed divisor is found. Neither existence of that divisor nor a positive generic lower bound for $\epsilon$ is proved here; secondary minimality remains open.
