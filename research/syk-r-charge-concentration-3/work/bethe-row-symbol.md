# Filtration symbols of the actual Bethe rows

Date: 2026-10-28. Status: general operator and symbol derivations below; independent review is pending. The actual row span is not yet proved to be the entire Bethe algebra. The new results are an all-degree finite normal-order expression, a nonzero explicit leading coefficient for every admissible moment boundary, and separation of the two second root moments in the actual linear span.

The root entry was reread in full. The finite filtered algebra is the one proved in [gaudin-row-closure.md](gaudin-row-closure.md), not a polynomial algebra with only necessary Bethe relations imposed.

## Setup

Fix $p\ge2$, $N=3p-1$, distinct generic sites $a_i$, and use the Boolean algebra $T_N$, primitive projector $\pi_p$, and actual coefficient $h=\pi_p(W^p)$ from [gaudin-mechanism.md](gaudin-mechanism.md). Put

$$
L=\sum_i z_i,\quad W=\sum_i a_i z_i,\quad
F_m=\sum_i a_i^m f_i,\quad H_m=\sum_i a_i^m(1-2N_i).
$$

Thus $F_0=f$, $F_1=f_a$, and $F_2$ is one deletion operator with quadratic weights, not $F_1^2$. Write $c=(-1)^p(2p)!$ for the constant Bethe overlap. The exact reduced Bethe algebra $\mathcal A$ is filtered by degree in the eigenvalue coordinates $U_i$, with

$$
\operatorname{gr}\mathcal A=R
=T_N/(L,W,(T_N)_{\ge p+1}).
$$

In $R$ write $u_i$ for the Boolean generator and $W_m=\sum_i a_i^m u_i$. In particular $W_0=W_1=0$.

For $0\le k\le r\le p-1$ and $|I|=r-k$, define the normalized actual row

$$
\mathcal R_{r,k,I}(t)
=\frac{\langle\pi_p f_I F_1^k L^r h,v(t)\rangle}{c}.
\tag{1}
$$

This is an actual row because

$$
A_h(L^{p-1-r}W^kz_I)
=(-1)^p\frac{(p-1-r)!}{r!}\,
\pi_p f_I F_1^kL^r h.
\tag{2}
$$

The factors in (2) are nonzero. All linear-span conclusions below can therefore be expressed in the original source without altering its degree budget.

## An exact finite normal-order expression

Let $S_s$ be the partial Bethe vector using $s$ roots, represented polynomially in $U$ by

$$
S_s(U;z)=\sum_{|K|=s}\det J_K(U)z_K,
$$

where $J_K$ is the Cauchy matrix in [bethe-row-generating.md](bethe-row-generating.md). Its degree in $U$ is at most $s$, with leading part $\sum_{|K|=s}u_Kz_K$. The exact weighted-lowering formula is

$$
F_1^{p-s}v=(-1)^{p-s}(p-s)!\frac{(2p-s)!}{p!}S_s.
\tag{3}
$$

For formal variables $x,y$, form the following ordered operator polynomial:

$$
\begin{aligned}
\mathcal E_{j,k,I}(x,y)
={}&(L+yH_1-y^2F_2)^j\\
&\cdot(W+xH_1+yH_2-x^2F_1-2xyF_2-y^2F_3)^k\\
&\cdot\prod_{i\in I}
\left(z_i+(x+ya_i)(1-2N_i)-(x+ya_i)^2f_i\right).
\end{aligned}
\tag{4}
$$

The order of the first two factors is part of the formula. The factors indexed by distinct sites in the last product commute.

**Exact expression.** Every row (1) has the polynomial representative

$$
\boxed{
\mathcal R_{r,k,I}=
\sum_{j=0}^r\frac{(-1)^j(r+j)!}{j!(p+1)_j}
\sum_{s=0}^p\frac{(-1)^s(2p-s)!}{(2p)!}
\left([x^{r+j}y^s]\mathcal E_{j,k,I}(x,y)\right)S_s.}
\tag{5}
$$

Each operator on the right has exterior degree $-s$, so its value on $S_s$ is a scalar polynomial in $U$. Equation (5) is evaluated in the exact algebra $\mathcal A$.

To prove it, transpose the operator in (1) to get $\langle h,f^r(W^kz_Iv)\rangle/c$. The primitive projector acting on this second argument is

