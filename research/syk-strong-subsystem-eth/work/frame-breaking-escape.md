# Near-zero escape across a prescribed Majorana frame

Status: complete proposed iid all-eigenstate result, awaiting independent review. A sufficiently large but fixed number of prescribed orthonormal Majorana probes forces positive average eigenstate mass outside the actual breaking interval $|V|<1$. For a growing sublinear number of probes, their average squared breaking strength converges to $4$, uniformly over the entire exact selected spectrum. This improves the previously tiny cutoff for a probe average, not for one prescribed probe. It does not give vanishing near-zero mass, vanishing phase rigidity, or subsystem ETH.

The [entry](../ENTRY.md) was read in full. The input is the realized current-Gram information from [uniform-breaking-strength.md](uniform-breaking-strength.md). The new step is a common Gaussian construction of an orthonormal frame: the normalization event is shared by every eigenstate and is therefore not multiplied by the exponential eigenstate count.

## Realized Gram and prescribed frame

Keep $K=\sqrt N H_N$ and

$$
D(v)=\tfrac12[\gamma(v),K],
\qquad V(v)=\tfrac12(K-\gamma(v)K\gamma(v)),
\qquad \|V(v)\psi\|^2=v^{\mathsf T}M_\psi v,
$$

where $M_\psi$ is the real positive current Gram. The retained iid event has failure at most $Ce^{-cN}$ and is spin invariant. On it,

$$
0\le M_\psi\le B^2I,
\qquad
\left|N^{-1}\operatorname{Tr}M_\psi-4\right|\le C N^{-1/2}
\tag{1}
$$

for every normalized state. The constant $B$ is fixed; the prior explicit choice is $B=(532\cdot3)$. In particular $\operatorname{Tr}M_\psi\ge3N$ and $\|V(v)\|\le B$ for sufficiently large $N$.

Let $v_1,\ldots,v_m$ be any prescribed orthonormal real directions. They may depend on $N$ but not on the disorder. For an exact eigenstate $\psi_j$, define

$$
S_{j,m}=\frac1m\sum_{a=1}^m\|V(v_a)\psi_j\|^2,
\qquad
p_{j,a}(\delta)=\langle\psi_j,\mathbf1_{\{|V(v_a)|\ge\delta\}}\psi_j\rangle.
\tag{2}
$$

The selected spectrum is simple almost surely, so its $D_N=2^{N/2-1}$ eigenstate rays represent all normalized eigenvectors up to phase. The assertions below include every energy.

## One shared random frame

Condition on a realization satisfying (1). Let $G$ be an $N\times m$ matrix with independent real entries $\mathcal N(0,1/N)$, and put

$$
R=G^{\mathsf T}G,\qquad U=GR^{-1/2}.
\tag{3}
$$

For $m<N$, $R$ is invertible almost surely and the columns of $U$ form a Haar orthonormal frame. For any $M\succeq0$,

$$
\operatorname{Tr}(U^{\mathsf T}MU)
=\operatorname{Tr}\bigl(R^{-1}G^{\mathsf T}MG\bigr).
\tag{4}
$$

If $R\preceq\Gamma I$, positivity gives a lower bound of $\Gamma^{-1}\operatorname{Tr}(G^{\mathsf T}MG)$. The same single matrix $R$ is used for the entire eigenstate family.

### Gaussian quadratic lower tail

Let $M$ satisfy $0\le M\le B^2I$ and $\operatorname{Tr}M\ge3N$. Write the columns of $G$ as $g_a/\sqrt N$ with $g_a$ standard Gaussian. For $\theta>0$,

$$
\mathbb E_G e^{-\theta\sum_a g_a^{\mathsf T}Mg_a}
=\det(I+2\theta M)^{-m/2}
\le(1+2\theta B^2)^{-3Nm/(2B^2)}.
$$

The last inequality follows from concavity of $\log(1+2\theta x)$ between $0$ and $B^2$. Choosing $\theta=1/(4B^2)$ in the Chernoff bound yields

$$
\boxed{
\Pr_G\left[\operatorname{Tr}(G^{\mathsf T}MG)<2m\right]
\le e^{-c_0Nm/B^2},
\qquad c_0=\tfrac32\log(3/2)-\tfrac12>0.
}
\tag{5}
$$

Union over the realized $D_N$ eigenstate Gram matrices costs only $D_N$ in this bound.

### Shared normalization event

Independently of which state Grams are tested,

$$
\Pr_G[R\npreceq(4/3)I]
\le33^m e^{-\kappa_0N},
\qquad \kappa_0=\tfrac12\bigl(1/6-\log(7/6)\bigr)>0.
\tag{6}
$$

To verify this directly, take a $1/16$ net of the unit sphere in $\mathbb R^m$ with at most $33^m$ points. For every fixed net vector $y$, $\|Gy\|^2$ is $\chi_N^2/N$, whose upper tail at $7/6$ is at most $e^{-\kappa_0N}$. The positive quadratic-form net inequality then gives $\|R\|\le(1-2/16)^{-1}(7/6)=4/3$.

Equation (6) is not union-bounded over the eigenstates. Multiplying it by $D_N$ would discard the main gain of the common-frame construction.

## A fixed finite family reaches cutoff one

Choose once and for all

$$
m_0=\left\lceil\frac{B^2[(\log2)/2+1]}{c_0}\right\rceil.
\tag{7}
$$

For any fixed $m\ge m_0$, (5), the eigenstate union and (6) imply, for sufficiently large $N$,

