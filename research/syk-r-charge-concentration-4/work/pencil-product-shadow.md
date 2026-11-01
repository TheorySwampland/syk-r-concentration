# Product support and the linear pencil index

Date: 2026-11-01. Status: the conditional support-product inequality, residual-rank restriction, and growing repair criterion below have complete derivations, pending independent review. The unrestricted primitive product contribution is retained. No unconditional bound on the endpoint rank or proof of RC is claimed.

The unit [entry](../ENTRY.md) was reread in full. The [actual tangent-image theorem](all-dimension-next.md), [full secondary map](all-dimension-secondary.md), and the preceding [product-shadow identity](../../syk-r-charge-concentration-3/work/radical-shadow-stratum.md) and [lower-gap support bound](../../syk-r-charge-concentration-3/work/radical-residual-codimension.md) are accepted inputs. No finite physical parameters or numerical ranks are used.

## Actual setting

Work with odd $q\ge5$ at a possible first failure

$$
N=2p+q+1,\qquad p\ge q+1.
$$

Let $C_0$ be the full generic concentrated predecessor coefficient on $W$, with

$$
n:=\dim W=N-2=2p+q-1,
\qquad U=H_{C_0}^p,\qquad J=H_{C_0}^{p+1}.
$$

Its actual cohomology is generated in degrees $p,p+1$. Write

$$
G_1=J/(WU),\qquad g=\dim G_1.
$$

For a generic pair of actual even coefficients $B_0,B_1\in\Lambda^{q-1}W$, retain

$$
K=\ker\overline B_0\cap\ker\overline B_1,
\qquad k=\dim K,
$$

and the full actual pencil kernel

$$
\mathcal F_{01}=\bigoplus_{i=1}^{r}\mathcal O(-a_i),
\qquad a_i\ge0.
$$

Thus $k=\#\{i:a_i=0\}$ and $\ell=\#\{i:a_i=1\}$. The tangent-image theorem identifies

$$
I=\overline B_0(\ker\overline B_1)
\cap\overline B_1(\ker\overline B_0),
\qquad \dim I=\ell,
$$

and proves

$$
\Lambda^{q-1}W\,K\subseteq I,
\qquad K I^\perp=0
\text{ literally}.
\tag{1}
$$

Let $D=\dim U$, and retain the nonnegative endpoint divisor degree $\delta$ from the quotient-pencil theorem. Its exact relation is

$$
D-\delta=r+2\sum_i a_i.
\tag{2}
$$

The letter $D$ in (2) is a dimension, not a varying exterior coefficient.

## The product spaces and the support threshold

For $0\ne a\in U$, use the actual complementary product spaces

$$
W_0(a)=\{\star(ab):b\in U\}\subset\Lambda^{q-1}W^*,
\qquad
W_1(a)=\{\star(aj):j\in J\}\subset\Lambda^{q-2}W^*.
$$

Put

$$
m(a)=\dim W_0(a),\qquad
\rho(a)=\dim W_1(a)
=\operatorname{rank}\bigl[\Lambda^{q-2}W\to J^*,\ E\mapsto\overline Ea\bigr].
$$

These are literal products of cycle representatives and are unchanged by actual incoming boundaries. The accepted identities give

$$
\partial W_0(a)\subseteq W_1(a),
\qquad
G_1\twoheadrightarrow W_1(a)/\partial W_0(a).
\tag{3}
$$

Call $a$ shadow-saturated when $W_1(a)=\partial W_0(a)$. This is an additional condition, unless $G_1=0$.

The basic lower-gap theorem gives the uniform support bound

$$
\dim\operatorname{Supp}W_1(a)\ge\mathsf L_0:=p+q-1.
\tag{4}
$$

For a generic predecessor, the accepted coefficient-codimension refinement allows the stronger value

$$
s=\left\lfloor\frac{p^{(q-2)/(q-1)}}{16q}\right\rfloor,
\qquad
\mathsf L=
\begin{cases}
p+q+s,&s\ge1,\\
p+q-1,&s=0.
\end{cases}
\tag{5}
$$

