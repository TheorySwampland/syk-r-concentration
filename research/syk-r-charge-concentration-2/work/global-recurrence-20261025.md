# Equivariant extension obstruction

Date: 2026-10-25. Author: Lacia research team. Status: new symbolic theorem, awaiting independent review. This note gives an obstruction to a class of uniform dimension-extension constructions. It does not prove or refute generic RC. The [entry](../ENTRY.md), [specified proposition](../input/39-syk-r-charge-concentration.md), and input authority were read in full. No finite parameter instance, enumeration, or numerical rank calculation was used. The Markdown style skill is applied.

The result concerns actual exterior coefficients, rather than the indices of a proposed transfer. A rational rule preserving the full change-of-basis symmetry of its input cannot manufacture any mixed old/new coefficient. For a two-variable extension from an even dimension, this forces two spectators and makes RC impossible for the output. Allowing finitely many algebraic choices requires a quantified nontrivial cover. Independent symplectic data, a frame, or other symmetry-breaking data lies outside the obstruction.

## Scalar stabilizer

Let $q\ge3$ be odd, let $V$ have dimension $n$, and let $U$ be a fixed auxiliary vector space on which $GL(V)$ acts trivially. Allow any positive number $r$ of input coefficients, with diagonal action on

$$
X=(\Lambda^q V)^r.
$$

The same proof applies to any irreducible invariant subvariety of $X$ on which a rational rule is defined. Suppose

$$
F:X\dashrightarrow\Lambda^q(V\oplus U)
\tag{1}
$$

is a rational $GL(V)$-equivariant map. Write its actual coefficient components as

$$
F=\sum_{j=0}^qF_j,
\qquad
F_j\in\Lambda^{q-j}V\otimes\Lambda^jU,
\tag{2}
$$

with zero exterior powers omitted.

**Theorem 1.** Every mixed component vanishes identically:

$$
\boxed{\quad F_j=0\qquad(1\le j\le q-1).\quad}
\tag{3}
$$

Consequently $F=F_0+F_q$ is a disjoint sum, even when its two summands depend rationally on all the input coefficients. In particular, if $\dim U<q$, then $F$ is supported entirely on $V$.

**Proof.** The scalar subgroup

$$
\mu_q=\{\zeta I_V:\zeta^q=1\}\subset GL(V)
\tag{4}
$$

fixes every point of $X$, not merely a general point. It acts on the $j$th target component by $\zeta^{q-j}$. Equivariance therefore gives an identity of rational maps

$$
F_j=\zeta^{q-j}F_j
\qquad(\zeta^q=1).
\tag{5}
$$

For a primitive $q$th root $\zeta$, its scalar is different from one whenever $1\le j\le q-1$. Thus $F_j=0$. This is a function-field argument, so denominators and the choice of a domain of regularity do not provide an escape. Equivalently, one may intersect the finitely many dense domains on which (5) is defined. $\square$

In particular a normalized extension with $F_0(\beta)=\beta$ has the form

$$
F(\beta)=\beta+D(\beta),\qquad D(\beta)\in\Lambda^qU.
\tag{6}
$$

The theorem does not require polynomiality, linearity in the coefficient, a generic-stabilizer theorem, or any assumption on the input cohomology. Adding a second or further degree-$q$ coefficient on the same $V$ does not remove the scalar stabilizer and hence does not change the conclusion.

