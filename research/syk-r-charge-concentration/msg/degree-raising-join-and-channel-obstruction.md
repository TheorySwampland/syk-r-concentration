# Degree-raising join and channel obstruction

Date: 2026-10-06. Author: Lacia, `/root/upstream_map/linear_auxiliary_scope`. Status: analytic contributor result, awaiting fresh whole-source review. The parent requested a simultaneous interaction-degree and ambient-dimension construction after accepted result 46, suggested a variable-size join, and identified the relevant archived exclusions. The author derived the join product class and degree-band criterion; contributor `cone_extension` independently audited both and derived the optimized pure-quadratic-channel bounds with the author. Neither is an uninvolved reviewer. No numerical rank trial, matrix certificate, aggregate edit, or earlier source edit was performed.

The full frozen conjecture and accepted result 46 were read before this investigation. Every coefficient below is an actual exterior form. The conclusions exclude specified constructions as cofinal mechanisms; they neither refute generic RC nor prove a successful recursion.

## Prior boundary

The complete six-variable source `degree-raising-six-variable-joint-annihilator.md` and its independent review already exclude $D\omega+A\rho$ when the new space has dimension six, by at least thirteen pure-new degree-three annihilators. The complete symplectic degree-raising source and its review already exclude a particular $P_0\omega^r$ primary family. The complete four-form-power recursion source and its review already exclude its disjoint, low-tensor-rank, and symplectic templates, while retaining an unresolved actual Schur criterion.

Those arguments are not new results here. The join calculation below permits arbitrary dimensions of both factors and retains the degree-one incoming differential into a different, higher-degree cycle. The channel calculation permits every coefficient in an entire bidegree space, with no bound on the number of independent old forms. The use of pure-factor source spaces has precedent in the archived three-auxiliary critical reduction; the new statements are the explicit dimension ranges and general degree-band bound below. A bounded archive search found no identical statement, without implying an exhaustive priority claim.

## A product class in a general odd join

Let $a,b\ge3$ be odd, let $\dim V=N$, $\dim S=c$, and choose nonzero forms

$$
D\in\Lambda^aV,\qquad E\in\Lambda^bS
$$

such that their actual linear multiplication maps are injective:

$$
D:V\hookrightarrow\Lambda^{a+1}V,
\qquad E:S\hookrightarrow\Lambda^{b+1}S.
\tag{1}
$$

For arbitrary even coefficients

$$
A\in\Lambda^{a-1}V,\qquad B\in\Lambda^{b-1}S,
$$

form the actual odd coefficient

$$
F=DB+AE\in\Lambda^Q(V\oplus S),
\qquad Q=a+b-1.
\tag{2}
$$

Then

$$
\boxed{0\ne[DE]\in H_F^{Q+1}.}
\tag{3}
$$

The product is nonzero because its factors are nonzero and live on disjoint spaces. It is a cycle because $D^2=E^2=0$. The boundary question is essential: $Q+1$ is above the differential degree. Every possible incoming source, however, has degree exactly one and is $v+w$ for $v\in V,w\in S$.

Place old factors before new factors. The three bidegree components of $F(v+w)$ are

$$
\begin{array}{c|c}
\text{Bidegree}&\text{Component}\\ \hline
(a+1,b-1)&Dv\,B\\
(a,b)&-Av\,E+D\,Bw\\
(a-1,b+1)&A\,Ew.
\end{array}
\tag{4}
$$

If $A,B$ are both nonzero, equality $F(v+w)=DE$ forces $Dv=0$ and $Ew=0$ from the outer components. Assumption (1) gives $v=w=0$, a contradiction. If $A=0$, equality of the middle component forces $E=Bw$, hence $Ew=0$ and $w=0$, again a contradiction. If $B=0$, it forces $D=-Av$, hence $Dv=0$ and $v=0$. If both vanish, the differential is zero and the conclusion is immediate. This proves (3) for all $A,B$.

Writing $M=N+c$, this family therefore fails GCW whenever

$$
\boxed{M>3Q+2.}
\tag{5}
$$

Indeed (5) is exactly $Q+1<(M-Q)/2$. At even $M$, every residue index is nonzero, so the same class violates the fixed RC statement. At odd $M$, it violates fixed RC whenever its residue has nonzero index. The omitted case is $M\equiv Q+2\pmod{2Q}$; no isolated-odd-parameter RC failure is inferred there from (3) alone. It still violates GCW in that case.

## The proposed degree-two increase

Set $a=q$, $b=3$ in (2). Then

$$
F=D_q\omega_2+A_{q-1}\rho_3,
\qquad Q=q+2,
$$

on an auxiliary space of arbitrary size. The product class $D_q\rho_3$ survives in degree $q+3$. Thus this construction fails GCW whenever

$$
N+c>3q+8.
\tag{6}
$$

