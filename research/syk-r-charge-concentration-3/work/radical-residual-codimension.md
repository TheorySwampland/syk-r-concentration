# A coefficient-codimension bound for higher residual classes

Date: 2026-10-28. Status: the full-coefficient codimension bound, quotient-avoidance criterion, and growing linear-action bound below are proved. They apply to residual degrees at least q as well as smaller residual degrees. They do not establish injectivity of the actual common-variable column. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The saved [annihilator factor theorem](radical-action-stratum.md#the-lowest-degree-factor-theorem) and [quotient incidence reduction](radical-annihilator-incidence.md) are used without modifying those frozen notes. This continuation concerns general odd $q\ge5$; it does not pursue further cubic-only repair thresholds. No finite-instance calculation or generic-matrix substitution is used.

## The actual cohomology discriminant

For odd $q\ge3$, an m-dimensional space W, and $0\le r\le m$, define the closed coefficient cone

$$
Y_r(m,q)=\{F\in\Lambda^qW:H_F^r\ne0\}.
\tag{1}
$$

This is a cohomology condition, including the incoming boundary quotient. In particular, at $r=q$ it does not count the unavoidable cycle F itself as a nonzero class.

For clarity, closedness follows from

$$
\dim H_F^r
=\binom mr
-\operatorname{rank}(F:E_{r-q}\to E_r)
-\operatorname{rank}(F:E_r\to E_{r+q}).
$$

The sum of the two actual ranks is the rank of their block-diagonal direct sum. Its rank-drop condition is closed. Nonzero rescaling of F preserves cohomology, so (1) is a cone; every irreducible component contains the origin. No maximal-rank assertion about that matrix is used.

**Theorem.** For every integer $K>r$, set $b_K=\lfloor m/K\rfloor$. Then

$$
\boxed{\operatorname{codim}_{\Lambda^qW}Y_r(m,q)
\ge c_r(m,q):=
\max_{K>r}(K-r)\binom{b_K}{q}.}
\tag{2}
$$

Terms with $b_K<q$ are zero, so only finitely many K matter. If every term is zero, the bound is only the trivial one.

**Proof.** Fix K and choose K disjoint $b_K$-dimensional subspaces $W_1,\ldots,W_K$ and a spectator complement Z. Inside the full coefficient space take the actual linear subspace

$$
\mathcal L=\bigoplus_{i=1}^{K}\Lambda^qW_i.
$$

An element of $\mathcal L$ has the form $F=F_1+\cdots+F_K$. The exterior algebra and its odd differential are tensor products over these disjoint spaces. Hence the ordinary field-valued Künneth isomorphism gives

$$
H_F(\Lambda W)
\cong
\bigotimes_{i=1}^{K}H_{F_i}(\Lambda W_i)
\otimes\Lambda Z.
\tag{3}
$$

Every nonzero $F_i$ gives a factor with zero degree-zero cohomology: its differential sends $1$ to that nonzero form. Thus if at least $r+1$ block coefficients are nonzero, every nonzero tensor cohomology class has degree at least $r+1$, and $H_F^r=0$. Consequently

$$
Y_r(m,q)\cap\mathcal L
\subseteq
\bigcup_{\substack{I\subseteq\{1,\ldots,K\}\\|I|\le r}}
\{F_j=0\text{ for }j\notin I\}.
\tag{4}
$$

Each subspace on the right has codimension at least $d=(K-r)\binom{b_K}{q}$ in $\mathcal L$. Therefore the left side has dimension at most $\dim\mathcal L-d$.

Now take any irreducible component Y of $Y_r(m,q)$, of ambient codimension c. Both Y and $\mathcal L$ contain the origin. The affine intersection-dimension inequality gives

$$
\dim(Y\cap\mathcal L)\ge\dim\mathcal L-c.
$$

Combining this with (4) gives $c\ge d$. This holds for every component and every K, proving (2). $\square$

The coefficient subspace in the proof supplies a codimension bound on the full coefficient cone. It is not being used as a presumed generic model for multiplication. The incoming boundary quotient is handled exactly by the tensor-product cohomology in (3).

When r is positive, the leading continuous expression $(K-r)/K^q$ is maximized at $K=qr/(q-1)$. Thus optimization genuinely improves on taking only $K=r+1$. In the regime of fixed q with $r\to\infty$ and $m/r\to\infty$, rounding K near that value gives the asymptotic bound

$$
c_r(m,q)\ge
\left(\frac{(q-1)^{q-1}}{q^q q!}+o(1)\right)
\frac{m^q}{r^{q-1}}.
\tag{4a}
$$

The exact maximum in (2), rather than this asymptotic expression, is used below. The simpler choice $K=2r$ already gives the improved growth exponent.

## Avoidance of all quotients of a prescribed dimension

Let $N=2p+q-1$, fix $0\le\ell\le p$, and put

$$
r=p-\ell,\qquad m=N-\ell=p+q-1+r,
\qquad
d_{m,q,r}=c_r(m,q).
$$

Consider the universal actual quotient incidence

$$
\mathcal Z_\ell=
\{(C,L):L\in\operatorname{Gr}(\ell,V),\
C\bmod L\in Y_r(m,q)\}.
\tag{5}
$$

For fixed L, restriction from $\Lambda^qV$ onto $\Lambda^q(V/L)$ is surjective. Equation (2) therefore gives

$$
\dim\mathcal Z_\ell
\le\dim\Lambda^qV+\ell m-d_{m,q,r}.
\tag{6}
$$

Consequently a generic ambient coefficient has a quotient-bad locus in the Grassmannian of dimension at most $\ell m-d_{m,q,r}$. If the incidence does not dominate, that locus is empty. In particular,

$$
\boxed{d_{m,q,r}>\ell m
\quad\Longrightarrow\quad
H_{C\bmod L}^{r}=0
\text{ for every }L\in\operatorname{Gr}(\ell,V)
\text{ and generic C}.}
\tag{7}
$$

This is simultaneous avoidance of every quotient in that Grassmannian, not an assertion that every quotient of a generic coefficient is itself generic.

If C also has the lower gap below p, the factor theorem gives

$$
\operatorname{Ann}_{H_C^p}(L)
\cong\det L\otimes H_{C\bmod L}^{p-\ell}.
$$

Thus (7) excludes all bottom classes with an intrinsic linear annihilator of dimension at least $\ell$. It does not need a bound on the dimension of a projective cohomology fiber: once the entire bad coefficient locus misses all quotients, every such fiber is empty. This avoids the potentially large fiber term in the earlier stratum bound.

All assertions are on nonempty full-coefficient opens. They may be intersected with any nonempty ambient RC or lower-gap open. No RC theorem in quotient dimension m is assumed.

## The first boundary degree is an independent pencil

At residual degree $r=q$, a coefficient $F=C\bmod L$ with lower gap below q has

$$
H_F^q
=\ker(F:\Lambda^qW\to\Lambda^{2q}W)/\mathbb CF.
\tag{8}
$$

Therefore a nonzero projective class is exactly a two-dimensional pencil

$$
P=\langle F,\eta\rangle\subseteq\Lambda^qW,
\qquad F\eta=0,
\qquad \eta\notin\mathbb CF,
\tag{9}
$$

containing the specified coefficient line. Since q is odd, every form has zero square; thus (9) says that the wedge product vanishes on the whole pencil. Passing from $\eta$ to $\eta+\lambda F$ leaves its cohomology class unchanged.

The lower gap is open in the coefficient space and holds at F. Its intersection with the projective pencil is therefore nonempty open. A generic second generator $\eta+\lambda F$ has the same lower gap. Hence the surviving object is an independent wedge-zero pencil with generic members satisfying the lower gap, not the boundary line $\eta=F$.

The codimension theorem applies directly to this nonboundary obstruction through $Y_q$. Even its unoptimized choice $K=q+1$ gives the explicit sufficient exclusion condition

$$
\boxed{
\binom{\left\lfloor\dfrac{p+2q-1}{q+1}\right\rfloor}{q}
>(p-q)(p+2q-1)
\quad\Longrightarrow\quad
\operatorname{Ann}_{H_C^p}(L)=0
\text{ for every }\dim L=p-q,}
\tag{10}
$$

for generic ambient C with its lower gap, with $p\ge q$. This removes the entire residual-degree-q stratum under a uniform actual coefficient inequality. Its proof counts cohomology from the start, so it does not confuse an inevitable boundary with a new syzygy.

For every fixed odd q, the left side of (10) has growth of degree q in p and the right side has degree two, so (10) holds for all sufficiently large p. More generally, (7) handles every fixed residual degree r, including $r\ge q$, once p is sufficiently large.

## A growing uniform linear-action bound

The optimized estimate allows the residual degree to grow with p. Suppose $q\ge5$ is odd and $p\ge q-1$, and define

$$
s=\left\lfloor\frac{p^{(q-2)/(q-1)}}{16q}\right\rfloor.
\tag{11}
$$

Suppose $s\ge1$, take the single residual degree $r=s$, and put $m=p+q-1+s$, $\ell=p-s$. Use $K=2s$ in (2). Since $s\le p/(16q)$, one has $m\ge4s$ and

$$
\left\lfloor\frac m{2s}\right\rfloor\ge\frac m{4s}.
$$

Using $\binom bq\ge(b/q)^q$ for integers $b\ge q$ gives

$$
\begin{aligned}
c_s(m,q)
&\ge s\binom{\lfloor m/(2s)\rfloor}{q}
\ge\frac{m^q}{(4q)^q s^{q-1}}\\
&\ge\frac{p^q}{(4q)^q}
\frac{(16q)^{q-1}}{p^{q-2}}
=\frac{2^{2q-4}}q\,p^2
>2p^2
\ge(p-s)(p+q-1+s)=\ell m.
\end{aligned}
\tag{12}
$$

The strict inequality holds for every $q\ge5$. The final weak inequality uses $p\ge q-1$ and

$$
(p-s)(p+q-1+s)
=p(p+q-1)-s(s+q-1).
$$

Equation (7) excludes every degree-s quotient class for quotients by an $\ell$-plane. By the lower-gap factor theorem, $\operatorname{Ann}_{H_C^p}(L)=0$ for every such L. A bottom class with intrinsic annihilator of dimension at least $\ell$ would be killed by one of these L and is therefore impossible. This gives:

**Corollary.** For a generic C in any nonempty lower-gap open at degree p,

$$
\boxed{
\dim\operatorname{Ann}_V(a)\le p-s-1,
\qquad
\operatorname{rank}(V\to H_C^{p+1},\ v\mapsto va)
\ge p+q+s
\quad(0\ne a\in H_C^p).}
\tag{13}
$$

Here (13) assumes $s\ge1$. When $s=0$, the inherited bound $\dim\operatorname{Ann}_V(a)\le p$ remains valid. The new improvement grows as $p^{(q-2)/(q-1)}$ for fixed q. It excludes all exact-annihilator strata with residual degree $0\le r\le s$, using just the one quotient dimension $\ell=p-s$.

Under the propagated two-degree generation hypothesis, the saved product-support identity converts (13) into

$$
\boxed{\dim\operatorname{Supp}W_1(a)\ge p+q+s\qquad(s\ge1).}
\tag{14}
$$

For $q\ge5$, this is a support bound for the actual space of $(q-2)$-forms $W_1(a)$, rather than a bound of the same size on its dimension. A single higher-degree form can have large support. Thus (14) still requires a shadow or product-rank argument before it can separate an entire B radical by one actual D.

## Remaining scope

The coefficient-codimension theorem supplies a uniform mechanism beyond residual degrees below q and avoids counting cohomological boundary representatives. It excludes every fixed residual degree for sufficiently large ambient p, and excludes a range of residual degrees growing with p through (13).

It does not control all residual degrees up to p, all exceptional quotient cohomology dimensions, or the intersections of every remaining class stratum with the actual B radical. The unproved final step remains a rank or incidence theorem for the shared-coefficient column. No all-dimensional RC conclusion is claimed.
