# The exact covariant shift of the critical multiplier

Date: 2026-10-28. Status: the graded-module identity, explicit subset gauge, and constant-block reduction below are proved, with the stated standard coinvariant input; independent review pending. The actual constant blocks have not all been shown invertible. The critical determinant and RC remain unresolved.

At $N=3p-1$, the full source and target have more than equal dimension: their covariant basis degrees differ by exactly $p$, the degree of the actual transpose multiplier. This gives a specific non-diagonal organization of the entire matrix. After changing to homogeneous covariant bases, every unresolved determinant factor is a constant block of the actual coinvariant multiplication map. The changes of basis have prescribed collision zeros, so this is not the regular smaller-determinant factorization excluded in the preceding note.

## Covariant module

Let $p\ge2$, $N=3p-1$, $R=\mathbb C[a_1,\ldots,a_N]$, and $\mathscr S=R^{S_N}=\mathbb C[e_1,\ldots,e_N]$. Put

$$
\mathcal C=R/\mathscr S_+R,\qquad
W=(T_N)_{p-1},\qquad V=P_p(T_N),\qquad
d=\binom N{p-1}.
$$

For an $S_N$-module $E$, write

$$
\operatorname{Cov}(E)=(R\otimes E)^{S_N}.
$$

Its elements are polynomial vectors satisfying $F(\sigma a)=\rho_E(\sigma)F(a)$. The graded Chevalley decomposition gives
$\operatorname{Cov}(E)=\mathscr S\otimes(\mathcal C\otimes E)^{S_N}$ after choosing an equivariant graded lift. This supplies a free homogeneous basis over $\mathscr S$. The precise input, including higher-Specht bases compatible with the irreducible decomposition, is recorded in [Faber–Ingalls–May–Talarico, Section 2.3 and Theorems 3.6–3.10](https://arxiv.org/pdf/2209.03375). Their discriminant matrix-factorization maps are not being identified with our multiplier.

For the permutation module $(T_N)_k$, fixing a $k$-subset identifies its covariant module with

$$
R^{S_k\times S_{N-k}}.
$$

This is a polynomial ring in the elementary functions of the two alphabets. Consequently its Hilbert series is

$$
\operatorname{Hilb}\operatorname{Cov}((T_N)_k;q)
=\frac{\begin{bmatrix}N\\k\end{bmatrix}_q}
{\prod_{i=1}^{N}(1-q^i)}.
\tag{1}
$$

The numerator follows directly by multiplying its polynomial-ring Hilbert series by the denominator of $\mathscr S$.

The ordinary Boolean primitive decomposition gives the degree-zero equivariant splitting
$(T_N)_p=V\oplus L(T_N)_{p-1}$. Taking covariants is exact. At the critical value of $N$,

$$
\frac{\begin{bmatrix}N\\p\end{bmatrix}_q}
{\begin{bmatrix}N\\p-1\end{bmatrix}_q}
=\frac{1-q^{2p}}{1-q^p}=1+q^p.
$$

Subtracting the two Hilbert series therefore proves the exact shift

$$
\boxed{
\operatorname{Hilb}\operatorname{Cov}(V;q)
=q^p\operatorname{Hilb}\operatorname{Cov}(W;q).}
\tag{2}
$$

Thus, if the homogeneous basis degrees of $\operatorname{Cov}(W)$ are $d_1,\ldots,d_d$, those of $\operatorname{Cov}(V)$ are $p+d_1,\ldots,p+d_d$, with multiplicity. Their degree enumerator is the full Gaussian polynomial
$\begin{bmatrix}N\\p-1\end{bmatrix}_q$. This is an equality in every degree, not just at $q=1$.

## An explicit subset gauge

Put $r=p-1$. For every partition $\lambda\subseteq((N-r)^r)=(2p)^{p-1}$, define the actual polynomial covariant

$$
b_\lambda(a)=\sum_{|J|=r}s_\lambda(a_J)z_J.
\tag{3}
$$

Let $F_W(a)$ be the square matrix with these vectors as columns. This is a concrete non-diagonal matrix, not the partial diagonal gauge alone.

Let $\mathsf V(a)=(a_i^j)_{1\le i\le N,\ 0\le j<N}$ be the ordinary Vandermonde matrix. The alternant definition of $s_\lambda$ identifies its column index with an $r$-subset of $\{0,\ldots,N-1\}$. Up to the fixed ordering sign,

$$
F_W=\operatorname{diag}(\Delta(a_J)^{-1})_{|J|=r}
\,\bigwedge\nolimits^r\mathsf V.
$$

The expression is polynomial because the minor in each row is divisible by its row Vandermonde. Compound determinant identities now give

$$
\boxed{
\det F_W
=\Delta(a)^{\binom{N-2}{r-1}}.}
\tag{4}
$$

Indeed $\det(\bigwedge^r\mathsf V)=(\det\mathsf V)^{\binom{N-1}{r-1}}$ and each pair occurs in $\binom{N-2}{r-2}$ row Vandermondes.

In particular the columns in (3) are independent over $\mathscr S$. Their degree enumerator is the Gaussian numerator in (1), so their free span has exactly the Hilbert series of $\operatorname{Cov}(W)$. They are therefore a homogeneous $\mathscr S$-basis. This proves the basis assertion without an unproved independence inference.

## The Specht gauge and its exact collision order

Choose any homogeneous free covariant basis of $V$ with the degrees specified by (2), for instance one obtained from the cited higher-Specht basis, and let $F_V(a)$ be its evaluation matrix.

This matrix is invertible at every distinct-site configuration. To see this directly, at a point $a$ with free $S_N$-orbit, polynomial interpolation on that finite orbit constructs an equivariant polynomial vector with any prescribed value in $V$. Expressing that vector in the covariant basis shows that the columns of $F_V(a)$ span $V$.

Let $m_E^-$ be the dimension of the negative eigenspace of one transposition on $E$. In a transposition eigenbasis, the $m_V^-$ negative rows of $F_V$ are odd in the corresponding coordinate difference. Hence every pair difference divides $\det F_V$ at least $m_V^-$ times.

The needed exponent is explicit. The permutation module $(T_N)_k$ has negative eigenspace dimension $\binom{N-2}{k-1}$. The primitive splitting gives

$$
m_W^-=\binom{N-2}{p-2},\qquad
m_V^-=\binom{N-2}{p-1}-\binom{N-2}{p-2},
$$

and therefore

$$
m_V^--m_W^-=\kappa_p.
\tag{5}
$$

The basis degree sum in (2) is
$\sum_i(p+d_i)=p^2d=\binom N2m_V^-$.
The pair divisibility has exhausted the degree. Thus

$$
\boxed{\det F_V=c_V\Delta(a)^{m_V^-},\qquad c_V\ne0.}
\tag{6}
$$

Equations (4)--(6) are the promised concrete collision gauges. They account for exactly the known determinant exponent, with no assumption about $c_p$.

## The actual constant block map

Retain the actual transpose multiplier

$$
A_h(a):W\longrightarrow V,\qquad
A_h(a)\beta=\pi_p\star(h(a)\beta),\qquad
h(a)=\pi_p\left(\sum_i a_i z_i\right)^p.
\tag{7}
$$

It is homogeneous of parameter degree $p$ and is equivariant. Therefore it induces an $\mathscr S$-linear map of the covariant modules. Define its matrix by the exact equation

$$
\boxed{A_hF_W=F_VK.}
\tag{8}
$$

Every entry of $K$ lies in $\mathscr S$, since (8) expresses polynomial covariants in a free covariant basis. If source column $j$ has degree $d_j$ and target basis vector $i$ has degree $p+d_i$, then

$$
\deg K_{ij}=d_j-d_i.
\tag{9}
$$

Order the basis degrees increasingly. The matrix is upper block triangular by degree; entries below that order are zero. Each diagonal degree block $K_t$ is a constant matrix of size

$$
m_t=[q^t]\begin{bmatrix}N\\p-1\end{bmatrix}_q.
$$

Thus

$$
\boxed{
\det K=\prod_{t=0}^{2p(p-1)}\det K_t\in\mathbb C,\qquad
\det A_h=c_V\Delta(a)^{\kappa_p}\prod_t\det K_t,}
\tag{10}
$$

up to the fixed normalization of (4). In particular the unknown $c_p$ is a specified nonzero basis constant times the product of these actual constant blocks.

Quotienting by the positive-degree symmetric invariants removes every strict upper-degree entry. The induced map is exactly

$$
\boxed{
\overline A_h:
(\mathcal C\otimes W)^{S_N}
\longrightarrow
(\mathcal C\otimes V)^{S_N},
\qquad
[\beta]\longmapsto[\pi_p\star(h\beta)],}
\tag{11}
$$

of degree $p$. Its degree-$t$ block is $K_t$. Consequently

$$
\boxed{
c_p\ne0
\quad\Longleftrightarrow\quad
\overline A_h\text{ is an isomorphism in every shifted degree}.}
\tag{12}
$$

Equation (11) is the actual Boolean product followed by the actual primitive projection. The unknown map is not replaced by an arbitrary isomorphism between equal Hilbert series.

## Why the degree coincidence is not an invertibility theorem

The same covariant-module degrees apply to other degree-$p$ equivariant matrices. They do not force those matrices to be invertible.

For example replace the coefficient $h$ in (7) by the unprojected $W_a^p=(\sum_i a_i z_i)^p$, while retaining the source primitive space in the transposed multiplication map. For nonzero weights, put

$$
F_{a^{-1}}=\sum_i a_i^{-1}f_i.
$$

It is the Lefschetz lowering paired with multiplication by $W_a$. Every degree-$p$ vector killed by $F_{a^{-1}}$ is killed by $W_a^p$ at $N=3p-1$. Since $F_{a^{-1}}$ commutes with $f$, its restriction to $P_p$ takes values in $P_{p-1}$. Therefore

$$
\dim\bigl(P_p\cap\ker F_{a^{-1}}\bigr)
\ge\dim P_p-\dim P_{p-1}
=\binom N{p-2}>0.
$$

The unprojected matrix is consequently singular for every such weight vector, despite having the same equivariance, coefficient degree, and matching covariant-module degrees. Its transpose still induces a map with the block pattern (9), but at least one of its constant blocks is singular.

This is not a counterexample to the projected-power map. It identifies the extra obligation: the literal projection inside (7) must be used to prove the actual blocks in (11) nondegenerate.

## Continuation

The complete full-space problem is now the coinvariant map (11), with an explicit Schur basis on its permutation side and a homogeneous higher-Specht basis on its primitive side. A geometric Lefschetz model, a divided-difference formula, or a non-diagonal positive pairing would be useful only after identifying that specific map. No such identification proving all blocks invertible is claimed here.

No finite exterior instance, numerical rank, or parameter enumeration is used. The sole external input supplies the standard free covariant/coinvariant basis framework, not a rank theorem for the actual multiplier.
