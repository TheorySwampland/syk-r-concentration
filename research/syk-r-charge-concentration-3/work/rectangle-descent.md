# Full width coupling and polynomial descent

Date: 2026-10-28. Status: the full-width family injection and the global syzygy presentation below are proved, with the stated literature input for the latter; independent review remains pending. The fixed rectangle operator on an arbitrary full-width Cartan space remains unresolved. No complete RC parameter range is claimed.

This continuation reread the unit entry in full and starts from commit `ef11b79`. The actual covariant family, apolar faithfulness, and lower-width invariant theorem are retained from [rectangle Cartan injection](rectangle-cartan.md). The new full-width argument is detailed in [Cartan coupling](cartan-coupling.md). The coefficient descent is developed further in [the frame continuation](descent-frame.md).

## Full width invariant product

Put $N=n+1$, $D=n(n+1)$, and

$$
M_N(X)=N\sum_{i=1}^{N}X_i^2-\left(\sum_{i=1}^{N}X_i\right)^2
=\sum_{i<j}(X_i-X_j)^2.
$$

For $0\le k\le\lfloor n/2\rfloor$, set $s=n-2k$ and

$$
I_{n,s}=\left(\operatorname{Sym}^{N}(\operatorname{Sym}^{s}\mathbb C^2)\right)^{\mathrm{SL}_2}.
$$

**Theorem.** The original fixed operator $\Psi_p$, $p=n+1$, injects

$$
\boxed{M_N^k I_{n,n-2k}.}
\tag{1}
$$

Every nonzero member has separate degree exactly $n$. Its original highest degree and weight are

$$
d_k=\frac D2-k(n-1),\qquad L_k=2k(n-1).
\tag{2}
$$

The case $k=0$ is the original middle invariant theorem. For $k>0$, (1) couples a nontrivial full-width highest factor to the lower-width invariant.

Here is the nonvanishing mechanism; [Cartan coupling](cartan-coupling.md) supplies the complete jet calculation. Given $0\ne I\in I_{n,s}$, let $G=\Psi_p I\ne0$, put $m=2n-s=n+2k$, and use the actual lower-width covariant components $G_r=\Phi_{n,s}^{(r)}I$. Covariance expresses all $G_r$ through raising derivatives of $G$.

Take the first nonzero transverse homogeneous jet of $G$ along the line with one distinguished target value and $n-1$ equal values. On the centered transverse slice, its scalar dependence is $(u-v)^h$. Put $a=s+2$ and $A=a-h$. The separate-degree bound gives $0\le A\le a\le m$ when $k>0$. At $v=0$, the corresponding jet of $G_r$ is

$$
\frac{(A)_{\underline r}}{(m)_{\underline r}}u^r G_{\mathrm{lead}}.
\tag{3}
$$

On the same line, the actual quadratic multiplier is

$$
M_N(Y,x)=nu^2-2ux+nx^2.
$$

Thus the leading jet of $\Psi_p(M_N^k I)$ is $u^{2k}G_{\mathrm{lead}}$ times the degree-$m$ Bernstein coefficient at index $A$ of

$$
q_{n,k}(y)=(n-2y+ny^2)^k.
\tag{4}
$$

The degree-two Bernstein coefficients of its quadratic factor are

$$
(n,\ n-1,\ 2n-2).
$$

Products of Bernstein polynomials and degree elevation express the new coefficients as convex combinations of products of these numbers. Hence every relevant coefficient in (4) is at least $(n-1)^k>0$. The leading jet cannot vanish. This proves (1) over $\mathbb C$ as well: the nonzero scalar multiplies a possibly complex transverse coefficient polynomial.

For exact width, a nonzero invariant $I\in I_{n,s}$ cannot have width below $s$. Otherwise it would be translation-highest in the smaller rectangle of width $s-1$ at degree $Ns/2$, strictly above that representation's middle. Its leading coefficient in any variable is therefore nonzero. The leading coefficient of $M_N^k$ in that variable is $n^k$, proving that the product has width $s+2k=n$.

The exact multiplicity of (1) is

$$
m_{n,n-2k}
=[t^{N(n-2k)/2}](1-t)
\begin{bmatrix}2n-2k+1\\n+1\end{bmatrix}_t.
\tag{5}
$$

The different $k$ have distinct highest degrees. Their full original source strings are therefore jointly injected, with total dimension

$$
\boxed{\sum_{k=0}^{\lfloor n/2\rfloor}
\bigl(2k(n-1)+1\bigr)m_{n,n-2k}.}
\tag{6}
$$

This count is not added to an older same-degree count without independence. A degreewise maximum of certified multiplicities remains safe.

