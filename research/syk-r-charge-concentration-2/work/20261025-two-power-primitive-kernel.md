# Primitive kernel for two symplectic powers

Date: 2026-10-25. Author: Lacia research team.

Status: exact uniform kernel formula for the diagonal power specialization, awaiting independent review. The specialization has a nonzero reduced primitive multiplication kernel for every interaction degree in the stated range. It cannot provide the generic multiplication-injection witness from the primitive moment-map theorem. This is a special-family obstruction, not an RC counterexample.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank computation is used. The proof applies a verified primary fat-point theorem after establishing its hypotheses uniformly.

## Statement

Let $q=2s+3\ge5$, let $W$ have dimension $6s+6=2n$, and choose a Darboux basis with $z_i=e_if_i$. Put

$$
L=\sum_{i=1}^n z_i,\qquad A=\sum_{i=1}^n\lambda_i z_i,
\qquad D=L^s,\qquad\alpha=A^{s+1},
$$

where the $\lambda_i$ are pairwise distinct and nonzero. Positive distinct real weights are included. Then the actual primitive map from the [moment-map note](20261025-fixed-column-primitive-moment-map.md) satisfies

$$
\boxed{
\dim\ker\left[C_\alpha:\Lambda^{2s}W/\mathbb CL^s
\longrightarrow P^{2s+4}W\right]
=\binom{6s+6}{2s-2}.
}
\tag{1}
$$

Thus this power family always lies outside the generic injection open. The theorem does not contradict generic injectivity for unrestricted $\alpha$.

The subsequent [explicit operator theorem](20261025-two-power-kernel-operator.md) parametrizes this entire kernel by $\Lambda^{2s-2}W$ and gives its unique companion, retaining the same two symplectic powers.

## Boolean sector

Fix a singleton pattern with $2a$ occupied pairs, where $0\le a\le s$, and fix the singleton choices. On the remaining pairs set

$$
j=s-a,\qquad m=3s+3-2a=s+2j+3,\qquad d=s+j+1.
$$

The source paired degree is $j$. Its primitive multiplication kernel is the kernel of

$$
A^{s+1}:(T_m/(L^s))_j\longrightarrow(T_m/(L^s))_d,
\qquad T_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2).
\tag{2}
$$

Boolean Lefschetz gives source and target dimensions

$$
u=\binom mj-\mathbf1_{a=0},\qquad
v=\binom m{j+2}-\binom m{j+1}.
\tag{3}
$$

For the target, $d+(d-s)=m-1$, so multiplication by $L^s$ into degree $d$ is injective. We will prove

$$
\boxed{
\dim(T_m/(L^s,A^{s+1}))_d
=v-u+\binom m{j-1}.
}
\tag{4}
$$

Binomial coefficients with negative lower index are zero. The exact multiplication sequence then makes the kernel of (2) equal to $\binom m{j-1}$.

## Fat-point hypothesis

Apolarity identifies the quotient in (4) with degree-$d$ hypersurfaces in $\mathbb P^N$, $N=m-1$, at the $m$ coordinate points and the points $[L],[A]$, with multiplicities

$$
((d-1)^m,j+2,j+1).
\tag{5}
$$

These $N+3$ points lie on a rational normal curve. For example, the polynomial curve with coordinates $\prod_{r\ne i}(t-\lambda_r^{-1})$ passes through the coordinate points, has point $[L]$ at infinity, and point $[A]$ at zero. Distinctness and nonzero weights ensure distinct marked points; the coordinate polynomials form a basis of polynomials of degree at most $m-1$.

The sum of the multiplicities minus $Nd$ is exactly $j+1$. For $N+3$ points this is the curve multiplicity $k_C$, and the exceeding number is zero. Every multiplicity in (5) is at least $j+1$, since $d-1=s+j\ge j+1$. Hence the system is non-redundant.

Here is a uniform effectiveness construction, including the boundary $s=1$. Set $d'=m-d=j+2$ and let $A'$ have reciprocal coordinates $\lambda_i^{-1}$. The coordinate points, $L$, and $A'$ lie on a rational normal curve. Project this curve from $L$ to $\mathbb P^{m-2}$; the result is a rational normal curve of degree $m-2$. Since