The corresponding open can be intersected with the concentrated predecessor and actual pencil opens. Everything below also holds using only the basic value $\mathsf L=\mathsf L_0$.

## A support-product inequality

**Proposition.** Every nonzero shadow-saturated $a\in K$ satisfies

$$
\boxed{
m(a)\rho(a)\ge\mathsf L,
\qquad
1\le m(a)\le\ell,
\qquad
\rho(a)\ge\left\lceil\frac{\mathsf L}{\ell}\right\rceil.
}
\tag{6}
$$

The last inequality is asserted only when such an $a$ exists, which already forces $\ell\ge1$.

Choose a basis $\omega_1,\ldots,\omega_m$ of $W_0(a)$. The essential support of each $\omega_i$ has dimension equal to its first-contraction rank. Since $\partial\omega_i\subseteq\partial W_0(a)=W_1(a)$,

$$
\dim\operatorname{Supp}\omega_i\le\rho(a).
$$

Moreover

$$
\operatorname{Supp}(\partial W_0(a))
=\operatorname{Supp}W_0(a)
=\sum_i\operatorname{Supp}\omega_i.
$$

For the first equality, a vector annihilating all first contractions also annihilates the original forms: every contraction of its contraction vanishes, and that contracted form has positive degree. Thus

$$
\mathsf L\le\dim\operatorname{Supp}W_1(a)
\le\sum_i\dim\operatorname{Supp}\omega_i
\le m(a)\rho(a).
$$

The upper bound $m(a)\le\ell$ is exactly the actual response constraint (1). If $m(a)=0$, shadow saturation would give $W_1(a)=0$, contradicting collective faithfulness of the degree-$(q-2)$ action on the bottom. This proves (6).

This converts support into a dimension inequality only because the entire $W_1(a)$ is the derivative shadow of $W_0(a)$. It does not bound the support of an arbitrary primitive $(q-2)$-form by its degree or by the dimension of its span.

## The full affine secondary map

Retain the full actual coefficient

$$
C=C_0+xB_0+yB_1+xyE,
\qquad E\in\Lambda^{q-2}W.
$$

The exact secondary theorem gives

$$
H_C^p\simeq\ker\Theta_E,
\qquad
\Theta_E=\delta_{B_0,B_1}+\overline E:K\to J^*.
\tag{7}
$$

Both primitive terms in $\delta_{B_0,B_1}$ are retained. Choose $E$ on the maximal-rank open of this affine family and put

$$
T=\ker\Theta_E,\qquad h=\dim T,\qquad Q_E=\operatorname{im}\Theta_E,
\quad \dim Q_E=k-h.
$$

Tangency of an affine matrix family at maximal rank gives

$$
\overline E' T\subseteq Q_E
\qquad\text{for every actual }E'\in\Lambda^{q-2}W.
\tag{8}
$$

For example, extend $a\in T$ locally as a kernel section along $E+zE'$. Differentiating $\Theta_{E+zE'}a(z)=0$ gives $\overline E'a=-\Theta_Ea'(0)$, proving (8). This uses the constant actual cohomology of $C_0$ and does not differentiate an arbitrary physical cycle into a cohomology class.

Consequently every nonzero $a\in T$ has

$$
\rho(a)\le k-h.
\tag{9}
$$

Combining (6) and (9) proves the new necessary inequality:

$$
\boxed{
T\text{ contains a nonzero shadow-saturated class}
\quad\Longrightarrow\quad
\ell\ge1,\qquad \ell(k-h)\ge\mathsf L.
}
\tag{10}
$$

It is enough that one nonzero residual class be shadow-saturated; saturation of the entire residual is not required for (10). In particular, if $\ell(k-h)<\mathsf L$, every nonzero residual class has a nonzero primitive contribution $W_1(a)/\partial W_0(a)$.

## A growing necessary endpoint rank

The kernel splitting has $k$ zero indices and $\ell$ indices equal to one, so

$$
k+\ell\le r.
$$

Under the premise of (10),