$$
\Pr_G\left[
\min_j\frac1m\operatorname{Tr}(U^{\mathsf T}M_{\psi_j}U)\ge\frac32
\ \middle|\ H_N\right]\ge1-C_me^{-cN}.
\tag{8}
$$

The factor $3/2$ is $(3/4)\cdot2$ from (4). Rotating the conditioned Hamiltonian by a Haar spin rotation identifies this random frame with any prescribed orthonormal frame, while preserving the actual iid law and the good event. Therefore

$$
\boxed{
\Pr\left[\min_j S_{j,m}\ge\frac32\right]
\ge1-C_me^{-cN}.
}
\tag{9}
$$

The number $m_0$ is finite and independent of $N$, but extremely large with the unoptimized Jacobian constant. The assertion is asymptotic in sizes large enough to contain that frame. No favorable finite numerical value of $m_0$ is claimed.

Using the same uniform bound $\|V(v_a)\|\le B$,

$$
\|V(v_a)\psi_j\|^2
\le1+(B^2-1)p_{j,a}(1).
$$

Thus (9) proves an actual near-zero projection statement at the requested cutoff:

$$
\boxed{
\max_j\frac1m\sum_{a=1}^m
\langle\psi_j,\mathbf1_{\{|V(v_a)|<1\}}\psi_j\rangle
\le1-\frac1{2(B^2-1)}
}
\tag{10}
$$

with failure $C_me^{-cN}$. The result is after the supremum over exact eigenstates. It also holds for every energy-dephased density matrix by convexity. It gives no uniform lower bound on $p_{j,a}(1)$ for an individual fixed $a$.

## A growing sublinear frame has mean strength four

There is a sharper asymptotic version. For any deterministic integer sequence

$$
m_N\longrightarrow\infty,\qquad m_N=o(N),
$$

the same prescribed-frame argument gives

$$
\boxed{
\sup_j|S_{j,m_N}-4|
\le C_Bm_N^{-1/2}
+C\sqrt{\frac{m_N+\log N}{N}}
+CN^{-1/2}
}
\tag{11}
$$

on events of probability tending to one. One may take failure at most $Ce^{-cN}+CN^{-2}$ for sufficiently large $N$.

Here are the quantitative details. On (1), $\mu_j=\operatorname{Tr}M_{\psi_j}/N\in[3,5]$. The Gaussian quadratic-form moment generating function, using $\operatorname{Tr}M^2\le B^2\operatorname{Tr}M$, gives for $0<t\le1$

$$
\Pr_G\left[
\left|\frac1m\operatorname{Tr}(G^{\mathsf T}M_{\psi_j}G)-\mu_j\right|>t
\right]
\le2e^{-cNm t^2/B^2}.
\tag{12}
$$

This follows by expanding the centered Gaussian determinant for $|\theta|\le(4B^2)^{-1}$; its logarithm is bounded by a constant times $m\theta^2\operatorname{Tr}M^2$. Take $t=C_B/\sqrt m$ with a sufficiently large fixed $C_B$. Once $m$ is large enough that $t\le1$, the union over $D_N$ states has exponentially small failure.

A $1/4$ net in $\mathbb R^m$ and the two-sided chi-square tail also give

$$
\|R-I\|\le C\sqrt{\frac{m+\log N}{N}}
\tag{13}
$$

with failure $CN^{-2}$. For example, use at most $9^m$ net points and the scalar threshold $C\sqrt{(m\log9+\log N)/N}$, then the self-adjoint quadratic-form net inequality. Again this is one shared event. Its right side tends to zero when $m=o(N)$, so (4) bounds each Haar-frame average between its Gaussian average divided by $1+\|R-I\|$ and by $1-\|R-I\|$. Equations (1), (12) and (13) prove (11), and iid rotation invariance removes the auxiliary frame.

For every fixed $0<\delta<2$, the deterministic spectral inequality

$$
S_{j,m}\le\delta^2+(B^2-\delta^2)\frac1m\sum_a p_{j,a}(\delta)
$$

therefore implies

$$
\boxed{
\inf_j\frac1{m_N}\sum_{a=1}^{m_N}p_{j,a}(\delta)
\ge\frac{4-\delta^2-o_{\Pr}(1)}{B^2-\delta^2}.
}
\tag{14}
$$

In particular, at $\delta=1$, every exact eigenstate has average outside mass at least $(3-o_{\Pr}(1))/(B^2-1)$. A fixed positive fraction of the prescribed probes consequently have outside mass bounded below by another fixed positive constant. The fraction and threshold are uniform in the selected eigenstate.

## Quantifier and limit

These conclusions concern prescribed frames, not directions or frames optimized after observing $H_N$. They are uniform over all exact eigenstates because the quadratic-form tail gains a factor $m$ in its exponent while the orthonormalization failure is common to the whole state family.

The principal improvement over the one-direction theorem is the cutoff: (10) addresses the full $|V|<1$ near-zero projection, at the price of averaging over a fixed finite set of probes. It is a statement about $\max_j m^{-1}\sum_a\langle P_a\rangle_j$. It does not control $m^{-1}\sum_a\max_j\langle P_a\rangle_j$; different directions may have different exceptional eigenstates.

The geometric partner Gram already supplies useful averaged phase-rigidity bounds without this current argument. No vanishing one-direction rigidity or local diagonal is inferred here. To resolve those quantities, one still needs to prevent a full eigenstate from concentrating in the near-zero subspace of one prescribed breaking block, or to control the relevant correlated sign-reversed overlap directly.
