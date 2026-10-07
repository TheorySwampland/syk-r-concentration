# Cubic Laughlin next-boundary exactness

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/square_confluence`, using the rank-net argument supplied by `/root/principal_resolution_mechanism/square_confluence/coefficient_route` and the derivative closure supplied by `/root/principal_resolution_mechanism`. Status: complete contributor derivation; final whole-source review passed by `/root/principal_resolution_mechanism/deformation_check`, with separate complete readback by the parent and author. The review covers the rank lemma, coefficient net, arbitrary spectator enlargement, inversion, contraction signs, derivative compatibility, rational pole argument, physical cutoff, and faithful cycle subtraction. No rank scan, aggregate edit, or commit is used. The completed square notes are unchanged. The Markdown style skill is applied.

**Theorem.** Let $m\ge13$ be odd and nontriangular, meaning $2m\ne c(c+1)$ for every integer $c\ge0$. Put

\[
d=2m,\qquad V=\operatorname{Sym}^{d}\mathbb C^2,
\qquad C=\Delta_3^m\in\Lambda^3V.
\]

Then the actual exterior complex is exact at degree four:

\[
\boxed{\ker(C\wedge-:\Lambda^4V\longrightarrow\Lambda^7V)
=C\wedge V.}
\tag{T}
\]

The proof uses two accepted inputs: the [cross-factor theorem](laughlin-next-boundary-simple-pole-contributor.md), which gives $(t-u)^{m-1}(t-v)^{m-1}\mid j_t\alpha(u,v)$ for an actual cycle, and [first-jet faithfulness](laughlin-higher-degree-first-jet-quotient.md), which says a degree-four cycle with zero first jet is zero. The new algebraic bridge is the following three-coefficient statement. Its derivative compatibility then recovers the full incoming jet, not merely its value at a fixed parameter.

## Three-coefficient proposition

**Proposition.** Let $m\ge13$ be odd, put $W=\mathbb C[u]_{\le m+2}$, let $V$ be any finite-dimensional vector space containing $W$, and define

\[
A_j(u,v)=(v-u)^m[z^j](1-zu)^m(1-zv)^m,
\qquad j=0,1,2.
\tag{1}
\]

Every relation in $\Lambda^4V$ of the form

\[
A_0\wedge\chi-A_1\wedge\psi+A_2\wedge\delta=0,
\qquad \chi,\psi,\delta\in\Lambda^2V,
\tag{2}
\]

is a constant linear combination of the three Koszul relations

\[
(\chi,\psi,\delta)
=a(A_1,A_0,0)+b(A_2,0,-A_0)+c(0,A_2,A_1).
\tag{3}
\]

In particular $\delta\in\operatorname{span}\{A_0,A_1\}$. The nontriangular assumption on $m$ is not required for this proposition.

## Rank lemma

For a bivector $A\in\Lambda^2W$, its rank means the rank of the contraction map $W^*\to W$, $\alpha\mapsto\iota_\alpha A$.

**Lemma.** Let $L\subset\Lambda^2W$ have dimension three, and suppose every nonzero element of $L$ has rank at least $14$. Then

\[
\ker\bigl(L\otimes\Lambda^2W\xrightarrow{\wedge}\Lambda^4W\bigr)
=\Lambda^2L,
\tag{4}
\]

where $\Lambda^2L$ is embedded by $A\wedge B\mapsto A\otimes B-B\otimes A$.

We first record a linear-syzygy observation. If a three-dimensional space $L'\subset\Lambda^2X$ has minimum nonzero rank greater than six, a relation

\[
\sum_{i=0}^2 C_i\wedge v_i=0,
\qquad v_i\in X,
\tag{5}
\]

for a basis $C_i$ of $L'$ forces every $v_i$ to vanish. Otherwise put $T=\operatorname{span}\{v_0,v_1,v_2\}$, of dimension $h\in\{1,2,3\}$, and express (5) as $\sum_{j=1}^h D_j\wedge t_j=0$ in a basis $t_j$ of $T$. The coefficient matrix expressing the $v_i$ has rank $h$, so the $D_j\in L'$ are linearly independent. Choose a complement to $T$ in $X$. The component with two complementary factors and one $T$ factor shows that every $D_j$ maps to zero in $\Lambda^2(X/T)$. Hence $D_j\in T\wedge X$, whose elements have rank at most $2h\le6$, a contradiction. The last rank bound follows because the associated skew matrix has a zero block on the complement of $T$.

Now take a quadratic syzygy

\[
\sum_{i=0}^2 A_i\wedge B_i=0,
\qquad B_i\in\Lambda^2W,
\tag{6}
\]

where $A_i$ is a basis of $L$. For each $\alpha\in W^*$, set

\[
U_\alpha=\operatorname{span}\{\iota_\alpha A_0,
\iota_\alpha A_1,\iota_\alpha A_2\}\subset W.
\]

Contract (6) and project to $W/U_\alpha$. The terms containing $\iota_\alpha A_i$ disappear, leaving a linear syzygy

\[
\sum_i\overline A_i\wedge\overline{\iota_\alpha B_i}=0.
\tag{7}
\]

Projection by a subspace of dimension at most three decreases skew rank by at most six: in a basis adapted to that subspace, delete its rows and columns. Thus every nonzero projected combination $\sum c_i\overline A_i$ has rank at least eight. In particular the projection is injective on $L$, and the linear-syzygy observation applies to (7). It gives

\[
\iota_\alpha B_i\in U_\alpha
\quad\text{for every }\alpha\in W^*,\quad i=0,1,2.
\tag{8}
\]

We next justify explicitly that this pointwise containment implies $B_i\in L$. Write $n=\dim W$. For generic $\alpha,\beta\in W^*$, the six vectors

\[
\iota_\alpha A_0,\iota_\alpha A_1,\iota_\alpha A_2,
\iota_\beta A_0,\iota_\beta A_1,\iota_\beta A_2
\tag{9}
\]

are linearly independent. Indeed, parameterize a putative nontrivial relation by $[c_0:c_1:c_2:d_0:d_1:d_2]\in\mathbb P^5$. For a fixed parameter, the linear map

\[
(\alpha,\beta)\longmapsto
\iota_\alpha\!\left(\sum c_iA_i\right)
+\iota_\beta\!\left(\sum d_iA_i\right)
\]

has rank at least fourteen, since at least one of the two displayed bivectors is nonzero. Its kernel has dimension at most $2n-14$. The incidence space of bad pairs and their relations has dimension at most $2n-14+5<2n$. Its projection is closed, because the parameter space is projective. Therefore its complement is a nonempty open set of pairs, proving the claim.

For any one $B_i$, equation (8) gives unique expansion coefficients at generic $\alpha$. At a pair satisfying (9), the expansions at $\alpha$, $\beta$, and $\alpha+\beta$ are all unique. Comparing

\[
\iota_{\alpha+\beta}B_i
=\iota_\alpha B_i+\iota_\beta B_i
\]

and using the six independent vectors (9) shows that all three coefficient vectors agree. Fixing a generic $\beta$ makes the coefficients constant on a nonempty open set of $\alpha$. The contraction maps are linear, so equality on that open set implies $B_i$ is a fixed linear combination of the $A_j$. Hence every $B_i$ belongs to $L$.

Finally the multiplication map $\operatorname{Sym}^2L\to\Lambda^4W$ is injective. If a symmetric matrix $(s_{ij})$ gave a quadratic relation $\sum s_{ij}A_i\wedge A_j=0$, contraction by any $\alpha$ would give

\[
2\sum_i A_i\wedge
\left(\sum_j s_{ij}\iota_\alpha A_j\right)=0.
\]

The linear-syzygy observation on $L$ forces each parenthesized vector to vanish. Varying $\alpha$ gives $\sum_j s_{ij}A_j=0$, hence every $s_{ij}=0$. Since all coefficients $B_i$ in (6) belong to $L$, their coefficient matrix therefore has zero symmetric part. These are exactly the Koszul relations, proving (4).

## Rank of the coefficient family

Expand (1):

\[
\begin{aligned}
A_0&=(v-u)^m,\\
A_1&=-m(u+v)(v-u)^m,\\
A_2&=\left[\frac{m(m-1)}2(u^2+v^2)+m^2uv\right](v-u)^m.
\end{aligned}
\tag{10}
\]

The three bivectors are independent because their total polynomial degrees are $m,m+1,m+2$. In the basis $1,u,\ldots,u^{m+2}$ their matrices are supported on the respective anti-diagonals indexed by the sums $m,m+1,m+2$.

The form $A_0$ has rank $m+1$: its anti-diagonal entries on indices $0,\ldots,m$ are the nonzero coefficients $(-1)^j\binom mj$.

The coefficient of $u^jv^{m+1-j}$ in $A_1$ is

\[
-m(-1)^j\binom{m+1}{j}\frac{m+1-2j}{m+1}.
\tag{11}
\]

It vanishes only at the central index $j=(m+1)/2$, which cannot contribute to a skew pair. Thus $A_1$ has rank $m+1$ on the subspace of indices $0,\ldots,m+1$ with that central index removed.

Put $M=m+2$. The coefficient of $u^jv^{M-j}$ in $A_2$ is

\[
(-1)^j\binom Mj\frac{m}{(m+1)(m+2)}
\left[
\frac{(m-1)(m+1)(m+2)}2
-(2m-1)j(m+2-j)
\right].
\tag{12}
\]

For every odd $m\ge9$, no such coefficient vanishes. A zero would imply

\[
(m+2-2j)^2=\frac{3m(m+2)}{2m-1}.
\tag{13}
\]

The right side would be an integer, so $2m-1$ would divide $3m(m+2)$. Reducing four times this numerator modulo $2m-1$ gives $15$. Since $2m-1\ge17$, this is impossible. As $M$ is odd, every anti-diagonal index belongs to a distinct skew pair; consequently $A_2$ has full rank $m+3$.

These anti-diagonals control every nonzero linear combination, not merely the three individual forms. If the $A_2$ coefficient is nonzero, reverse the columns of the full skew matrix. The $A_2$ entries form a nonzero diagonal, while the $A_1,A_0$ entries lie strictly on one side of it. The matrix is triangular with nonzero diagonal and has rank $m+3$. If the $A_2$ coefficient is zero and the $A_1$ coefficient is nonzero, use the minor from (11); reversing its columns gives the same triangular argument, with the $A_0$ contribution strictly on one side, and rank at least $m+1$. If only $A_0$ remains, its rank is $m+1$. Thus

\[
\min_{0\ne A\in\operatorname{span}\{A_0,A_1,A_2\}}
\operatorname{rank}A=m+1.
\tag{14}
\]

For $m\ge13$, this is at least fourteen. Adjoining any finite-dimensional spectator complement to $W$ leaves all these ranks unchanged. Apply the rank lemma in the enlarged ambient space $V$ to the relation (2), with coefficients $(B_0,B_1,B_2)=(\chi,-\psi,\delta)$. Its conclusion is precisely (3), proving the proposition with its stated enlargement.

## Actual cubic cycle

Return to the physical space $V=\mathbb C[u]_{\le d}$ with $d=2m$, and let $\alpha\in\Lambda^4V$ satisfy $C\wedge\alpha=0$. Write $e_t\in V^*$ for evaluation at $t$, and use primes for derivatives with respect to $t$. Set

\[
\begin{aligned}
A(t)&=\iota_{e_t}C,& A'(t)&=\iota_{e_t'}C,& A''(t)&=\iota_{e_t''}C,\\
\delta(t)&=\iota_{e_t'}\iota_{e_t}\alpha,
&\psi(t)&=\iota_{e_t''}\iota_{e_t}\alpha,
&\chi(t)&=\iota_{e_t''}\iota_{e_t'}\alpha.
\end{aligned}
\tag{15}
\]

These are bivectors in the full physical space. The first jet is $\delta(t)=j_t\alpha$, and differentiation gives

\[
\delta'(t)=\psi(t),
\tag{16}
\]

because the other derivative term contains $\iota_{e_t'}^2=0$.

The net spanned by the three bivectors $A(t),A'(t),A''(t)$ has the same ranks as the coefficient net (1) at every finite $t$. Here is an explicit coordinate verification, so no jet transformation convention is implicit. For a fixed $s$, the invertible linear map

\[
T_s:V\longrightarrow V,\qquad
(T_sf)(x)=x^d f(s+x^{-1})
\]

is the degree-$d$ binary-form action of an invertible fractional-linear change of coordinate. Since $m$ is odd,

\[
(\Lambda^2T_s)A(s+a)
=-\Delta_2(x,y)^m(1-ax)^m(1-ay)^m.
\tag{17}
\]

Indeed $A(t)(u,v)=(v-u)^m(t-u)^m(t-v)^m$, and substituting $u=s+x^{-1}$, $v=s+y^{-1}$ proves (17) directly after multiplication by $x^dy^d$. Its first three coefficients give

\[
(\Lambda^2T_s)A(s)=-A_0,\qquad
(\Lambda^2T_s)A'(s)=-A_1,\qquad
(\Lambda^2T_s)A''(s)=-2A_2.
\tag{18}
\]

Thus this net has minimum nonzero rank $m+1\ge14$ in the full physical space, and its three members are independent for every $s$.

All pair contractions of $C$ by distinct covectors among $e_t,e_t',e_t''$ vanish. In the polynomial realization they differentiate two coincident variables to total order at most three, while their difference divides $C$ to order $m>3$. The cross-factor theorem gives

\[
(t-u)^{m-1}(t-v)^{m-1}\mid\delta(t)(u,v),
\]

so also

\[
\iota_{e_t''}\delta(t)=0,
\tag{19}
\]

since $m-1>2$. Apply the three contractions $\iota_{e_t''}\iota_{e_t'}\iota_{e_t}$ to the actual equation $C\wedge\alpha=0$. The pair contractions of $C$ and the triple contraction (19) of $\alpha$ remove all other terms. The remaining signed identity is exactly

\[
A\wedge\chi-A'\wedge\psi+A''\wedge\delta=0.
\tag{20}
\]

Apply the rank lemma to this actual net, retaining its full Koszul conclusion. There are scalar functions $\lambda,\mu,\nu$ such that

\[
\delta=\lambda A+\mu A',\qquad
\psi=\nu A+\mu A'',\qquad
\chi=\nu A'-\lambda A''.
\tag{21}
\]

In particular the coefficient $\mu$ in the first two equations is the same. These functions may be taken rational in $t$: the three bivectors are polynomial in $t$ and independent, so their unique coefficients are obtained by solving a nonzero coordinate minor over $\mathbb C(t)$. The pointwise Koszul relation makes the displayed identities hold over that field.

Differentiate the first equation in (21) and compare with its second equation, using (16):

\[
\lambda' A+(\lambda+\mu')A'+\mu A''
=\nu A+\mu A''.
\]

The independence of $A,A',A''$ gives $\lambda+\mu'=0$. With $v=-\mu\in\mathbb C(t)$ this becomes

\[
\delta(t)=A(t)v'(t)-A'(t)v(t).
\tag{22}
\]

The rational function $v$ has no finite pole. If it had a pole of order $h\ge1$ at $t=s$, the leading pole of $Av'$ would have order $h+1$ and nonzero coefficient proportional to $A(s)$, whereas $A'v$ would have order at most $h$. This contradicts the polynomiality of $\delta$. Since $A(s)\ne0$ at every finite $s$ by (18), the argument applies at every potential pole. Therefore $v$ is a polynomial.

Finally $v$ satisfies the physical cutoff. The first jet of a degree-four source in $\Lambda^4\mathbb C[u]_{\le d}$ has $t$-degree at most $2d-2$: the largest distinct basis exponents in its contracted pair are $d$ and $d-1$, and one derivative lowers their sum by one. Also

\[
A(t)=A_0t^d+A_1t^{d-1}+\cdots,
\qquad A_0\ne0.
\]

If $\deg v=e>d$ and its leading coefficient is $v_e$, the leading coefficient of (22) is

\[
(e-d)A_0v_e\,t^{d+e-1}\ne0,
\]

contradicting $\deg_t\delta\le2d-2$. Hence $\deg v\le d$, so $v$ is an actual element of $V$.

The exact contraction formula for the incoming boundary is

\[
j_t(C\wedge v)=A(t)v'(t)-A'(t)v(t).
\tag{23}
\]

Equations (22)–(23) imply that $\alpha-C\wedge v$ is a cycle with zero first jet. It is a cycle because $C\wedge C=0$ for the odd form $C$. Accepted first-jet faithfulness gives $\alpha=C\wedge v$. Conversely every $C\wedge v$ is a cycle. This proves theorem (T).

## Boundary of the result

The rank-net result is proved for $r=2$ and every odd $m\ge13$, including triangular $m$. The cubic exactness theorem additionally requires nontriangularity through its two accepted jet inputs. The rank statement (14) also holds for $m=9,11$, but its lower bound does not reach the rank lemma's threshold; their three-coefficient syzygy statement remains unproved here. No conclusion about the coefficient syzygies for even $r\ge4$ is established.

The fixed-parameter condition $\delta\in\operatorname{span}\{A,A'\}$ alone would not identify the incoming image. The proof of (T) uses the same Koszul coefficient $\mu$ in $\delta$ and $\psi=\delta'$, which enforces the missing derivative compatibility and produces a physical $v$. Thus the result is actual degree-four exactness for this explicit cubic Laughlin family. It gives no assertion about its higher physical degrees, complete generic RC, or a new generic RC range.
