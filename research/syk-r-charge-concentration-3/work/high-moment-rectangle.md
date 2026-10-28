# Exact high moment kernels and their first complete injection

Date: 2026-10-28. Status: proved below with the stated geometric inputs; independent review pending. The new result classifies an entire interval of the actual moment flag. The width-two and invariant-sector operator injections are inherited from [rectangle-cartan.md](rectangle-cartan.md); the classification upgrades them to statements about full moment kernels. The full projected-power determinant and RC remain unresolved.

For $N=3p-1$, every common moment kernel $K_p^{(r)}$ with $\lceil p/2\rceil+1\le r\le p$ is exactly a rational-Vandermonde rectangle space of width $p-r$. This is an equality of the full kernel, not just a constructed subspace. Combining it with the previously proved injection of the actual rectangle operator on every symmetric source of separate degree at most two shows that $M_h$ injects the entire flag member $K_p^{(p-2)}$ for every $p\ge6$, of dimension $\binom{p+2}{2}$, as well as all narrower members.

## Moment flag

Let $p\ge2$, $N=3p-1$, and let $a_1,\ldots,a_N$ be distinct complex numbers. Retain

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\quad
F_j=\sum_i a_i^j f_i,\quad
K_p^{(r)}=\bigcap_{j=0}^{r-1}\ker(F_j|(T_N)_p),
$$

and $h=\pi_p((\sum_i a_i z_i)^p)$. Put $P_a(t)=\prod_i(t-a_i)$ and

