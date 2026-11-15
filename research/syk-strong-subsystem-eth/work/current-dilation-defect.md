# A uniform breaking norm cap and a central compression defect

Status: complete proposed iid operator and exact-eigenstate results, awaiting independent review. A new cubic exponential estimate gives a uniform directional squared norm cap $25+o(1)$. Combined with the exact sixth transfer moment and the proved energy-local eighth-current upper bound, it forces a positive compression defect and gives the central current-Gram ceiling $12544/205+o(1)$ and degree-four anisotropy ceiling $9264/205+o(1)$. No scalar eighth-current limit is assumed. Gram isotropy and the single-probe cutoff $|V|<1$ remain open.

The [entry](../ENTRY.md) was read in full. The new cubic estimate is proved in [cubic-second-chaos-mgf.md](cubic-second-chaos-mgf.md). The other inputs are the established fourth and sixth positive currents, the [completed eighth-current reduction](eighth-current-reduction.md) with its [sharper positive correction bound](odd-current-majorana-projection.md), and the exact real compression from [central-breaking-second-moment.md](central-breaking-second-moment.md). No numerical run or recheck of unchanged diagnostics is used.

## A concrete norm cap in every direction

Let $K=\sqrt N H_N$ and, for a real unit vector $v$,

$$
D(v)=\tfrac12[\gamma(v),K],
\qquad V(v)=\gamma(v)D(v)
=\tfrac12(K-\gamma(v)K\gamma(v)).
$$

For a fixed $v$, $iD(v)$ has exactly the distribution of twice a variance-one Hermitian Gaussian cubic on $N-1$ complementary Majoranas. Indeed

$$
\frac{N\binom{N-1}{3}}{\binom N4}=4.
$$

The new cubic theorem therefore gives

$$
\mathbb E\|D(v)\|\le5+Ce^{-cN}.
\tag{1}
$$

The deterministic cubic coefficient inequality makes this norm $C/N$-Lipschitz in the full standard Gaussian quartic coefficient vector. The incident coefficient subspace is an orthogonal projection of that vector, so the constant is unchanged for a rotated fixed direction. Gaussian concentration gives

$$
\Pr[\|D(v)\|>251/50]\le Ce^{-cN^2}
\tag{2}
$$

for sufficiently large $N$, uniformly in fixed $v$.

Take a $1/100$ net of the real unit sphere with at most $201^N$ points. The map $v\mapsto D(v)$ is linear, so its operator-valued net inequality gives

$$
\sup_{|v|=1}\|D(v)\|
\le\frac{100}{99}\max_{v\text{ in the net}}\|D(v)\|
\le\frac{502}{99}<\sqrt{26}.
$$

The $e^{O(N)}$ net count is absorbed by (2). Since $\|V(v)\|=\|D(v)\|$,

$$
\boxed{
\Pr\left[\sup_{v\in\mathbb R^N,\ |v|=1}\|V(v)\|^2\le26\right]
\ge1-Ce^{-cN^2}.
}
\tag{3}
$$

This upper bound permits disorder-optimized directions. It must not be confused with a lower breaking-strength statement in optimized directions.

For every normalized state, its real current Gram consequently satisfies

$$
\boxed{0\le M_\psi\le26I_N.}
\tag{4}
$$

This replaces the earlier large Jacobian constant in any argument requiring a uniform breaking norm.

The same argument has a shrinking-net version. Put $\delta_N=A\sqrt{\log N/N}$ with a sufficiently large fixed $A$, and take a real sphere net of radius $\delta_N/10$. Its logarithmic size is $O(N\log N)$. For each net direction, (1) and the $C/N$ Gaussian Lipschitz bound give

$$
\Pr[\|D(v)\|>5+\delta_N]\le2e^{-cN^2\delta_N^2}.
$$

Choosing $A$ to absorb the net and using linearity as above gives $\sup_v\|D(v)\|\le5+2\delta_N$ except with probability $Ce^{-cN\log N}$. In particular there is a fixed $C$ such that

$$
\boxed{
0\le M_\psi\le(25+\eta_N)I_N\quad\text{for every state},
\qquad
\eta_N=C\sqrt{\frac{\log N}{N}},
}
\tag{4a}
$$

with that failure probability. This upper bound also permits optimized real directions. The earlier fixed cap $26$ retains its stronger $e^{-cN^2}$ probability and convenient finite constant.

## Positive dilation and its defect

Fix an exact eigenstate $H_N\psi=E\psi$ with $|E|\le R$, where $R$ is fixed. Put $e=\sqrt N E$ and view the complex spinor space as a real Hilbert space. Define

$$
U:\mathbb R^N\longrightarrow\mathcal H_{\mathbb R},
\quad Uv=\gamma(v)\psi,
\qquad
A=\frac{(K-e)^2}{4}.
$$

