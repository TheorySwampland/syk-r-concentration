# Fourth-chaos overlap structure

Status: exact support counting, an asymptotic normalized Hilbert–Schmidt variance, and elimination of the lower Clifford grades are proved below. Together with the companion [operator proof](fourth-chaos-operator.md), they establish $\mathbb E\|J^{[4]}\|_{\mathrm{op}}^2=O(N^{-3})$ and a uniform broad-central limit for the second-derivative current. This does not establish spectral-channel mass decay. The derivations await independent review.

The complete entry was reread at baseline `a664dad`. The present target is the unresolved fourth Gaussian chaos in the uniform fourth-transfer algebra, not a new finite-time endpoint refinement.

## Quantity

Use the notation of [channel-fourth-algebra.md](channel-fourth-algebra.md):

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\quad M=\binom N4,
\quad d_i=\tfrac12[\gamma_i,G],
\quad J=\sum_i[G,d_i]^2.
$$

Write $J^{[4]}$ for its fourth homogeneous Gaussian chaos and $P_s$ for Clifford degree projection. Because $[G,d_i]$ has degrees one and five, its square, and hence $J^{[4]}$, has only degrees zero, four, and eight.

The symmetric coefficient of the quadratic Gaussian polynomial $[G,d_i]$ is

$$
[G,d_i]=M^{-1}\sum_{I,K}g_Ig_K C_i(I,K),
$$

$$
C_i(I,K)=
\begin{cases}
(\mathbf1_{i\in K}-\mathbf1_{i\in I})\gamma_i\Gamma_I\Gamma_K,
&|I\cap K|\text{ odd},\\
-2\mathbf1_{i\in I\cap K}\gamma_i\Gamma_I\Gamma_K,
&|I\cap K|\text{ even}.
\end{cases}
\tag{1}
$$

For four distinct quartic supports $I_1,\ldots,I_4$, the coefficient of $g_{I_1}g_{I_2}g_{I_3}g_{I_4}$ in $J^{[4]}$ is

$$
\frac4{M^2}\sum_i\sum_{\{ab\}\sqcup\{cd\}=\{1,2,3,4\}}
\{C_i(I_a,I_b),C_i(I_c,I_d)\},
\tag{2}
$$

where the inner sum runs over the three pair partitions. The factor four accounts for the two orderings within each pair in the original quadratic polynomial.

## Support bound and lower-grade elimination

Every coefficient of a fourth Gaussian Wick monomial is a bounded multiple of $M^{-2}$ times one Clifford monomial. The bound is independent of $N$: the root $i$ lies in the union of the four quartets, and only finitely many orderings and roots are possible. This remains true when some Gaussian indices repeat.

If the output Clifford degree is $s$, the union of the four quartic supports contains at most $(16+s)/2$ labels. Indeed every label outside their symmetric difference occurs at least twice among the sixteen incidences. Gaussian Wick orthogonality, including at most a fixed factorial for repeated indices, therefore gives

$$
\boxed{
\mathbb E\|P_0J^{[4]}\|_{2,\tau}^2=O(N^{-8}),\qquad
\mathbb E\|P_4J^{[4]}\|_{2,\tau}^2=O(N^{-6}),\qquad
\mathbb E\|P_8J^{[4]}\|_{2,\tau}^2=O(N^{-4}).
}
\tag{3}
$$

The fixed-degree coefficient inequality from the supplied [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex) gives $\|A_4\|\leq C N\|A_4\|_{2,\tau}$. Consequently

$$
\boxed{
\|N P_4J^{[4]}\|_{L^2(\Pr;\mathrm{op})}=O(N^{-1}),
\qquad
\|N P_0J^{[4]}\|_{L^2(\Pr;\mathrm{op})}=O(N^{-3}).
}
\tag{4}
$$

Thus only the degree-eight component can obstruct the physical operator-norm limit needed in the fourth-transfer calculation. Equation (4) is a uniform operator statement, not merely a normalized trace statement.

## Exact leading variance

The leading term in (3) comes from unions of twelve labels. At this union size each label occurs once or twice. A label occurring three or four times would force output degree greater than eight, which is absent. Represent each of the four quartic supports by a vertex and each twice-occurring Majorana label by an edge. The resulting loop-free multigraph has four vertices and four edges.

