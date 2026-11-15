# Cubic outlier avoidance under coherent Clifford dressing

Status: complete proposed derivation, awaiting independent review. Every eigenstate of either actual diagonal cavity bath remains exponentially nearly orthogonal to the cubic outlier space after arbitrary coherent Clifford dressing through a sufficiently small fixed fraction of all Majorana labels. The eigenstate index and all dressing coefficients may be chosen after seeing the cubic disorder. This strengthens individual bath-eigenvector avoidance, but does not bound outlier weight for an unrestricted eigenvector of the full coupled Hamiltonian.

The [entry](../ENTRY.md) was reread in full. The proof uses the exponential outlier-rank estimate from [small-rank-bath-leakage.md](small-rank-bath-leakage.md) and the raw random-spin matrix-coefficient moment in [He, Section 3, equation labeled `lll`](../input/arxiv-2609.35024v1/source/SYK_delocalization.tex). It applies that moment to an orthonormal basis of each entire dressing space, rather than summing estimates over a possibly ill-conditioned collection of dressed vectors. No exact diagonalization is needed.

## Actual bath and outlier projection

Let $L=N-2=8k$ and $d=2^{L/2-1}$. In the one-mode cavity decomposition, let

$$
A=(H_0+K)_+,
\qquad D=(H_0-K)_-,
\qquad C:\mathcal H_b^-\longrightarrow\mathcal H_b^+
$$

be the two actual diagonal baths and the normalized complex cubic coupling. The pair $(H_0,K)$ is independent of $C$. Its joint law is invariant under bath spin conjugation: the degree-four and degree-two Gaussian coefficient spaces each rotate orthogonally, with their separate physical normalizations preserved.

Fix $0<\delta<1$ and define the exact outlier projections

$$
P_+=\mathbf1_{\{\operatorname{dist}(CC^*,\{0,2\})>\delta\}},
\qquad
P_-=\mathbf1_{\{\operatorname{dist}(C^*C,\{0,2\})>\delta\}}.
\tag{1}
$$

These are the coupling-invariant singular-value outliers, not the main dark branch near zero. The preceding moment theorem supplies constants $\kappa_\delta,c_\delta>0$ such that

$$
\Pr\left[
\max_{\epsilon=\pm}\frac{\operatorname{rank}P_\epsilon}{d}
>e^{-\kappa_\delta L}
\right]\le C_\delta e^{-c_\delta L}.
\tag{2}
$$

Reducing $\kappa_\delta$ absorbs harmless fixed prefactors. Both actual mixed bath blocks have simple spectrum almost surely, as already witnessed by a rationally independent quadratic bath with quartic coefficients set to zero. Write their eigenvectors as $u_j^+\in\mathcal H_b^+$ and $u_j^-\in\mathcal H_b^-$, respectively.

## Coherent dressing space

For an integer $s\ge0$, a source parity $\epsilon\in\{+,-\}$, a target parity $\zeta\in\{+,-\}$, and an actual bath eigenvector $u_j^\epsilon$, define

$$
\mathcal Q_{j,s}^{\epsilon\to\zeta}
=\operatorname{span}\left\{
\Gamma_Su_j^\epsilon:
|S|\le s,\quad (-1)^{|S|}\epsilon=\zeta
\right\}\subset\mathcal H_b^\zeta.
\tag{3}
$$

Let $Q_{j,s}^{\epsilon\to\zeta}$ denote its orthogonal projector. Hermitian phases on the Majorana monomials do not affect the span. The space contains every operator polynomial of the indicated Clifford degrees applied to the eigenvector, with arbitrary complex coefficients. Odd dressings are allowed and reverse bath parity.

For $0<\alpha<1/2$, put

$$
s_L=\lfloor\alpha L\rfloor,
\qquad
h(\alpha)=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha).
$$

The elementary support count gives

$$
\operatorname{rank}Q_{j,s_L}^{\epsilon\to\zeta}
\le K_L:=\sum_{r=0}^{s_L}\binom Lr
\le e^{Lh(\alpha)}.
\tag{4}
$$

Linear dependence among the dressed vectors can only decrease this rank. More importantly, the entire space transforms covariantly under spin rotations: rotations preserve Clifford degree and parity, while the simple ordered bath eigenprojector rotates by conjugation. Consequently

