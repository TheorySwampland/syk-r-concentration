# Generic initial complement and tower review

Date: 2026-10-06. Reviewer: Lacia (`/root/upstream_map/uniform_eight_fresh_review/bounded_block_check`). Verdict: **PASS for the complete analytic source**, bound to SHA-256 `e019dc18d90881217c199dffa9732b3651710b396d96d2191a5ec247b68cb496`.

The annihilator degeneration and complement count are exact. Reverse-lex restriction gives the stated compatible tower, while its deletion quotient retains the actual multiplication ranks. The first added generator count, strict Betti inequality, generic regularity lower bound, and unbounded generator degree all follow with the displayed indices. The secant comparison proves the stated obstruction to drawing cofinal conclusions from a finite prefix and the listed structural properties. No correction to the frozen source is required.

## Review boundary

The complete frozen [main source](generic-initial-complement-and-tower-obstruction.md) was read after the author's final-freeze confirmation. The reviewer did not contribute to its derivation, contributor check, or wording revision. A separate uninvolved component check by `/root/upstream_map/uniform_eight_fresh_review/bounded_block_check/check_lower_kernel` independently passed the restriction, deletion, and secant-tower arguments. The present review independently checks those arguments and the rest of the source.

The following complete local texts were read, and their current hashes were recomputed:

