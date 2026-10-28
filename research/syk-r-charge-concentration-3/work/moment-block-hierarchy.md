# Shared moment block hierarchy and generic kernel dimensions

Date: 2026-10-28. Status: proved below, with independent review pending. The construction keeps every coefficient vector equal to a power of one weight vector. It establishes a uniform initial Hilbert profile and verifies the generic-kernel condition at the same block witness used for the next moment map. No finite parameter enumeration or numerical rank certificate is used.

The unit [entry](../ENTRY.md) was read in full. This extends the [quadratic moment proof](moment-direction-rank.md). It is an auxiliary Boolean-algebra theorem; realizing its maps in corrected collision normals remains a separate requirement.

## Moment kernel

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
F_a(w)=\sum_{i=1}^Nw_i^a f_i\quad(a\ge0),
$$

where $f_i$ is squarefree deletion and $F_0=f$. Define

$$
K^{(r)}_d(w)=\bigcap_{a=0}^{r-1}\ker\left(F_a:(T_N)_d\to(T_N)_{d-1}\right),
\qquad K^{(0)}_d=(T_N)_d.
\tag{1}
$$

All $F_a$ commute. Hence the actual next moment gives

$$
F_r:K^{(r)}_d\longrightarrow K^{(r)}_{d-1},
\qquad \ker(F_r|_{K^{(r)}_d})=K^{(r+1)}_d.
\tag{2}
$$

Put

$$
h_{N,r}(d)=[t^d](1-t)^r(1+t)^N
=\sum_{a=0}^r(-1)^a\binom ra\binom N{d-a},
\tag{3}
$$

with negative-index binomial coefficients zero.

**Generic dimension theorem.** For $d\ge2$ and $N\ge(r+1)d-1$,

$$
\boxed{\dim K^{(r)}_d(w)=h_{N,r}(d)\quad\text{for generic }w.}
\tag{4}
$$

The same formula holds simultaneously through degree $d$ on one nonempty open. Degree zero is always one, and degree one is the elementary Vandermonde formula $\dim K^{(r)}_1=N-r$ when $0\le r\le N$ and the weights are distinct.

**Next moment theorem.** For $d\ge2$ and $N\ge(r+2)d-1$, the map in (2) is generically surjective and

$$
\boxed{\operatorname{rank}(F_r|_{K^{(r)}_d})=h_{N,r}(d-1).}
\tag{5}
$$

An actual witness has $r+2$ distinct weight values on blocks of sizes at least $d$, except that one block may have size $d-1$. At every such distinct-value block configuration, the source and target of (2) already have the generic dimensions in (4). Thus the witness does not gain rank by enlarging a nongeneric primary kernel.

## A bounded string model

Partition the sites into $B$ blocks with sizes $n_i$. Give block $i$ the weight $\lambda_i$, with the $\lambda_i$ pairwise distinct. Decompose each block into its ordinary Boolean Lefschetz strings. On a tensor of primitive block spaces of degrees $b_i$, let

$$
a_i=n_i-2b_i,\qquad h=\sum_i b_i.
$$

Its relative polynomial model is separately bounded by $\deg_{x_i}\le a_i$, under the identification

$$
x_i^k\longmapsto\frac{L_i^k\alpha_i}{a_i^{\underline k}}.
$$

The block lowering becomes $\partial_{x_i}$. The moment operators therefore become the actual commuting constant derivatives

$$
D_a=\sum_{i=1}^B\lambda_i^a\partial_{x_i}.
\tag{6}
$$

The component in total degree $d$ has relative degree $t=d-h$. The first $r$ moment rows have rank $r$ whenever $r\le B$. Their common kernel in the full polynomial ring is a polynomial ring on $B-r$ linear coordinates.

For $r\le B-1$, the restriction of each coordinate derivative $\partial_{x_i}$ to this polynomial ring is nonzero. Otherwise the coordinate vector $e_i$ would lie in the row span of the Vandermonde matrix, giving a polynomial of degree at most $r-1$ vanishing at the other $B-1\ge r$ distinct values and nonzero at $\lambda_i$.

## One deficient capacity

Suppose

$$
n_1,\ldots,n_{B-1}\ge d,\qquad n_B\ge d-1.
\tag{7}
$$