$$
Q_{j,s}^{\epsilon\to\zeta}(U H_0U^*,UKU^*)
=UQ_{j,s}^{\epsilon\to\zeta}(H_0,K)U^*.
\tag{5}
$$

Phases of the chosen eigenvectors drop out of this relation.

## Uniform avoidance theorem

Choose any fixed $\alpha>0$ such that $h(\alpha)<\kappa_\delta$. There are constants $\eta_{\delta,\alpha},c_{\delta,\alpha}>0$ for which

$$
\boxed{
\Pr\left[
\max_{\epsilon,\zeta\in\{+,-\}}\max_{1\le j\le d}
\left\|P_\zeta Q_{j,s_L}^{\epsilon\to\zeta}\right\|^2
>e^{-\eta_{\delta,\alpha}L}
\right]
\le C_{\delta,\alpha}e^{-c_{\delta,\alpha}L}.
}
\tag{6}
$$

For example, any fixed $\eta_{\delta,\alpha}<\kappa_\delta-h(\alpha)$ is admissible for sufficiently large $L$, with adjusted constants.

The maximum covers every eigenvector of $A$ and $D$, at every energy, and both parity choices for the dressing. On the event in (6), every unit vector $x$ in any of those spaces obeys $\|P_\zeta x\|^2\le e^{-\eta L}$. Both the index $j$ and the coefficients defining $x$ may depend on all three realized coefficient families $(H_0,K,C)$. Only the space construction itself uses the independent bath eigenvector and the complete low-degree Clifford family.

### Random-spin proof

Condition first on the cubic coupling, hence on fixed projections $P_\pm$ obeying (2). Independently draw the random spin unitary $U$ constructed in the supplied He source. For arbitrary deterministic unit vectors $v,w$ in a bath parity sector, its raw matrix-coefficient estimate reads, in the present dimension convention,

$$
\mathbb E_U|\langle v,Uw\rangle|^{2k}
\le d^{-k}
\left(1+\frac{2(L-2)}k\right)^{k(k-1)/2}.
\tag{7}
$$

This bound precedes the source's eigenvector union argument and does not require $v$ or $w$ to be an eigenvector. The source unitary preserves the bath Hamiltonian law and Clifford degree. The same invariance therefore holds for the actual mixed pair $(H_0,K)$; no theorem for a deformed random-matrix ensemble is being assumed.

Set $t=b\sqrt{L\log L}$ and take the integer $k=4b\sqrt{L/\log L}+O(1)$. Markov's inequality in (7) gives

$$
\Pr_U\left[
|\langle v,Uw\rangle|>d^{-1/2}e^t
\right]
\le\exp[-(4b^2+o(1))L].
\tag{8}
$$

Now also condition on $(H_0,K)$. Choose an orthonormal basis of each realized space (3), and an orthonormal basis of each $P_\zeta$. These are fixed vectors when applying (8). There are at most $4d^2K_L$ relevant pairs of basis vectors, allowing both source baths and both target parities. Choose a sufficiently large fixed $b$ so that (8) absorbs this exponential count. With conditional failure at most $Ce^{-cL}$, all those overlaps satisfy the displayed bound simultaneously.

For each space with basis $w_1,\ldots,w_q$ and target projection $P_\zeta$ of rank $R_\zeta$, this implies

$$
\begin{aligned}
\|P_\zeta UQ_{j,s_L}^{\epsilon\to\zeta}U^*\|^2
&\le\operatorname{Tr}\big(P_\zeta UQ_{j,s_L}^{\epsilon\to\zeta}U^*\big)\\
&\le\frac{R_\zeta q}{d}
e^{2b\sqrt{L\log L}}\\
&\le\exp\left[-(\kappa_\delta-h(\alpha))L
+2b\sqrt{L\log L}\right].
\end{aligned}
\tag{9}
$$

This step is a trace bound for two orthogonal projections. It does not require the original vectors $\Gamma_Su_j$ to be orthogonal or well conditioned.

Finally, spin invariance of $(H_0,K)$, its independence of the fixed cubic draw, and covariance (5) identify the rotated family with the original one in distribution. Average over the conditioning and add the failure in (2). The sublinear correction in (9) proves (6).

The same argument works for any spin-covariant, bath-measurable family of at most $e^{b_0L}$ subspaces, each of rank at most $e^{aL}$, whenever $a<\kappa_\delta$. It is the rank of each entire subspace, not the number of vectors in a nonorthogonal generating frame, that enters (9).

