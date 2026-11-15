# The minimum primitive-evaluation locus is a Grassmannian

Date: 2026-11-15. Status: the all-plane rank, complete first-order tangent calculation, projective minimum-rank scheme, and an explicit larger interval with the same reduced locus have algebraic derivations, pending independent review. The result classifies the smallest evaluation-rank stratum and gives a uniform rank gap away from it. Strata beyond that gap and their full incidence bounds remain separate.

The [entry](../ENTRY.md) was reread in full. The actual evaluation family and primitive target are those of [the symplectic-power seed](symplectic-power-seed.md); the [exact highest-line rank theorem](primitive-highest-evaluation-rank.md) supplies the sharp minimum and the Borel reduction. The all-plane branching and fixed duality below were developed with the parent seed branch. No finite physical parameter enumeration or numerical rank calculation is used.

## Actual family and a fixed exterior dual

Let $a\ge2$, $n\ge a+1$, and let $Z$ be symplectic of dimension $2n$. Put

$$
s=a+1,\qquad R=a-1,\qquad
k=n-a+1=n-s+2.
$$

For a source $b=(b_0,b_1)\in\Lambda^sZ\oplus\Lambda^{s-1}Z$, the actual coefficient evaluation is

$$
F_b(c_0,c_1)=\pi(c_1b_0-c_0b_1),
\qquad
c_0\in\Lambda^{n-1}Z,\quad c_1\in\Lambda^{n-2}Z,
\tag{1}
$$

where $\pi$ is projection onto $L^RP^kZ$ in degree $n+a-1$.

There is a fixed dual description for arbitrary $b$, not only a highest source. Top-wedge duality pairs $L^RP^kZ$ perfectly with $P^kZ$. Every other Lefschetz summand in degree $n+a-1$ pairs to zero with $P^kZ$. Consequently

$$
\langle\phi,F_b(c_0,c_1)\rangle
=\operatorname{top}(c_1b_0\phi-c_0b_1\phi).
$$

The coefficient spaces pair perfectly with degrees $n+2$ and $n+1$. Thus the transpose of (1), under fixed perfect pairings, is exactly

$$
\boxed{
A_b:P^kZ\longrightarrow\Lambda^{n+2}Z\oplus\Lambda^{n+1}Z,
\qquad
A_b\phi=(b_0\phi,-b_1\phi).
}
\tag{2}
$$

All determinantal rank conditions and their first-order tangent conditions are preserved by this transpose. No Hodge operator, source-dependent inverse, or replacement of the primitive projection is needed.

The sharp minimum from the exact rank theorem is

$$
\boxed{
r_{\min}=\rho_s(n,k)
=\binom{2n-s}{k}-\binom{2n-s}{k-s-2}.
}
\tag{3}
$$

It is attained at $b_*=(e_1\cdots e_s,0)$ for an isotropic $s$-plane $E$.

## Every decomposable plane has this same rank

Let $b_0$ be the volume of an arbitrary $s$-plane, whose restricted symplectic form has rank $2t$. Write $s=2t+r$ and choose a symplectic decomposition

$$
Z=Y\oplus(E_r\oplus F_r)\oplus X,
\qquad
\dim Y=2t,\quad \dim X=2M,\quad M=n-t-r,
$$

such that the plane is $Y\oplus E_r$. Multiplication by its volume retains exactly the projection of $P^kZ$ to the quotient $F_r\oplus X$. This quotient has dimension $2M+r=2n-s$.

Fix an $F_r$-subset $I$ of size $i$. Its vector $f_I$ is primitive in the removed block $Y\oplus(E_r\oplus F_r)$ and has Lefschetz string length $t+r-i$. An $X$ component of the quotient has the form

$$
f_I L_X^v\psi,\qquad
\psi\in P^{k-i-2v}X.
$$

It has a primitive lift precisely when the two Lefschetz strings admit the primitive coupling of order $v$. Their exact inequalities are

$$
\boxed{
\max(0,k-i-M)\le v\le
\min\left(t+r-i,\left\lfloor\frac{k-i}{2}\right\rfloor\right).
}
\tag{4}
$$

The coupled primitive has a nonzero coefficient on its removed-block vacuum, so every component in (4) is attained. Other removed-block primitives already contain a $Y$ or $E_r$ variable and have zero vacuum projection; raising them cannot remove that variable. Thus (4) also exhausts the quotient image.

The primitive dimension sum for that $F$-subset telescopes to

