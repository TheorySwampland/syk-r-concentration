# Review of the even-form Veronese syzygy obstruction

Date: 2026-10-08. Reviewer: `/root/ballot_generic_multiplier`. Verdict: **PASS**, with no required mathematical correction.

The reviewer read the complete [source](even-form-veronese-syzygy-obstruction.md) and independently verified its frozen SHA-256:

`cbd82a8fb60194865af98b789570371da17e02ee9202c1017ef60c32a6b23013`.

[ENTRY](../ENTRY.md) and the [input description](../input/README.md) were read in full. This review checks both constructions analytically, including exterior degrees, every Lefschetz bound, spectator enlargement, the exact degree of the Koszul boundaries, and quadratic interpolation. No rank computation, symbolic replay, parameter scan, aggregate edit, or commit was used.

## Lefschetz bound with spectator

If a bivector $\sigma$ has rank $2h$, choose its symplectic support $U$ and a complementary space $S$. The exterior Lefschetz decomposition on $\Lambda U$ gives

\[
\sigma^a\wedge-:\Lambda^kU\hookrightarrow\Lambda^{k+2a}U
\qquad\text{for }k\le h-a.
\]

Indeed, on a primitive string starting in degree $k_0$, multiplication by $\sigma$ has successive nonzero terms through degree $2h-k_0$. The displayed inequality ensures that multiplication by $\sigma^a$ does not leave any string contributing to source degree $k$. This proves the required bound directly; no assertion above the middle degree is being imported.

On the enlarged space,

\[
\Lambda^p(U\oplus S)=\bigoplus_b\Lambda^{p-b}U\otimes\Lambda^bS.
\]

If $p\le h-a$, each support degree $p-b$ satisfies the same inequality, so injectivity holds on every summand. Thus arbitrary spectators preserve both the ordinary and power Lefschetz injections used in the source.

## All-even-degree construction

Write $r=2d\ge4$. The three forms in equation (1) have degree $r$ and distinct $X/Y$ bidegrees. They are nonzero because the chosen bound on $n$ is much larger than the powers of $x,y$ appearing. Hence they are independent.

Over $\mathbb C$, every nonzero binary quadratic factors into two nonzero linear factors, including roots at infinity and repeated roots. Consequently every nonzero combination of the three forms is a product of $d$ nonzero bivectors of the form $ax+by$. If one coefficient is zero, its rank is $2n$; if both are nonzero, the disjoint symplectic blocks give rank $4n$. Thus every factor has rank at least $2n$.

When this product acts on degree $p\le K$, the successive source degrees are $p,p+2,\ldots,p+2(d-1)$. The largest satisfies

\[
p+2(d-1)\le K+r-2\le n-1.
\]

Every multiplication is therefore injective, including after adding spectators. Their composition proves equation (2). The quantifier is correct: for each prescribed finite $K$, the construction chooses a sufficiently large ambient space. It does not claim an infinite injection range in one fixed finite-dimensional space.

For a linear coefficient relation, the six terms involving vector coefficients in $X$ or $Y$ have multidegrees

\[
(r-2i+1,2i),\qquad(r-2i,2i+1),\qquad i=0,1,2.
\]

These are pairwise distinct: the first family has odd $X$ degree and even $Y$ degree, the second has the opposite parity, and the indices distinguish terms within either family. The three spectator terms have spectator degree one and distinct $X/Y$ bidegrees. Thus all nine terms vanish separately. The already proved degree-one injection for each $A_i$ forces every vector coefficient to be zero.

Since $r$ is even, the $A_i$ commute, and

\[
A_0A_2=x^{2d-2}y^2=A_1^2.
\]

This gives exactly the coefficient tuple $(A_2,-A_1,0)$ in equation (4). In coefficient degree $r$, a Koszul boundary can only have scalar degree-zero coefficients before multiplication by the degree-$r$ generators. Hence its tuple has the form

\[
B_i=\sum_jc_{ij}A_j,\qquad c_{ij}=-c_{ji}.
\]

Independence of the $A_j$ makes this matrix unique. The displayed relation has $c_{11}=-1$, so it is not a Koszul boundary. Adding spectators creates no new degree-zero coefficients and cannot change that conclusion.

## Quartic collective injection and linear relation

In equation (5), a nonzero coefficient vector gives a nonzero polynomial $c_0+c_1t+c_2t^2$. At most two of the distinct nodes are roots. Therefore $\Omega_c$ has at least $s-2$ nonzero two-dimensional symplectic blocks and rank at least $2(s-2)$. It acts injectively for source degree $p\le s-3$. The subsequent multiplication by $B$, of rank $2s$, acts on degree $p+2\le s-1$, also in its injective range. This verifies (6), including $p=0$, which proves independence of the quartic generators.

