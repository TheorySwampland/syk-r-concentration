# Low odd-rank handoff review

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_stratum_review`, uninvolved in the source's derivation. Verdict: **PASS for the complete frozen handoff at the bound hash, with its class dimensions understood projectively and with its stated moving-base restriction retained.** No mathematical correction is required. The report supplies the details needed to use the sketch-level deductions as premises. It does not complete the pure-two-form branch or any larger residual degree.

## Source binding

The unit `ENTRY.md` and `input/README.md` were read completely. The complete frozen handoff and every complete source or review in the following table were read. Current hashes were recomputed. The restriction theorem is now independently accepted at the same hash already observed by the handoff; its former pending status is historical. The complete primary-open pair was read to delimit what primary restrictions do and do not permit; its cubic-specific results are not premises of the argument below.

All paths are relative to `msg/`.

| Source or review | SHA-256 |
| --- | --- |
| `low-odd-rank-handoff.md` | `ed4dc426e5ea6f6b6116f21b59ac791d2d7dfce96fbe25882cda596da4e0ca32` |
| `multi-vector-restriction-and-cubic-twelve-repair.md` | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` |
| `two-variable-kernel-fiber-and-restriction-review.md` | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` |
| `two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `two-variable-primary-open-incidence.md` | `cfb3932349eaabe2e8bab549ccf2970bbd00f0fe48d5ead10095c0b02ae2df63` |
| `two-variable-primary-open-incidence-review.md` | `33ffd1718561737c81a7b5cedb72751938f7b8f3a1480c72ac074a39ce23563d` |

The accepted restriction is used only for its exact general theorem; its cubic finite premises need no replay. The mixed and auxiliary criteria are used at their actual weighted-cohomology scope. No numerical rank trial, matrix construction, coefficient search, certificate replay, author-source edit, aggregate edit, or commit was performed. The Markdown style skill was applied.

## Reduction and incoming boundary

Let $A=R_r\otimes\Lambda X$, with $|t|=2$, $\dim X=s$, odd $q\ge3$, and $H_D^{<\ell}=0$. For a nonzero bottom class $a$, let $L$ be its entire vector annihilator, $k=\dim L$, and $m=\ell-k$. The accepted restriction theorem gives $k\le\ell$ and the unique reduced cohomology class, with determinant-line factor,

$$
a=\operatorname{vol}(L)b,
\qquad b\in H_{D_L}^{m},\qquad b\ne0.
$$

Its next-degree injection shows that a nonzero quotient vector annihilating $b$ would enlarge the original annihilator. Thus $b$ has zero vector annihilator in the actual quotient cohomology, not merely in the underlying chain space.

For odd evaluation the target is degree $\ell+q-2$. Apply the restriction theorem's next-degree injection with $j=\ell+q-3$; it gives an injection

$$
\det(L)\otimes H_{D_L}^{m+q-2}
\hookrightarrow H_D^{\ell+q-2}.
$$

Coefficient restriction $A^{q-2}\to A_L^{q-2}$ is surjective. A coefficient containing a factor of $L$ wedges to zero against its volume. Therefore the image rank of the full allowed odd coefficient action on $a$ is exactly the rank of $A_L^{q-2}b$ in $H_{D_L}^{m+q-2}$. This proves the setup's equality while retaining every incoming boundary at the target.

## Maximal annihilator

When $k=\ell$, the nonzero reduced class has degree zero and is represented by a nonzero scalar. It is a cycle precisely when $D_L=0$. The quotient differential is then zero in every degree. Put $d=s-\ell$. The odd evaluation image consequently has exact dimension

$$
e(d)=\dim A_L^{q-2}
=\sum_{j=0}^{r-1}\binom d{q-2-2j}.
$$

This is an actual cohomology dimension: the original target may have boundaries, but the accepted injection prevents those boundaries from killing any of these reduced images. Conversely, if $D_L=0$ and the old lower gap holds, the class $[\operatorname{vol}L]$ is nonzero and has annihilator exactly $L$, since the quotient degree-one space has zero differential and wedge inclusion is injective there.

For each $L\in\mathrm{Gr}(\ell,X)$, the restriction of $D$ is a surjective linear map from $A^q$ to $A_L^q$. Its rank is the constant

