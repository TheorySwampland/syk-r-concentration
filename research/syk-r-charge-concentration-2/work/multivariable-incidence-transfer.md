# Several-variable transfer with the actual higher correction

Date: 2026-10-22. Author: Lacia research team.

Status: algebraic exploration, not independently reviewed. This extends the [two-variable incidence theorem](uniform-wall-bootstrap.md) to any number of new variables. It retains every higher correction through an explicit finite inverse. It also proves that the currently available uniform action estimates, even used at every new-variable degree, remain asymptotically too small to remove the first unresolved group from the inherited spectator estimate before the known disjoint-volume transfer applies. Neither a new RC range nor a counterexample is asserted.

The unit [entry](../ENTRY.md) was read in full. No finite parameter enumeration, physical multiplication matrix, or numerical rank calculation is used.

## Transfer theorem

Let $q$ be odd, let $V$ be a complex vector space, and fix $\beta\in\Lambda^qV$ with

$$
H_\beta^j=0\qquad(j<p).
\tag{1}
$$

Write $H=H_\beta^p$ and $h=\dim H$. For $1\le s\le q$, define the actual action rank of a nonzero class $a\in H$ by

$$
\sigma_s(a)=\operatorname{rank}\left(
\Lambda^{q-s}V\longrightarrow H_\beta^{p+q-s},
\quad\gamma\longmapsto[\gamma a]\right).
\tag{2}
$$

Let $X$ have basis $x_1,\ldots,x_k$. For a subset $S$, write $x_S$ for its ordered exterior product. Use the complete extension with fixed restriction $\beta$,

$$
F=\beta+\sum_{s=1}^{\min(k,q)}
\sum_{|S|=s}x_S\gamma_S,
\qquad\gamma_S\in\Lambda^{q-s}V.
\tag{3}
$$

Suppose $\sigma_s(a)\ge R_s$ for every nonzero $a$ and every $1\le s\le m$, where $m\le\min(k,q)$. Then a nonempty open of the actual coefficient space in (3) satisfies

$$
\boxed{\quad
h_F^p\le\max\left\{0,h-\sum_{s=1}^{m}\binom ks R_s\right\}.
\quad}
\tag{4}
$$

Vanishing below $p$ persists. The estimate (4) concerns the specified degree $p$; when $k$ grows, eliminating that one degree is not sufficient for full RC.

## Finite correction formula

Put $E=\Lambda V$ and $d_0=\beta\wedge-$. Choose graded linear splittings of the cycle and boundary spaces. They give an inclusion $i:H_\beta\to E$, a projection $\pi:E\to H_\beta$, and a degree-$(-q)$ map $h_0:E\to E$ such that

$$
d_0h_0+h_0d_0=1-i\pi,
\qquad h_0^2=h_0i=\pi h_0=0.
\tag{5}
$$

These maps are obtained by inverting $d_0$ from a chosen complement of its kernel onto its image, and setting $h_0$ to zero on the other summands. They use the actual incoming boundary spaces.

Order the enlarged exterior algebra as $\Lambda X\otimes E$. On an $X$-homogeneous element of degree $s$, extend $d_0$ and $h_0$ with the sign $(-1)^s$; denote the latter extension by $b$. Extend $i,\pi$ without signs. Let $\delta$ be multiplication by $F-\beta$. Then $d=d_0+\delta$ is the physical differential, and

$$
d_0\delta+\delta d_0=0,\qquad\delta^2=0.
\tag{6}
$$

Both identities follow because the two multiplying forms have odd degree. Since $\delta$ increases $X$-degree, $b\delta$ is nilpotent. Thus

$$
i'=(1+b\delta)^{-1}i
=\sum_{j=0}^{k}(-b\delta)^ji
\tag{7}
$$

is a finite, polynomial expression in the shared coefficients. Define

$$
T=\pi\delta(1+b\delta)^{-1}i.
\tag{8}
$$

For $a\in H$ in total degree $p$, put $z=i'a$. The equation $z=ia-b\delta z$ and (5)–(6) give

$$
(1+b\delta)dz=i\pi\delta z=iTa.
\tag{9}
$$

Therefore $z$ is closed exactly when $Ta=0$.

Conversely, let $z$ be any degree-$p$ closed vector. One can remove a boundary to impose $bz=0$: take

$$
u=(1+b\delta)^{-1}bz,
\qquad z'=z-du.
$$

