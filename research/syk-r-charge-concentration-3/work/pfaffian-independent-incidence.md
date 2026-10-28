# Incidence for independent Pfaffian entries

Date: 2026-10-28. Status: the simultaneous even-multiplier theorem, exclusion of tensor-rank-one central kernels, and repeated-pivot star obstruction below have complete proofs; independent review is pending. They do not prove all compound Tor groups vanish.

The unit [entry](../ENTRY.md) was reread in full. The actual coefficient entries are independent elements of $\Lambda^2W$, with $\dim W=2q+3$ and odd $q\ge5$. The source is the full-generic $\eta$ cohomology module $M=H_\eta(W)$. Its incoming quotient remains present throughout. No arbitrary matrix replacement or finite parameter rank calculation is used.

## One open set for every maximal-rank two-form

The existing [central even proof](central-even-injection.md) fixes one maximal-rank two-form and varies $\eta$. Its rank estimate is strong enough to vary that two-form simultaneously.

Put $n=q+1\ge6$ and $D=\binom{2n+1}{2}$. For a maximal-rank $\beta\in\Lambda^2W$ and a nonzero class $\bar b\in\Lambda^2W/\mathbb C\beta$, consider

$$
\eta\longmapsto[\eta b]
\in\Lambda^{q+2}W/(\beta\Lambda^qW).
\tag{1}
$$

The central even proof gives the following rank lower bound uniformly in $\bar b\ne0$:

$$
r_n=\binom{2n-2}{n-2}-\binom{2n-2}{n-4}.
$$

It is uniform in maximal-rank $\beta$ as well, since those forms constitute one $\mathrm{GL}(W)$ orbit. The projective parameter space of pairs $([\beta],[\bar b])$ has dimension

$$
(D-1)+(D-2)=2D-3=4n^2+2n-3.
$$

For every $n\ge6$,

$$
\boxed{r_n>4n^2+2n-3.}
\tag{2}
$$

Indeed, $r_6=165>153$. The inherited closed formula gives $r_{n+1}>3r_n$, while
$4(n+1)^2+2(n+1)-3<3(4n^2+2n-3)$ for $n\ge2$. These are symbolic dimension inequalities, not physical rank instances.

The incidence where (1) vanishes therefore has dimension strictly less than the affine $\eta$ coefficient space. The maximal-rank $\beta$ base is an open projective stratum, so its projection need not be closed; its closure still has the same strict dimension bound. Removing that closure gives one nonempty open $\mathcal U_\eta$ on which no bad pair exists.

**Theorem.** For every odd $q\ge5$, one nonempty open $\mathcal U_\eta\subset\Lambda^qW$ satisfies, simultaneously for every maximal-rank two-form $\beta$,

$$
\boxed{
\{b\in\Lambda^2W:\eta b\in\beta\Lambda^qW\}
=\mathbb C\beta,}
\tag{3}
$$

and therefore

$$
\boxed{\beta:M^b\longrightarrow M^{b+2}
\text{ is injective for every }b\le q.}
\tag{4}
$$

The passage from (3) to (4) is the same actual preimage argument as in the cited theorem. It is applied to every $\beta$ on the one open just constructed. This does not assert injection for rank-deficient two-forms.

## Simultaneous square injection

The [central square proof](central-even-square.md) can be uniformized in the same way. For $q\ge7$, so $n=q+1\ge8$, its minimum evaluation rank is

$$
R_3(n)=\binom{2n-3}{n-2}-\binom{2n-3}{n-6}.
$$

The source parameters now consist of projective maximal-rank $\beta$ and projective $0\ne b\in\Lambda^3W$, with total dimension

$$
\binom{2n+1}{2}+\binom{2n+1}{3}-2.
$$

One has the stronger strict inequality

$$
\boxed{
R_3(n)>
\binom{2n+1}{2}+\binom{2n+1}{3}-2
\qquad(n\ge8).}
\tag{5}
$$

At n eight the two sides are $1638$ and $814$. The rank expression grows by a factor greater than three. The polynomial on the right equals $\frac23n(n+1)(2n+1)-2$, whose successive ratio is less than three for $n\ge3$. Thus (5) follows uniformly.

After intersecting the resulting open with $\mathcal U_\eta$, for every maximal-rank $\beta$ one has

$$
\boxed{
\{b\in\Lambda^3W:\eta b\in\beta^2\Lambda^{q-1}W\}=0,
\qquad
\beta^2:M^{q-1}\hookrightarrow M^{q+3}.}
\tag{6}
$$

