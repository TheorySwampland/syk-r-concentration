# Surjectivity of the quadratic moment direction

Date: 2026-10-28. Status: proved below, with independent review pending. The result retains the actual dependence of the three weight vectors $1,w,w^2$. It supplies the quantitative factor needed by a possible mixed collision normal; nonvanishing of that normal after all previous images remains a separate requirement.

For every $s\ge2$, the map

$$
f_{w^2}:\ker(f_w:P_s(T_{4s})\to P_{s-1}(T_{4s}))
\longrightarrow
\ker(f_w:P_{s-1}(T_{4s})\to P_{s-2}(T_{4s}))
$$

is surjective for generic actual weights $w$. Its exact generic rank is

$$
\boxed{\mu_{4s}(s-1)-\mu_{4s}(s-2)
=\binom{4s}{s-1}-2\binom{4s}{s-2}+\binom{4s}{s-3}.}
\tag{1}
$$

Four distinct weight values, each repeated $s$ times, give an explicit uniform witness. No finite parameter enumeration or numerical rank certificate is used.

## Actual map and target

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
f=\sum_i f_i,\qquad
f_w=\sum_iw_if_i,\qquad f_{w^2}=\sum_iw_i^2f_i,
$$

where $f_i$ deletes the site $i$ from a squarefree monomial. Set

$$
P_j(T_N)=\ker(f:(T_N)_j\to(T_N)_{j-1}),\qquad
K_j(w)=\ker(f_w|_{P_j}),
$$

and put $P_{-1}=0$, $K_0=\mathbb C$. All deletion operators commute. Consequently

$$
\boxed{f_{w^2}K_j(w)\subseteq K_{j-1}(w).}
\tag{2}
$$

The actual target in (2) is smaller than $P_{j-1}$. It must be retained in a rank or surjectivity assertion. The symbol $f_{w^2}$ is one weighted deletion operator; it is not the square $f_w^2$.

Write $\mu_N(j)=\binom Nj-\binom N{j-1}$ in the primitive range. The proof below gives the stronger statement

$$
\boxed{N\ge4j-1,\ j\ge2
\quad\Longrightarrow\quad
f_{w^2}:K_j(w)\twoheadrightarrow K_{j-1}(w)
\text{ for generic }w.}
\tag{3}
$$

On the same generic open,

$$
\dim K_j=\mu_N(j)-\mu_N(j-1),\qquad
\operatorname{rank}f_{w^2}|_{K_j}=\mu_N(j-1)-\mu_N(j-2).
\tag{4}
$$

The case $j=1$, $N\ge3$ follows directly because the three vectors $1,w,w^2$ are linearly independent at any configuration with at least three distinct values.

## Four block string model

Split the sites into four blocks of sizes $n_1,n_2,n_3,n_4$, and assign four pairwise-distinct weights $\lambda_1,\ldots,\lambda_4$, constant within each block. In the main application all $n_i=s$. For (3), choose

$$
n_1,n_2,n_3\ge j,\qquad n_4\ge j-1.
\tag{5}
$$

Such a split exists whenever $N\ge4j-1$.

Decompose each block by its Boolean Lefschetz strings. A block primitive $\alpha_i\in P_{r_i}(T_{n_i})$ has capacity

$$
a_i=n_i-2r_i.
$$

Identify its string with polynomials of degree at most $a_i$ in one variable $x_i$ by

$$
x_i^k\longmapsto
\frac{L_i^k\alpha_i}{a_i^{\underline{k}}}
\qquad(0\le k\le a_i).
\tag{6}
$$

The block lowering is exactly $\partial_{x_i}$ under this linear identification, since $f_i^{\rm block}L_i^k\alpha_i=k(a_i-k+1)L_i^{k-1}\alpha_i$. It is unnecessary to identify Boolean multiplication with polynomial multiplication.

Fix a tensor of four block primitive spaces and put $h=\sum_i r_i$. Its contribution in total degree $j$ has relative degree $t=j-h$. On its bounded polynomial space, the three actual operators become

