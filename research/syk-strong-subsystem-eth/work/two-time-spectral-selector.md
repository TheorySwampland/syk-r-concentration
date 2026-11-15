# Two time comparison for an adaptive spectral selector

Status: the finite-noise dephasing bound now gives an actual two-time comparison between the same disorder-dependent spectral selector at two OU times. For rank one, normalized projector overlap decays at rate $(\log2/6+o(1))N/\log N$. This includes arbitrary measurable eigenstate selection rules and gives a sharp finite-noise criterion for the original fixed-subsystem bad event, without differentiating its hard selectors. The criterion retains the necessary $D^{-1}$ scale and does not yet bound its noise energy. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. The input is [finite-noise-dephasing.md](finite-noise-dephasing.md), including its averaged trace-norm estimate from the supplied fixed-direction eigenvector theorem. Time below is coefficient OU time, not Hamiltonian evolution time.

## Setup and uniform flatness input

Write

$$
M=\binom N4,\qquad D=2^{N/2-1},\qquad
J_s=e^{-s}J+\sqrt{1-e^{-2s}}G,
$$

where $J,G$ are independent standardized Gaussian coefficient vectors. Set $\mathcal D_J=\mathcal D_{H(J)}$ and $\tau=D^{-1}\operatorname{Tr}$. The preceding record proves, for every deterministic matrix $X$,

$$
\mathbb E\|\mathcal D_G X\|_{2,\tau}^2
\le\Lambda_N\|X\|_{1,\tau}^2,
\qquad
1\le\Lambda_N\le e^{C\sqrt{N\log N}}.
\tag{1}
$$

The original coefficient norm event is

$$
\mathcal G_N=\{|J|^2\le4M\},
\qquad \Pr(\mathcal G_N^c)\le e^{-cM}.
$$

Consider any measurable matrix-valued function $X(J)$ with finite Gaussian squared Hilbert–Schmidt norm, satisfying

$$
\mathcal D_JX(J)=X(J),\qquad
\operatorname{rank}X(J)\le R,\qquad
X(J)=0\text{ on }\mathcal G_N^c.
\tag{2}
$$

It may use all the original disorder, exact eigenstates, and hard spectral or amplitude selectors. The function $X$ is fixed before drawing the pair $(J,J_s)$; it is evaluated by the same rule at each endpoint. No rotation-invariance condition on this selection rule is required.

## A subexponential likelihood cost suffices

The previous finite-noise theorem kept a Gaussian density norm bounded by a constant. For an exponentially small rank ratio, a subexponential cost is enough and permits a shorter comparison time.

Let $L_{\rho,x}$ be the density of $N(\rho x,(1-\rho^2)I_M)$ relative to standard Gaussian measure. Its exact formula from the preceding record implies

$$
\log\|L_{\rho,x}\|_q\le3Mq\rho^2,
\qquad |x|^2\le4M,\quad q\ge2,\quad\rho^2\le\tfrac12.
\tag{3}
$$

For example, discard its negative logarithmic factor, bound $-\log(1-\rho^2)\le\rho^2/(1-\rho^2)$, and use the displayed norm bound on $x$.

Choose

$$
q_N=\max(2,\log N),\qquad
T_N=\frac12\log\left(\frac{Mq_N^2}{N}\right)
=\frac32\log N+\log\log N+O(1).
\tag{4}
$$

Then $e^{-2T_N}=N/(Mq_N^2)$, so (3) costs only $\exp(3N/q_N)=\exp[o(N)]$.

Fix the original disorder $J=x$. The matrix $X(x)$ is now deterministic. Its rank bound gives

$$
\|X(x)\|_{1,\tau}^2\le\frac RD\|X(x)\|_{2,\tau}^2.
$$

Apply Hölder to $Y(G)=\|\mathcal D_GX(x)\|_2^2\le\|X(x)\|_2^2$, using (1) and (3). On $\mathcal G_N$,

$$
\mathbb E[\|\mathcal D_{J_{T_N}}X(J)\|_2^2\mid J]
\le e^{3N/q_N}
\left(\frac{\Lambda_NR}{D}\right)^{1-1/q_N}
\|X(J)\|_2^2.
\tag{5}
$$

It is also valid off $\mathcal G_N$ because $X=0$ there. Define

$$
\Xi_{N,R}
=e^{3N/(2q_N)}
\left(\frac{\Lambda_NR}{D}\right)^{(1-1/q_N)/2}.
\tag{6}
$$

The useful case is $\Xi_{N,R}<1$, which includes every subexponential rank $\log R=o(N)$ for sufficiently large $N$.

