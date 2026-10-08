# Regular kernel review

## Verdict

The abstract quotient-rank bound, the generic coefficient injectivity consequence without a dimension restriction on $H$, the sharp polynomial example, the conditional principal-cone construction, and global openness of the regular-kernel premise all pass independent review. No mathematical correction is required.

The reviewed source is [regular kernel cone](../work/regular-kernel-cone.md), SHA-256 `68acd07a73abf6a180175d5997b4143f23ca8102d5a52479db17028d68cbdd55`. The complete final source was read after the author announced its final revision. The reviewer did not participate in its derivation. Scope follows the previously fully read [entry](../ENTRY.md), [input explanation](../input/README.md), and [fixed conjecture](../input/conjectures.baseline.tex). The [kernel leaf report](kernel-leaf-regularity-test.md) was read in full for the contextual cubic claims; the accepted strong-quintic statement was checked against item 169 of [upstream RESULTS](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md). Existing rank certificates were not rerun.

Acceptance is conditional in the exact way stated in the source: a completely regular degree-$q$ kernel at dimension $3q$ supplies the desired physical cone. The note does not prove the existence of that premise for odd $q\geq7$ and does not establish universal RC.

## Finite Segre projection

Nonsingularity implies that $a\mapsto\mu(c,a)$ is injective, so $\dim W=t$. Replacing a representative $k$ of $\alpha\in H$ by $k+sc$ changes $\mu(k,a)$ by an element of $W$, proving that the displayed quotient tensor is well defined.

On the Segre variety $S=\mathbb P(K)\times\mathbb P(A)$, the coordinates of the linear map $\mu$ do not vanish simultaneously, precisely because no nonzero decomposable tensor is killed. Thus the indicated map $\Phi$ is a morphism. Surjectivity of the underlying linear map onto $E$ is unnecessary.

