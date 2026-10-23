# Quadratic binary-pencil injection in every source degree

Date: 2026-10-23. Author: Lacia research team.

Status: uniform theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite parameter instance, numerical rank computation, or enumeration was used.

This note proves constant column rank for every quadratic binary multiplier in a generic diagonal pencil, uniformly over the source degree. It extends [the low-sector theorem](binary-pencil-low-sector-injection.md), which covers arbitrary binary degrees in source degrees zero and one. Neither result proves the assertion for arbitrary binary degree in arbitrary source degree.

## Statement

Let

\[
R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad L_0=\sum_i z_i,\qquad L_1=\sum_i\lambda_i z_i,
\]

with pairwise distinct $\lambda_i\in\mathbb C$.

**Theorem.** For every $j\ge0$ and $\ell\ge2j+3$, there is a nonempty Zariski open set of such configurations for which multiplication

\[
\boxed{\quad
f(L_0,L_1):(R_\ell)_j\longrightarrow(R_\ell)_{j+2}
\quad\text{is injective for every nonzero }f\in\mathbb C[X,Y]_2.
\quad}
\tag{1}
\]

At the exact boundary $\ell=2j+3$, every pairwise-distinct configuration already has this injectivity for all quadratic forms except possibly scalar multiples of

\[
(Y-\lambda_aX)(Y-\lambda_bX),\qquad a\ne b.
\tag{2}
\]

An exact two-node deletion formula reduces each possible exception (2) to a degree-four multiplier in source degree $j-2$. The generic theorem follows because each such reduced condition holds on a nonempty open.

For each fixed $\ell$, the good opens for the finitely many source degrees satisfying $2j+3\le\ell$ may also be intersected. Thus one generic configuration works for every quadratic multiplier in every one of those source degrees simultaneously.

The quantifiers in (1) are essential: every quadratic multiplier works for each coefficient configuration in one open. The proof does not merely choose a separate generic configuration for a previously fixed $f$.

## Ordinary Lefschetz range

We use the standard squarefree-algebra Lefschetz fact. If a linear form $A$ has nonzero coefficient on each of $d$ active variables, then, on their squarefree algebra,

\[
A^r:(R_d)_k\longrightarrow(R_d)_{k+r}
\quad\text{is injective whenever }2k+r\le d,
\tag{3}
\]

and is an isomorphism when equality holds. Rescale the active variables to make $A$ their sum, and apply the usual $\mathfrak{sl}_2$ decomposition of the tensor product of $d$ two-dimensional representations. Inactive variables give a direct sum of the same maps in lower source degrees.

Assume first that $\ell=2j+3$. Every nonzero pencil member $aL_0+bL_1$ has either all $\ell$ coefficients nonzero or exactly one zero coefficient. The latter case is a multiple of a nodal form $L_1-\lambda_aL_0$.

Factor the nonzero quadratic $f$ into two linear forms over $\mathbb C$. If either factor has all coefficients nonzero, put it last in the product. It gives an isomorphism

\[
(R_\ell)_{j+1}\longrightarrow(R_\ell)_{j+2}
\]

by (3). The other factor is injective from degree $j$ to degree $j+1$, even if it has one inactive variable: there are still $2j+2$ active variables. Hence the product is injective.

If the two factors are proportional, (3) proves injection of their square, including a repeated nodal factor with $2j+2$ active variables. Therefore the only remaining possibilities are (2).

## Exact two-node deletion

Fix distinct indices $a,b$. Write

\[
A=L_1-\lambda_aL_0=A'+cz_b,\qquad
B=L_1-\lambda_bL_0=B'-cz_a,
\qquad c=\lambda_b-\lambda_a\ne0,
\tag{4}
\]

where $A',B'$ belong to the squarefree algebra $R'$ on the other $2j+1$ variables. Both have all coefficients nonzero. A degree-$j$ element has the unique expansion

\[
h=h_0+z_a h_a+z_bh_b+z_az_bk,
\tag{5}
\]

with degrees $j,j-1,j-1,j-2$ in $R'$ respectively. Negative-degree spaces are understood to be zero.

Since