## The same selector at two disorder times

Put

$$
\mathfrak m_X=\mathbb E\|X(J)\|_2^2,
\qquad
C_X(s)=\mathbb E\langle X(J),X(J_s)\rangle_{2,\tau}.
$$

Because $X(J_{T_N})$ is diagonal in the new energy basis,

$$
C_X(T_N)
=\mathbb E\langle\mathcal D_{J_{T_N}}X(J),X(J_{T_N})\rangle.
$$

Cauchy–Schwarz, (5), and stationarity therefore give

$$
\boxed{C_X(T_N)\le\Xi_{N,R}\,\mathfrak m_X.}
\tag{7}
$$

This step is the new bridge. The fresh selector is not inserted as a deterministic test into (5). It enters only after averaging, through Cauchy–Schwarz and the exact identity $\mathbb E\|X(J_{T_N})\|_2^2=\mathfrak m_X$.

There is a useful consequence at much shorter times. Expand $X$ in matrix-valued Gaussian Hermite chaos and write $v_k=\mathbb E\|X^{[k]}\|_2^2$. The Mehler identity gives

$$
C_X(s)=\sum_{k\ge0}e^{-ks}v_k\ge0,
\qquad \sum_kv_k=\mathfrak m_X.
$$

For $0\le s\le T_N$, concavity of $u^{s/T_N}$ on $[0,1]$, applied to the weights $v_k/\mathfrak m_X$, yields

$$
\frac{C_X(s)}{\mathfrak m_X}
\le\left(\frac{C_X(T_N)}{\mathfrak m_X}\right)^{s/T_N}.
$$

Equivalently, the logarithm of the OU correlation is convex. Combining this with (7) proves

$$
\boxed{
0\le C_X(s)\le\mathfrak m_X e^{-a_{N,R}s},
\qquad
a_{N,R}=-\frac{\log\Xi_{N,R}}{T_N},
\qquad 0\le s\le T_N.
}
\tag{8}
$$

For rank one, and more generally when $\log R=o(N)$,

$$
\boxed{
a_{N,R}=\left(\frac{\log2}{6}+o(1)\right)\frac N{\log N}.
}
\tag{9}
$$

If only $R\le D^{1-\delta}$ is known for fixed $\delta>0$, the same argument gives $a_{N,R}\ge(\delta\log2/6+o(1))N/\log N$.

Thus a low-rank spectral selector decorrelates from the same selector applied to the new disorder already when $s_N\gg\log N/N$. This can be a vanishing noise time. For example $s_N=(\log N)^2/N$ is allowed. Meanwhile $\mathbb E\tau(H(J_s)-H(J))^2=2(1-e^{-s})\to0$; no small matrix-operator-norm perturbation is asserted.

## Exact eigenvector selection

Let $j(J)$ be any measurable rule choosing one ordered selected-sector eigenstate, and let $P(J)$ be its phase-independent rank-one projector. Apply the theorem to $X=\mathbf1_{\mathcal G_N}P$. Restoring the norm-tail event gives

$$
\boxed{
\mathbb E\operatorname{Tr}(P(J)P(J_s))
\le e^{-a_{N,1}s}+2e^{-cM},
\qquad 0\le s\le T_N.
}
\tag{10}
$$

In particular this holds uniformly for every deterministic ordered index and for a rule choosing a worst local-defect eigenstate. The rule can depend on the original disorder in an arbitrary measurable way, provided the same rule is used at both endpoints. Equation (10) is not a bound on a maximum chosen after inspecting both disorders. It supplies no simultaneous realized event for all selection rules.

For fixed ordered indices, the effect is not an artifact of selector switching: the previously proved noncollision theorem preserves the ordered spectral branches along coefficient OU paths. Their eigenprojectors can nevertheless decorrelate at the scale in (9).

## A sharp criterion for the original subsystem event

Fix the actual task's subsystem size $m$ and $0<\epsilon<2$. For each nonempty central band, inspect the exact subsystem trace defect of its ordered eigenstates. If at least one defect exceeds $\epsilon$, choose the least such index and its rank-one projector; otherwise choose zero. Multiply this selector by $\mathbf1_{\mathcal G_N}$ and call the result $W_{N,m,\epsilon}(J)$, abbreviated $W$.

Almost-sure simplicity makes this phase independent and faithful to the task's supremum. It uses the full subsystem trace norm, not merely one bilinear. Define

$$
b_{N,m,\epsilon}
=\Pr[\mathcal G_N,\ \mathcal E_N\ne\varnothing,\ \Delta_{N,m}>\epsilon],
\qquad
U_{N,m,\epsilon}(s)
=D\,\mathbb E\|W(J_s)-W(J)\|_{2,\tau}^2.
$$