Again the incoming $\eta$ boundary is explicitly included in the first statement. No analogous all-power assertion is inferred.

## No tensor-rank-one kernel for the independent central matrix

Let $U$ have dimension q and let

$$
B\in\Lambda^2U^*\otimes\Lambda^2W
$$

be the full matrix of independent actual entries. Its first compound acts as

$$
B:U\otimes M^q\longrightarrow U^*\otimes M^{q+2}.
\tag{7}
$$

For $0\ne v\in U$, contraction gives its coefficient star

$$
S_v(B)=\operatorname{im}\bigl(U\to\Lambda^2W,
\ u\mapsto B(u,v)\bigr).
$$

The variety of two-forms on the odd-dimensional W having rank at most $2n-2$ has codimension three in $\Lambda^2W$. This follows directly from the skew rank stratum: its general point has a three-dimensional kernel, and choosing that kernel and an alternating form on the quotient gives dimension $D-3$.

For fixed $[v]\in\mathbb P(U)$, the q minus one entries of its star may be varied independently. Therefore the condition that $S_v(B)$ consist entirely of rank-deficient forms has codimension at least $3(q-1)$: in particular every member of a chosen basis star must be rank deficient. Allowing v to vary adds only $q-1$ dimensions. Hence a nonempty open of the full coefficient space satisfies

$$
\boxed{S_v(B)\text{ contains a maximal-rank two-form
for every }0\ne v\in U.}
\tag{8}
$$

The condition that the whole star lie in the deficient-rank variety is algebraic: all coefficients of the maximal-Pfaffian polynomials on that star vanish. Projection over projective $[v]$ therefore gives a closed bad locus, and the dimension estimate makes it proper.

Now choose $\eta\in\mathcal U_\eta$ and B in the open (8). If $v\otimes x$ lies in the kernel of (7), every form in $S_v(B)$ kills x. A maximal-rank member is injective on $M^q$ by (4), so $x=0$.

**Corollary.** For independent generic actual entries, the kernel of (7) contains no nonzero tensor of rank one in $U\otimes M^q$.

This statement allows the candidate v and x to depend on the coefficients: it excludes every rank-one point in the kernel at a generic parameter. Any surviving first-compound kernel must have tensor rank at least two. No conclusion about those higher-rank strata, or about all higher compounds, is asserted.

## The repeated-pivot star always has a product kernel

The [odd-star criterion](pfaffian-compound-action.md) uses the same injective two-form $\beta$ on all h diagonal pairs and independent additional forms $a_i,b_i$. Its equations are

$$
\beta y_i+a_i z=0,
\qquad -\beta x_i+b_i z=0,
\qquad -\sum_i a_ix_i-\sum_i b_iy_i=0.
$$

For every $w\in M^{q-2}$ there is an actual solution

$$
\boxed{
z=\beta w,\qquad
x_i=b_iw,\qquad y_i=-a_iw.}
\tag{9}
$$

All equations vanish because even multipliers commute. Equation (4) makes $w\mapsto z$ injective. Thus the star kernel contains a copy of $M^{q-2}$, independent of how the extra star entries are chosen.

For every odd $q\ge9$, this source is dimension-forced to be nonzero:

$$
\dim M^{q-2}
\ge\binom{2q+3}{q-2}-\binom{2q+3}{5}>0.
\tag{10}
$$

There is no incoming boundary in degree $q-2<q$, and the target of multiplication by $\eta$ has dimension $\binom{2q+3}{2q-2}=\binom{2q+3}{5}$. Positivity follows since $q-2>5$ and both binomial indices lie below the midpoint. At q seven the degree is the allowed tied endpoint, so this argument makes no nonzero-dimension claim there.

This excludes the repeated-pivot star as a universal first-compound witness in the stated range. It is not an obstruction to the full independent matrix (7). The vector in (9) usually has tensor rank greater than one, so it is compatible with the preceding corollary.

Using distinct pivot forms removes this particular degree-two vector, but does not prove the resulting sparse matrix adequate. Its scalar maximal Pfaffians have codimension-two components where two pivots vanish. The complete independent-entry problem retains the generic codimension-three Pfaffian geometry and is the target here.

## The projected quotient has no early socle

Fix any maximal-rank $\beta$ and write $N=M/\beta M$. On the same generic $\eta$ open,