$$
f(d)=\dim A_L^q=\sum_{j=0}^{r-1}\binom d{q-2j}.
$$

The pairs $(D,L)$ satisfying $D_L=0$ therefore form the kernel vector bundle over this Grassmannian, of dimension

$$
\dim A^q+\ell d-f(d).
$$

Intersecting with a nonempty old-good open gives either the empty set or an open subset of this irreducible bundle of the same dimension. Mapping $(D,L)$ to $(D,[\operatorname{vol}L])$ is injective on this intersection, with inverse recovering $L$ as the actual vector kernel. On constant-rank charts that inverse is algebraic. The corresponding **projective** class incidence has the displayed dimension. If classes are instead parametrized as nonzero vectors, an additional scalar dimension must be included; that affine interpretation is not used in the accepted incidence test.

Subtracting the full old-base dimension is legitimate for the total relative dimension and for a general fixed old fiber: a dominant component has general fiber of dimension $\ell d-f(d)$, whereas a nondominant projection has empty fiber over a suitable dense old open. In particular, a negative relative dimension forces general emptiness. It does not bound every special fixed old fiber by a negative or unusually small number.

For the actual odd-coefficient equation at a projective class, with any fixed actual secondary value on a fixed primary kernel, the coefficient fiber is empty or an affine space of codimension exactly $e(d)$. Thus the moving-base bad incidence has smaller dimension than the total old-and-odd coefficient space whenever

$$
\ell d-f(d)<e(d).
$$

The same statement holds after including arbitrary primary parameters in the ambient space: simply ignoring their primary constraints gives an upper bound, and the actual secondary value only translates or empties the odd fiber. This establishes exclusion of this class stratum on a dense coefficient open. It establishes no uniform exclusion over every exceptional old tuple.

## Standard-parameter inequality

For $q=2h+3$, $1\le r\le h+1$, $s=2K$, and $\ell=K-h+r-2$, set $c=h-r+2\ge1$. In the nonempty bottom branch $\ell\ge0$, one has $d=\ell+2c$. The last summands in the two weighted sums give

$$
e(d)\ge\binom d{2c-1}=\binom d{\ell+1},
\qquad f(d)\ge\binom d{2c+1}=\binom d{\ell-1}.
$$

When $c\ge2$ and $\ell\ge2$, both $\ell+1$ and its complement $2c-1$ are at least three. Binomial unimodality gives $\binom d{\ell+1}\ge\binom d3$. Also $\ell\le d-4$, and

$$
\binom d3-d(d-4)=\frac{d(d^2-9d+26)}6>0,
$$

because the quadratic has negative discriminant and positive leading coefficient. For $\ell=0$, the lower bound $e(d)\ge d$ is positive; for $\ell=1$, $d\ge5$ and $\binom d2>d$. Hence $e(d)>\ell d$ throughout this case.

For $c=1$, $d=\ell+2\ge2$, and

$$
e(d)+f(d)-\ell d
\ge d+\binom d3-(d-2)d
=\frac{d(d-4)(d-5)}6.
$$

This is strictly positive at all integers $d\ge2$ except $4,5$, where it is zero. When $r\ge2$, the additional degree-three summand in $e(d)$ is distinct from its degree-one summand and is positive at both exceptions. Thus every standard $q\ge5$ block passes this maximal-annihilator test. For $q=3$, necessarily $r=1$, and equality occurs precisely at $s=6,8$. This equality does not prove failure of repair there. At cubic twelve, $(\ell,d)=(5,7)$ gives relative class dimension $35-35=0$ and odd rank seven, as asserted.

## Residual degree one

If $m=1$, the reduced class is represented by a nonzero quotient vector $v$. There is no incoming boundary in degree one because $q\ge3$. Its square is zero already in the exterior algebra, so $v$ annihilates this nonzero class. This contradicts the zero vector-annihilator conclusion of the reduction. The branch is therefore impossible for every stated parameter, including $r=1$.

## Residual degree two with a nonzero scalar $t$ term

Write $b=\omega+ct$. This degree has no incoming boundary. At the odd-action target the only incoming source is $A_L^0$, so its incoming image is $\mathbb C D_L$, of dimension at most one. Since $D_Lb=0$, every raw product $Eb$ is a cycle. Consequently