Then $\mathfrak m_W=b_{N,m,\epsilon}/D$, and stationarity gives the exact identity

$$
U_{N,m,\epsilon}(s)
=2b_{N,m,\epsilon}-2D C_W(s).
$$

Equation (8) proves

$$
\boxed{
2(1-e^{-a_{N,1}s})b_{N,m,\epsilon}
\le U_{N,m,\epsilon}(s)
\le2b_{N,m,\epsilon},
\qquad 0\le s\le T_N.
}
\tag{11}
$$

Consequently

$$
\boxed{
\Pr[\Delta_{N,m}>\epsilon]
\le\Pr[\mathcal E_N=\varnothing]+e^{-cM}
+\frac{U_{N,m,\epsilon}(s)}{2(1-e^{-a_{N,1}s})}.
}
\tag{12}
$$

The supplied counting result makes the empty-band probability vanish. If $a_{N,1}s_N$ is bounded away from zero, the original assertion for this $m,\epsilon$ is therefore equivalent to

$$
\boxed{
\mathbb E\|W(J_{s_N})-W(J)\|_{2,\tau}^2=o(D^{-1}).
}
\tag{13}
$$

If $s_N\gg\log N/N$ and $s_N\le T_N$, then $U_{N,m,\epsilon}(s_N)=2b_{N,m,\epsilon}(1+o(1))$. The scale $D^{-1}$ is exact because a single rank-one projector has normalized squared Hilbert–Schmidt norm $D^{-1}$. It is not an eigenvalue-union loss which can be silently omitted.

## A positive smoothed Dirichlet formulation

Let $P_u$ denote the coefficient OU semigroup acting componentwise on the selector. Gaussian Hermite expansion gives the exact nonnegative identity

$$
\boxed{
U_{N,m,\epsilon}(s)
=2D\int_0^s
\mathbb E\sum_I\|\partial_I P_{u/2}W\|_{2,\tau}^2\,du.
}
\tag{14}
$$

For every $u>0$ the smoothed derivatives are square integrable. The integral at zero is defined by monotone convergence of the nonnegative chaos series and is finite, since $W$ is bounded. Formula (14) does not differentiate a hard spectral selector directly, assume a Sobolev derivative of that selector, or introduce an inverse microscopic gap. Bounding its right side by $o(1)$ would prove the original bad-event probability tends to zero through (12).

The same argument locates the selector's Gaussian chaos. For $0<\theta<1$, equations (6)–(7) imply

$$
\boxed{
\sum_{k\le\theta a_{N,R}}\mathbb E\|X^{[k]}\|_2^2
\le\Xi_{N,R}^{\,1-\theta}\,\mathfrak m_X.
}
\tag{15}
$$

Indeed $e^{-kT_N}\ge e^{-\theta a_{N,R}T_N}=\Xi_{N,R}^{\theta}$ on that range. For rank-one selectors, the fraction on the right is exponentially small in $N$, whereas the cutoff degree is of order $N/\log N$. Thus, if bad states exist, the matrix-valued selector's energy is carried almost entirely by higher Gaussian chaos. Small low-order regression coefficients alone cannot estimate its total probability.

## Remaining task

The new comparison relates $W(J)$ to $W(J_s)$ themselves, rather than only dephasing a frozen old operator in a new basis. It handles exact eigenstates, arbitrary adaptive selection, the original subsystem defect, and the full exponentially large candidate spectrum.

It does not prove the small smoothed-Dirichlet budget in (14). Rapid noise decorrelation of an existing exceptional eigenstate is compatible with a nonvanishing probability that some exceptional state exists at both times. The current gain is the quantitative two-time theorem and the sharp positive criterion (13)–(14), which identifies an exact rate needed to convert that noise comparison into strong subsystem ETH.

The low-rank commuting condition is essential. It applies to threshold projectors and positive diagonal residual operators, but not automatically to the off-diagonal current $Q_\eta(J)$ itself. Its two-time higher-chaos comparison remains a separate problem.

The subsequent [local-motion analysis](local-motion-selector-gap.md) shows in the actual iid ensemble that local reduced states may barely change while exact projectors fully decorrelate, and splits the bad-selector budget into switching and persistent-bad rotation. The [switching-surface theorem](selector-jump-noise.md) gives its exact fixed-size leading $\sqrt s$ coefficient and a coarea bound. Neither result provides the required size-uniform upper budget; they identify costs that locality or formal smooth-projector differentiation cannot remove.
