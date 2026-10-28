# Dimension ceiling for a one factor Koszul construction

Date: 2026-10-28. Status: proved by the general argument below; independent review pending. This is an obstruction to a structured witness family, not a counterexample to generic RC.

Let $q\ge3$ be odd, let $V=U\oplus W$ with $\dim U=m$ and $\dim W=n$, and consider an arbitrary actual coefficient

$$
C=\sum_{i=1}^{m}u_iD_i\in U\otimes\Lambda^{q-1}W,
\qquad D_i\in\Lambda^{q-1}W.
\tag{1}
$$

The differential is the Koszul differential for the even multipliers $D_i$ on $\Lambda W$. The theorem below uses its actual bidegrees and proves that this whole family cannot provide an all-dimensional RC construction, even when $m$ and $n$ are balanced optimally.

**Theorem.** If (1) satisfies the displayed [RC proposition](../input/39-syk-r-charge-concentration.md) at $N=m+n\ge q$, then

$$
\boxed{
N\le
\begin{cases}
25,&q=3,\\
q+10,&q=5,\\
q+8,&q=7\text{ or }9,\\
q+6,&q\ge11.
\end{cases}}
\tag{2}
$$

If $N$ is even, the stronger necessary bound is

$$
\boxed{
N\le
\begin{cases}
12,&q=3,\\
10,&q=5,\\
q+3,&q\ge7.
\end{cases}}
\tag{3}
$$

These are necessary bounds, with no assertion that every dimension below them is attained. In particular, no member of (1) can witness the first uniform missing RC dimension $N=3q+3$ for any odd $q\ge5$. Arbitrary full coefficients outside this proper family remain unaffected.

## Index sign from an absorbing walk

The proof needs to know that a degree just below the closed RC window has nonzero index, including at odd $N$. Here is a self-contained version of that fact.

For integers $k\equiv N\pmod2$, put

$$
F_N(k)=\sum_{j\in\mathbb Z}(-1)^j
\binom N{(N+k)/2+jq},
\tag{4}
$$

where out-of-range binomial coefficients vanish. Set $F_N(k)=0$ when the parity does not match. Binomial symmetry and reindexing give

$$
F_N(-k)=F_N(k),\qquad
F_N(k+2q)=-F_N(k),\qquad F_N(q)=F_N(-q)=0.
\tag{5}
$$

Pascal's identity gives

$$
F_{N+1}(k)=F_N(k-1)+F_N(k+1).
\tag{6}
$$

On $|k|<q$, the initial value is $F_0(k)=\mathbf1_{k=0}$. Equations (5)--(6) therefore identify $F_N(k)$ exactly with the number of length-$N$ nearest-neighbor walks from zero to $k$ staying strictly between the absorbing walls $-q,q$. In particular,

$$
F_N(k)>0\quad\text{if }|k|<q,\quad N\ge|k|,\quad k\equiv N\pmod2.
\tag{7}
$$

A walk proving positivity goes directly from zero to $k$ and inserts the needed two-step backtracks at zero. Those backtracks stay inside the interval because $q\ge3$.

If $p\equiv a\pmod q$, then $F_N(2p-N)=(-1)^{(p-a)/q}\chi_a(N,q)$. For $N\ge q$, every residue has exactly one degree with $|2p-N|<q$, except that at odd $N$ one residue has the two endpoints $p=(N\pm q)/2$ instead. Hence the only zero-index residue is this tied odd-dimensional residue.

Let

$$
L=\left\lceil\frac{N-q}{2}\right\rceil,\qquad
U_0=\left\lfloor\frac{N+q}{2}\right\rfloor.
$$

For the nearest forbidden degree $p_*=L-1$, its same-residue central representative $p_*+q$ has centered coordinate

$$
2(p_*+q)-N=
\begin{cases}q-1,&N\text{ even},\\q-2,&N\text{ odd}.
\end{cases}
\tag{8}
$$

Consequently its index is nonzero and RC requires $H_C^{p_*}=0$ whenever $p_*\ge0$.

## Forced boundary interval