$$
m-2=s+2j+1\ge2j+2=2(d'-1),
$$

in standard curve coordinates the Hankel determinant

$$
\det(x_{r+t})_{0\le r,t\le d'-1}
\tag{6}
$$

is available. It is nonzero, has degree $d'$, and vanishes to order at least $d'-1$ along the curve: its matrix has rank one there. Nonvanishing follows by specializing the antidiagonal coordinate to one and the other displayed coordinates to zero.

Pull back this hypersurface to its cone from $L$. Its equation $F$ has multiplicity $d'$ at $L$, and multiplicity at least $d'-1=j+1$ at all coordinate points and at $A'$. The coordinate multiplicities force $F$ to be squarefree: a degree-$d'$ monomial can have exponent at most one in each coordinate. Therefore

$$
G(x)=\left(\prod_{i=1}^m x_i\right)F(x_1^{-1},\ldots,x_m^{-1})
\tag{7}
$$

is a nonzero squarefree polynomial of degree $m-d'=d$. It has coordinate multiplicities at least $d-1$. Coordinate inversion is regular and invertible near $L$ and $A$, and the prefactor in (7) is a unit there. Hence $G$ has multiplicities at least $j+2$ at $L$ and $j+1$ at $A$. This proves effectiveness of (5) uniformly.

## Dimension formula

The hypotheses of [Laface–Postinghel–Santana Sánchez, Theorem 2.1](https://arxiv.org/html/2205.04184#S2.Thmtheorem2.1) now hold. For $N+3$ points their recursive term reduces to a binomial coefficient, because the exceeding number is zero. Using their definitions of curve and join multiplicities, write $b$ for the number of coordinate points in a subset, and $\epsilon,\delta\in\{0,1\}$ for its $L,A$ points. The resulting summand is

$$
(-1)^{b+\epsilon+\delta}\binom mb
\binom{N+d-t(s+2)-2b-s\epsilon-(s+1)\delta}{N}.
\tag{8}
$$

The theorem's restrictions on subsets and $t$ may be removed here. A nonzero summand requires

$$
2b+s\epsilon+(s+1)\delta+(s+2)t\le d.
$$

For every $s\ge1$ this implies

$$
b+\epsilon+\delta+2t
\le\frac{2d+1}{3}<m-1=N,
$$

where the first inequality follows termwise, allowing the extra $1/3$ for $\epsilon$. Thus every nonzero extended term satisfies the original restriction.

Summing (8) over $b,\epsilon,\delta$ uses

$$
\frac{(1-x^2)^m(1-x^s)(1-x^{s+1})}{(1-x)^{N+1}}
=(1+x)^m(1-x^s)(1-x^{s+1}).
$$

The dimension is consequently

$$
\sum_{t\ge0}\left[
\binom m{d-t(s+2)}-\binom m{j+1-t(s+2)}
-\binom m{j-t(s+2)}+\binom m{-a-t(s+2)}
\right].
\tag{9}
$$

Since $0\le j\le s$, only $t=0$ and the first term at $t=1$ survive. Using $\binom md=\binom m{j+2}$ yields (4). The application and simplification concern every allowed parameter, not a finite list of instances.

## Exterior reconstruction

There are $\binom n{2a}2^{2a}$ singleton sectors of size $2a$. Summing their kernel dimensions gives

$$
\sum_{a=0}^{s}\binom n{2a}2^{2a}
\binom{n-2a}{s-a-1}
=\binom{2n}{2s-2}.
\tag{10}
$$

The equality counts exterior monomials of degree $2s-2$ by their singleton pattern. It proves (1), including the scalar $L^s$ already removed from the source in the all-paired sector.

## Retained row equation

The kernel in (1) has a useful actual linear test for the remaining odd coefficient. Put $K=\ker C_\alpha$. For $[u]\in K$, define $b_u\in\Lambda^{q-1}W$ uniquely by

$$
\alpha u=Db_u.
$$

Uniqueness uses the ambient injection of $D$ in this degree. For $\beta\in\Lambda^qW$, let

$$
\boxed{
\mathsf L_\beta([u])
=\alpha M(\beta u)-\beta b_u
\in\operatorname{Ann}(D)^{2q-1},
\qquad M=(D\wedge-)^{-1}.
}
\tag{11}
$$

The map is independent of replacing $u$ by $u+cD$, because $b_u$ then changes by $c\alpha$ and $M(\beta u)$ by $c\beta$. Its value is killed by $D$, since $D\mathsf L_\beta([u])=\alpha\beta u-\beta Db_u=0$. Its source and target dimensions are exactly

$$
\boxed{
\dim K=\binom{3q-3}{q-5},\qquad
\dim\operatorname{Ann}(D)^{2q-1}
=\binom{3q-3}{q-2}-(3q-3).
}
\tag{12}
$$

For the target formula, exterior duality identifies its dual with $\Lambda^{q-2}W/(DW)$, and $D$ is injective on $W$.

The tensor transpose of (11) retains one coefficient and the two-power relation. For $v\in\Lambda^{q-2}W$, define

$$
\mathsf P_u(v)=uM(\alpha v)-b_uv
\in\operatorname{Ann}(D,\alpha)^{2q-3}.
\tag{13}
$$

Both annihilation identities follow from $\alpha u=Db_u$ and $DM(\alpha v)=\alpha v$. Moreover $\mathsf P_u(Dw)=0$ for $w\in W$, so it descends to the stated dual target. Moving the even multiplier through the exterior pairing gives

$$
\operatorname{top}_W\bigl(\mathsf L_\beta([u])v\bigr)
=\operatorname{top}_W\bigl(\beta\mathsf P_u(v)\bigr).
\tag{14}
$$

In particular, the coefficient slot factors through $\Lambda^qW/(D\Lambda^3W+\alpha W)$. Every $\beta$ in the removed subspace gives the zero linear test. The larger ambient quotient-injection argument from the maximal-power theorem cannot be restricted to this slice either: its map $(u,v)\mapsto\pi(\alpha u-\beta v)$ contains $K\times\{0\}$ in its kernel for every $\beta$. The actual tensor (13), after these quotients, still requires its own rank estimate.

For positive distinct weights and balanced $\gamma=\beta+z\alpha$, the [positive-power theorem](20261025-positive-power-moment-radical.md#full-constant-kernel) identifies the full constant reduced kernel with the fixed-column row defect. In the present notation its representatives are exactly

$$
\boxed{
\{[u]\in K:
\mathsf L_\beta([u])=0,
\quad \beta M(\beta u)=0\}.
}
\tag{15}
$$

Indeed, $a=M(\beta u)$ gives $D(a+zb_u)=\gamma u$, and $a+zb_u$ is a $\gamma$-cycle precisely when both equations in (15) hold. In particular, injectivity of the actual linear map (11) would suffice to remove this constant kernel. No such injectivity is proved here. Discarding the linear or the quadratic equation in (15) would replace the actual row defect by a larger space.

This identifies the exact primitive defect of the power family and the remaining same-coefficient test. It does not construct a generic constant kernel of $T_h$, since (15) remains separate, and it does not invalidate the unrestricted generic primitive-injection theorem.