$$
\binom{2M}{k-i}
-\binom{2M}{k-i-2(t+r-i+1)}.
$$

This remains valid when $k-i>M$: reflection of the first binomial around $M$ gives the required initial primitive degree. Binomial coefficients outside their usual range are zero.

Summing over the $\binom ri$ subsets and applying Vandermonde twice gives

$$
\begin{aligned}
\operatorname{rank}(b_0\wedge-:P^kZ\to\Lambda^{k+s}Z)
&=\sum_i\binom ri
\left[
\binom{2M}{k-i}
-\binom{2M}{k-2t-2r-2+i}
\right]\\
&=\boxed{\binom{2n-s}{k}-\binom{2n-s}{k-s-2}}
=r_{\min}.
\end{aligned}
\tag{5}
$$

In particular the minimum locus contains the entire ordinary Grassmannian $\operatorname{Gr}(s,Z)$ in the first source summand. It is not restricted to isotropic planes.

## The full second-source tangent is excluded

For a linear matrix family, the tangent condition to rank at most $r_{\min}$ at $b_*$ is

$$
\delta F(\ker F_{b_*})\subseteq\operatorname{im}F_{b_*}.
\tag{6}
$$

The base map ignores $c_0$, so its kernel contains the entire first coefficient summand. On those coefficients the derivative is $-\pi(c_0\delta b_1)$, independently of $\delta b_0$.

The exact highest-line theorem restricted to the second source summand gives the minimum rank $\rho_{s-1}(n,k)$ for every nonzero $\delta b_1$. It is strictly larger than (3), because

$$
\boxed{
\Delta_{n,s}:=\rho_{s-1}(n,k)-\rho_s(n,k)
=\binom{2n-s}{k-1}-\binom{2n-s}{k-s-1}>0.
}
\tag{7}
$$

Both lower indices lie below the binomial midpoint, the first is strictly larger, and $k\ge2$. Hence that image cannot lie in $\operatorname{im}F_{b_*}$. Every tangent direction satisfies

$$
\boxed{\delta b_1=0.}
\tag{8}
$$

This argument also gives a quantitative normal bound: any direction with $\delta b_1\ne0$ has first determinantal normal rank at least $\Delta_{n,s}$, even if $\delta b_0$ is also varied. The entire $c_0$ summand is available in the old kernel, and its image modulo the old image loses at most $r_{\min}$ dimensions.

## A primitive monomial detects every extra first-source tangent

Use a symplectic basis $e_1,\ldots,e_n,f_1,\ldots,f_n$ with $E=\langle e_1,\ldots,e_s\rangle$. Suppose $\delta b_0$ has a nonzero basis monomial $u$ containing at most $s-2$ of the selected $e_i$. There are at least two missing vectors among $e_1,\ldots,e_s$.

Choose two missing vectors $e_i,e_j$. We construct an isotropic basis monomial $\phi$ of degree $k=n-s+2$ such that

$$
e_i\mid\phi,\qquad e_j\nmid\phi,\qquad
\operatorname{supp}\phi\cap\operatorname{supp}u=\varnothing.
\tag{9}
$$

Here is the complete availability count.

* If some missing $e_j$ has $f_j\notin u$, choose that $j$. Forbid the variables of $u$ and also $e_j$. A fully forbidden symplectic pair must already have both variables in $u$, so there are at most $\lfloor s/2\rfloor\le s-2$ such pairs.
* If every missing $e_j$ has $f_j\in u$, let the number of missing selected vectors be $m\ge2$. The monomial $u$ has exactly $s-m$ selected $e$ variables and exactly $m$ other variables. Those other variables are therefore precisely all the missing partners $f_j$. It contains no full symplectic pair. Forbidding one additional missing $e_j$ creates exactly one fully forbidden pair, again at most $s-2$.

At least $n-s+2=k$ symplectic pairs remain available. The required $e_i$ is allowed and belongs to one of them. Choose one allowed variable from each of $k$ available pairs, including $e_i$. The result is (9), with no conjugate pair inside $\phi$; hence $\phi$ is a literal primitive element of $P^kZ$.

It lies in $\ker A_{b_*}$ because it contains $e_i$. But $u\phi$ is nonzero and misses $e_j$. Its coefficient in $\delta b_0\phi$ is exactly the nonzero coefficient of $u$: with $\phi$ fixed, no other degree-$s$ basis monomial disjoint from $\phi$ produces the same exterior monomial. Every element of $\operatorname{im}A_{b_*}$ contains all of $E$, while this output does not. Therefore the tangent condition fails.

