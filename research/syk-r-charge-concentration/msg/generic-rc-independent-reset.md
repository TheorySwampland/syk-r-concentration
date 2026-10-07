# Generic descent obstruction test

Date: 2026-10-07. Lacia reread `ENTRY.md`, `input/README.md`, and the complete fixed `conj:RC` before choosing this mechanism. The chosen question was whether the universal complex acquires an obstruction after descent to the generic orbit: central stabilizer characters, Brauer indices, or a nonsplit middle pairing might prohibit the required ranks even though ordinary complex vector spaces permit them. This question was selected before comparison with the current result and side-route index. No coefficient-degree increment, residual-stratum extension, numerical scan, aggregate edit, or commit was performed.

## Outcome

This mechanism gives **no generic obstruction and no new concentration range**. More precisely, throughout the unresolved range $q\geq5$, $N>3q$:

* The generic stabilizer in $\mathrm{GL}_N$ is exactly the scalar subgroup $\mu_q$.
* Every Brauer-index divisibility condition on a residue is automatically satisfied by every required lower rank and central RC multiplicity.
* The entire GCW dimension profile can be realized by an abstract complex on the generic quotient gerbe. Thus the earlier abstract parity realization survives descent to the generic orbit, rather than existing only after extending to an algebraically closed field.
* The even-dimensional middle top-wedge pairing, after its natural line twist, is split over the invariant field. It gives no additional Witt-index obstruction.

The result closes this particular global-symmetry test. It does not establish that the abstract differential is multiplication by one exterior form. No bound on the actual generic cohomology has been obtained.

## Generic orbit

Put $W=\Lambda^q\mathbb C^N$, $G=\mathrm{GL}_N$, and $K=\mathbb C(W)^G$. Every unresolved parameter pair has $q\geq5$, $N>3q$, because the cubic theorem and the all-order range $N\leq3q$ are already accepted.

For these parameters, the $\mathrm{SL}_N$ representation of highest weight $\omega_q$ and its projective space are large: $q<N/2$ and

$$
\binom Nq\geq\binom N3>N^2.
$$

