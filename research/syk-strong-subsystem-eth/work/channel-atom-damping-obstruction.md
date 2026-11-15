# Channel atoms force weak damping directions

Status: at every target bath eigenvalue, exact channel atoms impose an upper bound $C\eta L^3$ on the minimum damping of the recompressed source-window self-energy. This applies even to narrow logarithmic source windows. For the cubic channel there are at least $cL^2$ weakly damped directions, rather than just one. A fixed positive damping lower bound at polynomial resolution $\eta=L^{-\beta}$ is therefore impossible for $\beta>3$ when required uniformly over window centers. The bound still permits the polynomial damping gains needed by observability. These new deductions await independent review.

The [entry](../ENTRY.md) was read in full. The argument combines exact spectral atoms with the established [source localization](poisson-source-localization.md), [rank-one channel bound](conditional-observability.md), and recompressed Schur identity. No averaged damping estimate is substituted for the minimum eigenvalue.

## Recompressed source window

Let $K=\sqrt L G$, $\Phi_r=\Sigma_3^r$ for $r=1,2$, and let $a$ be any target-sector eigenvalue of $K$. Choose a normalized target eigenvector $\psi$ at $a$, with no simplicity assumption. Let

$$
Q=\mathbf1_{\{|K_{\rm source}-a|\le w\}},
\qquad
F_Q(z)=Q\Phi_r((K-z)^{-1})Q.
$$

The exact recompressed Schur construction gives, on $\operatorname{Ran}Q$,

$$
F_Q(a+i\eta)^{-1}=T_Q-i\mathcal D_Q,
\qquad
\mathcal D_Q=\eta I+\operatorname{Im}S_Q(a+i\eta)\ge\eta I.
\tag{1}
$$

Define the positive localized channel atom

$$
A_\psi=Q\Phi_r(|\psi\rangle\langle\psi|)Q.
$$

Because the Poisson kernel equals one at the eigenvalue $a$,

$$
\boxed{\qquad
\eta\,\operatorname{Im}F_Q(a+i\eta)\ge A_\psi.
\qquad}
\tag{2}
$$

This inequality is exact for every $\eta>0$.

## The atom retains its trace after localization

The channels are trace preserving and adjoint to themselves, with source and target parity exchanged for $r=1$. The coherent transfer tail, now applied to the target eigenvector, gives

$$
\begin{aligned}
\operatorname{Tr}A_\psi
&=1-\langle\psi,\Phi_r(I-Q)\psi\rangle\\
&\ge1-Ce^{-cw}.
\end{aligned}
\tag{3}
$$

This uses a scalar expectation of a positive tail, not the operator tail norm multiplied by the exponentially large Hilbert-space dimension. Fix $w_0$ so that $Ce^{-cw_0}\le1/4$. The bounds below hold on the common transfer-tail event, simultaneously for every eigenvalue, every eigenvector in its eigenspace, every $w\ge w_0$, and every $\eta>0$.

For $r=1$, put $M_3=\binom L3$. The atom satisfies

$$
\operatorname{rank}A_\psi\le M_3,\qquad
\operatorname{Tr}A_\psi\ge3/4,\qquad
\|A_\psi\|\le C L^{-2}.
\tag{4}
$$

The rank bound is the number of cubic Kraus vectors; the norm bound is deterministic and uniform in $\psi$.

## A positive atom bounds damping from above

Here is the deterministic matrix lemma used below. Suppose

$$
F^{-1}=T-i\mathcal D,\qquad
\mathcal D=\eta I+S_{\rm im}\ge\eta I,\qquad
\eta\operatorname{Im}F\ge A\ge0.
$$

If the $j$th largest eigenvalue of $A$ is at least $\theta>0$, then the $j$th smallest eigenvalue of $\mathcal D$ obeys

$$
\boxed{\qquad
\lambda_j^\uparrow(\mathcal D)\le\eta/\theta,
\qquad
\lambda_j^\uparrow(S_{\rm im})\le\eta(\theta^{-1}-1).
\qquad}
\tag{5}
$$

To prove this, $\operatorname{Im}F$ has a $j$-dimensional spectral subspace on which its quadratic form is at least $\theta/\eta$. On that subspace,

$$
\|Fu\|\|u\|\ge|\langle u,Fu\rangle|
\ge\langle u,\operatorname{Im}F\,u\rangle
\ge(\theta/\eta)\|u\|^2.
$$

Thus the $j$th largest singular value of $F$ is at least $\theta/\eta$. Its inverse has a $j$-dimensional right singular subspace on which
$\|F^{-1}u\|\le(\eta/\theta)\|u\|$.
For unit vectors in that subspace,

$$
\langle u,\mathcal D u\rangle
=-\operatorname{Im}\langle u,F^{-1}u\rangle
\le\|F^{-1}u\|\le\eta/\theta.
$$

The min-max principle proves (5). This argument does not assume that the real and imaginary parts of $F$ commute.

## Cubic damping obstruction

Equation (4) gives $\|A_\psi\|\ge3/(4M_3)$. Applying (5) with $j=1$ yields

