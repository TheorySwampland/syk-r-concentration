# An actual zero-sector centralizer witness

Date: 2026-10-27. Author: Lacia research team.

Status: an explicit uniform witness for the full zero-weight sector, awaiting independent review. For every odd $q\ge5$, it constructs an actual centered matrix with zero diagonal that is regular on $\mathbf1^\perp$ and whose centralizer meets the same matrix space only in its own line. Through the [full zero-sector Cartan reduction](20261027-high-odd-full-zero-cartan.md), this gives zero-sector corank at most $4$, including the canonical line.

The unit entry was reread for the current batch. No finite instance, enumeration, numerical rank certificate, or repeated review of an unchanged result is used. The construction is a symbolic family for every allowed $q$.

## Statement

Set
\[
n=q-1,\qquad
H=\mathbf1_q^\perp\subset\mathbb C^q,
\]
and extend each endomorphism of $H$ by zero on $\mathbb C\mathbf1_q$. Let
\[
\mathcal A
=\{X\in\operatorname{Mat}_q:
X\mathbf1_q=X^{\mathsf T}\mathbf1_q=0,\quad
\operatorname{diag}X=0\}
\subset\mathfrak{sl}(H).
\tag{1}
\]
It decomposes as
\[
\mathcal A=\mathfrak{so}(H)\oplus V,
\qquad
V=\{d\in\operatorname{Sym}(H):\operatorname{diag}d=0\}.
\]

**Theorem.** There is an explicit $\xi\in\mathcal A$ for which
\[
\dim Z_{\mathfrak{sl}(H)}(\xi)=q-2,
\qquad
Z_{\mathfrak{sl}(H)}(\xi)\cap\mathcal A=\mathbb C\xi.
\tag{2}
\]
Both properties hold on a nonempty open of $\mathcal A$. Consequently the alternating Cartan form
\[
(X,Y)\longmapsto\operatorname{tr}_H(\xi[X,Y])
\tag{3}
\]
has corank at most $3$ on $\mathcal A$ on a nonempty open.

Under the exact actual-coefficient correspondence in the full zero-sector Cartan reduction, this proves
\[
\boxed{\qquad
\operatorname{corank}
\bigl(F_\eta|_{\mathbb C\beta^0\oplus(W_s)_0\oplus(W_e)_0}\bigr)
\le4
\qquad}
\tag{4}
\]
for a nonempty open of actual weight-zero directions $\eta$.

## Explicit matrix

Choose distinct numbers $d_1,\ldots,d_n$ with
\[
\sum_{i=1}^n d_i=0.
\]
For example, the uniform choice $d_i=i-(n+1)/2$ works. Put
\[
D=\operatorname{diag}(d_1,\ldots,d_n),
\qquad
d=(d_1,\ldots,d_n)^{\mathsf T},
\qquad
a=\frac nq,
\]
and define
\[
K=D-a\mathbf1_n d^{\mathsf T}.
\tag{5}
\]
Use the coordinate maps
\[
R=
\begin{pmatrix}
I_n\\
-\mathbf1_n^{\mathsf T}
\end{pmatrix},
\qquad
G=R^{\mathsf T}R=I_n+\mathbf1_n\mathbf1_n^{\mathsf T},
\qquad
L=G^{-1}R^{\mathsf T}.
\tag{6}
\]
Then $LR=I_n$, and $RL=\Pi_H$ is the orthogonal projector onto $H$. In particular $R$ identifies $\mathbb C^n$ with $H$.

Our actual matrix is
\[
\boxed{\qquad
\xi=RKL.
\qquad}
\tag{7}
\]
It satisfies $\xi\mathbf1_q=\xi^{\mathsf T}\mathbf1_q=0$ because $L\mathbf1_q=0$ and $\mathbf1_q^{\mathsf T}R=0$.

