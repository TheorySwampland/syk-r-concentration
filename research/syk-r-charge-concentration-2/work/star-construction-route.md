# Two coefficient blocks give a linear odd-star range

Date: 2026-10-20. Author: Lacia.

Status: new complete deduction within this exploration, awaiting independent review. The proof below replaces the quadratic support-dimension restriction in the [averaged matching argument](averaged-matching-star-range.md). It supplies a coefficient with actual next-degree exactness in every sufficiently large linear coefficient subspace, using two lower-degree injection blocks. It does not construct the separate wall coefficient needed to prove a new RC parameter.

The subsequent [scaled extension](scaled-star-propagation.md) preserves the range $q\ge3r$ in every larger ambient dimension and gives a conditional cumulative propagation formula. The later [unified monomial proof](unified-star-route.md) gives the stronger full binomial action bound in every such dimension and allows either star parity, without requiring an auxiliary exact coefficient. The two-block exact-coefficient construction below remains valid.

## Result

Let $r\ge3$ and $q$ be odd and suppose

\[
q\ge3r.
\tag{1}
\]

Set

\[
u=2q+r+3,
\qquad R=\binom{q+r+2}{r}.
\tag{2}
\]

Every linear subspace $K\subset\Lambda^r\mathbb C^u$ with $\operatorname{codim}K<R$ contains an actual coefficient $\omega$ satisfying

\[
H_\omega^{r+1}=0.
\tag{3}
\]

Consequently the primary and secondary action bounds in the [higher-star theorem](higher-star-route.md) hold at their respective walls under (1) alone:

\[
\begin{aligned}
n=3q+2:\quad
&\operatorname{codim}\{\gamma\in\Lambda^{q-1}W:
    \alpha\gamma\in\beta\Lambda^qW\}\ge R,\\
n=3q+1:\quad
&\operatorname{codim}\{\epsilon\in\Lambda^{q-2}W:
    \epsilon\alpha\in\beta\Lambda^{q-1}W\}\ge R.
\end{aligned}
\tag{4}
\]

Each statement holds on a nonempty full coefficient open chosen before $\alpha$, for every $\alpha\in\Lambda^{q+1}W\setminus\beta W$. The bound does not require $\alpha$ to be a cycle. The previous additional restriction $q\ge\lceil(r^2+r-3)/2\rceil$ is removed. Thus the available odd star degree grows linearly with $q$, up to the largest odd $r\le q/3$.

## Injection inside an arbitrary coefficient subspace

Let $V$ have dimension $v$, and let $1\le j<r$. Write

\[
D=\binom vr,
\qquad A_j=\binom vj,
\qquad M_j=\binom{v-j}{r},
\qquad \Delta_j=M_j-A_j+1.
\tag{5}
\]

If $\Delta_j>0$ and a linear subspace $L\subset\Lambda^rV$ has codimension $c_j<\Delta_j$, then $L$ contains a coefficient whose multiplication on $\Lambda^jV$ is injective.

For any nonzero $a\in\Lambda^jV$, multiplication

\[
a:\Lambda^rV\longrightarrow\Lambda^{r+j}V
\]

has rank at least $M_j$. Choose one nonzero coefficient of $a$ supported on $j$ basis vectors. Restrict the inputs to the complementary basis vectors and project outputs to terms containing those $j$ vectors. The resulting map is a nonzero scalar times the identity on $\Lambda^r\mathbb C^{v-j}$. Restricting the full multiplication map to $L$ reduces rank by at most $c_j$.

Therefore the incidence of pairs $(\omega,[a])\in L\times\mathbb P(\Lambda^jV)$ satisfying $\omega a=0$ has dimension at most

\[
\dim L-M_j+c_j+(A_j-1)<\dim L.
\tag{6}
\]

Its projection to $L$ is closed because the projective factor is proper. A coefficient outside the projection is injective in degree $j$.

Such a coefficient is injective in every degree $0\le e\le j$. If a nonzero degree-$e$ form were killed, multiplying it by a suitable degree-$(j-e)$ monomial would give a nonzero degree-$j$ form killed by the same coefficient. Since $j<r$, these degrees have no incoming boundaries; hence their actual cohomology vanishes.

This argument uses only an elementary rank bound and projective incidence. It does not assume generic matrix entries or invoke the stronger inherited multiplication-rank-stratum estimate.

## A partition of a dense monomial space

Degenerate $K$ diagonally to a monomial subspace $K_0$, preserving its dimension, exactly as in the higher-star proof. Let $c=\operatorname{codim}K$. There are precisely $c$ missing degree-$r$ basis monomials.

Write

\[
s=\frac{r+1}{2},
\qquad v=q+s+1,
\qquad u=2v.
\tag{7}
\]

First suppose $q\ge3r+1$. Since $q,r$ are odd, this implies $q\ge3r+2=6s-1$, so

\[
v\ge7s.
\tag{8}
\]