The vector $u$ lies in $\operatorname{im}b$, and $bdu=(1+b\delta)u=bz$, using $bd_0b=b$. Thus $bz'=0$. The gap (1) implies that the only possible component of $\pi z'$ in total degree $p$ is its $X$-degree-zero class $a\in H$. Applying (5) to $z'$ yields

$$
z'=ia-b\delta z'=i'a.
$$

Removing a boundary does not change the leading class, since the $X$-degree-zero part of that boundary is a $\beta$-boundary. If $a=0$, the same argument makes $z'$ zero. Consequently leading projection gives the exact identification

$$
\boxed{\quad
H_F^p\simeq\ker\left(
T:H\longrightarrow
\bigoplus_{s=1}^{k}\Lambda^sX\otimes H_\beta^{p+q-s}
\right).
\quad}
\tag{10}
$$

The identical argument in every degree below $p$ gives zero cohomology. This proves the needed transfer directly, without assuming that formal independently chosen obstruction maps are realizable.

## Triangular parameter dependence

For $|S|=s$, write $T_S$ for the $x_S$ component of (8), with the harmless fixed exterior-order sign included in its definition. Expanding the finite inverse gives

$$
T_S(a)=\varepsilon_S[\gamma_Sa]
+Q_S\bigl((\gamma_U)_{|U|<s};a\bigr),
\qquad\varepsilon_S\in\{1,-1\}.
\tag{11}
$$

Here $Q_S$ is polynomial in the lower-degree extension coefficients and linear in $a$. Every term of length at least two in (8) is indexed by disjoint nonempty subsets whose union is $S$, so it uses only proper subsets of $S$. In particular, the coefficient $\gamma_S$ occurs only in the direct term displayed in (11). This is the precise triangularity needed for incidence; higher terms are neither discarded nor assigned independent entries.

Fix the coefficient choices at levels below $s$, and let $K_{s-1}\subset H$ be the common kernel of their obstruction components. For a fixed nonzero $a\in K_{s-1}$, the equations $T_S(a)=0$ for all $|S|=s$ have independent parameter blocks $\gamma_S$. Each equation is either inconsistent or an affine condition of codimension $\sigma_s(a)$. Therefore their simultaneous codimension is at least $\binom ksR_s$.

The incidence is algebraic and homogeneous in $a$, by (8). Its fibers over the coefficient space are the projectivizations of the actual common kernels. The generic fiber-dimension theorem gives

$$
\dim K_s\le
\max\left\{0,\dim K_{s-1}-\binom ksR_s\right\}.
\tag{12}
$$

Starting with $K_0=H$ and iterating proves (4); obstruction components at levels greater than $m$ can only decrease the kernel. Existence of the resulting coefficient choice and upper semicontinuity of physical cohomology give the stated nonempty open in the whole extension parameter space.

A rank-stratum version is immediate. If $\Sigma_{u_1,\ldots,u_m}\subset\mathbb P(H)$ is the locus with $\sigma_s(a)\le u_s$ for every $s$, then

$$
\dim\Sigma_{u_1,\ldots,u_m}
<\sum_{s=1}^{m}\binom ks u_s
\tag{13}
$$

for every nonempty such locus suffices for generic vanishing. Stratify by exact rank tuples and apply the same triangular affine-fiber count. This remains a sufficient condition, with the same possible overcount of components lying over exceptional parameter choices as in the [two-variable analysis](uniform-wall-rank-locus.md).

## First unresolved degree

Take $p=q+1$, $n=\dim V=3q+2$, and odd $q\ge7$. The accepted lower-gap theorem supplies (1). For

$$
2\le r\le\lfloor q/3\rfloor,
\qquad 1\le s\le q-r,
$$

the [coefficient-action theorem](unified-star-route.md), applied at $\ell=q-s$, gives on one full-coefficient open

$$
R_s=\binom{q+r+s+1}{r}.
\tag{14}
$$

Hence, for any $k\ge1$, the theorem supplies the explicit subtraction

$$
B_{k,q,r}=
\sum_{s=1}^{\min(k,q-r)}
\binom ks\binom{q+r+s+1}{r}.
\tag{15}
$$

For $k=1,2$, this recovers the existing one- and two-variable bounds. In particular, the second term is the larger lower-coefficient rank at the same odd wall, not a copy of the primary rank. The formula for $k\ge3$ includes the genuine higher connecting terms through (8).