For a nonzero contribution in (2), a pair partition requires an overlap within each pair and a root shared across the two pairs. The odd degree-five outputs must also overlap to survive their anticommutator. Disconnected graphs therefore contribute zero. The remaining possibilities reduce to a four-cycle, a triangle with a pendant edge, or a doubled edge with pendant attachments. Direct substitution in (1)–(2) gives:

| Overlap graph | Number of labeled graphs | Absolute coefficient before $M^{-2}$ | Label-assignment denominator |
| --- | --- | --- | --- |
| Four-cycle | $3$ | $32$ | $(2!)^4=16$ |
| Doubled edge, with one pendant attached to each endpoint | $12$ | $16$ | $2!(3!)^2=72$ |
| Triangle with a pendant | $12$ | $0$ | Irrelevant |
| Other graph | — | $0$ | Irrelevant |

For a four-cycle there are two contributing pair partitions and two choices of the root in each; their signs agree after fixing the output Clifford orientation. For the doubled-edge graph there is one contributing pair partition and two choices of root. In the triangle-with-pendant case the two root choices have opposite signs. This explains the three nontrivial rows without an asymptotic approximation.

The denominators count indistinguishable shared labels and indistinguishable labels unique to each quartet. Four-cycle vertices each have two unique labels. In the doubled-edge graph the two central vertices each have one unique label and the two pendant vertices each have three.

Four distinct quartets with a fixed labeled overlap graph have $(N)_{12}$ assignments divided by that denominator. Divide by $4!$ to pass from labeled to unordered Gaussian indices. Since a product of four distinct standard Gaussians has squared mean one, the union-twelve contribution is exactly

$$
\frac{(N)_{12}}{24M^4}
\left(\frac{3\cdot32^2}{16}+\frac{12\cdot16^2}{72}\right)
=\frac{88}{9}\frac{(N)_{12}}{M^4}.
\tag{5}
$$

Repeated Gaussian indices cannot add a union-twelve contribution. With one repeated quartet the three distinct quartets would have to be disjoint to reach twelve labels, and (1)–(2) then vanish. All remaining configurations have at most eleven labels and contribute $O(N^{-5})$.

Since $M\sim N^4/24$, this proves

$$
\boxed{
\mathbb E\|J^{[4]}\|_{2,\tau}^2
=\frac{3\,244\,032}{N^4}+O(N^{-5})
=\frac{384^2\cdot22}{N^4}+O(N^{-5}).
}
\tag{6}
$$

The calculation applies to the full normalized trace and to either parity-sector normalized trace: distinct Gaussian Wick monomials are orthogonal in disorder, and each surviving coefficient multiplies a unit-square Clifford monomial.

The exact enumeration script [fourth_chaos_count.py](fourth_chaos_count.py) and its [rational output](fourth-chaos-count.json) retain the finite graph calculation. It finds fifteen nonzero labeled graphs and the weight sum $704/3$ appearing in (5).

## Exact operator decomposition

The companion [Hessian argument](fourth-chaos-operator.md) proves the deterministic identity

$$
P_8J=4P_8\operatorname{Tr}_{\mathrm{aux}}H^4+P_8Q,
\qquad
H_{ij}=\partial_jd_i,
\qquad
Q=\sum_{i,j}[G,H_{ij}]^2.
\tag{7}
$$

The identity includes all smaller-union configurations. At union size twelve, its first term is precisely the four-cycle contribution, and its second term is the doubled-edge/opposite-pendant contribution. In particular, the latter is not a disconnected square of $R_4=P_4(G^2)$.

The same record proves

$$
\mathbb E\left\|\Pi_4^{\mathrm{Gauss}}\operatorname{Tr}_{\mathrm{aux}}H^4\right\|_{\mathrm{op}}^2
=O(N^{-3}).
$$

Thus the cycle contribution is small in physical operator norm after multiplication by $N$. Its proof uses a sparse cyclic derivative frame and explicitly bounds the lower-Clifford-degree correction to partial-trace cyclicity. The same record closes the commutator-square contribution using a centered third-derivative Gram estimate. The crucial gain comes from comparing Wick-normal-ordered Clifford trace moments to a scalar tall Gaussian array whose vectorized covariance is $O(N^{-3})$; it does not come from (6) alone.

