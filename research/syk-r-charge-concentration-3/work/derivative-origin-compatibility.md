# Polynomial realization of every generic Jacobian-annihilator value

Date: 2026-10-28. Status: complete general derivation, awaiting independent review. The [entry](../ENTRY.md) was reread in full. No finite $(q,N)$ enumeration or numerical rank certificate is used.

Every vector in a generic upper Jacobian-annihilator fiber is the value of one homogeneous polynomial section of coefficient degree at most $N\binom N2$. Thus shared mixed derivatives, Euler homogeneity, the Jacobian equations, and termination of the polynomial derivative sequence are simultaneously realizable for every generic cohomology value. These compatibility conditions alone cannot remove a putative upper defect. The result retains the principal boundary quotient and gives an explicit bounded coefficient-degree presentation in which an additional argument would have to work.

## Upper Jacobian matrix

Use the parameter range of [quadratic vector-field rigidity](vector-field-rigidity.md):

$$
q\ge7\text{ odd},\quad N\ge3q+3,
\qquad\text{or}\qquad q=5,\quad N\ge26.
\tag{1}
$$

Put $A=\Lambda^qV$, let $S=\operatorname{Sym}(A^*)$ be the coefficient ring, and let $C\in S_1\otimes\Lambda^qV$ be the universal coefficient. Set

$$
p=N-q-1,\qquad
r=N\binom N2,\qquad b=\binom N{q+1}=\dim\Lambda^pV.
$$

The actual Jacobian-annihilator matrix is

$$
\mathcal A(C):\Lambda^pV\longrightarrow
V^*\otimes\Lambda^{N-2}V,
\qquad
\alpha\longmapsto\bigl((\iota_iC)\alpha\bigr)_i.
\tag{2}
$$

Its entries are homogeneous linear functions of the full coefficient $C$. Its target has dimension $r$. Under the top-wedge pairing, its transpose is the quadratic vector-field evaluation map

$$
\operatorname{Hom}(V,\Lambda^2V)\longrightarrow\Lambda^{q+1}V,
\qquad\Theta\longmapsto\Theta(C).
$$

That map is injective on the proved nonempty open in (1). Therefore (2) has full row rank $r$ there. Its kernel is exactly

$$
Z_C=\operatorname{Ann}(J_C)_p,
\qquad J_C=(\iota_1C,\ldots,\iota_NC).
\tag{3}
$$

Every vector in (3) is a cycle, since $qC=\sum_i e_i\iota_iC$. The same rigidity theorem gives a surjection

$$
Z_C\twoheadrightarrow H_C^p.
\tag{4}
$$

We work on the intersection of the full-row-rank open with the generic cohomology stratum. No new independent check of the input rigidity theorem is made here.

## Explicit homogeneous polynomial frame

Choose $r$ pivot columns of (2), and write the resulting block decomposition

$$
\mathcal A(C)=[B(C)\ D(C)],
\qquad f(C)=\det B(C)\not\equiv0.
$$

The square block $B$ has size $r$, and $f$ is homogeneous of degree $r$. Define

$$
\boxed{
G_B(C)=
\begin{pmatrix}
-\operatorname{adj}(B(C))D(C)\\
f(C)I_{b-r}
\end{pmatrix}.}
\tag{5}
$$

Every entry of (5) is homogeneous of degree $r$, and the adjugate identity gives the literal polynomial identity

$$
\mathcal A(C)G_B(C)=0.
\tag{6}
$$

On the open $f\ne0$, the columns of $G_B$ form a basis of $Z_C$. Indeed, the lower coordinate block of (5) is $fI$, and solving $Bx+Dy=0$ gives $x=-B^{-1}Dy$. This also gives the degree-zero rational frame

$$
T_B(C)=G_B(C)/f(C)
=\begin{pmatrix}-B(C)^{-1}D(C)\\I_{b-r}\end{pmatrix}.
\tag{7}
$$

**Polynomial realization theorem.** Let $C_0$ lie in this open and let $\alpha_0\in Z_{C_0}$. There is one globally defined homogeneous polynomial section

$$
\alpha(C)\in S_r\otimes\Lambda^pV,
\qquad\mathcal A(C)\alpha(C)=0,
\qquad\alpha(C_0)=\alpha_0.
\tag{8}
$$

To prove this, take the free-column coordinates $y_0$ of $\alpha_0$ and put

$$
\alpha(C)=G_B(C)y_0/f(C_0).
$$

The denominator is a fixed nonzero complex scalar, not a coefficient-dependent rational function. Equations (6)--(7) prove (8). In particular the section is a universal polynomial cycle and satisfies the Jacobian equations literally at every coefficient, including outside the spanning open.

If $d\ge r$, choose a linear coefficient function $\ell$ with $\ell(C_0)\ne0$ and multiply (8) by $\ell(C)^{d-r}/\ell(C_0)^{d-r}$. Thus the same realization statement holds in every prescribed degree $d\ge r$. For rational homogeneous sections it holds in every integer degree: use (7) and the corresponding integral power of $\ell$ on its nonvanishing chart.

Combining with (4), the evaluation map from degree-$r$ polynomial Jacobian-annihilator sections onto $H_{C_0}^p$ is surjective. Consequently, a nonzero generic upper class always has a polynomial Jacobian-annihilator representative of coefficient degree at most

$$
\boxed{r=N\binom N2.}
\tag{9}
$$

No assertion is made that all such sections are nonboundary, or that a rational boundary primitive can be chosen polynomially with degree $r-1$.

## Shared derivative and Euler equation