For any prescribed quartic injection cutoff $K\ge4$, taking $s\ge K+3$ satisfies $s\ge7$ and gives injection through degree $K$. Spectator degrees are covered by the support decomposition above.

In the linear-syzygy proof, cancellation of $B$ is valid on exterior degree three because $3\le s-1$. For $a\ne j$, the multigraded component with degree two in $W_a$ and degree one in $W_j$ isolates

\[
\sum_{i=0}^2t_a^iv_{ij}=0.
\]

The term with $a=j$ is zero in $\Lambda^3W_j$, as required. For fixed $j$, the displayed vector-valued quadratic vanishes at $s-1\ge3$ distinct nodes. Applying ordinary polynomial interpolation to each coordinate of $W_j$ gives $v_{ij}=0$ for every $i$. Spectator coefficients separate by spectator degree and are zero by independence of the $A_i$. Thus the claimed absence of linear coefficient syzygies is exact.

## Quadratic independence

The cancellation of $B^2$ on exterior degree four uses the power Lefschetz inequality

\[
4\le s-2,
\]

which holds for $s\ge7$. Thus it is enough to test the six products $\Omega_i\Omega_j$.

Any relation among these six products can be represented by a symmetric matrix $(c_{ij})$, with half of an off-diagonal coefficient in each symmetric entry. For

\[
P(x,y)=\sum_{i,j=0}^2c_{ij}x^iy^j,
\]

the coefficient of $\omega_a\omega_b$, $a\ne b$, is

\[
P(t_a,t_b)+P(t_b,t_a)=2P(t_a,t_b).
\]

This confirms the factor two, including diagonal products. For fixed $a$, the polynomial $P(t_a,y)$ has degree at most two and vanishes at all $s-1$ other nodes, so it is identically zero. Each of its coefficients is then a polynomial of degree at most two in $t_a$ vanishing at all $s$ nodes. Hence every coefficient is zero and $P=0$. This establishes equation (7) without testing any node tuple or matrix rank.

In particular, a quartic coefficient syzygy whose coefficients all lie in the generator span would now have a skew-symmetric coefficient matrix, by the same decomposition into its symmetric and skew parts. The construction below avoids this constraint by using coefficients outside that span.

## Non-Koszul quartic relation

All bivectors have even degree. With $\Omega_0=B$, commutativity gives

\[
A_0(\Omega_1\theta)-A_1(B\theta)
=B^2\Omega_1\theta-B\Omega_1B\theta=0.
\]

Both nonzero coefficient slots have exterior degree four. For $\theta=e_1\wedge e_2$, the terms $\omega_1\theta$ and $\omega_2\theta$ vanish, while every $\omega_j\theta$ for $j\ge3$ is nonzero. Those terms occupy different multigraded summands, so

\[
\beta_1=-\sum_{j\ge3}\omega_j\theta\ne0.
\]

It has occupancy one in each of $W_1,W_2$ and occupancy two in one additional block. Every $A_i$ is a sum of products $\omega_a\omega_b$, so it has only even occupancy in every block. These disjoint multigraded subspaces prove

\[
\beta_1\notin\operatorname{span}\{A_0,A_1,A_2\}.
\]

A degree-four Koszul boundary for quartic generators has coefficients in that span, with a constant skew-symmetric matrix. Therefore equation (8) is a nonzero non-Koszul syzygy. Spectator enlargement changes neither the direct multigrading nor the space of scalar Koszul coefficients.

## Relevance and acceptance boundary

The first construction proves the claimed failure of a general implication for every even generator degree $r\ge4$: arbitrarily long prescribed collective injection and the absence of linear coefficient syzygies do not force own-degree Koszul exactness. The quartic refinement proves the same failure after adding independence of all scalar quadratic products. All three positive properties hold simultaneously in that refinement.

Under the [local exterior-strength convention](exterior-collective-strength-universality.md), every **nonzero** member of either net has strength exactly one. In the first net it is a product of $d\ge2$ bivectors; in the refinement it is $B\Omega_c$. Thus these examples do not challenge a sufficient criterion requiring large collective exterior strength. The zero form has strength zero, as usual.

The obstruction is to an implication based only on the listed properties. It establishes no common factor, syzygy, or failure of exactness for the actual Laughlin net. Even if that net satisfies all three properties, additional family-specific information may still prove its desired exactness. No statement here is a counterexample to RC or a new generic RC result.

Two previously uninvolved contributors independently read the complete frozen source and checked the all-even and quartic arguments, respectively; both reported PASS. The reviewer separately checked all parts above and reread this complete review. Only this review file was written.
