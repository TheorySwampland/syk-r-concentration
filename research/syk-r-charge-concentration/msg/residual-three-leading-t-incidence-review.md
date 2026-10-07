# Residual degree-three leading-t incidence review

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_stratum_review/residual_three_whole_review`. Verdict: **PASS for the complete frozen source, without correction.**

For every stated weighted block and every nonempty old-good open, the source correctly proves that the bad bottom-class incidence whose maximal vector-annihilator quotient has residual degree three and a nonzero $t$ term is nondominant in the full old-and-extension coefficient space. The actual cycle equation and the actual incoming odd-target boundary are retained. This is a moving-old-base assertion; it does not give successful repair over each fixed old tuple, eliminate the pure exterior residual-cubic branch, close higher residual degrees, or establish any new RC dimension.

## Independence and source binding

This reviewer did not derive, draft, or developmentally check the source. The complete frozen source, the unit's complete `ENTRY.md`, the complete input README, and all six directly used accepted source/review documents below were read. Their SHA-256 values were independently recomputed. The source agrees with the requested frozen hash.

The present reviewer independently checked every section, including the degree relations, restriction use, rank degeneration, full rank polynomial, boundary loss, projective moving-base parameter count, binomial comparison, endpoint rank stratum, and final quantifiers. The uninvolved child `rank_formula_crosscheck` independently checked equations (8)–(12) and (18)–(26) by symbolic reasoning and returned PASS; its separate binomial cross-check also agreed. These supplementary checks do not replace this whole-source audit.

No numerical rank trial, differential-matrix construction, coefficient search, finite enumeration, certificate replay, author-source edit, input edit, aggregate edit, or commit was performed. Only this report was written. The Markdown style skill was applied.

Paths below are relative to the research unit.

| Complete source or review | SHA-256 | Scope used in this audit |
| --- | --- | --- |
| [Frozen source](residual-three-leading-t-incidence.md) | `b34790d4f992bb2e993ad5b2f957c6d2fbb67af4df238f1cd4982e121aa8c438` | Entire source under review |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Exact restriction, quotient lower gap, and next-degree injection |
| [Complete restriction review](two-variable-kernel-fiber-and-restriction-review.md) | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` | Accepted incoming-aware scope of that restriction theorem |
| [Mixed incidence](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` | Actual secondary, affine odd-coefficient fiber, and varying-old-base criterion |
| [Complete mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` | Accepted intrinsic geometry and regular rank-chart construction |
| [Exact weighted criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Actual coefficient spaces, Frobenius top degree, and full bottom obstruction |
| [Complete weighted-criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` | Accepted weighted transfer and incoming-boundary scope |
| [Entry](../ENTRY.md) | `f1f39c2e6509f904cfc575b92549ef9f7900abc290fbd55f509f1199032b9c02` | Research objective and review requirements |
| [Input README](../input/README.md) | `aa6f8f001bd43c7516a20527c0a7c2e086b0e897a499dc199d3f1da70b3ecc96` | Fixed problem and accepted-source boundary |

The finite cubic applications and external finite premises appearing elsewhere in the complete restriction source are not premises of the target proof. Neither a componentwise kernel-fiber subtraction nor an unproved primary, secondary, or relative-product inequality is used. The two tensor decompositions needed here are explicitly derived in the target source and checked below.

## Maximal annihilator and parameter space

The weighted top degree is $s+2r-2=2\ell+q-1$. Frobenius duality therefore promotes the assumed lower gap $H_D^{<\ell}=0$ to the required old support interval. A nonempty open $\Omega\subset A^q$ has dimension $d=\dim A^q$, as used in the moving-base count.

For a bottom class $a$ and its entire vector annihilator $L$, the accepted restriction theorem at $j=\ell$ identifies the common vector kernel with $\det(L)\otimes H_{D_L}^{\ell-k}$. Its next-degree injection faithfully detects any further vector annihilator of the reduced class. Maximality of $L$ consequently implies zero vector annihilator for $b$ on $Y=X/L$.

In the branch $\ell-k=3$, a nonzero $t$ term requires $r\ge2$. The actual bound $r\le h+1$ gives $q\ge2r+1\ge5$. Hence the incoming spaces in reduced degrees three and four are both zero. The reduced class has one literal representative $b=b_3+tv$, with $v\ne0$, and its cohomological vector annihilator equals its literal one. The equation $D_Lb=0$ is an actual chain equation.

Substitution of $s=n+k$ and $\ell=k+3$ into the top-degree identity gives

$$
k=n+2r-q-7\le n-8.
$$

Thus $n\ge8$, and no omitted small quotient dimension needs separate treatment. For a fixed $L$, the degree-three representative space is $\Lambda^3Y\oplus tY$, whose projectivization has dimension $\binom n3+n-1$. Nonzero $t$ coefficient and zero literal vector annihilator are open conditions. The example $tv+xyz$, with independent $v,x,y,z$, proves nonemptiness. This is an irreducible open of that projective space. As $L$ varies, these spaces form the corresponding open of a projective bundle over $\operatorname{Gr}(k,X)$, adding exactly $kn$ parameters. The determinant line changes no projective dimension.

## Degeneration and exact rank polynomial

Writing $Y=\mathbb Cv\oplus Z$ gives $b=v(t+\omega)+\gamma$. For $w=\alpha v+z$, the $t$ coefficient of $wb$ forces $zv=0$, hence $z=0$. Then $wb=\alpha v\gamma$, which vanishes for a nonzero multiple of $v$ exactly when $\gamma=0$. The zero-annihilator condition is therefore exactly $\gamma\ne0$.

Choose any nonzero monomial $xyz$ of $\gamma$ and normalize its coefficient. Under the specified weights, $tv$ and this monomial have weight three; every other monomial of $\gamma$ has weight at least four, and every term of $v\omega$ has weight at least five. The diagonal change of exterior variables is invertible away from the degeneration parameter zero and preserves the actual truncated algebra. After rescaling, the polynomial family has exact limit $b_0=tv+xyz$. Every multiplication rank can only decrease at that limit.

On $\mathbb C[t]/(t^r)\otimes\Lambda(v)$, the pairs $t^i\mapsto t^{i+1}v$ for $0\le i\le r-2$ are precisely the contractible pairs. The two surviving classes are $v$ in degree one and $t^{r-1}$ in degree $2r-2$.

For a contractible degree-three pair $u\mapsto w$, tensoring a degree-three complex $C$ contributes $z^{|u|}\operatorname{Hilb}_C(z)$ to the source-rank polynomial: the images of $u\otimes c$ have independent $w\otimes c$ components and span the whole image. In particular, no target-degree shift is mistakenly counted as a source degree. Applying this to the three-variable volume complex, whose rank polynomial is one and whose Hilbert polynomial is $(1+z)^3$, gives exactly

$$
\mathcal R_r(z)=
\left[
\left(\sum_{i=0}^{r-2}z^{2i}\right)(1+z)^3+z+z^{2r-2}
\right](1+z)^{n-4}.
$$

The spectator factor and both surviving classes are therefore accounted for. The Frobenius adjoint of $\mu_b:A_L^p\to A_L^{p+3}$ is, up to sign, the same multiplication from degree $\nu_L-3-p$. This proves the rank symmetry, not just a formal symmetry of the displayed polynomial. Since $\nu_L-3-q=k+2$ and $\nu_L-3-(q-2)=k+4$, source (12) follows with the stated indices.

## Actual cycle and odd-boundary count

For fixed $(L,[b])$, restriction $A^q\to A_L^q$ is surjective in each allowed exterior component. Composing with multiplication by $b$ gives the equation $D_Lb=0$, of exact codimension $R_b(q)$ in the full old-coefficient space. Intersecting with $\Omega$ cannot enlarge this linear fiber. The class-and-old-tuple incidence consequently has dimension at most

$$
d+kn+\binom n3+n-1-\mathcal R_r(k+2).
$$

The restriction theorem recovers every actual projective bottom class in this branch from such data. On old constant-rank charts this is an algebraic parameterization, so its dimension bounds the relevant class strata. It does not assign arbitrary representatives to a fixed cohomology module. Uniqueness or finite fibers of this parameterization are not needed for the upper bound.

For the reduced odd action, every product $Eb$ is a cycle. Its target is precisely

$$
H_{D_L}^{q+1}
=\ker(D_L:A_L^{q+1}\to A_L^{2q+1})/D_LA_L^1.
$$

The incoming source is $A_L^1=Y$, of dimension $n$. Quotienting the literal product image can therefore lose at most $n$ dimensions, proving the bound $R_b(q-2)-n$. This subtraction remains valid when the actual incoming map has smaller rank or when only part of its image meets the product space.

The next-degree restriction injection, used at its permitted endpoint $j=\ell+q-3$, has source

$$
\det(L)\otimes H_{D_L}^{j+1-k}
=\det(L)\otimes H_{D_L}^{q+1}.
$$

All reduced coefficients of degree $q-2$ lift to actual coefficients on $X$. Multiplication commutes with wedge by the volume of $L$ up to a fixed sign, so the reduced evaluation image injects into the old evaluation image. This establishes $\epsilon_D(a)\ge\mathcal R_r(k+4)-n$ with the actual old boundary quotient retained.

For a class and primary pair satisfying the primary equations, the intrinsic secondary value is fixed. The equation cancelling it with $Ea$ has either no solution or an affine solution fiber of codimension $\epsilon_D(a)$. Allowing the primaries their entire dimension only overestimates the bad incidence. Comparing its dimension with $d+2\dim A^{q-1}+\dim A^{q-2}$ gives exactly

$$
\mathcal R_r(k+2)+\mathcal R_r(k+4)
>kn+\binom n3+2n-1.
$$

No independent choice of a secondary map, discarded incoming boundary, or unsupported primary codimension enters this comparison.

## Uniform comparison

Subtracting the two rank polynomials gives source (18) because

$$
(1+z)^3+z^2-1=3z+4z^2+z^3.
$$

This proves coefficientwise monotonicity in $r$. For $k\ge1$, the admissible bound implies $n\ge9$ and

$$
3\le k+2\le k+4\le n-4=(n-1)-3.
$$

The $i=0$ contribution to $\mathcal R_r$ is $(1+z)^{n-1}$. Binomial symmetry and unimodality therefore give the stated lower bound $2\binom{n-1}{3}$. More explicitly, with $u=n-9\ge0$,

$$
2\binom{n-1}{3}-kn-\binom n3-2n+1
=\frac{u^3+12u^2+29u+12}{6}+n(n-8-k)>0.
$$

This checks the algebra and the strict inequality uniformly, without finite sampling.

For $k=0$, the identity $\mathcal R_2(z)=(1+z)^{n-3}(1+3z+z^2)$ follows directly from its unfactored polynomial. Expanding its degree-two and degree-four coefficients gives

$$
\mathcal R_2(2)+\mathcal R_2(4)-\binom n3-2n+1
=\frac{(n-8)(n^3-2n^2-5n+30)}{24}.
$$

Putting $n=8+v$ makes the final cubic $v^3+22v^2+155v+374$, strictly positive for $v\ge0$. Thus all $n\ge9$ cases are strict. At $n=8$, increasing $r$ from two to three adds $3(n-4)+4=16$ to the degree-four coefficient; subsequent increments are nonnegative. The sole remaining coarse equality is exactly $(q,s,r,\ell)=(5,8,2,3)$, obtained from the already proved parameter identity.

## Equality endpoint

At the endpoint, the projective representative chart is irreducible of dimension $63$. The rank polynomial gives $R_b(2)=R_b(5)\ge26$ and $R_b(3)=R_b(4)\ge45$. After the actual incoming loss of at most eight, the old odd evaluation has rank at least $37$.

The witness

$$
b_*=tv+\operatorname{vol}_{A_3}+\operatorname{vol}_{B_3}
$$

on $Y=\mathbb Cv\oplus A_3\oplus B_3\oplus\mathbb Cz$ has zero vector annihilator by the same $t$-coefficient argument. Its cubic multiplication complex is the tensor product of the $tv$ complex, two three-variable volume complexes, and the free spectator. Their cohomology polynomials are respectively $z+z^2$, $3z+3z^2$, $3z+3z^2$, and $1+z$. Künneth consequently gives

$$
H_{b_*}(z)=9z^3(1+z)^4.
$$

There is no degree-two cohomology and no incoming degree-two boundary. Therefore $\mu_{b_*}:A_L^2\to A_L^5$ is injective of rank $\dim A_L^2=\binom82+1=29$.

Here $H_{b_*}$ is used only to compute the literal multiplication rank of this representative; it is not asserted to be the old $D_L$-cohomology. The witness need not itself occur as a cycle for a specified good old tuple. Its role is to prove that the rank-at-most-26 locus is a proper closed subset of the ambient irreducible representative chart, hence has dimension at most $62$. Imposing the actual old cycle equation afterward is valid and can only reduce the incidence.

On that closed locus, the cycle codimension is exactly $26$, yielding relative old-cycle incidence dimension at most $62-26=36$. On its complement, the cycle codimension is at least $27$, yielding at most $63-27=36$. Both are strictly below the uniform odd-evaluation lower bound $37$. This resolves the endpoint with an exact symbolic witness; no primary-rank assumption or numerical exceptional-case certificate is needed.

## Quantifier and disposition

For fixed block parameters there are finitely many possible annihilator dimensions, and the relevant evaluation and cycle ranks admit finite algebraic stratifications. On every stratum of the stated branch, the established dimension bound is strictly below the full old-and-extension parameter dimension. The closure of its projected bad locus is therefore proper. The complement supplies the asserted nonempty open, for every nonempty old-good open $\Omega$.

This use of a closure is appropriate even though the branch is only locally closed and its projective-class projection need not itself be closed. The dimension argument needs only constructibility and finite type. It does not claim that the corresponding bad incidence is absent over every special fixed old tuple.

**PASS at SHA-256 `b34790d4f992bb2e993ad5b2f957c6d2fbb67af4df238f1cd4982e121aa8c438`, without correction.** The entire source supports the stated nonzero-$t$ residual-degree-three branch exclusion. The pure exterior residual-degree-three branch, residual degree at least four, full primary-kernel control, unrestricted induction, and universal RC remain outside this result.