$$
\pi_p=\sum_{j\ge0}\frac{(-1)^jL^jf^j}{j!(p+1)_j}.
$$

Only $j\le r$ survive, because conjugation of each of the $r$ linear factors in $W^kz_I$ by $e^{xf}$ has degree at most two in $x$. Next conjugate the retained product by $e^{yF_1}$. The spin commutators give exactly (4). Normal ordering $F_1^p$ multiplies its $y^s$ coefficient by $p!/(p-s)!$. Equation (3), followed by division by $c$, reduces that factor to $(-1)^s(2p-s)!/(2p)!$. This proves (5).

In particular (5) is an all-degree symbol algorithm with the original coefficient dependence retained. For $r>p/2$, several projector terms contribute to degree $p$; no single-power extrapolation is valid there.

## A moment boundary theorem

Put $d=2r-k$. Then

$$
\boxed{\deg_U\mathcal R_{r,k,I}\le\min(p,d).}
\tag{6}
$$

If $d\le p$, its degree-$d$ initial class is

$$
\boxed{\operatorname{in}_d\mathcal R_{r,k,I}
=C_{p,r,k}\,W_2^r u_I\quad\text{in }R_d,}
\tag{7}
$$

with an explicit scalar of sign $(-1)^{r+k}$ and nonzero magnitude. The class on the right may itself vanish in $R$; the assertion that the scalar is nonzero is distinct from a multiplication-rank assertion.

Here is a finite positive-sum formula. Sum over integers $b,v\ge0$ such that

$$
m=k-2b-v\ge0,\qquad j=r-b-v\ge0,\qquad
s=2r-2b-v\le p.
$$

Then

$$
\boxed{
C_{p,r,k}=(-1)^{r+k}
\sum_{b,v}
\frac{2^v k!}{b!v!m!}
\frac{(r+j)!}{j!(p+1)_j}
\frac{(2p-s)!}{(2p)!}
(p-s+1)_m(2p-s+1)_m.}
\tag{8}
$$

All summands after removing the displayed sign are positive. The term $b=0,v=k$ has $j=r-k$, $s=d$, $m=0$, so it is present whenever $d\le p$. This proves nonvanishing.

For a proof of the degree bound and coefficient, use the bidegree in $x,y$ in (4). Relative to the maximal $x$ degree $2r$ of the last two factors, a term contributing $x^{r+j}$ has deficit $r-j$. Every $W$ factor other than $-x^2F_1$ uses at least one unit of this deficit. A surviving $F_1$ lowers the partial Bethe degree by one by (3). Reordering it through a degree-zero spin factor can remove one $F_1$, but that spin factor has already lost one total $x,y$ degree; reordering through a multiplication factor uses two such lost degrees. These operations cannot increase the bound $2r-k$. The finite determinant model already bounds the degree by $p$.

Equality at degree $d$ retains only the following terms: $-y^2F_2$ from every first-factor copy, $-x^2f_i$ at each site of $I$, and $xH_1-x^2F_1-2xyF_2$ from the middle factor. Every $H_1$ must be contracted against an $F_1$ that precedes it. A left-over $H_1$, a term involving $H_2$ or $F_3$, or a lost $x$ degree at a site of $I$ lowers the resulting degree further.

At this leading level, $F_2$ may be treated as central: using $[H_1,F_2]=2F_3$ consumes a spin factor without consuming an $F_1$, and belongs to the next filtration layer. The only retained contraction is $[F_1,H_1]=-2F_2$. Normal-ordering the middle factor and taking its part with no $H_1$ on the left therefore gives

$$
x^k\sum_{b\ge0}\frac{k!}{b!(k-2b)!}(xF_2)^b
(-xF_1-2yF_2)^{k-2b}.
\tag{9}
$$

This follows directly from the central-commutator exponential identity, or by induction on $k$. Choosing $v$ copies of $-2yF_2$ leaves $m=k-2b-v$ copies of $F_1$. Matching the $x$ exponent forces $j=r-b-v$, and the $y$ exponent is $s=2r-2b-v$. Equation (3) applied $m$ more times contributes the two rising factorials in (8). The remaining deletion is $f_IF_2^r$ on $S_d$, whose initial scalar is $u_IW_2^r$ in the Boolean quotient. All signs reduce to $(-1)^{r+k}$. This proves (7)--(8), with the spin contractions retained.

