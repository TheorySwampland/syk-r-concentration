# Derived constraint on every compound degree

Date: 2026-10-28. Status: the literal variation identities and quadratic kernel constraints below are proved for independent generic actual parameters. They do not yet establish vanishing of all compound Tor groups or an obstruction to the whole Pfaffian family.

The unit [entry](../ENTRY.md) was reread in full for this continuation. This note studies the actual module $H_\eta$ and independent two-form entries. It does not use a factorable skew matrix, a simultaneously Darboux family, finite parameter enumeration, or numerical ranks. Accepted notes are inputs rather than audit targets.

## All-degree compound target

Let $q=2h+1\ge3$, $\dim W=2q+3$, and choose full generic $\eta\in\Lambda^qW$. Let $\Omega=(\beta_{ij})$ be a $q\times q$ alternating matrix of independent generic actual two-forms. For $1\le k\le h$, put

$$
b=q+1-k,\qquad A_k=\Lambda^k\Omega.
$$

Using a fixed volume identification on the $U$ factor, the antidiagonal map is represented by the square matrix of compound entries

$$
A_k:H_\eta^b(W)^{\binom qk}
\longrightarrow H_\eta^{b+2k}(W)^{\binom qk}.
\tag{1}
$$

Its kernel is the actual Tor term
$\operatorname{Tor}_1^R(Q_k,H_\eta)_{q+1+k}$
from [the Gaussian residual](pfaffian-third-residual.md). This note does not replace that kernel by the scalar Pfaffian kernel.

The perfect top-wedge pairing identifies the dual cokernel with the kernel of the transposed action

$$
A_k^{\mathsf T}:
H_\eta^{b+1}(W)^{\binom qk}
\longrightarrow H_\eta^{b+1+2k}(W)^{\binom qk},
\tag{2}
$$

because $\dim W-(b+2k)=b+1$. With these matrix conventions,

$$
A_k^{\mathsf T}=(-1)^k A_k.
\tag{3}
$$

All statements below take place on one common constant-rank open set for the actual $\eta$ maps and the compound maps (1). No full-coefficient genericity for the resulting form on $U\oplus W$ is assumed.

## Actual cycle and primitive data

Let $a=(a_J)$ represent a class in the kernel of (1), and let $c=(c_I)$ represent a dual-cokernel class as in (2). Choose actual exterior representatives and primitives satisfying

$$
\eta a_J=0,\qquad \eta c_I=0,\qquad
A_k a=\eta\gamma,\qquad
A_k^{\mathsf T}c=\eta\delta.
\tag{4}
$$

Their exterior degrees are

$$
\deg a=b,\qquad
\deg c=b+1,\qquad
\deg\gamma=k+1,\qquad
\deg\delta=k+2.
\tag{5}
$$

The $\gamma$ primitive is unique: $k+1\le h+1$ lies below the generic bottom $h+2$, and there is no incoming $\eta$ boundary there. The $\delta$ primitive is likewise unique for $k<h$. For $k=h$, its ambiguity can lie in the lower endpoint cohomology, and it must be retained until the product argument below removes it from the stated identity.

Constant rank supplies local rational sections for these cycle classes and choices of primitives, so differentiation in independent actual parameters is legitimate.

## Literal two-form variation identity

Vary one actual two-form entry $\beta_{rs}$ in an arbitrary direction $\xi\in\Lambda^2W$, keeping $\eta$ fixed. Differentiating the kernel equation gives

$$
\dot A_k\,a+A_k\dot a=\eta\dot\gamma,
\qquad
\eta\dot a=0.
$$

Pair with $c$ in the top exterior degree. Both the right side and the term involving $A_k\dot a$ vanish, using (4). Thus
$\sum_I c_I(\dot A_k a)_I=0$ in $\Lambda^{2q+3}W$ for every $\xi$.

Since differentiation of a compound minor factors out the even variation $\xi$, nondegeneracy of the exterior pairing with all two-forms yields

$$
\boxed{
\sum_{I,J}
c_I\wedge
\left(\frac{\partial(\Lambda^k b)_{IJ}}
{\partial b_{rs}}\right)(\beta)
\wedge a_J
=0
\quad\text{in }\Lambda^{2q+1}W,
\qquad r<s.}
\tag{6}
$$

The derivative of the scalar compound is evaluated at the same actual two-forms; it is the signed sum of the relevant $(k-1)$-minors. Equation (6) retains those correlated coefficients.

For $k=1$, this is the particularly simple literal condition

$$
\boxed{c_r a_s-c_s a_r=0\quad(r<s).}
\tag{7}
$$

These equalities hold as exterior forms, not merely as zero cohomology classes. Changing either cycle representative by an $\eta$ boundary does not change the forms, since that boundary multiplies another actual $\eta$ cycle.

## Literal eta-variation identity