The CAR give $U^*U=I_N$, and the exact eigenvalue equation gives

$$
M:=M_\psi=U^*AU.
$$

Let

$$
a_k=\operatorname{Tr}(U^*A^kU),
\qquad T=(I-UU^*)AU,
\qquad\Delta=\|T\|_{\mathrm{HS}}^2.
$$

Then

$$
\boxed{\Delta=a_2-\operatorname{Tr}M^2\ge0.}
\tag{5}
$$

There is a useful exact cross-moment bound. Decomposing $AU=UM+T$,

$$
\begin{aligned}
a_3
&=\langle AU,A^2U\rangle_{\mathrm{HS}}\\
&=\operatorname{Tr}(M U^*A^2U)
+\langle T,A^2U\rangle_{\mathrm{HS}}\\
&\le\|M\|a_2+\sqrt{a_4\Delta}.
\end{aligned}
$$

The trace bound uses positivity of $M$ and $U^*A^2U$; the second term is ordinary real Hilbert–Schmidt Cauchy–Schwarz. Therefore

$$
\boxed{
\Delta\ge\frac{(a_3-\|M\|a_2)_+^2}{a_4}.
}
\tag{6}
$$

This is stronger than imposing separate upper bounds on moments of $M$. It retains the fact that the current Gram and all transfer moments arise from the same positive energy dilation.

## Actual fourth, sixth and eighth input

Use $G=H_N$, $d_i=\tfrac12[\gamma_i,G]$, and the positive currents

$$
J=\sum_i[G,d_i]^2,
\qquad Q_3=\sum_i[G,[G,d_i]]^\dagger[G,[G,d_i]].
$$

The exact relations are

$$
\frac{a_2}{N}=\frac N4\langle\psi,J\psi\rangle,
\qquad
\frac{a_3}{N}=\frac{N^2}{16}\langle\psi,Q_3\psi\rangle.
\tag{7}
$$

The established broad-central current theorems give, uniformly over these exact states,

$$
\boxed{
\frac{a_2}{N}=64+o_{\Pr}(1),
\qquad \frac{a_3}{N}=2368+o_{\Pr}(1).
}
\tag{8}
$$

The constants are $256/4$ and $37888/16$. Their shared maximum error is bounded by a random $\epsilon_{N,R}$ with $\mathbb E\epsilon_{N,R}^2\le C_R/N$, using [the fourth current](fourth-chaos-operator.md) with its Wick decomposition and [the complete sixth-current theorem](sixth-current-concentration.md).

Only an upper bound on the eighth transfer is needed. Let

$$
z_{4,i}=-\tfrac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_{4,i}^2.
$$

The exact eigenspace identity is

$$
\frac{a_4}{N}=\frac{N^3}{64}\langle\psi,Q_4\psi\rangle.
$$

The [eighth-current reduction](eighth-current-reduction.md) is a broad-central operator identity retaining the positive square:

$$
P_R(N^3Q_4-10485760I-3840N V_8^2)P_R
=O_{L^2,R}(N^{-1/2}).
$$

The [Majorana column projection](odd-current-majorana-projection.md) proves $NP_RV_8^2P_R\le(768+r_{N,R})P_R$, with $r_{N,R}=O_{L^2,R}(N^{-1/2})$. Both statements retain the full column, including output energies outside the band. Consequently

$$
\boxed{
\frac{a_4}{N}\le
\frac{10485760+3840\cdot768}{64}
{}+O_{L^2,R}(N^{-1/2})
=209920+O_{L^2,R}(N^{-1/2}),
}
\tag{9}
$$

uniformly over every exact central state. No scalar limit for $Q_4$ or for $V_8^2$ is asserted. Enlarge $\epsilon_{N,R}$ in (8), still with $\mathbb E\epsilon_{N,R}^2\le C_R/N$, to dominate the nonnegative upper error in (9).

For reference, the simpler all-order Jacobian column estimate alone gives $a_4\le[(9/4)399^8]N$. It remains a valid fallback bound, but is not used in the numerical constants below.

## Strict improvement of the quartic anisotropy bound

First combine the fixed cap (3) with (6), (8) and (9). On their common event,

$$
\frac\Delta N
\ge\frac{(704-27\epsilon_{N,R})_+^2}{209920+\epsilon_{N,R}},
\qquad 704=2368-26\cdot64.
$$

Hence, simultaneously for every central exact eigenstate,

$$
\boxed{
\frac1N\operatorname{Tr}M_\psi^2
\le64+\epsilon_{N,R}
-\frac{(704-27\epsilon_{N,R})_+^2}{209920+\epsilon_{N,R}}.
}
\tag{10}
$$

This already gives a compression defect of at least $704^2/209920=484/205+o_{\Pr}(1)$, the second-moment ceiling $12636/205+o_{\Pr}(1)$, and the anisotropy ceiling $9356/205+o_{\Pr}(1)$.

