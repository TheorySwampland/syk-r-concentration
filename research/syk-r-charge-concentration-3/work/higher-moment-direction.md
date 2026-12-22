# A hierarchy of shared moment directions

Date: 2026-10-28. Status: the block hierarchy and power-surjectivity theorem below are proved directly, with independent review pending. The rational-normal-curve section identifies a published exact-dimension input for the same actual coefficient configuration. No finite parameter enumeration or numerical rank certificate is used.

For $F_a(w)=\sum_iw_i^a f_i$, let $K^{(r)}_j(w)$ be the degree-$j$ common kernel of $F_0,\ldots,F_{r-1}$. The next shared moment and all its powers satisfy

$$
\boxed{N\ge(r+2)j-k,\quad 1\le k\le j
\quad\Longrightarrow\quad
F_r(w)^k:K^{(r)}_j(w)\twoheadrightarrow K^{(r)}_{j-k}(w)
\text{ for generic actual }w.}
\tag{1}
$$

Its rank is exactly $[z^{j-k}](1-z)^r(1+z)^N$. All moments use the same weight vector. The case $r=2,k=1,N=4s,j=s$ is the [quadratic moment theorem](moment-direction-rank.md) used in the actual mixed collision calculation.

## Setup and primary dimension

On $T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2)$, $f_i$ is deletion of site $i$. Set

$$
F_a(w)=\sum_{i=1}^Nw_i^a f_i,\qquad
K^{(r)}_j(w)=\bigcap_{a=0}^{r-1}\ker(F_a:(T_N)_j\to(T_N)_{j-1}),
$$

$$
K^{(0)}_j=(T_N)_j,\qquad
h_{N,r}(j)=[z^j](1-z)^r(1+z)^N.
\tag{2}
$$

The deletion operators commute, so $F_r^k$ preserves the preceding common kernel and lowers degree by $k$. The [block hierarchy proof](moment-block-hierarchy.md) establishes

$$
\boxed{N\ge(r+1)j-1
\quad\Longrightarrow\quad
\dim K^{(r)}_j(w)=h_{N,r}(j)\text{ generically}.}
\tag{3}
$$

The proof retains the primary-rank condition. With $r+1$ constant-weight blocks, the first $r$ moments leave one polynomial variable on each tensor of block Lefschetz strings. If all block sizes are at least $j$ except one of size at least $j-1$, at most one capacity can be deficient; its bounded one-variable dimension is exactly the corresponding coefficient of the string Hilbert series multiplied by $(1-z)^r$. This gives a witness of dimension $h_{N,r}(j)$. Induction on $r$, on the generic stratum for the previous moment at degrees $j,j-1$, supplies the matching lower bound. Thus it is a generic dimension theorem, not an arbitrary maximal-rank assumption.

The same note proves the first-power case of (1), with an $(r+2)$-block binary model. The following argument extends that model to arbitrary $k$.

## Actual block witness for the power

Assume $j\ge2$ and choose $r+2$ blocks with

$$
n_1,\ldots,n_{r+1}\ge j,\qquad
n_{r+2}\ge j-k.
\tag{4}
$$

Their total can be any $N\ge(r+2)j-k$. The last block may be empty when $k=j$; it is harmless to retain a formal distinct weight for its degree-zero factor. Give the blocks distinct weights $\lambda_1,\ldots,\lambda_{r+2}$.

Fix block primitive degrees $b_i$, put $h=\sum_i b_i$, and let $a_i=n_i-2b_i$ be the string capacities. The normalized string basis

$$
x_i^u\longmapsto L_i^u\alpha_i/a_i^{\underline u}
$$

makes block lowering exactly $\partial_{x_i}$. The first $r$ actual moments become the directional derivatives with rows

$$
(\lambda_1^a,\ldots,\lambda_{r+2}^a),\qquad 0\le a<r.
\tag{5}
$$

Their common polynomial kernel is a binary polynomial ring. If $d_i$ is the induced derivative direction of $\partial_{x_i}$ on that ring, the $d_i$ are pairwise nonproportional. Otherwise a nonzero polynomial of degree below $r$ would vanish at the $r$ complementary distinct weights. The next moment has derivative direction $d_*=\sum_i\lambda_i^r d_i$, nonzero and not proportional to any $d_i$: a monic degree-$r$ polynomial cannot vanish at the other $r+1$ weights.

