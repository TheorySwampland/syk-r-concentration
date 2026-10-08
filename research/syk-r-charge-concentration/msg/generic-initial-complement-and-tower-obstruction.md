# Generic initial complement model and restriction-tower obstruction

Date: 2026-10-06.

Status: analytic source with contributor checks; fresh whole-source review is pending. The exact annihilator model, restriction tower, and generator obstruction below do not prove a new GCW or RC instance. No numerical rank calculation or certificate replay is used.

## Setup

Work over $\mathbb C$. Fix odd $q\ge3$, let $E_N=\Lambda(e_1,\ldots,e_N)$, and let $C\in(E_N)_q$ be nonzero. Put

$$
I_C=(C),\qquad H_C=\operatorname{Ann}_{E_N}(C)/(C).
$$

The ideal $I_C$ is square zero. GCW means that $H_C^p=0$ whenever $|2p-N|>q$. Degrees outside $0,\ldots,N$ are interpreted as zero.

Use graded reverse lexicographic order induced from the ordinary polynomial order with $e_1>\cdots>e_N$, and take the greatest monomial as the leading monomial. In particular the order is coherent: its comparisons are restrictions of a multiplicative order on all ordinary polynomial monomials. The annihilator argument below works for any such polynomial-induced order; the restriction-tower argument specifically uses reverse lexicographic order.

Write $J_N$ for the initial ideal of $(C)$ on the nonempty generic coefficient open $U_N\subset(E_N)_q$. This is also the generic initial ideal of a generic principal $q$-form ideal. Indeed, there are only finitely many possible exterior monomial ideals, and leading-column conditions are determined by finitely many minors of the multiplication matrices. For $C\in U_N$, the inverse image of $U_N$ under $g\mapsto gC$ is a nonempty open subset of $\operatorname{GL}_N$, containing the identity. It meets the generic-coordinate open defining $\operatorname{Gin}(I_C)$, proving the identification. Every $J_N$ is strongly stable: replacing an index $j$ of a monomial in $J_N$ by an absent index $i<j$ leaves a monomial in $J_N$.

## Exact annihilator degeneration

**Proposition.** For any homogeneous ideal $I\subset E_N$, with the coherent order just specified,

$$
\operatorname{in}(\operatorname{Ann}I)=\operatorname{Ann}(\operatorname{in}I).
\tag{1}
$$

**Proof.** Let $a\in\operatorname{Ann}I$ and $b\in I$ be homogeneous, with leading squarefree monomials $u$ and $v$. Suppose their supports are disjoint. Every term pair $u'\le u$, $v'\le v$ other than $(u,v)$ has ordinary polynomial product $u'v'<uv$, by multiplicativity of the ambient polynomial order. Exterior products with overlapping supports vanish, and each surviving product retains this strict comparison. Hence the coefficient of $uv$ in $ab$ is precisely $\pm\operatorname{lc}(a)\operatorname{lc}(b)\ne0$, contradicting $ab=0$. This proves

$$
\operatorname{in}(\operatorname{Ann}I)\subseteq\operatorname{Ann}(\operatorname{in}I).
$$

The top-degree trace pairing on $E_N$ identifies $\operatorname{Ann}I$ with the orthogonal complement of $I$. For the converse part of this identification, if $ab\ne0$ for some $b\in I$, multiply by a complementary monomial to obtain a nonzero top coefficient; that multiplier times $b$ still belongs to $I$. Consequently

$$
\dim(\operatorname{Ann}I)_p=\binom Np-\dim I_{N-p}.
$$

Initial ideals preserve every graded dimension. Applying the same formula to $\operatorname{in}I$ shows equality of the graded dimensions on the two sides of the inclusion, proving (1). $\square$

For $I=I_C$, the inclusion $I\subseteq\operatorname{Ann}I$ and (1) imply that $J=\operatorname{in}I$ is also square zero. Moreover

$$
\operatorname{Hilb}H_C=\operatorname{Hilb}(\operatorname{Ann}J/J).
\tag{2}
$$

For a monomial ideal $J$ and $S\subseteq[N]$, one has

$$
e_S\in\operatorname{Ann}J\quad\Longleftrightarrow\quad e_{S^c}\notin J.
$$

If $e_{S^c}\in J$, its product with $e_S$ is nonzero. Conversely, if any monomial of $J$ is disjoint from $S$, it divides $e_{S^c}$, forcing $e_{S^c}\in J$. Thus (2) has the exact counting form