\[
AB=A'B'-cz_aA'+cz_bB'-c^2z_az_b,
\]

the equation $ABh=0$ is equivalent to

\[
\begin{aligned}
A'B'h_0&=0,\\
A'B'h_a-cA'h_0&=0,\\
A'B'h_b+cB'h_0&=0,\\
A'B'k-cA'h_b+cB'h_a-c^2h_0&=0.
\end{aligned}
\tag{6}
\]

On $R'$, multiplication by either $A'$ or $B'$ is an isomorphism from degree $j$ to degree $j+1$, because $R'$ has $2j+1$ variables. Thus the middle two equations imply

\[
B'h_a=ch_0,\qquad A'h_b=-ch_0.
\]

Substituting these into the last equation gives

\[
h_0=-\frac{A'B'}{c^2}k.
\]

Injection of $A'$ and $B'$ from degree $j-1$ to degree $j$ then gives

\[
h_a=-\frac{A'}c k,\qquad h_b=\frac{B'}c k.
\tag{7}
\]

The first equation of (6) is now precisely $(A'B')^2k=0$. Conversely, (7) constructs a solution of all four equations from every such $k$. The coefficient of $z_az_b$ is $k$, so the construction is injective. Therefore

\[
\boxed{\quad
\ker\!\left(AB:(R_\ell)_j\to(R_\ell)_{j+2}\right)
\cong
\ker\!\left((A'B')^2:(R')_{j-2}\to(R')_{j+2}\right).
\quad}
\tag{8}
\]

This is an exact kernel isomorphism. It does not cancel a multiplier outside its valid Lefschetz range.

The new parameters again form a diagonal pencil with distinct projective ratios: after rescaling by the nonzero coefficients of $A'$, the ratio of the $B'$ coefficient to the $A'$ coefficient is

\[
\frac{\lambda_i-\lambda_b}{\lambda_i-\lambda_a},
\]

a fractional linear transformation of the original remaining nodes. The reduced degree-four problem still satisfies the same boundary relation

\[
\ell-2=2(j-2)+4+1.
\tag{9}
\]

The reduced factors have no zero coordinate. Their product square is not automatically covered by single-factor Lefschetz.

## Generic configuration

For a fixed pair $a,b$, injectivity of the reduced map in (8) is a Zariski open condition on the distinct configuration. It is nonempty uniformly in $j$.

Indeed, set $\lambda_a=0$, $\lambda_b=1$, and write the remaining nodes as

\[
\lambda_i=T+\mu_i,
\]

where the $\mu_i$ are any fixed pairwise distinct constants and $T$ is an indeterminate. With

\[
L=\sum_{i\ne a,b}z_i,\qquad
M=\sum_{i\ne a,b}\mu_i z_i,
\]

one has

\[
A'=TL+M,\qquad B'=(T-1)L+M.
\]

The normalized multiplier has the symbolic limit

\[
T^{-4}(A'B')^2\longrightarrow L^4
\qquad(T\to\infty).
\tag{10}
\]

The limiting map from degree $j-2$ to degree $j+2$ is injective by (3), since the active algebra has $2j+1$ variables and

\[
2(j-2)+4=2j<2j+1.
\]

For $j<2$ the source is zero. Therefore a full-column minor of the family has nonzero leading coefficient, so the reduced map is injective over $\mathbb C(T)$ and for a nonempty open set of specialized $T$. The nodes remain distinct away from finitely many excluded values of $T$.

The configuration space of pairwise-distinct ordered nodes is irreducible. There are finitely many pairs $a,b$, and each pair's good locus is open and nonempty. Their intersection is therefore open and nonempty. On it, (8) excludes every possible exception (2), while the preceding Lefschetz argument already handles every other quadratic $f$. This proves (1) at the exact boundary.

For $\ell>2j+3$, require each $(2j+3)$-subset of nodes to lie in its boundary good open. Their finitely many pullbacks have a nonempty open intersection. If a nonzero degree-$j$ element were killed by some quadratic multiplier, retain a $(2j+3)$-subset containing one of its nonzero monomials. Projection to that squarefree subalgebra preserves the monomial and the relation, contradicting boundary injectivity. This proves (1) throughout $\ell\ge2j+3$.

