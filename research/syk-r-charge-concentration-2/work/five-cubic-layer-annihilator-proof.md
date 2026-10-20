# Five-cubic second-annihilator injection

Date: 2026-10-20. Author: Lacia research team. Status: exploratory proof with an exact local certificate; not independently reviewed. The unit entry was read in full. This concerns a fixed subspace of the wall source, not the full wall-rank target.

## Result

Let $V=\bigoplus_{i=1}^5V_i$, with $\dim V_i=7$, and fix stable complex $G_2$ cubics $a_i\in\Lambda^3V_i$. Put

$$
E=\Lambda V,\qquad J=(a_1,\ldots,a_5),\qquad
S=\operatorname{Ann}_E(J^2)^{12}.
$$

For a nonempty Zariski-open subset of the actual coefficient space

$$
C=\sum_{i=1}^5a_ib_i,\qquad b_i\in E^8,
$$

multiplication gives an injection

$$
\boxed{C:S\longrightarrow E^{23},\qquad \dim S=3,073,280.}
$$

The argument uses unrestricted actual eight-form multipliers. It does not claim injection on $E^{12}$, a full wall-corank bound, or injection on a sum with another independently controlled source subspace.

## Source decomposition

Write $K_i=\operatorname{Ann}_{\Lambda V_i}(a_i)$. The local rank polynomial is

$$
F(t)=1+7t+21t^2+7t^3+t^4,
$$

and local cubic homology has Hilbert polynomial $27t^3+27t^4$. In particular, $K_i$ starts in degree three, and

$$
K_i^3=\mathbb C a_i\oplus H_i,\qquad \dim H_i=27.
$$

The summand $H_i$ is the irreducible $G_2$ representation $\Lambda^3_{27}$. The irreducible decomposition and its description

$$
H_i=\{\eta:\ a_i\eta=0,\quad (*a_i)\eta=0\}
$$

are stated in [Karigiannis, *Deformations of $G_2$ and $\operatorname{Spin}(7)$ Structures*, §2.2, especially (2.13)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A842217A932380088A5DEAF8CDACABBF/S0008414X00023415a.pdf/deformations-of-g2-and-spin7-structures.pdf). We use the complexification of this decomposition.

Split each local square-zero cubic complex into free two-term strings and homology. On a tensor summand with $s$ free factors, $J$ acts as the positive ideal of an exterior algebra on $s$ degree-three generators. Its $J^2$ annihilator consists of positions with at least $s-1$ upper factors. Physical degree twelve is the minimum possible total degree of such a position. Therefore

$$
S=\bigoplus_{r=1}^5U_r,\qquad
U_r=\bigotimes_{i\ne r}K_i^3,
$$

where the missing block $r$ has degree zero. The different $U_r$ have different physical multidegrees, so this sum is direct. Thus

$$
\dim S=5\cdot28^4=3,073,280.
$$

Set $R=S\cap J$. At the multidegree of $U_r$, membership in $J$ means that at least one occupied factor lies in $\mathbb C a_i$. Consequently

$$
S/R=\bigoplus_{r=1}^5\bigotimes_{i\ne r}H_i,\qquad
\dim(S/R)=5\cdot27^4=2,657,205,\qquad
\dim R=416,075.
$$

## Quotient pairing

Use the actual symmetric wall pairing $Q_C(x,y)=\operatorname{top}(xCy)$. If $x\in U_r$ and $y\in U_s$ with $r\ne s$, every cubic $a_i$ kills at least one of $x,y$. Hence $Q_C(U_r,U_s)=0$ for every allowed coefficient.

For $x,y\in U_r$, only the coefficient $a_rb_r$ contributes. If either argument has an $a_i$ factor for some $i\ne r$, it pairs to zero against $K_i^3$. Therefore $R$ lies in the radical of $Q_C|_S$ for every $C$.

We now give one actual coefficient for which this radical is exactly $R$. On one standard seven-dimensional block take

$$
a=e^{123}+e^{145}+e^{167}+e^{246}-e^{257}-e^{347}-e^{356},
\qquad
H=\ker(a\wedge-:\Lambda^3\to\Lambda^6)\cap a^\perp.
$$

For $\ell\in V_i$, define the skew form $B_\ell(x,y)=\operatorname{top}(xy\ell)$ on $H$. The accompanying [certificate executable](five-cubic-layer-annihilator-certificate.py) and [exact output](five-cubic-layer-annihilator-certificate.json) construct an integer basis of $H$ and the integer matrix

$$
T=\sum_{s=1}^7 B_{e_s}\otimes B_{e_s}.
$$

Its size is $729$, and its determinant is $12$ modulo $101$. In particular, $T$ is invertible over $\mathbb C$. The stored output includes the actual integer basis; no large wall matrix is formed.

For each missing index $r$, order the other indices as $i,j,k,l$. Choose $\psi_r\in\Lambda^4V_r$ with $\operatorname{top}(a_r\psi_r)=1$, and set

