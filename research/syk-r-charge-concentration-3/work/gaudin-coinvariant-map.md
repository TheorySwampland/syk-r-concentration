# The actual coinvariant map in Schur and Specht coordinates

Date: 2026-10-28. Status: the actual coefficient, divided-difference, and parabolic spectral formulas below are proved; independent review pending. Nonvanishing of every constant block remains open.

The graded-module framework and fake-degree identity are recorded in [gaudin-covariant-shift.md](gaudin-covariant-shift.md). This note retains the actual Boolean trilinear operator in that framework. It gives explicit Grassmannian Schur inputs, a formula for every degree-preserving coinvariant block, and the exact alternating weights of the relevant parabolic row operator. Matching basis degrees is not used as a rank argument.

## Actual source and target

Let $N=3p-1$, $r=p-1$, $R=\mathbb C[a_1,\ldots,a_N]$, and

$$
\mathscr C=R/(e_1(a),\ldots,e_N(a)),
\qquad V=P_p(T_N),\qquad W=(T_N)_r.
$$

The map under consideration is exactly

$$
A_h:W\longrightarrow V,
\qquad A_h\beta=\pi_p\star(h\beta),
\qquad h=\pi_p\left(\sum_i a_iz_i\right)^p.
\tag{1}
$$

Fix a subset $B\subset[N]$ of size $r$, let $A=B^c$ have size $2p$, and write $H_B=S_B\times S_A$. The source coinvariant multiplicity space identifies with $\mathscr C^{H_B}$. Its Grassmannian Schur basis is represented by the actual covariants

$$
\beta_\lambda(a,z)=\sum_{|J|=r}s_\lambda(a_J)z_J,
\qquad \lambda\subseteq(2p)^{p-1}.
\tag{2}
$$

Every input in (2) is sent by (1), with its specified primitive projection and complement operation. No arbitrary equivariant map is substituted.

## The projected coefficient modulo the invariant ideal

There is a useful formula for the coefficients of the actual $h$ in $\mathscr C$. Write $h=\sum_{|I|=p}h_I(a)z_I$ and let $h_j(X)$ denote the complete symmetric polynomial of degree $j$ in the alphabet $X$. Then

$$
\boxed{
\overline{h_I}
=p!\sum_{j=0}^{p}\frac{j!}{(p+1)_j}
\sum_{\substack{K\subseteq I\\|K|=p-j}}
a_K h_j(a_K).
}
\tag{3}
$$

Here $(p+1)_j$ is the rising factorial, $a_K=\prod_{i\in K}a_i$, and positive-degree complete functions of the empty alphabet are zero.

To prove (3), use the actual primitive projector

$$
\pi_p=\sum_{j=0}^{p}\frac{(-1)^j}{j!(p+1)_j}L^jf^j.
$$

Expanding its coefficient on $I$ gives

$$
h_I=p!\sum_{j=0}^{p}\frac{(-1)^jj!}{(p+1)_j}
\sum_{\substack{K\subseteq I\\|K|=p-j}}a_Ke_j(a_{K^c}).
$$

In $\mathscr C$, the identity $\prod_{i=1}^N(1+a_it)=1$ implies $e_j(a_{K^c})=(-1)^jh_j(a_K)$. This proves (3) with no discarded projection term.

If $Q_p(a_I)$ denotes the sum on the right of (3) without the factor $p!$, an explicit representative of the full Schur input image is therefore

$$
\boxed{
\overline{A_h\beta_\lambda}
=p!\,\pi_p\sum_{|I|=p}
\left(
\sum_{\substack{J\subseteq I^c\\|J|=p-1}}
s_\lambda(a_J)Q_p(a_{I^c\setminus J})
\right)z_I.
}
\tag{4}
$$

The projector in (4) acts only on the Boolean variable $z$ and is constant in the parameters. Formula (4) is one complete coefficient description of the actual induced map, valid for every partition in the full source rectangle.

## Constant blocks from a longest divided difference

Let $D=\binom N2$ and $\Delta(a)=\prod_{i<j}(a_i-a_j)$. Choose a homogeneous higher-Specht covariant basis $\eta_\nu$ for the target coinvariant multiplicity space. If $\eta_\nu$ has degree $p+b$, choose its normalized Poincaré-dual covariant $\zeta_\mu$ of degree $D-p-b$ with values in $V\otimes\mathrm{sgn}$. With the coefficient bilinear pairing on $V$, normalize the dual basis by

$$
\langle\zeta_\mu(a),\eta_\nu(a)\rangle
=\delta_{\mu\nu}\Delta(a)
\quad\text{for target basis vectors of degree }p+b.
\tag{5}
$$