Combining the two degree-eight bounds with (4) gives

$$
\boxed{\mathbb E\|J^{[4]}\|_{\mathrm{op}}^2=O(N^{-3}).}
\tag{8}
$$

## Uniform central current limit

The exact Wick decomposition from the earlier algebra note is

$$
J=j_NI+2j_N(q-1)I+c_{4,N}R_4+c_{8,N}S_8+J^{[4]},
$$

where

$$
Nj_N=256+O(N^{-1}),\qquad
Nc_{4,N}=192+O(N^{-1}),\qquad
Nc_{8,N}=1536/N+O(N^{-2}),
$$

and $S_8=G^2-qI-R_4$. For every fixed $R<\infty$, let $P_R=\mathbf1_{[-R,R]}(G)$. The coefficient chi-square gives $\|q-1\|_{L^2}=O(N^{-2})$, the [quartic-square theorem](quartic-square-channel.md) gives $\|R_4\|_{L^2(\mathrm{op})}=O(N^{-1/2})$, and $\|P_RG^2P_R\|\leq R^2$. Equation (8) therefore proves

$$
\boxed{
\left\|P_R(NJ-256I)P_R\right\|_{L^2(\Pr;\mathrm{op})}
=O_R(N^{-1/2}).
}
\tag{9}
$$

This is uniform over every coherent vector in the entire fixed central band, and hence over every central eigenstate and every smaller resonant source window. It settles the previously unestimated fourth-chaos contribution to this current.

The first Clifford-number-operator term in the rescaled fourth cubic transfer moment is $12N\langle J\rangle$. Equation (9) identifies its uniform limit as $3072$. The remaining degree-operator terms must still be controlled before asserting the full fourth-transfer value $7680$.

## Finite-size diagnostic

The script [fourth_chaos_probe.py](fourth_chaos_probe.py) retains a small diagnostic and [its output](fourth-chaos-probe.json). It uses the exact identity

$$
\begin{aligned}
J=\frac N4\bigl[&\Sigma_1(G^4)+(1-4\nu_4)G^4
+G^2\Sigma_1(G^2)+\Sigma_1(G^2)G^2\\
&+4G\Sigma_1(G^2)G
-2G\Sigma_1(G^3)-2\Sigma_1(G^3)G\bigr],
\qquad\nu_4=1-8/N,
\end{aligned}
$$

obtained by expanding $J=\tfrac14\sum_i(\operatorname{ad}_G^2\gamma_i)^2$. At $N=10$ it agrees with the direct positive-current construction to $7.2\times10^{-15}$. The retained checks also cover Hermiticity, the quartic single-channel eigenvalue, and positivity of $J$.

There is one disorder sample per size. The operator norm in the central column is the compression to $|G|\leq1$, not a diagonal-eigenbasis statistic.

| Bath size | $\|N J^{[4]}\|$ | $\|N P_{[-1,1]}J^{[4]}P_{[-1,1]}\|$ | $\|N J^{[4]}\|_{2,\tau}$ |
| --- | --- | --- | --- |
| $10$ | $50.2953$ | $36.5432$ | $27.2494$ |
| $14$ | $104.8054$ | $35.6296$ | $43.9255$ |
| $18$ | $136.6248$ | $49.3330$ | $45.4839$ |
| $22$ | $119.5410$ | $54.0525$ | $42.1850$ |

These small sizes do not establish an asymptotic rate or an obstruction. In particular the large finite-size corrections in the exact falling-factorial expression (5) make a rate fit inappropriate. The graph calculation, rather than this table, establishes the normalized Hilbert–Schmidt asymptotic.

## Channel scope

The present calculation resolves which fourth-chaos components must be controlled to obtain the uniform second-derivative current limit. It does not by itself establish the full fourth cubic transfer moment $7680$, higher operator-valued moments, a non-atomic operator-valued transfer law, or decay of the spectral-channel masses $\rho_1,\rho_2$. Those steps must retain coherent source-vector control; the scalar tracial law alone does not provide it.