Choose uniformly a partition of the $2v$ basis vectors into two labeled sets of size $v$. Let $V_1,V_2$ be their spans. Define

\[
L_i=K_0\cap\Lambda^rV_i,
\qquad c_i=\operatorname{codim}_{\Lambda^rV_i}L_i.
\]

For either block, the expected number of missing monomials is

\[
\mathbb E c_i=c\,\frac{\binom vr}{\binom{2v}{r}}.
\tag{9}
\]

No independence between the two counts is needed. If

\[
\frac{c\binom vr}{\binom{2v}{r}}
\left(\frac1{\Delta_{s-1}}+\frac1{\Delta_s}\right)<1,
\tag{10}
\]

then some partition has $c_1/\Delta_{s-1}+c_2/\Delta_s<1$. Both summands are nonnegative, so $c_1<\Delta_{s-1}$ and $c_2<\Delta_s$. The preceding incidence lemma produces coefficients

\[
\omega_1\in L_1,
\qquad \omega_2\in L_2
\]

whose cohomology vanishes through degrees $s-1$ and $s$, respectively. The blocks are disjoint and $r$ is odd, so multiplication by

\[
\omega_0=\omega_1+\omega_2\in K_0
\]

is the signed tensor-product differential. Künneth places its first possible cohomology in degree

\[
s+(s+1)=2s+1=r+2.
\tag{11}
\]

Thus $H_{\omega_0}^{r+1}=0$, including the incoming image $\omega_0\mathbb C^{2v}$.

Exactness in this fixed degree is open in the coefficient space: its cohomology dimension is the exterior dimension minus the rank sum of its incoming and outgoing maps. Lift $\omega_0$ to a regular section of the flat diagonal family of subspaces degenerating $K$ to $K_0$. Exactness holds for some nonzero parameter; that fiber is a diagonal transform of $K$. Transporting the lifted coefficient back proves (3), provided (10) holds.

## Uniform inequality

The binomial in (2) is $R=\binom{v+s}{r}$. Put

\[
\delta=\frac{R}{\binom{2v}{r}}.
\]

The key ratio has the product expression

\[
\delta\frac{D}{M_s}
=\prod_{i=0}^{r-1}
\frac{(v+s-i)(v-i)}{(2v-i)(v-s-i)}
\le\left(\frac23\right)^r.
\tag{12}
\]

Indeed twice a denominator minus three times its numerator is

\[
2(2v-i)(v-s-i)-3(v+s-i)(v-i)
=v(v-7s)+i(5s-i)\ge0.
\tag{13}
\]

Here $v\ge7s$ and $0\le i\le r-1=2s-2$. Also $M_{s-1}\ge M_s$, so (12) bounds $\delta D/M_{s-1}$ as well.

We next show

\[
M_s\ge2A_s,
\qquad M_{s-1}\ge4A_{s-1}.
\tag{14}
\]

For $s\ge3$, use the exact factorization

\[
\frac{M_s}{A_s}
=\frac{\binom{v-s}s}{\binom vs}
 \frac{\binom{v-2s}{s-1}}{\binom{2s-1}{s-1}}
\ge\left(\frac56\right)^s
   \left(\frac52\right)^{s-1}
=\frac25\left(\frac{25}{12}\right)^s>2.
\tag{15}
\]

For the first factor, each product ratio is at least $(v-2s+1)/(v-s+1)>5/6$. For the second, each product ratio is at least $(v-2s)/(2s-1)>5/2$. Both comparisons use $v\ge7s$.

When $s=2$, directly

\[
\frac{M_2}{A_2}
=\frac{v-4}{3}\left(1-\frac2v\right)
 \left(1-\frac2{v-1}\right),
\]

which increases for $v\ge14$ and equals $220/91>2$ at $v=14$. This proves the first inequality in (14) in all cases. Since

\[
\frac{A_s}{A_{s-1}}=\frac{v-s+1}{s}>6,
\qquad M_{s-1}\ge M_s,
\]

the second inequality in (14) follows, with room to spare.

Equations (5), (12), and (14) now give

\[
\begin{aligned}
\delta D\left(\frac1{\Delta_{s-1}}+\frac1{\Delta_s}\right)
&<\frac43\delta\frac{D}{M_{s-1}}
  +2\delta\frac{D}{M_s}\\
&\le\frac{10}{3}\left(\frac23\right)^r
\le\frac{80}{81}<1.
\end{aligned}
\tag{16}
\]

The strict first inequality uses the $+1$ in $\Delta_j$. As $c<R$, this proves (10) and completes the arbitrary-subspace exactness theorem when $q\ge3r+1$.

## The endpoint $q=3r$

The remaining endpoint has $v=7s-2$. The same partition criterion holds there.

First let $s\ge3$, or equivalently $r\ge5$. More generally for $v\ge7s-2$, each factor in (12) is at most

\[
\frac{v+s}{2(v-s)}\le\frac{4s-1}{6s-2}\le\frac{11}{16}.
\tag{17}
\]

