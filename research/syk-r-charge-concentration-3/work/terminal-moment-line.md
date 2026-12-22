# The terminal moment kernel is the detected Vandermonde line

Date: 2026-10-28. Status: proved below using the stated normal-bundle input; independent review pending. This identifies the terminal member of the moment flag for the actual projected-power source. It does not prove injection on the intermediate flag layers or settle RC.

For every $p\ge2$ and every distinct site configuration $a_1,\ldots,a_{3p-1}$, the degree-$p$ common kernel of the first $p$ moment lowerings is exactly the rational-Vandermonde line already known to be detected by the actual multiplier. The next moment lowering kills no nonzero vector on that line.

## Statement and notation

Let $N=3p-1$ and

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
F_j=\sum_i a_i^j f_i,\qquad
K_p^{(r)}=\bigcap_{j=0}^{r-1}\ker(F_j|(T_N)_p).
$$

Here $f_i$ is squarefree deletion and $F_0=f$. Put $P(t)=\prod_i(t-a_i)$ and

$$
R_p(a)=\sum_{|I|=p}
\frac{\Delta(a_I)^2}{\prod_{i\in I}P'(a_i)}z_I.
$$

**Theorem.** For every pairwise-distinct $a$,

$$
\boxed{K_p^{(p)}=\mathbb C R_p(a),\qquad
F_pR_p(a)=R_{p-1}(a)\ne0,\qquad K_p^{(p+1)}=0.}
\tag{1}
$$

The inherited [actual interpolation theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-interpolation.md) gives

$$
\star\bigl(h(a)R_p(a)\bigr)
=-\frac{p!p}{2p-1}R_{p-1}(a)\ne0,
\qquad h(a)=\pi_p\left((\sum_i a_i z_i)^p\right).
\tag{2}
$$

Thus the entire terminal kernel in (1) is injected by the actual multiplier. Its detection is not merely a nonzero test on an otherwise unclassified common kernel.

## Rational normal curve realization

Transpose the moment lowerings in the squarefree coefficient pairing. Then

$$
(K_p^{(p)})^*\cong
\left(T_N/(L_0,\ldots,L_{p-1})\right)_p,
\qquad L_j=\sum_i a_i^j z_i.
\tag{3}
$$

The degree-one quotient has dimension $N-p=2p-1$. Its generator points lie on a rational normal curve of degree $D=2p-2$ in $\mathbb P^D$. The exact coordinate realization can be seen without a generic-position assumption. For $0\le\ell\le D$, the vectors

$$
\left(\frac{a_i^\ell}{P'(a_i)}\right)_{i=1}^N
$$

form a basis of the kernel of the $p\times N$ moment matrix $(a_i^j)_{0\le j<p}$. Lagrange interpolation gives its annihilation because $j+\ell\le N-2$, and independence follows from Vandermonde rank. Therefore the images of the Boolean generators have projective coordinates

$$
[1:a_i:\cdots:a_i^D].
$$

The factors $P'(a_i)^{-1}$ only rescale individual generators and do not affect their square ideals.

Apolarity now identifies the dual of the degree-$p$ quotient in (3) with degree-$p$ forms $G$ on $\mathbb P^D$ vanishing to order at least $p-1$ at these $N$ points of the rational normal curve $C$. Indeed, after moving one generator to the first coordinate, annihilation by its square means that every degree-$p$ dual monomial has exponent at most one in that coordinate, equivalently multiplicity at least $p-1$ at its point.

Consequently it is enough to prove that this fat-point space is one-dimensional for all the indicated distinct points.

## Normal jet forcing

The only imported geometric input is

$$
N_{C/\mathbb P^D}\cong\mathcal O_{\mathbb P^1}(D+2)^{\oplus(D-1)},
\qquad \mathcal O_C(1)=\mathcal O_{\mathbb P^1}(D).
\tag{4}
$$

It is stated explicitly in Lucas Mioranci, [*Normal Bundles of Rational Normal Curves on Hypersurfaces*, Corollary 2.2](https://arxiv.org/html/2209.13199v2#S2.SS1), with a generator description in Proposition 2.1. Here the curve has degree equal to its ambient dimension, so the additional ambient-normal summand in that source is absent. Its field assumptions include $\mathbb C$.

Let $G$ be a degree-$p$ form of multiplicity $p-1$ at the $N$ marked points. Suppose inductively that $G\in H^0(\mathcal I_C^m(p))$, beginning with $m=0$. Its leading normal jet is a section of

$$
\mathcal I_C^m/\mathcal I_C^{m+1}\otimes\mathcal O_C(p)
\cong\operatorname{Sym}^mN_{C/\mathbb P^D}^*\otimes\mathcal O_C(p).
$$

By (4), this is a direct sum of line bundles of degree

$$
d_m=pD-m(D+2).
$$

At each marked point the normal jet vanishes along the curve to order at least $p-1-m$. To see this, use local coordinates consisting of one curve coordinate and normal coordinates: the coefficient of each normal monomial of degree $m$ must have curve order at least $p-1-m$ because the full function has total order at least $p-1$.

For $0\le m\le p-2$, the excess of the required zeros over the line-bundle degree is

$$
\begin{aligned}
N(p-1-m)-d_m
&=(3p-1)(p-1-m)-p(2p-2)+2pm\\
&=p(p-2)+1-m(p-1)\ge p-1>0.
\end{aligned}
\tag{5}
$$

Every component of the normal jet is therefore zero. Exactness of the normal-jet quotient puts $G$ in $H^0(\mathcal I_C^{m+1}(p))$. Induction gives

$$
\boxed{G\in H^0(\mathcal I_C^{p-1}(p)).}
\tag{6}
$$

This argument uses only the distinctness and number of the marked points. It applies to the entire distinct-site locus.

## The unique secant equation

Choose $p-1$ distinct points of $C$. They are linearly independent. On their span $\mathbb P^{p-2}$, the restriction of $G$ is a degree-$p$ polynomial with multiplicity at least $p-1$ at each coordinate vertex. Each variable therefore has exponent at most one in every surviving monomial. There are only $p-1$ variables, so no degree-$p$ monomial survives. The restriction is zero.

Thus (6) forces $G$ to vanish on the closure of the union of these $(p-2)$-planes. This secant locus is an irreducible hypersurface in $\mathbb P^{2p-2}$, with equation

$$
\mathcal H_p(x)=\det(x_{r+s})_{0\le r,s<p}.
\tag{7}
$$

The needed facts can be proved directly here. A sum of $p-1$ curve vectors gives a Hankel matrix of rank at most $p-1$, so (7) vanishes on the locus. The affine parametrization $x_k=\sum_{j=1}^{p-1}\lambda_j t_j^k$ has derivative columns $v_D(t_j)$ and $\lambda_jv_D'(t_j)$; their rank is $2p-2$ for distinct $t_j$ and nonzero $\lambda_j$ by the confluent Vandermonde determinant. The projective secant locus consequently has dimension $2p-3$, hence is a hypersurface.

For irreducibility of (7), induct on $p$. It is linear in $x_{2p-2}$ with leading coefficient $\mathcal H_{p-1}(x_0,\ldots,x_{2p-4})$. The remaining coefficient is not divisible by that irreducible polynomial: setting $x_{p-1}=1$ and all other coordinates to zero makes the smaller determinant zero and the full anti-diagonal determinant nonzero. Gauss's lemma therefore proves irreducibility. The secant locus and the zero set of (7) agree, and their defining equation has degree $p$.

Since $G$ also has degree $p$, it is a scalar multiple of (7). Conversely (7) has multiplicity at least $p-1$ along $C$, because the Hankel matrix has rank one there. The fat-point space is therefore exactly one-dimensional.

## Identification of the line and the next moment

Lagrange interpolation gives, for every polynomial $Q$,

$$
\sum_i\frac{Q(a_i)}{P'(a_i)}=0\quad(\deg Q\le N-2),
\qquad
\sum_i\frac{a_i^{N-1}}{P'(a_i)}=1.
\tag{8}
$$

For a fixed $(p-1)$-subset $J$, the coefficient of $z_J$ in $F_jR_p$ is

$$
\frac{\Delta(a_J)^2}{\prod_{i\in J}P'(a_i)}
\sum_{k\notin J}
\frac{a_k^j\prod_{i\in J}(a_k-a_i)^2}{P'(a_k)}.
$$

The summand numerator vanishes at the indices in $J$. Its degree is at most $N-2$ when $j\le p-1$, so those moments give zero. When $j=p$, it is monic of degree $N-1$, so the sum is one. This proves the first two assertions of (1), using the dimension just established. The vector $R_p$ is nonzero because every displayed coefficient is nonzero at distinct sites; the same holds for $R_{p-1}$. The last assertion of (1) follows immediately.

Equivalently, Cauchy–Binet identifies the generator explicitly with the Hankel determinant in the inverse-system coordinates:

$$
R_p(a)=\det\left(\sum_{i=1}^N\frac{a_i^{r+s}z_i}{P'(a_i)}\right)_{0\le r,s<p}.
$$

Each $z_i$ contributes a rank-one matrix, so this determinant is squarefree, and its coefficient expansion is exactly the stated rational-Vandermonde vector.

## Remaining row layer

The terminal flag $K_p^{(p)}$ and the next vanishing $K_p^{(p+1)}$ are now explicit for all distinct sites, and (2) injects the whole terminal line. This does not inject $K_p^{(2)}=\ker f\cap\ker f_a$ or the intervening quotients $K_p^{(r)}/K_p^{(r+1)}$.

To deduce full top-layer or full-row injection, the actual multiplication map must detect those successive quotient layers with all earlier target images removed. The moment flag's dimensions and its detected endpoint cannot replace those corrected maps. No full projected-power determinant or new complete RC range is claimed.