Now vary $\eta$ in an arbitrary direction $\xi\in\Lambda^qW$, keeping the actual two-forms fixed. Differentiation gives

$$
\eta\dot a=-\xi a,\qquad
A_k\dot a=\xi\gamma+\eta\dot\gamma.
$$

Pairing the second equation with $c$ and using the transpose primitive from (4) gives

$$
\sum_J\eta\delta_J\dot a_J
=
\sum_Ic_I\xi\gamma_I.
$$

Move $\xi$ to the left and use the first equation. Since
$\deg\delta=k+2$ and $\deg c=b+1\equiv k+1\pmod2$,
the resulting identity, valid for every $\xi$, is

$$
\boxed{
\sum_J\delta_J\wedge a_J
+(-1)^{k+1}\sum_Ic_I\wedge\gamma_I
=0
\quad\text{in }\Lambda^{q+3}W.}
\tag{8}
$$

This is a higher-dimensional exterior constraint than (6), and it explicitly retains the low-degree primitives. It is not obtained by treating cohomological relations as literal zero equations.

The endpoint ambiguity of $\delta$ does not affect (8). More generally, if $a_J$ is any generic $\eta$ cycle of degree $b$ and $\zeta$ is an $\eta$ cycle of degree $k+2$, then

$$
\boxed{\zeta a_J=0.}
\tag{9}
$$

Indeed, differentiate the equation $\eta a_J=0$ in an arbitrary $\xi$ direction and multiply by $\zeta$. The term containing $\eta\zeta$ vanishes, leaving $\zeta\xi a_J=0$ in top degree for all $\xi$. Nondegeneracy of
$\Lambda^qW\times\Lambda^{q+3}W$
proves (9). Thus replacing $\delta$ by another actual primitive leaves (8) unchanged.

## Quadratic constraint on the kernel itself

There is a canonical supply of dual-cokernel classes from any kernel class. For $w\in W$, put

$$
c_I=w a_I,\qquad
\delta_J=(-1)^{k+1}w\gamma_J.
\tag{10}
$$

Equations (3)–(4), and commutativity of the even compound entries with $w$, show that these are valid cycle and transpose-primitive data. Substituting into (8) and using
$(-1)^{b(k+1)}=1$
gives
$w\sum_Ja_J\gamma_J=0$
for every $w$. Hence

$$
\boxed{\sum_Ja_J\wedge\gamma_J=0
\quad\text{in }\Lambda^{q+2}W.}
\tag{11}
$$

Substituting (10) into (6) similarly gives

$$
\boxed{
\sum_{I,J}
a_I\wedge
\left(\frac{\partial(\Lambda^k b)_{IJ}}
{\partial b_{rs}}\right)(\beta)
\wedge a_J
=0
\quad\text{in }\Lambda^{2q}W.}
\tag{12}
$$

For $k=1$, the components $a_i$ have odd degree and (12) reduces to

$$
\boxed{a_r\wedge a_s=0\quad\text{for every }r,s.}
\tag{13}
$$

Thus any generic kernel of the actual odd two-form matrix has representatives whose entire component span is literally square-zero, and whose unique two-form repair satisfies $\sum_i a_i\gamma_i=0$. These statements are uniform in $q$ and follow from independent generic parameter variation.

The constraints hold on the entire kernel space. The unique repair $a\mapsto\gamma$ is linear, so polarization of (11) gives

$$
\sum_Ia_I\gamma'_I+\sum_Ia'_I\gamma_I=0
$$

for any two kernel vectors. Likewise, (12) has its bilinear polarized version. At $k=1$, if $\alpha=\sum_i u_i\wedge a_i$, then $\alpha$ is an even degree-$(q+1)$ form with $U$ degree one and $\alpha^2=0$ literally. It is not declared a cycle for the full Pfaffian form: the primitive repairs and all later residual equations remain to be imposed.

## Present consequence and remaining rank problem

The separate [independent incidence note](pfaffian-independent-incidence.md) proves that, for full generic $\eta$, every maximal-rank two-form acts injectively through degree $q$, and excludes rank-one source tensors for the generic odd matrix. Those results are used here without a duplicate proof.

For $k=1$, a remaining kernel must therefore have at least two independent cohomology components and satisfy all of (4), (7), (8), (11), and (13). For general $k$, the simultaneous conditions (6), (8), (11), and (12) retain the full compound and primitive structure.

Literal square-zero component spaces alone need not be impossible in the central $\eta$ degree; common-vector examples show why that condition cannot be promoted directly to vanishing. The missing input is a uniform rank or incidence theorem for the coupled cycle-and-repair system above, for all $1\le k\le h$. The derived constraints are necessary for a generic compound kernel but have not yet excluded one.

The diagonal Tor vanishing remains a sufficient route to the intended Pfaffian-family result, not an assumed necessary condition for its full corrected differential. No claim is made that a failure of diagonal injection survives the higher residual operations.
