# Pure exterior residual degree-three incidence review

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_stratum_review/residual_three_pure_whole_review`. Verdict: **PASS for the complete frozen source, without correction.**

For every block in the source's stated range, assuming its nonempty old support open, the bad bottom-class incidence in the pure exterior residual-degree-three branch with quotient dimension at least thirteen has proper closure in the full old-and-extension coefficient space. The proof uses the actual cycle equation, the actual incoming target boundaries, and the actual secondary operation. It does not establish a new concentration range, eliminate the quotient dimensions at most twelve, or prove unrestricted induction.

## Source binding

The complete unit `ENTRY.md`, `input/README.md`, and fixed `input/conjectures.baseline.tex` were read. The complete frozen source and all six directly imported source/review files were read, and the following SHA-256 values were checked against the files. All paths below are relative to `msg/`.

| Source or review | SHA-256 | Scope used |
| --- | --- | --- |
| [Pure exterior incidence](residual-three-pure-exterior-incidence.md) | `44501ef4be7c84a979e4c167aceab877b61813012b4dd4d243d99872ee2c9af4` | Entire source under review |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Exact restriction, next-degree injection, and incoming-aware lower gap |
| [Complete restriction review](two-variable-kernel-fiber-and-restriction-review.md) | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` | Acceptance and scope of that restriction theorem |
| [Mixed incidence](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` | Actual secondary equation and moving-base dimension argument |
| [Complete mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` | Acceptance of actual fiber and rank-chart geometry |
| [Exact weighted criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Weighted parameter space, Frobenius degree, and complete bottom obstruction |
| [Complete weighted-criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` | Acceptance of the weighted convention and actual boundary quotient |

The imported proofs needed here are explicitly present in these sources. Their separate finite cubic constructions, endpoint premises, projection-fiber correction, depth obstructions, and unrelated archived results are not additional premises of this audit. The nonzero-$t$ companion is not used to prove or accept the present theorem.

## Independence and method

This reviewer did not discover, derive, draft, or developmentally check the frozen author source. The author and its developmental contributor are not counted as independent reviewers. The present reviewer independently checked the entire mathematical argument and all directly imported scopes. The uninvolved child `binomial_inequality_check` separately checked the monomial degeneration, Frobenius indices, unimodality, interval endpoints, and both symbolic binomial identities; it returned PASS. Its result supplements the present complete audit and does not supply the geometric verdict.

No numerical rank trial, differential matrix construction, finite parameter enumeration, coefficient search, certificate replay, frozen-source edit, aggregate edit, input edit, or commit was performed. The Markdown style skill was applied. Only this report was written.

## Parameter and representative

Write $s=n+k$. The weighted bottom degree is

$$
\ell=\frac{s+2r-q-1}{2}.
$$

Consequently $\ell-k=3$ is exactly equivalent to

$$
k=n+2r-q-7.
$$

Since $r\le h+1=(q-1)/2$, this gives $k\le n-8$. Since $q$ is odd, it also gives $k\equiv n\pmod2$, consistently with even $s$. For $r=1$, $q\ge5$ improves the bound to $k\le n-10$. The nonnegative lower bound on $k$ comes from its meaning as a subspace dimension. Thus every part of source (3) follows from the stated hypotheses, with no extra parameter restriction.

For the entire vector annihilator $L$ of a nonzero old bottom class, the accepted restriction isomorphism gives a unique nonzero class in $\det(L)\otimes H_{D_L}^{3}$. Its next-degree injection at the bottom identifies a further vector annihilator on the quotient with a further vector annihilator of the old class. Maximality of $L$ therefore says that the quotient class has no nonzero vector annihilator.

Both incoming spaces in quotient degrees three and four are zero, since $3-q<0$ and $4-q<0$. Hence $H_{D_L}^{3}$ is literally the cycle kernel in $A_L^3$, and a degree-four product vanishes in cohomology exactly when it vanishes as a chain. The chosen pure exterior representative $b\in\Lambda^3Y$ is consequently unique up to scale and has zero literal vector annihilator. In particular, the proof is not silently choosing a pure representative by adding an incoming boundary.

The projective representative space is contained in $\mathbb P(\Lambda^3Y)$ and therefore has dimension at most $\binom n3-1$. Imposing the literal cycle equation and the zero-annihilator condition can only decrease this dimension. The Grassmann parameter has dimension $k(s-k)=kn$. A choice of complement is only a local coordinate device; the determinant-line restriction map is independent of that choice and requires no additional parameter count.

## Actual cycle incidence

For fixed $(L,[b])$, the restriction map $A^q\to A_L^q$ is a surjection of the actual weighted coefficient spaces. The equation

$$
D_Lb=0
$$

is a homogeneous linear equation in $D$, and its rank is exactly the rank of multiplication by $b$ on $A_L^q$. The order of the two odd factors changes a sign, not the rank. Thus its full old-coefficient solution space has dimension $d-R_b(q)$. Intersecting with the assumed old open $\Omega$ either gives the empty set or an open subset of that linear solution space; it does not increase the dimension.

On a fixed-$R_b(q)$ representative stratum, the parameter space of $(D,L,[b])$ consequently has dimension at most

$$
d+kn+\binom n3-1-R_b(q).
$$

Every actual class in the branch comes from such a triple through the restriction isomorphism. On ordinary rank and Grassmann charts this is an algebraic parametrization of the projective cohomology classes. Taking its image gives source (5). The use of the entire annihilator ensures that the claimed branch is faithfully covered; the upper bound would remain valid even if the parameter space overcounted a class.

This is a dimension estimate with $D$ varying. It does not bound the projective class space over each special fixed old tuple by the same relative number. The subtraction of $R_b(q)$ is justified specifically by the linear condition on the moving old coefficients.

## Incoming boundary and evaluation

For every actual odd coefficient $E$, the reduced product $E_Lb$ is a cycle: $D_Lb=0$ and graded commutativity imply $D_L(E_Lb)=0$. Its degree is $q+1$, and the exact incoming boundary space in that degree is

$$
D_LA_L^{(q+1)-q}=D_LA_L^1=D_LY.
$$

The latter has dimension at most $n$. The literal image of multiplication by $b$ from $A_L^{q-2}$ has dimension $R_b(q-2)$, so its image in the actual group $H_{D_L}^{q+1}$ has dimension at least $R_b(q-2)-n$. No boundary space in another degree is substituted for this one, and no target quotient is discarded.

To move this image back to the old group, set

$$
j=\ell+q-3.
$$

This is exactly the upper allowed degree in the accepted restriction theorem. Its next-degree injection has domain

$$
\det(L)\otimes H_{D_L}^{j+1-k}
=\det(L)\otimes H_{D_L}^{q+1}
$$

and target $H_D^{\ell+q-2}$. The theorem requires only the given old lower gap and allows arbitrary $k$; there is no hidden assumption $k<q$. At each one-vector quotient its two potentially incoming cone sources vanish by that lower gap, which is why the composed inclusion is an injection in the degree used here.

Finally $A^{q-2}\to A_L^{q-2}$ is surjective, and wedge multiplication by the volume of $L$ intertwines these reduced products with the action on the old class, up to a fixed sign. The whole reduced image is therefore present in the actual old odd-coefficient evaluation. This proves source (7):

$$
\epsilon_D(a)\ge R_b(q-2)-n.
$$

## Actual secondary and moving base

The weighted top degree is $s+2r-2=2\ell+q-1$. Frobenius duality converts the assumed lower gap into the old support interval $[\ell,\ell+q-1]$, exactly the hypothesis used by the accepted complete bottom criterion. In particular the cohomology dimensions on $\Omega$ are fixed by the residue indices, so cohomology bundles and the necessary contractions exist on finite rank charts.

For an actual primary pair $B,C$ killing the old class, choose the actual primitives with $Db=Ba$ and $Dc=Ca$. The accepted remaining obstruction is

$$
[Ea]+\kappa_{D,B,C}(a)=0,
\qquad
\kappa_{D,B,C}(a)=[Bc-Cb].
$$

For fixed $D,a,B,C$, the secondary value is fixed. Varying $E$ gives either an empty solution set or an affine translate of the kernel of its evaluation map, of dimension $\dim A^{q-2}-\epsilon_D(a)$. This remains true when the secondary is nonzero or its value fails to lie in the evaluation image.

Let $p=\dim A^{q-1}$ and $e=\dim A^{q-2}$. Ignoring the primary constraints supplies the valid upper bound $2p$ for their parameter dimension; it does not introduce extra successful coefficients. Thus over a class-and-old-tuple stratum $\Sigma$, the full bad incidence has dimension at most

$$
\dim\Sigma+2p+e-\epsilon_D(a),
$$

after refining into constant-rank strata as needed. Combining the preceding bounds, its dimension is strictly smaller than $d+2p+e$ whenever

$$
R_b(q)+R_b(q-2)>kn+\binom n3+n-1.
$$

This is precisely source (8). No primary evaluation rank, secondary codimension, nullity correction, or replacement secondary map has been added. Finitely many rank strata and charts suffice, and their bad images have dimension below that of the full irreducible parameter space. Their closures remain proper, even though the branch condition itself need not be closed. The complementary nonempty open is an open in the ambient old-and-extension coefficient space, after intersecting with the given old open. This proves the source's claimed generic avoidance, without claiming success over every fixed old tuple.

## Monomial degeneration and duality

Choose a basis monomial $xyz$ with nonzero coefficient in $b$. Scaling all other basis vectors by a parameter $\lambda$, while fixing $x,y,z,t$, gives a polynomial family tending to a nonzero multiple of $xyz$. For $\lambda\ne0$ the scaling is an algebra automorphism, so multiplication ranks equal those of $b$ in every degree. Rank cannot increase at specialization. The limiting monomial is permitted to acquire vector annihilators; the argument uses only its lower rank and does not require the degeneration to remain in the original class branch or old support open.

Multiplication by $xyz$ kills the basis monomials involving any of these three vectors. All other source monomials $t^i e_S$, with $0\le i<r$, have distinct nonzero images. Thus their rank generating polynomial is exactly

$$
\mathcal P_r(z)=\left(\sum_{i=0}^{r-1}z^{2i}\right)(1+z)^{n-3}.
$$

The quotient Frobenius top degree is $T=n+2r-2$. Transposing multiplication by the degree-three element $b$ with respect to the perfect pairings gives multiplication by $b$ in source degree $T-3-p$, up to sign. Therefore

$$
R_b(p)=R_b(n+2r-5-p).
$$

Substitution of $k=n+2r-q-7$ yields complementary source degrees $k+2$ and $k+4$ for $p=q$ and $p=q-2$, respectively. The monomial lower bound in those degrees proves source (10), including all truncation conventions.

## Symbolic inequality

Set $N=n-3\ge10$. The polynomials

$$
(1+z)^2(1+z^2),\qquad (1+z)^2(1+z^2)^2
$$

have the symmetric unimodal coefficient lists $(1,2,2,2,1)$ and $(1,2,3,4,3,2,1)$. Multiplication by $1+z$ preserves symmetry and unimodality: the new adjacent difference is $a_j-a_{j-2}$ up to the new midpoint, which is nonnegative by old unimodality and symmetry. Multiplying by $(1+z)^{N-2}$ proves the two unimodality assertions actually used in the source.

For $k\ge1$ and $r=1$, the coefficient index $k+4$ lies in $[5,N-3]$, and the relevant polynomial has degree $N+2$. These endpoints are complementary. Its minimum on the interval is therefore its fifth coefficient $\binom N5+\binom N3$. For $r\ge2$, coefficientwise domination by the polynomial with two factors $1+z^2$ gives index interval $[5,N-1]$ and degree $N+4$, again complementary endpoints. Its fifth coefficient is $\binom N5+2\binom N3+N$, which is at least the same bound. The two intervals are nonempty throughout the stated range.

The upper bound $kn\le n(n-8)$ is valid for both cases. With $u=n-13\ge0$, put $B_j=\binom uj$. Vandermonde expansion gives

$$
\binom{u+10}{3}+\binom{u+10}{5}
=B_5+10B_4+46B_3+130B_2+255u+372,
$$

whereas

$$
\binom{u+13}{3}=B_3+13B_2+78u+286,
\qquad n(n-8)+n-1=2B_2+20u+77.
$$

Their difference is exactly

$$
B_5+10B_4+45B_3+115B_2+157u+9>0,
$$

verifying (14) symbolically and proving the strict incidence inequality for every $k\ge1$.

If $k=0$, parity forces even $n$, so the assumption $n\ge13$ becomes $n\ge14$. Keeping only the constant term of the $t$ factor gives the bound $\binom{n-3}{2}+\binom{n-3}{4}$. For $u=n-14\ge0$, Vandermonde gives

$$
\binom{u+11}{2}+\binom{u+11}{4}
=B_4+11B_3+56B_2+176u+385,
$$

$$
\binom{u+14}{3}+n-1=B_3+14B_2+92u+377.
$$

Subtraction is exactly

$$
B_4+10B_3+42B_2+84u+8>0,
$$

which verifies (16). The convention $B_j=0$ for $j>u$ handles $u=0$ and every small lower index without a separate finite check. The constants $9$ and $8$ give strict positivity at both thresholds. The nonexistent parameter case $k=0,n=13$ is excluded by parity, not assumed to satisfy the second inequality.

## Disposition and scope

**PASS at source SHA-256 `44501ef4be7c84a979e4c167aceab877b61813012b4dd4d243d99872ee2c9af4`.** Every step of the stated pure exterior residual-degree-three incidence theorem is justified. No mathematical correction is required.

The theorem is conditional on the stated nonempty old support open and proves avoidance of this specified branch in the moving full coefficient space. It neither supplies that old open in every block nor disposes of other bottom-class branches. Pure cubic representatives with quotient dimension at most twelve, residual degree at least four, unrestricted induction, and universal RC remain outside the accepted conclusion. The complementary nonzero-$t$ source requires its own independent verdict and is not a premise here.