$$
\boxed{\operatorname{Soc}(N)^d=0\qquad(d\le q),}
\tag{11}
$$

where the socle means annihilation by every vector of W. The needed vanishing $\operatorname{Soc}(M)^d=0$ through degree q follows from low exterior injectivity of $\eta$, as proved in [the normalized-slice socle lemma](universal-normal-slice.md).

To prove (11), let $x\in M^d$ represent a socle class modulo $\beta M$. For every vector v there is a unique $y(v)\in M^{d-1}$ with

$$
vx=\beta y(v),
$$

because (4) is injective in degree $d-1$. A linear choice of $y(v)$ is therefore forced. Multiplying by v and using (4) again in degree d gives $v y(v)=0$ in M.

For $2\le d<q$, these forms have no incoming $\eta$ boundaries, so the last identity is literal. At $d=q$, it says $v y(v)=\lambda(v)\eta$ for a quadratic scalar polynomial $\lambda$. Multiplying by v and using injectivity of $\eta:W\to\Lambda^{q+1}W$ forces $\lambda(v)=0$ for every v. Thus the identity is again literal. Degree-one Koszul division gives $y(v)=va$ with $a\in\Lambda^{d-2}W$. Since every $y(v)$ is an $\eta$ cycle, every vector annihilates $\eta a$; its degree is below top degree, so $\eta a=0$. Finally $x-\beta a$ is in the socle of M and is zero. Degrees zero and one follow directly from that same socle vanishing. This proves (11).

Let the full projected divisibility space be

$$
\mathcal D_\beta=
\{x\in M^q:\Lambda^2W\,x\subseteq\beta M^q\}.
$$

It always contains $\beta M^{q-2}$. Equation (11) gives the precise remaining constraint

$$
\boxed{
\mathcal D_\beta/\beta M^{q-2}
\hookrightarrow W^*\otimes\operatorname{Soc}(N)^{q+1},
\qquad [x]\longmapsto(v\mapsto v[x]).}
\tag{12}
$$

Every vector descendant of such a class is a degree-$(q+1)$ socle element, and if every descendant vanishes, (11) makes the original quotient class zero. No vanishing of that next socle degree is asserted. Formula (12) isolates a genuine remaining quotient obstruction while retaining the unavoidable product part (9).

## Limit of an unrestricted minimum-rank incidence bound

For fixed $\eta$, the full B coefficient space has dimension

$$
P=\binom q2\binom{2q+3}{2}.
$$

At any fixed source tuple, the rank of coefficient evaluation is at most P. In contrast, for every odd $q\ge5$,

$$
\boxed{q\dim M^q-1>P.}
\tag{13}
$$

Indeed, $\dim M^q\ge\binom{2q+3}{q}-\binom{2q+3}{3}-1$. Put $m=2q+3\ge13$ and bound the first binomial below by $\binom m5$. After dividing by $\binom m2$, the difference from the required bound $(m-5)/4$ is

$$
\frac{m^3-9m^2-9m+91}{60}-\frac1{\binom m2}.
$$

For $m=13+t$, the cubic numerator is $650+264t+30t^2+t^3$, so the difference is strictly positive. This proves (13), with room to subtract the projective dimension one.

Consequently no uniform minimum evaluation-rank estimate can exceed the dimension of the entire projective central source. A proof of generic injection cannot come solely from that unrestricted incidence dimension comparison, even with its best possible evaluation bound. The rank-one argument above succeeds by first converting the cohomological condition into a much smaller coefficient-star geometry. Higher-rank source strata require a comparably substantive reduction or an actual rank witness; a larger scalar minimum-rank bound alone cannot supply it.

## Remaining incidence obligation

The simultaneous theorem controls every maximal-rank actual two-form on one generic $\eta$ module. It converts the rank-one source stratum into the concrete coefficient-space condition (8), rather than discarding the cohomological quotient.

For a higher-rank tuple $(x_1,\ldots,x_q)$, a row equation is a sum of different two-form actions. None of its individual summands need vanish, so (4) cannot be applied to one entry. A proof for that stratum must control the actual space of such relations, including the $\eta$ primitives. For $k\ge2$, the entries are correlated compound minors of the same independent matrix, and the higher repair terms of the Gaussian residual remain present.

The new results impose uniform all-q restrictions at the central physical degree and rule out one proposed witness family. They do not establish generic injectivity of every compound, generic first-wall vanishing, or a whole-family counterexample.
