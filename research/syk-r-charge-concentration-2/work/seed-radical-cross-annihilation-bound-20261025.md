# Cross-annihilation and shadow bound for the seed radical

Date: 2026-10-25. Author: Lacia research team. Status: direct theoretical deduction using verified primary sources, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The common-radical bounds below hold on the accepted full-coefficient seed open. Their incidence consequence applies at the generic pairs specified in the incidence-tangent note.

## Setup

Let $q\ge3$ be odd, $N=3q+1$, $p=q+1$, and $E=\Lambda V$ with $\dim V=N$. Write

\[
M=\binom Nq,
\qquad L=\binom Np=\frac{2q+1}{q+1}M,
\qquad A=\binom{N-1}{p-1}=\binom{3q}{q}.
\]

The accepted lower gap gives $\ker(\beta:E_q\to E_{2q})=\mathbb C\beta$. Top-wedge duality therefore gives the same rank $M-1$ for $\beta:E_p\to E_{2q+1}$. Thus the full degree-$p$ cycle space has the known dimension

\[
Z=K_\beta^p,
\qquad
H_0=\dim Z=L-M+1=\frac q{q+1}M+1.
\tag{1}
\]

The raw common radical and its cohomological quotient are

\[
\mathcal R_\beta=\{a\in Z:aZ=0\},
\qquad
R_\beta=\mathcal R_\beta/(\beta V),
\qquad
d=\dim\mathcal R_\beta.
\]

Two actual exterior relations will be used:

\[
\mathcal R_\beta Z=0,
\qquad
\mathcal R_\beta E_{q-1}\subseteq\beta E_q,
\qquad \dim\beta E_q=M-1.
\tag{2}
\]

The second relation is the common-multiplier characterization of the raw radical. In particular, the full multiplier shadow, not just one chosen multiplier image, has dimension at most $M-1$.

## Cross-annihilation product bound

