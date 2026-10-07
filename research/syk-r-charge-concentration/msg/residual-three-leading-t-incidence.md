# Residual degree-three incidence with a nonzero t term

Date: 2026-10-07. Author: Lacia, `/root/generic_obstruction/higher_residual_incidence`. Analytic contributor: `residual_three_structure`. Status: complete contributor derivation, **not independently reviewed**. No numerical rank trial, differential matrix, finite enumeration, certificate replay, input edit, aggregate edit, or commit was performed. The Markdown style skill is applied.

For every actual weighted block, the bottom classes whose maximal vector-annihilator quotient has residual degree three and a nonzero $t$ term satisfy the sufficient moving-base incidence inequality. The proof retains the literal equation $D_Lb=0$ and the actual odd-target boundary space $D_LA_L^1$. It removes this class branch from a dominant bad incidence; it does not settle the other residual degree-three branch or universal concentration.

## Setting

Work over $\mathbb C$. Fix odd $q=2h+3$, $1\le r\le h+1$, even $s$, and

$$
A=\mathbb C[t]/(t^r)\otimes\Lambda X,
\qquad |t|=2,
\qquad \dim X=s,
\qquad \ell=\frac s2-h+r-2.
\tag{1}
$$

Let $\Omega\subset A^q$ be a nonempty open of actual old coefficients $D$ with $H_D^{<\ell}=0$. Put $d=\dim\Omega=\dim A^q$. This is the accepted old support condition, by Frobenius duality. For a nonzero bottom class $a\in H_D^\ell$, let

$$
L=L_a=\{v\in X:va=0\text{ in }H_D^{\ell+1}\},
\qquad k=\dim L,
\qquad Y=X/L,
\qquad n=\dim Y.
\tag{2}
$$

The accepted multivector restriction theorem identifies $a$, up to the determinant line of $L$, with a unique projective class

$$
[b]\in\mathbb P H_{D_L}^{\ell-k},
\qquad A_L=\mathbb C[t]/(t^r)\otimes\Lambda Y,
\tag{3}
$$

where $D_L$ is the quotient of $D$. Its next-degree injection shows that $b$ has zero vector annihilator in $H_{D_L}$. We consider exactly the branch

$$
\ell-k=3,
\qquad b=b_3+t v,
\qquad 0\ne v\in Y.
\tag{4}
$$

Thus $r\ge2$ and $q\ge2r+1\ge5$. There is no incoming boundary in residual degree three or four. Consequently $b$ in (4) is its unique chain representative, $D_Lb=0$ literally, and its zero cohomological vector annihilator is the same as its zero literal vector annihilator.

The top-degree identity $s+2r-2=2\ell+q-1$ gives

$$
\boxed{\ k=n+2r-q-7,\qquad 0\le k\le n-8.\ }
\tag{5}
$$

In particular $n\ge8$. For each $L$, the projective space of all degree-three representatives has dimension

$$
c=\binom n3+n-1.
\tag{6}
$$

The conditions in (4) and zero vector annihilator define a nonempty open of this projective space whenever it is used below. The Grassmann parameter for $L$ has dimension $kn$.

## Degeneration rank

For a degree-three element $b$, write

$$
R_b(p)=\operatorname{rank}(\mu_b:A_L^p\longrightarrow A_L^{p+3}).
\tag{7}
$$

Split $Y=\mathbb C v\oplus Z$ and write

$$
b=v(t+\omega)+\gamma,
\qquad \omega\in\Lambda^2 Z,
\qquad \gamma\in\Lambda^3 Z.
\tag{8}
$$

The literal vector annihilator of $b$ is zero exactly when $\gamma\ne0$. Indeed, for $w=\alpha v+z$, the $t$ component of $wb$ is $zv$. Its vanishing forces $z=0$, after which $wb=\alpha v\gamma$.

Choose a nonzero monomial of $\gamma$, and normalize it to $xyz$ by rescaling one of its basis vectors. Give $v$ weight three, $x,y,z$ weight one, the other basis vectors of $Z$ weight two, and $t$ weight zero. For nonzero $\lambda$, apply the corresponding diagonal change of exterior variables and divide $b$ by $\lambda^3$. The result tends at $\lambda=0$ to

$$
b_0=tv+xyz.
\tag{9}
$$

All terms $v\omega$ have weight at least five, and every other monomial of $\gamma$ has weight at least four. Thus the limit is exact. Rank can only drop at the limit, so every $R_b(p)$ is at least $R_{b_0}(p)$.

The complete rank polynomial of (9) is

$$
\boxed{
\mathcal R_r(z)=\sum_p R_{b_0}(p)z^p
=\left[
\left(\sum_{i=0}^{r-2}z^{2i}\right)(1+z)^3
+z+z^{2r-2}
\right](1+z)^{n-4}.
}
\tag{10}
$$

