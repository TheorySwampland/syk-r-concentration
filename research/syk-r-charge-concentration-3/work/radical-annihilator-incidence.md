# Incidence for the exact linear annihilator

Date: 2026-10-28. Status: the quotient-stratum reduction and residual two-form bounds below are proved. They give a further uniform cubic repair criterion. They do not bound every special quotient stratum or prove the all-dimensional column assertion. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The [lower-gap factor theorem](radical-action-stratum.md#the-lowest-degree-factor-theorem) is reused at its saved status; that note is not modified. All quotient coefficients below are actual restrictions of the same ambient coefficient. No generic quotient RC assertion is assumed unless explicitly supplied as a separate hypothesis, and no finite-instance rank calculation is used.

## Exact quotient stratum

Let $q\ge3$ be odd, let $N=2p+q-1$, and let $C\in\Lambda^qV$ have the lower gap

$$
H_C^j=0\qquad(j<p).
$$

Put $A=H_C^p$. For a nonzero class a define

$$
L(a)=\{v\in V:va=0\text{ in cohomology}\},\qquad
\sigma_1(a)=N-\dim L(a).
$$

Fix $0\le\ell\le p$, and write

$$
r=p-\ell,\qquad m=N-\ell=p+q-1+r.
$$

The exact-annihilator stratum is

$$
\mathcal S_\ell(C)=
\{[a]\in\mathbb P(A):\dim L(a)=\ell\}.
\tag{1}
$$

For every $L\in\operatorname{Gr}(\ell,V)$, let $C_L$ be the quotient coefficient on $V/L$. The factor theorem and its iterative proof give

$$
H_{C_L}^{j}=0\quad(j<r),\qquad
\operatorname{Ann}_A(L)
\cong\det L\otimes H_{C_L}^{r}.
\tag{2}
$$

Under (2), the equality $L(a)=L$ holds exactly when the corresponding quotient class $\beta\in H_{C_L}^{r}$ has zero linear annihilator in $V/L$. The reason is the injectivity, supplied by the lower gap, of the factor map in the degree immediately above the quotient bottom: an extra vector kills a if and only if its quotient kills $\beta$.

Consequently $\mathcal S_\ell(C)$ is identified with

$$
\left\{(L,[\beta]):
L\in\operatorname{Gr}(\ell,V),\quad
[\beta]\in\mathbb P(H_{C_L}^{r}),\quad
\operatorname{Ann}_{V/L}(\beta)=0
\right\}.
\tag{3}
$$

The map is $a=(\det L)\beta$. Its inverse takes the kernel of the vector-action map of a, whose rank is constant on (1), so this is an algebraic identification on the indicated strata. In particular, different L do not supply multiple parameterizations of one class in the exact-annihilator stratum.

For $r\ge q$, the quotient in (3) is essential: $\beta$ is a cohomology class modulo $C_L\Lambda^{r-q}(V/L)$, not a uniquely defined exterior form. Counting all cycle representatives without dividing by this boundary fiber would overcount the stratum.

## A dimension bound retaining special quotient coefficients

Stratify the affine quotient coefficient space $\Lambda^q\mathbb C^m$ into finitely many invariant locally closed strata T on which all relevant cohomology ranks are constant. Retain only strata with the lower gap below r and with a nonempty locus of classes in $\mathbb P(H^r)$ having zero linear annihilator. Refining the strata if necessary, the relevant cohomology groups are vector bundles and this class locus is open in their projectivization.

For such a stratum, write

$$
c_T=\operatorname{codim}_{\Lambda^q\mathbb C^m}T,
\qquad h_T=\dim H_{C'}^r\quad(C'\in T).
$$

**Proposition.** For generic ambient C, the part of (3) whose quotient coefficient belongs to T has dimension at most

$$
\boxed{\ell m-c_T+h_T-1.}
\tag{4}
$$

If the right side is negative, that part is empty for generic C. If the associated universal incidence does not dominate the ambient coefficient space, it is also empty for generic C, even when the displayed upper bound is nonnegative.

**Proof.** The Grassmannian contributes $\ell m$ parameters. For a fixed L, the restriction map

$$
\Lambda^qV\longrightarrow\Lambda^q(V/L)
$$

is surjective, so requiring its image to lie in T imposes exactly $c_T$ conditions in the dimension count. The projective cohomology fiber has dimension $h_T-1$, and the zero-linear-annihilator condition is an open restriction. Thus the universal incidence has dimension at most

$$
\dim\Lambda^qV+\ell m-c_T+h_T-1.
$$

The generic fiber-dimension theorem gives (4) for every dominant component. Nondominant components disappear on a nonempty ambient open. There are finitely many strata and components, so these opens can be intersected. Any nonempty ambient RC open can be intersected with this resulting full-coefficient open. $\square$

The reduction does not identify the codimensions $c_T$ with generic determinantal codimensions. The multiplication matrices are those of the actual quotient coefficient, and special coefficient strata can have unexpectedly large cohomology fibers. Both terms in $-c_T+h_T-1$ must therefore be retained.

If generic RC is separately known in quotient dimension m and $\ell\ge2$, then the quotient generic bottom window begins strictly above r: the difference is $\lfloor\ell/2\rfloor$. Hence the generic coefficient stratum contributes no classes to (3). This removes the codimension-zero stratum only. It does not remove special quotient strata, nor show that a generic ambient coefficient avoids them as L varies.

For $\ell=1$, the quotient degree r is the permitted odd endpoint. Even a generic quotient RC theorem does not force its cohomology to vanish. Moreover, a nonzero endpoint cohomology space need not contain a class with zero linear annihilator. The open restriction in (3) must still be imposed.

## An explicit bound for arbitrary residual degree

There is a coarse numerical version of (4) which does not require knowing the quotient coefficient strata. Put $t=N-p=m-r$ and define

$$
b_{m,q,r}=\sum_{j\ge1}(-1)^{j-1}\binom m{r-jq}.
\tag{4a}
$$

Only nonnegative lower arguments contribute. On the quotient lower-gap locus, this is exactly the rank of the incoming boundary map $C_L:\Lambda^{r-q}(V/L)\to\Lambda^r(V/L)$. Indeed exactness in every source degree below r gives the recursion $\operatorname{rank}(C_L|_{E_j})=\binom mj-\operatorname{rank}(C_L|_{E_{j-q}})$.

**Proposition.** On a nonempty full-coefficient open, for every $\ell=p-r$ one has

$$
\boxed{
\dim\mathcal S_\ell(C)
\le\ell m+\binom mr-1-b_{m,q,r}-\binom tq.}
\tag{4b}
$$

A negative right side again means that the stratum is empty. This is an upper bound rather than a claim of dominance or an expected dimension.

**Proof.** For every nonzero $\eta\in\Lambda^r\mathbb C^m$,

$$
\operatorname{rank}(\eta:\Lambda^q\mathbb C^m\to\Lambda^{q+r}\mathbb C^m)
\ge\binom{m-r}{q}=\binom tq.
\tag{4c}
$$

Choose an r-dimensional coordinate space on which the coefficient of $\eta$ is nonzero and a complementary t-dimensional space. Multiplication by $\eta$ on the q-forms of the latter space is injective after projection to the component with full degree r in the first space. This proves (4c).

The incidence of pairs $(C_L,[\eta])$ satisfying $C_L\eta=0$ therefore has dimension at most

$$
\binom mr-1+\binom mq-\binom tq.
$$

Restrict to the quotient lower-gap locus and nonboundary cycles whose cohomology classes have zero linear annihilator. Passing from projective cycle representatives to projective cohomology classes has fibers of dimension exactly $b_{m,q,r}$: over a cohomology line, its projective preimage is the projective span with the boundary space, with that boundary projective space removed. Both the cycle and the zero-linear-annihilator condition depend only on the class, so the whole fiber remains. Subtract this fiber dimension, add the Grassmannian dimension $\ell m$, and lift $C_L$ to C as in the proof of (4). The generic fiber-dimension bound gives (4b). $\square$

For $0\le r<q$ the boundary correction is zero. Since $m=p+q-1+r$, an explicit sufficient condition for absence of this stratum is

$$
\binom{p+q-1}{q}
>
(p-r)(p+q-1+r)+\binom{p+q-1+r}{r}-1.
\tag{4d}
$$

For each fixed odd q, this inequality holds for all sufficiently large p, simultaneously for every $0\le r<q$: its left side has degree q in p, while the right side has degree at most $\max(2,q-1)<q$. Thus, on the resulting generic open and for these p,

$$
\dim L(a)\le p-q,
\qquad
\sigma_1(a)\ge p+2q-1
\quad(0\ne a\in A).
\tag{4e}
$$

Equation (4d), rather than an unspecified genericity assumption on quotients, is the precise sufficient inequality. The bound loses force at residual degree r at least q. This is also where nontrivial cycle classes require separating the boundary contribution from additional syzygies.

## The residual two-form incidence

The case $r=2$, equivalently $\ell=p-2$, allows an explicit uniform bound without knowing the quotient generic RC locus. Assume $p\ge2$, and put

$$
m=p+q+1,\qquad \ell=p-2.
$$

There are no incoming boundaries in degree two. Thus $\beta$ in (3) is a nonzero literal two-form $\eta$ satisfying

$$
C_L\eta=0,
\qquad \operatorname{Ann}_{V/L}([\eta])=0.
\tag{5}
$$

Write the rank of $\eta$ as $2s$. A two-form of rank two has a nonzero literal linear annihilator, so (5) requires $s\ge2$. The lower gap for $C_L$ includes $H_{C_L}^0=0$, hence $C_L\ne0$.

Choose the support decomposition $V/L=U\oplus Z$, where $\dim U=2s$ and $\eta|_U$ is symplectic. Symplectic Lefschetz theory computes the kernel dimension of multiplication by $\eta$ on q-forms as

$$
\kappa_{q,s}(m)
=\sum_{a=0}^{\min(q,2s)}
\binom{m-2s}{q-a}
\max\left\{0,\binom{2s}{a}-\binom{2s}{a+2}\right\}.
\tag{6}
$$

Binomial coefficients outside their usual range are zero. In each summand the multiplication map on $\Lambda^aU$ has maximal rank by symplectic Lefschetz theory. If $s>q$, every summand in (6) is zero, since the map is injective in all source degrees at most q. Therefore the nonzero quotient coefficient in (5) requires

$$
2\le s\le\min(q,\lfloor m/2\rfloor).
\tag{7}
$$

The projective stratum of rank-$2s$ two-forms on an m-dimensional space has dimension

$$
d_s(m)=2s(m-2s)+\binom{2s}{2}-1
=2sm-2s^2-s-1.
\tag{8}
$$

Indeed one chooses the support U and then a nondegenerate two-form on U up to scalar. Over this orbit, the coefficients $C_L$ satisfying (5)'s cycle equation form a vector bundle of rank $\kappa_{q,s}(m)$. Dropping the other open conditions only enlarges the incidence.

**Theorem.** For generic ambient C with the lower gap,

$$
\boxed{
\dim\mathcal S_{p-2}(C)
\le
\max_{2\le s\le\min(q,\lfloor m/2\rfloor)}
\left[(p-2)m+d_s(m)+\kappa_{q,s}(m)-\binom mq\right].}
\tag{9}
$$

If every term is negative, the stratum is empty. As in (4), nondominant components are discarded rather than presumed to occur.

**Proof.** For each s, add the Grassmannian dimension $(p-2)m$ to the quotient incidence dimension $d_s(m)+\kappa_{q,s}(m)$. Lifting a quotient coefficient to C adds $\dim\Lambda^qV-\binom mq$ free parameters. The generic fiber over C therefore has the upper bound in (9). The exact parameterization (3), and the absence of degree-two boundaries, identify every class in $\mathcal S_{p-2}(C)$ with one of these incidence points. $\square$

This argument does not assume that a generic quotient coefficient has a degree-two cycle. It bounds the special quotient coefficients which do have one, including the extra parameters of the cycle itself.

## Uniform cubic consequence

For $q=3$, only $s=2,3$ can occur in (7). Their kernel dimensions follow directly from the Lefschetz decomposition:

$$
\begin{aligned}
\kappa_{3,2}(m)&=5(m-4)+4=5m-16,\\
\kappa_{3,3}(m)&=14.
\end{aligned}
\tag{10}
$$

For rank four, the kernel consists of primitive two-forms on the four-dimensional support tensored with one spectator vector, together with its three-forms. For rank six, it consists of primitive three-forms on the six-dimensional support. These descriptions are valid for arbitrary m in the stated range.

Since $m=p+4$, the two bounds in (9) become

$$
\begin{aligned}
\Delta_2(p)&=p^2+11p+1-\binom{p+4}{3},\\
\Delta_3(p)&=p^2+8p+8-\binom{p+4}{3}.
\end{aligned}
\tag{11}
$$

For $p\ge3$, the first is larger, with difference $3p-7>0$. Thus

$$
\boxed{
\dim\{[a]\in\mathbb P(A):\sigma_1(a)=p+4\}
\le\Delta_2(p)
=\frac{-p^3-3p^2+40p-18}{6}.}
\tag{12}
$$

For every $p\ge4$, $\Delta_2(p)<p+4$. To verify this uniformly, the difference inequality is equivalent to

$$
p^3+3p^2-34p+42>0;
$$

its value at p=4 is positive and its derivative is positive for real $p\ge4$. Also $\Delta_2(p)<0$ for every $p\ge5$, since the numerator is negative at p=5 and decreases thereafter. Thus the rank-$p+4$ action stratum is absent generically when $p\ge5$.

The saved factor theorem already gives the following other facts for this same cubic family:

* $\sigma_1(a)\ge t=p+2$ for every nonzero bottom class.
* The rank $t+1=p+3$ is impossible.
* The rank-t stratum has generic dimension at most $pt-\binom t3<t$ when $p\ge4$.

Combining these with (12), every stratum of coefficient rank below $p+5$ has dimension strictly below its coefficient rank. Every other stratum has rank at least $p+5$.

**Corollary.** Let $q=3$, $p\ge4$, and choose C in the stated generic open with its lower gap. For every fixed subspace $R\subseteq H_C^p$ with $\dim R\le p+5$, one actual generic vector D injects R:

$$
\boxed{\dim R\le p+5\quad\Longrightarrow\quad
D|_R\text{ is injective for generic }D\in V.}
\tag{13}
$$

For the application, R is the actual B radical; no condition on two-degree generation or $P_0$ is needed. For each projective rank stratum inside $\mathbb P(R)$, its dimension is less than its coefficient rank: use the global bounds for the two lowest possible ranks, and $\dim\mathbb P(R)\le p+4$ for the remaining ranks. The actual projective incidence criterion proves (13). When $p\ge6$, both the rank-$p+2$ and rank-$p+4$ strata are absent, so the stronger uniform floor $\sigma_1(a)\ge p+5$ itself holds for every nonzero bottom class on this generic open.

This is a conditional repair criterion, not a new RC dimension range: an actual B radical satisfying its size hypothesis is still required.

## What remains for arbitrary annihilator dimension

For general $r=p-\ell\ge3$, equation (4) is a complete incidence reduction, but its useful numerical inputs are not yet known. The needed quantity on every contributing quotient stratum is the cohomology-fiber excess $h_T-1-c_T$. A generic RC statement in that quotient dimension, where available, merely says that the generic stratum is absent for $\ell\ge2$; it does not bound this excess on the exceptional locus.

The residual two-form case succeeds because its rank orbits are explicit and symplectic Lefschetz theory computes the entire coefficient kernel. For higher residual degree, replacing multiplication by a form with an arbitrary maximal-rank matrix would lose exactly the special coefficient locus one must measure. Starting at $r\ge q$, one must also retain the varying boundary quotient in (3).

For cubic D, the stratum $\ell=0$ causes no nonzero-D failure at all: a class with zero linear annihilator is killed only by $D=0$. Thus an eventual incidence proof for a large R need only control its intersections with $\mathcal S_\ell(C)$ for $\ell\ge1$. A sufficient condition is

$$
\dim\bigl(\mathbb P(R)\cap\mathcal S_\ell(C)\bigr)<N-\ell
\qquad(1\le\ell\le p).
\tag{14}
$$

The reduction (4) and the explicit bound (9) supply actual inputs to (14). They do not establish it for every full B radical, and they make no claim that a positive universal incidence dimension implies dominance.
