# A uniform upper bound on generic generator degree

Date: 2026-10-28. Status: the socle theorem and its generic consequences below are proved by the displayed arguments; independent review is pending. This gives a new generator bound and an actual two-degree generator theorem at the odd endpoint. It does not prove the full RC assertion or first-wall vanishing.

The unit [entry](../ENTRY.md) was read in full. This continuation targets the sufficient generator condition in [the width note](generation-width-bound.md), using the actual exterior multiplier and its one-variable quotient. There is no finite parameter enumeration or numerical rank calculation.

## Generic theorem

Let $q\ge3$ be odd, let $N\ge3q+2$, and let $C\in\Lambda^qV$ have full generic coefficients, with $\dim V=N$. Put

$$
H=H_C=\operatorname{Ann}_{\Lambda V}(C)/(C),
\qquad
G=H/(V H).
\tag{1}
$$

Then

$$
\boxed{
\operatorname{Soc}_{\Lambda V}(H)^r=0\quad(r\le2q-1),
\qquad
G^d=0\quad(d>N-2q).
}
\tag{2}
$$

Here the socle consists of classes annihilated by every vector in V. The proof uses the established generic lower gap through degree q in dimensions N and N−1, not an assumed higher-degree concentration statement.

Two immediate consequences are

$$
\boxed{
\begin{array}{ll}
N=3q+2:&G\text{ is supported in degrees }q+1,q+2,\\
N=3q+3:&G\text{ is supported in degrees }q+1,q+2,q+3.
\end{array}}
\tag{3}
$$

Thus the actual full generic cohomology at the odd endpoint is generated in its bottom two degrees. If its lower endpoint happens to vanish, it is generated in degree q+2 alone. At the first even wall, a defect in degree q+1 requires a generator in degree q+3 by the width inequality; equation (3) shows that no still later generator is possible. This identifies the exact extra generator degree that remains to be controlled.

## Two pointwise hypotheses

The core argument applies to a fixed actual coefficient C under the following hypotheses:

$$
H_C^j=0\qquad(0\le j\le q),
\tag{4}
$$

and

$$
v:H_C^{q+1}\longrightarrow H_C^{q+2}
\quad\text{is injective for v in a nonempty Zariski-open subset of V.}
\tag{5}
$$

We also assume $N>2q-1$, so that a form of the largest degree used below cannot be a top exterior form.

Condition (4) has two specific consequences that will be used repeatedly:

$$
C:\Lambda^jV\longrightarrow\Lambda^{j+q}V
\text{ is injective for }j<q,
\qquad
\ker(C:\Lambda^qV\to\Lambda^{2q}V)=\mathbb C C.
\tag{6}
$$

The second equality includes the actual incoming scalar boundary. It must not be replaced by degree-q injectivity.

## A polynomial Koszul division identity

Choose a basis $e_i$ and dual contractions $\iota_i$. Write $v=\sum_i t_ie_i$, with independent polynomial variables $t_i$, and define

$$
D=\sum_i t_i(e_i\wedge-),
\qquad
K=\sum_i\frac{\partial}{\partial t_i}\iota_i.
$$

On polynomial degree a and exterior degree b, the elementary exterior anticommutation identities give

$$
DK+KD=(N+a-b)I.
\tag{7}
$$

Indeed, the derivative of $t_i$ contributes $\sum_i\iota_ie_i=N-b$, and moving the remaining contraction past exterior multiplication contributes the polynomial Euler operator a.

Consequently, if a polynomial form $f(v)$ has $v\wedge f(v)=0$ and $N+a-b\ne0$, then

$$
f(v)=v\wedge\frac{Kf(v)}{N+a-b}.
\tag{8}
$$

We need two cases only. A linear-in-v polynomial with exterior degree s divides as $f(v)=v\wedge z$, with z independent of v. A quadratic-in-v polynomial with exterior degree one divides as $g(v)=\lambda(v)v$, with $\lambda$ linear in v. All denominators in these uses are positive integers.

## No socle below the first critical degree

Let $[x]\in\operatorname{Soc}(H)^r$, and choose an actual cycle representative $x\in\Lambda^rV$. Since every $vx$ is a boundary, choose lifts

$$
vx=Cf(v),
\qquad
f(v)\in\Lambda^{r+1-q}V,
\tag{9}
$$

linear in v. Such a linear choice exists by choosing a linear section of the fixed multiplication map C onto its image. If $r+1-q<0$, (9) instead means $vx=0$ for every v, which forces $x=0$ because $r<N$.

Suppose first that $r\le2q-3$ and $r+1-q\ge0$. Multiplying (9) by v gives

$$
C\,v f(v)=0.
$$

The exterior degree of $vf(v)$ is $r+2-q\le q-1$, so (6) gives $vf(v)=0$. Equation (8) gives $f(v)=vz$ with a fixed $z\in\Lambda^{r-q}V$. Since q is odd,

$$
vx=Cvz=-vCz.
$$

Hence every v annihilates $x+Cz$. Its degree is r<N, so $x=-Cz$ and the cohomology class is zero.

## The principal degree-q kernel

Now let $r=2q-2$. The lifts f in (9) have exterior degree q−1. Again $Cvf(v)=0$, but now $vf(v)$ has degree q. The second part of (6) gives

$$
vf(v)=\lambda(v)C,
\tag{10}
$$

