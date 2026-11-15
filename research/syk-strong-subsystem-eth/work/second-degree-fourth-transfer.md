# Second degree contribution to the fourth transfer moment

Status: the second falling-factorial Clifford degree contribution has a uniform central-eigenstate limit of $384$. This closes the $4608$ contribution to the rescaled fourth cubic-channel transfer moment. The proof uses the established quartic-square and Jacobian bounds and has not received independent review.

## Setup

Let $G$ be variance-one quartic SYK on $L$ Majoranas and let $\mathcal N$ be the Clifford degree operator. Put

$$
d_i=\partial_iG,\qquad h_{ij}=\partial_jd_i,\qquad
x_i=[G,d_i],\qquad C_{ij}=[G,h_{ij}],
$$

$$
S=\sum_i d_i^2=-4qI-2R,\qquad
J=\sum_i x_i^2,\qquad
q=\tau(G^2),\qquad R=P_4(G^2).
$$

The operators $d_i,h_{ij}$ are anti-Hermitian, $h_{ji}=-h_{ij}$, and $x_i,C_{ij}$ are Hermitian. The block matrix $H=(h_{ij})$ is selfadjoint. For an eigenvalue $E$, let $P_E$ be its entire spectral projection and write $A=G-E$.

The established [quartic-square bound](quartic-square-channel.md), [Jacobian argument](channel-fourth-moment.md), and [Hessian decomposition](fourth-chaos-operator.md) supply, with the corresponding fixed-moment bounds,

$$
q=1+O_{\Pr}(L^{-2}),\qquad \|R\|=O_{\Pr}(L^{-1/2}),\qquad
\|d_{\rm col}\|=O_{\Pr}(1),\qquad
\|x_{\rm col}\|=O_{\Pr}(L^{-1/2}),
$$

$$
\|H\|=O_{\Pr}(L^{-1/2}),\qquad
\|C\|=O_{\Pr}(L^{-1}),\qquad
\|B\|=O_{\Pr}(L^{-1}),\qquad B_{ij}=\{d_i,d_j\}.
\tag{1}
$$

The last bound follows from the exact identity $B=-\tfrac23P_0(H^2)-2P_4(H^2)$ and bounded Clifford degree projection on fixed-degree block polynomials. For an operator family, the row norm equals the column norm here because its entries are all Hermitian or all anti-Hermitian.

## Exact second degree identity

For homogeneous-parity Clifford factors $X_1,\ldots,X_r$, the number-operator product rule is

$$
\begin{aligned}
\mathcal N(X_1\cdots X_r)
={}&\sum_a X_1\cdots (\mathcal N X_a)\cdots X_r\\
&+2\sum_i\sum_{a<b}(-1)^{p_a+\cdots+p_{b-1}}
X_1\cdots(\partial_iX_a)\cdots(\partial_iX_b)\cdots X_r,
\end{aligned}
\tag{2}
$$

where $p_a$ is the parity of $X_a$. In particular $\mathcal N A=4A+4EI$, $\mathcal N d_i=3d_i$, and $\mathcal N h_{ij}=2h_{ij}$.

Define

$$
\begin{aligned}
\mathcal T_E=\sum_{i,j}\bigl(&h_{ij}d_iA d_j-d_i h_{ij}A d_j
+h_{ij}A d_i d_j-d_i A h_{ij}d_j\\
&+d_i d_jA h_{ij}+d_i A d_j h_{ij}\bigr).
\end{aligned}
$$

Applying (2) twice, discarding only terms with $A$ at an endpoint of the compressed word, and using $h_{ji}=-h_{ij}$ gives the exact identity

$$
\begin{aligned}
P_E\mathcal N^2(A^4)P_E=P_E\Bigl[&-60J
+64E\sum_i d_iA d_i\\
&+8\sum_{i,j}\bigl(d_i^2d_j^2-d_i d_jd_i d_j+d_i d_j^2d_i\bigr)\\
&+8\mathcal T_E-4\sum_{i,j}h_{ij}A^2h_{ij}\Bigr]P_E.
\end{aligned}
\tag{3}
$$

Here are explicit counts for the nontrivial coefficients. The first application is $16A^4+16EA^3$ plus twice the six words containing two copies of $A$ and two copies of $d_i$. The homogeneous part of the second application leaves $32+28=60$ copies of $\sum_i d_iA^2d_i$ under compression; this equals $-J$. Its scalar substitutions leave $64E\sum_i d_iA d_i$. The disjoint cross derivatives give the three four-gradient words with coefficients $8,-8,8$. Cross derivatives sharing one factor give $8\mathcal T_E$, after interchanging the two dummy labels. Cross derivatives sharing both factors give $-4\sum h_{ij}A^2h_{ij}$. This proves (3) without treating the noncommuting factors as scalar derivatives.

