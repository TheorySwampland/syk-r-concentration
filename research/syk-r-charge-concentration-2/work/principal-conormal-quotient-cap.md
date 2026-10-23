# Principal conormal restriction cap

Date: 2026-10-23. Status: uniform theoretical deduction, awaiting review. The unit entry was reread in full. No finite exterior instance, numerical rank calculation, or parameter enumeration was used.

The principal-annihilator relation improves the [conormal shadow cap](conormal-shadow-cap.md) beyond its abstract $1/9$ barrier. For every odd $q\ge51$, there is a nonempty full coefficient open on dimension $3q+3$ such that every moving two-plane quotient satisfies

$$
\boxed{\qquad
\dim\operatorname{Ann}(C\bmod U)^q
<\frac1{27}\binom{3q+1}{q}.
\qquad}
\tag{1}
$$

The asymptotic constant can be decreased further by the implicit inequality below. The argument uses the existing good three-plane quotient from the [restriction-core theorem](restriction-core-quotient-cap.md#uniform-quotient-cap); it does not need the unspecified sufficiently-large-$q$ threshold in the stronger four-plane theorem. No new RC vanishing is claimed.

## Principal restriction

Let $q\ge5$ be odd and set

$$
n=3q+1,\qquad M=\binom nq,\qquad B=\binom n{q+1}.
$$

For $\beta\in\Lambda^qT$, with $\dim T=n$, write

$$
K=\operatorname{Ann}(\beta)^q,\qquad
A=\operatorname{Ann}(\beta)^{q+1},\qquad
k=\dim K,\qquad c=\dim(KA).
$$

Duality gives $\dim A=B-M+k$. Suppose $L\subset T$ has dimension $t$ and that, on $Q=T/L$, the projected coefficient $\gamma$ injects in every degree from zero through $q-1$. When $\dim Q\ge q-1$, injection in degree $q-1$ alone implies these lower injections. Put

$$
m=n-t,\qquad
d_t=\dim\operatorname{Ann}(\gamma)^q,\qquad
K'=\pi_L(K),\qquad A'=\pi_L(A).
$$

The actual restrictions satisfy

$$
\boxed{\qquad
\dim K'=k,\qquad
\dim A'\ge B-M+k-t d_t,\qquad
\dim(K'A')\le c.
\qquad}
\tag{2}
$$

For the first assertion, a nonzero cycle in the kernel of restriction would have a least positive $L$-degree $j$. Its leading coefficient in $\Lambda^jL\otimes\Lambda^{q-j}Q$ is annihilated by $\gamma$. Injection in degree $q-j\le q-1$ rules this out.

For the second assertion, filter $\ker(A\to A')$ by $L$-degree. Its degree-one leading term belongs to

$$
L\otimes\operatorname{Ann}(\gamma)^q.
$$

The map taking this leading term is injective on the restriction kernel: if it vanishes, the least $L$-degree is at least two, giving a nonzero $\gamma$-cycle in degree at most $q-1$, again impossible. Hence the restriction kernel has dimension at most $t d_t$. The product assertion follows because restriction is an algebra homomorphism.

This filtration estimate retains both annihilator degrees of the same coefficient. Avoidance of two-factor ideals alone would give the first assertion but not the bound on the restriction kernel of $A$. The proof of (2) applies for any $t$ with the stated gap; in the current dimensions, the source-target dimension comparison in degree $q-1$ requires $t\le3$.

For $t=2,3$, duality and the lower gap also give the exact formula

$$
d_t=\binom{n-t}{q}-\binom{n-t}{q+1-t}.
\tag{3}
$$

Indeed the degree-$q$ multiplication map is dual to the degree-$(n-t-2q)=(q+1-t)$ map, which is injective for $t=2,3$. At $t=1$, this dual degree is $q$, so no analogous value of $d_1$ follows from the lower gap alone. Formula (2) still holds with the actual $d_1$.

## Restricted shadow inequality

Define

$$
D_t=\binom m{q+1}-B+M+t d_t,
\qquad R_q=\binom{2q+1}{q}.
$$

The same common initial-monomial argument as in the [shadow note](conormal-shadow-cap.md#product-and-shadow-inequality) now applies on $Q$ and yields

$$
\boxed{\quad
k+\operatorname{KK}_{m-q,q+1}
\bigl(\max\{0,k-cR_q\}\bigr)\le D_t.
\quad}
\tag{4}
$$

Indeed, there are at most $c$ distinct degree-$(2q+1)$ leading supports of products of $K'$ and $A'$. Removing from the leading family of $K'$ every $q$-set contained in one such support removes at most $cR_q$ sets. The remaining family is cross-intersecting with the entire leading family of $A'$. The $(q+1)$-shadow of its complements therefore has size at most

$$
\binom m{q+1}-\dim A'\le D_t-k.
$$

Kruskal–Katona proves (4). The principal filtration is applied before degeneration; no quotient-gap property is asserted for the initial spaces.

For $t=3$, one has $m=3q-2$ and

$$
d_3=\binom{3q-2}{q}-\binom{3q-2}{q-2}
=\binom{3q-1}{q-1}.
$$

Consequently

$$
\boxed{\qquad
\frac{D_3}{M}
=\frac{7q^2-2q+1}{3(3q-1)(3q+1)}.
\qquad}
\tag{5}
$$

For comparison, the same calculation with $t=2$ gives

$$
D_2=\binom{3q-1}{q}-\binom{3q-1}{q-1}
+\binom{3q-1}{q-2}.
$$

Both improve the unrestricted right side $M$ in the original shadow inequality.

## Uniform explicit bound

In the three-plane case set

$$
k_0=\binom{3q-4}{q-2}
=\binom{m-2}{m-q},
\qquad S=\binom{3q-4}{q+1}.
$$

The exact one-term Kruskal–Katona value at $k_0$ is $S$. Direct binomial simplification gives

$$
\frac{k_0+S-D_3}{M}
=
\frac{(q-1)(3q^3-70q^2+q+14)}
{3(q+1)(3q-2)(3q-1)(3q+1)}
>0\qquad(q\ge25).
\tag{6}
$$

The positivity follows from $3q-70>0$. If $k-cR_q\ge k_0$, equation (4) would give $k\le D_3-S<k_0$, a contradiction. Therefore

$$
\boxed{\qquad k<k_0+cR_q\qquad(q\ge25).\qquad}
\tag{7}
$$

Now suppose $c\le2n$. The exact difference

$$
\frac1{27}-\frac{k_0}{M}
=
\frac{3q^3-18q^2+3q+2}
{27(3q-2)(3q-1)(3q+1)}
>\frac2{729}\qquad(q\ge25)
\tag{8}
$$

follows because the numerator exceeds $2q^3$ and the denominator is smaller than $729q^3$. Meanwhile,

$$
\frac{cR_q}{M}
\le2(3q+1)\left(\frac34\right)^q
<\frac1{1000}\qquad(q\ge50).
\tag{9}
$$

For the last inequality, $(3/4)^{10}<1/16$ implies the bound at the interval endpoint, since $302/16^5<1/1000$. The displayed sequence is decreasing for $q\ge50$. These are scalar inequalities on the full parameter interval, not exterior-instance computations. Equations (7)–(9) prove $k<M/27$ for odd $q\ge51$.

To obtain (1), intersect the full coefficient open from the restriction-core theorem with the open that avoids coefficient strata of codimension greater than $2n$ on every moving two-plane quotient. More explicitly, take a finite smooth constant-rank stratification of coefficient space. At every point of such a stratum $X$, the [actual conormal calculation](conormal-cross-product-cap.md#actual-conormal-space) gives

$$
c\le\operatorname{codim}X.
$$

The union of strata with codimension greater than $2n$ has closure of that same strict codimension bound. Surjectivity of coefficient restriction and the $2n$-dimensional quotient Grassmannian allow a generic full coefficient to avoid this union on every quotient. The restriction-core open supplies a good further three-plane for each remaining quotient, so (7)–(9) apply simultaneously.

Since the incoming degree-zero boundary on each quotient is the nonzero coefficient line, the resulting cohomology bound is

$$
\dim H_{C\bmod U}^q
\le\left\lceil\frac{M}{27}\right\rceil-2.
\tag{10}
$$

## Asymptotic refinement

Let $q\to\infty$ along a sequence with $cR_q/M\to0$ and $k/M\to\alpha>0$. In the three-plane case,

$$
\frac{\binom mq}{M}\longrightarrow\frac8{27},\qquad
\frac{\binom m{q+1}}{M}\longrightarrow\frac{16}{27},\qquad
\frac{D_3}{M}\longrightarrow\frac7{27}.
$$

The Lovász form of Kruskal–Katona, with the same generalized-binomial asymptotics justified in the [shadow note](conormal-shadow-cap.md#density-optimization), turns (4) into

$$
\boxed{\qquad
x+2x^\rho\le\frac78,\qquad
x=\frac{27\alpha}{8},\qquad
\rho=\frac{\log(2/3)}{\log(1/3)}.
\qquad}
\tag{11}
$$

Thus $\alpha\le(8/27)x_*$, where $x_*$ is the unique positive solution of $x+2x^\rho=7/8$. In particular $x_*<1/9$, since the left side at $1/9$ equals one. This gives an eventual normalized cap strictly below $8/243$, and hence improves even the leading constant in (7).

The corresponding two-plane restriction gives $x+2x^\rho\le3/4$ with $x=9\alpha/4$. The three-plane statement above suffices for the explicit bound and uses only the already established existence of one good quotient.

The principal restriction mechanism rules out the abstract two-star extremizer quantitatively: too much of the actual degree-$(q+1)$ annihilator survives the same quotient on which the degree-$q$ annihilator remains injective. It still leaves a positive-density interval of possible kernels. Neither (1) nor (11) proves the required vanishing or the remaining collective-syzygy bound.

## Small product and isotropic subspace

There is another consequence of the same actual conormal bound. Retain $K=\operatorname{Ann}(\beta)^q$, $A=\operatorname{Ann}(\beta)^{q+1}$ and $c=\dim(KA)$. Since $TK\subset A$,

$$
T(KK)\subset KA.
$$

For every odd $q\ge17$,

$$
\boxed{\qquad
c\le2n\quad\Longrightarrow\quad \dim(KK)\le6.
\qquad}
\tag{12}
$$

To prove this, suppose $KK$ contains a seven-dimensional subspace $P\subset\Lambda^{2q}T$. Take initial monomials of $P$ and complement their supports in the $n=3q+1$ coordinates. This gives seven $(q+1)$-sets. Every member of their lower $q$-shadow is the complement of the leading support of a product in $TP$.

The exact Kruskal–Katona minimum for seven $(q+1)$-sets is

$$
7(q+1)-\binom72=7q-14.
$$

Indeed, since $q+2\ge7$, the first seven such sets in colex order lie in one $(q+2)$-set. Each pair shares exactly one $q$-subset, these pairwise intersections are distinct, and no $q$-subset is contained in three members. Thus

$$
c\ge\dim TP\ge7q-14>6q+2=2n
$$

for $q\ge17$, a contradiction. This applies the shadow theorem to the actual product space $KK$, and uses no factorization of its individual elements.

Consequently $K$ contains a pairwise zero-product subspace $W_0$ through the coefficient line with

$$
\boxed{\qquad
\beta\in W_0,\qquad W_0W_0=0,\qquad
\dim W_0\ge\left\lceil\frac{k+6}{7}\right\rceil.
\qquad}
\tag{13}
$$

Here $\beta\ne0$, as in the quotient application. Put $d=\dim(KK)\le6$, and choose a maximal pairwise zero-product subspace $W_0\subset K$ containing $\beta$, with dimension $t$. Each of its $t-1$ other basis elements imposes at most $d$ linear conditions on a vector of $K$ required to annihilate $W_0$. The coefficient $\beta$ imposes none. Their common annihilator inside $K$ therefore has dimension at least $k-d(t-1)$. If that dimension exceeded $t$, adjoining another vector would preserve pairwise zero products; its square vanishes because $q$ is odd. Maximality gives

$$
k\le(d+1)t-d\le7t-6,
$$

where the last inequality uses $t\ge1$. This proves (13), including the case $d=0$.

Over $\mathbb C$, the sharp common-isotropy theorem strengthens (13) to

$$
\boxed{\qquad
\beta\in W_0,\qquad W_0W_0=0,\qquad
\dim W_0\ge1+\left\lfloor\frac{k+2}{4}\right\rfloor.
\qquad}
\tag{14}
$$

The theorem of Buhler–Gupta–Harris states that $d\ge2$ alternating forms on an $N$-dimensional space over an algebraically closed field of characteristic different from two always admit a common isotropic subspace of dimension $\lfloor(2N+d)/(d+2)\rfloor$. The formula and its generalization are given explicitly in [Chen–Xu–Ye, §1.1, equation (1) and Theorem 1.2](https://arxiv.org/html/2603.00715v2#S1.SS1).

Here the actual product map descends to

$$
\Lambda^2(K/\mathbb C\beta)\longrightarrow KK
$$

because $\beta K=0$. Embed its target in $\mathbb C^6$, adding zero coordinate forms when necessary. Applying the theorem with $N=k-1$ and $d=6$, and then taking the inverse image in $K$, proves (14). The case $k=1$ is immediate. This use of a general alternating-form theorem enlarges an actual subspace of the original kernel; it does not replace its exterior products or transverse operators.

These statements supply larger actual zero-product families when the raw kernel is large. On a balanced quotient, their first transverse lifts must obey all pairwise commutator equations simultaneously, as in the [balanced operator model](balanced-transverse-lift.md). An estimate converting this bounded product space into a useful bound on the common commutator kernel is still missing. In particular, (12) does not assert $KK=0$, and neither (13) nor (14) establishes the half-$D$ Schubert condition.
