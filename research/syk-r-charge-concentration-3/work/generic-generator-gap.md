# The exact generator gap of an actual principal complex

Date: 2026-10-28. Status: the pointwise socle bound, generic two-value law, and all-dimension equivalence below are proved; independent review is pending. They constrain the generator problem without proving generic concentration.

The unit [entry](../ENTRY.md) was read in full. The argument retains the actual principal differential and uses the inherited weighted Koszul normal form as an algebraic mechanism, with its conjugacy derived explicitly below. It does not use numerical ranks, parameter enumeration, or ordinary BGG pushforward tables.

## Pointwise theorem

Let $0\ne C\in\Lambda^qV$ have odd degree $q\ge3$, let $N=\dim V$, and write

$$
H=\operatorname{Ann}(C)/(C),
\qquad
p=\min\{j:H^j\ne0\}.
$$

Let $a$ be the largest degree of a minimal exterior-module generator of H, and put $g=a-p$. No genericity is needed for the following bounds:

$$
\boxed{
\operatorname{Soc}(H)^r=0\quad(r\le p+q-3),
\qquad
a\le N-p-q+2,
\qquad
g\le N-2p-q+2.
}
\tag{1}
$$

If, in addition, multiplication by v is injective from $H^p$ to $H^{p+1}$ for v in a nonempty open subset of V, the bounds improve to

$$
\boxed{
\operatorname{Soc}(H)^r=0\quad(r\le p+q-2),
\qquad
a\le N-p-q+1,
\qquad
g\le N-2p-q+1.
}
\tag{2}
$$

Degrees with zero exterior powers are interpreted as zero. The assertions about the socle only concern degrees below N: $H^N=0$ because $C\ne0$ makes $C:\Lambda^{N-q}V\to\Lambda^NV$ surjective.

## Actual weighted Koszul normal form

Choose a basis $e_i$ of V, its dual contractions $\iota_i$, and independent variables $t_i$. On

$$
\mathbb C[t_1,\ldots,t_N]\otimes\Lambda V
$$

put

$$
D=\sum_i t_i(e_i\wedge-),
\qquad
d=C\wedge-,
\qquad
A=\frac1q\sum_i(\iota_iC)\wedge\frac{\partial}{\partial t_i}.
\tag{3}
$$

The operator A has even parity, lowers polynomial degree by one, and raises exterior degree by q−1. The contractions $\iota_iC$ have even exterior degree, so direct differentiation and the exterior Euler identity give

$$
[A,D]=\frac1q\sum_i(\iota_iC)e_i=C=d,
\qquad [A,d]=0.
\tag{4}
$$

All exponential series terminate on each polynomial element. Therefore

$$
\boxed{e^ADe^{-A}=D+d.}
\tag{5}
$$

Give each t-variable weight q−1 and each exterior generator weight one. Both D and d raise total weight by q, while A preserves it. The ordinary polynomial Koszul complex $(\mathbb C[t]\otimes\Lambda V,D)$ has homology one copy of the residue field in exterior degree N and polynomial degree zero. Its only homology weight is N. Equation (5) consequently proves the same statement for $D+d$.