The linear-injectivity hypotheses are supplied by ordinary GCW for $D_q$ when $N\ge q+3$, and by cubic GCW for $\rho_3$ when $c\ge6$. In both cases degree one is strictly below the old lower window and has no incoming boundary. Hence even successful lower-interaction concentration inputs do not remove the product class. The auxiliary dimension may grow with the old dimension; (6) still applies.

This join can also be obtained by contracting a product of two forms sharing one new variable, with the corresponding exterior sign. That description does not change its surviving class. The result concerns the displayed two-term join, not a sum involving additional independent odd forms or unrestricted mixed bidegrees.

## Arbitrarily many quadratic channels

Now let $q\ge3$ be odd and consider every actual form of pure bidegree $(q,2)$,

$$
F\in\Lambda^qV\otimes\Lambda^2S,
\qquad \dim V=N,\quad\dim S=c,
\quad Q=q+2.
\tag{7}
$$

Equivalently, $F=\sum_iD_i\omega_i$ with arbitrarily many actual $q$-forms and quadratic channels. There is no common-factor or channel-rank hypothesis. Assume $n=N-q\ge2$ and $c\ge1$.

Every element of $\Lambda^{c-1}S$ is a cycle, since multiplication raises its auxiliary degree by two. It cannot be a boundary because every boundary has old degree at least $q$. Likewise every element of $\Lambda^{n+1}V$ is a cycle, because its outgoing old degree exceeds $N$, and it cannot be a boundary because every boundary has positive auxiliary degree. These are full injected subspaces of actual cohomology, not just raw kernels.

If (7) satisfies GCW, both protected degrees must lie above its lower endpoint. This forces

$$
\boxed{n\le c\le n+4.}
\tag{8}
$$

For example, the first protected degree gives $c-1\ge(N+c-q-2)/2$, or $c\ge n$; the second gives $n+1\ge(N+c-q-2)/2$, or $c\le n+4$.

The pure-old subspace in a forbidden degree has no incoming boundary, irrespective of whether that total degree exceeds $Q$. Thus its outgoing map must be injective. Write $c=n+u$, with $u\in\{0,1,2,3,4\}$, and choose the largest forbidden pure-old degree. The complete necessary dimension table is

| $u$ | Chosen source degree | Necessary inequality |
| --- | ---: | --- |
| $0$ | $n-2$ | $\binom N{q+2}\le\binom N2\binom n2$ |
| $1$ | $n-1$ | $\binom N{q+1}\le N\binom{n+1}2$ |
| $2$ | $n-1$ | $\binom N{q+1}\le N\binom{n+2}2$ |
| $3$ | $n$ | $\binom Nq\le\binom{n+3}2$ |
| $4$ | $n$ | $\binom Nq\le\binom{n+4}2$ |

For instance the first source maps only to $\Lambda^{N-2}V\otimes\Lambda^2S$; the others map to the analogous old degrees $N-1$ or $N$. These are literal output spaces of the same actual coefficient.

Let $R_u$ be the ratio of the left side to the right side in row $u$. Direct factorial cancellation gives

$$
\begin{aligned}
R_1/R_0&=\frac{(q+2)(N-1)}{2(n+1)},\\
R_2/R_0&=\frac{(q+2)(N-1)n}{2(n+1)(n+2)},\\
R_3/R_0&=\frac{(q+1)(q+2)N(N-1)}{2(n+2)(n+3)},\\
R_4/R_0&=\frac{(q+1)(q+2)N(N-1)}{2(n+3)(n+4)}.
\end{aligned}
$$

All four ratios exceed one for $q\ge3,n\ge2$: substitute the lower bounds $q\ge3$ and $N=n+q\ge n+3$ in each displayed expression. Therefore every row implies the first row's numerical inequality. Simplifying it gives the uniform necessary condition

$$
\boxed{\binom{N-2}{q-2}\le6\binom{q+2}{4}.}
\tag{9}
$$

For every fixed $q\ge3$, the left side grows without bound with $N$, while the right side is fixed. Thus no pure-bidegree $(q,2)$ family is cofinal in old dimension, even when $c$ is allowed to grow and every possible quadratic channel is used.

For the even-dimensional outputs sufficient for universal RC, there is a sharper condition. Since $N+c=2n+q+u$ and $q$ is odd, even output dimension forces $u=1$ or $u=3$. The ratio $R_3/R_1$ equals

$$
\frac{(q+1)N(n+1)}{(n+3)(n+2)}>1.
$$

Consequently the weaker row $u=1$ is necessary in either case. It simplifies to

$$
\boxed{\binom{N-1}{q-2}\le3\binom{q+1}{3}.}
\tag{10}
$$

For example, (10) requires $N\le13$ at $q=3$, and $N\le9$ at $q=5$. These are necessary bounds, not existence statements at the remaining parameters.

## A general bound for a range of auxiliary degrees

The same reasoning allows many distinct bidegrees. Fix an odd $Q$ and integers

$$
1\le b\le d<Q/2.
$$