| Source or review | SHA-256 |
| --- | --- |
| [Main source](generic-initial-complement-and-tower-obstruction.md) | `e019dc18d90881217c199dffa9732b3651710b396d96d2191a5ec247b68cb496` |
| [Uniform injection source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| [Complete injection review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-generator-gap-review.md) | `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be` |

The local theorem supplies generic linear injection at $N\ge q+3$ by taking $p=1$. Its reviewed short-range conclusion also supplies the generic cubic GCW comparison at dimension eight. Neither use requires a new finite certificate.

The primary literature was checked directly in [Murai--Singla, *Rigidity of linear strands and generic initial ideals*, arXiv:math/0608628v2](https://arxiv.org/pdf/math/0608628v2). The cited exterior strong-stability statement is on printed page 10. The formula immediately before Lemma 3.4, on page 11, is exactly

$$
\beta^E_{i,i+d-1}(E/J)
=\sum_{u\in G(J)_d}\binom{\max(u)+i-2}{i-1}
\qquad(i\ge1).
$$

Theorem 4.7 on page 14 characterizes componentwise linearity by equality of the total Betti number at some positive homological index. Its proof explicitly states the graded Betti domination used here. These statements apply over $\mathbb C$ and use exterior-algebra Betti numbers, not polynomial-ring Betti numbers. All three relevant pages were also rendered and visually checked. The downloaded versioned PDF had SHA-256 `e71f352cf0f2bb59aefa719183146f4aa21c0f680411f06405af24ac00d2714a`.

Only this new review file was authored. No reviewed source, immutable input, aggregate, or commit was changed. No numerical rank calculation or certificate replay was performed.

## Exact annihilator model

The coherent-order hypothesis is sufficient for the leading-product argument. If the leading monomials $u,v$ are disjoint, every other term pair has strictly smaller product in the ambient ordinary polynomial order. Overlapping exterior products vanish; a surviving pair cannot recreate the leading product. Thus the leading coefficient of $ab$ cannot cancel, proving

$$
\operatorname{in}(\operatorname{Ann}I)
\subseteq\operatorname{Ann}(\operatorname{in}I).
$$

The dimension argument upgrades this inclusion to equality. The annihilator is the orthogonal complement of $I$ under the top-degree trace pairing: a nonzero product can be extended by a complementary monomial, and the resulting multiplier of an element of $I$ remains in $I$. Consequently its degree-$p$ dimension is $\binom Np-\dim I_{N-p}$. Initial ideals preserve the dimensions in each degree, so both sides of the inclusion have equal Hilbert functions.

For the odd principal ideal, $I_C\subseteq\operatorname{Ann}I_C$. Taking initials and using the equality therefore makes $J$ square zero. Subtraction of the two Hilbert functions proves the exact cohomology Hilbert identity. A monomial $e_S$ annihilates $J$ precisely when $e_{S^c}$ is outside $J$, since every monomial disjoint from $S$ divides its complement. Removing the monomials already in $J$ gives the stated complementary-pair count. This establishes an equality of graded dimensions; the source correctly makes no canonical module-isomorphism claim.

The identification of the generic-coefficient initial ideal with the generic initial ideal is also valid. The two relevant nonempty opens in $\operatorname{GL}_N$ intersect. In particular, the source does not require its original coordinate system to be a generic-coordinate system for every coefficient.

## Restriction and deletion

Within a fixed degree, reverse lexicographic order places every monomial avoiding the deleted last variables above every monomial using one of them. Hence a nonzero projection preserves the leading monomial of a homogeneous polynomial. Applying this to all homogeneous elements proves the restriction identity for an arbitrary homogeneous ideal. Surjectivity of coefficient restriction then allows a finite open intersection, giving $J_N\cap E_M=J_M$. No infinite intersection or compatible infinite coefficient vector is needed.

For adjacent tower stages, with $n\ge q$ and $N=n+1$, the decomposition

$$
J_N=J_n\oplus xB_n
$$

has $J_n\subseteq B_n$ by the ideal property and $B_n\subseteq\operatorname{Ann}J_n$ by square zero. Direct multiplication gives

$$
\operatorname{Ann}J_N
=\operatorname{Ann}B_n\oplus x\operatorname{Ann}J_n.
$$

Taking the quotient and using the trace pairing yields exactly

$$
h_N(p)=h_n(p)+h_n(p-1)-k_n(n-p)-k_n(p-1).
$$

The actual coefficient calculation has the correct sign and degree shifts. For $C=D+xF$, multiplication on $a+xb$ is $Da+x(Fa-Db)$. After projecting the image to the part without $x$, its kernel consists of $x(F\operatorname{Ann}D+\operatorname{im}D)$. Quotienting by $\operatorname{im}D$ gives the induced $F$-image on cohomology. In target degree $s$, this is the map from $H_D^{s-q}$ to $H_D^{s-1}$; setting $r=s-1$ gives the source's formula for $k_n(r)$.

The intermediate single-variable degeneration has the same second ideal and therefore the same actual image module. The subsequent fully monomial quotient is asserted to preserve its dimensions, which is justified. The source does not replace that assertion by an unsupported equality of module structures.

The covariance obstruction is concrete: the unique generic degree-$q$ monomial is $e_1\cdots e_q$, and the shift injection sends it to a different degree-$q$ monomial outside the next ideal. Restriction compatibility consequently does not supply an FI or OI ideal structure.

## Added generator and Betti inequality

Linear injection gives $\dim(I_C)_{q+1}=N$. The one degree-$q$ leading monomial has exactly $N-q$ distinct multiples in degree $q+1$. Since there are no lower-degree generators, the remaining $q$ monomials in that degree are new minimal generators. This proves the count for any coefficient satisfying the stated linear-injection hypothesis.

For the generic tower, the accepted injection theorem applies from $n_0=q+3$ onward. A minimal generator at $n_0$ cannot acquire a new divisor later: its divisor uses only its original variables and would already belong to $J_{n_0}$ by restriction. Since the total count remains $q$, all degree-$(q+1)$ added generators stabilize. The only additional monomials in that degree are the displayed new multiples of $e_1\cdots e_q$.

The principal ideal is not componentwise linear under the same injection hypothesis. Its relation module is $\operatorname{Ann}(C)(-q)$, which is nonzero but has no linear-coefficient relation. A minimal relation therefore has coefficient degree at least two, so the ideal cannot have a $q$-linear resolution. The literature criterion and graded domination then give strict total Betti inequality at every positive homological index. In particular, the explicit degree-$(q+1)$ difference at index one agrees with the generator count. No reversal of Betti domination is used.

## Generic regularity and unbounded generator degree

The disjoint-volume tensor formula is exact, including spectators and incoming boundaries. With $k=\lfloor N/q\rfloor$, it provides a coefficient whose cohomology vanishes in every degree below $k$. The finite collection of vanishing conditions is open, so the generic first cohomology degree $r_N$ satisfies $r_N\ge k$.

The root-of-unity identity proves that cohomology is nonzero for every coefficient. The polynomial $t^{-q}\operatorname{Hilb}I_C$ has no negative powers. At a root of $t^q=-1$ other than $-1$, the alleged zero cohomology polynomial would equal $(1+t)^N\ne0$, a contradiction. Thus $r_N$ is defined.

The minimal-generator argument retains the incoming ideal. For $a<r_N$, exactness says $\operatorname{Ann}(C)_a=(C)_a$. Every degree-$r_N$ product of a positive-degree exterior element with a lower annihilator element consequently lies in $(C)_{r_N}$. A nonzero cohomology class in degree $r_N$ is therefore outside $E_{N,+}\operatorname{Ann}(C)$ and gives a minimal annihilator generator. The initial resolution terms then give

$$
\beta^{E_N}_{2,q+r_N}(E_N/(C))>0,
\qquad
\operatorname{reg}_{E_N}(E_N/(C))\ge q+r_N-2.
$$

Graded Betti domination transfers that nonzero entry to the generic initial quotient. At homological index two, the strongly stable formula associates its internal degree $q+r_N$ to generator degree $q+r_N-1$. This checks the shift in the source and proves

$$
G(J_N)_{q+r_N-1}\ne\varnothing,
\qquad
\max\deg G(J_N)\ge q+\lfloor N/q\rfloor-1.
$$

Every finite-stage minimal monomial generator remains minimal in the union, again because all its divisors use the original variables. The union is an ideal: any finite multiplication can be performed at a sufficiently large common stage. Its unbounded minimal-generator degrees therefore exclude ordinary finite generation over $E_\infty$.

## Finite-prefix scope

For $k\ge2$ disjoint volumes with $s$ spectators, the first cohomology term is exactly $q^kt^k$. The linear wedge map is injective, and the corresponding generic initial ideal satisfies the stated strong stability, square-zero, and generator-count constraints. The inequality $kq+s>2k+q$ places that nonzero class strictly below the GCW window. The cubic example at $N=8$ is correct, and taking $k>q$ indeed gives $\operatorname{Ann}^q(C_0)=\mathbb C C_0$. These are specialized coefficients, as the source emphasizes.

The stronger comparison has the required quantifiers. For a fixed finite $M$, take the specified fixed integer $k>\max\{q,\binom Mq\}$. The closure of sums of at most $k$ decomposable forms is irreducible because it is the closure of the image of an irreducible vector-parameter space. It is stable under $\operatorname{GL}_N$. Coordinate restriction maps it onto the corresponding smaller secant family: projection preserves decomposability or gives zero, and coordinate inclusion supplies a section. The same finite-open argument therefore gives an exact generic-initial restriction tower on these families.

For $q\le N\le M$, coordinate monomial expansion uses at most $\binom Nq\le k$ summands, so the secant family is the full coefficient space and its generic tower agrees with $J_N$. For $N\ge kq$, the parameter locus where all $kq$ vectors are independent is nonempty and open. Its image is precisely the single $\operatorname{GL}_N$ orbit of the disjoint-volume form, and that orbit is dense in the secant family. Its cohomology is therefore the generic cohomology of that family.

The large-dimension conclusion is used in this $N\ge kq$ regime. Since $k>q\ge3$ gives $kq>2k+q$, every such dimension already violates the lower GCW bound, including arbitrarily large even dimensions. No claim about the generic cohomology in the intermediate range $N<kq$ is needed.

This proves the stated failure of deductions based only on a finite prefix and the listed compatibility and realizability properties. It permits a proper coefficient family at later dimensions. It neither identifies that later family with the unrestricted generic principal family nor preserves the growing generic initial-exactness estimate used for the unrestricted regularity bound. The source states this distinction explicitly.

## Accepted conclusion

The complete source passes at the bound hash. It proves an exact generic-initial complement model, exact restriction and deletion statements, strict Betti inflation under linear injection, unbounded generator degree in the actual generic tower, and the specified finite-prefix comparison obstruction. It supplies no new concentration parameter, generic counterexample, or successful cofinal induction. The actual deletion ranks remain additional information that the tower alone does not determine.