We have proved the necessary inclusion

$$
\boxed{
\delta b_0\in\Lambda^{s-1}E\wedge Z.
}
\tag{10}
$$

This is precisely the affine tangent space to the ordinary decomposable cone. By (5), that entire cone lies in the minimum locus, so all its tangent directions do satisfy the rank condition. Combining (8) and (10) gives the exact tangent, including every moving coefficient repair:

$$
\boxed{
T_{b_*}\{\operatorname{rank}F_b\le r_{\min}\}
=(\Lambda^{s-1}E\wedge Z)\oplus0,
\qquad
\dim T_{b_*}=1+s(2n-s).
}
\tag{11}
$$

In particular the nonisotropic directions within the ordinary Grassmannian tangent survive. Requiring the tangent to equal the smaller isotropic Grassmannian tangent would be false.

The primitive detector also gives a uniform higher normal-rank block for every first-source direction transverse to the Grassmannian. Subtract its component in $\Lambda^{s-1}E\wedge Z$, whose determinantal normal is zero by (5). Choose the leading monomial $u$ of the remaining direction in a fixed multiplicative exterior monomial order. It has at least two missing selected $e$ vectors. Apply the same construction to this $u$, choosing one allowed variable from every available pair. This gives an isotropic space $L$ of dimension $n-b$, where $b\le\lfloor s/2\rfloor$ is the number of fully forbidden pairs, containing $e_i$, omitting $e_j$, and disjoint from $u$.

The primitive test space

$$
e_i\wedge\Lambda^{k-1}(L/\langle e_i\rangle)
$$

has dimension $\binom{n-b-1}{k-1}$. For each of its basis monomials $\phi$, the product $u\phi$ is nonzero and is the leading term of $\delta b_0\phi$: multiplication by the same disjoint monomial preserves the exterior term order whenever the products are nonzero. Distinct $\phi$ give distinct leading monomials because $u$ is disjoint from $L$.

Project the outputs modulo the entire space of monomials divisible by $e_1\cdots e_s$. This quotient is a further quotient of the actual old-image cokernel. Each leading term $u\phi$ survives because it misses $e_j$, and remains the leading term after projection. The projected outputs are consequently linearly independent, even though the direction may contain other transverse monomials. Hence every transverse first-source direction has normal rank at least

$$
\boxed{\binom{n-\lfloor s/2\rfloor-1}{k-1}.}
\tag{12}
$$

The argument retains arbitrary sums of transverse components; no degeneration of the primitive domain by a general linear group is assumed. Together with (7), it provides a positive normal-rank bound on every direction transverse to the full Grassmannian in the two-summand source.

## Complete projective minimum locus

Let $\mathcal D_{\min}$ be the projective determinantal scheme defined by rank at most $r_{\min}$ in

$$
\mathbb P(\Lambda^sZ\oplus\Lambda^{s-1}Z).
$$

The sharp highest-line theorem gives a unique Borel-fixed point in this locus, namely $[b_*]$. Here uniqueness is strict. The nonexceptional ranks $\rho_t$ strictly decrease as $t$ increases through $0,\ldots,s$: their consecutive difference is

$$
\binom{2n-t-1}{k-1}-\binom{2n-t-1}{k-t-2}>0.
$$

The exceptional first-family $j=1$ rank is also strictly above the minimum. In the notation of the exact-rank proof its excess is at least

$$
2\left[\binom{2k-1}{k-2}-\binom{2k-1}{k-4}\right]>0
\qquad(k\ge2).
$$

All highest lines from the second source have already been excluded by (7).

The connected symplectic group preserves each irreducible component of the underlying projective minimum locus. Every such component contains a Borel-fixed point, so every component contains $[b_*]$. By (11), the projective tangent dimension there is exactly $s(2n-s)$, equal to the dimension of the ordinary Grassmannian already contained in the locus by (5). Thus $\mathcal D_{\min}$ is smooth at $[b_*]$, with only the Grassmannian component through that point. There can be no further component.

This also removes nonreduced structure projectively. The support of the nilradical, if nonempty, would be a closed symplectic-invariant subset of the projective minimum locus and would contain its unique Borel-fixed point. Smoothness at that point excludes such support. Therefore

