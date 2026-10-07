# Nearby secondary-stratum table review

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_stratum_review/nearby_table_review`. Verdict: **PASS for the complete frozen source, without correction.**

The source gives the correct complete seven-row stratification for the fixed quintic block, including the actual primary kernels, quotients by every allowed odd coefficient and incoming boundary, and secondary zero-locus codimensions. Every row satisfies the coarse sufficient incidence inequality already without its secondary term. This accepts a bounded classification on this old block, not a uniform induction or a new concentration parameter.

## Source binding

The unit's `ENTRY.md` and `input/README.md` were read in full. The complete frozen source, all three directly bound mathematical sources, and their complete accepted reviews were read. SHA-256 values were checked against the files. Paths below are relative to `msg/`.

| Source or review | SHA-256 |
| --- | --- |
| [Nearby-stratum source](two-variable-secondary-nearby-stratum.md) | `421eab2f3b68530c61fbf524b193b80acbff207307f4ea6f5b50ca6f73c0fa2b` |
| [Positive-stratum source](two-variable-secondary-positive-stratum.md) | `c77f35ec5a0aed8ed61269da2471a60ab9cd16277a410cce6ebde2c783878c6d` |
| [Positive-stratum review](two-variable-secondary-positive-stratum-review.md) | `5497d7c803ab50730908d472ac79d552cbb2caa7b34b1dc603ba30d0e1d1d590` |
| [Mixed-incidence source](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| [Mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| [Complete two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Complete criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

The positive-stratum result is already accepted at its unchanged source hash, as its complete review and the current `output/RESULT.md` record establish. The nearby source's statements that this positive companion awaits review describe its earlier freeze status; they do not describe the present acceptance state. No correction to that frozen historical provenance is needed. The accepted positive-class result establishes only the first row of the new table. The other six rows, their completeness, and the all-class incidence consequence are checked separately below and are not inferred from that earlier review.

This reviewer did not derive, draft, or developmentally check the source. The named author, parent, and contributors remain contributors. The present review covers the whole source. Supplemental child `cubic_sign_check` independently checked source (15)--(20), including the exact three signs in (18), the primary kernel decomposition, the direct-action quotient, and the rank-one degree-five annihilator argument; it also returned PASS. Its component check does not replace the whole-source review.

All verification was analytic. No physical numerical computation, differential-matrix construction, rank trial, coefficient search, determinant trial, or old certificate replay was performed. The Markdown style skill was applied. Only this requested review was written; no frozen source, earlier review, aggregate, input, or certificate was edited, and no commit was made.

## Actual block and boundary

The weighted algebra has top degree eight and the actual differential $t\sigma$ has degree five. Its degree-zero map is nonzero. The maps on $V$ and $W$ are injective with images in the distinct bidegrees $(1,3)$ and $(3,1)$, so $H^0=H^1=0$. The accepted Frobenius duality gives support in $[2,6]$, exactly the required old interval for $(q,r,s,\ell)=(5,2,6,2)$.

In degree two, multiplication by $\sigma$ kills $V\wedge W$ and injects the pure summands $\Lambda^2V,\Lambda^2W$ into distinct bidegrees. The additional vector $t$ is killed because $t^2=0$. There is no incoming degree-two differential. Thus

$$
U=(V\wedge W)\oplus\mathbb Ct,\qquad u=10.
$$

The complete even and odd coefficient dimensions are $p=15+15=30$ and $e=20+6=26$. All degree-five and degree-six chains are closed. Their complete incoming images come from degrees zero and one, respectively, giving exactly

$$
G=H^5=\frac{\Lambda^5X\oplus t\Lambda^3X}{\mathbb Ct\sigma},\qquad
H^6=\frac{\Lambda^6X\oplus t\Lambda^4X}{t\sigma X},\qquad
\dim G=25.
$$

The degree-one differential is injective, so each primary primitive is unique. There is no hidden primitive quotient or discarded boundary in any subsequent calculation.

## Nonzero coefficient of $t$

Normalize $a=t+\omega$. For $B=F+tQ_2$,

$$
Ba=F\omega+t(F+Q_2\omega).
$$

Since $\sigma\omega=0$, the equality $Ba=t\sigma b$ is equivalent to

$$
F=\sigma b-Q_2\omega,\qquad Q_2\omega^2=0.
$$

This proves source (6), with unique parameters $b,Q_2$. At cross ranks zero and one, $\omega^2=0$ and the kernel dimension is $6+15=21$. At ranks two and three, top pairing with the nonzero four-form $\omega^2$ cuts one independent equation on $Q_2$, giving dimension twenty. Hence the primary ranks are $9,9,10,10$.

For an arbitrary odd coefficient $\zeta+tz$, its product with $a$ is $\zeta\omega+t(\zeta+z\omega)$. The map

$$
\xi+t\zeta\longmapsto[\xi-\omega\zeta]\in\Lambda^5X/(\omega^2X)
$$

annihilates the actual incoming line because $\omega\sigma=0$, and every odd action maps to $-\omega^2z$. Conversely, if $\xi-\omega\zeta=\omega^2z$, the odd coefficient $(\zeta+\omega z)-tz$ has action exactly $\xi+t\zeta$. Thus this is the full quotient, not merely a dimension count.

The dimensions of $\omega^2X$ are $0,0,2,6$. At rank two, $\omega^2$ is a nonzero volume on its four-dimensional support, so precisely the two complementary vector directions survive. At rank three, the usual symplectic normal basis shows that $\omega^2:X\to\Lambda^5X$ is an isomorphism. Therefore the odd-action ranks are $19,19,21,25$.

For primary parameters $(b,Q_2)$ and $(c,R_2)$, the ordinary products give

$$
Bc-Cb=2\sigma bc+(t-\omega)(Q_2c-R_2b).
$$

The quotient map subtracts another $\omega(Q_2c-R_2b)$, leaving exactly

$$
2[\sigma bc-\omega(Q_2c-R_2b)].
$$

This checks the sign and factor in source (8); the full quadratic freedom is retained.

### Cross rank zero

The zero condition is the pair of independent conditions $b_V\wedge c_V=0$ and $b_W\wedge c_W=0$. Each dependent-pair locus in a three-space is the rank-at-most-one cone of $3\times2$ matrices and has dimension four. Thus the base dimension is eight, and both unconstrained quadratic coefficients add thirty. This gives $\dim Y_a=38$ in a forty-two-dimensional primary product and $\eta=4$, agreeing with the accepted positive-class source.

### Cross rank one

Write $\omega=v_1w_1$, $Z=\langle v_1,w_1\rangle$, and $N=V'\oplus W'$. Decompose $b=b_Z+y$ and $c=c_Z+z$. Only the $\Lambda^2N$ components of the quadratic coefficients contribute to their projected action, whose image is

$$
v_1w_1(\Lambda^2N\wedge z+\Lambda^2N\wedge y).
$$

For $j=\dim\langle y,z\rangle=2,1,0$, the ranks are respectively $4,3,0$: a nonzero vector in the four-space $N$ gives a three-dimensional subspace of $\Lambda^3N$, and two independent vectors give distinct such subspaces whose sum is all of $\Lambda^3N$.

When $j=2$, the two target directions outside this image are the forms with only $v_1$ or only $w_1$ as a $Z$ factor. Their coefficients are, up to nonzero volume factors and signs, the two determinants in source (11). Each determinant-zero $2\times2$ locus has dimension three. Their product has dimension six, and its $j=2$ subset is nonempty: one may take $y=v_2+w_2$ and $z=v_2+2w_2$. Hence the compatible base has dimension $6+4=10$. The affine quadratic fibers have dimension $30-4=26$, giving total dimension thirty-six.

When $j=1$, both determinants vanish automatically. The part of $\sigma bc$ with both $Z$ factors has the common nonzero direction of $y,z$ as an exterior factor, so it belongs to the rank-three quadratic image. The rank-one $4\times2$ locus has dimension five, hence the base dimension is nine and the fiber dimension twenty-seven. This gives dimension thirty-six again, including cases where one of $y,z$ is zero.

When $j=0$, both vectors lie in $Z$. Then $bc$ is proportional to $v_1w_1$, so $\sigma bc=0$. The base has dimension four and all thirty quadratic coordinates are free, giving dimension thirty-four.

These cases exhaust the base. Their maximum dimension is thirty-six, so $\eta=42-36=6$. No assumption of equidimensionality or equality with target dimension is needed.

### Cross rank two

Let $X=Y\oplus Z$ with $Y$ the four-dimensional symplectic support of $\omega$ and $\dim Z=2$. The quotient is

$$
\Lambda^5X/(\omega^2X)=\Lambda^3Y\wedge\Lambda^2Z,
$$

of dimension four. The primary constraint removes exactly the $\Lambda^2Z$ component of each quadratic coefficient, leaving fourteen coordinates each.

If $c_Z\ne0$, choose its complementary direction in $Z$. Varying the $Y\wedge Z$ part of $Q_2$ produces every $Y\wedge\Lambda^2Z$ vector after multiplication by $c_Z$; multiplication by $\omega$ is an isomorphism $Y\to\Lambda^3Y$. Hence the quadratic map surjects onto the quotient. The case $b_Z\ne0$ is the same with $R_2$. This nonempty open base has dimension twelve and fibers dimension $28-4=24$, totaling thirty-six.

If $b_Z=c_Z=0$, the term $\sigma bc$ has only one $Z$ factor. Every quadratic term has at most one, since the forbidden $\Lambda^2Z$ component is absent. Their possible degree-five components lie in $\Lambda^4Y\wedge Z=\omega^2X$, so all vanish in the quotient. This base has dimension eight and fibers dimension twenty-eight, also totaling thirty-six. Therefore $\eta=40-36=4$.

### Cross rank three

The full odd-action quotient is zero, so $Y_a=P_a^2$ and $\eta=0$.

## Zero coefficient of $t$

For $a=\omega\ne0$, the equality $Ba=t\sigma b$ splits into

$$
F\omega=0,\qquad Q_2\omega=\sigma b.
$$

The first condition is one nonzero top-pairing functional on the fifteen-dimensional $\Lambda^4X$, so its kernel dimension is fourteen. Under exterior bidegree, the mixed component $D\in V\wedge W$ of $Q_2$ must satisfy $D\omega=0$, while every pure quadratic coefficient has image in the corresponding full summand of $\sigma X$. Thus source (16) is a necessary and sufficient description, with no additional compatibility equation.

At cross rank one, $K_\omega=v_1\wedge W+V\wedge w_1$ has dimension $3+3-1=5$. At rank two, writing $\omega=v_1w_1+v_2w_2$ forces every row-three or column-three entry of a kernel matrix to vanish and leaves the trace-zero upper $2\times2$ block, of dimension three. At rank three, the cross multiplication map is identified with $D\mapsto(\operatorname{tr}D)I-D^{\mathsf T}$ after exterior basis choices. Its kernel is zero: a kernel vector is scalar, and its trace then forces that scalar to vanish. The resulting primary kernel dimensions are $25,23,20$, giving $\rho=5,7,10$.

Multiplication $X\to\Lambda^3X$ by $\omega$ has rank four at cross rank one and rank six at ranks two and three. Top pairing gives the same ranks for $\Lambda^3X\to\Lambda^5X$. Since $X\omega$ has only mixed bidegrees, it does not meet $\mathbb C\sigma$. The two powers of $t$ are independent, and therefore $\epsilon=8,12,12$ with exactly the direct-sum quotient in source (17).

### Exact cubic identity

In volume-normalized bases, $F_i\omega=\alpha u_i=\sigma u_i$ and $G_j\omega=z_j\beta=\sigma(-z_j)$; the minus sign comes from moving a vector past the odd volume $\beta$. These establish the unique primitives $u_i,-z_j,0$ for $F_i,G_j,D\in K_\omega$.

Expanding the two three-dimensional volumes gives exactly

$$
F_i u_j-F_j u_i=-\varepsilon_{ijk}v_k\omega,
$$

$$
G_i(-z_j)-G_j(-z_i)=-\varepsilon_{ijk}w_k\omega,
\qquad
F_i(-z_j)-G_j u_i=-m_{ij}\sigma.
$$

For example, the first formula at $(i,j)=(1,2)$ is $v_2v_3u_2+v_1v_3u_1=-v_3\omega$; the second is $-z_2w_2w_3-z_1w_1w_3=-w_3\omega$. The mixed formula uses $F_i z_j=m_{ij}\alpha$ and $G_j u_i=m_{ij}\beta$. Thus all signs in source (18) are literal signs, not merely signs harmless after quotienting.

The remaining mixed terms with $D\in K_\omega$ also lie in $X\omega$. At rank one the primitives lie in $\langle v_1,w_1\rangle$, and multiplying either by $v_1W+Vw_1$ gives a multiple of $\omega$ times a vector. At rank two both factors lie in the symplectic four-space $Y$, and $\Lambda^3Y=\omega Y$. At rank three there is no $K_\omega$. This proves source (19) for arbitrary permitted quadratic coefficients, and annihilates the complete $t$ component in (17).

### Degree-five component

At cross rank at least two, the top-pairing dual of the injective map $X\xrightarrow{\omega}\Lambda^3X$ is surjective onto $\Lambda^5X$. Hence the first summand in (17) is zero.

At rank one the annihilator of $\omega\Lambda^3X$ under the perfect pairing with $X$ is exactly $Z=\ker(\omega:X\to\Lambda^3X)$. The primitives $b,c$ lie in this two-space. For any $z\in Z$, both $cz$ and $bz$ are scalar multiples of $\omega$. Consequently $Fcz=Gbz=0$ by the primary constraints. Thus $Fc$ and $Gb$ annihilate $Z$, which is precisely the condition that they lie in $\omega\Lambda^3X$.

Both projected components therefore vanish for every primary pair at every nonzero cross rank. This proves $Y_a=P_a^2$ and $\eta=0$ in the three zero-$t$ rows.

## Complete row and incidence check

The preceding calculations give the following complete audit. Here $S$ is the projective class stratum and the last column is the coarse expression before adding $\eta$.

| Coefficient of $t$ | Cross rank | $\dim S$ | $\dim P_a$ | $\rho$ | $\epsilon$ | $\dim Y_a$ | $\eta$ | $2\rho+\epsilon$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nonzero | 0 | 0 | 21 | 9 | 19 | 38 | 4 | 37 |
| Nonzero | 1 | 5 | 21 | 9 | 19 | 36 | 6 | 37 |
| Nonzero | 2 | 8 | 20 | 10 | 21 | 36 | 4 | 41 |
| Nonzero | 3 | 9 | 20 | 10 | 25 | 40 | 0 | 45 |
| Zero | 1 | 4 | 25 | 5 | 8 | 50 | 0 | 18 |
| Zero | 2 | 7 | 23 | 7 | 12 | 46 | 0 | 26 |
| Zero | 3 | 8 | 20 | 10 | 12 | 40 | 0 | 32 |

The affine rank-$d$ matrix stratum has dimension $d(6-d)$. In the chart with nonzero $t$ coefficient, normalizing that coefficient identifies the class stratum with the entire affine matrix stratum. With zero $t$ coefficient, one projectivizes the nonzero matrix stratum and subtracts one. These give all displayed dimensions. The nonexistent zero class is excluded, so there is no missing zero-$t$, rank-zero row.

Blockwise basis changes may independently rescale the two volume coefficients. Every argument above remains valid for both coefficients nonzero: at rank one they only multiply the two independent determinant equations by nonzero scalars; at rank two the needed condition remains $\sigma\in\Lambda^2Y\wedge Z$; and the zero-$t$ identities may be derived in volume-normalized bases with an arbitrary cross matrix. Thus rank normal forms do not assert an unavailable symmetry fixing normalized $\sigma$. In particular no single-orbit claim is needed for the full-rank chart.

The minimum coarse expression is $18>u=10$, while every projective stratum has dimension at most nine. Hence the accepted sufficient mixed-incidence criterion applies to every stratum already with $\eta$ omitted. Its full exact bad-fiber codimensions in row order are $41,43,45,45,18,26,32$. These use the actual fiber formula $2\rho+\epsilon+\eta$ and the actual coefficient space of dimension $2p+e=86$.

This proves the asserted coarse incidence consequence for this fixed old bottom. The three positive secondary codimensions add genuine information but repair no failed coarse inequality here. No conclusion about a larger old block, simultaneous success of other truncation lengths, or new RC coverage follows from this table.

## Disposition

**PASS at source SHA-256 `421eab2f3b68530c61fbf524b193b80acbff207307f4ea6f5b50ca6f73c0fa2b`.** All seven rows, primary and odd evaluation ranks, exact secondary fibers, incoming boundaries, identities and signs, normal-form scope, and the stated incidence consequence are justified. No mathematical correction or new computational premise is required. The accepted positive-class source remains distinguished from this newly reviewed nearby classification.
