# The finite transfer recurrence for the odd-cycle net

Date: 2026-11-01. Status: the exact finite inverse, complete endpoint equation, Pfaffian ideal, and edge-weight gauge statement below have full uniform derivations, pending independent review. No injection theorem for this net is proved. In particular, no minimum polynomial-kernel degree is inferred from its Pfaffian degree.

The [entry](../ENTRY.md) was reread for this exploration. The body operators and exact block elimination are those of [arrow-compound-transfer.md](arrow-compound-transfer.md). The auxiliary chain length remains symbolic; no physical parameter instance or numerical rank is used.

## One actual odd cycle

Take the auxiliary basis $e_0,x_1,\ldots,x_h,y_1,\ldots,y_h$, with $h\ge2$. Consider the alternating net with edges

$$
t\sum_{i=1}^{h}x_i\wedge y_i
+u\sum_{i=1}^{h-1}x_i\wedge y_{i+1}
+u e_0\wedge x_h+v e_0\wedge y_1.
\tag{1}
$$

Its support graph is one cycle of odd length $2h+1$. In the block-arrow convention, put

$$
J=\begin{pmatrix}0&I\\-I&0\end{pmatrix},\qquad
M=\begin{pmatrix}0&tI+uN\\-(tI+uN)^{\mathsf T}&0\end{pmatrix},
\qquad
\ell=ua+vb,
$$

where $N_{i,i+1}=1$, $a=x_h$, and $b=y_1$. Set

$$
E=\begin{pmatrix}N^{\mathsf T}&0\\0&N\end{pmatrix},
\qquad M=J(tI+uE),\qquad E^h=0.
\tag{2}
$$

The star pairing $a^{\mathsf T}J^{-1}b$ is zero for $h\ge2$. This does not invalidate the exact arrow Schur reduction; it only places this possible witness outside the generic nonzero-star-pairing stratum used for that note's fixed-bottom rank formula.

Use the actual normalized body operators

$$
A=(t^2)^{-1}tu,\quad B=(t^2)^{-1}tv,\quad
X=(t^2)^{-1}u^2,\quad C=(t^2)^{-1}uv,\quad Z=(t^2)^{-1}v^2.
$$

All inverses of $t^2$ here are the inverse between the two specified body levels, not localization of the body algebra.

## A finite inverse on the entire eliminated block

After the constant auxiliary factor $\Lambda^2J$ is removed, the complete bottom compound is

$$
\boxed{\mathscr D=I+(E_1+E_2)A+E_1E_2X.}
\tag{3}
$$

The same body operators act on both auxiliary tensor positions. The operators $E_1,E_2$ commute and are nilpotent; their body coefficient products retain their actual order.

Define endomorphisms $F_{ij}$ of the full body source by

$$
F_{00}=I,\qquad F_{ij}=0\quad\text{if either index is negative},
$$

and, for $i+j>0$,

$$
\boxed{
F_{ij}=-A(F_{i-1,j}+F_{i,j-1})-XF_{i-1,j-1}.}
\tag{4}
$$

Then the exact inverse is the finite sum

$$
\boxed{
\mathscr D^{-1}=\sum_{0\le i,j<h}E_1^iE_2^jF_{ij}.}
\tag{5}
$$

Multiplying (5) on the left by (3) proves (4) coefficient by coefficient. Terms with either exponent at least $h$ vanish. Since the nonconstant part of (3) strictly increases total auxiliary chain degree, the inverse is two sided. In particular $F_{i0}=(-A)^i$ and $F_{ij}=F_{ji}$; the latter also shows that (5) preserves the exterior-square subspace. No commutativity of $A$ and $X$ is used.

## Two one-chain transfer polynomials

Let

$$
p_i=E^iJ^{-1}a=y_{h-i},\qquad
q_i=E^iJ^{-1}b=-x_{i+1},\qquad 0\le i<h.
\tag{6}
$$

They form two full auxiliary chains. On $W\otimes\mathcal B$, define the finite operator polynomials

$$
\boxed{
\mathcal T=-(I+EA)^{-1}(A+EX),\qquad
\mathcal V=(I+EA)^{-1}(B+EC).}
\tag{7}
$$