$$
\boxed{
\mathcal D_{\min}
=\operatorname{Gr}(s,Z)
\subset\mathbb P(\Lambda^sZ\oplus0)
}
\tag{13}
$$

as projective schemes. No assertion about an embedded component at the vertex of the affine determinantal cone is needed.

The full minimum stratum consequently has projective dimension $s(2n-s)$ and affine dimension $1+s(2n-s)$. Its incidence cost is this actual Grassmannian dimension, rather than the dimension of the entire source exterior power.

## An explicit interval with the same reduced locus

Define the positive integers

$$
\begin{aligned}
B_{n,s}&=\binom{n-\lfloor s/2\rfloor-1}{k-1},\\
\Delta_{n,s}&=\rho_{s-1}(n,k)-\rho_s(n,k),\\
E_{n,s}&=\rho_{s-2}(n,k)
-\left[\binom{2k}{k}-\binom{2k}{k-2}\right]
-\rho_s(n,k),\\
\eta_{n,s}&=\min\{B_{n,s},\Delta_{n,s},E_{n,s}\}.
\end{aligned}
\tag{14}
$$

Here $s=a+1\ge3$ and $k=n-s+2\ge2$. The binomial in $B_{n,s}$ is positive because $\lfloor s/2\rfloor\le s-2$. Positivity of $\Delta_{n,s}$ is (7). Positivity of $E_{n,s}$ is the strict exceptional comparison used above.

The first two bounds show that every transverse direction at $b_*$ has determinantal normal rank at least $\min(B_{n,s},\Delta_{n,s})$. The last two bounds give the complete Borel-point exclusion: every highest line other than $[b_*]$ has evaluation rank at least $r_{\min}+\min(\Delta_{n,s},E_{n,s})$. Indeed the largest nonexceptional source index below $s$ is $s-1$, and the only separate exceptional index is $s-2$ with the displayed primitive loss.

We claim that the reduced projective locus remains unchanged throughout the larger interval:

$$
\boxed{
\{\operatorname{rank}F_b\le r_{\min}+\eta_{n,s}-1\}_{\mathrm{red}}
=\operatorname{Gr}(s,Z).
}
\tag{15}
$$

To prove the needed local assertion, suppose a formal curve through $[b_*]$ leaves the Grassmannian. Work in an affine projective chart there. The Grassmannian is smooth and admits a formal retraction from this chart: its one-replacement Plücker coordinates give the graph matrix, and the remaining Plücker coordinates are their minors. Subtract the resulting curve $b_{\mathrm{Gr}}(t)$ in the Grassmannian. The first nonzero difference is

$$
b(t)-b_{\mathrm{Gr}}(t)=t^\ell\delta b+O(t^{\ell+1}),
\qquad \ell\ge1,
$$

with $\delta b$ transverse at $b_*$. By (5), the actual matrix $F_{b_{\mathrm{Gr}}(t)}$ has constant rank $r_{\min}$. A unit nonzero minor permits invertible row and column operations over $\mathbb C[[t]]$ that put this entire matrix family into the form $\operatorname{diag}(I_{r_{\min}},0)$. After the same operations on $F_{b(t)}$ and exact elimination of its invertible block, the remaining Schur matrix has leading term

$$
t^\ell N_{\delta b}+O(t^{\ell+1}),
$$

where $N_{\delta b}$ is precisely the full determinantal normal at $b_*$. Its rank is at least $\min(B_{n,s},\Delta_{n,s})\ge\eta_{n,s}$. A corresponding minor has a nonzero leading coefficient, so the generic rank on that formal curve is at least $r_{\min}+\eta_{n,s}$.

Now every irreducible component of the rank locus in (15) is symplectic invariant and projective. The Borel-point exclusion from (14) forces it to contain $[b_*]$. If it were not contained in the Grassmannian, an algebraic curve through that point with generic point outside the Grassmannian, followed by normalization, would give the forbidden formal curve. Thus every component is contained in the Grassmannian; the reverse containment is (5). This proves (15).

In particular every source outside the decomposable first-source cone has evaluation rank at least $r_{\min}+\eta_{n,s}$. When $\eta_{n,s}>1$, (15) is a statement about the reduced locus only. Higher determinantal equations can thicken the Grassmannian, and no equality of those schemes is asserted.

The larger gap is an actual stratification input. Evaluation ranks beyond it can still occur on source sets of substantial dimension, and no unrestricted higher-power seed near the edge follows without the corresponding incidence estimate.