Assume first that $C\ne0$, so $m\ge1$ and $n\ge q-1$. Multiplication by (1) has bidegree $(1,q-1)$ on

$$
E^{a,b}=\Lambda^aU\otimes\Lambda^bW.
$$

Two complete intervals survive in actual cohomology for every choice of the $D_i$:

$$
\Lambda^bW\subset H_C^b
\qquad(n-q+2\le b\le n),
\tag{9}
$$

$$
\det U\otimes\Lambda^bW\subset H_C^{m+b}
\qquad(0\le b\le q-2).
\tag{10}
$$

In (9), the outgoing map exceeds the top $W$ degree and there is no incoming term of $U$ degree $-1$. In (10), the outgoing map exceeds the top $U$ degree and the incoming term has negative $W$ degree. These are literal cohomology subspaces, not Euler lower bounds.

Each interval has $q-1\ge2$ consecutive degrees. If such an interval is not contained in $[L,U_0]$, it contains an outside-window degree with nonzero index. Indeed, if it meets the window it contains a nearest outside neighbor, which is nonzero-index by (7); if it lies entirely outside, two consecutive degrees cannot both belong to the sole possible zero-index residue. Therefore RC forces both intervals (9)--(10) into the closed window. Equivalently,

$$
q-4\le n-m\le q.
\tag{11}
$$

Write

$$
c=m-n+q\in\{0,1,2,3,4\},\qquad
n=m+q-c,\qquad N=2m+q-c.
\tag{12}
$$

Thus exact balance $m=n$ already fails for $q\ge5$. The possible offset $n=m+q-2$ survives the boundary test, but the next block excludes it in large dimension.

If $C=0$ and $N>q$, RC fails because all cohomology groups equal the corresponding exterior powers, while the nearest forbidden degree in (8) is nonnegative and has nonzero index. The remaining case $N=q$ already satisfies every ceiling in the theorem. Thus no omitted zero coefficient affects the argument.

## Nearest forbidden Koszul block

The degree from (8) is now

$$
p_*=m-\lfloor c/2\rfloor-1.
\tag{13}
$$

Its $U$-degree-zero component has no incoming boundaries, so

$$
\boxed{
h_C^{p_*}\ge
\max\left\{\binom n{p_*}-m\binom n{p_*+q-1},0\right\}.}
\tag{14}
$$

This is the dimension bound for the actual outgoing map

$$
\Lambda^{p_*}W\longrightarrow U\otimes\Lambda^{p_*+q-1}W.
$$

It does not treat its entries as independent. If $p_*<0$, then $m$ is already at most two and all the final bounds hold. Otherwise, (8) and (14) give the following necessary inequalities for RC:

| $c$ | $p_*$ | Necessary inequality |
| ---: | ---: | --- |
| $0$ | $m-1$ | $\binom{m+q}{q+1}\le m\binom{m+q}{2}$ |
| $1$ | $m-1$ | $\binom{m+q-1}{q}\le m(m+q-1)$ |
| $2$ | $m-2$ | $\binom{m+q-2}{q}\le m(m+q-2)$ |
| $3$ | $m-2$ | $\binom{m+q-3}{q-1}\le m$ |
| $4$ | $m-3$ | $\binom{m+q-4}{q-1}\le m$ |

These five formulas are symbolic cases for the narrow imbalance (11), not a census of tested exterior instances.

## Uniform ceiling

For $q\ge5$, the cases $c=3,4$ force $n=q-1$, hence $m=c-1\le3$. In fact if $n\ge q$, then

$$
\binom n{q-1}\ge n=m+q-c>m,
$$

contradicting their required inequality.

For the other three cases divide the left side of the table by its right side. The ratios simplify to

$$
R_0(q,m)=\frac{2(q+m-2)!}{(q+1)!m!},
\qquad
R_1(q,m)=\frac{(q+m-2)!}{q!m!},
$$

$$
R_2(q,m)=\frac{(q+m-3)!}{q!m(m-2)!}.
\tag{15}
$$

