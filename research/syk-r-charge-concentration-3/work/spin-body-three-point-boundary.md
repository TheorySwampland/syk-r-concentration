# A length-three body-annihilator boundary

Date: 2026-10-28. Status: the uniform example below is proved and saved as a boundary to the completed length-two theorem. No raw compound kernel is asserted.

Let $h\ge2$ and choose any $2\le s\le h+1$. In the actual scalar body channel

$$
(a,b)=(h+1-s,0),\qquad
M_{a,0}\cong S/\operatorname{Ann}(Q^s),
$$

use differential variables $X,Y,Z$ and dual variables $x,y,z$, with
$Q=xz-y^2$.
The source at physical degree $2h$ has relative S degree $s-1$.

Let $\xi$ be any nonzero vector of its scalar bottom multiplicity, retaining its full Sp(E) coefficient, and put

$$
\alpha=Z^{s-1}\xi.
$$

This is nonzero, since the first body relation has degree $s+1$. Its inverse-system representative is

$$
Z^{s-1}(\partial)Q^s
=s!\,x^{s-1}Q
=s!(x^s z-x^{s-1}y^2).
\tag{1}
$$

Consequently its exact quadratic annihilator is

$$
\boxed{\operatorname{Ann}(\alpha)_2
=\operatorname{span}\{Z^2,YZ,2XZ+sY^2\}.}
\tag{2}
$$

The three displayed operators annihilate (1). The remaining independent second derivatives may be taken as $XZ,XY,X^2$: their images are respectively a nonzero multiple of $x^{s-1}$, a nonzero multiple of $x^{s-2}y$, and a polynomial with a nonzero $x^{s-2}z$ term. They are independent for every $s\ge2$. Thus the quadratic image has dimension exactly three and (2) is the whole degree-two annihilator.

The projective quadratic ideal in (2) defines a curvilinear scheme of length three supported at $[1:0:0]$. On the chart $X=1$ its equations give

$$
Z=-\frac s2Y^2,\qquad Y^3=0,
$$

and there is no projective point with $X=0$. Therefore the complete length-two annihilator exclusion does not extend to every length-three scheme.

These examples lie in the full ideal generated jointly by the three body forms, since $s-1\ge1$. They occur in every stated scalar body capacity, including the first retained scalar layer $s=2$.

Equation (2) is an actual body response constraint only. To obtain a rank-one or higher raw compound cycle, an auxiliary coefficient space would still have to supply these same correlated quadratic relations. The generic-net separation and auxiliary incidence theorems may exclude that additional condition; no such inference is made from this example.

No finite physical instance, numerical rank calculation, RESULT edit, or commit was used.