The subsequent [degree-adapted reconstruction](star-curvature-radical.md#degree-adapted-injection) permits larger stars separately in each lower coefficient degree. At a level $s\ge2$, any

$$
2\le r_s\le\min\left\{q-s,
\left\lfloor\frac{q+s-1}{3}\right\rfloor,
\frac{q-3}{2}\right\}
$$

gives $R_s=\binom{q+s+r_s+1}{r_s}$. The finitely many coefficient opens can be intersected before choosing a class. The same source gives a stronger primary bound in the additional family $q=3r-1$ with even $r$. These improvements can be inserted directly into (4); the budget comparison below deliberately allows the larger half-degree ceiling and therefore covers them as well.

For use at the last coefficient degree $\ell=1$, a direct bound is available:

$$
\operatorname{rank}(V\to H_\beta^{p+1},\ v\mapsto[va])
\ge n-p=2q+1.
\tag{16}
$$

Indeed, the primitive-and-common-factor proof in the [intrinsic linear-annihilator theorem](uniform-wall-linear-annihilator.md#simultaneous-factor-theorem) uses only the lower gap, rather than its stated ambient value $3q+1$. It applies unchanged at $3q+2$. If the degree-one annihilator of $a$ had dimension greater than $p$, its simultaneous literal-factor representative in degree $p$ would be zero. Thus that annihilator has dimension at most $p$, proving (16). This is a coarse bound; no stronger factor-locus estimate is assumed.

## Uniform budget barrier

The inherited concentrated coefficient on $3q+1$ variables, extended by one spectator, supplies the cohomology upper bound

$$
J_q=
\binom{3q+1}{q+1}-\binom{3q+1}{q}-3q
=\frac{q}{q+1}\binom{3q+1}{q}-3q.
\tag{17}
$$

One must intersect its outgoing-rank open with the action open before using (4). This yields $h_F^p\le\max(0,J_q-B)$, where $B$ is the chosen certified subtraction. It does not assert that $J_q$ is the generic cohomology dimension.

Even allowing a separate star degree at each level throughout the larger range $r\le(q-3)/2$, and adding (16), the total subtraction furnished by these binomial action estimates for $1\le k\le q-1$ is bounded above by

$$
B\le 2^{q-1}\binom{2q+1}{(q-3)/2}.
\tag{18}
$$

For every term of the form (14), $r\le q-s$ implies $q+r+s+1\le2q+1$. The literal compatibility injection requires $2r+1<q$, giving the stated half-degree ceiling; permitting that entire range only enlarges the estimates in this note. The binomial coefficient is increasing in these ranges. Bound (16) is no larger than the same binomial coefficient for $q\ge7$. Finally, the total number of nonempty subsets of a $k$-set is less than $2^k\le2^{q-1}$. These facts prove (18). The same bound covers a curvature-derived action estimate whenever it is capped by the same final binomial rank and obeys this half-degree ceiling.

Elementary binomial asymptotics give

$$
J_q=\Theta\left(q^{-1/2}(27/4)^q\right),
$$

$$
2^{q-1}\binom{2q+1}{(q-3)/2}
=\Theta\left(q^{-1/2}
\left(\frac{32}{3\sqrt3}\right)^q\right).
\tag{19}
$$

The exponential bases satisfy

$$
\frac{32}{3\sqrt3}<\frac{27}{4}.
\tag{20}
$$

Squaring the equivalent inequality $128<81\sqrt3$ reduces it to $16384<19683$. Thus $B/J_q\to0$, uniformly for every $k\le q-1$. In particular, for all sufficiently large odd $q$, none of the estimates obtained by inserting these binomial action bounds into (4) removes the first unresolved group from the spectator estimate (17), even with all permitted extension coefficients included and the larger half-degree ceiling allowed.

At $k=q$, an actual disjoint $q$-variable volume already shifts the lowest cohomology degree upward by one. Starting with the stronger seed on $3q+1$ variables gives the accepted degree-$(q+1)$ vanishing for $N\ge4q+1$. Equation (20) explains why merely adding more levels to the present uniform incidence estimate does not improve that inherited first-gap cutoff uniformly. It is a limitation of the available estimates, not a lower bound on generic cohomology or on the true action ranks.

## Remaining target

Formula (8) gives every actual higher correction and (4) permits their coefficient ranks to be used simultaneously. A useful further advance requires stronger information about the physical class strata or their parameter images, a substantially smaller generic wall upper bound, or a new relation between the higher corrections. Increasing the number of extension coefficients while keeping only the present pointwise rank bounds does not close the uniform gap.