Here is a direct chain-level derivation. On $\mathbb C[t]/(t^r)\otimes\Lambda(v)$, multiplication by $tv$ has contractible pairs $t^i\mapsto t^{i+1}v$ for $0\le i\le r-2$, and surviving cohomology $\mathbb Cv\oplus\mathbb Ct^{r-1}$. Its rank polynomial is $\sum_{i=0}^{r-2}z^{2i}$ and its cohomology polynomial is $z+z^{2r-2}$. On $\Lambda(x,y,z)$, multiplication by $xyz$ has one contractible pair $1\mapsto xyz$, with rank polynomial one. Tensoring a contractible pair with the second algebra contributes its whole Hilbert polynomial to the source-rank polynomial; tensoring the first cohomology with the second differential contributes $z+z^{2r-2}$. The other $n-4$ variables are spectators. This proves every term in (10).

Frobenius duality on $A_L$, of top degree $\nu_L=n+2r-2$, gives

$$
R_b(p)=R_b(\nu_L-3-p).
\tag{11}
$$

It also gives the same symmetry for (10). Writing $\mathcal R_r(j)=[z^j]\mathcal R_r(z)$, equations (5), (10), and (11) yield

$$
\boxed{
R_b(q)\ge\mathcal R_r(k+2),
\qquad
R_b(q-2)\ge\mathcal R_r(k+4).
}
\tag{12}
$$

## Actual cycle and odd-image estimate

Fix $(L,[b])$. Restriction $A^q\to A_L^q$ is surjective. The equation $D_Lb=0$ therefore cuts out a linear subspace of the full old-coefficient space of codimension exactly $R_b(q)$. Intersection with $\Omega$ can only reduce its dimension. The incidence of old tuples with the classes in (4), viewed over the Grassmannian and projective representative space, consequently has dimension at most

$$
d+kn+c-\mathcal R_r(k+2).
\tag{13}
$$

This is a bound for actual cycles as the old coefficients vary. It does not insert arbitrary classes into a fixed cohomology module. The restriction isomorphism and uniqueness of $L_a$ recover every class in this branch; an upper bound from this parameterization is therefore sufficient even without using its uniqueness.

For the odd coefficient action on the reduced class, the target is exactly

$$
H_{D_L}^{q+1}
=\frac{\ker(D_L:A_L^{q+1}\to A_L^{2q+1})}{D_LA_L^1}.
\tag{14}
$$

All products $Eb$ for $E\in A_L^{q-2}$ are cycles because $D_Lb=0$. Since $A_L^1=Y$, the dimension lost in passing from the literal product image to (14) is at most $n$. Thus

$$
\operatorname{rank}\bigl(A_L^{q-2}\to H_{D_L}^{q+1},\ E\mapsto[Eb]\bigr)
\ge R_b(q-2)-n.
\tag{15}
$$

No boundary space in (14) is discarded or replaced by an unrelated ambient quotient.

Apply the next-degree injection in the accepted restriction theorem with $j=\ell+q-3$. It injects $\det(L)\otimes H_{D_L}^{q+1}$ into $H_D^{\ell+q-2}$. Every reduced odd coefficient lifts to an actual coefficient in $A^{q-2}$. Consequently the old class has actual odd-evaluation rank

$$
\boxed{\ \epsilon_D(a)\ge\mathcal R_r(k+4)-n.\ }
\tag{16}
$$

For fixed old tuple and primary pair, the actual secondary term is fixed. Its cancellation by $Ea$ has either no solution or an affine coefficient fiber of codimension $\epsilon_D(a)$. Allowing both primaries to range freely only adds their full parameter dimension. Equations (13) and (16) therefore make this class branch nondominant in the full old-and-extension parameter space whenever

$$
\boxed{
\mathcal R_r(k+2)+\mathcal R_r(k+4)
>kn+\binom n3+2n-1.
}
\tag{17}
$$

Equivalently, every constant-rank class stratum satisfies the accepted moving-base test $\dim\Sigma-d<\epsilon_D(a)$, which is stronger than needed because the nonnegative primary and secondary codimensions are unused. This argument keeps the actual secondary map fixed on each old-tuple-and-primary fiber; it does not vary that map independently.

## Uniform binomial comparison

The rank polynomial is coefficientwise increasing in $r$, since

$$
\mathcal R_{r+1}(z)-\mathcal R_r(z)
=z^{2r-2}(1+z)^{n-4}(3z+4z^2+z^3).
\tag{18}
$$

If $k\ge1$, then $n\ge9$ and the two indices $k+2,k+4$ both lie between $3$ and $(n-1)-3$. The first summand in (10) contains $(1+z)^{n-1}$. Binomial symmetry and unimodality give

$$
\mathcal R_r(k+2)+\mathcal R_r(k+4)
\ge2\binom{n-1}{3}.
\tag{19}
$$

Since $kn\le(n-8)n$, the difference between the right side of (19) and the right side of (17) is at least

$$
\frac{(n-9)^3+12(n-9)^2+29(n-9)+12}{6}>0.
\tag{20}
$$

This proves (17) for every $k\ge1$.