$$
Q_{ij}=\sum_{s=1}^7e_{i,s}e_{j,s},\qquad
b_r=\psi_rQ_{ij}Q_{kl}.
$$

For the displayed standard cubic, $\psi_r=e_r^{4567}$ works. The resulting form on the $r$th quotient $\bigotimes_{i\ne r}H_i$ is $\pm T\otimes T$, so it is nondegenerate. All five diagonal quotient pairings are nondegenerate simultaneously; the off-diagonal pairings vanish as above.

Thus a nonempty coefficient open satisfies

$$
\operatorname{rad}(Q_C|_S)=R,\qquad
\ker(C|_S)\subseteq R.
\tag{1}
$$

The stable complex cubic is one open $\operatorname{GL}_7$ orbit, so the construction transports to any fixed stable tuple.

## Degeneration bound

Consider the $G_2^5$-invariant subspace

$$
M=\bigoplus_{\substack{A\subseteq\{1,\ldots,5\}\\|A|\ge2}}
\left(\bigotimes_{i\in A}\mathbb C a_i\right)
\otimes\left(\bigotimes_{i\notin A}H_i\right)
\subseteq E^{15}.
$$

For every nonzero $t\in M$,

$$
\operatorname{rank}(t\wedge-:E^8\to E^{23})
\ge [z^8]F(z)^2(1+z)^{12}
=681,333.
\tag{2}
$$

Here is the degeneration justification, including the separation between different summands. Each displayed summand $M_A$ is an irreducible representation of the product group, and different subsets $A$ give nonisomorphic representations: the local factor is trivial exactly at the indices in $A$. Fix positive root systems. For any nonzero component $t_A$, some group translate has nonzero coefficient on its highest-weight line. Indeed, if that coefficient vanished on every translate, its translates would annihilate the whole irreducible module, which is impossible. For the finitely many nonzero components of $t$, these conditions hold simultaneously on a nonempty open of the connected product group.

Choose such a translate. Choose a strictly dominant integral cocharacter in each block, and multiply these cocharacters by positive integers chosen so that the highest weights of the finitely many supported $M_A$ have pairwise distinct evaluations. This is possible because these highest weights have different zero/nonzero block patterns; avoiding finitely many rational hyperplanes in the positive orthant suffices. In every $M_A$, strict dominance makes its highest-weight line the unique largest-weight subspace. The unique largest weight in the whole translated vector therefore belongs to one $M_A$. Rescale the one-parameter orbit and take its projective limit in the direction selecting that weight.

The limit is a pure tensor of local highest-weight vectors, with an actual stable cubic $a_i$ in every index of $A$. In particular, it has at least two stable cubic factors. Every prelimit vector is obtained by an exterior-algebra automorphism preserving all $a_i$, followed by a nonzero scalar. All prelimit multiplication ranks equal the original rank, and rank can only fall at the limit.

For any nonzero cubic on seven variables, a nonzero monomial initial term gives the coefficientwise multiplication-rank lower bound $(1+z)^4$. The stable cubic has the exact polynomial $F$, and $F\ge(1+z)^4$ coefficientwise. On a pure tensor, multiplication splits by source block degree, and the corresponding ranks multiply. Hence the limit with at least two stable factors has degree-eight rank at least the right side of (2). This proves (2) without asserting that an arbitrary tensor is pure or assuming a general multiplicativity rule for matrix-space minimum ranks.

## Incidence

Take $0\ne\alpha\in R$, and decompose it as $\alpha=\sum_r\alpha_r$ with $\alpha_r\in U_r$. Choose $r$ with $\alpha_r\ne0$. The missing block of $\alpha_r$ has degree zero, so $a_r\alpha_r\ne0$. For $s\ne r$, the $r$th local factor of $\alpha_s$ belongs to $K_r^3$, so $a_r\alpha_s=0$. Therefore

$$
a_r\alpha=a_r\alpha_r\ne0.
$$

Because $\alpha_r\in R$, at least one of its four occupied factors is an $a_i$. Expanding the direct sum $K_i^3=\mathbb C a_i\oplus H_i$ shows that $a_r\alpha_r\in M$. Varying $b_r$ alone in the parameter evaluation

$$
(E^8)^5\longrightarrow E^{23},\qquad
(b_1,\ldots,b_5)\longmapsto\sum_i a_i b_i\alpha
$$

thus gives rank at least $681,333$ by (2). The incidence of parameter tuples killing some nonzero vector of $R$ has dimension at most

$$
\dim (E^8)^5-681,333+\dim\mathbb P(R)
=\dim (E^8)^5-681,333+416,074
<\dim(E^8)^5.
$$

The projective source makes its projection closed. Consequently a nonempty coefficient open is injective on $R$. This rank condition depends only on $C$, and descends through the surjective linear map $(E^8)^5\to J\cap E^{11}$.

Intersect this open with the nonempty pairing open (1) in the affine space $J\cap E^{11}$. Every $C$ in the intersection is injective on all of $S$, proving the stated partial result.