$$
D_0=\sum_{i=1}^4\partial_{x_i},\qquad
D_1=\sum_{i=1}^4\lambda_i\partial_{x_i},\qquad
D_2=\sum_{i=1}^4\lambda_i^2\partial_{x_i}.
\tag{7}
$$

The first two kernels in the full polynomial ring are $\mathbb C[u,v]$, where the coefficient vectors of the independent linear forms $u,v$ span the kernel of the matrix with rows $(1,1,1,1)$ and $(\lambda_1,\ldots,\lambda_4)$.

Let $d_i=(\partial_{x_i}u,\partial_{x_i}v)\in\mathbb C^2$. These four vectors are nonzero and pairwise nonproportional. Indeed, a linear dependence of two evaluation columns would give a nonzero vector in the span of $1,\lambda$ supported on those two sites; its affine-linear polynomial in $\lambda$ would vanish at the other two distinct values, which is impossible.

On $\mathbb C[u,v]$, $D_2$ is the derivative in the direction

$$
d_*=\sum_i\lambda_i^2d_i.
$$

This vector is nonzero and is not proportional to any $d_i$. Proportionality to $d_i$ would mean that $\lambda^2-c e_i$ belongs to the span of $1,\lambda$. The resulting monic quadratic polynomial would vanish at the other three distinct $\lambda$ values. Nonzero $d_*$ follows by the same argument with four zeros.

## Binary divisibility

For each $i$, let $\ell_i$ be a nonzero binary linear form annihilated by the derivative in direction $d_i$. Let $\ell_*$ correspond to $d_*$. The $\ell_i$ are pairwise nonproportional, and $\ell_*$ differs from all four.

A homogeneous binary form $F(u,v)$ of degree $t\ge0$ satisfies the original separate-degree bound $\deg_{x_i}F\le a_i$ precisely when

$$
\partial_{d_i}^{a_i+1}F=0.
$$

If $a_i<t$, choose coordinates in which $\partial_{d_i}=\partial_u$. This condition says that every monomial has $u$ exponent at most $a_i$, equivalently that $F$ is divisible by $\ell_i^{t-a_i}$. Thus the actual joint-kernel component is

$$
\mathcal B_t(a)=G_t\operatorname{Sym}^{t-\deg G_t}\mathbb C^2,
\qquad
G_t=\prod_{i=1}^4\ell_i^{(t-a_i)_+},
\tag{8}
$$

interpreted as zero when $\deg G_t>t$. Its dimension is

$$
\dim\mathcal B_t(a)=\max\left\{t+1-\sum_i(t-a_i)_+,0\right\}.
\tag{9}
$$

In particular these dimensions are independent of the four distinct weight values. The actual third moment is $D_2=\partial_{d_*}:\mathcal B_t(a)\to\mathcal B_{t-1}(a)$.

**Binary lemma.** If at most one capacity $a_i$ is strictly less than $t$, then this derivative is surjective.

If no capacity is deficient, the source and target are the full binary spaces of degrees $t$ and $t-1$, so the assertion is elementary. If only $a_i$ is deficient, put $m=t-a_i\ge1$. Then the source is $\ell_i^m\operatorname{Sym}^{a_i}$, while the target is $\ell_i^{m-1}\operatorname{Sym}^{a_i}$; both have dimension $a_i+1$. The kernel of $\partial_{d_*}$ on all homogeneous degree-$t$ forms is the line $\mathbb C\ell_*^t$, which does not meet the source because $\ell_*\not\parallel\ell_i$. The map is therefore an isomorphism. For $t=0$ the target is zero; negative degrees contribute nothing.

## Surjectivity on every string type

In the equal-block application, $n_i=s$, $j=s$, so

$$
a_i<t\quad\Longleftrightarrow\quad
s-2r_i<s-h\quad\Longleftrightarrow\quad 2r_i>h.
$$

At most one $r_i$ can exceed half of their sum $h$. The binary lemma therefore proves surjectivity on every four-block primitive tensor. Their direct sum gives

