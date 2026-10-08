# Rational matching resonance

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism`. Status: complete analytic contributor source, with complete contributor readback by `/root/principal_resolution_mechanism/deformation_check`; separate whole-source acceptance review remains pending. The author and `/root` independently found the two-parameter necessity statement; the converse below was then derived by the author from the accepted contravariant ideal calculation. No parameter scan, multiplication-matrix computation, archived certificate replay, or change to an aggregate or input is used. The Markdown style skill is applied.

The rational theorem underlying [generalized Laughlin injection](generalized-laughlin-rational-pole-induction.md) extends to independent matching and raising parameters. Its exceptional parameter set is exact. This is a theorem about rational differential operators; it does not identify higher-degree exterior cycles with their incoming boundaries, and proves no new GCW case.

## Exact parameter locus

For $n\ge1$, let

\[
\mathscr R_n=\mathbb C[x_1,\ldots,x_n,\Delta_n^{-1}]^{S_n},
\qquad \Delta_n=\prod_{i<j}(x_j-x_i).
\]

Given $m\in\mathbb C\setminus\{0\}$ and $a\in\mathbb C$, define

\[
\begin{aligned}
\mathcal I_{n,m}
&=\sum_M(2m)^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\in U(M)}\partial_i,\\
F_{n,a}&=\sum_{i=1}^n(ax_i-x_i^2\partial_i).
\end{aligned}
\tag{1}
\]

The sum runs over disjoint matchings, $U(M)$ is the unmatched set, and all derivatives act on the input. Put $\mathcal I_{0,m}=1$.

**Theorem.** A nonzero vector subspace $K\subseteq\mathscr R_n$ satisfying

\[
F_{n,a}K\subseteq K,\qquad \mathcal I_{n,m}K=0
\tag{2}
\]

exists if and only if at least one of the following holds:

* $n$ is odd and $a=0$.
* There is a nonzero even integer $r$ with $r(r-1)=2m$, and

    \[
    a\in\{0,r,2r,\ldots,(n-1)r\}.
    \tag{3}
    \]

There is at most one such even integer $r$: the other quadratic root is $1-r$, which is odd. Neither finite-dimensionality nor a polynomial degree bound is required for $K$.

This classifies the parameters admitting a nonzero stable kernel, not the entire kernel module at an exceptional parameter.

## Nonexistence outside the locus

The proof repeats the accepted pole induction with $a$ independent of $m$. Details are included to track the altered hypothesis. For $n=0$, the matching operator is the identity. For $n=1$, its kernel consists of constants, and

\[
\partial_1F_{1,a}(c)=ac.
\]

Thus a nonzero stable kernel exists exactly when $a=0$.

Suppose $n\ge2$ and neither exceptional condition holds. The same is then true in dimension $n-2$: parity is unchanged, and its possible progression in (3) is shorter. Assume inductively that its stable kernel is zero.

If $0\ne f\in K$, expand at a generic pair diagonal, with $\delta=x_1-x_2$, $y=(x_1+x_2)/2$, and $z=(x_3,\ldots,x_n)$:

\[
f=\delta^s h(y,z)+O(\delta^{s+1}),\qquad h\ne0.
\]

Symmetry makes $s$ even. The coefficient of $\delta^{s-2}$ in $\mathcal I_{n,m}f$ is

\[
\bigl(2m-s(s-1)\bigr)\mathcal I_{n-2,m}h.
\tag{4}
\]

Only the terms leaving $1,2$ unmatched or matching them together have the necessary normal order. The raising operator preserves the lower valuation bound $s$, and its induced action on the leading coefficient is

\[
A+B,
\qquad A=F_{n-2,a},\qquad
B=(2a-2s)y-y^2\partial_y.
\tag{5}
\]

If the scalar in (4) is nonzero, apply (4) to every $F_{n,a}^{\ell}f$. Since $B$ commutes with $A$ and $\mathcal I_{n-2,m}$, binomial induction gives

\[
\mathcal I_{n-2,m}A^\ell h=0\qquad(\ell\ge0).
\]

Choose a nonzero Laurent coefficient of $h$ at $y=\infty$. It is a symmetric rational function of $z$ with only pair-diagonal poles: factors $y-z_i$ expand with polynomial coefficients in $z$, while the remaining denominators are $z_i-z_j$. Coefficient extraction commutes with the displayed operators. The resulting nonzero coefficient contradicts induction in $n-2$ variables.

Consequently every nonzero $f\in K$ has diagonal valuation $s$ satisfying $s(s-1)=2m$. If there is no even integral root, this is already impossible. Otherwise $s=r$, the unique even root, at every pair diagonal by symmetry. All possible denominator factors are therefore removed by the gauge

\[
\widetilde K=\Delta_n^{-r}K
\subseteq R_n:=\mathbb C[x_1,\ldots,x_n]^{S_n}.
\tag{6}
\]

The accepted matching gauge and raising identity give

\[
\mathcal I_{n,m}(\Delta_n^rH)=\Delta_n^r C_rH,
\qquad
F_{n,a}(\Delta_n^rH)
=\Delta_n^rF_{n,a-r(n-1)}H,
\tag{7}
\]

where $C_r=\prod_iT_i^{(r)}$ is the top Dunkl product in the plus-sign convention. The integer $r$ is regular. The polynomial ideal-descent theorem applies because, for $0\le j<n$,

\[
a-r(n-1)+rj\ne0
\]

is exactly the exclusion of (3). It gives $\widetilde K=0$, a contradiction. This proves nonexistence.

## Realization at every exceptional parameter

If $n$ is odd and $a=0$, constants give a stable kernel. Every matching has an unmatched index, so $\mathcal I_{n,m}1=0$, while $F_{n,0}1=0$.

Now suppose $r\in2\mathbb Z\setminus\{0\}$, $r(r-1)=2m$, and $a=rj$ for $0\le j<n$. Put

\[
\ell=n-1-j,
\qquad D=-r\ell=a-r(n-1),
\qquad J=(e_{\ell+1},\ldots,e_n)\subset R_n.
\tag{8}
\]

Use the nondegenerate, degree-orthogonal symmetric Dunkl pairing $B_r$ on the full symmetric polynomial ring, and define its algebraic orthogonal space

\[
\widetilde K=J^{\perp_{B_r}}
=\{v\in R_n:B_r(f,v)=0\text{ for every }f\in J\}.
\tag{9}
\]

It is nonzero: $1\in\widetilde K$, because $J$ has no degree-zero part. There is no completion or representation of an infinite-dimensional dual in this definition.

First, $e_nR_n\subset J$, and the transpose of multiplication by $e_n$ is $C_r$. Thus, for every $v\in\widetilde K$ and $f\in R_n$,

\[
B_r(f,C_rv)=B_r(e_nf,v)=0.
\]

Nondegeneracy on $R_n$ gives $C_rv=0$.

Second, let $A_D$ be the transpose of $F_{n,D}$ under this pairing. The accepted product rule is

\[
A_D(e_kf)
=(n-k+1)(D+r(k-1))e_{k-1}f
+e_kA_Df-2B_k(f),
\tag{10}
\]

where

\[
B_k(f)=\sum_i x_i e_{k-1}(x_1,\ldots,\widehat{x_i},\ldots,x_n)\partial_i f
\in(e_k,\ldots,e_n).
\tag{11}
\]

For $k=\ell+1$, the first coefficient in (10) is zero. For $k>\ell+1$, its factor $e_{k-1}$ lies in $J$. Every other term lies in $J$ by (11). Since every element of $J$ is a sum of terms $e_kf$ with $k\ge\ell+1$, this proves

\[
A_DJ\subseteq J.
\]

Transposition now gives $F_{n,D}\widetilde K\subseteq\widetilde K$. Applying (7), the nonzero rational space

\[
K=\Delta_n^r\widetilde K
\tag{12}
\]

satisfies (2) at the desired parameter $a$. This proves the converse.

At $j=n-1$, one can take the explicit one-dimensional space $K=\mathbb C\Delta_n^r$: its gauged raising parameter is zero. The construction (8)--(12) supplies the intermediate exceptional values as well.

The only imported facts used in this realization are the regular integer Dunkl pairing and the exact transpose/product rule from [contravariant ideal descent](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), Sections 2--5. The proof of (11) is elementary: setting $x_k=\cdots=x_n=0$ kills every summand, and the kernel of that specialization on $R_n$ is precisely $(e_k,\ldots,e_n)$.

## Injectivity of the rational operator itself

The matching operator obeys the exact commutator

\[
\mathcal I_{n,m}F_{n,0}
=(F_{n,0}-2e_1)\mathcal I_{n,m}.
\tag{13}
\]

One direct verification uses $y_i=x_i/(1+tx_i)$. Each index occurs exactly once in every matching term, through a derivative or a matched pair. Therefore

\[
\mathcal I_{n,m,x}h(y)
=\prod_i(1+tx_i)^{-2}\,
(\mathcal I_{n,m,y}h)(y).
\]

Differentiating at $t=0$ proves (13). It follows that the entire rational kernel is $F_{n,0}$-stable. The theorem therefore implies the sharp statement

\[
\boxed{\mathcal I_{n,m}:\mathscr R_n\to\mathscr R_n
\text{ is injective}
\iff n\text{ is even and no }r\in2\mathbb Z\setminus\{0\}
\text{ satisfies }r(r-1)=2m.}
\tag{14}
\]

For odd $n$, constants witness failure. For resonant $m$ and even $n$, the explicit nonzero function $\Delta_n^r$ is killed by (7). This statement concerns the scalar rational operator, with no stability hypothesis on its input.

## Physical scope

For the generalized Laughlin form $C=\Delta_q^m$ on $V=\operatorname{Sym}^{m(q-1)}\mathbb C^2$, normalize a physical source alternant in degree $k$ as

\[
\alpha=\Delta_k^mR,\qquad R\in\mathscr R_k.
\]

Its induced raising parameter is

\[
a=m(q-k).
\tag{15}
\]

If $q,m$ are odd and $k$ is even, then $a\ne0$. At a resonance,

\[
\frac ar=\frac{(r-1)(q-k)}2
\]

is a half-integer, so it never belongs to the integral set in (3). Thus any $F_{k,a}$-stable rational subspace killed by $\mathcal I_{k,m}$ is zero at every even physical source degree. This is a valid uniform scalar criterion.

For $k=q-1$, the actual exterior shuffle supplies precisely that scalar condition, proving the accepted injection. It cannot be imposed on the entire actual cycle space in every later even degree. For example, at $k=q+1$ and odd $m\ge5$, the accepted degree-one injection gives a nonzero boundary $\alpha=C\wedge v$ for $v\ne0$, and $C\wedge\alpha=0$. Here $k$ is even and lies below the lower edge whenever $m\ge5$ and $q\ge5$; for $q=3,m=5$ it is the allowed endpoint. These boundaries form a nonzero $SL_2$-stable space. If normalization made the whole actual cycle space satisfy $\mathcal I_{k,m}R=0$, the theorem would contradict those literal boundaries.

Consequently an application at later degrees requires an operator or complex that descends through the actual incoming image. The scalar resonance classification alone does not supply that descent or a stable-width bound. It gives the exact rational parameter obstruction and its realization, while leaving the universal RC goal unresolved.