For $k=0$, monotonicity reduces the comparison to

$$
\mathcal R_2(z)=(1+z)^{n-3}(1+3z+z^2).
\tag{21}
$$

Direct expansion of the degree-two and degree-four coefficients gives

$$
\mathcal R_2(2)+\mathcal R_2(4)
-\left(\binom n3+2n-1\right)
=\frac{(n-8)(n^3-2n^2-5n+30)}{24}.
\tag{22}
$$

The last factor is positive for $n\ge8$. Hence (17) holds for $n\ge9$. At $n=8,k=0$, increasing $r$ from two to three raises the degree-four coefficient by $3(n-4)+4=16$, by (18); every later increase is nonnegative. Thus only $n=8,k=0,r=2$ gives equality in this coarse estimate. Equation (5) identifies it as exactly

$$
(q,s,r,\ell)=(5,8,2,3).
\tag{23}
$$

## Equality-case rank stratum

At (23), the projective representative chart in (4) has dimension $\binom83+8-1=63$. Equations (10)--(12) give

$$
R_b(5)=R_b(2)\ge26,
\qquad R_b(3)=R_b(4)\ge45,
\qquad \epsilon_D(a)\ge37.
\tag{24}
$$

The locus $R_b(2)=26$ is a proper closed subset of this irreducible chart. To see properness without a matrix computation, split the eight exterior variables as

$$
Y=\mathbb Cv\oplus A_3\oplus B_3\oplus\mathbb Cz,
\qquad
b_*=tv+\operatorname{vol}_{A_3}+\operatorname{vol}_{B_3}.
\tag{25}
$$

The $t$ term forces every literal annihilating vector to be a multiple of $v$, and $v(\operatorname{vol}_{A_3}+\operatorname{vol}_{B_3})\ne0$. Thus (25) belongs to the chart in question. The tensor cohomology calculation is

$$
H_{b_*}(z)
=(z+z^2)(3z+3z^2)^2(1+z)
=9z^3(1+z)^4.
\tag{26}
$$

Its degree-two cohomology vanishes, and there is no incoming degree-two boundary. Therefore $\mu_{b_*}:A_L^2\to A_L^5$ is injective, of rank $\binom82+1=29$. The rank-at-most-26 locus is consequently proper, and has dimension at most 62.

On that locus, the relative old-cycle incidence dimension is at most $62-26=36<37\le\epsilon_D(a)$. On its complement, $R_b(5)=R_b(2)\ge27$, so the bound is $63-27=36<37\le\epsilon_D(a)$. Both rank pieces satisfy the required strict moving-base inequality. No assumption about primary rank is needed.

## Conclusion and scope

For every admissible $q,r,s$ and every nonempty old-good open $\Omega$, a nonempty open of the full old-and-extension coefficient space avoids every bad bottom class satisfying (4). Indeed, the finitely stratified bad incidence for this branch has dimension below the total parameter dimension by (17), or by the two rank pieces after (26). Its projection has closure of smaller dimension, whose complement is the asserted open.

The proof uses the exact old cycle equation, the actual target boundaries, and the accepted next-degree restriction injection. It imposes no coefficient search or finite exceptional-case rank computation. The single exceptional inequality is resolved by the symbolic tensor decomposition (25)--(26).

The branch with $b=b_3$ and no $t$ term remains outside this theorem. So do residual degree at least four, and all questions about uniformly controlling the complete primary kernel. This result alone establishes no new concentration dimension and does not prove universal RC.

The direct accepted dependencies are [multivector restriction and odd repair](multi-vector-restriction-and-cubic-twelve-repair.md), its [whole-source review](two-variable-kernel-fiber-and-restriction-review.md), and the [exact mixed incidence](two-variable-mixed-incidence.md). The low-odd-rank handoff is not used as a premise. The contributor supplied the degeneration, exact polynomial, binomial comparison, and equality-case witness; those contributions are incorporated with full derivations above and are not an independent review.

## Source binding

The complete three sources and their complete reviews in the following table were read, and their SHA-256 values were recomputed. Only the stated accepted scopes are used. In particular, no finite cubic endpoint, spectator repair, componentwise kernel-fiber correction, derivative specialization, relative-product inequality, or uniform existence assertion is a premise of this proof. The explicit tensor calculations (10) and (26) are proved here.

| Source or review | SHA-256 | Used scope |
| --- | --- | --- |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Exact maximal-annihilator restriction, lower gap, and next-degree injection |
| [Complete restriction review](two-variable-kernel-fiber-and-restriction-review.md) | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` | Acceptance of that incoming-aware restriction theorem |
| [Mixed incidence](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` | Actual secondary, affine odd-coefficient fiber, and varying-old-base criterion |
| [Complete mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` | Acceptance of those intrinsic incidence and rank-chart statements |
| [Exact weighted criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Actual coefficient spaces, Frobenius top degree, and complete bottom obstruction |
| [Complete weighted-criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` | Acceptance of that weighted and incoming-aware scope |