where $\lambda$ is a homogeneous quadratic polynomial in v. Multiplication by v gives $\lambda(v)vC=0$. The map $v\mapsto vC$ is injective by (6), so $\lambda$ vanishes identically. Thus $vf(v)=0$, and the same division argument shows that x is a boundary.

This step handles the unavoidable principal scalar cycle rather than assuming it absent.

## The first genuine cohomology degree

Finally let $r=2q-1$. Then f in (9) has exterior degree q, and

$$
vf(v)\in\ker(C:\Lambda^{q+1}V\to\Lambda^{2q+1}V).
$$

Its cohomology class is annihilated by v because $v^2=0$. By (5), that class is zero for v in a nonempty open subset. The class is a polynomial function of v in the fixed finite-dimensional quotient $H_C^{q+1}$, so it is zero for every v. Therefore

$$
vf(v)=Cg(v),
\tag{11}
$$

where g has exterior degree one and is homogeneous quadratic in v. The degree-one injection in (6) gives a unique g, obtained by a fixed linear inverse on the image of C, so no rational dependence on v has been introduced.

Multiply (11) by v. Injection of C in exterior degree two gives

$$
vg(v)=0.
$$

The quadratic case of (8) gives $g(v)=\lambda(v)v$ with $\lambda$ linear. Using oddness of q, equation (11) becomes

$$
v\bigl(f(v)+\lambda(v)C\bigr)=0.
$$

The corrected lift $f'(v)=f(v)+\lambda(v)C$ remains linear in v, and $Cf'(v)=Cf(v)$ because $C^2=0$. The linear case of (8) gives $f'(v)=vz$ for a fixed $z\in\Lambda^{q-1}V$. Returning to (9) gives

$$
v(x+Cz)=0\qquad\text{for every }v.
$$

Since $2q-1<N$, this implies $x=-Cz$. Thus the socle also vanishes in degree 2q−1. This completes the pointwise proof of the first assertion in (2) under (4)--(5).

## Why the hypotheses hold generically

The inherited [degree-q theorem](../../syk-r-charge-concentration-2/work/upstream-synthesis.md#main-result) gives (4) for full generic C whenever $N>3q$. To obtain (5), fix a nonzero vector u and split

$$
V=\mathbb Cu\oplus W,
\qquad C=Y+uB,
\qquad\dim W=N-1.
$$

For generic C, Y is the full generic q-form on W. When $N\ge3q+2$, the same inherited theorem gives

$$
H_Y^j=0\qquad(0\le j\le q).
\tag{12}
$$

Use the actual $\Lambda(u)$-module formula proved in [the hyperplane note](exterior-bgg-support.md#actual-hyperplane-reduction). If $T=H_Y$ and $\beta=B\wedge(-)$ on T, then

$$
H_C\simeq\ker\beta\oplus u\operatorname{coker}\beta,
$$

and u acts by the natural map from the kernel to the cokernel. In physical degree q+1, the extra cokernel term is

$$
u\operatorname{coker}(\beta:T^1\to T^q)=0
$$

by (12). Multiplication by u sends the remaining kernel in $T^{q+1}$ to

$$
u\operatorname{coker}(\beta:T^2\to T^{q+1})
=uT^{q+1},
$$

again by (12). It is therefore injective. This uses the actual induced even multiplier, with no rank or genericity assumption on that multiplier.

The fixed u thus acts injectively for generic C. For each such fixed C, injectivity is an open rank condition on v and holds at u; it holds on a nonempty open subset of V. Intersecting with the generic lower-gap open gives both (4) and (5) simultaneously. No assertion about all quotient directions is needed.

## Generator consequence

The perfect top-wedge pairing is compatible with the exterior action. It identifies the socle with the dual minimal-generator quotient:

$$
\operatorname{Soc}(H)^r
\simeq
\bigl(H^{N-r}/V H^{N-r-1}\bigr)^*
=(G^{N-r})^*.
\tag{13}
$$

Thus absence of socle in degrees below 2q gives $G^d=0$ for $d>N-2q$. Combined with the inherited lower gap $H^j=0$ for $j\le q$, this proves (2)--(3).

The socle proof did not need the separate inherited identity $E^{\ge q}H=0$. That identity becomes useful when comparing (3) with [the generator-width inequality](generation-width-bound.md). At $N=3q+3$, if $H^{q+1}\ne0$, that inequality requires a generator of degree at least q+3. The new upper bound fixes its degree exactly:

$$
\boxed{
N=3q+3,\ H^{q+1}\ne0
\quad\Longrightarrow\quad
G^{q+3}\ne0,
\quad\text{with }G^d=0\text{ for }d>q+3.
}
\tag{14}
$$

Vanishing of $G^{q+3}$ would therefore suffice for first-wall concentration. Its nonvanishing alone would not refute RC, because when the actual bottom is q+2, generators in q+3 are still permitted. The obstruction is the simultaneous presence of the bottom defect and this extra generator degree.

The corresponding resolution and full-derived descriptions are developed in [the exterior resolution note](generic-generator-resolution.md) and [the generator BGG note](generic-generator-bgg.md). They retain the common coefficient C. No theorem eliminating the remaining degree q+3 has been obtained here, and the bound $N-2q$ does not by itself give the required moving bottom-two-degree bound for larger N.