$$
R_p[Q](a)=\sum_{|I|=p}
\frac{\Delta(a_I)^2Q(a_I)}{\prod_{i\in I}P_a'(a_i)}z_I.
\tag{1}
$$

For an integer $d\ge0$, let $\mathscr R_{p,d}$ be the symmetric polynomials in $p$ variables with separate degree at most $d$.

**High moment theorem.** If

$$
\lceil p/2\rceil+1\le r\le p,
$$

then for every distinct $a$,

$$
\boxed{
K_p^{(r)}=R_p[\mathscr R_{p,p-r}](a),\qquad
\dim K_p^{(r)}=\binom{2p-r}{p}.}
\tag{2}
$$

The terminal case $r=p$ agrees with [terminal-moment-line.md](terminal-moment-line.md).

## Normal forcing for the entire interval

Transpose the moment operators and eliminate their $r$ independent linear forms. The Vandermonde/Gale argument in the terminal note applies with

$$
D=N-r-1=3p-r-2.
$$

It identifies $K_p^{(r)}$ with degree-$p$ forms on $\mathbb P^D$ having multiplicity at least $p-1$ at the $N$ distinct marked points $[1:a_i:\cdots:a_i^D]$ on the rational normal curve $C_D$. The inverse-system coordinates are

$$
x_\ell=\sum_i\frac{a_i^\ell z_i}{P_a'(a_i)},\qquad 0\le\ell\le D.
\tag{3}
$$

The verified normal-bundle formula is $N_{C_D/\mathbb P^D}=\mathcal O_{\mathbb P^1}(D+2)^{D-1}$; see Mioranci, [Corollary 2.2](https://arxiv.org/html/2209.13199v2#S2.SS1). A degree-$p$ form already vanishing normally to order $m$ has leading jet of degree $pD-m(D+2)$ on the curve. The marked fat-point conditions force zeros of total order $N(p-1-m)$. Their difference is

$$
N(p-1-m)-pD+m(D+2)
=p(r-2)+1-m(r-1).
\tag{4}
$$

For $0\le m\le p-2$, the minimum is $2r-p-1$, which is strictly positive in the stated range. Induction on the normal jet, exactly as in the terminal note, forces every such form to lie in $H^0(\mathcal I_{C_D}^{p-1}(p))$.

Restricting it to the span of $p-1$ curve points shows that it vanishes on the $(p-2)$-secant variety: multiplicity $p-1$ at those coordinate vertices would allow exponents at most one, incompatible with total degree $p$ in only $p-1$ variables.

For this step beyond the hypersurface case, use the checked Hankel ideal theorem. Conca–Mostafazadehfard–Singh–Varbaro, [*Hankel determinantal rings have rational singularities*, Section 1 and the parametrization preceding Theorem 2.1](https://arxiv.org/html/1709.05685v3#S1), identify the ideal of this secant variety with the maximal minors of the $p\times(D-p+2)$ Hankel matrix. Their Section 1 also gives the minimal Eagon–Northcott resolution; in particular these degree-$p$ maximal minors are a minimal generating family. Here

$$
D-p+2=2p-r\ge p,
$$

so the specified theorem applies. Each maximal minor vanishes to order at least $p-1$ along the curve because the matrix has rank one there. Thus the original fat-point space equals the degree-$p$ span of these minors.

Apply Cauchy–Binet to a minor with columns $0\le j_1<\cdots<j_p\le2p-r-1$, using (3). Its coefficient at $z_I$ is

$$
\frac{\Delta(a_I)\det(a_i^{j_b})_{i\in I,1\le b\le p}}
{\prod_{i\in I}P_a'(a_i)}
=\frac{\Delta(a_I)^2s_\lambda(a_I)}
{\prod_{i\in I}P_a'(a_i)},
$$

where $\lambda$ runs through the rectangle $((p-r)^p)$. These are exactly the vectors (1) for a Schur basis of $\mathscr R_{p,p-r}$. Their independence also follows from the exterior power of the Vandermonde evaluation matrix, as in the inherited interpolation theorem. Their number is $\binom{2p-r}{p}$, proving (2).

The strict endpoint in (4) is retained. At $2r=p+1$ the last normal-jet degree equals the required zero count, so this argument does not identify the full kernel with that rectangle.

## Inherited covariant family

The following covariance and invariant-sector consequence are recalled from [rectangle-cartan.md, equation (1) and the lower-width invariant theorem](rectangle-cartan.md#invariant-sector-at-every-lower-width). They specify the actual operator on the rectangles appearing in (2); they are not new operator injection results.

Put $n=p-1$. The inherited actual operator, on any subspace of separate degree at most $d\le n$, is

$$
\Psi^{(0)}Q(Y)=\sum_{j=0}^{d}\mu_j(Y)[x^j]Q(Y,x),\qquad
\mu_j(Y)=\frac{e_j(Y\sqcup Y)}{\binom{2n}{j}},
$$

where $Y$ has $n$ variables. Extend it by

$$
\Psi^{(k)}Q(Y)=\sum_{j=0}^{d}\mu_{j+k}(Y)[x^j]Q(Y,x),
\qquad 0\le k\le2n-d.
\tag{5}
$$

The outputs have separate degree at most $d+2$. Use the source operators

$$
e_X=\sum_{i=1}^{p}\partial_{X_i},\qquad
f_X^{(d)}=\sum_{i=1}^{p}(X_i^2\partial_{X_i}-dX_i),
$$

and the output operators $e_Y=\sum_i\partial_{Y_i}$ and $f_Y^{(d+2)}=\sum_i(Y_i^2\partial_{Y_i}-(d+2)Y_i)$. The same elementary-symmetric calculation as for the full rectangle gives

$$
e_Y\Psi^{(k)}-\Psi^{(k)}e_X=k\Psi^{(k-1)},
$$

$$
\boxed{
f_Y^{(d+2)}\Psi^{(k)}-\Psi^{(k)}f_X^{(d)}
=-(2n-d-k)\Psi^{(k+1)}.}
\tag{6}
$$

The coefficient at the endpoint is zero. To verify it directly, use
$\sum_iY_i^2\partial_{Y_i}\mu_j=2e_1(Y)\mu_j-(2n-j)\mu_{j+1}$ and insert $Q(Y,x)=\sum_{j=0}^d c_j(Y)x^j$. The surviving coefficient is $-(2n-j-k)-(j-d)=-(2n-d-k)$.

This family has zero common kernel. The [apolar reconstruction theorem](dirichlet-structure.md) makes $H_n=(\mu_{j+k})_{0\le j,k\le n}$ generically invertible. Since $d\le n$ and $2n-d\ge n$, the rectangular system in (5) contains the first $d+1$ columns and all $n+1$ rows of that invertible matrix. Thus its coefficient vector is zero whenever all outputs vanish.

It follows from (6) that $\Psi^{(0)}$ injects every source invariant for the width-$d$ action: if $f_X^{(d)}Q=0$ and $\Psi^{(0)}Q=0$, repeated use of (6) kills all components (5), hence $Q=0$. The source action here uses $d$, rather than the larger width $n$; keeping this change is essential.

## Inherited width two injection

The [complete quadratic-width restriction in rectangle-cartan.md, equation (9)](rectangle-cartan.md#complete-quadratic-width-restriction) proves that for every $p\ge3$,

$$
\boxed{\Psi^{(0)}:\mathscr R_{p,2}\longrightarrow
\mathbb C[Y_1,\ldots,Y_{p-1}]^{S_{p-1}}
\text{ is injective}.}
\tag{7}
$$

The cited proof uses the multiplicity-free highest spaces of $\operatorname{Sym}^p(\operatorname{Sym}^2\mathbb C^2)$ and exact positive two-cluster moments. It is already recorded in [RESULT-2.md](../output/RESULT-2.md#middle-invariant-injection). No separate operator novelty is claimed here.

For comparison, width one also has an elementary direct proof: the basis $e_k(X)$, $0\le k\le p$, maps to

$$
e_k(Y)+\frac{e_1(Y)e_{k-1}(Y)}{p-1},
$$

with the usual zero conventions. Every displayed polynomial is nonzero, and their total degrees differ.

## Actual flag consequence

The inherited resultant/evaluation identification transfers (7) to $M_h$ on every distinct-site rectangle realization. Applying (2) with $r=p-2$ is permitted exactly in the uniform range $p\ge6$. Hence

$$
\boxed{
M_h\big|_{K_p^{(p-2)}}\text{ is injective for every distinct }a,
\qquad \dim K_p^{(p-2)}=\binom{p+2}{2},\quad p\ge6.}
\tag{8}
$$

Likewise $M_h$ injects $K_p^{(p-1)}$ of dimension $p+1$ for $p\ge4$, and the terminal line for every $p\ge2$. These are nested source statements and their dimensions are not added together.

The exact high-flag description (2) leaves larger widths $3,4,\ldots,p-r$ as actual rectangle problems, while the lower part of the moment flag is not identified by the normal-jet argument. Neither the wide-rectangle injection nor the corrected maps on all intermediate layers is proved. No full determinant or complete RC parameter range is claimed.

No finite exterior matrix or numerical rank computation is used. The new input from Hankel determinantal geometry is applied to the specified fat-point space, and the actual operator is retained in (5)--(8).