Let $\ell_i$ and $\ell_*$ be binary linear forms killed by $d_i$ and $d_*$ respectively. For relative degree $t$, the bounded common-kernel component is

$$
\mathcal B_t=G_t\operatorname{Sym}^{t-\deg G_t}\mathbb C^2,
\qquad G_t=\prod_i\ell_i^{m_i},\qquad
m_i=(t-a_i)_+,
\tag{6}
$$

with dimension $\max(t+1-\sum_i m_i,0)$. This is the same elementary derivative/divisibility equivalence as in the quadratic moment proof. The next moment power is $\partial_{d_*}^k$.

## Binary power lemma

**Lemma.** Suppose $t\ge k$ and the binary capacity exponents in (6) satisfy

$$
\sum_i\min(m_i,k)\le k.
\tag{7}
$$

Then $\partial_{d_*}^k:\mathcal B_t\to\mathcal B_{t-k}$ is surjective.

Put $M=\sum_i m_i$. The kernel of $\partial_{d_*}^k$ on all degree-$t$ forms is $\ell_*^{t-k+1}\operatorname{Sym}^{k-1}$. Since $\ell_*$ differs from every factor of $G_t$, its intersection with (6) has dimension $\max(k-M,0)$. The restricted rank is therefore

$$
\max(t+1-M,0)-\max(k-M,0).
\tag{8}
$$

If $M\le k$, every target capacity exponent $(m_i-k)_+$ is zero, so the target has dimension $t-k+1$, equal to (8). If $M>k$, condition (7) forces $\sum_i\min(m_i,k)=k$. Consequently the target dimension is

$$
\max\left(t-k+1-\sum_i(m_i-k)_+,0\right)
=\max(t+1-M,0),
$$

again equal to (8). This proves the lemma. Components with $t<k$ have zero target and impose no surjectivity condition.

## Capacity estimate and primary stratum

At source degree $j$, put $t=j-h$. For a long block in (4),

$$
m_i\le(2b_i-h)_+.
$$

At most one long block is deficient. For the short block, labelled zero below,

$$
m_0\le(2b_0-h+k)_+.
$$

If one long block has $u=2b_i-h>0$, then $b_0\le h-b_i$ gives $m_0\le(k-u)_+$. Also $m_i\le u$. Hence

$$
\min(m_i,k)+\min(m_0,k)\le k.
$$

If no long block is deficient, (7) is immediate from the single possibly deficient short block. Thus the binary lemma proves the desired surjectivity on every block primitive tensor.

The same witness lies on the generic primary-kernel strata. In every degree $d\le j$, there are at most two deficient capacities: one long and the short block. For two deficient capacities $a,b$, the coefficient of their string numerator over $(1-z)^2$ is

$$
(t+1)-(t-a)-(t-b)+(t-a-b-1)_+
=\max(a+b-t+1,0),
$$

which is exactly the binary dimension in (6). The zero- and one-deficiency cases are immediate. Summing over all primitive tensors proves that the primary kernel dimension at the witness is $h_{N,r}(d)$ for every $d\le j$.

The numerical range in (1) implies $N\ge(r+1)j$, so (3) identifies those dimensions with the full-weight generic dimensions. The source and target therefore form kernel bundles on a nonempty primary-rank open containing this witness. The restricted map is regular there, and surjectivity is open. This proves (1), including its generic transfer and exact rank.

For $j=k=1$, the conclusion is the elementary Vandermonde statement that the row $w^r$ is independent of $1,w,\ldots,w^{r-1}$ when $N\ge r+1$. The case $r=0$ recovers the ordinary Boolean lowering range $N\ge2j-k$.

For a fixed $N$, all finitely many assertions in the stated ranges can be imposed on one common nonempty open. Translation $w\mapsto w+c$ preserves the preceding moment span, and changes $F_r$ only by a combination of earlier moments. Thus every restriction, including its powers, is unchanged by centering.

## Exact rational normal curve identification

For distinct weights put $P_w(t)=\prod_i(t-w_i)$. Suppose $1\le r<N$, and set $d=N-r$. Lagrange interpolation shows that the vectors