To check its diagonal, use
\[
G^{-1}=I_n-\frac1q\mathbf1_n\mathbf1_n^{\mathsf T}.
\]
The upper-left $n$-by-$n$ block of $\xi$ is
\[
M=KG^{-1}
=D-\frac1q d\mathbf1_n^{\mathsf T}
-a\mathbf1_n d^{\mathsf T},
\tag{8}
\]
where the omitted product term is zero because $\sum d_i=0$. Its diagonal vanishes since $1-1/q-a=0$. The full block expression is
\[
\xi=
\begin{pmatrix}
M&-M\mathbf1_n\\
-\mathbf1_n^{\mathsf T}M&
\mathbf1_n^{\mathsf T}M\mathbf1_n
\end{pmatrix}.
\]
Finally,
\[
M\mathbf1_n=\frac1q d,
\qquad
\mathbf1_n^{\mathsf T}M\mathbf1_n=0.
\]
Thus the last diagonal entry vanishes as well, proving $\xi\in\mathcal A$. Its restriction to $H$ is similar to the explicit matrix $K$.

## Cyclicity and the complete centralizer

For a polynomial $f$, let $f(d)$ denote the vector with entries $f(d_i)$. Equation (5) gives
\[
Kf(d)
=\left(xf(x)-a\sum_{j=1}^n d_jf(d_j)\right)\bigg|_{x=d}.
\tag{9}
\]
Starting from $f_0(x)=1$, define
\[
f_{r+1}(x)
=xf_r(x)-a\sum_{j=1}^n d_jf_r(d_j).
\]
Each $f_r$ is monic of degree $r$, and
\[
K^r\mathbf1_n=f_r(d).
\]
Since the $d_i$ are distinct, the vectors
\[
\mathbf1_n,K\mathbf1_n,\ldots,K^{n-1}\mathbf1_n
\]
form a basis: their evaluation matrix differs from the Vandermonde matrix by a triangular change of polynomial basis with diagonal entries $1$. Thus $K$ is cyclic.

For completeness, cyclicity determines the entire centralizer without any assumption of semisimplicity. If $U$ commutes with $K$, choose the unique polynomial $p$ of degree at most $n-1$ for which
\[
p(K)\mathbf1_n=U\mathbf1_n.
\]
Commuting with $K$ makes $p(K)$ and $U$ agree on every vector $K^r\mathbf1_n$, hence on a basis. Therefore
\[
Z_{\mathfrak{gl}_n}(K)=\mathbb C[K],
\qquad
\dim Z_{\mathfrak{gl}_n}(K)=n.
\tag{10}
\]
The trace functional is nonzero on this centralizer, since the identity has trace $n$. It follows that
\[
\dim Z_{\mathfrak{sl}(H)}(\xi)=n-1=q-2.
\]
Thus $\xi$ is regular on $H$. Semisimplicity is not needed.

## Diagonal moments and exact transversality

We prove that the following $n-1$ diagonal vectors are linearly independent:
\[
\operatorname{diag}\Pi_H,\quad
\operatorname{diag}\xi^2,\quad
\ldots,\quad
\operatorname{diag}\xi^{n-1}.
\tag{11}
\]
It is enough to use their first $n$ entries.

Work with formal Laurent series at infinity and put
\[
S(z)=\sum_{j=1}^n\frac{d_j}{z-d_j}.
\]
Because $\sum d_j=0$, one has $S(z)=O(z^{-2})$. The rank-one resolvent formula for (5) is
\[
(zI-K)^{-1}
=(zI-D)^{-1}
-\frac{a(zI-D)^{-1}\mathbf1_n d^{\mathsf T}(zI-D)^{-1}}
{1+aS(z)}.
\tag{12}
\]
It also gives
\[
(zI-K)^{-1}\mathbf1_n
=\frac{(zI-D)^{-1}\mathbf1_n}{1+aS(z)}.
\]