The inverse in (7) is the finite geometric sum $\sum_{i=0}^{h-1}(-EA)^i$. With the actual primitive defects $D_{uu}=X-A^2$ and $D_{uv}=C-AB$, these operators are

$$
\boxed{
\begin{aligned}
\mathcal T&=-A+\sum_{j=1}^{h-1}(-1)^jE^jA^{j-1}D_{uu},\\
\mathcal V&=B+\sum_{j=1}^{h-1}(-1)^{j-1}E^jA^{j-1}D_{uv}.
\end{aligned}}
\tag{8}
$$

Thus the actual finite transfer already retains the normalized $A,B$ steps and their primitive corrections. Replacing $\mathcal T,\mathcal V$ by $-A,B$ would delete these corrections.

Write a full source as $(w,z)\in(W\otimes\mathcal B)\oplus(\Lambda^2W\otimes\mathcal B)$. The exact lower equation determines

$$
\boxed{
z=-\sum_{i=0}^{h-1}p_i\wedge\mathcal T^{i+1}w
+\sum_{i=0}^{h-1}q_i\wedge\mathcal T^i\mathcal Vw.}
\tag{9}
$$

For a proof, before exterior antisymmetrization factor (3) in its first auxiliary position as

$$
\mathscr D=(I+E_2A)\bigl(I-E_1\mathcal T(E_2)\bigr).
$$

The normalized lower source is

$$
p_0\wedge(A+EX)w+q_0\wedge(B+EC)w.
$$

Apply the finite inverse of the displayed factorization. Its first term gives $-p_i\otimes\mathcal T^{i+1}w$ and its second gives $q_i\otimes\mathcal T^i\mathcal Vw$. Exterior antisymmetrization commutes with (3), giving (9) on the complete exterior-square block.

## The complete endpoint equation

Let $\alpha=a^{\mathsf T}$ and $\beta=b^{\mathsf T}$ be the endpoint functionals. On the chains (6),

$$
\alpha(p_i)=0,\quad\alpha(q_i)=-\delta_{i,h-1},\qquad
\beta(p_i)=\delta_{i,h-1},\quad\beta(q_i)=0.
\tag{10}
$$

Contracting (9) therefore gives the exact finite expressions

$$
\boxed{
\begin{aligned}
\iota_\alpha z={}&
\sum_{i=0}^{h-1}p_i\,\alpha\mathcal T^{i+1}w
-\mathcal T^{h-1}\mathcal Vw
-\sum_{i=0}^{h-1}q_i\,\alpha\mathcal T^i\mathcal Vw,\\
\iota_\beta z={}&
-\mathcal T^hw
+\sum_{i=0}^{h-1}p_i\,\beta\mathcal T^{i+1}w
-\sum_{i=0}^{h-1}q_i\,\beta\mathcal T^i\mathcal Vw.
\end{aligned}}
\tag{11}
$$

Here a notation such as $\alpha\mathcal T^iw$ means that the endpoint functional is applied after the entire transfer operator; it is not commuted past $E$.

After the constant output factor $J$ is removed, the remaining compound equation is precisely

$$
\boxed{
p_0(X\alpha+C\beta)w+q_0(C\alpha+Z\beta)w
+(A+EX)\iota_\alpha z+(B+EC)\iota_\beta z=0,}
\tag{12}
$$

with the two contractions supplied by (11). Equations (7), (9), (11), and (12) give a complete finite recurrence on $W\otimes\mathcal B$ for every chain length $h$. A vector $w$ satisfying (12) lifts uniquely by (9), and every raw compound kernel vector is obtained this way. The same formulas remain exact for parameter-dependent or ramified sources whenever the chosen edge coefficients are specialized through a permissible family; no leading source is artificially held fixed.

The constant coefficients of $\mathcal T$ and $\mathcal V$ are $-A$ and $B$, so the constant coefficient of their commutator is $-[A,B]$. This identifies where the joint body detector could enter a further analysis. Equation (12) has not been shown to force every equation $[A,B]A^kw=0$ or $[A,B]BA^kw=0$ on the relevant body coefficients. Its endpoint terms and the primitive corrections in (8) remain necessary.

## The exact Pfaffian ideal and its limit

The signed Pfaffian vector may be normalized by its $e_0$ coefficient. Solving $\Omega P=0$ over the fraction field and clearing $t^h$ gives