## Arbitrary distinct configuration in the low range

Equation (8) also gives an additional consequence without genericity. For $j=2$, its right side has source degree zero and binary degree four; for $j=3$, it has source degree one and binary degree four. Both are covered by [the first two-sector theorem](binary-pencil-low-sector-injection.md). For $j<2$ the right side is zero. Hence every pairwise-distinct complex configuration has quadratic injection at the boundary for $0\le j\le3$.

This is a consequence of uniform symbolic identities and the earlier infinite-family theorem, not an exterior-instance rank calculation. The argument makes no assertion about arbitrary distinct configurations when $j\ge4$.

## One factor outside a repeated root

There is also an all-degree family covered directly by ordinary Lefschetz. Let $s\ge1$, $\ell=2j+s+1$, and let $A,B$ be nonzero members of the diagonal pencil. If $A$ has all coefficients nonzero, then

\[
\boxed{\qquad
A^{s-1}B:(R_\ell)_j\longrightarrow(R_\ell)_{j+s}
\quad\text{is injective}.
\qquad}
\tag{10a}
\]

Indeed, $B$ has at least $\ell-1=2j+s\ge2j+1$ active variables, so it is injective from degree $j$ to degree $j+1$. Multiplication by $A^{s-1}$ is an isomorphism from degree $j+1$ to degree $j+s$, since their degrees sum to $\ell$. This includes $s=1$, when that second map is the identity.

Pure powers $A^s$ are injective at the same boundary even when $A$ is nodal: the active algebra has $\ell-1=2j+s$ variables, so its degree-$j$ map is a Lefschetz isomorphism, and the inactive-variable summand has a lower source degree. Thus (10a) and pure powers require only pairwise distinct nodes, with no genericity qualification.

## Source support restriction

There is also a uniform restriction on a possible counterexample in arbitrary binary degree. Let $\ell=2j+s+1$, let $f\ne0$ have degree $s$, and write a nonzero source as $h=\sum_{|I|=j}h_Iz_I$. Suppose some support set $I$ admits a set $B$ of size $s+1$, disjoint from $I$, such that no other support set of $h$ is contained in $I\cup B$. Then

\[
f(L_0,L_1)h\ne0.
\]

Indeed, for every $s$-subset $U\subset B$, the coefficient of $z_{I\cup U}$ in the product is $h_I$ times the coefficient of $z_U$ in $f(L_0,L_1)$. The binary interpolation lemma on the $s+1$ distinct nodes indexed by $B$ says that these multiplier coefficients cannot all vanish.

This condition holds in either of the following two situations:

* The source involves at most $2j$ variables. Choose $I$ in its support and choose $B$ outside all variables involved in $h$; at least $s+1$ variables remain.
* The source has at most $j+1$ nonzero monomials. Choose $I$ in its support. For each other support set $J$, choose one index in $J\setminus I$. These choices give at most $j$ indices outside $I$ meeting every other support set. There are at least $s+1$ indices outside both $I$ and this chosen set, from which to choose $B$.

Consequently, every counterexample to the all-degree assertion would have to involve at least $2j+1$ variables and at least $j+2$ nonzero source monomials. This conclusion holds for every pairwise-distinct parameter configuration; it uses no genericity.

## General one-node sequence

There is an exact deletion sequence for every binary degree, which identifies the remaining condition in a possible induction.

Write $R_\ell=R'[z]/(z^2)$, let the deleted node be $\lambda$, and set

\[
F=f(L'_0,L'_1),\qquad
G=(\partial_Xf+\lambda\partial_Yf)(L'_0,L'_1).
\]

Then

\[
f(L'_0+z,L'_1+\lambda z)=F+zG.
\]

Put $K_r=\ker(F:(R')_r\to(R')_{r+s})$. Expansion of $(F+zG)(h_0+zh_1)=0$ gives the exact sequence