To verify the first inequality, the cross-multiplied difference is

\[
\begin{aligned}
&(v+s)(2v-i)(v-s-i)
-2(v-s)(v+s-i)(v-i)\\
&\qquad=i\{v^2-4vs-s^2-(v-3s)i\}\ge0.
\end{aligned}
\tag{18}
\]

For $0\le i\le2s-2$, the brace is bounded below by $(v-s)(v-5s)+2(v-3s)>0$. The last bound in (17) follows because $(4s-1)/(6s-2)$ decreases with $s\ge3$.

The factorization in (15) now gives the slightly weaker, still sufficient estimate

\[
\frac{M_s}{A_s}
\ge\left(\frac45\right)^s\left(\frac52\right)^{s-1}
=\frac25\,2^s>2.
\tag{19}
\]

Indeed the first factor has each ratio at least $(5s-1)/(6s-1)>4/5$, and the second at least $(5s-2)/(2s-1)>5/2$. Also $A_s/A_{s-1}>2$, so $M_{s-1}\ge4A_{s-1}$. The expected weighted deficit therefore satisfies

\[
\delta D\left(\frac1{\Delta_{s-1}}+\frac1{\Delta_s}\right)
<\frac{10}{3}\left(\frac{11}{16}\right)^r
\le\frac{10}{3}\left(\frac{11}{16}\right)^5<1.
\tag{20}
\]

The only remaining case is $(r,q)=(3,9)$, with $s=2$ and $v=12$. Its exact data are

\[
R=364,\quad D=220,\quad\binom{2v}{r}=2024,
\quad\Delta_1=154,\quad\Delta_2=55.
\]

Hence the left side of (10), even with $c$ replaced by $R$, is

\[
\frac{364\cdot220}{2024}
\left(\frac1{154}+\frac1{55}\right)
=\frac{247}{253}<1.
\tag{21}
\]

This establishes the arbitrary-subspace exactness theorem throughout (1).

## Consequence for reconstruction

For $q\ge3r+1$, the [averaged-matching note](averaged-matching-star-range.md) already checks all remaining requirements: the second-product incidence bound, injection in degree $2r+1$ on the fixed quotient, the primary and secondary support extension, and the final rank of a nonzero corrected quotient form. Only the existence of an exact coefficient in $K$ used the quadratic condition. Substituting (3) proves (4) in that range.

At $q=3r$, the fixed-quotient injection can be taken one dimension below the seed used in that note. The [inherited full RC theorem through $3q+2$](upstream-synthesis.md) supplies a coefficient injecting in degree $j=2r+1$ on

\[
n_0=q+2j+1=q+4r+3.
\tag{22}
\]

Here $j<q$, $n_0\le3q+2$, and $n_0$ is even. The degree $j$ lies strictly below its allowed window, since $2j-n_0=-q-1$. Thus its required cohomology is zero, with no incoming space in this degree. The projection dimension $u=2q+r+3$ equals $n_0$ when $q=3r$, so this supplies the literal compatibility injection on a general support quotient. This uses the established full RC range, not the unproved next wall.

All other extension requirements also hold at this endpoint. The primary support dimension is $k=q-1-r=2r-1\ge5$, so the bad-support locus has codimension at least two; the secondary support dimension is $q-2-r=2r-2\ge4$. The second-product estimate in the averaged-matching note needs only $q-r\ge2$, which is satisfied. The pole-removal bound and final quotient rank comparison do not change. Consequently (4) holds for all (1).

For each fixed $q$, the finitely many applicable odd-star full coefficient opens can be intersected before choosing $\alpha$. The largest admissible odd $r$ gives the strongest displayed binomial bound.

| Odd star degree $r$ | First odd $q$ under (1) | Quotient dimension $u$ | Primary and secondary bound $R$ | Sufficient raw wall corank |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 9 | 24 | 364 | 393 |
| 5 | 15 | 38 | 26,334 | 26,381 |
| 7 | 21 | 52 | 2,035,800 | 2,035,865 |
| 9 | 27 | 66 | 163,011,640 | 163,011,723 |
| 11 | 33 | 80 | 13,340,783,196 | 13,340,783,297 |
| 13 | 39 | 94 | 1,108,176,102,180 | 1,108,176,102,299 |
| 15 | 45 | 108 | 93,052,749,919,920 | 93,052,749,920,057 |

These entries are direct integer binomial evaluations. They enlarge the permitted residual cohomology of a future wall witness. They do not estimate the actual residual cohomology of any proposed witness.

The conclusion still does not prove full RC or any new unconditional parameter in the existing coverage table. The remaining construction requirement is an actual coefficient on $3q+2$ variables with raw degree-$(q+1)$ multiplication corank at most $(3q+2)+R$, or an actual primary pair with common kernel dimension at most $R$ on the even seed. The present two-block coefficient is a reconstruction tool of degree $r$ on the quotient; it is not that degree-$q$ physical wall witness.
