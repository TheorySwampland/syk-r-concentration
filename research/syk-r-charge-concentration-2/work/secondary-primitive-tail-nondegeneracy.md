# Nondegeneracy on a primitive source tail

Date: 2026-10-25. Author: Lacia.

## Status

This note proves that every pair of highest primitive source vectors has a nonzero actual quadratic coefficient pairing. Consequently, for every nonzero source in the full primitive source quotient, its radical equations are linearly independent as quadratic polynomials in the primitive coefficient. Combining this structural statement with the invariant rank and complete-intersection argument of [secondary-bottom-gram-nondegeneracy.md](secondary-bottom-gram-nondegeneracy.md) proves generic nondegeneracy on the bottom $s$ primitive source blocks when $p\ge14s+5$.

The nondegeneracy statement concerns the restriction to those blocks. It does not assert nondegeneracy on the full source quotient, or exclude an additional radical with a component outside the selected blocks. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Source and coefficient

Keep the notation of the [symplectic block law](secondary-symplectic-block-law.md):

$$
q=2p+5,\qquad \dim W=N=6p+12=2n,\qquad n=3p+6,
\qquad H=L^p,
$$

where $L$ is multiplication by the fixed symplectic bivector. Write $P^d$ for the primitive exterior representation. Represent the source quotient by

$$
S=\bigoplus_{j=1}^{p}P^{2j+1},
\qquad
\iota_j(u)=L^{p-j}u\in E^{2p+1}/L^pW,
\qquad
S_s=\bigoplus_{j=1}^{s}P^{2j+1}.
\tag{1}
$$

Thus $S_s$ is the bottom $s$ primitive blocks, with $1\le s\le p$. Restrict the coefficient to the actual primitive family

$$
V=P^q,\qquad \theta\in V.
$$

The symmetric quadratic form is

