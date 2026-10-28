# A polynomial moving-multiplier identity

Date: 2026-10-28. Status: the arbitrary-degree annihilation identity and its actual exterior consequence below are proved. They do not remove inhomogeneous forcing or establish the higher-star coefficient equations.

The unit [entry](../ENTRY.md) was reread in full. This note records the all-degree version of the linear moving-kernel mechanism used in the [full-label lowering theorem](pfaffian-full-label-lowering.md). It retains the actual two-form action and arbitrary dependence on other coefficients.

## The commuting-action identity

Let $x_1,\ldots,x_t$ be commuting endomorphisms of a module over a characteristic-zero coefficient ring. They may have a common positive grading degree. Introduce independent commuting variables $z_1,\ldots,z_t$, and put

$$
f(z)=\sum_i z_i x_i.
$$

Suppose F is a module-valued homogeneous polynomial of degree ell and

$$
f(z)F(z)=0.
\tag{1}
$$

For every ordered list $I=(i_1,\ldots,i_k)$, including repeated indices, one has

$$
\boxed{
f(z)^k\,\partial_{i_1}\cdots\partial_{i_k}F(z)
=(-1)^k k!\,x_{i_1}\cdots x_{i_k}F(z).}
\tag{2}
$$

For k one this is the derivative of (1). In general, differentiating (1) k times gives

$$
f\partial_I F+\sum_{a=1}^k x_{i_a}\partial_{I\setminus i_a}F=0.
$$

Multiply by $f^{k-1}$ and apply the already proved formula for $k-1$ to each summand. Commutativity makes their k products identical, proving (2).

Taking $k=\ell+1$ makes the derivative zero. Therefore every coefficient y of F satisfies

$$
\boxed{(x_1,\ldots,x_t)^{\ell+1}y=0.}
\tag{3}
$$

For ell one this is the elementary three-index cycle of the polarized relation $x_i y_j=-x_j y_i$. Formula (2) retains its exact extension to every polynomial degree. The endomorphisms need not be independent, and no generic matrix assertion is used.

## Actual two-form multiplication

Let $E=\Lambda W$, let $M=H_\eta(W)$, and let the $x_i$ be multiplication by a basis of $T=\Lambda^2W$. These operators commute. Products of $\ell+1$ such operators span multiplication by $\Lambda^{2\ell+2}W$. Thus if

$$
F(\beta)\in\operatorname{Sym}^{\ell}(T^*)\otimes M^r,
\qquad \beta F(\beta)=0,
$$

then

$$
\boxed{\Lambda^{2\ell+2}W\cdot y=0
\quad\text{for every coefficient }y\text{ of }F.}
\tag{4}
$$

This statement is in actual eta cohomology. An equation with a nonzero right side is not covered by it. In particular, one must retain an inhomogeneous star forcing until the full equation really has the form (1).

## The uniform separation range

Write $q=2h+1\ge7$, $\dim W=4h+5$. The proved low-socle argument gives

$$
\operatorname{Soc}_E(M)^d=0\qquad(d\le3h).
\tag{5}
$$

For clarity, this range uses the actual generic eta injection on $\Lambda^jW$ for $j\le h+1$. If a class x of degree d is killed by all vectors, choose linear primitives $vx=\eta y(v)$. Wedging by v gives $\eta\,v y(v)=0$ with primitive degree $d+2-q\le h+1$. Low eta injection makes $v y(v)=0$ literally; linear Koszul division then makes x an eta boundary. The same argument works with polynomial coefficient parameters, since the low eta maps are injective over that polynomial domain as well.

If a nonzero y of degree r were killed by every exterior form of degree a, take the largest $j<a$ with $\Lambda^jW\,y\ne0$. A nonzero vector of that product is a socle element of degree $r+j\le r+a-1$. Combining this with (4)--(5) proves

$$
\boxed{
\beta F(\beta)=0,\quad
F\in\operatorname{Sym}^{\ell}T^*\otimes M^r,\quad
r+2\ell+1\le3h
\quad\Longrightarrow\quad F=0.}
\tag{6}
$$

The identity and its conclusion permit arbitrary polynomial dependence on every other eta or entry coefficient. They are consequences of the actual module action, not only a fiberwise common-annihilator assertion.

For the central physical degree $r=q+1=2h+2$, condition (6) becomes

$$
\boxed{2\ell+3\le h.}
\tag{7}
$$

In particular the linear case ell one holds for $h\ge5$, equivalently $q\ge11$, exactly the threshold used in the completed last-row-one exclusion.

## The higher-star boundary

At higher star degree, equation (3) is always valid once the true homogeneous moving-multiplier equation is obtained. Beyond (7), it only supplies annihilation by a specified exterior power. The known socle range no longer converts that annihilation into zero.

An exterior-ideal prolongation may provide a different continuation: if the full polarized equations define an E-linear map $E_{\ge a}\to M$ whose generators land in degree $q+1$, its eta lifting compatibility still occurs in degrees two and three, while its prospective multiplying cycle has degree $q+1-a$. Whether the higher-star equations define that map is a separate obligation. It is not implied by (4), and the linear-star proof is not declared to iterate automatically.

Thus the new content is the all-degree identity (2), its actual annihilator consequence (4), and the exact known separation range (6). No full second-compound injection or arbitrary-weight coefficient lowering is asserted.