The upper-left block of the resolvent on $H$ is
\[
(zI-K)^{-1}G^{-1}.
\]
At its $i$th diagonal entry, put $x=d_i$. Equations (12) and (6) give the common expression
\[
\mathcal G(z,x)
=\frac1{z-x}
-\frac{\displaystyle
\frac{ax}{(z-x)^2}+\frac1{q(z-x)}
}
{1+aS(z)}.
\tag{13}
\]
The coefficient of $z^{-k-1}$ is a polynomial $g_k(x)$, whose coefficients depend on the chosen list $(d_j)$ but not on the evaluation index $i$. For $k\ge0$, its leading coefficient is
\[
1-ak-\frac1q=a(1-k).
\]
Indeed, the factor $(1+aS(z))^{-1}$ is $1+O(z^{-2})$, so every correction from it lowers the degree in $x$ by at least $2$. In particular,
\[
g_0(x)=a,\qquad g_1(x)=0,
\]
and, for $k\ge2$,
\[
g_k(x)=a(1-k)x^k+\text{terms of degree at most }k-2.
\tag{14}
\]
These are exactly the first $n$ diagonal entries of $\Pi_H,\xi,\xi^2,\ldots$ evaluated at $d_i$.

The polynomials
\[
g_0,g_2,\ldots,g_{n-1}
\]
have distinct degrees and nonzero leading coefficients. A linear combination has degree at most $n-1$; if it vanishes at all $n$ distinct points $d_i$, it is the zero polynomial. Hence their evaluation vectors are independent, proving (11).

By (10), every endomorphism of $H$ commuting with $\xi$ is uniquely a linear combination of
\[
\Pi_H,\xi,\xi^2,\ldots,\xi^{n-1}.
\]
The independence in (11), together with $\operatorname{diag}\xi=0$, shows that its diagonal vanishes exactly when it is a scalar multiple of $\xi$. Thus
\[
Z_{\mathfrak{gl}(H)}(\xi)\cap\mathcal A=\mathbb C\xi.
\tag{15}
\]
Since $\xi$ is traceless, this proves the second assertion of (2) as well.

Regularity is a maximal-rank condition on the commutator map. The condition that the joint system $[U,\xi]=0$, $U\in\mathcal A$, has kernel dimension at most $1$ is another open rank condition. Every nonzero $\xi\in\mathcal A$ belongs to that kernel. The explicit witness therefore proves both conditions on a nonempty open.

## Zero-sector consequence

The exact Cartan reduction identifies the noncanonical zero sector with $\mathcal A$ after the invertible source and direction rescaling
\[
X=z+t d,\qquad
\xi=c-u e,
\qquad
t=\sqrt{\frac q{q-4}},
\qquad
u=\frac{q-2}{\sqrt{q(q-4)}}.
\tag{16}
\]
Here $z,c\in\mathfrak{so}(H)$ and $d,e\in V$. The actual zero-sector first variation is
\[
-\frac{\kappa_m}{2}\operatorname{tr}_H(\xi[X,Y]).
\tag{17}
\]
Thus every matrix $\xi\in\mathcal A$, including (7), is obtained from an actual weight-zero direction. Explicitly, decompose the witness into its skew and symmetric parts, use the skew part as $c$, and take $e$ to be $-1/u$ times the symmetric part.

On $\mathfrak{sl}(H)$, the radical of (3) is the centralizer, of dimension $q-2$. The subspace $\mathcal A$ has codimension $q-1$, and its intersection with that radical has dimension $1$ by (2). The alternating restriction bound
\[
\operatorname{corank}(B|_W)
\le \operatorname{codim}W-\dim\operatorname{rad}B
+2\dim(W\cap\operatorname{rad}B)
\]
therefore gives
\[
\operatorname{corank}\bigl((3)|_{\mathcal A}\bigr)
\le(q-1)-(q-2)+2=3.
\tag{18}
\]
Adding the canonical line proves (4).

This is a bound for the combined $W_s$ and $W_e$ zero sector. It does not assert an individual parity-size radical for the previous pure-circulation $W_e$ restriction. The common rank open in all weight-zero directions can be intersected with the already established root and four-distinct rank opens. The remaining extreme-weight elimination and passage to the complete actual block use the separate Johnson matching and Schur arguments.