For a long block, $a_i<t$ implies $2b_i>h$. For the possibly short block, it implies $2b_B\ge h$. Thus at most one capacity is strictly smaller than $t$: two long deficiencies would have sum greater than $h$, and one long deficiency together with the short one would do the same.

If no capacity is deficient, the common moment-kernel component is the full degree-$t$ polynomial space in $B-r$ variables. If only $a_i$ is deficient, the one remaining condition is

$$
\partial_{x_i}^{a_i+1}P=0.
$$

On the common kernel of the moment rows this is a power of a nonzero constant derivative. It is surjective from degree $t$ to degree $t-a_i-1$ before taking its kernel, by choosing coordinates and integrating monomials in that derivative direction. Consequently the bounded common kernel has dimension

$$
\binom{t+B-r-1}{B-r-1}
-\binom{t-a_i-1+B-r-1}{B-r-1}
\tag{8}
$$

in the one-deficiency case, and just the first term otherwise.

Both cases are exactly the coefficient of degree $t$ in

$$
(1-z)^r\prod_{i=1}^B(1+z+\cdots+z^{a_i})
=\frac{\prod_i(1-z^{a_i+1})}{(1-z)^{B-r}}.
\tag{9}
$$

Indeed, at most one numerator factor can contribute a nonconstant term at this degree. This is an exact bounded-space calculation, not an assumption of independence of the capacity conditions.

Multiply (9) by the multiplicity of the tensor of block primitive spaces and shift by $h$. Summing over the block Lefschetz decompositions reconstructs the Hilbert series $(1+z)^N$. Therefore, whenever $B\ge r+1$ and (7) holds,

$$
\boxed{\dim K^{(r)}_d(w)=h_{N,r}(d)
\quad\text{for every distinct block-value configuration}.}
\tag{10}
$$

The same argument applies in every smaller degree: the blocks still obey the corresponding size condition. In particular, (10) supplies the primary dimensions at $B=r+2$, not only at a merged or unrelated specialization.

## Why the block dimensions are generic

For each fixed degree, the kernel dimension of the stacked moment matrix is upper semicontinuous in the full independent weight coordinates. A witness at $B=r+1$ satisfying (7) exists whenever $N\ge(r+1)d-1$, and (10) bounds the generic dimension above by $h_{N,r}(d)$.

The reverse bound follows inductively in $r$. The case $r=0$ is immediate. Assume the generic dimensions for $r-1$ moments are known in degrees $d$ and $d-1$. The current threshold implies both earlier thresholds. On their common nonempty open, (2) gives

$$
\begin{aligned}
\dim K^{(r)}_d
&\ge \dim K^{(r-1)}_d-\dim K^{(r-1)}_{d-1}\\
&=h_{N,r-1}(d)-h_{N,r-1}(d-1)\\
&=h_{N,r}(d).
\end{aligned}
\tag{11}
$$

At degree one, the induction uses the explicit Vandermonde rank rather than a threshold theorem. Combining the lower bound with the actual witness proves (4). In particular the coefficients in (3) are nonnegative throughout the stated range; this follows from their realized dimensions, rather than from an unproved Hilbert-series lower bound.

For any fixed finite set of allowed pairs $(r,d)$, intersecting the corresponding nonempty opens gives one simultaneous open of full weight space. The affine weight space is irreducible, so this intersection remains nonempty.

## The next map at the same witness

Take $B=r+2$ and block sizes satisfying (7). Formula (10) gives the generic dimensions of $K^{(r)}_d$ and $K^{(r)}_{d-1}$ at every distinct block-value point. Applying the same calculation to the first $r+1$ moments, now leaving one polynomial variable, gives

$$
\dim K^{(r+1)}_d=h_{N,r+1}(d).
$$

Since this is exactly the kernel of the next map,

$$
\operatorname{rank}F_r
=h_{N,r}(d)-h_{N,r+1}(d)
=h_{N,r}(d-1).
\tag{12}
$$

This equals the actual target dimension, proving surjectivity at the witness.

Equivalently, the first $r$ moments leave a binary form space. The next moment is a derivative in a direction different from each capacity direction: a contrary proportionality would give a monic degree-$r$ polynomial vanishing at the other $B-1=r+1$ distinct weight values. With at most one active capacity condition, integration in this transverse direction supplies the same surjectivity.