## Consequence for a full coupled eigenvector

Let $\mathsf P=\operatorname{diag}(P_+,P_-)$ be the full cavity outlier lift. For any choice of one dressing space in each target parity, let $\mathsf Q$ be their direct-sum projection. Equation (6) gives $\|\mathsf P\mathsf Q\|\le e^{-\eta L/2}$ simultaneously for all choices. Thus every normalized full-sector vector $\psi$, including an exact eigenvector selected after all disorder, obeys

$$
\boxed{
\|\mathsf P\psi\|
\le e^{-\eta L/2}+\|(I-\mathsf Q)\psi\|.
}
\tag{10}
$$

In particular, outlier weight at least $\varepsilon>0$ forces distance at least $\sqrt\varepsilon-e^{-\eta L/2}$ from every such pair of dressed bath states. A low-degree dressing of a bath eigenstate cannot explain a full eigenvector's substantial outlier component, even if the bath eigenstate and dressing are chosen adaptively.

Equation (10) is a conditional complexity exclusion, not an estimate of that distance for an arbitrary full eigenvector. Resolvents of the diagonal baths can mix exponentially many bath eigenstates and are not bounded-degree Clifford operators. The exact cavity equation therefore does not put an unrestricted full eigenvector into one of the spaces (3).

## Why rank-only repeated observability cannot replace this geometry

The preceding result uses covariant spaces anchored at actual independent bath eigenstates. Small rank alone does not give a short observability argument, even if one keeps every occurrence of the same bath matrix rather than replacing later occurrences by independent draws.

Fix a deterministic unit vector $u$ in a parity sector and define the deterministic word space

$$
\mathcal V_m(u)=\operatorname{span}\{
\Gamma_Su:|S|\le4m,\ |S|\text{ even}
\},\qquad P_m=\operatorname{proj}_{\mathcal V_m(u)}.
\tag{11}
$$

For $m=\lfloor\beta L\rfloor$ with $4\beta<1/2$,

$$
\frac{\operatorname{rank}P_m}{d}
\le2\exp\left[-\left(\frac{\log2}{2}-h(4\beta)\right)L\right].
\tag{12}
$$

This is exponentially small for sufficiently small fixed $\beta$. Yet for every quartic Hamiltonian $G$, let $B=P_mGP_m$ on its range and $T=P_m^\perp GP_m$. Since a product of $j$ quartic monomials has degree at most $4j$,

$$
B^ju=G^ju\quad(0\le j\le m),
\qquad
TB^ju=0\quad(0\le j<m).
\tag{13}
$$

Consequently the truncated observability Gramian has an exact kernel through a linear number of steps:

$$
\boxed{
\left(\sum_{j=0}^{m-1}B^jT^*TB^j\right)u=0.
}
\tag{14}
$$

The positive-fraction leakage theorem applies to these same deterministic projections, so (14) is compatible with order-one leakage on a fixed fraction of their directions. Iterating that fraction estimate on a surviving subspace would silently lose the needed bath independence; the exact calculation (13) shows how strongly the surviving subspace can correlate with the same bath.

There is also a finite-time form. Since $P_m^\perp G^ju=0$ for $j\le m$, Taylor's formula with the unitary integral remainder gives

$$
\|P_m^\perp e^{-itG}u\|
\le\frac{(|t|\|G\|)^{m+1}}{(m+1)!}.
\tag{15}
$$

On any event $\|G\|\le C\sqrt L$, choosing a sufficiently small constant $a=a(\beta,C)>0$ gives leakage at most $e^{-c_\beta L}$ uniformly for $|t|\le a\sqrt L$. The usual Gaussian matrix-series norm tail makes that norm event high probability for sufficiently large fixed $C$. Thus a rank-only finite-time observability lower bound also fails at this time scale. This construction is a method obstruction; it is not the actual cubic outlier projection.

The new theorem avoids precisely this arbitrary-seed loophole for every subspace anchored at a bath eigenstate. The remaining step is to prove that a full eigenvector with large cubic-outlier weight must admit some comparably controlled representation, or to obtain a quantitative joint compressed-spectrum estimate directly. Neither follows from the present rank, leakage, or dressing estimate.
