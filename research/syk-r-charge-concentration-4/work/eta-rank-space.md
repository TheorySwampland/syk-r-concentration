# What minimum coefficient rank gives the eta incidence

Date: 2026-11-01. Status: the abstract fiber bound and explicit obstruction below are proved by the displayed arguments; independent review is pending. The completed [actual-net rank-two exclusion](positive-label-rank-two.md#combined-raw-source-rank-floor) supplies the actual minimum-rank input. This note neither asserts a new actual raw source nor proves or refutes RC.

The accepted incidence interface is [the coefficient-span note](../../syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md), with its [full spectator shadow](../../syk-r-charge-concentration-3/work/eta-fourth-shadow.md). Write

$$
A=\Lambda^2U,\quad a=\binom q2,\quad
B=\Lambda^{q-1}Z,\quad b=\binom{2q+2}{q-1},\quad
W=Z\oplus\mathbb Cz.
\tag{1}
$$

The actual raw kernel is a linear subspace $X_\Omega\subset A\otimes B$. For a tensor $x$, its coefficient span is $S_x=\operatorname{im}(A^*\xrightarrow{x}B)$. For every odd $q\ge9$, the cited same-net theorem gives, on one nonempty actual-net open,

$$
0\ne x\in X_\Omega\quad\Longrightarrow\quad\dim S_x\ge3.
\tag{2}
$$

The following conclusions use only (2). They separate those conclusions from information still needed about the actual compound equation.

## Sharp fiber bound

Let $X\subset A\otimes B$ be any linear subspace satisfying (2), and let $S\subset B$ have dimension $t\ge3$. Put

$$
F_S=X\cap(A\otimes S),\qquad f_S=\dim F_S.
$$

**Theorem.**

$$
\boxed{f_S\le(a-2)(t-2).}
\tag{3}
$$

Indeed, the projective variety of rank-at-most-two tensors in $\mathbb P(A\otimes S)$ has dimension $2(a+t-2)-1$ and codimension $(a-2)(t-2)$. By (2), its intersection with $\mathbb P(F_S)$ is empty. The projective dimension inequality therefore gives (3).

The bound is sharp as a statement about abstract linear spaces: a general vector subspace of dimension $(a-2)(t-2)$ is disjoint from the rank-at-most-two projective variety. It has tensors of rank $t$ when $t\le a$, since the additional condition of lying entirely in the proper rank-at-most-$(t-1)$ variety is not satisfied by a general subspace.

For $t=3$ this says

$$
\boxed{f_S\le a-2.}
\tag{4}
$$

There is also an explicit equality model. Identify $A$ with polynomials of degree at most $a-1$, choose a basis $s_0,s_1,s_2$ of $S$, and take the tensors

$$
f\otimes s_0+zf\otimes s_1+z^2f\otimes s_2,
\qquad \deg f\le a-3.
\tag{5}
$$

Every nonzero tensor has rank three, because $f,zf,z^2f$ are linearly independent in the polynomial domain. The space has dimension $a-2$.

## Direction of the span-image inequality

Let $Y_t\subset\mathbb P(X)$ be a rank-$t$ stratum on which $f_S$ is constant, and let $\Sigma_t$ be its coefficient-span image. The fiber over $S$ is an open subset of $\mathbb P(F_S)$, provided the whole fiber component under consideration consists of spanning tensors. On the corresponding constructible stratum the exact dimension formula is

$$
\dim\Sigma_t=\dim Y_t-f_S+1.
\tag{6}
$$

Thus (3) implies

$$
\boxed{\dim\Sigma_t\ge\dim Y_t-(a-2)(t-2)+1.}
\tag{7}
$$

This is a lower bound on the span-image dimension. It does not supply the upper bound required in the eta criterion. Using (3) as a dimension saving in the opposite direction would be incorrect.

For a full irreducible rank-$t$ stratum one may stratify by $f_S$ first and apply (6) to a dense stratum; the same observation then applies to its generic fiber. Nothing here replaces the actual stratum by the ambient determinantal variety.

## A rank-three space with an unavoidable eta kernel

The absence of rank-one and rank-two tensors alone is insufficient even for generic eta injection. The following explicit model uses exactly the exterior coefficient space (1), although it is not claimed to be the kernel of any actual ternary net.

Choose a three-dimensional subspace $A_0=\langle e_0,e_1,e_2\rangle\subset A$ and an arbitrary linear identification

$$
B\cong\mathbb C[z]_{\le b-1}.
$$

Define the linear space

$$
X^{\rm model}=
\left\{e_0\otimes f+e_1\otimes zf+e_2\otimes z^2f:
f\in\mathbb C[z]_{\le b-3}\right\}.
\tag{8}
$$

There is no truncation in this formula: $z^2f$ has degree at most $b-1$. Every nonzero tensor has rank exactly three and

$$
\dim X^{\rm model}=b-2.
\tag{9}
$$

Its coefficient span is $S_f=f\langle1,z,z^2\rangle$. If $S_f=S_g$, the greatest common divisor of all polynomials in that space is both $f$ and $g$, up to a nonzero scalar. Hence the projective parameter $[f]$ is determined by $S_f$. The map

$$
\mathbb P^{b-3}\longrightarrow\operatorname{Gr}(3,B),\qquad
[f]\longmapsto S_f
$$

is a morphism, since the tensor has rank three everywhere, and it has zero-dimensional fibers. Its closed image consequently has dimension

$$
\boxed{\dim\Sigma_3^{\rm model}=b-3.}
\tag{10}
$$

Now use the actual eta multiplication, with no change to the exterior multiplication on $B$. For any $\eta\in\Lambda^qW$, its restriction to (8) has target

$$
A_0\otimes\Lambda^{2q-1}W,
\qquad
\dim\bigl(A_0\otimes\Lambda^{2q-1}W\bigr)
=3D_q,
\quad D_q=\binom{2q+3}{4}.
\tag{11}
$$

Therefore

$$
\dim\ker(\eta\wedge-\mid X^{\rm model})
\ge b-2-3D_q.
\tag{12}
$$

This lower bound is strictly positive uniformly for $q\ge9$. To see this without parameter enumeration, put $n=2q+2\ge20$. The binomial sequence is increasing up to its middle, so

$$
b=\binom n{q-1}\ge\binom n6.
$$

Moreover

$$
\frac{\binom n6}{\binom{n+1}4}
=\frac{(n-3)(n-4)(n-5)}{30(n+1)}
\ge\frac{17\cdot16}{30}\frac{15}{21}
=\frac{136}{21}>6.
\tag{13}
$$

Hence $b-2-3D_q>3D_q-2>0$. Combining (2), (8), and (12) gives a precise no-go statement:

$$
\boxed{
\text{An abstract subspace of the actual ambient tensor space can have}
\newline
\text{minimum coefficient rank three and a nonzero eta kernel for every eta.}}
\tag{14}
$$

All its nonzero eta-kernel tensors still have coefficient rank three. In particular, the generic-eta exclusions of decomposable coefficients, small exterior support, and small Grassmann border rank do not resolve this model: those exclusions simply constrain the coefficients of the unavoidable surviving tensors. They cannot remove a kernel forced by (12).

For each span $S_f$, the exact eta evaluation rank satisfies $R(S_f)\le3D_q$. Since (10) is larger than this bound, some full-dimensional constant-$R$ stratum violates the desired incidence inequality. Here this failure is substantive, rather than merely a weak sufficient criterion, because (12) proves failure of injection directly.

## Scope of the obstruction

The model is not asserted to satisfy $\Lambda^2\Omega x=0$ for an actual net. It also does not claim the previously established body-shadow constraints. Its purpose is to show that those actual equations must still be used after coefficient ranks one and two have been eliminated. It rules out deriving the needed image-dimension bound from minimum coefficient rank alone.

The same construction works at any prescribed rank $r$: use the rows $f,zf,\ldots,z^{r-1}f$ with $\deg f\le b-r$. Then every nonzero tensor has rank $r$, the source dimension is $b-r+1$, and the coefficient-span image has dimension $b-r$. Thus merely raising a fixed minimum coefficient rank cannot bound that image by a polynomial-sized eta target as the ambient exterior space grows.

## Data that would advance the actual incidence

The rank-two exclusion removes the actual strata $\Sigma_1$ and $\Sigma_2$ and allows the existing sharp spectator budget to start at $t=3$. For the remaining actual strata, the accepted sufficient condition is still

$$
\dim\Sigma_{t,r}(\Omega)<r,
\qquad
r=\dim(S\wedge\Lambda^4Z)+\dim(S\wedge\Lambda^3Z).
\tag{15}
$$

An advance requires data such as an upper bound on the actual rank-$t$ source stratum, a lower bound on its actual span-map fiber, or an actual equation excluding the low-shadow coefficient spaces. Equation (3) supplies the opposite fiber bound. A complete bound on $\dim X_\Omega$ below the existing eta budget would also suffice, but is not supplied by (2).

For a fixed actual span $S$, the relevant fiber can be computed from the restricted same-net map

$$
A\otimes S\xrightarrow{\ \Lambda^2\Omega\ }
A^*\otimes(S_2S).
\tag{16}
$$

The source-span condition, the body multiplication relations in $S_2S$, and the response equations all remain correlated in (16). A bound for this map together with a bound on the allowed moving spaces $S$ would address (15). Replacing its coefficients by independent quadratic matrices would not provide that information for the actual net.