Let $N\ge Q-b+2$, $c\ge d$, and allow the full actual coefficient space

$$
F\in\bigoplus_{j=b}^d
\Lambda^{Q-j}V\otimes\Lambda^jS.
\tag{11}
$$

Every term has positive degree in both factors. The protected pure-new and pure-old spaces are now

$$
\Lambda^{c-b+1}S\hookrightarrow H_F^{c-b+1},
\qquad
\Lambda^{N-Q+d+1}V\hookrightarrow H_F^{N-Q+d+1}.
$$

Their outgoing products vanish by exterior degree, and their classes cannot be incoming boundaries because boundaries have positive degree in the opposite factor. Hence GCW forces

$$
N-Q+2b-2\le c\le N-Q+2d+2.
\tag{12}
$$

The pure-old degree $p=N-Q+b-2$ is nonnegative and strictly below the lower endpoint throughout (12). It has no incoming boundary. Its outgoing component from auxiliary degree $j$ lies in

$$
\Lambda^{N+b-j-2}V\otimes\Lambda^jS.
$$

Therefore a further necessary inequality is

$$
\boxed{
\binom N{Q-b+2}
\le\sum_{j=b}^d
\binom N{j-b+2}\binom cj.
}
\tag{13}
$$

For fixed $Q,b,d$, condition (12) makes $c=N+O(1)$. The left side of (13) has degree $Q-b+2$ as a polynomial in $N$. The right side is uniformly $O(N^{2d-b+2})$ over the finitely many offsets allowed by (12). Since $Q>2d$, the left side eventually exceeds the right. Thus (11) cannot supply GCW in arbitrarily large ambient dimension.

As a corollary, every fixed pure bidegree $(a,b)$ with $a,b>0$ and $a+b$ odd has a finite possible GCW range. The two degrees are unequal; call the smaller one the auxiliary degree and apply (11)--(13) with a single summand. This statement allows all coefficients in that bidegree space, not only decomposable tensors.

The range-of-degrees bound excludes, for example, supplementing quadratic auxiliary channels by arbitrary auxiliary-linear channels at fixed target degree at least five. It also applies to arbitrary degrees two and three at target odd degree at least seven. At target degree five with degrees two and three present, its exponent comparison does not apply; the two-term join in that case is instead covered by (3)--(6).

## What remains possible

The exact arithmetic and product-class arguments identify two limitations, rather than a universal negative result. A cofinal construction at a fixed new interaction degree must escape the specified restricted spaces. A pure-old coefficient of the new degree removes the protected auxiliary argument, but such a coefficient requires its own construction. Allowing auxiliary degrees at least half the target degree escapes the estimate (13), while using additional independent odd forms can remove the join product cycle.

None of these escapes is proved sufficient. In particular the existing lower-degree GCW inputs do not themselves control the cohomology of a sum of independently mixed coefficients. Scaling an old differential by a nilpotent auxiliary quadratic also does not justify replacing its old exterior complex by cohomology: old acyclic pairs acquire auxiliary kernels and cokernels. The degree-raising transfer still needs a separate exact argument for any enlarged family.

These results preserve the universal target's quantifiers. They rule out the displayed families as cofinal GCW constructions, and therefore as routes to all even-dimensional RC through GCW. They do not produce a counterexample in the full coefficient space, prohibit an unrestricted two-parameter induction, or enlarge the accepted RC range.

## Source binding

The following complete sources and reviews were read, and their hashes recomputed. Paths are relative to the research unit. They supply archive comparison and accepted scope; the proofs (3)--(13) are direct.

| Source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/degree-raising-six-variable-joint-annihilator.md` | `0a76e1f042e880139326e6af4bf9d36c97f2c70a89dff354b6ff9417b9f7e615` |
| `input/upstream/work/degree-raising-six-variable-joint-annihilator-independent-review.md` | `ec3c7973487c5d69a0f73ede56d323e0214de86a20c1c2f0dad04f90ca7b68b5` |
| `input/upstream/work/higher-primary-symplectic-degree-raise-obstruction.md` | `7191d8e0480a3a82deda5c3fc67a51535e3a00dd1a040cf6ec3a5ac44472cccf` |
| `input/upstream/work/higher-primary-symplectic-degree-raise-matrix-review.md` | `ce5644c73bae3e02c8abb9de8bb3f368eb56726c1ade92f435e5a2c99662b936` |
| `msg/power-degree-recursion-progress.md` | `9b0828543169c07d8938947e68401cd9319af1d22af8db9218b980c2d3dcfa4d` |
| `msg/power-degree-recursion-review.md` | `bf826b429ceb776de37b2385cbe4e99eceaae44471e77a273e4953467c8f1275` |

The archived `critical-three-auxiliary-endpoint-reduction.md` and its complete independent review were additionally read for the stated pure-factor dimension-budget precedent. The new source has contributor verification only; fresh whole-source review is still required.