For a homogeneous section of degree $d$, use constant coefficient directions $D_1,\ldots,D_k\in A$ and write

$$
\alpha_{D_1\ldots D_k}
=\partial_{D_1}\cdots\partial_{D_k}\alpha.
$$

These are one shared family of symmetric tensors, rather than independent first-order correction choices. Because (2) is linear in $C$, differentiating its identity gives

$$
\boxed{
\mathcal A(C)\alpha_{D_1\ldots D_k}
=-\sum_{j=1}^k\mathcal A(D_j)
\alpha_{D_1\ldots\widehat D_j\ldots D_k}.}
\tag{10}
$$

Likewise the actual cycle identity gives

$$
\boxed{
C\alpha_{D_1\ldots D_k}
=-\sum_{j=1}^kD_j
\alpha_{D_1\ldots\widehat D_j\ldots D_k}.}
\tag{11}
$$

At a fixed coefficient $C_0$, Euler homogeneity is the simultaneous radial constraint

$$
\boxed{
\alpha_{C_0,D_1\ldots D_k}(C_0)
=(d-k)\alpha_{D_1\ldots D_k}(C_0).}
\tag{12}
$$

Finally,

$$
\alpha_{D_1\ldots D_k}=0\qquad(k>d).
\tag{13}
$$

The polynomial frame (5) satisfies (10)--(13) at every order. In particular it realizes both the terminal equations at order $d+1$ and the lower-order compatibility conditions; it is not merely a formal solution through a chosen finite order.

## Principal boundary quotient

Suppose two such cycle families differ by an actual boundary

$$
\alpha'(C)-\alpha(C)=C\beta(C),
\qquad\deg_E\beta=p-q.
$$

Their shared derivative tensors differ by the exact formula

$$
\boxed{
\alpha'_{D_1\ldots D_k}-\alpha_{D_1\ldots D_k}
=C\beta_{D_1\ldots D_k}
+\sum_{j=1}^kD_j
\beta_{D_1\ldots\widehat D_j\ldots D_k}.}
\tag{14}
$$

If both representatives belong to the Jacobian annihilator, the boundary family is also required to satisfy $\mathcal A(C)(C\beta)=0$. Formula (14) does not discard this requirement. If the families are homogeneous of degree $d$, the primitive $\beta$ has homogeneous degree $d-1$, with coefficient denominators allowed when working over the generic fraction field.

At first order, modulo $C$, the change is $D\mapsto D\beta$. It is the restriction of the exterior derivation

$$
\Theta_\beta(v)=\frac{(-1)^{p-q}}q\beta v.
\tag{15}
$$

Indeed Euler-type vector fields act on a $q$-form as $q$ times left multiplication by their coefficient, and $D\beta=(-1)^{p-q}\beta D$. Thus (14) agrees with the actual quotient-lifting boundary identification in [quotient-derivation.md](quotient-derivation.md), rather than replacing that quotient by an independent derivative space.

Evaluation at $C_0$ of the actual polynomial families (8), followed by the boundary quotient, remains surjective by (4). Passing to the equivalence (14) cannot turn this surjection into a proper restriction on the zeroth cohomology value.

## No obstruction from unrestricted finite coefficient jets

Fix a generic $C_0$ and $d\ge r$. Consider any finite-order test whose variables are the zeroth value and a shared family of coefficient derivatives, and whose conditions are necessary for a homogeneous degree-$d$ polynomial Jacobian-annihilator section. Include the principal boundary identifications (14) if the test is stated on cohomology.

Then every element of $H_{C_0}^p$ passes the test: choose a representative in $Z_{C_0}$ by (4), extend it by (8), and take its actual derivatives. This applies in particular to tests using any combination of (10), (11), (12), symmetry of mixed derivatives, and termination (13).

The statement is stronger than solvability of each separate constant-rank tangent equation. The same one polynomial family supplies all orders and all directions, with a fixed global degree. Hence eliminating these higher jet variables cannot produce a nonzero obstruction on a generic zeroth class. For rational homogeneous families, the same conclusion holds at every integral degree.

This does not exclude proving that $Z_C$ is contained in the principal boundary space, or finding a new constraint at an independently controlled polynomial degree below $r$. Those are additional algebraic requirements. It excludes treating shared coefficient differentiability or Euler compatibility, by themselves, as an extra generic restriction beyond membership in the actual kernel.

## Degree bound and remaining requirement

The bound $r$ is optimal for general full-row-rank homogeneous linear matrices. For arbitrary $r\ge1$, the $r\times(r+1)$ matrix with $x$ on the diagonal and $y$ on the next diagonal has polynomial kernel generated by

$$
\bigl((-y)^r,\ x(-y)^{r-1},\ \ldots,\ x^r\bigr).
$$

Its first nonzero homogeneous polynomial kernel has degree $r$. This uniform matrix family is only a sharpness statement for the abstract polynomial-frame lemma; it is not a physical exterior instance and gives no lower bound for the actual Jacobian matrix.

For the actual model, (5) gives a concrete bounded presentation: on each nonempty pivot chart, the $b-r$ displayed polynomial cycles span every generic upper class. Proving that their images are zero in localized cohomology would close that upper degree. The original principal quotient and any required coefficient denominators remain part of this requirement.

At $N=3q+3$, this is the upper group dual to the first missing $H_C^{q+1}$. The exact canonical obstruction pairing from [quotient-derivation.md](quotient-derivation.md) still applies to any nonzero degree-$r$ class; the realization theorem does not cancel it. The current contribution is the polynomial realization bound and the resulting precise limitation of coefficient-jet compatibility. No new complete RC range is claimed.