$$
\boxed{\dim H_C^p=\#\{S\subseteq[N]:|S|=p,\ e_S\notin J,\ e_{S^c}\notin J\}.}
\tag{3}
$$

In particular GCW is equivalent to the absence of such complementary pairs outside the closed window. This is equality of the cohomology Hilbert functions, rather than a semicontinuity estimate. It does not assert a canonical module isomorphism between $H_C$ and the monomial quotient.

## Restriction tower and exact deletion datum

**Proposition.** For every $q\le M\le N$,

$$
J_N\cap E_M=J_M.
\tag{4}
$$

**Proof.** Let $\pi:E_N\to E_M$ set the last $N-M$ variables to zero. In each fixed degree, every surviving monomial precedes every monomial involving a deleted variable. For a homogeneous $f$, therefore, $\pi f\ne0$ implies $\operatorname{LT}(\pi f)=\operatorname{LT}(f)$, whereas $\pi f=0$ implies $\pi\operatorname{LT}(f)=0$. Applying this observation to all homogeneous elements of an ideal gives

$$
\operatorname{in}(\pi I)=\pi(\operatorname{in}I)=\operatorname{in}I\cap E_M.
$$

Restriction $(E_N)_q\to(E_M)_q$ is surjective. The generic open defining $J_N$ therefore meets the inverse image of the generic open defining $J_M$. Apply the preceding identity to a form in their intersection. $\square$

This proves an abstract compatible tower. Its construction uses finite intersections for each pair of dimensions, and does not choose a single coefficient tuple satisfying infinitely many open conditions.

Write $n=N-1$, $x=e_N$, and split the monomial ideal as

$$
J_N=J_n\oplus xB_n,\qquad
B_n=(J_N:x)\cap E_n.
$$

Since $J_N$ is an ideal and is square zero,

$$
J_n\subseteq B_n\subseteq\operatorname{Ann}_{E_n}J_n.
\tag{5}
$$

Put $K_n=B_n/J_n$, $k_n(r)=\dim K_n^r$, and $h_n(p)=\dim H_C^p$ for generic $C$ on $n$ variables. Direct multiplication gives

$$
\operatorname{Ann}_{E_N}J_N/J_N
=\bigl(\operatorname{Ann}_{E_n}B_n/J_n\bigr)
\oplus x\bigl(\operatorname{Ann}_{E_n}J_n/B_n\bigr).
$$

The trace pairing on $E_n$ then gives the exact recurrence

$$
\boxed{h_N(p)=h_n(p)+h_n(p-1)-k_n(n-p)-k_n(p-1).}
\tag{6}
$$

The datum $K_n$ has a precise interpretation in the actual principal complex. For a generic pair $D\in(E_n)_q$, $F\in(E_n)_{q-1}$, write $C=D+xF$. Then

$$
\boxed{k_n(r)=\operatorname{rank}\bigl(F:H_D^{r-q+1}\longrightarrow H_D^r\bigr).}
\tag{7}
$$

To check the index, split the target degree $s$ by occurrence of $x$. Multiplication by $C$ gives

$$
\dim(I_C)_s
=\dim(I_D)_s+\dim(I_D)_{s-1}
+\operatorname{rank}\bigl(F:H_D^{s-q}\to H_D^{s-1}\bigr).
$$

Indeed, after projecting the image to its component without $x$, the remaining component is $x(F\ker D+\operatorname{im}D)$; evenness of $F$ makes its action descend to $H_D$. Compare with $\dim(J_N)_s=\dim(J_n)_s+\dim(B_n)_{s-1}$ and set $r=s-1$.

Thus the gin recurrence preserves the coefficient ranks that govern deletion. Formula (4) alone does not determine the colon quotient $K_n$. Replacing $K_n$ by an assumed maximal-rank value would reintroduce the unresolved hypothesis.

There is an exact intermediate module interpretation as well. Before taking the full monomial initial ideal, give the component without $x$ priority over the component with $x$. The resulting one-variable initial ideal of $(D+xF)$ is

$$
(D)\oplus x\bigl((D)+F\operatorname{Ann}(D)\bigr).
$$

Indeed, a product has the form $Da+x(Fa-Db)$; its leading component lies in $(D)$ unless $Da=0$, in which case its $x$-component lies in the displayed second ideal. The quotient of that second ideal by $(D)$ is literally $\operatorname{im}(F:H_D\to H_D)$ as a graded $E_n$-module. The fully monomial quotient in (7) retains its dimensions; no equality of its module structure with this actual image is asserted.

The tower also fails the usual covariance under injections of ordered sets. Its degree-$q$ part is the single monomial $e_1\cdots e_q$. The order-preserving injection $i\mapsto i+1$ sends this monomial to $e_2\cdots e_{q+1}$, which is outside the degree-$q$ part of $J_{N+1}$. Consequently (4) does not by itself define the covariant FI or OI ideal needed for an ordinary finite-generation theorem in those categories.

## First added generator and failed Betti equality

Suppose $v\mapsto Cv$ is injective on $(E_N)_1$. Then $I_C$ has one generator in degree $q$, $\dim(I_C)_{q+1}=N$, and no generator in degree $q+1$. Its initial ideal has one degree-$q$ monomial, whose degree-$(q+1)$ multiples number $N-q$. Every remaining degree-$(q+1)$ monomial is a new minimal generator. Hence

$$
\#G(\operatorname{in}I_C)_{q+1}=q.
\tag{8}
$$

This assertion needs only linear injection. For generic $C$, injection holds whenever $N\ge q+3$ by the accepted [uniform injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), applied at $p=1$.

Equations (4) and (8) give a genuine stabilization statement. Put $n_0=q+3$ and $m_0=e_1\cdots e_q$. The $q$ degree-$(q+1)$ minimal generators of $J_{n_0}$ remain minimal in $J_N$: any proper divisor appearing later would already lie in $J_{n_0}$ by (4). Since the total number remains $q$, there are no others. In fact

$$
(J_N)_{q+1}=(J_{n_0})_{q+1}
\oplus\operatorname{span}\{m_0e_j:n_0<j\le N\}.
\tag{9}
$$

The same hypotheses show why a componentwise-linear shortcut fails for the original principal ideal. The first syzygy module of $I_C$ is $\operatorname{Ann}(C)(-q)$. It is nonzero because $C^2=0$, but it has no relation with a linear coefficient because $\operatorname{Ann}^1(C)=0$. Thus $I_C$, generated in degree $q$, does not have a $q$-linear resolution and is not componentwise linear.

The exterior result of [Murai–Singla, *Rigidity of linear strands and generic initial ideals*, Theorem 4.7](https://arxiv.org/pdf/math/0608628), characterizes componentwise linearity by equality of the total Betti number of $E/I$ and $E/\operatorname{Gin}I$ at even one homological index $i\ge1$. Their graded Betti domination therefore makes the inequality strict at every positive index here:

$$
\beta_i^{E_N}(E_N/I_C)<\beta_i^{E_N}(E_N/\operatorname{Gin}I_C)
\qquad(i\ge1).
\tag{10}
$$

Already $\beta_{1,q+1}(E_N/I_C)=0$ and $\beta_{1,q+1}(E_N/\operatorname{Gin}I_C)=q$. The exact cohomology Hilbert model (3) is compatible with this strict Betti inflation.

## Unbounded generator degree in the generic tower

The stabilization (9) cannot extend to a finite list of generators for the entire tower. The following argument includes a contributor result on generic regularity and then converts it to a statement about $J_N$.

Put $k=\lfloor N/q\rfloor$ and $s=N-kq$. Decompose $kq$ variables into $k$ disjoint blocks of size $q$, let $\omega_i$ be their volume forms, and set $C_0=\sum_{i=1}^k\omega_i$. The remaining $s$ variables are spectators. The tensor-product complex gives

$$
\operatorname{Hilb}H_{C_0}(t)=\bigl((1+t)^q-1-t^q\bigr)^k(1+t)^s.
\tag{11}
$$

Each volume-form factor has cohomology exactly in degrees $1,\ldots,q-1$. Thus $H_{C_0}^a=0$ for $a<k$. Vanishing in this finite set of degrees is an open condition: the cohomology dimension is the dimension of its chain space minus the ranks of its two adjacent differentials. The generic form therefore also has $H_C^a=0$ for $a<k$.

For every $C$ of odd degree $q\ge3$, its cohomology is nonzero. In fact, if $P_C(t)=t^{-q}\operatorname{Hilb}I_C(t)$, then

$$
\operatorname{Hilb}H_C(t)=(1+t)^N-(1+t^q)P_C(t).
$$

Choose a complex root $\zeta$ of $\zeta^q=-1$ different from $-1$. Evaluation gives $(1+\zeta)^N\ne0$, so the cohomology polynomial cannot vanish identically.

Let $r_N$ be the first nonzero cohomology degree of a generic $C$. We have $r_N\ge k$. For every $a<r_N$, $\operatorname{Ann}(C)_a=(C)_a$, so

$$
(E_{N,+}\operatorname{Ann}(C))_{r_N}\subseteq(C)_{r_N}.
$$

A nonzero class in $H_C^{r_N}$ therefore gives a minimal generator of $\operatorname{Ann}(C)$ in degree $r_N$. The beginning of the minimal resolution of $E_N/(C)$ yields

$$
\beta^{E_N}_{2,q+r_N}(E_N/(C))>0,
\qquad
\operatorname{reg}_{E_N}(E_N/(C))\ge q+r_N-2\ge q+\lfloor N/q\rfloor-2.
\tag{12}
$$

For a strongly stable exterior ideal $J$, the Betti formula recorded in [Murai–Singla, Section 3, immediately before Lemma 3.4](https://arxiv.org/pdf/math/0608628), is

$$
\beta^{E_N}_{i,i+d-1}(E_N/J)
=\sum_{u\in G(J)_d}\binom{\max(u)+i-2}{i-1}.
$$

Together with graded Betti domination, (12) forces

$$
\boxed{G(J_N)_{q+r_N-1}\ne\varnothing,\qquad
\max\deg G(J_N)\ge q+\lfloor N/q\rfloor-1.}
\tag{13}
$$

The references above also supply strong stability of exterior generic initial ideals; the leading-term, deletion, cohomology, and first-syzygy arguments in this note are direct.

By (4), the union $J_\infty=\bigcup_{N\ge q}J_N$ is an ideal in $E_\infty=\Lambda(e_1,e_2,\ldots)$. Every finite-stage minimal generator remains minimal in this union: any divisor uses only its original variables, and would belong to that original stage by (4). The lower bound (13) therefore proves that $J_\infty$ is not finitely generated as an ordinary $E_\infty$-ideal. This is a statement about the actual generic principal tower, not merely a family of unrelated square-zero monomial ideals. It does not exclude a larger category with additional operations; such operations would need to be supplied and verified.

## Scope of the shifted constraint

Strong stability, square zero, the single degree-$q$ generator, and the $q$ extra degree-$(q+1)$ generators do not force concentration. Formula (11), now allowing any $k\ge2$ and $s\ge0$, gives an actual principal form on $N=kq+s$ variables with

$$
\min\operatorname{supp}H_{C_0}=k,
\qquad \dim H_{C_0}^k=q^k.
$$

It fails GCW whenever $kq+s>2k+q$. Its linear wedge map is injective, since the cohomology vanishes below degree $k$ and there is no boundary in degree one. Its generic initial ideal consequently satisfies all four listed structural constraints. For example, two cubic volumes and two spectators have $N=8$ and $\dim H^2=9$, outside the allowed window, whereas the accepted generic cubic form in eight variables satisfies GCW.

Taking $k>q$ additionally gives $\operatorname{Ann}^q(C_0)=\mathbb C C_0$, and taking $k$ arbitrarily large gives arbitrarily long initial exactness. These are special-form counterexamples to deductions from those limited hypotheses. They are not counterexamples to generic GCW and do not assert that their gins equal the generic $J_N$.

There is a stronger obstruction to using tower consistency plus a finite initialization. Fix any finite $M\ge q$, choose $k>\max\{q,\binom Mq\}$, and let $\mathcal S_{k,N}$ be the affine closure of the set of sums of at most $k$ decomposable $q$-forms on $N$ variables. This variety is irreducible and $\operatorname{GL}_N$-stable. Coordinate restriction maps it onto $\mathcal S_{k,M}$: projection maps sums to sums and hence maps their closure into the target closure, while inclusion in the first $M$ coordinates supplies a section. Generic initial ideals on these varieties therefore form an exact restriction tower by the proof of (4).

For every $N\le M$, each $q$-form is a sum of at most $\binom Nq\le k$ coordinate monomials. Thus $\mathcal S_{k,N}=(E_N)_q$, and this new tower agrees with the full-generic tower through dimension $M$. On the other hand, for $N\ge kq$, independent summand $q$-planes form a dense open subset of the parameter space for sums. Their image is the single $\operatorname{GL}_N$ orbit of the disjoint-volume form $C_0$ with $N-kq$ spectators, and this orbit is dense in $\mathcal S_{k,N}$. Formula (11) therefore gives the generic cohomology on this secant family. Its first degree remains $k$, so it fails GCW whenever $N>2k+q$, including arbitrarily large even dimensions.

Consequently no finite prefix, combined only with exact reverse-lex restriction compatibility, strong stability, square zero, and actual principal realizability, determines cofinal concentration. This comparison allows a smaller coefficient family in later dimensions; it does not preserve full-coefficient genericity or the growing generic initial-exactness bound used in (12). Any successful theorem must use additional information distinguishing the unrestricted generic family from these compatible secant families.

The resulting monotonicity is precise: reverse-lex restriction is exact, its first added generator degree stabilizes, and the full compatible tower has unbounded generator degree. The deletion quotient $K_n$ in (5)--(7) retains the actual coefficient-map ranks. Neither ordinary finite generation of this tower nor Betti equality with its principal precursor can provide the missing even-dimensional induction step.

## Review record

The coherent-order cancellation argument, annihilator equality, generator count, restriction tower, and stabilization were independently checked by the contributor `gin_annihilator_check`. The deletion identity (6), block-image formula, indices in (7), and intermediate degeneration were checked by `cone_extension`. The generic first-cohomology-degree and regularity argument (11)--(12) was supplied and independently checked by the `bgg_structure` branch. The finite-prefix secant-tower comparison was supplied by `generic_initial_audit`. This source still requires fresh whole-source review before aggregate promotion.