This is the actual normal form used in the inherited [quadratic transfer note](../../syk-r-charge-concentration-2/work/principal-quadratic-bgg-transfer.md#perturbed-koszul-homology). The relevant consequence here is exactness in every total weight different from N, before any cohomological transfer or discarded exterior action.

## Lifting a socle class

Let $[x]\in\operatorname{Soc}(H)^r$, with an actual cycle representative x. Since every vector times x is a C-boundary, there is an element $x_1$ of polynomial degree one and exterior degree $r-q+1$ such that

$$
Dx+dx_1=0.
\tag{6}
$$

Choose it coefficientwise by a linear inverse on the image of d. If that exterior degree is negative, (6) means $Dx=0$, and the subsequent argument starts with $x_1=0$.

Seek successively elements $x_j$ of polynomial degree j and exterior degree

$$
\deg_E x_j=r-j(q-1),
\tag{7}
$$

satisfying

$$
Dx_j+dx_{j+1}=0.
\tag{8}
$$

Every obstruction $Dx_j$ is a d-cycle, because $dD=-Dd$ and $D^2=0$. For $j\ge1$ its physical degree is

$$
r+1-j(q-1).
\tag{9}
$$

If $r\le p+q-3$, these degrees are all less than p. By definition of p, the corresponding cohomology vanishes. Thus every equation (8) can be solved coefficientwise. The exterior degrees in (7) strictly decrease, so the procedure terminates: once an obstruction has degree below q, exactness says that obstruction is zero, since there is no nonnegative incoming degree.

The finite sum

$$
\widetilde x=x+x_1+x_2+\cdots
$$

is therefore a $(D+d)$-cycle of total weight r. Since $r<N$, equation (5) makes it a boundary, say $\widetilde x=(D+d)z$, with z of weight r−q. Taking polynomial degree zero gives

$$
x=dz_0.
$$

Thus the original socle class vanishes. This proves the first assertion of (1).

For the refined endpoint $r=p+q-2$, the first obstruction $Dx_1$ has physical degree p. Its class is killed by D. At a vector v where $v:H^p\to H^{p+1}$ is injective, the evaluated class $[Dx_1](v)$ is therefore zero. It is a polynomial function of v into the fixed cohomology space $H^p$, so vanishing on a nonempty open makes it identically zero. The first obstruction can consequently be lifted, and all later obstruction degrees in (9) are strictly below p. The same finite construction proves (2).

No rational primitives in the variables t are used. At each step a fixed linear section of the actual C-multiplication map supplies polynomial primitives of the required homogeneous degree.

## Dual generator bound

Top-wedge duality identifies the socle and the minimal-generator quotient in complementary degrees:

$$
\operatorname{Soc}(H)^r
\simeq
\bigl(H^{N-r}/V H^{N-r-1}\bigr)^*.
\tag{10}
$$

The socle bounds therefore give the stated bounds on a and g in (1)--(2).

This also explains a limitation of a resolution-only shortcut. The low cohomology gap yields an upper generator gap determined by the unknown bottom p. It does not by itself bound p in terms of N and q.

## A two-value law at full generic coefficients

For the full generic coefficient, the inherited identity $\Lambda^{\ge q}V\,H=0$ and duality give the opposite inequality from [the generator-width note](generation-width-bound.md):

$$
g\ge N-2p-q+1.
$$

Combining it with (1) gives the exact two-value restriction

$$
\boxed{
g\in
\{N-2p-q+1,\ N-2p-q+2\}\cap\mathbb Z_{\ge0}.
}
\tag{11}
$$

If a generic vector acts injectively on the bottom degree, (2) strengthens this to

$$
\boxed{g=N-2p-q+1.}
\tag{12}
$$

These statements retain the actual generic exterior module. They do not follow for an arbitrary selfdual module from nilpotence alone: their upper bound uses the principal weighted Koszul normal form.

At $N\ge3q+2$, the inherited lower gap gives $p\ge q+1$. If $p\ge q+2$, equation (1) immediately gives $a\le N-2q$. If $p=q+1$, the actual hyperplane argument in [the socle note](generic-generator-socle.md#why-the-hypotheses-hold-generically) proves generic-vector injectivity on the bottom degree, and (2) gives the same conclusion. Thus this general law recovers the completed uniform upper bound $a\le N-2q$.

At the first wall $N=3q+3$, a defect has $p=q+1$, and the refined law gives

$$
g=2.
\tag{13}
$$

The extra generator is exactly two degrees above the bottom. In the concentrated case the bottom is q+2, and (11) permits only g=0 or g=1. This sharpens the signature without excluding the defective alternative.

## Relation to the full RC assertion

The bottom-two-degree target is not stronger than all-dimension RC. For each fixed odd q, the following two assertions are equivalent:

* Generic RC holds for every $N\ge q$.
* For every $N\ge q$, generic H is generated in its bottom two degrees.

The second assertion implies the first by the already proved width inequality and the input's all-dimension equivalence between RC and closed-window support.

For the converse, assume all-dimension RC, hence the generic closed window in every dimension. Put $w=N-2p$. Equation (11), together with g≥0, gives $w\ge q-2$, while the closed window gives $w\le q$.

If N is even, w is even and q is odd, so $w=q-1$. Equation (11) gives g=0 or g=1.

If N is odd and $w=q-2$, equation (11) gives g=0: the generic cohomology is generated in its single bottom degree.

The remaining case is odd N with $w=q$, so $p=(N-q)/2$ is the lower tied endpoint and is nonzero in H. Here $N\ge q+2$: at N=q the map from exterior degree zero is already injective. Fix a nonzero u and write $C=Y+uB$ on $\mathbb Cu\oplus W$. The even-dimensional quotient W has dimension N−1, and its closed window starts in degree p. Hence

$$
H_Y^j=0\qquad(j<p).
$$

In the actual hyperplane module formula, the cokernel contribution to $H_C^p$ is zero because it ends in $H_Y^{p-1}$. Multiplication by u embeds the remaining kernel into

$$
u\operatorname{coker}\bigl(B:H_Y^{p-q+1}\to H_Y^p\bigr)
=uH_Y^p.
$$

Thus a generic vector acts injectively on $H_C^p$. Equation (12) gives g=1. This proves the converse and the sharper parity-dependent statement:

$$
\boxed{
\begin{array}{ll}
N\text{ even, concentrated}:&g\in\{0,1\},\\
N\text{ odd, endpoints absent}:&g=0,\\
N\text{ odd, endpoints present}:&g=1.
\end{array}}
\tag{14}
$$

The odd endpoint case uses concentration in dimension N−1 as well as in dimension N. It must not be promoted to an implication from a single odd-dimensional nonzero-index RC statement, which leaves its tied residue unconstrained.

## Remaining generator problem

The new law explains exactly how a hypothetical generic concentration defect must appear in a minimal exterior resolution or a faithful full BGG object. Its generator gap grows almost rigidly with the distance of its bottom degree from the center, according to (11), and at the first wall the gap is exactly two.

A proof of generator width at most one is therefore a structurally different route to the same all-dimension problem, not an automatic consequence of the principal resolution or an a priori stronger theorem now known. The completed upper law leaves the unknown bottom p in its bound. Eliminating that dependence, or excluding the actual gap-two first-wall configuration, remains open.