## Unweighted leading and subleading layer

For $k=0$ and $2r\le p$, (8) has one term:

$$
\boxed{C_{p,r,0}
=(-1)^r\frac{(2r)!(2p-2r)!}{r!(p+1)_r(2p)!}.}
\tag{10}
$$

For $r\ge1$, $|J|=r$, define scalar determinant polynomials

$$
D_J^{(r)}=f_JF_2^r S_{2r},\qquad
D_J^{(r-1)}=f_JF_2^{r-1}S_{2r-1},\qquad
E_J^{(r-2)}=f_JF_3F_2^{r-2}S_{2r-1}.
$$

The last expression is omitted when $r=1$. Let $s_J=\sum_{i\in J}a_i$ and $S=\sum_i a_i$. Then the full next-layer representative is

$$
\boxed{
\begin{aligned}
\mathcal R_{r,0,J}\equiv C_{p,r,0}\bigl[D_J^{(r)}
&+(2p-2r+1)(rS-(p+r)s_J)D_J^{(r-1)}\\
&-r(r-1)(2p-2r+1)E_J^{(r-2)}\,\bigr]
\pmod{F_{2r-2}\mathcal A}.
\end{aligned}}
\tag{11}
$$

Indeed only projector terms $j=r,r-1$ can contribute. At $j=r$, the two maximal $y$ coefficients of $(L+yH_1-y^2F_2)^r$ are

$$
(-1)^rF_2^r,\qquad
(-1)^{r-1}\bigl(rH_1F_2^{r-1}-r(r-1)F_3F_2^{r-2}\bigr).
$$

The first gives the degree-$2r$ determinant term; the second gives the $S$ and $F_3$ terms in (11). At $j=r-1$, the unique highest term is obtained by choosing one factor $(1-2N_i)$ instead of $f_i$ in the global-lowering expansion. Its weighted contraction supplies $-(p+r)s_J$ after simplifying the factorial ratio. All other terms have degree at most $2r-2$.

To make (11) entirely polynomial, for example,

$$
D_J^{(r)}=r!\sum_{\substack{K\cap J=\varnothing\\|K|=r}}
\left(\prod_{i\in K}a_i^2\right)\det J_{J\cup K}(U).
$$

The first subleading term of any determinant is

$$
\det J_K(U)=u_K+
\sum_{i\in K}\left(\sum_{j\in K\setminus\{i\}}\frac1{a_i-a_j}\right)u_{K\setminus\{i\}}
\pmod{\text{degree }|K|-2}.
$$

Thus (11) retains both the Cauchy correction and the new cubic moment direction.

When $|I|=r-1$, multiplying the input by one $W$ and using the exact $F_1S_s$ recurrence gives the simpler boundary symbol

$$
\operatorname{in}_{2r-1}\sum_{j\notin I}a_j\mathcal R_{r,0,I\cup\{j\}}
=-C_{p,r,0}(2p-r+1)(2p-2r+1)W_2^ru_I,
\tag{12}
$$

in the range $2r\le p$. This agrees with (8) at $k=1$. For $r=1$, it is the known row $S-2T_1$, with initial class $2W_2/(p+1)$.

## Separation of the second root moment

The symbol calculation also exposes a concrete linear-span improvement. Let $T_m=\sum_\alpha t_\alpha^m$ and $S_m=\sum_i a_i^m$. The preceding batch proves that $1$, $T_1$, and

$$
G=2T_1^2+(p-1)T_2
$$

are actual row functions for $p\ge3$. The [first-row formula](bethe-span-bridge.md) gives another actual row $\rho_2=\sum_i a_i^2\langle X_i h,v\rangle/c$, where $X_i=\pi_pN_i|_{P_p}$. With $D_p=2p(p+1)(2p-1)$, direct substitution yields

$$
\boxed{
D_p\rho_2=(-p^2+4p+1)T_1^2
+2p(p-1)(p+2)T_2
+2p(p-1)S_1T_1+2p^3S_2-p^2S_1^2.}
\tag{13}
$$

To obtain (13), use $\sum_i a_i^2U_i=-(p+1)T_1-pS_1$ and

$$
\sum_i a_i^3U_i=T_1^2-S_1T_1-(p+2)T_2-pS_2.
$$