## Small remainder

All the non-four-gradient terms in (3) are $O_{\Pr}(L^{-1/2})$ in compressed operator norm, uniformly over $|E|\le E_*$ for fixed $E_*$. The bound uses the full eigenspace and therefore includes any degeneracy.

First,

$$
P_Ed_iA d_iP_E=P_Ed_i x_iP_E,\qquad
P_Eh_{ij}A^2h_{ij}P_E=-P_EC_{ij}^2P_E.
$$

Thus the first current is bounded by $\|d_{\rm row}\|\|x_{\rm col}\|=O_{\Pr}(L^{-1/2})$, while $\|\sum C_{ij}^2\|\le L\|C\|^2=O_{\Pr}(L^{-1})$. Also $\|J\|=O_{\Pr}(L^{-1})$.

In each term of $\mathcal T_E$, commute the single $A$ to the right endpoint. Each resulting summand contains either one $h_{ij}$, one $d$, and one $x$, or one $C_{ij}$ and two copies of $d$. Only finitely many placements occur. They all have the needed bound without commuting the remaining factors.

For an endpoint Hessian, use its row or column indexed by the ordered pair $(i,j)$:

$$
\left\|\sum_{i,j}h_{ij}^{\dagger}h_{ij}\right\|^{1/2}
\le\sqrt L\|H\|=O_{\Pr}(1).
$$

The complementary two-factor row or column has norm at most $\|d_{\rm col}\|\|x_{\rm col}\|=O_{\Pr}(L^{-1/2})$. For example,

$$
\sum_{i,j}(d_i x_j)^{\dagger}(d_i x_j)
\le\|d_{\rm col}\|^2\sum_jx_j^2.
$$

A Hessian between the two current factors is instead bounded directly by $\|d_{\rm row}\|\|H\|\|x_{\rm col}\|$. The endpoint $C$ case uses $\sqrt L\|C\|=O_{\Pr}(L^{-1/2})$ and a two-$d$ row or column of norm $O_{\Pr}(1)$. A middle $C$ is bounded by $\|d_{\rm row}\|\|C\|\|d_{\rm col}\|$. The antisymmetry in $(i,j)$ allows either matrix orientation and changes only a sign. These estimates cover every placement produced from $\mathcal T_E$.

## Four-gradient limit

Set

$$
T=\sum_{i,j}d_i d_jd_i d_j,\qquad
U=\sum_i d_iS d_i.
$$

The alternating product satisfies

$$
T+S^2=\sum_{i,j}d_i\{d_j,d_i\}d_j,
\qquad \|T+S^2\|\le\|d_{\rm row}\|\|B\|\|d_{\rm col}\|
=O_{\Pr}(L^{-1}).
\tag{4}
$$

Writing $S=sI+R'$ with $s=-4q$ and $R'=-2R$ gives

$$
U-S^2=\sum_i d_iR'd_i-SR',\qquad
\|U-S^2\|\le(\|d_{\rm col}\|^2+\|S\|)\|R'\|
=O_{\Pr}(L^{-1/2}).
\tag{5}
$$

Consequently the four-gradient contribution is

$$
8(S^2-T+U)=24S^2+O_{\Pr}(L^{-1/2})
=384I+O_{\Pr}(L^{-1/2})
\tag{6}
$$

in full physical operator norm.

Combining (3)–(6) and the exact first-degree identity $P_E\mathcal N(A^4)P_E=-2P_EJP_E$ proves

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G),\ |E|\le E_*}
\left\|P_E\bigl[\mathcal N(\mathcal N-1)((G-E)^4)-384I\bigr]P_E\right\|
=O_{\Pr}(L^{-1/2}).
\quad}
\tag{7}
$$

The expression has a scalar parameter $E$ before the degree operator acts. It is not $\mathcal N$ applied to a disorder-dependent spectral projection.

The second term in the [cubic channel polynomial](channel-fourth-algebra.md) therefore contributes $4608+o_{\Pr}(1)$ after multiplication by $L^2$, uniformly over all central eigenspaces. The subsequent [third-degree remainder bound](cubic-fourth-transfer-limit.md) completes the total value $7680$.

## Algebra diagnostic

The fresh finite-dimensional [probe](fourth_degree_probe.py) checks (3) and the first-degree identity on complete eigenspaces, including degenerate ones, at $L=6,10$ with fixed seeds. The largest second-degree discrepancies are $5.46\times10^{-13}$ and $1.25\times10^{-12}$, respectively. The [data](fourth-degree-probe.json) retain the seeds and errors. Reproduce with `uv run --with numpy python research/syk-strong-subsystem-eth/work/fourth_degree_probe.py`. This diagnostic checks the exact algebraic signs; the proof and its uniform asymptotic estimates are analytic.