On the full weight open where the two primary dimensions are generic, the spaces $K^{(r)}_d$ and $K^{(r)}_{d-1}$ are vector bundles. The actual polynomial operator $F_r$ restricts to a bundle map between them. Its surjectivity is open, and the preceding witness belongs to that very primary open. This proves (5) over full independent weight space. Intersecting with the pairwise-distinct locus is allowed.

Adding a constant to every weight acts triangularly on the moment rows. It leaves each common kernel unchanged and changes $F_r$ only by earlier moments on that kernel. Hence all assertions descend to centered weights as well.

## Quotient Hilbert profile

Let $L_a=\sum_iw_i^az_i$. Under the squarefree coefficient pairing, $F_a$ is transpose to multiplication by $L_a$. Therefore

$$
\boxed{
\dim\left(T_N/(L_0,\ldots,L_{r-1})\right)_d
=h_{N,r}(d)
\qquad\left(d\le\left\lfloor\frac{N+1}{r+1}\right\rfloor\right)
}
\tag{13}
$$

on one generic open. This is the initial Hilbert profile of the actual moment family. Its moment rows lie on one rational normal curve; no generic-independent-linear-form replacement is used.

## Exact degree two and sharpness

There is an exact formula in degree two throughout the distinct-weight locus, even beyond the initial-profile range. Suppose $0\le r<N$, and put $n=N-r$. Then

$$
\boxed{\dim K^{(r)}_2(w)
=\binom{n+1}{2}-\min\{N,2n-1\}
\quad\text{for every pairwise-distinct }w.}
\tag{14}
$$

To prove this, represent a quadratic squarefree vector by a symmetric matrix $B$ with zero diagonal. The $r$ moment equations are $VB=0$, where $V_{ai}=w_i^a$, $0\le a<r$. Put $F(t)=\prod_i(t-w_i)$. A basis matrix for $\ker V$ is

$$
U_{it}=\frac{w_i^t}{F'(w_i)},\qquad 0\le t<n.
\tag{15}
$$

Lagrange interpolation proves $VU=0$, since the largest exponent is $r-1+n-1=N-2$, and the scaled Vandermonde matrix $U$ has full column rank. Thus every symmetric solution is uniquely $B=UCU^{\mathsf T}$ with $C$ symmetric of size $n$.

The diagonal constraints become

$$
\sum_{t,u=0}^{n-1}C_{tu}w_i^{t+u}=0\qquad(1\le i\le N),
$$

after removing the nonzero factors $F'(w_i)^{-2}$. As $C$ varies, the polynomial on the left ranges over every polynomial of degree at most $2n-2$. Evaluation at $N$ distinct points has rank $\min\{N,2n-1\}$. Subtraction from $\dim\operatorname{Sym}^2\mathbb C^n$ proves (14).

Formula (14) has two useful consequences. First, the expected coefficient $h_{N,r}(2)=\binom{n+1}{2}-N$ is correct exactly when $N\ge2r+1$ in the range where the comparison is nontrivial. Second, for the next map at the immediately adjacent size

$$
N=2r+2,
$$

the target $K^{(r)}_1$ has dimension $r+2$, while the difference of the two degree-two kernel dimensions in (14) is $r+1$. Thus

$$
\boxed{\dim\operatorname{coker}\left(F_r:K^{(r)}_2\to K^{(r)}_1\right)=1
\qquad(N=2r+2).}
\tag{16}
$$

Consequently the general sufficient threshold $N\ge(r+2)d-1$ is sharp as a theorem uniform in the degree: already at $d=2$, lowering it by one fails for every $r\ge0$. This is an all-parameter symbolic obstruction, not a finite set of rank tests. No optimality in every higher degree is asserted.

## Application boundary

For the quadratic-moment collision factor, $r=2$, $N=4s$, $d=s$, equation (5) recovers the exact rank in the preceding note. The higher hierarchy provides further actual moment maps when the stated ambient threshold holds. It does not guarantee the next cubic moment is onto at the same critical ambient size $4s$, because its sufficient threshold would be $N\ge5s-1$.

Every use in a collision argument must retain the actual kernel on which the moment acts and the complete lower-normal quotient. The present hierarchy supplies a proved factor rank and a generic-stratum witness; it does not itself establish a new corrected collision rank or RC.