Scott and Wilmer, [*Combinatorics in the exterior algebra and the Bollobás Two Families Theorem*, Theorem 2.4](https://people.maths.ox.ac.uk/scott/Papers/twofamilies.pdf), prove

\[
\dim U\,\dim W
\le\binom{N-1}{r-1}\binom{N-1}{s-1}
\tag{3}
\]

for cross-annihilating subspaces $U\subseteq\Lambda^rV$, $W\subseteq\Lambda^sV$ with $r,s\le N/2$. Their introduction explicitly states that the arguments extend from the real numbers to characteristic zero.

For completeness, the required complex case follows directly by a joint diagonal degeneration. The condition $UW=0$ is closed on the product of the two Grassmannians. A diagonal one-parameter subgroup with distinct subset weights therefore degenerates $(U,W)$ to monomial subspaces of the same dimensions that still cross-annihilate. Their real monomial spans have the same dimensions and cross-annihilate over $\mathbb R$, so the stated real theorem applies. This proves (3) over $\mathbb C$ without treating complex dimensions as real dimensions.

Apply (3) to $U=\mathcal R_\beta$, $W=Z$, $r=s=p$. Since $p\le N/2$,

\[
\boxed{\qquad
d\le\frac{A^2}{H_0},
\qquad
\dim R_\beta\le\frac{A^2}{H_0}-N.
\qquad}
\tag{4}
\]

The bound uses cross-annihilation with the full cycle space, rather than only self-annihilation of the radical. Its asymptotic consequence is $\limsup d/M\le4/9$.

## Multiplier-shadow bound

Define the unique real $x_q>p-1$ by

\[
\binom{x_q}{p}=M-1,
\qquad
B_q=\binom{x_q}{2q},
\tag{5}
\]

where real binomial coefficients mean the usual falling-factorial polynomials. Then the stronger shadow estimate is

\[
\boxed{\qquad
d\le B_q,
\qquad
\dim R_\beta\le B_q-(3q+1).
\qquad}
\tag{6}
\]

To prove (6), put $S=\mathcal R_\beta E_{q-1}$. Simultaneously degenerate the pair $(\mathcal R_\beta,S)$ to monomial subspaces $(U_0,S_0)$ of the same dimensions. The closed incidence relation in (2) gives

\[
U_0E_{q-1}\subseteq S_0,
\qquad \dim S_0\le M-1.
\tag{7}
\]

Let $\mathcal F\subseteq\binom{[N]}p$ be the monomial support of $U_0$. Its size is $d$. The monomial support of $U_0E_{q-1}$ is the family of $2q$-sets containing some member of $\mathcal F$. On taking set complements, this is the degree-$p$ lower shadow of the $2q$-uniform family

\[
\mathcal F^c=\{[N]\setminus F:F\in\mathcal F\}.
\]

Write $d=\binom{x}{2q}$ with $x\ge2q$. The iterated Lovász form of the Kruskal–Katona theorem gives

\[
\dim(U_0E_{q-1})
=|\partial_p\mathcal F^c|
\ge\binom{x}{p}.
\tag{8}
\]

A primary proof of the Lovász bound and its iterated shadow formulation is given by Keevash, [*Shadows and intersections: stability and new proofs*, Theorem 1 and the introduction](https://arxiv.org/pdf/0806.2023). The one-step bound can be iterated because the real-binomial functions are increasing in their upper argument on the relevant range.

Combining (7)–(8) with (5) gives $\binom{x}{p}\le\binom{x_q}{p}$, hence $x\le x_q$ and $d\le\binom{x_q}{2q}$. This proves (6). The degeneration concerns the radical and its multiplier shadow; no factorlessness condition or annihilator reconstruction is needed.

## Parameter range

For every $q\ge3$,

\[
N-2<x_q<N-1.
\tag{9}
\]

Indeed,

\[
\frac{\binom{N-2}{p}}M
=\frac{2(4q^2-1)}{3(q+1)(3q+1)}<\frac89,
\qquad
\frac{\binom{N-1}{p}}M
=\frac{2q(2q+1)}{(q+1)(3q+1)}>1.
\tag{10}
\]

The second inequality is equivalent to $q^2-2q-1>0$. Since $M\ge N>9$, the first gives $\binom{N-2}{p}<M-1$. Monotonicity proves (9). In particular $x_q>2q$, as required when evaluating $B_q$.

Let

\[
c_* =\frac{\log2}{\log(3/2)},
\qquad
\tau=2\,3^{-c_*}=2^{-c_*}
=\exp\!\left(-\frac{(\log2)^2}{\log(3/2)}\right).
\tag{11}
\]

Then

\[
N-x_q\longrightarrow c_*,
\qquad
\frac{B_q}{M}\longrightarrow\tau.
\tag{12}
\]

To check the limit uniformly, put $c_q=N-x_q\in(1,2)$. For bounded $c$ and $j/N$ bounded away from one,

\[
\log\frac{\binom{N-c}{j}}{\binom Nj}
=\sum_{i=0}^{j-1}\log\left(1-\frac c{N-i}\right)
=c\log\left(1-\frac jN\right)+O(q^{-1}).
\tag{13}
\]

Apply this first with $j=p$. The ratio in (5) to $\binom Np=L$ tends to $1/2$, so $(2/3)^{c_q}\to1/2$ and $c_q\to c_*$. Apply it next with $j=2q$ and use $\binom N{2q}=L\sim2M$ to obtain the second limit in (12).

Thus (6) gives $d\le(\tau+o(1))M$, where $\tau$ is approximately $0.306$. This improves the asymptotic constants from the self-annihilation and cross-annihilation product bounds. Each exact estimate remains independently valid; their minimum may be used without an additional comparison argument.

## Incidence consequence

At a generic incidence pair, use the notation

\[
K=\operatorname{Ann}(a)^q,
\qquad k=\dim K,
\qquad r=r_q(a)=M-k,
\qquad s=\operatorname{rank}G_a.
\]

The [incidence-tangent theorem](seed-radical-incidence-tangent-20261025.md) and the exterior-shadow argument in the [Hilton–Milner note](seed-radical-hilton-milner-bound-20261025.md) give

\[
k-s\le\frac{q+1}{3q+2}(M+d).
\tag{14}
\]

Substituting the unconditional bound (6) yields

\[
\boxed{\qquad
k-s\le\frac{q+1}{3q+2}(M+B_q),
\qquad
r+s\ge\frac{(2q+1)M-(q+1)B_q}{3q+2}.
\qquad}
\tag{15}
\]

In particular,

\[
k-s\le\left(\frac{1+\tau}{3}+o(1)\right)M,
\qquad
r+s\ge\left(\frac{2-\tau}{3}-o(1)\right)M.
\tag{16}
\]

These generic inequalities do not require $G_a=0$ or $K^3=0$. When $s=o(M)$, they also bound $k/M$ by asymptotic proportion $(1+\tau)/3$ and bound $r/M$ below by $(2-\tau)/3$.

## Remaining condition

The strongest new unconditional statement here is (6), a bound on the actual common radical from its entire multiplier shadow. The strongest generic incidence consequence is (15). Neither estimate forces $R_\beta=0$ or makes it small on the scale needed for the unresolved jointly injective multiplier construction. No new RC range is claimed.
