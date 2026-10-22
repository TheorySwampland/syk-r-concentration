# Conormal shadow cap

Date: 2026-10-23. Status: uniform theoretical deduction, awaiting review. The unit entry was reread in full. No finite exterior instance, numerical rank calculation, or parameter enumeration was used.

The small conormal product in the [cross-product cap](conormal-cross-product-cap.md) permits a stronger shadow argument. For every odd $q\ge51$, a nonempty full coefficient open on $3q+3$ variables satisfies the following bound on every two-plane quotient:

$$
\boxed{\quad
\dim\operatorname{Ann}(C\bmod U)^q
\le T_q:=\binom{3q+1}{q}-\binom{3q-1}{q+1}.
\quad}
\tag{1}
$$

The normalized cap tends to $1/9$, improving the spectral threshold $2/\sqrt3-1$. This is a bound on the possible raw kernel, not vanishing of its cohomology.

## Product and shadow inequality

Put

$$
n=3q+1,\qquad M=\binom nq,\qquad B=\binom n{q+1},
\qquad R_q=\binom{2q+1}{q}.
\tag{2}
$$

Suppose

$$
K\subset\Lambda^qV,\quad A\subset\Lambda^{q+1}V,
\qquad \dim K=k,\qquad \dim A=B-M+k,
\qquad c=\dim(KA).
\tag{3}
$$

