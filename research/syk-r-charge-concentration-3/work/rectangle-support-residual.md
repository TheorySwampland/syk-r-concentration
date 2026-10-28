# Complete support transfer and its first residual block

Date: 2026-10-28. Status: the support transfer formula and the forced next-support compensation below are proved. They do not close the simultaneous bounded exchange system. No finite parameter enumeration or numerical rank computation was used.

This continues the actual closure problem in [the bounded exchange formulation](rectangle-exchange-closure.md). The positive hypergeometric coefficients permit an exact support decomposition, but they do not by themselves exclude cancellation between support layers. The calculation below retains every such transfer and identifies a genuine leading kernel together with the precise next layer required to repair it.

## Active-support decomposition

Fix $N=n+1$ and the original symmetric source of separate width at most $n$. Every source polynomial has a unique decomposition

$$
P(X_1,\ldots,X_N)
=\sum_{S\subseteq\{1,\ldots,N\}} f_{|S|}(X_S),
\tag{1}
$$

where $f_k$ is symmetric in $k$ variables, is divisible by their product, and has separate width at most $n$. The convention for $k=0$ is a constant. One construction is

$$
f_k(Y_1,\ldots,Y_k)
=\left(\prod_{i=1}^{k}(1-E_i)\right)
P(Y_1,\ldots,Y_k,0,\ldots,0),
$$

with the coefficient evaluations $E_i$ from the preceding note. Inclusion-exclusion proves (1), including its uniqueness.

Write the output in the analogous form

$$
\Psi P(Y_1,\ldots,Y_n)
=\sum_{S\subseteq\{1,\ldots,n\}}g_{|S|}(Y_S).
\tag{2}
$$

The output components have separate width at most $n+2$. The full actual kernel condition is exactly $g_t=0$ for $0\le t\le n$.

For $\ell\ge1$, expand the distinguished variable in the full-support source component:

$$
f_\ell(Y_T,x)=\sum_{r=1}^{n}x^r f_{\ell,r}(Y_T),
\qquad |T|=\ell-1.
\tag{3}
$$

Every $f_{\ell,r}$ is divisible by all the variables in $T$.

## Every hypergeometric support transfer

For an alphabet $A$ of size $u$, the full-support part of a doubled elementary function is

$$
\boxed{
\operatorname{supp}_{A} e_j[A\sqcup A]
=2^{2u-j}e_{j-u}(A)e_u(A),
\qquad u\le j\le2u.}
\tag{4}
$$

Outside that range it is zero. To prove (4), each active variable occurs once or twice. Exactly $j-u$ variables occur twice; each of the remaining $2u-j$ single occurrences has two choices of duplicate slot. The case $u=j=0$ is interpreted as one.

For an alphabet $Y$ of size $t$, define the literal transfer from support $\ell$ to support $t$ by

$$
\boxed{
\begin{aligned}
(B_{t,\ell}f_\ell)(Y)
={}&\sum_{\substack{T\subseteq Y\\|T|=\ell-1}}
\sum_{r=1}^{n}\frac{f_{\ell,r}(T)}{\binom{2n}{r}}\\
&\quad\cdot\sum_{j=u}^{\min(2u,r)}
e_{r-j}[T\sqcup T]\,
2^{2u-j}e_{j-u}(Y\setminus T)e_u(Y\setminus T),
\qquad u=t-\ell+1.
\end{aligned}}
\tag{5}
$$

The expression is zero if $u<0$. Every coefficient in the redistribution of a monomial is a nonnegative real number, but no positivity of an inverse is assumed.

**Theorem.** The complete output system is

$$
\boxed{
g_0=f_0,\qquad
g_t=f_t+\sum_{\ell=1}^{t+1}B_{t,\ell}f_\ell
\quad(1\le t\le n).}
\tag{6}
$$

Here $f_t$ in the first term is evaluated on the $t$ retained variables. In particular the transfer is block Hessenberg in active support: source support larger than $t+1$ cannot affect output support $t$.

**Proof.** In (1), the subsets excluding the distinguished variable contribute the first term $f_t$. For a subset including it, write its retained part as $T$, of size $\ell-1$. Applying the actual moment row to (3) gives

$$
\sum_r\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}}f_{\ell,r}(Y_T).
$$

To have output support exactly $Y$ of size $t$, one must have $T\subseteq Y$. Split the moment alphabet into $T$ and its complement and use (4) on the newly active variables. This gives precisely (5). There are no other contributions. $\square$

The subdiagonal has the particularly simple form

$$
\boxed{
(B_{k-1,k}f_k)(Y)
=\sum_{r=1}^{n}\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}}f_{k,r}(Y),
\qquad |Y|=k-1.}
\tag{7}
$$

The denominator still uses $n$, not $k-1$. Formula (6) retains the diagonal, every lower-support transfer, and the subdiagonal; solving only (7) is not a full support induction.

## A genuine leading kernel

Let

$$
2\le k\le\frac{n+1}{2},\qquad s=2k-1,
\qquad
f_k=e_k^s R,
\tag{8}
$$

where $R$ is any symmetric polynomial of separate width at most $n-s$. Then

$$
\boxed{B_{k-1,k}f_k=0.}
\tag{9}
$$

Indeed, every distinguished power in (3) is at least $s=2k-1$, while the doubled retained alphabet in (7) has only $2k-2$ slots. Its elementary coefficient is therefore zero. This gives a whole residual module of the leading support block. It is not a family of kernels of the full original map.

Suppose a putative full kernel has minimal active support $k$ and its first component has the form (8). The next complete equation in (6) is

$$
0=f_k+B_{k,k}f_k+B_{k,k+1}f_{k+1}.
\tag{10}
$$

The diagonal correction in this equation is separated from $f_k$ by an exact exponent condition. Every monomial of $B_{k,k}f_k$ has at least one target variable of exponent one or two: in (5), this is the newly active variable, because $u=1$ and $j$ is one or two. In contrast, every variable in $f_k$ has exponent at least $s\ge3$.

Let $\Pi_{\ge s}$ retain only monomials in which every active target exponent is at least $s$. Applying it to (10) gives the forced compensation

$$
\boxed{
\Pi_{\ge s}B_{k,k+1}f_{k+1}=-f_k.}
\tag{11}
$$

Thus the genuine leading kernel (9) cannot survive in isolation. It must be repaired by the next source support, with exactly the high-exponent projection in (11). The diagonal term cannot perform that repair, regardless of signs in $R$.

There is also an exact restriction on the source monomials that can enter this repair. In the subdiagonal transfer, each retained exponent increases by at most two. A monomial of $f_{k+1}$ can therefore contribute to the left side of (11) only if, after choosing its distinguished exponent $r$, every other exponent $a_j$ satisfies

$$
a_j\ge s-2,
\qquad
\sum_j\max(0,s-a_j)\le r,
$$

and there exists a choice $\delta_j\in\{0,1,2\}$ with $a_j+\delta_j\ge s$ and $\sum_j\delta_j=r$. These conditions retain the full hypergeometric transport and its actual degree limit $r\le n$.

## Residual obligation

The support equations (6) are equivalent to the full symmetric polynomial kernel problem, and therefore to the bounded divided-gradient system in the preceding note. They are not an additional genericity assumption. Equations (9)–(11) identify a real obstacle to a leading-support proof: its first kernel is nonzero, while the next correction is forced into a specified subdiagonal image and cannot be discarded.

No proof currently excludes the compatible sequence of repairs through the remaining supports, and no such sequence yielding a nonzero full kernel has been constructed. Positive redistribution coefficients alone do not decide this coupled system over complex source coefficients. The complete support closure and RC remain unresolved.