The shrinking-net cap (4a) gives a further improvement without changing the energy-local input. Put $\omega_{N,R}=\epsilon_{N,R}+\eta_N$. On the event $\omega_{N,R}\le1$,

$$
\frac\Delta N
\ge\frac{(768-91\omega_{N,R})_+^2}{209920+\omega_{N,R}},
\qquad 768=2368-25\cdot64.
$$

Here $\omega_{N,R}=O_{\Pr,R}(\sqrt{\log N/N})$. Hence

$$
\boxed{
\sup_{|E|\le R}\frac1N\operatorname{Tr}M_\psi^2
\le64-\frac{768^2}{209920}+o_{\Pr}(1)
=\frac{12544}{205}+o_{\Pr}(1).
}
\tag{11}
$$

The error is uniform over the exact selected spectrum and is $O_{\Pr,R}(\sqrt{\log N/N})$. For any fixed positive tolerance, the bound by $12544/205$ plus that tolerance has failure $C_{R,\mathrm{tol}}/N+Ce^{-cN\log N}$ for sufficiently large $N$. The compression defect is now the definite constant $576/205$, rather than the tiny slack obtained from the fallback Jacobian bound.

Let $\mathsf H$ denote the quartic Hessian and $Q=\mathsf P_4(\mathsf H^2)$. The [scalar Hessian theorem](scalar-hessian-gram.md) gives

$$
M_\psi=4I_N+N\langle Q\rangle_\psi+O(N^{-1})
$$

uniformly in the state. Its trace is $4N+O_{\Pr}(\sqrt N)$. Therefore (11) is also the interaction-specific degree-four estimate

$$
\boxed{
\sup_{|E|\le R}\frac1N
\operatorname{Tr}\bigl(N\langle Q\rangle_\psi\bigr)^2
\le48-\frac{576}{205}+o_{\Pr}(1)
=\frac{9264}{205}+o_{\Pr}(1).
}
\tag{12}
$$

This is a strict quantitative improvement, not a claim that the anisotropy tends to zero. It is a state-expectation bound; it is not a full auxiliary-spinor operator-norm estimate on $NQ$.

The previously admissible abstract Gram with one quarter of its eigenvalues equal to $16$ and the remainder zero would saturate $a_2=\operatorname{Tr}M^2=64N$. Equations (8)–(9), together with either norm cap, forbid that saturation in the actual current dilation. Thus the argument improves on adding loose upper trace moments alone: the sixth lower moment forces nonzero leakage out of the Majorana orbit.

## Concrete near-zero mass constants

The established central one-direction bound $\|V(v_0)\psi\|^2\ge1/10$ remains valid with failure $O_R(N^{-1})$ for prescribed directions. Substituting the new upper bound $26$ makes its mass consequence explicit:

$$
\boxed{
\left\langle\psi,\mathbf1_{\{|V(v_0)|<1/4\}}\psi\right\rangle
\le1-\frac3{2080}
}
\tag{13}
$$

uniformly over all central exact selected eigenstates and all coordinate probes, with probability tending to one. Indeed $1/10-(1/4)^2=3/80$, and the outside mass is at least this difference divided by $26$. The shrinking-net cap additionally gives the asymptotic lower bound $3/2000-o_{\Pr}(1)$ on that outside mass.

The same cap also gives concrete versions of [frame-breaking-escape.md](frame-breaking-escape.md) without rerunning its frame argument. A fixed prescribed frame of $400$ directions suffices for the cutoff-one average bound

$$
\max_j\frac1{400}\sum_{a=1}^{400}
\langle\psi_j,\mathbf1_{\{|V(v_a)|<1\}}\psi_j\rangle
\le\frac{49}{50}
\tag{14}
$$

for sufficiently large $N$, with exponentially small failure. To check the frame size, its previous rate constant is $c_0=(3/2)\log(3/2)-1/2>1/10$, so $400c_0/26>(\log2)/2+1$. For growing prescribed frames $m_N\to\infty$, $m_N=o(N)$, the shrinking-net cap gives average outside mass at least $1/8-o_{\Pr}(1)$ at cutoff one. These are still averages over a frame, not individual-direction cutoff-one statements.

The sharper moment ceiling (11) may also be inserted into the retained two-moment determinant criterion. No new optimized one-direction threshold is asserted here.

## Remaining fixed-direction problem

The scalar Hessian part is controlled and the quartic state expectation now has a strictly smaller squared-size ceiling. Neither (12) nor the improved norm cap forces its spectrum toward zero. The individual near-zero projection $\mathbf1_{|V(v_0)|<1}$ can therefore not yet be bounded away from full mass by these estimates alone.

A substantial further improvement would require more precise control of the current dilation defect, additional mixed energy-local information, or a direct estimate on the degree-four state-expectation block. The original strong subsystem ETH assertion remains unresolved.