## Actual coefficient descent

Write

$$
F(t)=\sum_{i=0}^{n}a_it^{n-i},\qquad
G(t)=(t-x)F(t)=\sum_{i=0}^{n+1}g_it^{n+1-i},
$$

so $g_i=a_i-xa_{i-1}$, with $a_{-1}=a_{n+1}=0$. A source of width $n$ is exactly the pullback

$$
P(F,x)=Q(G)
\tag{7}
$$

of a homogeneous coefficient polynomial $Q$ of degree $n$ in $g_0,\ldots,g_{n+1}$. On $g_0=1$, this allows ordinary degree at most $n$. This is the usual elementary-coordinate description of the symmetric root rectangle.

Put

$$
A(z)=\sum_{i=0}^{n}a_i z^i,\qquad
A(z)^2=\sum_{r=0}^{2n}b_r z^r.
$$

The fixed apolar row is

$$
\mathcal L_F(x^r)=\frac{(-1)^rb_r}{\binom{2n}{r}}.
\tag{8}
$$

Consequently the full-width question is injectivity of the actual map

$$
\boxed{
\mathcal B_nQ(a)=
\sum_{r=0}^{n} b_r\frac{(2n-r)!}{(2n)!}
\left.(v_a\cdot\partial_g)^rQ(g)\right|_{g=(a_0,\ldots,a_n,0)},
\quad v_a=(0,a_0,\ldots,a_n).}
\tag{9}
$$

The coefficients of $v_a$ are held fixed during differentiation. Indeed, $Q(G)=Q((a,0)-xv_a)$, so its $x^r$ coefficient has the Taylor factor $(-1)^r/r!$; (8) cancels the sign and gives (9). The input and output coefficient degrees are $n$ and $n+2$. Giving $a_i,g_i$ root weight $i$ makes (9) preserve root weight.

## Global polynomial row presentation

