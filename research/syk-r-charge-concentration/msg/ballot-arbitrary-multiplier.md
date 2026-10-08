# Ballot multiplier: parity and interpolation reduction

Research handoff, 2026-10-08. This bounded analytic pass does not prove characteristic-zero nonvanishing for every $d$, and gives no characteristic-zero counterexample. No numerical scan or replay of the source's finite witnesses was performed.

## Target

Let $d\ge2$. Put $n=3d-1$, $k=d-1$, and let $B$ be the squarefree face algebra whose standard subsets satisfy

\[
2|S\cap[j]|-j<d\qquad(1\le j\le n).
\]

The question is whether some degree-$d$ element $G$, without a factorization requirement, gives an isomorphism

\[
\mu_G:B_{d-1}\longrightarrow B_{2d-1}.
\]

Both dimensions are $b=\binom{3d-1}{d-1}$. With independent coefficients $g_U$, its matrix has entry $g_{T\setminus S}$ when $S\subset T$, and zero otherwise; $S$ runs over all $k$-subsets and $T$ over the ballot top faces. Every top face contains $n$.

The initial-algebra reduction and its limited implication for the parent problem remain those of [the supplied source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/gaudin-mixed-pencil.md). This handoff does not enlarge the accepted RC range.

## Parity obstruction

Let $z=x_n$ and let $R$ be the deletion algebra on $N=n-1=3k+1$ variables. Its top degree is $2k$, and

\[
B=R\otimes\mathbb C[z]/(z^2),\qquad G=K_{k+1}+zH_k.
\]

Under $B_k=R_k\oplus zR_{k-1}$ and $B_{2k+1}=zR_{2k}$, the matrix is exactly

\[
[\mu_H,\mu_K]:R_k\oplus R_{k-1}\longrightarrow R_{2k}.
\tag{1}
\]

For arbitrary $G$, the coefficients of $H$ and $K$ are independent. The polar relation required for a product of linear forms is absent.

Over characteristic two, every positive-degree element of a squarefree algebra squares to zero. Consequently the nonzero universal vector $(H,0)$ is in the kernel of (1): $H^2=0$. Equivalently, in $B$, $GH=KH+zH^2=0$, since $KH$ exceeds the deletion socle degree. Thus the generic determinant is identically zero modulo two. Every integer coefficient of its determinant polynomial is even.

This excludes a determinant monomial realized by exactly one perfect matching, for every $d\ge2$. It does not imply characteristic-zero singularity.

## Cycle reversal

There is a direct signed explanation. Given any nonzero determinant matching, each column $S\in\binom{[N]}k$ of the first block in (1) is assigned to a row $U(S)\in R_{2k}$. Define

\[
\phi(S)=U(S)\setminus S.
\]

This is a self-map of the finite set of $k$-subsets. A cycle cannot have length one, since $S\cap\phi(S)=\varnothing$; it cannot have length two, since that would assign the same row to two columns. Every functional graph therefore has a cycle of length at least three.

For a cycle $S_1,\ldots,S_\ell$, its rows are $S_i\cup S_{i+1}$, with cyclic indices. Replace the assignment by assigning $S_i$ to $S_{i-1}\cup S_i$. Every replacement is valid. The coefficient product remains $\prod_i h_{S_i}$, while the determinant sign is multiplied by $(-1)^{\ell-1}$.

The vertex sets and unoriented edges of all functional cycles are unchanged. Hence reversing any subset of the $c$ cycles gives a free orbit of $2^c$ distinct matching terms with the same coefficient monomial. Such an orbit cancels if it contains an even cycle. If every cycle is odd, its contribution is $\pm2^c$ times that monomial.

An adequate replacement for a unique-matching proof would be a coefficient monomial having one cycle-reversal orbit, all of whose cycles are odd. No uniform construction of such a monomial was obtained. A weighting attached only to the coefficients $g_U$ cannot isolate a unique matching.

## Squared Vandermonde specialization

Choose distinct nodes $t_1,\ldots,t_n\in\mathbb C$, define

\[
\Delta(E)=\prod_{i<j\atop i,j\in E}(t_j-t_i),\qquad
p_i=\left(\prod_{j\ne i}(t_i-t_j)\right)^{-1},
\]

and specialize $g_U=\Delta(U)^2$. Coefficients of forbidden degree-$d$ monomials have no effect.

Index a top row by its complement $C=[n]\setminus T$, a $d$-subset. Then the resulting matrix satisfies

\[
M_{T,S}=\Delta(T)^2\left(\Delta(S)^2\prod_{s\in S}p_s^2\right)\mathcal K_{C,S},
\qquad
\mathcal K_{C,S}=\prod_{c\in C,\,s\in S}(t_s-t_c)^2.
\tag{2}
\]

If $C\cap S\ne\varnothing$, both sides vanish. Otherwise, set $U=T\setminus S$. Factoring the Vandermonde of $T=S\sqcup U$ and the products defining $p_s$ cancels all cross factors and reduces the right side to $\Delta(U)^2$. All row and column factors in (2) are nonzero.