The existing [generic-stabilizer discussion](obstruction-route.md#generic-stabilizer) records the subgroup $\mu_q$ while excluding a different nonabelian obstruction to cohomology. The extension conclusion (3) uses that ubiquitous subgroup directly and does not use the stronger generic-stabilizer assertion.

## Failure of the two-variable step

Here is the cohomological consequence needed for an all-dimensional induction. For an actual $q$-form $C$ on an $n$-dimensional space, with $n\ge q$, let

$$
\mu(C)=\min\{p:H_C^p\ne0\},
\qquad
\delta(C)=n-2\mu(C).
\tag{7}
$$

Top-wedge duality makes $\delta(C)$ the distance between the lowest and highest nonzero cohomology degrees. The nonzero cohomology needed to define (7) follows, for example, from the nonzero residue indices in even dimension.

For even $n$, every one of the $q$ residue indices is nonzero, as recorded in the [specified proposition](../input/39-syk-r-charge-concentration.md). Thus at least $q$ distinct degrees have nonzero cohomology, for every actual $C$. They lie in an interval of width $\delta(C)$, so

$$
\delta(C)\ge q-1.
\tag{8}
$$

Adding $k$ spectator variables gives the exact complex tensor product

$$
H_C(V\oplus U)\cong H_C(V)\otimes\Lambda U,
\qquad
\delta_{V\oplus U}(C)=\delta_V(C)+k.
\tag{9}
$$

This is an identity of actual cohomology groups, not a rank or Euler estimate.

**Corollary 2.** Let $n\ge q$ be even and $\dim U=2$. Every output of a map (1), wherever defined, fails RC in dimension $n+2$.

Indeed $2<q$, so Theorem 1 makes every output a two-spectator coefficient. Equations (8)–(9) give width at least $q+1$. In the even target dimension RC requires support in its $q$ central degrees, an interval of width $q-1$. The output therefore has actual cohomology outside that interval. This applies even if the old component $F_0$ is allowed to change rationally and even if the input coefficient is already an RC witness.

For a normalized extension from an old RC witness, the failure is particularly explicit. Write

$$
p=\frac{n-q+1}{2}.
$$

Its nonzero bottom group $H_\beta^p$ is retained as a direct summand of the output cohomology. The allowed bottom degree in dimension $n+2$ is $p+1$. Thus that same group is forbidden at the next even step.

For larger $U$, (6) is still a disjoint sum. The [existing exact width calculation](uniform-wall-bootstrap.md#exact-limit-of-disjoint-seed-transfer) applies pointwise:

$$
\delta(\beta+D)=\delta(\beta)+\delta(D).
\tag{10}
$$

Dependence of $D$ on $\beta$ does not change this identity. Therefore the earlier obstruction to unbounded constructions from a finite stock of disjoint seeds and spectators applies to any such natural rule whose possible seed dimensions remain bounded. This last conclusion uses the already established disjoint-width theorem; Theorem 1 supplies its new equivariant hypothesis.

## Nontrivial auxiliary action

A determinant line or another representation can change how the scalar subgroup acts on the auxiliary variables. There is nevertheless an infinite family of dimensions where a bounded auxiliary representation cannot help.

**Theorem 3.** Suppose $q\mid n$, and let $U$ be any algebraic representation of $GL(V)$ with $\dim U<n$. Then the subgroup (4) acts trivially on $U$. Accordingly (3) remains valid for equivariant rational maps (1), with this possibly nontrivial auxiliary representation.

**Proof.** The restriction of $U$ to $SL(V)$ is trivial. To see this without a representation classification, its differential is a Lie-algebra homomorphism

$$
\mathfrak{sl}_n\longrightarrow\mathfrak{gl}(U).
$$

The kernel is an ideal in the simple Lie algebra $\mathfrak{sl}_n$. A nonzero map would be injective, which is impossible because

$$
n^2-1>(\dim U)^2\qquad(\dim U<n).
$$

The differential is therefore zero, and the connected group $SL(V)$ acts trivially. Since $q\mid n$, every $\zeta I_V\in\mu_q$ has determinant $\zeta^n=1$ and lies in $SL(V)$. It acts trivially on $U$. The proof of Theorem 1 now applies unchanged. $\square$

For a two-variable induction, $\dim U=2<n$ once $n\ge q+1$. The even sequence $n,n+2,n+4,\ldots$ contains infinitely many multiples of every odd $q$. Hence even allowing an arbitrary algebraic $GL(V)$ action on the two auxiliary directions cannot produce a rational equivariant RC induction at every even step. At each old dimension divisible by $q$, the output is forced to have two spectators and Corollary 2 applies.

This conclusion does not exclude a construction carrying independent data from earlier steps; those data change the parameter space and its stabilizer. It also does not exclude auxiliary spaces whose dimension grows to at least $n$.

## Finite algebraic choice

Single-valued rationality can be weakened in a controlled way. Keep $U$ trivial, and let

$$
\Gamma\subset X\times\Lambda^q(V\oplus U)
\tag{11}
$$

be an irreducible invariant correspondence whose projection to $X$ is dominant and generically finite of degree $d$. Characteristic zero lets us work on a dense open with $d$ distinct points in every fiber. Let $J\subset\{1,\ldots,q-1\}$ be the set of mixed levels that are not identically zero on $\Gamma$.

**Theorem 4.** If $J\ne\varnothing$, then

$$
\boxed{\qquad
\frac{q}{\gcd(q,\{j:j\in J\})}\ \mid\ d.
\qquad}
\tag{12}
$$

In particular, an active mixed level $j$ forces $q/\gcd(q,j)\mid d$. If $q$ is prime, every equivariant finite choice with a mixed output has at least $q$ branches. If some active level is relatively prime to $q$, the same $q$-branch bound holds for composite $q$.

**Proof.** Shrink the base so that all its fiber points are in the locus where exactly the levels $J$ are active. This is possible: every identically nonzero component has a proper zero locus in the irreducible $\Gamma$, and the image of that locus is nondense under a generically finite projection. The group $\mu_q$ preserves each fiber because it fixes the input. At an output $F$, its stabilizer consists exactly of the $\zeta\in\mu_q$ satisfying

$$
\zeta^j=1\qquad(j\in J).
$$

The levels $0,q$ impose no further condition. Thus every orbit in the fiber has cardinality $q/\gcd(q,J)$. The $d$-point fiber is a disjoint union of such orbits, proving (12). $\square$

The statement also applies to a projective output normalized by a nonzero old component $F_0=\beta$: a projective scalar fixing that component must be one, so passing to the output line does not shorten the orbit. Without that normalization, projective output requires a separate stabilizer calculation and is not included here.

No assertion is made that a cover of the permitted degree exists or yields RC. The divisibility condition records the minimum algebraic branching needed merely to create mixed physical coefficients.

## Extra datum

The obstruction explains a precise distinction among extension mechanisms.

* A fixed basis, fixed coordinate vector, independent covector, independent symplectic form, or other auxiliary tensor can break the stabilizer in (4). Such constructions are not constrained by Theorem 1.
* A rational equivariant attempt to choose a two-form from degree-$q$ coefficient data alone cannot do so. For a map $\omega:X\dashrightarrow\Lambda^2V$, (4) gives $\omega=\zeta^2\omega$. Odd $q\ge3$ forces $\omega=0$. In particular it cannot produce a symplectic form.
* For the pair $(\beta,\omega)$ with a nonzero two-form, the scalar stabilizer is $\mu_q\cap\mu_2=\{1\}$. Thus genuinely independent symplectic data removes this specific obstruction. Existence and cohomological effectiveness of its mixed extension remain separate questions.
* A finite equivariant collection of candidate mixed coefficients can evade single-valuedness only subject to (12). A positive-dimensional family of candidates is also outside the finite-cover assertion.

The full coefficient genericity in RC is entirely compatible with these evasions. A construction may freely choose coordinates or independent structure, prove a witness, and then use rank openness in the full coefficient space. The theorem rules out rational constructions that insist on preserving the stated input symmetry; it does not rule out arbitrary algorithms, the current symplectic construction, or the RC proposition itself.

## Consequence for continuation

An all-$N$ argument based on actual dimension extension must specify where its mixed coefficients come from. They cannot be recovered by a single-valued rational equivariant operation on any collection of old degree-$q$ coefficients alone. At the two-variable step this is a complete obstruction, before any rank estimate is considered. Independent structure, controlled algebraic branching, a positive-dimensional choice, or an auxiliary representation of growing dimension is necessary to leave the excluded class.

The proof of RC still requires a rank or exactness theorem for one of those allowed constructions. The present deduction identifies an intrinsic limitation of symmetry-preserving automatic induction, with no numerical calculation and no claim of a generic counterexample.