For integers $r\ge s\ge0$, let $\operatorname{KK}_{r,s}(m)$ be the size of the $s$-shadow of the first $m$ $r$-sets in colexicographic order, with value zero at $m=0$. Kruskal–Katona gives the minimum possible $s$-shadow of an $m$-element $r$-uniform family. We will also use its Lovász form: if $m=\binom xr$ with real $x\ge r$, then this shadow has size at least $\binom xs$. The one-step statement and its proof appear in [Bukh, Theorem 1, with $d=1$](https://arxiv.org/pdf/1009.2375); iteration gives the stated lower level.

The exact necessary inequality is

$$
\boxed{\quad
k+\operatorname{KK}_{2q+1,q+1}
\bigl(\max\{0,k-cR_q\}\bigr)\le M.
\quad}
\tag{4}
$$

To prove it, choose the same additive monomial weight for row-echelon bases of $K$ and $A$. Write $\mathcal K,\mathcal A$ for their leading-support families. Every disjoint pair contributes its union as the leading support of a product. Thus there are at most $c$ distinct union targets of size $2q+1$.

For each such target, delete from $\mathcal K$ all its $q$-subsets. At most $cR_q$ supports are deleted. The remaining family $\mathcal K'$ is cross-intersecting with the unchanged family $\mathcal A$: a disjoint pair would have one of the targets just removed. In particular,

$$
|\mathcal K'|\ge\max\{0,k-cR_q\}.
$$

Complement the members of $\mathcal K'$ in $[n]$. Their complements form a $(2q+1)$-uniform family $\mathcal F$. Every member of its $(q+1)$-shadow is disjoint from a member of $\mathcal K'$, and therefore is absent from $\mathcal A$. Consequently,

$$
|\partial_{q+1}\mathcal F|\le B-|\mathcal A|=M-k.
$$

Applying Kruskal–Katona and monotonicity proves (4). The deletion acts on the leading-support family only; it neither alters the actual exterior product nor assumes independent positioning of $K$ and $A$.

There is also an implicit continuous version. If $m=k-cR_q\ge1$ and $x\ge2q+1$ is determined by $\binom{x}{2q+1}=m$, then

$$
\boxed{\qquad k+\binom{x}{q+1}\le M.\qquad}
\tag{5}
$$

## Exact two-coordinate threshold

Define

$$
k_0=\binom{n-2}{q-2}=\binom{n-2}{2q+1},
\qquad T_q=M-\binom{n-2}{q+1}.
\tag{6}
$$

At the exact binomial argument $k_0$, the shadow value is

$$
\operatorname{KK}_{2q+1,q+1}(k_0)=\binom{n-2}{q+1}.
$$

If $k-cR_q\ge k_0$, equation (4) gives $k\le T_q$. If $k-cR_q<k_0$, then $k<k_0+cR_q$. Therefore

$$
\boxed{\qquad k\le\max\{T_q,k_0+cR_q\}.\qquad}
\tag{7}
$$

This conclusion uses a single exact shadow threshold. It does not assume that a two-coordinate family is the extremizer at every density.

The binomial ratios simplify to

$$
\frac{k_0}{M}=\frac{q-1}{3(3q+1)},\qquad
\frac{T_q}{M}=\frac{q^2+12q+5}{3(q+1)(3q+1)},
\tag{8}
$$

and

$$
\frac{T_q-k_0}{M}=\frac{4q+2}{(q+1)(3q+1)}>\frac1q
\qquad(q\ge3).
\tag{9}
$$

The difference is positive; the finite-$q$ dimensions do not give equality at $k_0$. Both normalized thresholds in (8) nevertheless tend to $1/9$.

## Uniform small-codimension consequence

Suppose $c\le2n$. A product of elementary binomial ratios gives

$$
\frac{R_q}{M}
=\prod_{i=0}^{q-1}\frac{2q+1-i}{3q+1-i}
\le\left(\frac{2q+1}{3q+1}\right)^q
\le\left(\frac34\right)^q.
\tag{10}
$$

For $q\ge50$,

$$
\frac{cR_q}{M}
\le2(3q+1)\left(\frac34\right)^q
<7q\left(\frac45\right)^q<\frac1q.
\tag{11}
$$

Here the final scalar inequality holds uniformly: $7q^2(4/5)^q$ decreases for $q\ge50$, since its successive ratio is $(4/5)(1+1/q)^2<1$. At the interval endpoint, $(4/5)^{10}<1/8$ gives

$$
7\cdot50^2(4/5)^{50}<\frac{17500}{8^5}<1.
$$

These are scalar bounds on the whole parameter interval, not exterior-instance computations. Combining (9) and (11) yields $k_0+cR_q<T_q$. Equation (7) therefore proves

$$
\boxed{\qquad c\le2n\quad\Longrightarrow\quad k\le T_q
\qquad(q\ge51\text{ odd}).\qquad}
\tag{12}
$$

For an actual coefficient rank stratum $X\subset\Lambda^qV$, take

$$
K=\operatorname{Ann}(\beta)^q,
\qquad A=\operatorname{Ann}(\beta)^{q+1}
$$

at a smooth general point. The [conormal calculation](conormal-cross-product-cap.md#actual-conormal-space) supplies both $\dim A=B-M+k$ and $c=\dim(KA)\le\operatorname{codim}X$. Thus every constant-rank stratum of codimension at most $2n$ has $k\le T_q$.

It follows that the closed determinantal locus $\{\beta:k\ge T_q+1\}$ has codimension greater than $2n$. For a fixed two-plane quotient of a $(3q+3)$-dimensional space, restriction of coefficients is surjective. The family of quotient planes has dimension $2n$, and its Grassmannian is projective. The bad-quotient incidence consequently has a proper closed image, proving the nonempty full coefficient open asserted in (1).

Since its quotient coefficients are nonzero, their incoming degree-zero image is one-dimensional. The corresponding cohomology bound is

$$
h_{C\bmod U}^q\le T_q-1
\qquad\text{for every two-plane }U.
\tag{13}
$$

## Density optimization

The continuous inequality (5) also identifies the threshold without presuming an extremizer. Consider any sequence with $q\to\infty$, $cR_q/M\to0$, and $k/M\to\alpha>0$. Write $x=n-\delta_q$ in (5). The numbers $\delta_q$ remain bounded: comparison with $\binom{n-j}{2q+1}/M\to3^{-j}$ for a sufficiently large fixed integer $j$ supplies such a bound.

For bounded real $\delta$, the product formula for generalized binomial coefficients gives, uniformly on bounded intervals,

$$
\frac{\binom{n-\delta}{2q+1}}{\binom n{2q+1}}
\longrightarrow3^{-\delta},\qquad
\frac{\binom{n-\delta}{q+1}}{\binom n{q+1}}
\longrightarrow(2/3)^\delta.
\tag{14}
$$

For example, take logarithms of the products $\prod_{i=0}^{r-1}(1-\delta/(n-i))$; the squared-error sum is $O(1/q)$, while the first-order sum tends to $\log(n/(n-r))$. Thus $\delta_q\to-\log\alpha/\log3$.

Dividing (5) by $B$ and using $M/B\to1/2$ proves

$$
\boxed{\qquad
\alpha^\gamma\le\frac{1-\alpha}{2},
\qquad \gamma=\frac{\log(2/3)}{\log(1/3)}.
\qquad}
\tag{15}
$$

The left side is strictly increasing in $\alpha$, and the right side strictly decreasing. Their unique intersection is $\alpha=1/9$, because $(1/9)^\gamma=4/9$. Consequently (15) implies $\alpha\le1/9$. This proves the asymptotic optimization for all possible limiting densities, rather than only checking the proposed two-coordinate family.

## Limit of the available input

The constant $1/9$ cannot be improved using only the dimension relation (3) and the small product. Fix two coordinate vectors. Let $K$ be the span of all degree-$q$ monomials containing both, so $\dim K=k_0$. Let $A_{\max}$ be the span of all degree-$(q+1)$ monomials meeting this pair. Then

$$
KA_{\max}=0,
\qquad \dim A_{\max}=B-\binom{n-2}{q+1}.
$$

By $T_q>k_0$, the integer $B-M+k_0$ is smaller than $\dim A_{\max}$. Choose any subspace $A\subset A_{\max}$ of exactly that dimension. Then (3) holds exactly, $KA=0$, and $k_0/M\to1/9$.

This is an abstract pair of exterior subspaces. It is not asserted to equal the two annihilator degrees of one actual coefficient, and does not refute a stronger theorem using principal-annihilator structure or the established quotient-avoidance properties.

With the stronger quotient hypotheses of the [syzygy filtration](two-plane-syzygy-filtration.md) also imposed, replacing its raw-kernel cap by $T_q$ makes the sufficient collective-syzygy allowance

$$
\lambda_q s_{q-2}(Q,W_Q)
<2\binom n{q-1}-2\binom{3q-1}{q-1}-2T_q-5n+4.
\tag{16}
$$

Writing $e=\binom n{q-1}$ and $K_q=\binom{3q-1}{q-1}$, its exponential part has the exact simplification

$$
2e-2K_q-2T_q
=\frac{q^2-9q-4}{(q+1)(3q+1)}M
=3(2e-4K_q).
\tag{17}
$$

Thus it triples the previous exponential allowance, and is asymptotic to $M/3$.

For every odd $q\ge53$, there is a simpler sufficient collective target. Put

$$
D_q=\binom{3q-1}{q-2},\qquad
\lambda_q=\frac{5q+2}{2q+2}.
$$

Then

$$
\boxed{\quad
s_{q-2}(Q,W_Q)\le D_q
\quad\Longrightarrow\quad\text{the sufficient inequality (16).}
\quad}
\tag{18}
$$

Equivalently, the multiplication map from the same three generators need only have rank at least $2D_q$ on coefficient degree $q-2$ for one quotient $Q$. Full injection, whose target rank would be $3D_q$, is stronger than required.

To prove (18), note $D_q/M=(q-1)/(3(3q+1))$. Subtracting $\lambda_qD_q$ from (17) leaves

$$
M\frac{q^2-51q-22}{6(q+1)(3q+1)}.
$$

For $q\ge53$, its numerator is at least $q$. Also $M\ge\binom n4$, so this difference is at least

$$
\frac{q(3q)(3q-1)(3q-2)}{144(q+1)}
\ge\frac{q^3}{24}>15q+1=5n-4.
$$

This proves the strict margin in (16). The original quotient-gap hypotheses of the syzygy filtration are still required; when they are supplied by the FKN theorem, its unspecified sufficiently-large-$q$ threshold must also hold.

The collective rank bound $2D_q$ has not been proved. Neither (1), (16), nor the reduction (18) establishes new RC vanishing.
