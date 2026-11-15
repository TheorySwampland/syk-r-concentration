# Second Gaussian chaos of the eighth current

Status: the second Gaussian chaos of the eighth current is negligible at scale $L^{-3}$ after compression to any fixed broad central band. Together with the [exact scalar mean](eighth-current-mean.md), this closes Gaussian chaoses zero and two. The fourth and sixth chaoses remain separate. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The proof extends the retained connected-support argument in [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md); no completed coefficient or graph certificate was rerun.

## Statement

Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom L4,
\qquad z_i=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_i^2.
$$

Write $\Pi_k$ for Gaussian chaos projection, $\mathsf P_s$ for Clifford degree projection, and set

$$
q=\tau G^2,
\qquad R=\mathsf P_4(G^2),
\qquad S_8=\mathsf P_8(G^2)=G^2-qI-R,
\qquad m_{4,L}I=\mathbb E Q_4.
$$

There are deterministic real coefficients $b_{4,L}$ and $b_{8,L}$ such that the exact identity

$$
\boxed{\quad
\Pi_2Q_4
=4m_{4,L}(q-1)I+b_{4,L}R+b_{8,L}S_8
\quad}
\tag{1}
$$

holds, with

$$
|b_{4,L}|\le CL^{-3},
\qquad |b_{8,L}|\le CL^{-4}.
\tag{2}
$$

Consequently, for every fixed $R_0<\infty$ and $P_{R_0}=\mathbf1_{[-R_0,R_0]}(G)$,

$$
\boxed{\qquad
\|L^3P_{R_0}(\Pi_2Q_4)P_{R_0}\|_{L^2(\mathrm{op})}
=O_{R_0}(L^{-1/2}).
\qquad}
\tag{3}
$$

This bound includes every coherent vector in the broad band and therefore every exact eigenspace within it.

## Exact invariant form

A quadratic Gaussian Wick coefficient has two unpaired quartet supports $I,J$ and three paired quartet supports. The paired supports cancel from the final Clifford symmetric difference. The two copies of the current root also cancel. Thus its output support is $I\mathbin\triangle J$.

Every word has real Clifford coefficients, and $Q_4$ is Hermitian. Therefore only output degrees zero, four, and eight survive, corresponding to $|I\cap J|=4,2,0$. Signed permutation covariance makes the coefficient, after factoring out $\Gamma_I\Gamma_J$, depend only on the intersection size. This gives the three terms in (1). In the diagonal case $I=J$, the scalar second chaos is a common multiple of $q-1$.

The scalar coefficient follows exactly from radial Gaussian integration by parts. Since $Q_4$ is an ordinary homogeneous polynomial of degree eight,

$$
\begin{aligned}
\mathbb E[Q_4(q-1)]
&=\frac1M\mathbb E\sum_I(g_I^2-1)Q_4\\
&=\frac1M\mathbb E\sum_Ig_I\partial_{g_I}Q_4
=\frac8M\mathbb EQ_4.
\end{aligned}
$$

As $\mathbb E(q-1)^2=2/M$, the coefficient is $4m_{4,L}$. This proves the exact scalar part of (1), without approximating the mean.

## Connected support bound

Every nonzero nested-current monomial has a connected intersection graph of its four quartet supports. Its first quartet contains the root, and each subsequent nonzero commutator intersects the support already produced. The two current monomials in $Q_4$ meet at their common root, so all eight quartet occurrences form a connected support graph. Identifying equal quartets in a Wick pairing preserves this connectivity.

For a quadratic Wick coefficient, fix the two unpaired supports $I,J$ and sum the three paired supports $K_1,K_2,K_3$. Each expanded word has coefficient bounded by $CM^{-4}$. Once the five supports are fixed, the root has at most twenty possible labels. Word-order and Wick-pairing multiplicities are bounded constants.

If $|I\cap J|=2$, their fixed union is already connected. In a connected extension by three quartet supports, each new support can be attached along a spanning tree rooted at that fixed union. Each introduces at most three new labels, hence there are at most nine new labels and $O(L^9)$ choices. The quadratic Wick coefficient is therefore $O(L^9M^{-4})$. The coefficient scale of $R$ is $M^{-1}$, so

$$
b_{4,L}=O(L^9M^{-3})=O(L^{-3}).
\tag{4}
$$

If $I,J$ are disjoint, the connected graph of five distinct or repeated quartet supports has union size at most $4\cdot5-4=16$. The fixed union already contains eight labels, leaving at most eight new labels. There are $O(L^8)$ choices, and therefore

$$
b_{8,L}=O(L^8M^{-3})=O(L^{-4}).
\tag{5}
$$

If some contracted supports coincide with each other or with $I,J$, the number of free labels only decreases. The same estimates cover repeated Wick indices. This proves (2).

## Broad central bound

The retained quartic-square estimate and Gaussian coefficient variance give

$$
\|q-1\|_{L^2}=O(L^{-2}),
\qquad \|R\|_{L^2(\mathrm{op})}=O(L^{-1/2}),
\qquad \|q\|_{L^2}=O(1).
\tag{6}
$$

Since $\|P_{R_0}G^2P_{R_0}\|\le R_0^2$, the identity for $S_8$ implies

$$
\|P_{R_0}S_8P_{R_0}\|_{L^2(\mathrm{op})}=O_{R_0}(1).
\tag{7}
$$

The [mean calculation](eighth-current-mean.md) gives

$$
m_{4,L}=10485760L^{-3}+O(L^{-4}).
\tag{8}
$$

The three terms in $L^3P_{R_0}(\Pi_2Q_4)P_{R_0}$ consequently have $L^2$ operator norms $O(L^{-2})$, $O(L^{-1/2})$, and $O_{R_0}(L^{-1})$, respectively. This proves (3).

Combining (3) and (8),

$$
\left\|P_{R_0}\left[L^3(\Pi_0+\Pi_2)Q_4-10485760I\right]P_{R_0}\right\|_{L^2(\mathrm{op})}
=O_{R_0}(L^{-1/2}).
\tag{9}
$$

The [highest-chaos theorem](eighth-highest-chaos.md) additionally controls $\Pi_8Q_4$ at this rate. Equations (3) and (9) supply no estimate for $\Pi_4Q_4$ or $\Pi_6Q_4$; their paired-support operator contributions still require their own arguments.
