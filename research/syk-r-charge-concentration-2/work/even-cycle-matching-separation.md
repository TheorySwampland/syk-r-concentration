# Even-block cycle separation

This note gives a uniform actual exterior family whose rank strictly exceeds the certificate from **every ordering of its original monomial colors**. It answers the comparison left open in the examples of [second-order coefficient matching](second-order-colored-matching.md). It does not construct a coefficient meeting an uncovered RC wall target.

## Family and result

Let $q$ be odd, let $p\ge q$, and put $n=2p+q$. Choose an even integer $r$ with $2\le r\le q-1$. Partition the coordinates as

\[
V=A\oplus R_1\oplus R_2\oplus R_3\oplus L,
\qquad
\dim A=q-r,\quad \dim R_i=r,\quad \dim L=2p-2r.
\]

Write $\rho_i=\operatorname{vol}_{R_i}$ and take the actual coefficient

\[
C=\operatorname{vol}_A(c_1\rho_1+c_2\rho_2+c_3\rho_3),
\qquad c_1c_2c_3\ne0.
\tag{1}
\]

There are precisely three original monomial colors, with supports $I_i=A\cup R_i$. Define

\[
\begin{aligned}
M&=\binom{2p}{p},&
B&=\binom{2p-r}{p},\\
D&=\binom{2p-2r}{p},&
F&=\binom{2p-2r}{p-r},
\end{aligned}
\]

with binomial coefficients outside their usual range interpreted as zero.

**Theorem.** Every ordering of the three original colors certifies the same rank

\[
G=3M-6B+2D+2F.
\tag{2}
\]

The actual multiplication rank is

\[
\operatorname{rank}
\bigl(C:\Lambda^pV\longrightarrow\Lambda^{p+q}V\bigr)
=3M-6B+2D+3F
=G+F.
\tag{3}
\]

In particular, the strict gain $F>0$ is beyond the best ordinary ordering of these colors, not merely beyond one selected ordering. The isolated second-order matching from the earlier theorem realizes the complete gain.

## Ordinary order

Permuting the three disjoint private blocks $R_i$ realizes every permutation of the three color supports while fixing $A$ and $L$. Thus all six ordinary color orders have the same matched-vertex count.

Process $I_1,I_2,I_3$. The first color removes $M$ vertices. A vertex eligible for the second color and its partner both survive the first exactly when $R_1$ is split between them. Excluding the two possibilities in which all of $R_1$ lies on one side gives $M-2B$ removed vertices.

At the third color, both $R_1$ and $R_2$ must be split between the endpoints. Indeed splitting $R_1$ is necessary to survive the first color. With that condition imposed, an endpoint avoiding $R_2$ was removed by the second color, so both endpoints must also meet $R_2$.

There are four single exclusion events: one of $R_1,R_2$ lies entirely on one side of the third-color partition. Each has size $B$. The simultaneous exclusions contribute $2D+2F$: both blocks on the same side give the two terms $D$, and the two opposite-side assignments give the two terms $F$. Hence the third color removes

\[
M-4B+2D+2F
\]

vertices. Summing the three rounds proves (2).

## Actual rank

Multiplication by $\operatorname{vol}_A$ kills every source monomial containing an $A$-coordinate. On the remaining source, the rank is exactly that of multiplication by

\[
\rho_1+\rho_2+\rho_3
\]

on $\Lambda^\bullet(R_1\oplus R_2\oplus R_3\oplus L)$; the nonzero $c_i$ can be absorbed by rescaling one coordinate of each private block.

The even-degree volumes $\rho_i$ commute and square to zero. On each $R_i$, the empty and full states form a two-state factor; all intermediate degrees are annihilated by $\rho_i$. Put

\[
U(z)=(1+z)^r,\qquad w=z^r,\qquad
P(z)=U(z)-1-w.
\]

Here $P(z)$ counts the intermediate local states. For one, two, or three active two-state factors, the multiplication-rank polynomials are respectively

\[
1,\qquad 1+w,\qquad 1+3w+w^2.
\tag{4}
\]

Only the middle coefficient in the third polynomial needs attention. With source basis $\rho_1,\rho_2,\rho_3$ and target basis $\rho_1\rho_2,\rho_1\rho_3,\rho_2\rho_3$, the middle map is the actual matrix

\[
\begin{pmatrix}
c_2&c_1&0\\
c_3&0&c_1\\
0&c_3&c_2
\end{pmatrix},
\qquad
\det=-2c_1c_2c_3\ne0.
\tag{5}
\]

This is a three-by-three calculation with the original shared coefficients.