Theorem 2 and Table 1.1 of [Guralnick–Lawther, *Generic stabilizers in actions of simple algebraic groups*, version 5](https://arxiv.org/pdf/1904.13375v5), printed page 5, give trivial generic projective stabilizer after quotienting by the action kernel. The relevant exceptional exterior powers there are $A_8,\omega_3$ and $A_7,\omega_4$, neither in this range. Their kernel convention is on printed page 1. Thus the projective stabilizer in $\mathrm{SL}_N$ is its center. Every $g\in\mathrm{GL}_N$ fixing a generic vector $C\in W$ must consequently be scalar, and its scalar satisfies $\lambda^q=1$.

The effective group $G/\mu_q$ therefore acts generically freely. Over its rational quotient, the generic orbit is a $G/\mu_q$-torsor; the obstruction to lifting this torsor through

$$
1\longrightarrow\mu_q\longrightarrow G\longrightarrow G/\mu_q\longrightarrow1
$$

is a $\mu_q$-gerbe $\mathcal G$ over $K$. Write $\beta\in\operatorname{Br}(K)[q]$ for its Brauer class. The standard $N$-dimensional representation gives a weight-one bundle $\mathcal V$ on $\mathcal G$, and $\Lambda^p\mathcal V$ has central weight $p\bmod q$.

Here $K$ is the invariant field, not the full rational coefficient field. Keeping this distinction is necessary: the full coefficient field already trivializes the orbit and would hide the proposed descent obstruction.

## Automatic divisibility

For a residue $a$, let $\delta_a=\operatorname{ind}(a\beta)$. The category of finite-dimensional weight-$a$ bundles on $\mathcal G$ is equivalent to the category of finite-dimensional modules over a central simple algebra with Brauer class $a\beta$. It is semisimple, with one simple object up to isomorphism; that object's geometric rank is $\delta_a$. Thus the possible geometric ranks are exactly the nonnegative multiples of $\delta_a$.

The needed rank criterion is [Lieblich, *Twisted sheaves and the period-index problem*, Proposition 3.1.2.1(ii)](https://arxiv.org/pdf/math/0511244), and the weight convention is Definition 3.1.1.6. Equivalently, write the algebra as a matrix algebra over a central division algebra and use that its modules are direct sums of its unique simple module. No assertion that period equals index is needed.

Every term in one physical residue has the same weight, since $a+jq\equiv a\pmod q$. Consequently

$$
\delta_a\mid\binom N{a+jq}
$$

for every term. In particular,

$$
\delta_a\mid t_p(N,q),\qquad
\delta_a\mid\chi_a(N,q)
\qquad(p\equiv a\pmod q).
$$

This is the decisive arithmetic point. The target ranks and multiplicities are integral alternating sums of objects that already exist in the same twisted category. Computing the generic Brauer index more precisely cannot turn these conditions into an obstruction.

There is an additional simple reduction. The line $\det\mathcal V$ has weight $N$, so $N\beta=0$. Together with $q\beta=0$, this gives $\beta=0$ whenever $\gcd(N,q)=1$. In particular the twist is trivial at all three presently first uncovered pairs $(42,5)$, $(40,7)$, and $(32,9)$.

## Descended abstract realization

Fix a residue and write $b_j=\binom N{a+jq}$ for its finite chain of dimensions. First suppose its nearest central term has unique index $j_0$. Starting from the bottom, set

$$
r_{-1}=0,\qquad r_j=b_j-r_{j-1}\quad(j<j_0).
$$

Starting from the top, set $r_L=0$ and $r_{j-1}=b_j-r_j$ for $j>j_0$, where $L$ is the last term index. The dimensions are nondecreasing below their nearest central term and nonincreasing above it. The two recurrences therefore give nonnegative ranks no larger than the adjacent term dimensions. At the central term, the leftover rank is

$$
h_{j_0}=b_{j_0}-r_{j_0-1}-r_{j_0}
=(-1)^{j_0}\chi_a>0,
$$

by the exact index lemma. All other $h_j$ are zero. Every $r_j$ and $h_j$ is divisible by $\delta_a$.

In a tied residue, $N$ is odd and the two equal central dimensions have zero Euler index. Run the same recurrences on the two outer tails and choose the map between the central terms to be zero. The two remaining cohomology dimensions are equal, nonnegative, and divisible by $\delta_a$. Both occur at permitted GCW endpoints; fixed RC imposes no multiplicity there.

Let $T_a$ denote the simple weight-$a$ object. Since rank determines isomorphism class in this category, each actual term admits a decomposition

$$
\Lambda^{a+jq}\mathcal V
\simeq
T_a^{\oplus r_{j-1}/\delta_a}
\oplus T_a^{\oplus h_j/\delta_a}
\oplus T_a^{\oplus r_j/\delta_a}.
$$

Define the differential to identify the last summand with the first summand of the next term, and to kill the other summands. This is a square-zero degree-$q$ complex on the **actual descended term objects**, with all required GCW vanishings and RC multiplicities.

Equivalently, spreading its finitely many maps from the generic quotient gives rational $G$-equivariant square-zero degree-$q$ operators $D_C$ on a nonempty open part of $W$ with the target profile. Scalar equivariance even forces $D_{tC}=tD_C$. These are abstract operators; no claim of exterior-module linearity or polynomial dependence is made. This establishes a limitation of rational symmetry and descent alone, not a construction of an RC witness.

## Middle pairing

Semisimplicity alone would not settle a prescribed symmetric pairing: its Witt index might be smaller over $K$ than over an algebraic closure. That possible loophole can also be checked here.

Let $N=2m$, $s=(q+1)/2$, and set

$$
M=(\det\mathcal V)^s,
\qquad F=\Lambda^m\mathcal V\otimes M^{-1}.
$$

Since $sN=(q+1)m\equiv m\pmod q$, the bundle $F$ has weight zero and is an ordinary $K$-vector space. Its top-wedge pairing takes values in the ordinary line

$$
L=\det\mathcal V\otimes M^{-2}=(\det\mathcal V)^{-q}.
$$

Choose a basis of $L$. For odd $m$ the resulting nondegenerate pairing is alternating and hence split. For even $m$ it is symmetric. The gerbe has a splitting field of odd degree: take a finite Galois splitting field $E/K$, choose a Sylow $2$-subgroup $P$ of its Galois group, and put $K'=E^P$. Then $[K':K]$ is odd. The restricted class is killed by both odd $q$ and the power of two $[E:K']$, using restriction–corestriction, so it vanishes. The Kummer sequence over a field identifies $H^2(K',\mu_q)$ with $\operatorname{Br}(K')[q]$, so the gerbe is neutral over $K'$.

Over $K'$, the form on $F$ is a scalar multiple of the usual middle exterior pairing. Complementary $m$-subsets of a $2m$-element basis form hyperbolic planes; no subset equals its complement. Thus that symmetric form is hyperbolic. Odd-degree descent of isometry, [Gille–Neher, *Springer's odd degree extension theorem for quadratic forms over semilocal rings*, Corollary 2.8(iii)](https://arxiv.org/pdf/2101.12553v2), implies that it was hyperbolic over $K$ already.

The rank demanded of an incoming isotropic boundary therefore meets no additional Witt bound. Its central complement has even prescribed dimension, since

$$
|\chi_{m\bmod q}|=
\binom{2m}{m}+2\sum_{k\geq1}(-1)^k\binom{2m}{m-kq}
$$

and the central binomial coefficient is even. The abstract realization can therefore also retain the adjoint signs of top-wedge duality: pair each non-self-dual residue with its reflected residue and use the signed adjoint differential there; in the even-dimensional self-dual residue use an isotropic middle boundary of the required rank in the split pairing and its adjoint outgoing map; in the odd-dimensional self-dual residue retain the zero middle map and dual outer tails. All these choices are over the generic gerbe. They preserve square-zero because the middle boundary is isotropic, or because the middle map is zero. This does not analyze the actual coefficient-dependent endpoint form in odd dimension; that form is in the omitted zero-index residue anyway.

## Comparison and decision

The [earlier parity audit](parity-audit.md) already realizes the profile abstractly over $\mathbb C$ with top-pairing symmetry. The present addition is the generic-orbit descent test: Brauer divisibility and the middle Witt obstruction do not defeat that realization over the invariant field. The [critical invariant note](critical-pfaffian-invariant.md) studies invariant degrees and a particular endpoint Pfaffian scalar; it does not contain this residue-wise descent argument. The current result and side-route index were checked for overlap, including the invariant and generic-obstruction entries.

An independent contributor checked the central-simple-algebra argument, warned that a prescribed pairing needs its own Witt check, and verified the determinant twist and odd-degree descent used above. No new whole-source acceptance campaign is requested for this bounded negative route.

The tested hypothesis was that generic stabilizer/descent data force a forbidden rank or an insufficient isotropic dimension. It fails throughout the remaining parameter range. Further work on this branch would need an obstruction that uses the actual multiplicative structure $D_C(\alpha)=C\wedge\alpha$, including the compatibility of all degrees with that one form. Neither symmetry, descent, nor their full rank divisibility alone supplies such an obstruction or a uniform estimate. The branch should stop here unless that additional structure yields a new concrete invariant.