For a nonempty fiber above $[e]$, the restriction of $\mu$ to $\mu^{-1}(\mathbb Ce)$ has one-dimensional image, so its kernel has codimension one there. If $\ker\mu\neq0$, $\mathbb P(\ker\mu)$ is therefore a hyperplane in $L_e$. The fiber is the closed intersection $S\cap L_e$ and is disjoint from that hyperplane. A positive-dimensional projective closed subset cannot avoid a hyperplane, by the projective intersection inequality in [Stacks Lemma 33.34.3](https://stacks.math.columbia.edu/tag/0B2N). This proves zero-dimensionality of the fiber. If $\ker\mu=0$, $L_e$ is already a point. Points outside the projective image have empty fibers and cause no exception.

Zero-dimensional fibers of these finite-type projective schemes have finite underlying point sets. The morphism is projective, hence proper; properness with finite fibers implies finiteness by [Stacks Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS). Both cited primary sources were opened and checked. The first URL is the section containing the stated lemma, and the second is its exact lemma page.

Restricting the finite morphism to the inverse image of $\mathbb P(W)$ gives $\dim X\leq t-1$. The component $\{[c]\}\times\mathbb P(A)$ supplies the reverse inequality, so $\dim X=t-1$. Nonreduced fibers would not affect either this dimension assertion or the subsequent argument.

## Quotient parameter and rank locus

Assume first $H\neq0$. Projection away from $[c]$ is defined on all of $\mathbb P(K)\setminus\{[c]\}$. Above a point of $\mathbb P(H)$, its fiber consists of the lines in the corresponding two-dimensional preimage other than $\mathbb Cc$, giving $\mathbb P^1\setminus\{[c]\}\simeq\mathbb A^1$. On a standard affine chart of $\mathbb P(H)$ one can normalize one quotient coordinate and write a representative as $k_0+sc$, so these fibers are locally trivial and contribute exactly one dimension. In particular, an irreducible $d$-dimensional component $Z$ of $D_\rho$ has preimage $\widetilde Z$ of dimension $d+1$.

For every $[k]$ above $Z$, the map $a\mapsto\mu(k,a)\bmod W$ has rank at most $\rho$. Its projective kernel therefore has dimension at least $t-\rho-1$, and is nonempty because $\rho<t$. One may justify the total dimension inequality by restricting to a dense open of $Z$ where this rank is constant: over that open the kernels form a vector bundle, and its projectivization has exactly the expected fiber dimension. No kernel bundle across rank jumps is being assumed.

Consequently

\[
t-1=\dim X\geq(d+1)+(t-\rho-1)=d+t-\rho,
\]

which proves $d\leq\rho-1$. The affine-line contribution is essential to the strict bound; there is no missing projective scaling adjustment.

For $\rho=0$, a nonempty $D_0$ would have a component with $d\geq0$, contradicting $d\leq-1$. For every $1\leq\rho<t$, the bound applies to the whole closed determinantal locus, hence to its exact-rank locally closed stratum and all its boundary components. The full-rank stratum $\rho=t$ is intentionally outside this argument. If $h=\dim H\leq t$, its dimension is at most $h-1\leq t-1<t$, which establishes the additional assertion. If $H=0$, the projective parameter space is empty and all rank-locus claims are immediate.

## Generic coefficient incidence

The incidence $I$ is a closed subvariety of $\mathbb P(H)\times\mathbb P(A)$, defined by the quotient tensor equation. On an exact rank-$\rho$ stratum for $\rho<t$, its projective fibers have dimension $t-\rho-1$. The just-proved dimension bound therefore gives at most

\[
(\rho-1)+(t-\rho-1)=t-2
\]

for that incidence piece. There are finitely many ranks, so the same bound holds for the whole incidence. The rank-$t$ stratum has empty incidence fiber, irrespective of its dimension. This is why the corollary does not require $h\leq t$.

Projection from the projective product to $\mathbb P(A)$ is proper. Its incidence image is therefore closed, and its dimension is at most $t-2$, strictly below $\dim\mathbb P(A)=t-1$. The complement is a nonempty open set of coefficients for which no nonzero quotient class is annihilated. Pulling it back to $A\setminus\{0\}$ gives the asserted generic injectivity in the full affine coefficient space.

For $t=1$, the previous rank-locus theorem excludes rank zero, and all nonzero quotient parameters have rank one. The incidence is then empty, so every nonzero coefficient works. For $H=0$, the map is injective for every coefficient, including zero. These cases require no convention about negative dimensions beyond the explicit empty-set statement.

Finally, nonsingularity makes $\mu(-,a)$ injective for any $a\neq0$. The inverse image of $W$ under that map is exactly $\mathbb Cc$ when the quotient map is injective. Applying $\mu(-,a)$ gives the equivalent intersection formula, whose right side is a nonzero line.

## Polynomial example

For the multiplication example, a nonzero class modulo constants has a well-defined degree $d\geq1$, unchanged by adding a constant representative. If $a\neq0$, its product has degree $d+\deg a$. The condition that the product lie in $W=A$ is therefore exactly $\deg a<t-d$.

When $d<t$, this kernel has dimension $t-d$; when $d\geq t$, the kernel is zero. Hence the rank is $\min(d,t)$. For $1\leq\rho<t$ and $\rho\leq h$, the rank-at-most-$\rho$ locus consists exactly of nonzero polynomials modulo constants with degree at most $\rho$, giving the claimed projective space of dimension $\rho-1$. This verifies sharpness throughout the stated interval. For $\rho\geq h$ but $\rho<t$, the locus is the whole $\mathbb P(H)$, still consistent with the bound, although that is not needed for sharpness.

If $h>t$, polynomials of degree at least $t$ form a nonempty open subset of $\mathbb P(H)$ of dimension $h-1\geq t$, and this is the rank-$t$ stratum. Thus its dimension can violate the additional strict bound while generic coefficient injectivity remains valid. The example distinguishes the two claims exactly as intended. The cases $h=0$ and $t=1$ are also consistent with their separate treatments.

## Conditional physical cone

Set $\dim V=3q$, with odd $q\geq3$ and $B\neq0$. Since $B\wedge B=0$, the line $\mathbb CB$ lies in $K=\operatorname{Ann}^q(B)$. Complete kernel regularity is exactly the nonsingularity hypothesis for exterior multiplication on $K\otimes\Lambda^{q-1}V$. In particular, $B$ is injective in exterior degree $q-1$.

The claimed lower gap follows without a maximal-rank assumption. Given a nonzero lower-degree cycle $\gamma$, choose a nonzero coefficient on a $j$-set and wedge with a disjoint $(q-1-j)$-monomial. The coefficient on their union cannot cancel: any other source monomial contributing to that same union would have to be the identical complementary $j$-set. The resulting nonzero degree-$(q-1)$ form would still be killed by $B$, contradicting injectivity. This includes $j=0$, and there are no incoming boundaries for $j<q$.

The incoming boundary space at degree $q$ is exactly $\mathbb CB$, so $H=K/\mathbb CB=H_B^q$. For $\alpha\in K$, the product $a\alpha$ is a $B$-cycle. Since $q-1$ is even, $a\alpha=\alpha a$; changing $\alpha$ by a multiple of $B$ changes this product by a boundary. The image space $W=B\Lambda^{q-1}V$ is exactly the boundary space at degree $2q-1$. Thus a cycle is zero in the ambient quotient $E/W$ precisely when it is zero in $H_B^{2q-1}$. The generic coefficient corollary therefore supplies the asserted actual cohomological injection, with no enlargement to nonphysical coefficients.

For the cone, independently write a degree-$j$ form as $x+zy$, where $x\in\Lambda^jV$ and $y\in\Lambda^{j-1}V$. Direct multiplication by $F=B+za$ gives

\[
d_F(x+zy)=Bx+z(ax-By).
\]

The minus sign comes from moving the odd form $B$ past $z$. The associated cohomology sequence is

\[
0\longrightarrow
\operatorname{coker}\bigl(a:H_B^{j-q}\to H_B^{j-1}\bigr)
\longrightarrow H_F^j
\longrightarrow
\ker\bigl(a:H_B^j\to H_B^{j+q-1}\bigr)
\longrightarrow0.
\]

At $j=q$, this is precisely the source's sequence. Its cokernel vanishes by the lower gap and its kernel vanishes by the chosen coefficient. For $j<q$, the right source and the left target both vanish, so $H_F^j=0$ as well. Negative exterior degrees are zero. This checks the indices and signs without appealing to an unspecified cone convention.

Exterior duality in dimension $3q+1$ then removes degrees at least $2q+1$. The surviving integer range $[q+1,2q]$ is exactly the closed GCW window, whose real endpoints are $q+1/2$ and $2q+1/2$. Since $3q+1$ is even, this gives RC as well. The conditions of cohomological vanishing are finite rank-open conditions in the full affine space of physical forms, so the one constructed witness establishes a nonempty generic open.

With a spectator space $S$ on which the form has no component, cohomology is $H_F\otimes\Lambda^\bullet S$. Every degree at most $q$ remains zero because all contributing old degrees are at most $q$. Openness in each larger full coefficient space gives the claimed generic lower-degree vanishings. The source correctly refrains from claiming the additional higher-degree vanishings needed for all-dimensional RC.

## Openness and premise boundary

The failure incidence uses nonzero projective $\alpha$ and $a$, and the two equations $B\alpha=0$, $\alpha a=0$ are polynomial and homogeneous in the respective projective coordinates. It is therefore closed in the displayed product. Projection to $B$ is proper because the other factors are projective, so its image is closed. The complement is exactly complete kernel regularity, without any prior restriction on $\dim\operatorname{Ann}^q(B)$. A single witness yields a nonempty open in an irreducible affine space, which can be intersected with any finite collection of other nonempty rank opens.

The contextual cubic statement has the correct scope. The linked report gives a Cartan-family regular-kernel witness using a previously accepted uniform action theorem, and separately gives a special actual cubic with maximal degree-three rank and the lower gap whose kernel contains a nonregular form. The latter disproves the proposed implication from those two pointwise hypotheses, while leaving a smaller generic regular-kernel open possible. Its determinant certificate is an explicitly imported reviewed input, not a new claim of this audit.

The quintic statement is supported by accepted RESULTS item 169: there is a strong fifteen-variable quintic with cohomological support $[6,9]$. This supplies both $H_B^5=0$ and injectivity in degree four. Since the only degree-five boundaries are $\mathbb CB$, its degree-five kernel is that line, making complete regularity immediate. This yields no new quintic dimension beyond the accepted range.

For odd $q\geq7$, the source supplies neither a regular-kernel witness nor non-dominance of the bad incidence. The abstract incidence theorem proves openness, not nonemptiness. At higher critical degree, incoming boundaries change both the literal kernel and the quotient tensor, so the first-boundary argument cannot be reused without a separate construction. These limitations are stated accurately.

No numerical test or new external rank assertion was required. The two cited geometric facts were checked at their primary source; the remaining proof was verified directly. No source or input was edited.