Summing over active factors gives the rank-generating polynomial

\[
\begin{aligned}
3P(z)^2+3P(z)(1+w)+(1+3w+w^2)
&=3U(z)^2-3U(z)(1+w)+1+3w+w^2.
\end{aligned}
\]

The spectator space contributes $(1+z)^{2p-2r}$. Extracting its degree-$p$ coefficient yields

\[
3M-3\!\left(
\binom{2p-r}{p}+\binom{2p-r}{p-r}
\right)
+D+3F+\binom{2p-2r}{p-2r}.
\]

Complementary binomial identities turn this into (3).

## Six-cycle interpretation

For every partition $x\sqcup y=L$ with $|x|=|y|=p-r$, consider the six source vertices

\[
R_1\cup x,\ R_2\cup x,\ R_3\cup x,\qquad
R_1\cup y,\ R_2\cup y,\ R_3\cup y.
\]

They form a six-cycle in the three-color disjointness graph. The two edges of each color are opposite edges. Whichever color comes first removes four vertices; the remaining two vertices are not adjacent under any of the three original colors. Thus every ordinary order contributes rank four on this component.

The actual pairing has rank six on the same component, by (5) and top-wedge duality. There are $F/2$ complementary pairs $\{x,y\}$, so these components account for the complete extra rank $F$.

The parity condition is essential. If $r$ is odd, the private volumes anticommute; the middle three-by-three map has rank two, the six-cycle loses the extra two rank directions, and the actual rank is $G$. This agrees with the exact cancellation factor $1+(-1)^r$ in the second-order theorem.

## Complete three-color criterion

The family above is exactly the case in which a three-color coefficient has more rank than every ordinary order.

**Corollary.** Let $I,J,K$ be three distinct $q$-subsets, with $q$ odd and $n=2p+q$, $p\ge q$. The generic actual rank of $c_Ie_I+c_Je_J+c_Ke_K$ exceeds the best ordinary color-order rank if and only if

\[
I\cap J=I\cap K=J\cap K=A
\]

and the common private size $r=q-|A|$ is even. In that case the exact excess is

\[
\binom{2p-2r}{p-r}.
\]

**Proof.** Suppose one pairwise-only intersection is nonempty, and relabel so that $(J\cap K)\setminus I\ne\varnothing$. Eliminate the full initial $I$-matching. The exact first Schur formula in the [second-order theorem](second-order-colored-matching.md) has no quadratic term: a nonzero $J$-$I$-$K$ return requires $(J\setminus I)\cap(K\setminus I)=\varnothing$, which fails here. Its same-color returns vanish as well.

The residual is therefore precisely the original restricted $J$- and $K$-matrix. Ordinary $J$-then-$K$ elimination gives its exact rank. To see this directly, a $K$-$J$-$K$ return through any selected $J$-pair would require $K$ to avoid both middle vertices. Those vertices exhaust $J^c$, forcing $K\subset J$ and hence $K=J$, a contradiction. Thus the residual two-color Schur return vanishes, including the nilpotent correction to the $J$-pivot inverse. The order $I,J,K$ consequently attains the entire actual rank, so there is no excess over the best order.

If all three pairwise-only intersections are empty, the colors have the form $A\cup R_1,A\cup R_2,A\cup R_3$ with disjoint private sets of equal size $r$. The rank formulas and the parity calculation above apply. Their excess is positive exactly when $r$ is even. This proves the criterion.

In particular, the earlier return pattern with two nonempty pairwise-only cells can improve a specified order, but some different original order already attains its rank. On the full balanced monomial space considered here, the even-private-block pattern is the unique three-color mechanism which improves upon all original orders. No corresponding classification is asserted after an arbitrary principal restriction: such a restriction can retain only one of the two orientations of a return.

## Parameter example

| $q$ | $p$ | $n$ | $r$ | Best ordinary rank | Actual rank | Gain |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 3 | 9 | 2 | 40 | 42 | 2 |
| 3 | 4 | 11 | 2 | 134 | 140 | 6 |
| 9 | 11 | 31 | 2 | 1269424 | 1318044 | 48620 |

The second line is exactly the earlier coefficient with supports $123,145,167$. Its permutation symmetry proves that the actual rank $140$ exceeds all six ordinary orders, each of rank $134$.

The nonic line illustrates a substantial gain for one sparse start, but its full source dimension is $84672315$. Its common factor $\operatorname{vol}_A$ also leaves a large fixed radical. It is therefore not a wall witness. The preceding second-order continuation theorem allows further actual coefficients after the isolated return has been eliminated; no continuation reaching raw corank $919$ is supplied here.
