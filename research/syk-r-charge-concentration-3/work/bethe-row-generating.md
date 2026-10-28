# A determinant presentation of every actual Bethe row

Date: 2026-10-28. Status: the generating and determinant identities below are proved for arbitrary parameters in their stated domains; independent review is pending. They provide one finite polynomial presentation for all rows of the critical projected-power map. They do not yet prove that those rows are a basis of the Bethe coordinate algebra.

The root entry was reread in full. The actual coefficient and the Bethe normalization are those of [gaudin-mechanism.md](gaudin-mechanism.md). No finite parameter enumeration or numerical exterior-matrix rank is used.

## Partial Bethe generating function

Fix pairwise distinct sites $a_1,\ldots,a_N$ and roots $t_1,\ldots,t_p$ avoiding the sites. The roots need not satisfy the Bethe equations in this section. Put

$$
B(t)=\sum_i\frac{z_i}{t-a_i},\qquad
U_i=\sum_{\alpha=1}^p\frac1{t_\alpha-a_i},\qquad
\mathscr B(z)=\prod_{\alpha=1}^p(1+B(t_\alpha))
$$

in $T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2)$. Its degree-$r$ part is the sum $S_r$ of all partial Bethe products using $r$ distinct roots.

For a subset $K$ of sites define a matrix indexed by $K$:

$$
(J_K(U))_{ii}=U_i+\sum_{\substack{j\in K\\j\ne i}}\frac1{a_i-a_j},
\qquad
(J_K(U))_{ij}=-\frac1{a_i-a_j}\quad(i\ne j).
\tag{1}
$$

The empty determinant is one. The determinant is symmetric under simultaneously reordering its rows and columns.

**Theorem.** For every site subset $K$,

$$
\boxed{[z_K]\mathscr B(z)=\det J_K(U).}
\tag{2}
$$

In particular, at $|K|=p$, this determinant is the coefficient of the full Bethe vector $v(t)=\prod_\alpha B(t_\alpha)$. At $|K|>p$ it vanishes identically.

**Proof.** Induct on the number of roots. With no roots, $U=0$; every nonempty $J_K(0)$ has zero row sum, so its determinant is zero, matching the empty product. Now append a root $t$ and write $U_i=U_i^{\rm old}+1/(t-a_i)$. The determinant in (1), viewed as a rational function of $t$, has at most simple poles at the sites in $K$ and tends to $\det J_K(U^{\rm old})$ at infinity.

At $t=a_i$, its residue is the $(i,i)$ complementary minor. For $j\in K\setminus\{i\}$ the diagonal of that minor contains

$$
\frac1{a_i-a_j}+\frac1{a_j-a_i}=0.
$$

The first term comes from the appended root and the second from the deleted site in the diagonal sum. Thus the residue is exactly $\det J_{K\setminus\{i\}}(U^{\rm old})$. Hence

$$
\det J_K(U)=\det J_K(U^{\rm old})+
\sum_{i\in K}\frac{\det J_{K\setminus\{i\}}(U^{\rm old})}{t-a_i}.
\tag{3}
$$

Multiplication of the old generating function by $1+B(t)$ gives this same recursion for the coefficient of $z_K$. The induction proves (2). It also proves the asserted vanishing above degree $p$. No on-shell or nondegeneracy theorem is used. $\square$

Equivalently,

$$
\boxed{\mathscr B(z)=\sum_{K\subseteq[N]}\det J_K(U)z_K.}
\tag{4}
$$

This is an eigenvalue-coordinate expression for the entire partial-product family, not only its first two degrees.

## Wronskian determinant

Let $Q(x)=\prod_\alpha(x-t_\alpha)$, so $U_i=-Q'(a_i)/Q(a_i)$. For an ordered $r$-subset $K$, put $\Delta(a_K)=\det(a_i^{j-1})_{i\in K,1\le j\le r}$. Then