$$
r\ge h+\left\lceil\frac{\mathsf L}{\ell}\right\rceil+\ell.
$$

For every positive integer $L$,

$$
\min_{u\ge1}\left(u+\left\lceil\frac Lu\right\rceil\right)
=\lceil2\sqrt L\rceil.
$$

The lower bound is arithmetic-geometric mean. For the reverse bound, set $v=\lceil2\sqrt L\rceil$ and take the two integers $\lfloor v/2\rfloor,\lceil v/2\rceil$; their product is $\lfloor v^2/4\rfloor\ge L$.

Therefore

$$
\boxed{
T\text{ contains a nonzero shadow-saturated class}
\quad\Longrightarrow\quad
r\ge h+\lceil2\sqrt{\mathsf L}\rceil.
}
\tag{11}
$$

This uses the number of constant and linear pencil kernels, rather than an a priori bound on the entire endpoint radical.

There is also a weighted restriction from the actual divisor formula (2). Let

$$
u_2=\#\{i:a_i\ge2\}.
$$

Then

$$
D-\delta
=k+3\ell+\sum_{a_i\ge2}(2a_i+1)
\ge k+3\ell+5u_2.
$$

Together with (10), this yields

$$
\boxed{
D-\delta\ge
h+\left\lceil\frac{\mathsf L}{\ell}\right\rceil+3\ell+5u_2
\ge h+2\sqrt{3\mathsf L}+5u_2.
}
\tag{12}
$$

The exact integer minimum of $\lceil\mathsf L/\ell\rceil+3\ell$ may be retained in place of the last weaker square-root expression. No endpoint torsion has been omitted: (12) concerns $D-\delta$, not $D$ alone.

## A conditional uniform repair theorem

Suppose the generic concentrated predecessor is generated in its bottom degree alone, so $G_1=0$. Then (3) makes every nonzero bottom class shadow-saturated; it also gives $P_0=0$ by collective faithfulness. If the generic odd endpoint satisfies

$$
\boxed{r\le\lceil2\sqrt{\mathsf L}\rceil,}
\tag{13}
$$

the full two-variable extension is generically concentrated.

Indeed, if its generic bottom defect had $h>0$, every nonzero class of $T$ would satisfy the premise of (11), forcing

$$
r\ge h+\lceil2\sqrt{\mathsf L}\rceil
>\lceil2\sqrt{\mathsf L}\rceil,
$$

a contradiction. Thus (7) has zero kernel. The exact two-variable filtration confines the new cohomology to $[p,p+q+1]$; top duality removes the upper endpoint together with the lower one, giving the required even-dimensional support $[p+1,p+q]$.

More generally, the same conclusion holds whenever every nonzero possible residual class is shadow-saturated, even if other predecessor classes have a primitive product contribution. Under bottom generation, (13) is a growing sufficient endpoint threshold, of order $\sqrt p$ at fixed $q$. The stronger support value in (5) is available on its stated generic open.

## The primitive branch remains actual

If $G_1\ne0$, a single primitive product form can have large essential support. Therefore the inequality $\dim\operatorname{Supp}W_1(a)\le m(a)\rho(a)$ is not valid without shadow saturation, and neither (10), (11), nor (13) is claimed unconditionally.

The necessary alternative is concrete. A positive residual violating the numerical bounds in (10) or (11) must contain no nonzero shadow-saturated class. Every one of its nonzero classes then uses the actual primitive quotient in (3), so in particular $g\ge1$. This does not imply $g\ge h$ or generic injection into that quotient: the targets vary with the class, and collective faithfulness is not a rank theorem for one coefficient.

The cubic plane curl relation suggested by [all-dimension-plane.md](all-dimension-plane.md) was also considered as a possible source of a stronger unconditional restriction. Individual injectivity of its three even multipliers does not alone exclude a moving curl triple. No curl vanishing claim is used in this note.

The result is therefore a new support/product constraint on the actual constant-pencil residual, together with a conditional growing repair range. Controlling the unrestricted primitive branch or proving bottom generation in every required predecessor remains open.