\[
\boxed{\quad
0\longrightarrow K_{j-1}
\xrightarrow{\ z\ }
\ker\bigl(f:(R_\ell)_j\to(R_\ell)_{j+s}\bigr)
\longrightarrow
\ker\!\left(
K_j\xrightarrow{\ G\ }
(R')_{j+s-1}/F(R')_{j-1}
\right)
\longrightarrow0.
\quad}
\tag{11}
\]

The last map is well defined by taking the indicated quotient. Surjectivity onto its kernel follows because $Gh_0\in F(R')_{j-1}$ is exactly the condition for choosing $h_1$ with $Fh_1=-Gh_0$.

At $\ell=2j+s+1$, the map defining $K_j$ is square: $R'$ has $2j+s$ variables. An induction proving injection in lower source degree removes $K_{j-1}$, but it still has to show injection of the displayed derivative map on the square-map kernel. Ordinary Lefschetz alone does not provide that assertion for an arbitrary binary $f$. The exact two-node calculation above is one case where this remaining condition can be eliminated explicitly.

## Higher divided-difference condition

The [earlier divided-difference matrix](binary-pencil-low-sector-injection.md) gives a second exact form of the higher-degree obstruction. For $j\ge1$ and a hypothetical kernel vector $h$, put

\[
v_U=\sum_{\substack{S\cap U=\varnothing\\|S|=j}}
h_Sw[\lambda_{S\cup U}],\qquad |U|=j.
\]

For $|K|=j-1$ and distinct $a,b\notin K$, let $T=K\cup\{a,b\}$. The divided-difference recursion and the kernel equation on row $T$ give

\[
v_{K\cup\{a\}}-v_{K\cup\{b\}}
=\sum_{\substack{R\cap T=\varnothing\\|R|=j-1}}
\bigl(h_{R\cup\{b\}}-h_{R\cup\{a\}}\bigr)
w[\lambda_{R\cup T}].
\]

To verify the identity, separate the terms in the two $v$ sums that avoid $T$ from those containing the opposite index. The first group is $(\lambda_a-\lambda_b)$ times the original kernel equation on $T$ and therefore vanishes. The second group is exactly the displayed right side. When $j=1$, this is the complete-graph rigidity equation used in the earlier proof. For higher $j$, the right side retains a sum over all disjoint $(j-1)$-subsets; a reduction of this coupled equation to a rigidity theorem has not been established.

## Exterior translation

Let $V$ have dimension $2N$, with $N\ge3$, and choose a diagonal symplectic pencil

\[
\omega_0=\sum_{i=1}^N e_if_i,\qquad
\omega_1=\sum_{i=1}^N\lambda_i e_if_i.
\]

For one generic configuration of distinct $\lambda_i$, every nonzero quadratic binary form gives injection

\[
\boxed{\qquad
f(\omega_0,\omega_1):\Lambda^kV\longrightarrow\Lambda^{k+4}V
\quad\text{for every }0\le k\le N-3.
\qquad}
\tag{12}
\]

To prove this, split the exterior algebra according to the set of singly occupied pairs, retaining which of $e_i,f_i$ occurs in each such pair. If there are $d$ singly occupied pairs, the remaining paired variables form $R_{N-d}$, and the source degree is $j=(k-d)/2$. Multiplication by the even forms preserves the summand. Its injection condition is

\[
N-d\ge2j+3
\quad\Longleftrightarrow\quad k\le N-3.
\]

Choose the coefficient configuration in the finite intersection of good opens for all subsets of pair indices and all applicable source degrees. The squarefree theorem then proves (12) on every summand.

The three quartics $\omega_0^2,\omega_0\omega_1,\omega_1^2$ are independent by binary interpolation on any three pair indices. Thus (12) gives a three-dimensional linear space of quartic multipliers all of whose nonzero elements are injective in the indicated exterior range. Its dimension is three; it does not furnish the four-dimensional multiplier space required by the cubic-support construction.

## Scope

The theorem establishes the all-quadratic constant-rank property for generic diagonal pencils in every source degree. It does not prove the all-binary-degree assertion, or upgrade genericity to every pairwise-distinct complex configuration in source degree at least four.

It concerns ambient squarefree multiplication. The principal-cycle source and the aligned $\beta$-boundary in the four-variable cohomology construction remain separate requirements.