The quadrics $b_0,\ldots,b_n$ define the $n$th jet scheme of the double point. [Bai–Gorsky–Kivinen, Theorem 2.2](https://arxiv.org/html/1805.01593v1#S2) proves that their entire polynomial first-syzygy module is generated by the linear coefficient relations from $A(A^2)'-2A'A^2=0$ and the Koszul relations. This theorem applies over characteristic zero. It supplies the global generation used here; the change of normalization and symmetric descent below are specific to the actual rectangle map.

Define, for $1\le j\le n$,

$$
K_j(F,x)=\sum_{r=0}^{j}(3r-2j)(-1)^r
\binom{2n}{r}a_{j-r}x^r,
\tag{10}
$$

and, for $0\le i<j\le n$,

$$
Z_{ij}(F,x)=(-1)^j\binom{2n}{j}b_i x^j
-(-1)^i\binom{2n}{i}b_j x^i.
\tag{11}
$$

Every polynomial coefficient syzygy of the actual row has the form

$$
\boxed{
P(F,x)=\sum_{j=1}^{n}U_j(F)K_j(F,x)
+\sum_{0\le i<j\le n}V_{ij}(F)Z_{ij}(F,x).}
\tag{12}
$$

For a homogeneous coefficient-degree-$n$ source, one may take

$$
\deg U_j=n-1,\qquad \deg V_{ij}=n-2.
\tag{13}
$$

To verify the translation from the cited theorem, write $P=\sum_r c_rx^r$. Its normalized coefficient vector is $\widetilde c_r=(-1)^rc_r/\binom{2n}{r}$, and (8) says $\sum_r b_r\widetilde c_r=0$. The linear generators become (10), and the Koszul generators become (11). Taking the homogeneous component of a generating expression gives (13). If the source also has root weight $d$, the coefficients can be chosen of root weights $d-j$ and $d-i-j$, respectively.

Thus a hypothetical kernel is parametrized globally without a leading-coefficient or catalecticant denominator. The remaining question is whether a nonzero expression (12) of the stated degrees can also have the symmetric descent form (7). The presentation itself does not answer that intersection question.

## Descended frame and the ideal boundary

On the monic chart, put $S=\mathbb C[g_1,\ldots,g_N]$ and

$$
\mathscr R=S[x]/(x^N+g_1x^{N-1}+\cdots+g_N).
$$

The root-incidence identity is $a_i=\sum_{l=0}^{i}g_lx^{i-l}$, with $g_0=1$. Substituting it into (10) and summing the alternating binomial coefficients gives

$$
\boxed{
K_j=\sum_{l=0}^{j}
2(-1)^{j-l}\binom{2n-1}{j-l}
\frac{(n+1)j-3nl}{2n-1}\,g_lx^{j-l}.}
\tag{14}
$$

For this calculation, use

$$
\sum_{r=0}^{m}(-1)^r\binom{2n}{r}
=(-1)^m\binom{2n-1}{m},\qquad
\sum_{r=0}^{m}r(-1)^r\binom{2n}{r}
=(-1)^m2n\binom{2n-2}{m-1}.
$$

The coefficient of $x^j$ in (14) is a nonzero constant for every $1\le j\le n$. Therefore

$$
1,K_1,\ldots,K_n
\tag{15}
$$

is an $S$-basis of $\mathscr R$. In particular an $S$-linear combination of the $K_j$ cannot be a nonzero descended scalar. The actual coefficients in (12) are polynomials in the quotient coefficients $a_i$, however, and these generally depend on the distinguished root $x$ after descent. This dependence cannot be discarded.

Replacing the row module by its ideal loses essential information. Indeed, on the monic chart the ideal generated by $K_1,\ldots,K_n$ is exactly

$$
\left(a_j-(-1)^j\binom nj x^j:1\le j\le n\right).
\tag{16}
$$

The generators (10) solve successively for $a_j$ with nonzero coefficient $-2j$; the solution is $A(z)=(1-xz)^n$. After descent this is the pure-power locus $G(t)=(t-x)^N$. Its ideal already contains the quadratic

$$
M=n g_1^2-2N g_2=M_N(X).
$$

Yet the actual operator gives

$$
\boxed{
\Psi_pM_N
=\frac{2n^2+n-2}{n(2n-1)}
\left(n p_2(Y)-p_1(Y)^2\right)\ne0.}
\tag{17}
$$

Thus ideal membership supplies a false surrogate for the actual row-module condition, uniformly in $n$.

Ordinary trace on the root cover likewise does not annihilate the row kernel. Newton's identities applied to (14) give

$$
\operatorname{Tr}_{\mathscr R/S}K_1=0,
\qquad
\operatorname{Tr}_{\mathscr R/S}K_2
=2(2n-1)\left(n g_1^2-2N g_2\right).
\tag{18}
$$

A weighted or differential trace could still encode the missing descent, but it must reproduce the actual apolar row rather than ordinary trace.

## General matching coupling

The first-jet argument extends from the one-versus-$(n-1)$ collision to every two-cluster split. This detects full-width families at additional original highest weights, including weight two when $n$ is even.

Let $Q$ be a fixed nonzero homogeneous translation-invariant symmetric polynomial on $N$ variables, of exact width $t\le n$ and degree $e$. Put

$$
s=n-t,\qquad a=s+2,\qquad m=2n-s=n+t.
$$

Choose positive integers $c,d$ with $c+d=n$, and set

$$
q_Q(y)=Q(\underbrace{1,\ldots,1}_{c},
\underbrace{0,\ldots,0}_{d},y).
$$

**Two-cluster multiplier criterion.** If every degree-$m$ Bernstein coefficient of $q_Q$ is nonzero, then

$$
\boxed{\Psi_p\big|_{Q I_{n,s}}\text{ is injective}.}
\tag{19}
$$

**Proof.** For $0\ne I\in I_{n,s}$, put $G=\Psi_pI\ne0$ and $G_r=\Phi_{n,s}^{(r)}I$. The actual covariance gives $G_r=(-1)^r\mathsf f_{Y,a}^rG/(m)_{\underline r}$. Use coordinates

$$
Y_i=u+\xi_i\ (1\le i\le c),\qquad
Y_{c+j}=v+\eta_j\ (1\le j\le d),
\qquad \sum_i\xi_i=\sum_j\eta_j=0.
$$

Select the lexicographically first nonzero transverse bidegree $(j_c,j_d)$ of $G$. Translation invariance and homogeneity make its coefficient

$$
(u-v)^h g(\xi,\eta),\qquad
h=\deg G-j_c-j_d,\qquad g\ne0.
$$

Independent projective raising within the first cluster preserves the transverse filtration. On this leading coefficient it acts by

$$
(1-zu)^{ca-2j_c}
\left(\frac{u}{1-zu}-v\right)^h g
=(1-zu)^{A}(u-v+zuv)^h g,
\quad A=ca-2j_c-h.
$$

This expression must be polynomial in $z$, since raising is nilpotent on the finite polynomial representation. The numerator evaluated at $z=1/u$ is $u^h$, which is not the zero polynomial. Hence $A\ge0$. Raising in the second cluster similarly gives $B=da-2j_d-h\ge0$. Moreover,

$$
A+B=na-2\deg G=2n-s=m.
$$

For simultaneous raising, the leading coefficient is therefore

$$
(1-zu)^A(1-zv)^B(u-v)^h g.
$$

At $v=0$, the leading coefficient of $G_r$ is $(A)_{\underline r}u^{h+r}g/(m)_{\underline r}$. The fixed multiplier has restriction $Q(u^c,0^d,x)=u^e q_Q(x/u)$. All its higher transverse terms strictly raise the chosen bidegree. Consequently the leading coefficient of $\Psi_p(QI)$ is $u^{h+e}g$ times the degree-$m$ Bernstein coefficient of $q_Q$ at index $A$. It is nonzero by hypothesis. This proves (19). The argument uses the full actual output and its moment components throughout. $\square$

Apply this criterion to the matching highest polynomial

$$
M_{N,j}(X)=\sum_{\mathcal M}\prod_{\{u,v\}\in\mathcal M}(X_u-X_v)^2,
\qquad 1\le j\le\left\lfloor\frac n2\right\rfloor,
$$

where $\mathcal M$ runs over matchings with $j$ disjoint pairs. This has exact width two and degree $2j$. For cluster sizes $c,d\ge j$, let

$$
A_j(c,d)=\binom cj\binom dj j!>0.
$$

The literal two-cluster restriction, already counted in [the quadratic-width proof](rectangle-cartan.md), is

$$
M_{N,j}(1^c,0^d,y)
=A_j(c,d)+dA_{j-1}(c,d-1)y^2
+cA_{j-1}(c-1,d)(1-y)^2.
\tag{20}
$$

Its three degree-two Bernstein coefficients are all at least $A_j(c,d)$. Products and degree elevation preserve that strict lower bound multiplicatively. Choose $c=j$, $d=n-j$. For every $1\le k\le\lfloor n/2\rfloor$, criterion (19) gives the full-width theorem

$$
\boxed{
\Psi_p\big|_{M_{N,j}^{\,k}I_{n,n-2k}}
\text{ is injective}
\quad\left(1\le j,k\le\left\lfloor\frac n2\right\rfloor\right).}
\tag{21}
$$

The actual leading scalar is at least

$$
\left(\binom{n-j}{j}j!\right)^k>0.
$$

Every nonzero source in (21) has exact width $n$, original highest weight

$$
\boxed{L_{j,k}=2k(N-2j),}
\tag{22}
$$

and highest multiplicity exactly $m_{n,n-2k}$. The width assertion uses the nonzero quadratic leading coefficient of $M_{N,j}$ and exact width of the invariant. The weight follows from the degree $N(n-2k)/2+2jk$.

For even $n$, taking $j=n/2$, $k=1$ detects the full-width space $M_{n+1,n/2}I_{n,n-2}$ at original highest weight two. Its multiplicity is the literal invariant multiplicity and may be zero; this is not an assertion that the entire original weight-two space has been exhausted.

For each fixed $k$, the $j$ have distinct highest weights and their original source strings are jointly injected. Writing $J=\lfloor n/2\rfloor$, their certified dimension is

$$
\boxed{J\bigl(2k(n-J)+1\bigr)m_{n,n-2k}.}
\tag{23}
$$

Across different $k$, weights in (22) can coincide. At a coincident weight, use the largest certified multiplicity unless a separate image-independence argument is available. The theorem does not add those same-weight families automatically.

## Centered power coupling

The same criterion also detects full-width products with odd-degree highest factors. For $n\ge4$ and $2\le r\le n$, let

$$
C_r(X)=\sum_{i=1}^{N}\left(X_i-\frac{p_1(X)}N\right)^r.
$$

This has degree and exact width $r$. On the one-versus-$(n-1)$ target split its restriction satisfies

$$
N^r C_r(1,0^{n-1},y)
=(n-y)^r+(ny-1)^r+(n-1)(-1)^r(1+y)^r.
$$

Its degree-$r$ Bernstein coefficient at index $j$ is therefore

$$
\boxed{
\beta_j=\frac{(n-1)^j\bigl(n^{r-j}+(-1)^{r-j}\bigr)
+(-1)^r(n-1)2^j}{N^r}.}
\tag{24}
$$

Every $\beta_j$ is strictly positive. For even $r$ both summands in the numerator are positive. For odd $r$, the endpoint $j=0$ has numerator $n^r-n>0$, and $j=r$ has numerator $2(n-1)((n-1)^{r-1}-2^{r-1})>0$. For $1\le j<r$, use $n^{r-j}+(-1)^{r-j}\ge n-1$ to bound the numerator below by $(n-1)((n-1)^j-2^j)>0$.

Degree elevation preserves positivity. The multiplier criterion thus gives

$$
\boxed{\Psi_p\big|_{C_r I_{n,n-r}}\text{ is injective}
\qquad(n\ge4,\ 2\le r\le n).}
\tag{25}
$$

These sources have exact width $n$, original highest weight $r(n-1)$, and multiplicity $m_{n,n-r}$, understood as zero when the invariant parity forbids it. The different $r$ have distinct highest degrees and can be combined among themselves. Even $r$ share their highest weight with a quadratic-power family already in (1), so their multiplicities are not added to that family without a separate independence argument. For a product of centered powers, positivity also persists when the sum of their widths is at most $n$, but this alone does not establish image independence for linear combinations of different multipliers.

## Residue compatibility and the highest block

The [frame continuation](descent-frame.md) gives an exact unrestricted residue equation. For monic $F$ with distinct roots $y_i$, put

$$
\eta(F)=\mathcal L_FF(x),\qquad
h_F(z)=\mathcal L_F\!\left(\frac{F(x)-F(z)}{x-z}\right).
$$

If $f_Q(F,x)=Q((t-x)F)$ and $c_n=[x^n]f_Q$, then

$$
\boxed{
\mathcal B_nQ(F)=c_n\eta(F)
+\sum_{i=1}^{n}\frac{h_F(y_i)}{F'(y_i)}
Q((t-y_i)F).}
\tag{26}
$$

The values in the sum are on binary forms with a double root. The formula follows by interpolation of $f_Q-c_nF$, whose degree is less than $n$. The boundary factor is generically nonzero: at the symbolic specialization $F=t^n-1$, it equals $2(-1)^{n+1}/\binom{2n}{n}-1\ne0$. Thus (26) retains a necessary coefficient-hyperplane term and does not reduce to an ordinary trace. The cited note gives its polynomial remainder version through collisions and the equivalent reconstruction equation for values at an additional root.

There is also an exact leading-block restriction. Write a homogeneous highest coefficient polynomial as

$$
Q=\sum_{k,l\ge0}g_n^kg_N^lQ_{k,l}(g_0,\ldots,g_{n-1}),
\qquad \nu=\max\{k+l:Q_{k,l}\ne0\},
$$

and set $q_k=Q_{k,\nu-k}$. The fixed operator identity from the cited note is

$$
[a_n^{\nu+1}]\mathcal B_nQ
=\frac{2a_0}{\binom{2n}{n}}
q_0(0,a_0,\ldots,a_{n-2}).
\tag{27}
$$

Hence a killed source satisfies $g_0\mid q_0$. Highest-vector covariance also couples this whole top block. Define

$$
\mathsf e_{\mathrm{low}}
=-\sum_{j=1}^{n-1}(N-j+1)g_{j-1}\partial_{g_j}.
$$

The part of total translation preserving the $(g_n,g_N)$ block degree is $\mathsf e_{\mathrm{low}}-g_n\partial_{g_N}$; the remaining term $-2g_{n-1}\partial_{g_n}$ lowers it. Comparing coefficients in the highest block therefore gives

$$
\boxed{
\mathsf e_{\mathrm{low}}q_0=0,\qquad
\mathsf e_{\mathrm{low}}q_k=(\nu-k+1)q_{k-1}quad(1\le k\le\nu).}
\tag{28}
$$

Equivalently,

$$
q_k=\frac{\mathsf e_{\mathrm{low}}^{\nu-k}}{(\nu-k)!}q_\nu,
\qquad
\mathsf e_{\mathrm{low}}^{\nu+1}q_\nu=0,
\qquad
g_0\mid\mathsf e_{\mathrm{low}}^\nu q_\nu.
\tag{29}
$$

These are necessary conditions on the actual top block. They do not imply $g_0\mid Q$: the coefficient $[a_n^\nu]\mathcal B_nQ$ also receives the next source block through $b_n$, and the lowering term in the translation equation couples the same blocks. A degree-descent proof must retain both corrections. Equations (12), (26), and (29) specify the remaining module intersection without treating a projection of its equations as the complete system.

## Continuation boundary

The completed gain is the full-width matching family (21), the centered-power family (25), their exact multiplicities and safe string combinations, and the global polynomial presentation (12)–(13) of every possible row syzygy. The unrestricted remainder is also constrained by the exact residue equation (26) and highest-block chain (29). The decisive statement remains the zero intersection between symmetric coefficient descent (7) and the specified row module. The ideal and ordinary-trace relaxations fail by (17)–(18). Neither the new family nor the global presentation proves arbitrary Cartan injectivity, the full projected-power determinant, or RC.