$$
b_\theta(c,c')
=\int_W(\theta c)(L^p)^{-1}(\theta c').
\tag{2}
$$

Every inverse in this note is the literal inverse of
$L^p:E^{2p+6}\longrightarrow E^{4p+6}$. Define the equivariant symmetric bilinear map

$$
\Phi:S\times S\longrightarrow\operatorname{Sym}^2(V^*),
\qquad
\Phi(u,v)(\theta)=b_\theta(\iota u,\iota v).
\tag{3}
$$

## Inverse endpoint coefficient

We first record the scalar used in the actual cross-block computation. For $1\le a\le p$, consider

$$
R_a=\mathbb C[x,y]/(x^{2a+2},y^{p+2}).
$$

There is a unique homogeneous polynomial

$$
g_a(x,y)=\sum_{j=0}^{a+1}g_jx^jy^{a+1-j}
\quad\text{such that}\quad
(x+y)^p g_a=x^{2a+1}y^{p-a}.
\tag{4}
$$

Its $x$-degree-zero coefficient is nonzero:

$$
\boxed{
g_0=A_a
=(-1)^{a+1}\frac{D_{a+1}(p,a-1)}{D_{a+2}(p,a)}\ne0,
\qquad
D_m(p,k)=\prod_{i=0}^{m-1}
\frac{(p+i)!\,i!}{(p-k+i)!\,(k+i)!}.
}
\tag{5}
$$

Indeed, comparing the coefficients of $x^{a+i}y^{p+1-i}$ gives the square matrix

$$
M_{ij}=\binom p{a+i-j},\qquad 0\le i,j\le a+1,
$$

with right side supported in row $a+1$. The binomial convention is zero outside $0,\ldots,p$. The determinant identity

$$
\det\left[\binom p{k+i-j}\right]_{i,j=0}^{m-1}=D_m(p,k)
\qquad(0\le k\le p)
\tag{6}
$$

shows that $M$ is invertible. Its opposite-corner cofactor gives (5).

For an elementary verification of (6), the cases $m=1$, $k=0$, and $k=p$ follow directly. Desnanot–Jacobi condensation gives

$$
D_m(p,k)D_{m-2}(p,k)
=D_{m-1}(p,k)^2-D_{m-1}(p,k-1)D_{m-1}(p,k+1).
$$

The product on the right of (5) satisfies this recurrence: the ratio of the second product term to the first is
$k(p-k)/[(k+m-1)(p-k+m-1)]$. The remaining factor is
$(m-1)(p+m-1)/[(k+m-1)(p-k+m-1)]$, precisely the quotient of successive factors in (5). Induction proves (6), including positivity of every displayed determinant.

## Actual highest cross pairing

**Proposition.** For every pair of odd integers
$3\le r\le t\le2p+1$, let $u_r\in P^r$ and $u_t\in P^t$ be highest-weight vectors for one fixed symplectic Borel subgroup. Then

$$
\boxed{\Phi(u_r,u_t)\ne0.}
\tag{7}
$$

**Proof.** Write

$$
r=2a+1,\qquad t=r+2h,
\qquad \ell=p-a,\qquad \ell'=p-a-h.
$$

Choose a Darboux decomposition $W=F\oplus B\oplus U$, where $F$ consists of $r$ symplectic pairs and $B$ of $2h$ pairs. Use

$$
f=x_1\cdots x_r,\qquad y=y_1\cdots y_r,
\qquad
X=x_{r+1}\cdots x_t,\qquad Y=y_{r+1}\cdots y_t.
$$

The vectors $f,y$ have odd degree; $X,Y$ have even degree. Take

$$
u_r=f,\qquad u_t=fX,
\qquad c_r=L^\ell f,\qquad c_t=L^{\ell'}fX.
\tag{8}
$$

Choose an even primitive form

$$
\beta\in P_U^{q-t}
\quad\text{with}\quad
Q_U(\beta,\beta):=\int_U L_U^{p+1}\beta^2\ne0.
\tag{9}
$$

Such a form exists explicitly: use the sum of the pure $x$ and pure $y$ volume monomials on $q-t$ pairs in $U$. Their even degree makes the square twice their nonzero mixed product. The Lefschetz length of $\beta$ is
$(n-t)-(q-t)=p+1$.

Construct a primitive form on $B\oplus U$ by

$$
\alpha=\sum_{j=0}^{h}c_jL_B^jL_U^{h-j}\beta,
\qquad c_0=1,
\qquad
c_{j+1}=-\frac{(h-j)(p-h+j+2)}{(j+1)(2h-j)}c_j.
\tag{10}
$$

For $h=0$, this means $\alpha=\beta$. For $h>0$, all denominators in (10) are nonzero. The contraction formulas

$$
\Lambda_B L_B^j=j(2h-j+1)L_B^{j-1},
\qquad
\Lambda_U L_U^k\beta=k(p+2-k)L_U^{k-1}\beta
$$

show directly that $\Lambda\alpha=0$. Its degree is $q-r$ and its Lefschetz length in $B\oplus U$ is again $p+1$.

The two actual primitive coefficients are

$$
\theta_1=y\alpha,\qquad \theta_2=yY\beta
\quad\in P_W^q.
\tag{11}
$$

Write the coefficient of their polarization in (2) as $I_1+I_2$, where

$$
I_1=\int(\theta_1c_r)(L^p)^{-1}(\theta_2c_t),
\qquad
I_2=\int(\theta_2c_r)(L^p)^{-1}(\theta_1c_t).
\tag{12}
$$

We compute these two terms using (4), without cancelling a Lefschetz power outside the middle isomorphism.

For $I_1$, self-adjointness permits applying the inverse to $\theta_1c_r$. Set $x=L_F$ and $z=L_{B\oplus U}$. The form $yf$ is a fixed nonzero signed multiple of $x^r/r!$. Thus $\theta_1c_r$ is the same multiple of
$x^rz^{p-a}\alpha/r!$. Its inverse is given by $g_a(x,z)\alpha/r!$, with the same sign. Pairing with $\theta_2c_t$ kills every positive power of $x$, because the latter contains the full $F$ volume. Only the endpoint coefficient $A_a z^{a+1}$ survives.

The other factor also contains the full $B$ volume $XY$. Consequently every positive $L_B$ power vanishes in this final product. Only the $j=0$ term $L_U^h\beta$ of (10) remains, as does only the $L_U^{a+1}$ term of $z^{a+1}$. The surviving $U$ power is
$a+1+h+\ell'=p+1$.

For $I_2$, all $j>0$ terms of (10) already vanish in $\theta_1c_t$, since $L_BX=0$. Therefore

$$
\theta_1c_t=(yf)X L_U^{\ell'+h}\beta
=(yf)X L_U^{\ell}\beta.
\tag{13}
$$

The factor $X$ freezes the $B$ directions. Applying the actual inverse reduces to precisely the same two-variable problem (4) on the $F$ and $U$ Lefschetz strings, so its surviving endpoint coefficient is again $A_a$. Pairing with $\theta_2c_r=(yf)Y L_U^\ell\beta$ leaves the power $a+1+\ell=p+1$ on $U$.

These two surviving products have the same sign. The only extra interchange is between $X$ and $Y$, and both have the even degree $2h$. The two occurrences of the signed $F$ volume contribute its squared sign, and $\alpha,\beta$ are even. If $\kappa_B=\int_BXY\ne0$, with $\kappa_B=1$ for $h=0$, the common value is

$$
\boxed{
I_1=I_2=\frac{\kappa_B A_a}{r!}\,Q_U(\beta,\beta)\ne0.
}
\tag{14}
$$

Hence the coefficient polynomial in (7) has the nonzero polarization $2I_1$. This includes $r=t$, where $h=0$ and the same computation gives the nonzero diagonal coefficient. $\square$

## Independence at every nonzero source

**Theorem.** For every $0\ne u\in S$, the linear map

$$
\boxed{
\Phi_u:S\longrightarrow\operatorname{Sym}^2(V^*),
\qquad v\longmapsto\Phi(u,v),
\quad\text{is injective}.
}
\tag{15}
$$

In particular, if $0\ne u\in S_s$, its $\dim S_s$ radical equations on the restricted form are linearly independent quadrics in the primitive coefficient $\theta$.

First take $u=u_r$ to be a highest vector in one primitive summand. Its line is preserved by a Borel subgroup, so $\ker\Phi_{u_r}$ is a Borel-stable subspace of $S$. If it were nonzero, it would contain a Borel-highest line. The primitive summands in (1) are pairwise nonisomorphic, with distinct highest weights; hence such a line is the highest line of one of the $P^t$. This contradicts (7). Thus every $\Phi_{u_r}$ is injective.

The locus in $\mathbb P(S)$ where $\Phi_u$ fails to be injective is closed and $\operatorname{Sp}(W)$-invariant. Every nonzero projective orbit has a highest line of one primitive summand in its closure. To see this directly, take the summand of largest primitive degree with a nonzero component of $u$, and translate so that this component has a nonzero highest coordinate. A regular dominant one-parameter subgroup has strictly larger weight on its highest line than on every lower-degree primitive summand, and strictly smaller weight on every other weight in that summand. Its projective limit is the chosen highest line. A nonempty rank-deficient locus would therefore contain one of the highest lines already excluded. This proves (15).

The conclusion concerns the independence of the full actual quadratic system for each source. It is stronger than a zero common radical, but it does not alone imply generic nondegeneracy: codimension of those independent quadrics must still be controlled. The rank and dimension argument below supplies that control for the stated primitive tail.

## Exact coefficient filtration

There is a useful refinement of the block law. Let $0\le i\le p$, let $\delta=L^i\vartheta$ be an odd coefficient of degree $q$, and let $\gamma$ be any other coefficient of that degree. On the source subspace represented by $L^{p-i}E^{2i+1}$,

$$
\boxed{
b_{\gamma+\delta}(c,c')=b_\gamma(c,c').
}
\tag{16}
$$

Indeed, write $c=L^{p-i}z$ and $c'=L^{p-i}z'$, with $z,z'$ odd. Then
$\delta c=L^p\vartheta z$ and $\delta c'=L^p\vartheta z'$. Self-adjointness permits taking the actual inverse on these arguments in each mixed term. Their sum is

$$
\int L^{p-i}
\bigl(\gamma z\vartheta z'+\vartheta z\gamma z'\bigr)=0,
\tag{17}
$$

because $\gamma,\vartheta,z$ are odd. The pure $\delta$ term also vanishes, since $\vartheta^2=0$. This proves (16) with arbitrary $\gamma$, including all mixed coefficient terms.

In particular, the restriction to $S_s$ is independent of every coefficient summand $L^iP^{q-2i}$ with $i\ge s$. This includes interactions of such a summand with arbitrary other coefficients; it is stronger than its pure quadratic restriction being zero.

## Controlled next block

The filtration permits a precise sufficient induction step. Suppose one actual coefficient $\gamma$ makes the restriction on $S_i$ nondegenerate. Write

$$
\tau=\dim S_i,\qquad
T=P^{2i+3},\qquad d_T=\dim T,
\qquad V_i=P^{q-2i},\qquad D_i=\dim V_i,
\tag{18}
$$

and assume $i+1\le p$. Add the actual coefficient $tL^i\vartheta$, with $\vartheta\in V_i$. By (16) and the literal radical of the pure $L^i\vartheta$ family, its matrix on $T\oplus S_i$ has the form

$$
\begin{pmatrix}
A_0+tA_1(\vartheta)+t^2A_2(\vartheta)&D_0+tD_1(\vartheta)\\
(D_0+tD_1(\vartheta))^{\mathsf T}&B
\end{pmatrix},
\qquad \det B\ne0.
\tag{19}
$$

Here $A_2$ is the actual pure coefficient form on $T$. The coefficient of $t^2$ in the Schur complement is

$$
\boxed{
G(\vartheta)=A_2(\vartheta)
-D_1(\vartheta)B^{-1}D_1(\vartheta)^{\mathsf T}.
}
\tag{20}
$$

The subtraction in (20) is necessary. Invertibility of $A_2$ alone does not justify the induction.

**Sufficient induction criterion.** If

$$
q-2i\ge2i+3,
\qquad
\boxed{D_i>d_T(d_T+1)(\tau+d_T-1),}
\tag{21}
$$

then some choices of $\vartheta,t$ extend nondegeneracy from $S_i$ to $S_{i+1}$.

To supply the actual structural hypothesis, put $r=2i+3$, $d=q-2i$, and take the highest source $u=x_1\cdots x_r$. Choose
$\vartheta=y_1\cdots y_r\,\alpha$, with $\alpha\in P_U^{d-r}$ even and with nonzero primitive self-pairing. This is possible under $d\ge r$. The product with the source representative is
$L^{p-1}(y_1\cdots y_r)u\alpha$. Its $F$ and $U$ Lefschetz strings have lengths $r$ and $p+r-2$. The same two-variable inverse calculation now has matrix
$[\binom p{1+a-b}]_{a,b=0}^{r-1}$, and endpoint coefficient

$$
\frac{D_{r-1}(p,0)}{D_r(p,1)}
=\binom{p+r-1}{r}^{-1}\ne0.
\tag{22}
$$

The cofactor sign is positive because $r$ is odd. Consequently the highest diagonal value of $A_2$ is the nonzero scalar
$[\int_U L_U^{p+r-2}\alpha^2]/[r!\binom{p+r-1}{r}]$. The Borel-kernel argument used for (15), now on the single irreducible source $T$, proves that the $d_T$ quadrics $A_2(u,-)$ are independent for every $u\ne0$.

Let $\mathcal L_i$ be the invariant image of $\operatorname{Sym}^2T$ in $\operatorname{Sym}^2(V_i^*)$. Its dimension is at most $d_T(d_T+1)/2$. The invariant rank lemma in the [bottom Gram note](secondary-bottom-gram-nondegeneracy.md) gives matrix rank

$$
\operatorname{rank}f\ge\frac{D_i}{\dim\mathcal L_i}
>2(\tau+d_T)-2
\qquad(0\ne f\in\mathcal L_i)
\tag{23}
$$

under (21). For fixed $u,v\in T$, the correction
$D_1(u)B^{-1}D_1(v)^{\mathsf T}$ depends only on the at most $2\tau$ linear forms in the two row vectors, so its quadratic matrix has rank at most $2\tau$. Subtracting it from $A_2(u,v)$ therefore leaves rank greater than $2d_T-2$ whenever $u,v\ne0$. In particular, for fixed nonzero $u$, the resulting $d_T$ quadrics $G(u,-)$ remain independent. The complete-intersection lemma and projective source incidence from the cited note imply that $G(\vartheta)$ is generically nondegenerate. Its determinant is the leading coefficient of the Schur-complement determinant in $t$, so (19) is nondegenerate for some $\vartheta,t$. This proves the criterion.

Condition (21) is a sufficient quantitative step, not an assertion that it holds through the full source. The degree condition also has a real representation-theoretic role: if $q-2i<2i+3$, the coefficient square cannot supply the negative weight twice on every coordinate of the highest source, so this particular highest diagonal test vanishes.

## Uniform tail dimension

Fix $s\ge1$, set $r=2s+1$, and write $\sigma_s=\dim S_s$ and $D=\dim V$. The primitive dimensions telescope:

$$
\boxed{
\sigma_s
=\sum_{j=1}^{s}
\left[\binom N{2j+1}-\binom N{2j-1}\right]
=\binom Nr-N.
}
\tag{24}
$$

**Dimension lemma.** If $p\ge14s+5$, then $D>\sigma_s^3$.

Indeed, the hypothesis is $p\ge7r-2$. It gives

$$
N=6p+12\ge42r,
\qquad
12r\le q=N/3+1\le N/2.
\tag{25}
$$

The primitive coefficient dimension satisfies
$D=\binom Nq(6p+13)/[2(4p+9)]>\frac23\binom Nq$.
Binomial unimodality and the elementary bounds
$(N/k)^k\le\binom Nk<(3N/k)^k$ therefore give

$$
\frac{D}{\binom Nr^3}
>
\frac23
\frac{(N/(12r))^{12r}}{(3N/r)^{3r}}
=
\frac23
\left[\frac{(N/r)^9}{12^{12}\,27}\right]^r
\ge
\frac23
\left[\frac{7^9}{2^{15}3^6}\right]^r.
\tag{26}
$$

For completeness, the lower binomial estimate follows by comparing the factors $(N-j)/(k-j)$ with $N/k$; the upper follows from $k!\ge(k/e)^k$ and $e<3$. The constant in (26) obeys

$$
\frac{7^9}{2^{15}3^6}
=\left(\frac{343}{288}\right)^3
>\left(\frac76\right)^3
>\frac32.
\tag{27}
$$

Since $r=2s+1\ge3$, equations (26)–(27) give
$D>\binom Nr^3>\sigma_s^3$. All primitive degrees and binomial indices used here fit under (25). This proves the dimension lemma uniformly in $s$ and $p$.

## Tail nondegeneracy

**Theorem.** For every $s\ge1$ and $p\ge14s+5$, the restriction of the actual secondary form to $S_s$ is nondegenerate for generic primitive coefficient $\theta\in P^q$. Consequently it is also nondegenerate for generic full coefficient $\eta$ at the fixed symplectic $H=L^p$.

Let $\mathcal L_s$ be the invariant image of $\operatorname{Sym}^2S_s$ in $\operatorname{Sym}^2(V^*)$. The source independence in (15) says that, for every nonzero $u\in S_s$, the radical equations $\Phi(u,-)=0$ span exactly $\sigma_s$ independent quadrics. The invariant quadric-rank lemma from [secondary-bottom-gram-nondegeneracy.md](secondary-bottom-gram-nondegeneracy.md) gives

$$
\operatorname{rank}f
\ge\frac{D}{\dim\mathcal L_s}
\ge\frac{2D}{\sigma_s(\sigma_s+1)}
>\frac{2\sigma_s^2}{\sigma_s+1}
>2\sigma_s-2
\qquad(0\ne f\in\mathcal L_s).
\tag{28}
$$

The strict inequality uses the dimension lemma. Applying the complete-intersection lemma from the same note, the coefficient locus
$\{\theta:b_\theta(\iota u,\iota S_s)=0\}$ has codimension $\sigma_s$ for each nonzero $u$. The radical incidence in $V\times\mathbb P(S_s)$ consequently has dimension at most

$$
(D-\sigma_s)+(\sigma_s-1)=D-1.
\tag{29}
$$

Its projection to $V$ is closed and proper, proving generic nondegeneracy for primitive coefficients. The determinant of the restricted form is a polynomial in the full coefficient $\eta$ and is already nonzero on this primitive subfamily. Its nonvanishing therefore also defines a nonempty open in the full coefficient space.

For $s=1$, the separate bottom-block theorem gives the stronger range $q\ge19$; the present bound supplies one uniform statement for every fixed tail size.

## Scope

The structural independence theorem (15) holds on the full primitive source for all $p$. The dimension estimate used to deduce nondegeneracy is proved here only for $p\ge14s+5$. In particular, it does not apply with $s=p$.

On the open where the selected tail is nondegenerate, it can be eliminated by its actual Schur complement. A radical involving the remaining primitive source blocks is still possible. Neither this tail theorem nor the sufficient next-block criterion establishes full secondary minimality, zero leading $H$-Hilbert rank, or the original RC conclusion.