The determinant of the two coefficient rows in $T_1^2,T_2$ is

$$
\det\begin{pmatrix}-p^2+4p+1&2p(p-1)(p+2)\\2&p-1\end{pmatrix}
=-(p-1)(5p-1)(p+1)\ne0.
$$

Subtracting the already available constant and $T_1$ terms and solving this two-by-two system proves

$$
\boxed{T_1^2,\quad T_2,\quad \sum_i a_i^3U_i
\ \text{each lie in the actual row linear span for }p\ge3.}
\tag{14}
$$

No multiplication-closure assumption is used in this separation.

## Rank boundary

The first overlapping heads can now be resolved completely on a larger actual source.

**Second source theorem.** For every $p\ge6$, on a nonempty generic site open,

$$
\boxed{A_h\big|_{L^{p-3}(T_N)_2}\text{ is injective}.}
\tag{15}
$$

This specified source has dimension $\binom N2$. It is not added to overlapping previously certified rank counts.

To prove it, choose complements $S_1,S_2$ representing $R_1,R_2$ in $T_1,T_2$. The two linear forms $L,W$ have the required degree-one and degree-two injection properties on the open defining $R$, so

$$
(T_N)_2=S_2\oplus W S_1\oplus L(T_N)_1\oplus\mathbb C W^2.
\tag{16}
$$

The four summands have dimensions $\dim R_2,\dim R_1,N,1$, whose sum is $\binom N2$. The [moment-direction theorem](moment-direction-rank.md) makes multiplication by $W_2$ injective on $T_N/(L,W)$ through target degree four when $N\ge15$. Here $p\ge6$ gives $N\ge17$; intersect the finitely many relevant generic opens.

For $S_2$, equation (10) at $r=2$ gives an injective degree-four head $C_{p,2,0}W_2^2R_2$. For $W S_1$, equation (12) gives an injective degree-three head proportional to $W_2^2R_1$. These layers cannot cancel against the last two summands of (16), whose actual rows have degree at most two. Thus a putative relation reduces to $L(T_N)_1\oplus\mathbb CW^2$.

Let $\mathcal V_1$ be the actual first-row span. Its previously proved triangular description gives

$$
\mathcal V_1\cap F_1\mathcal A=\operatorname{span}(1,T_1).
\tag{17}
$$

The second-row identity in [gaudin-mechanism.md](gaudin-mechanism.md) expresses the row of $L^{p-3}W^2$ as a nonzero multiple of $G=2T_1^2+(p-1)T_2$ plus $\mathcal V_1$. It remains to prove $G\notin\mathcal V_1$.

Let $\rho_2$ be the first-row function in (13). The degree-two initial forms of $G$ and $\rho_2$ cancel in

$$
G-\frac{6p(2p-1)}{p+2}\rho_2.
$$

Using (13), its degree-one term modulo $\operatorname{span}(1,T_1)$ is

$$
\frac{(p-1)(5p-1)}{(p+1)(p+2)}W_3.
$$

The coefficient is nonzero. At distinct sites, $1,a,a^2,a^3$ are linearly independent, so $W_3$ is independent of $W_2$ in $R_1=T_1/\langle L,W\rangle$. Equation (17) therefore excludes $G\in\mathcal V_1$. The last summand of (16) adds one independent row, completing the proof of (15).

Equations (7)--(12) identify the actual symbols to which moment-direction rank theorems may be applied. They do not make different leading images independent. For example, the head of the $W^2$ row can coincide with the head of a first-row combination weighted by $a_i^2$; equation (13) supplies the next comparison needed in this particular case.

For unweighted rows above $r=p/2$, the degree-$p$ part of (5) must be retained in full. It has contributions from multiple projector terms and includes moment directions beyond $W_2$. The known rational-Vandermonde source is annihilated by $f_{a^j}$ for $j\le p-1$ but has nonzero actual image, which already forbids treating every high-row head as a multiple of $W_2$.

The remaining full-rank task is simultaneous triangularity after all overlaps and the subsequent corrected symbols have been removed. The exact representatives (5), the positive coefficients (8), and the subleading expression (11) supply concrete data for that task; they do not establish its conclusion. Universal RC remains unresolved. The only symbolic check made here was an indeterminate-$p$ simplification of the $r=k=2$ coefficient against the already displayed second-row identity; no finite exterior instance was assembled.