$$
\boxed{
\det J_K(U)=
\frac{\det\left[(j-1)a_i^{j-2}Q(a_i)-a_i^{j-1}Q'(a_i)\right]_{i\in K,1\le j\le r}}
{\Delta(a_K)\prod_{i\in K}Q(a_i)}.}
\tag{5}
$$

In the first column the term with $j-1=0$ is interpreted as zero.

For a proof, let $V_K=(a_i^{j-1})$ and $D_K=V'_KV_K^{-1}$ be the matrix evaluating differentiation on polynomials of degree less than $r$. If $F_K(x)=\prod_{i\in K}(x-a_i)$, Lagrange interpolation gives

$$
(D_K)_{ii}=\sum_{j\in K\setminus\{i\}}\frac1{a_i-a_j},\qquad
(D_K)_{ij}=\frac{F_K'(a_i)}{F_K'(a_j)(a_i-a_j)}.
$$

Writing $W_K=\operatorname{diag}(F_K'(a_i))$, one has

$$
J_K(U)=\operatorname{diag}(U_i)+W_KD_K^TW_K^{-1}.
$$

Transposition and conjugation preserve the determinant, so this determinant is $\det(D_K+\operatorname{diag}U_i)$. Multiplication by $V_K$ and by $\operatorname{diag}(Q(a_i))$ gives (5).

At $r=p$, the numerator is a Plücker minor of the evaluation of the explicit polynomial space

$$
\mathcal V_Q=\{Q(x)F'(x)-Q'(x)F(x):\deg F<p\}
\subset\mathbb C[x]_{\le2p-2}.
\tag{6}
$$

This space has dimension $p$: if its defining Wronskian vanishes, $(F/Q)'=0$, and $\deg F<\deg Q$ forces $F=0$. Thus every Bethe coefficient is an explicitly normalized Plücker coordinate of (6). At $r>p$, the differentiation operator in (5) kills the degree-$p$ polynomial $Q$, giving a second proof of the vanishing in (2).

## Every actual form factor

Now specialize to $N=3p-1$ and the actual primitive coefficient

$$
h(a;z)=\pi_p\left((\sum_i a_i z_i)^p\right)=\sum_{|I|=p}h_I(a)z_I.
$$

For every $(p-1)$-subset $J$ define the polynomial in the $U$ coordinates

$$
\boxed{
\mathcal F_J(U)=
\sum_{\substack{K\subseteq J^c\\|K|=p}}
h_{J^c\setminus K}(a)\det J_K(U).}
\tag{7}
$$

Then, for every regular Bethe vector,

$$
\mathcal F_J(U(t))=[z_{[N]}]\,h(a;z)z_Jv(t).
\tag{8}
$$

All source and target coefficients in (7) are those of the original multiplier. The equality follows by taking the disjoint degree-$p$ supports of $h$ and $v$ in the complement of $J$ and applying (2).

A single generating expression for these rows is

$$
\boxed{
\sum_{|J|=p-1}x_J\mathcal F_J(U)
=[x\text{-degree }p-1]\,[z_{[N]}]\,
h(a;z)\left(\sum_{K\subseteq[N]}\det J_K(U)z_K\right)
\prod_{i=1}^N(1+x_i z_i).}
\tag{9}
$$

Here $x_J=\prod_{j\in J}x_j$; the $x$ variables commute and are external. Equations (5) and (7) also give a Wronskian-plane expression for every row, with no Bethe roots remaining except through $Q$ and its derivative.

## Exact on-shell relation

The coordinates obtained from a regular solution obey

$$
\boxed{U_i^2+\sum_{j\ne i}\frac{U_i-U_j}{a_i-a_j}=0,}
\tag{10}
$$

$$
\sum_iU_i=0,\qquad \sum_i a_iU_i=-2p^2,
\qquad \det J_K(U)=0\quad(|K|=p+1).
\tag{11}
$$

For (10), use

$$
\sum_{j\ne i}\frac{U_i-U_j}{a_i-a_j}
=\sum_\alpha\frac1{t_\alpha-a_i}
\left(2\sum_{\gamma\ne\alpha}\frac1{t_\alpha-t_\gamma}
-\frac1{t_\alpha-a_i}\right).
$$

Pairing the terms with indices $\alpha,\gamma$ changes the double sum to $-2\sum_{\alpha<\gamma}((t_\alpha-a_i)(t_\gamma-a_i))^{-1}$. The remaining diagonal term makes the right side $-U_i^2$. The first two identities in (11) follow by summing the Bethe equations and their site-weighted form; the last identity is already proved off shell by (2).

These are necessary polynomial relations with the actual signs and normalization. The determinant relations in (11) must not be silently dropped when comparing a presentation with the fixed-particle Bethe algebra. The [Gaudin row closure calculation](gaudin-row-closure.md) uses the complete presentation to analyze its generic dimension and reducedness.

## Basis boundary

On the generic regular simple Bethe locus, the reduced coordinate algebra of the finite spectrum has dimension $d=\binom{3p-1}{p-1}$. The actual multiplication map is invertible precisely when the $d$ functions (7) form a vector-space basis of that algebra. Formula (9) supplies every candidate basis function in one generating object; it does not infer independence from their number.

In particular, separation of spectral points, algebra generation by low rows, or a dimension theorem for the ambient coordinate algebra is not sufficient to prove that this specific linear span has dimension $d$. The remaining task is a triangular basis theorem, a closure theorem for the span of (7), or an exact determinant evaluation for its change-of-basis matrix. The Wronskian expression (5)--(6) gives a geometric formulation of that task while retaining the actual coefficient contraction in (7).

No new projected-power full-rank theorem or RC parameter range is claimed. The proved contribution is the full generating function, the residue proof of every determinant coefficient, the explicit Wronskian-plane realization, and all required polynomial relations through degree $p+1$.