$$
\boxed{
P_0=t^h,\qquad
P_{x_i}=-v(-u)^{i-1}t^{h-i},\qquad
P_{y_j}=u(-u)^{h-j}t^{j-1}.}
\tag{13}
$$

Indeed the bottom inverse is

$$
M^{-1}=\begin{pmatrix}0&-(tI+uN)^{-\mathsf T}\\(tI+uN)^{-1}&0\end{pmatrix},
$$

whose two finite triangular expansions give (13). The top equation follows from the alternating identity $\ell^{\mathsf T}M^{-1}\ell=0$. The $e_0$ maximal Pfaffian is exactly $t^h$ up to the common fixed sign, so this is the actual signed Pfaffian vector.

Its ideal is exactly

$$
\boxed{I_P=(t,u)^h+v(t,u)^{h-1}=(t,u)^{h-1}(t,u,v).}
\tag{14}
$$

For $h\ge2$ this has height two, has no common polynomial factor, and has projective base point $[t:u:v]=[0:0:1]$. The source generators in (13) all have degree $h$. Neither the height-two condition nor this generator degree proves a minimum degree for the polynomial ordinary-compound kernel. Such a claim would require its own syzygy argument and is not used in (9)--(12).

## Independent cycle-edge weights are auxiliary gauge

Assign an arbitrary nonzero scalar $c_i$ to each edge of the cycle (1), retaining its indicated body variable $t,u$, or $v$. Label its vertices cyclically by $0,1,\ldots,2h$. A diagonal auxiliary congruence with vertex factors $g_i$ changes its edge scalar to

$$
g_ig_{i+1}c_i,
$$

with indices modulo $2h+1$. The recurrence $g_{i+1}=c_i^{-1}g_i^{-1}$ determines every $g_i$ from $g_0$. After one circuit, the odd number of vertices gives one equation

$$
g_0^2=\text{a nonzero monomial in the }c_i.
$$

It has a nonzero solution over $\mathbb C$. Thus every nonzero weighted version of this fixed colored cycle is diagonally congruent to the unit-weight net (1).

There is a stronger exact determinant statement. Put $q=2h+1$, $b=\dim\mathcal B$, and let $K(c)$ denote the complete normalized square compound matrix with the edge weights $c=(c_i)$. Auxiliary congruence by $G=\operatorname{diag}(g_i)$ gives

$$
\det K(G^{\mathsf T}\Omega G)
=(\det G)^{2(q-1)b}\det K(\Omega),
$$

because $\det\Lambda^2G=(\det G)^{q-1}$. Multiplying all the edge-normalization equations gives $(\prod_i g_i)^2\prod_i c_i=1$. Therefore

$$
\boxed{\det K(c)=\det K(1)\prod_{i=0}^{2h}c_i^{(q-1)b}.}
\tag{15}
$$

This holds identically as a polynomial, including zero edge weights by continuation. Equivalently, every determinant monomial has vertex weight $2(q-1)b$, so its edge exponents must satisfy $e_{i-1}+e_i=2(q-1)b$. On an odd cycle these equations have the unique solution $e_i=(q-1)b$. Thus edge tags cannot distinguish different determinant paths: every possible determinant term has exactly the same edge monomial, and the entire question is the one coefficient $\det K(1)$.

Consequently independent scalar weights on these cycle edges do not provide independent actual normal directions after auxiliary congruence. Their kernel vectors move by the corresponding exact exterior-square basis transformation. Coefficient separation in those weights cannot turn (12) into a family of independent body observations on one fixed source.

The companion [edge-gauge theorem](auxiliary-edge-gauge.md) proves that this cycle is singular for every $h\ge2$ in the body root position $(t,u,v)=(y,x,z)$. The body torus preserves the determinant but its unbalanced edge colors would give the nonzero character $\lambda^{(h-1)(q-1)b}$ in (15), forcing that determinant to vanish. A generic relative $\operatorname{GL}_3$ recombination of the three edge forms is not an equivariance of the fixed body module, so that obstruction is not asserted there. In such a relative position the exact recurrence (12) remains an unresolved injection question. Additional internal edges would likewise have to retain their actual transfer and the same moving-source issue.