$$
f_{w^2}:K_s(w)\twoheadrightarrow K_{s-1}(w)
$$

for every four-valued weight vector with each multiplicity $s$.

The same argument proves (3) at the split (5). For a long block, deficiency implies $2r_i>h$. For the possibly short fourth block it implies $2r_4>h-1$, hence $2r_4\ge h$. Two deficient long blocks are impossible. A deficient long block and the fourth block are also impossible, since then $r_i+r_4>h$. Thus there is again at most one deficient capacity. This proves surjectivity in the actual four-valued family at the general threshold (3).

## Primary ranks and moving kernels

The preceding fiberwise surjectivity must be combined with the primary-rank condition before transferring it to generic full weights. That condition holds on the same four-valued family.

First merge blocks one and two, and merge blocks three and four. At a two-valued specialization, the two equations $f\eta=f_w\eta=0$ are exactly the separate total-lowering equations on the merged blocks. If their sizes are $a,b\ge2j-1$, then for $0\le k\le j$,

$$
\begin{aligned}
\dim K_k
&=\sum_{r=0}^k\mu_a(r)\mu_b(k-r)\\
&=[z^k](1-z)^2(1+z)^N\\
&=\mu_N(k)-\mu_N(k-1).
\end{aligned}
\tag{10}
$$

The primitive formula remains valid at $r=j$ for a block of size $2j-1$, because its displayed difference is zero there. Equation (10) proves that $f_w:P_k\to P_{k-1}$ is surjective. In (5), the merged sizes are at least $2j$ and $2j-1$, as required.

Primary surjectivity is open in the four coefficient values. The joint-kernel dimension at four distinct values is constant by the binary formula (9), with its primitive multiplicities retained. Hence the maximal primary ranks at the two-valued specialization persist at every four-distinct-value configuration. In particular, both $K_j$ and $K_{j-1}$ have the dimensions stated in (4) at the witness of the preceding section.

Now let all $N$ weights vary independently. On the nonempty open where the two primary maps are surjective, $K_j$ and $K_{j-1}$ are algebraic vector bundles of fixed rank. The polynomial operator $f_{w^2}$ restricts to a bundle map between them by (2). Its surjectivity locus is open, and the actual four-valued witness proves it is nonempty. This proves (3)--(4) over the full weight space, rather than only on the structured family. Intersecting with the pairwise-distinct locus remains nonempty.

Centering causes no change: $K_j(w+c\mathbf1)=K_j(w)$ and

$$
f_{(w+c)^2}=f_{w^2}+2c f_w+c^2f
$$

agrees with $f_{w^2}$ on that kernel. Thus the same generic conclusion holds for centered weights.

## Quotient consequence and application boundary

Under the coefficient pairing, the common three-kernel is dual to the quotient by the actual linear forms

$$
L=\sum_i z_i,\quad W=\sum_iw_i z_i,\quad W_2=\sum_iw_i^2z_i.
$$

In the range of (3), its generic degree-$j$ dimension is therefore

$$
\boxed{
\dim(T_N/(L,W,W_2))_j
=\binom Nj-3\binom N{j-1}
+3\binom N{j-2}-\binom N{j-3}.}
\tag{11}
$$

For fixed $N$, one common nonempty open realizes the result simultaneously in every degree $j\le\lfloor(N+1)/4\rfloor$, by intersecting finitely many opens. The proof retains the parabola relation $W_2=\sum_iw_i^2z_i$ throughout; it does not replace the three linear forms by a generic independent triple.

For $N=4s$, (1) is the exact quantitative factor for the candidate mixed collision term $f_vR_s\otimes f_{w^2}\eta$, with $\eta\in K_s(w)$. It resolves its rank question once that term survives the full old-image and lower-normal quotients. The [mixed collision calculation](mixed-collision.md) and its subsequent residual analysis must supply that separate nonzero quotient coefficient. The present theorem does not by itself add an actual collision rank, prove the critical determinant nonzero, or settle RC.