$$
u^{(b)}=\left(\frac{w_i^b}{P_w'(w_i)}\right)_{i=1}^N,
\qquad 0\le b\le d-1,
$$

form a basis of the kernel of the $r\times N$ moment matrix. Indeed every pairing uses an exponent at most $N-2$, and independence follows from ordinary Vandermonde evaluation.

Consequently, eliminating the first $r$ moment linear forms gives the exact quotient presentation

$$
\boxed{
T_N/(L_0,\ldots,L_{r-1})
\cong\mathbb C[x_0,\ldots,x_{d-1}]/(\ell_1^2,\ldots,\ell_N^2),
\qquad
\ell_i=\sum_{b=0}^{d-1}w_i^b x_b.}
\tag{9}
$$

Here $L_a=\sum_iw_i^a z_i$. Individual nonzero factors $P_w'(w_i)^{-1}$ have been absorbed into the generators. The points represented by the $\ell_i$ lie on the actual rational normal curve $[1:t:\cdots:t^{d-1}]$.

More strongly, before rescaling these linear generators, Lagrange interpolation gives

$$
L_r\longmapsto x_{d-1}.
\tag{10}
$$

Thus quotienting additionally by $L_r^k$ adds the point at infinity on the same rational normal curve, with generator exponent $k$. It does not add an independently chosen coefficient direction.

Under the polynomial differential pairing, the degree-$j$ quotient in (9) is dual to homogeneous degree-$j$ forms vanishing to order at least $j-1$ at those $N$ curve points. Adding $L_r^k$ changes the dual system by imposing multiplicity $j-k+1$ at infinity. This follows directly by choosing a coordinate in which one linear generator is $x_0$: the condition $\partial_{y_0}^{a}F=0$ is exactly multiplicity at least $j-a+1$ at its projective point.

The primary source [Laface, Postinghel and Santana Sánchez, Theorem 2.1 and Remark 2.2](https://arxiv.org/html/2205.04184v1#S2.Thmtheorem2.1) gives an exact dimension formula for linear systems at arbitrary distinct points on a rational normal curve. Its hypotheses and the specialization of its effective, non-redundant formula are treated in the next section. This is a new published input for all-degree refinements; the direct block proof above does not depend on it.

## Stable threshold and exact boundary from the published formula

For $R\ge2$ moment constraints, set $n=N-R-1\ge2$. In the equal-multiplicity system corresponding to (9), its degree and multiplicity data are

$$
\mathcal L_{n,j}\bigl((j-1)^N\bigr),\qquad
\delta=(R+1)j-N,\qquad
\kappa=\left\lceil\frac{\delta}{R-1}\right\rceil,
\qquad\varepsilon=(R-1)\kappa-\delta.
\tag{11}
$$

Here $\kappa$ and $\varepsilon$ are the source's curve multiplicity and exceeding number. Its linear contribution is precisely

$$
\sum_{u\ge0}(-1)^u\binom Nu\binom{n+j-2u}{n}
=h_{N,R}(j).
\tag{12}
$$

For $j\ge2$ and $N\ge(R+1)j-2$, except $(R,j,N)=(2,2,4)$, one has $n\ge2j-2$. A nonzero $j\times j$ Hankel determinant in the coordinates of the rational normal curve has degree $j$ and vanishes to order at least $j-1$ along the curve. Thus the divisor is effective for every distinct configuration. Also $\kappa\le j-1$, so it is non-redundant. These verify the hypotheses of the cited theorem in the range used here.

Specializing its correction formula gives

$$
\boxed{
\dim K^{(R)}_j(w)=
\begin{cases}
h_{N,R}(j),&N\ge(R+1)j-1,\\
h_{N,R}(j)+1,&N=(R+1)j-2,
\end{cases}}
\tag{13}
$$

for every pairwise-distinct configuration in that range. To see the simplification explicitly, a join indexed by a subset of size $u$ and secant order $t$ enters the source formula with argument

$$
n+j-2u+t(\kappa-j-2).
$$

If $\delta\le0$, all nonlinear corrections vanish. If $\delta=1$, then $\kappa=1$, $\varepsilon=R-2$, and the only possibly nonzero curve correction cancels. If $\delta=2$, the sole surviving correction is the curve itself and equals one: for $R\ge3$ it is $(R-2)-\varepsilon=1$, while for $R=2$ it is $\binom nn=1$. Every $u>0$ or $t\ge2$ term has too small a binomial argument; when $R=2$ the source recursion reduces directly to its initial binomial. This proves (13) from the exact published formula, with its normalization retained.

The exceptional tuple above is elementary: its quotient is the algebra in two variables generated by four squares at distinct points of a projective line, so its degree-two quotient is zero, equal to $h_{4,2}(2)+1$.

Taking $R=r+1$ in (13) and comparing source and target gives a sharp first-power boundary:

$$
\boxed{N=(r+2)j-2,\quad r\ge1,\ j\ge2
\quad\Longrightarrow\quad
\dim\operatorname{coker}\bigl(F_r:K^{(r)}_j\to K^{(r)}_{j-1}\bigr)=1}
\tag{14}
$$

for every distinct weight configuration. The primary dimensions in this comparison are in their stable range. Thus the first-power threshold in (1) cannot be decreased by one, for any $r,j$ in this range. For degree two, the same conclusion also follows from the independent elementary diagonal-evaluation calculation in [moment-block-hierarchy.md](moment-block-hierarchy.md).

## Distinct weight power range and sharp boundary

The published dimension theorem also upgrades the power result (1) from generic to every pairwise-distinct weight configuration, for $r\ge1$. The source of its kernel has the exact inverse-system data

$$
\mathcal L_{n,j}\bigl((j-1)^N,j-k+1\bigr),
\qquad n=N-r-1,
\tag{14a}
$$

with the final multiplicity at infinity. In the range of (1), its curve multiplicity is

$$
\kappa=\left\lceil\frac{(r+2)j-N-k+1}{r}\right\rceil\le1.
$$

For $j\ge2$, every prescribed multiplicity is at least one, so the divisor is non-redundant. It is effective: use a degree-$j$ Hankel determinant on the first $2j-1$ coordinates. The range gives $n\ge2j-2$; if equality occurs, then $r=1,k=j$ and the required infinity multiplicity is only one. Otherwise the determinant omits the infinity coordinate and vanishes there to order $j$. Thus the exact source formula applies. Its output depends only on the numerical data, so the kernel dimension agrees with the generic one already proved by the block argument. Source and target primary dimensions agree throughout the distinct locus by (13), with $r=1$ supplied by ordinary Lefschetz decomposition.

Consequently

$$
\boxed{N\ge(r+2)j-k,\ r\ge1,\ 1\le k\le j
\quad\Longrightarrow\quad F_r^k:K^{(r)}_j\twoheadrightarrow K^{(r)}_{j-k}
\text{ for every distinct }w.}
\tag{14b}
$$

The case $j=1$ is the direct Vandermonde assertion already noted. The direct block proof of generic surjectivity remains independent of this published input.

At the immediately preceding dimension,

$$
N=(r+2)j-k-1,
$$

the numerator defining the curve multiplicity of (14a) is two. Its only extra contribution beyond the linear dimension is one, by the same correction calculation as in (13). The linear contribution itself is

$$
h_{N,r}(j)-h_{N,r}(j-k).
$$

For $r\ge2$, the Hankel determinant verifies effectiveness at this boundary as well: $n\ge2j-2$, and equality can occur only at $r=j=k=2$, where the infinity multiplicity is one. The divisor is non-redundant because its curve multiplicity is one. Subsets containing the infinity point shift the correction argument down by $k\ge1$, so they add no extra curve correction. Higher secant terms vanish by their binomial degree bounds, exactly as in (13).

For $r=1$, the same statement is the adjacent-dimension formula of the inherited [weighted-lowering power theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md), extended to distinct weights by [the transport theorem](conformal-kernel.md). This also covers the empty-system edge cases without applying an effectiveness hypothesis to them.

Hence the sharp power boundary is

$$
\boxed{N=(r+2)j-k-1,\ r\ge1,\ j\ge2,\ 1\le k\le j
\quad\Longrightarrow\quad
\dim\operatorname{coker}(F_r^k|_{K^{(r)}_j})=1}
\tag{14c}
$$

for every distinct weight configuration. This sharpness is a statement at the adjacent dimension; no monotonicity claim about every smaller dimension is inferred.

## Exact primitive repair condition

The same curve model gives a concrete answer to a repair question arising in interior mixed normals. Let $F=f_w$, $M=f_{w^2}$, assume pairwise-distinct weights and

$$
N\ge2j+2,\qquad b=N-2j\ge2.
$$

Then

$$
\boxed{
\operatorname{im}(F^2:P_{j+1}\to P_{j-1})\cap K^{(2)}_{j-1}
=\ker(M^{b-1}:K^{(2)}_{j-1}\to K^{(2)}_{j-b}).}
\tag{15}
$$

In particular, for $\eta\in K^{(2)}_j$,

$$
\boxed{M\eta\in F^2P_{j+1}\quad\Longleftrightarrow\quad M^b\eta=0.}
\tag{16}
$$

Negative target degrees in (15) mean zero. These are statements about actual primitive preimages, not only about an ambient preimage under $F^2$.

Here is the exact identification. In the common kernel of $f$, use linear coordinates

$$
u_a=\sum_i\frac{w_i^a}{P_w'(w_i)}z_i,
\qquad 0\le a\le N-2.
$$

Lagrange interpolation makes

$$
F=\partial_{u_{N-2}},\qquad
M=\partial_{u_{N-3}}+\left(\sum_iw_i\right)\partial_{u_{N-2}}.
\tag{17}
$$

Thus $M=\partial_{u_{N-3}}$ on $K^{(2)}$. Every element of the left side of (15) is $F^2\zeta$ with $\zeta\in P_{j+1}\cap\ker F^3$. Write $X=u_{N-2}$ and the other coordinates as $y$. Such a source has the form

$$
\zeta=X^2a(y)+Xb_1(y)+c(y),\qquad F^2\zeta=2a(y).
$$

Its inverse-system linear series has degree $j+1$ in $\mathbb P^{N-2}$, multiplicity $j$ at the $N$ finite rational-normal-curve points, and multiplicity $j-1$ at infinity. It is effective: a $(j+1)\times(j+1)$ Hankel determinant exists because $N-2\ge2j$, and has the required multiplicities. Its curve multiplicity is

$$
\kappa=Nj+(j-1)-(N-2)(j+1)=3j+1-N.
$$

The exact exceptional-divisor restriction-image theorem recorded in [Laface–Postinghel–Santana Sánchez, Section 1.3, equation (1.8)](https://arxiv.org/html/2205.04184v1#S1.SS3) identifies the coefficient $a(y)$ with the degree-$(j-1)$ system on the projected curve having multiplicities $j-2$ at the finite points and $\kappa_+$ at the tangent point to infinity. All coefficient configurations here are the same fixed distinct weights.

The finite-point conditions are exactly $a\in K^{(2)}_{j-1}$. The tangent point is the $u_{N-3}$ coordinate point, so its extra condition is

$$
\partial_{u_{N-3}}^{b-1}a=0.
$$

Indeed, if $\kappa>0$, then $j-\kappa=N-2j-1=b-1$; if $\kappa\le0$, that derivative order exceeds the degree and the condition is empty. This proves (15). Equation (16) follows because $M\eta$ already belongs to $K^{(2)}_{j-1}$ and $M$ commutes with all earlier moments.

At $N\ge3j+1$, $b\ge j+1$, so (16) is automatic, agreeing with the inherited full surjectivity range of $F^2$. At $N=3j$, the exact obstruction is the single scalar $M^j\eta$. The power theorem (1), with $r=2$ and $k=j$, proves that this scalar is generically nonzero as a functional on $K^{(2)}_j$. Thus the repairable subspace has codimension one at that boundary. Further interior conditions remain explicit powers of the actual quadratic moment rather than unstructured quotient tests.

## Application boundary

The hierarchy supplies exact ranks of actual moment factors with all coefficients correlated through one $w$. At $N=4s$, the first new direction is fully covered by (1), while further first moments at degree $s$ need a different range or the all-degree curve formula. The next power can be covered even when a first-power range fails, according to its explicit threshold.

These rank theorems do not identify which factors occur in a repaired collision normal. The full old-image and lower-normal quotients, source motion, and any simultaneous coefficient requirements must still be checked in that calculation. The already completed quadratic moment factor is used only after that separate actual quotient coefficient is proved nonzero. No universal RC conclusion is asserted here.