Thus this specialization succeeds exactly when the squared-resultant evaluation matrix $\mathcal K$ is nonsingular.

## Interpolation identification

For a $d$-subset $C$, put $P_C(y)=\prod_{c\in C}(y-t_c)$. Consider the symmetric polynomial

\[
\mathcal R_C(y_1,\ldots,y_k)=\prod_{a=1}^k P_C(y_a)^2.
\]

Let $V$ be the space of symmetric polynomials in $k$ variables with degree at most $2d$ in each variable. Its dimension is $\binom{2d+k}{k}=b$. Multiplication by $\Delta(y_1,\ldots,y_k)$ identifies $V$ with the alternating polynomials whose individual degrees are at most $2d+k-1=n-1$. The inverse identification follows because every alternating polynomial is divisible by the Vandermonde, and division lowers each individual degree by $k-1$.

Univariate evaluation on the $n$ distinct nodes is invertible on polynomials of degree at most $n-1$. Taking its $k$-th exterior power proves that evaluation of $V$ on the $k$-subsets of these nodes is invertible. Therefore

\[
\det\mathcal K\ne0
\quad\Longleftrightarrow\quad
\{\mathcal R_C:C\text{ is a dual-ballot row}\}\text{ is a basis of }V.
\tag{3}
\]

There is a useful equivalent formulation in only $d=k+1$ coefficient variables. Write a binary degree-$k$ form in an affine chart as $f(y)=a_0y^k+a_1y^{k-1}+\cdots+a_k$, and let $L_i(a)=f(t_i)$. Homogenized elementary symmetric coordinates identify $V$ with the homogeneous degree-$2d$ polynomials in $a_0,\ldots,a_k$. Under this identification, the row in (3) is

\[
\prod_{c\in C}L_c(a)^2.
\tag{4}
\]

The remaining concrete sufficient statement is that the prescribed dual-ballot products (4) form a basis of degree $2d$ in $d$ variables.

## Primary theorem and exact gap

Raicu–Sam–Weyman–Yang, *Powers of binary forms and derived Hermite reciprocity*, [arXiv:2602.15175v2, Theorem 1.4](https://arxiv.org/html/2602.15175v2), prove that the pullback for $a$-th powers of binary degree-$b_0$ forms,

\[
\alpha_j:\operatorname{Sym}^j(\operatorname{Sym}^{ab_0}U)
\longrightarrow
\operatorname{Sym}^{aj}(\operatorname{Sym}^{b_0}U),
\]

is injective for $j\le b_0$, and surjective for $j\ge b_0$. In particular, the square locus has no equations in degrees at most $b_0$. The theorem concerns the full linear series; it does not specify our ballot selection. The statement was checked in both versions. This same external input already appears in the [archived double-cluster proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-double-cluster-injectivity.md); its application to the present selected-node question must still be justified separately.

The following full-family spanning consequence is a direct deduction. Every row $C$ omits $n$, so retain $m=3d-2$ nodes. In the space of binary degree-$2d-2$ forms $F$, the degree-$d$ polynomial functions

\[
X_C(F)=\prod_{c\in C}F(t_c),\qquad C\in\binom{[m]}d,
\]

form a basis. Indeed, evaluate them at $F_C(y)=\prod_{j\notin C}(y-t_j)$: the resulting square matrix is diagonal with nonzero diagonal. Its size is the dimension $\binom{3d-2}{d}$.

Apply the theorem with $a=2$, $b_0=d-1$, and $j=d$. Pullback sends $X_C(F)$ to $\prod_{c\in C}f(t_c)^2$, so all $d$-subset products (4) span the required degree-$2d$ space, for every set of distinct retained nodes. The kernel dimension is

\[
\binom{3d-2}{d}-\binom{3d-1}{d-1}
=\binom{3d-2}{d-2}.
\]

Our dual-ballot rows satisfy $c_i\le d+2i-2$. Reversing the $m$ retained labels changes this to $c_i\ge2i-1$, exactly the degree-$d$ standard subset family for the barrier-two squarefree quotient by an initial ideal of $L^2$. The dimension agreement is suggestive, but the actual pullback kernel has not been shown to have that initial ideal.

In fact, a literal identification by relations supported on supersets of fixed subsets is impossible. For $d\ge3$, suppose a nonzero kernel relation in the $X_C$ basis has every $C$ containing a fixed label $j_0$. It factors as $F(t_{j_0})Q(F)$. The square locus is irreducible and $F(t_{j_0})$ does not vanish identically there, so $Q$ vanishes on that locus. But $Q$ has degree $d-1=b_0$, contrary to injectivity in the theorem. A degeneration could still produce such sparse relations; an exact identification cannot.

No ballot basis theorem, suitable degeneration, or characteristic-zero determinant certificate has been established here. Full-family spanning is strictly weaker than independence of the prescribed ballot family.

## Review boundary

The parity argument, cycle reversal, scaling identity, and interpolation identifications were derived within this pass. The two supplied ballot source notes were read fully. The cited primary theorem was inspected directly. Independent contributor checks and the final file hash are reported separately to the research lead; they do not constitute a proof of the unresolved ballot basis statement.