The contraction in (5) is alternating of degree $D$, so its value is exactly a scalar multiple of $\Delta$. The normalization follows from the perfect coinvariant pairing. Modified higher-Specht bases and a triangular dual-pairing construction are supplied by [Faber–Ingalls–May–Talarico, Section 3, especially Definition 3.17, Lemma 3.18 and Theorem 3.19](https://arxiv.org/html/2209.03375v1#S3). Only this basis and pairing construction is used here.

For $|\lambda|=b$, let $K^{(b)}_{\mu\lambda}$ be the matrix entry of the actual degree-preserving coinvariant block. Then

$$
K^{(b)}_{\mu\lambda}\Delta
=\sum_{|J|=p-1}s_\lambda(a_J)
\langle\zeta_\mu(a),C_Jh(a)\rangle,
\qquad C_J=\pi_p\star(z_J\,\cdot).
$$

Use $\partial_{w_0}=\Delta^{-1}\sum_{\sigma\in S_N}\mathrm{sgn}(\sigma)\sigma$, equivalently the longest divided-difference operator. The exact single-parabolic formula is

$$
\boxed{
K^{(b)}_{\mu\lambda}
=\frac1{(p-1)!(2p)!}\,
\partial_{w_0}\left[
s_\lambda(a_B)\,
\langle\zeta_\mu(a),C_Bh(a)\rangle
\right].
}
\tag{6}
$$

The expression inside brackets has degree $D$, so (6) is a constant. To check the factor, let that bracket be $f_B$. Covariance and the sign twist of $\zeta_\mu$ give $\sigma f_B=\mathrm{sgn}(\sigma)f_{\sigma B}$. Hence its alternation equals $|H_B|\sum_Jf_J$, proving (6).

Formula (6) tests the actual induced coinvariant map. Its input is the specific $C_Bh$, not just an unspecified Specht polynomial with the same degree. It applies to every constant block, including blocks of multiplicity greater than one.

## Exact parabolic spectrum of the Boolean row

The operator $C_B$ occurring in (6) has a uniform description. Let

$$
R_B:V\longrightarrow (T_A)_p
$$

set every Boolean variable in $B$ to zero. Its adjoint is primitive projection after inclusion into $T_N$. Multiplication by $z_B$ and complementation give

$$
\boxed{C_B=R_B^*\star_A R_B.}
\tag{7}
$$

In particular $C_B$ kills every nontrivial $S_B$ isotypic component. On the $S_B$-invariant source, write $L_A,F_A$ and $L_B,F_B$ for the two cluster operators, and put $r=p-1$. The restriction map is an isomorphism from $V^{S_B}$ onto

$$
\ker F_A^p\big|_{(T_A)_p}
=\bigoplus_{k=1}^{p}L_A^{p-k}P_k(T_A).
\tag{8}
$$

The exact primitive lift of $u$ in (8) is

$$
\iota_B(u)
=\sum_{j=0}^{p-1}
\frac{(-1)^j}{j!\,r_{\underline j}}L_B^jF_A^ju.
\tag{9}
$$

Applying $F_A+F_B$ proves (9): consecutive coefficients cancel, and the final term vanishes because $F_A^pu=0$. Conversely the coefficients of an $S_B$-invariant primitive vector are recursively determined by its restriction, so the lift is unique.

For $u\in L_A^{p-k}P_k(T_A)$, put $\ell=p-k$. The orthogonal Boolean degrees on $B$ give

$$
\frac{\lVert\iota_B(u)\rVert^2}{\lVert u\rVert^2}
=\sum_{j=0}^{\ell}
\frac{\ell_{\underline j}(\ell+1)_j}{j!\,r_{\underline j}}
=\frac{(r+\ell+1)!(r-\ell)!}{(r+1)!r!}
=\frac{(2p-k)!(k-1)!}{p!(p-1)!}.
\tag{10}
$$

The middle equality is the finite Vandermonde identity. The norm factors in the sum follow directly from $F_A L_A^\ell v=\ell(2p-2k-\ell+1)L_A^{\ell-1}v$ and $\lVert L_B^j1\rVert^2=j!r_{\underline j}$.

At the middle degree $p$ of $T_A$, $\star_A$ acts by $(-1)^k$ on $L_A^{p-k}P_k(T_A)$. Combining (7)--(10) gives the actual eigenvalue

$$
\boxed{
C_B\big|_{\iota_B(L_A^{p-k}P_k(T_A))}
=\gamma_k I,
\qquad
\gamma_k=(-1)^k\frac{p!(p-1)!}{(2p-k)!(k-1)!},
\quad 1\le k\le p.
}
\tag{11}
$$

All these channels occur and every displayed eigenvalue is nonzero. The corresponding $S_A$ type is $(2p-k,k)$. Thus (6) is an alternating, explicitly weighted parabolic transfer over these channels, while every nontrivial $S_B$ type is killed by the row operator.

## The remaining obstruction to a basis argument

The higher-Specht matrix factorization in the cited paper concerns multiplication by the full alternating polynomial $\Delta$, which switches a representation to its sign twist. The actual expression in (6) instead inserts the degree-$p$ reproducing vector through the row tensor (7). No identification between those maps has been established.

In particular, the alternating channel weights (11) remain inside each divided-difference entry. Neither the nonzero individual $\gamma_k$ nor the perfect dual pairing (5) prevents cancellation in a block matrix. The monomial-positive expression (3) likewise passes through the primitive projection and the alternating pairing in (6); it does not make the full block matrix positive.

The problem is now an explicit one: prove that, for every $b$, the square matrix (6) is nonsingular with its actual weights (11), or exhibit a vanishing block. No such all-block theorem or counterexample has been obtained. The graded matching framework remains valid, but the determinant scalar and universal RC are unresolved.

No finite physical instance, numerical rank, or parameter enumeration is used. The result record and repository commit are untouched.