$$
\boxed{\quad
\lambda_{\min}\bigl(\operatorname{Im}S_Q(a+i\eta)\bigr)
\le\eta\left(\frac43M_3-1\right)
\le C\eta L^3.
\quad}
\tag{6}
$$

There are also many weak directions. Eigenvalues of $A_\psi$ below $1/(4M_3)$ contribute at most $1/4$ to its trace. The remaining eigenvalues contribute at least $1/2$, and each is at most $CL^{-2}$. Hence at least $k_L=\lfloor cL^2\rfloor$ eigenvalues are at least $1/(4M_3)$. Equation (5) gives

$$
\boxed{\quad
\lambda_{k_L}^\uparrow\bigl(\operatorname{Im}S_Q(a+i\eta)\bigr)
\le(4M_3-1)\eta
\le C\eta L^3,
\qquad k_L\ge cL^2.
\quad}
\tag{7}
$$

This is a statement about the actual recompressed complement, whose self-energy includes the discarded source directions. It does not substitute the compression of a former self-energy.

## Squared cubic channel

The exact channel-square decomposition contains an identity-channel component of weight $1/M_3$:

$$
\Sigma_3^2=\frac1{M_3}\operatorname{Id}
+\sum_{s=2,4,6}p_s\Sigma_s,\qquad p_s\ge0.
$$

Here source and target parity agree, and $Q\psi=\psi$. Therefore

$$
A_\psi\ge M_3^{-1}|\psi\rangle\langle\psi|,
$$

which gives the sharper explicit minimum bound

$$
\boxed{\quad
\lambda_{\min}\bigl(\operatorname{Im}S_Q(a+i\eta)\bigr)
\le(M_3-1)\eta
\qquad(r=2).
\quad}
\tag{8}
$$

A multiplicity statement also follows. The squared channel has Kraus rank at most
$R_L=1+\binom L2+\binom L4+\binom L6=O(L^6)$,
while its rank-one image has norm at most $CL^{-3}$. Combining this with (3), exactly as above, gives at least $cL^3$ eigenvalues of $\operatorname{Im}S_Q$ bounded above by $C\eta L^6$. The minimum bound (8) is stronger in scale and does not need that counting argument.

## Resolution and trace consequences

The same argument gives a positive local spectral-count consequence. Since $A_\psi$ is supported inside $Q$, its trace and norm imply

$$
\operatorname{rank}\mathbf1_{|K_{\rm source}-a|\le w_0}
\ge cL^2\quad(r=1),
\qquad
\operatorname{rank}\mathbf1_{|K-a|\le w_0}
\ge cL^3\quad(r=2).
$$

These hold uniformly around every target eigenvalue on the transfer-tail event, with eigenvalue multiplicity counted. The physical radius $w_0$ is fixed, hence the original-energy radius is $w_0/\sqrt L$. The second statement concerns the same parity sector; the first concerns the opposite sector. They follow directly from $\operatorname{Tr}A_\psi\ge3/4$ and the rank-one image norm bounds, without a local law or a spectral gap estimate. They force polynomially many nearby source directions but do not control their individual diagonal observables.

For either channel, any uniform lower hypothesis

$$
\operatorname{Im}S_Q(a+i\eta)\ge g_L(\eta)Q
$$

that includes the target spectral centers must satisfy

$$
g_L(\eta)\le C\eta L^3.
\tag{9}
$$

In particular, if $\eta=L^{-\beta}$ with $\beta>3$, then a fixed positive $g_L$ is impossible, independently of how small the logarithmic source-window coefficient is. The obstruction comes from the exact channel atom, rather than from a far-detuned source eigenvector.

It is consistent with a useful weaker gain: $g_L/\eta$ may still grow like a positive power of $L$ below $L^3$. The conditional observability targets do not require suppression below the atom floor. Thus (9) refines the scale of a plausible damping estimate without ruling out polynomial channel mass.

The polynomial number of Clifford Kraus operators is essential here. The depolarizing compatibility model in [localized-damping-frame.md](localized-damping-frame.md) has an exponentially large Kraus family when its Hilbert dimension is exponential in $L$; its atoms are much smaller and do not force the present polynomial damping ceiling. The two conclusions are therefore consistent.

The $cL^2$ weak directions in (7) can form an exponentially small fraction of the source-window dimension. Consequently a trace or typical-direction damping lower bound may coexist with this failure of uniform constant damping. Such an averaged result cannot be upgraded to the needed coherent minimum merely by preserving its positive mean.

Finally, the positive capture identity in [localized-damping-frame.md](localized-damping-frame.md) converts (7) into at least $cL^2$ eigenvalues of

$$
I-W_Q^\dagger\bigl[(B_Q-a)^2+\eta^2+W_QW_Q^\dagger\bigr]^{-1}W_Q
=\eta\mathcal D_Q^{-1}
$$

which are at least $1/(4M_3)$. The residual positive capture deficit therefore has an unavoidable polynomial atom floor. The argument gives no lower bound at the potentially sufficient atom-compatible damping scale.