The last ratio is used only for $m\ge2$. Each is strictly increasing in $m$ for $q\ge3$ in its indicated range. For example,

$$
\frac{R_0(q,m+1)}{R_0(q,m)}
=\frac{R_1(q,m+1)}{R_1(q,m)}
=\frac{q+m-1}{m+1}>1,
$$

$$
\frac{R_2(q,m+1)}{R_2(q,m)}
=\frac{m(q+m-2)}{(m+1)(m-1)}>1.
\tag{16}
$$

The relevant threshold values have the exact general expressions

$$
R_0(q,4)=\frac{q+2}{12},\quad
R_0(q,5)=\frac{(q+3)(q+2)}{60},\quad
R_0(q,6)=\frac{(q+4)(q+3)(q+2)}{360},
$$

$$
R_1(q,3)=\frac{q+1}{6},\quad
R_1(q,4)=\frac{(q+2)(q+1)}{24},
$$

$$
R_2(q,4)=\frac{q+1}{8},\quad
R_2(q,5)=\frac{(q+2)(q+1)}{30}.
\tag{17}
$$

The condition $R_c\le1$, together with (16)--(17), yields:

* At $c=0$, $m\le5$ for $q=5$, $m\le4$ for $q=7,9$, and $m\le3$ for $q\ge11$.
* At $c=1$, $m\le3$ for $q=5$ and $m\le2$ for $q\ge7$.
* At $c=2$, $m\le4$ for $q=5,7$ and $m\le3$ for $q\ge9$.

Substitution into $N=2m+q-c$ proves (2) for every $q\ge5$.

For $q=3$, the first three ratios reduce identically to

$$
R_0(3,m)=\frac{m+1}{12},\qquad
R_1(3,m)=\frac{m+1}{6},\qquad
R_2(3,m)=\frac{m-1}{6}.
$$

Hence $m\le11,5,7$ respectively. The last two inequalities are $\binom m2\le m$ and $\binom{m-1}2\le m$, giving $m\le3,4$ respectively when the outgoing block is present. The maximum of $2m+3-c$ is therefore $25$.

Finally $N$ is even exactly when $c$ is odd, because $q$ is odd. Only $c=1,3$ remain. Their bounds give (3) directly.

## Consequence for a propagation construction

At the first uniform missing dimension $N=3q+3$, the only possible balances from (12) are $c=1,3$. The nearest forbidden degree is $q+1$, and (14) becomes respectively

$$
h_C^{q+1}\ge
\binom{2q+1}{q}-(q+2)(2q+1)
\qquad(c=1),
$$

$$
h_C^{q+1}\ge\binom{2q}{q-1}-(q+3)
\qquad(c=3).
\tag{18}
$$

Both are positive for every odd $q\ge5$. For the first, $\binom{2q+1}{q}\ge\binom{2q+1}{3}$ makes its lower bound at least $2(2q+1)(q-3)(q+1)/3>0$. For the second, $\binom{2q}{q-1}\ge\binom{2q}{2}>q+3$. Other balances already fail the literal boundary-interval condition. Thus this entire structured family misses the first missing cohomology vanishing, not only a distant asymptotic dimension.

The result excludes an all-$N$ construction based on one block of odd generators $U$ and arbitrary even multipliers in a second block $W$. The obstruction survives arbitrary choices of the shared multipliers and arbitrary balancing of the two dimensions. Increasing the rank of the Koszul maps cannot repair an outgoing block whose target is already too small.

The proof supplies actual nonzero cohomology in a residue whose ordinary RC index is nonzero. It therefore excludes a proposed coefficient family at the individual dimensions above the ceiling, while making no claim about the generic full space $\Lambda^q(U\oplus W)$. Mixed terms of other $U$ degrees are necessary for a propagation scheme that goes beyond these bounds; the theorem does not specify how many such degrees suffice.

No finite $(q,N)$ enumeration or numerical exterior-matrix rank certificate was used. The only ingredients are exact bidegrees, literal boundary classes, a symbolic outgoing-dimension inequality, and the absorbing-walk proof of the index sign.