$$
\epsilon(a)\ge\operatorname{rank}(\mu_b:A_L^{q-2}\to A_L^q)-1.
$$

For $c\ne0$, one must have $r\ge2$, and a projective normalization gives $b=t+\omega$. Scaling every exterior vector by $\lambda$ sends this to $t+\lambda^2\omega$. For $\lambda\ne0$ the raw multiplication maps are conjugate by graded algebra automorphisms. Their limit at $\lambda=0$ is multiplication by $t$, whose rank is exactly

$$
\sum_{j=0}^{r-2}\binom n{q-2-2j},\qquad n=s-k.
$$

Rank can only fall at this limit. This is a raw-algebra degeneration and needs no assertion that the fixed differential is preserved by the scaling; the actual boundary is dealt with separately by the subtraction of at most one. It proves the handoff's bound (3).

Under the standard parameters and $k=\ell-2\ge0$, set $\delta=q-2r+2\ge3$. Direct substitution gives

$$
n=\delta+k+3\ge k+6.
$$

The last term in the rank sum is $\binom n\delta=\binom n{k+3}$. Both lower indices are at least three, so binomial unimodality gives $\epsilon\ge\binom n3-1$.

For a fixed old tuple, the projective classes in this branch are parametrized locally by $L\in\mathrm{Gr}(k,X)$ and the normalized form $t+\omega$ on $X/L$. The Grassmannian contributes $kn$ and the quadratic form contributes $\binom n2$. The cycle condition and exact-annihilator condition can only reduce the image dimension. There is no uncounted scalar parameter after projective normalization. Thus the actual projective class stratum has dimension at most $kn+\binom n2$.

Using $k\le n-6$ gives exactly

$$
\binom n3-1-kn-\binom n2
\ge\frac{n((n-6)^2+5)}6-1>0,
$$

where $n\ge6$ makes the last quantity at least four. This strict gap proves generic odd-coefficient avoidance of the entire branch for every fixed good old tuple, and also after restricting to any fixed actual primary kernel and retaining its fixed actual secondary map.

For precision, the class branch is locally closed rather than necessarily projective. Constant-rank charts and a finite stratification give an algebraic bad incidence with fibers empty or affine of codimension at least the rank bound. Its dimension is strictly below the odd-coefficient-space dimension. The closure of its projected constructible image is consequently proper, yielding the required dense nonempty coefficient open. Projective properness of this single locally closed branch is neither true in general nor needed.

## Pure two-form and remaining boundary

When $c=0$, a nonzero rank-two two-form is decomposable and is annihilated by either vector factor. Zero vector annihilator therefore requires $\operatorname{rank}\omega\ge4$. Every such form has a degeneration to a rank-four form on a four-dimensional symplectic support. On that support, multiplication by the rank-four form has ranks $1,4,1$ from exterior degrees $0,1,2$, respectively, and rank zero in higher source degrees. Tensoring with the exterior algebra on the other $n-4$ vectors gives raw rank

$$
\binom{n-4}{p}+4\binom{n-4}{p-1}+\binom{n-4}{p-2}
$$

in exterior source degree $p$. Summing over the actual $t$ powers and subtracting at most the one incoming line proves precisely the handoff's displayed lower bound.

For fixed $\omega$, the literal cycle condition $D_L\omega=0$ is a linear condition on the actual quotient coefficient space $A_L^q$. Its codimension there is exactly the raw rank of $\mu_\omega:A_L^q\to A_L^{q+2}$. Pullback to the full old coefficient space has the same codimension because restriction to the quotient is surjective. Intersecting with the good-old open can give an empty set; it cannot justify treating this codimension as a uniform statement about a class locus over an already fixed special old tuple.

The source does not combine that moving-old coefficient condition with every two-form rank stratum, and this review does not fill that missing step. No conclusion about the whole pure-two-form branch follows from the lower bound alone. Residual degrees at least three also remain unhandled. The accepted deductions therefore cover exactly maximal annihilator, impossibility of residual degree one, the nonzero-$t$ residual-degree-two branch, and the stated preliminary pure-two-form estimates. They supply no all-stratum mixed-action theorem or new RC coverage.
