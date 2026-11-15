# Gaussian coefficient recovery from the Schur complement

Status: the full deterministic Stinespring representation keeps the Schur coupling and complementary operator linear in the independent quartic Gaussian coefficients. Its localized coercivity criterion does not require a random broad-band truncation. However, the complementary operator determines every Gaussian coefficient exactly. Conditioning on that entire operator therefore leaves no independent coupling noise. Exact covariance and Gaussian integration-by-parts formulas below retain this correlation. No localized damping estimate is proved. The new derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. This is a direct formulation of the [localized Schur problem](channel-schur-damping.md), rather than another transfer-moment closure.

## Deterministic Stinespring range

Let $L>8$ be even, let $M_4=\binom L4$, and absorb the Hamiltonian sign into the Hermitian quartic basis. On the appropriate parity sector,

$$
K=\sqrt L G=\alpha\sum_{|I|=4}g_I\Gamma_I,
\qquad \alpha=\sqrt{L/M_4},
\qquad g_I\sim N(0,1).
$$

Write $\Phi=\Sigma_3^r$, $r=1,2$, and choose its standard random-unitary Stinespring isometry $V$. Its environment has $m=\binom L3^r$ labels, counting ordered Kraus products for $r=2$. The source and target sectors each have dimension $d=2^{L/2-1}$. All operators in this section use the entire source sector; no sample-dependent spectral projection is inserted into $V$.

Let $B=I_m\otimes K_{\rm target}$, $\Pi=VV^\dagger$, and $Q=I-\Pi$. Set

$$
A=V^\dagger BV,\qquad W=QBV,\qquad
D_{\rm c}=QBQ|_{\operatorname{Ran}Q}.
\tag{1}
$$

The isometry, $\Pi$, and $Q$ are deterministic. If $\lambda=\lambda_4^r$ is the degree-four eigenvalue of $\Phi$, then

$$
A=\lambda K_{\rm source}.
$$

Consequently $A$, $W$, and $D_{\rm c}$ are jointly linear Gaussian matrices. The exact resolvent remains

$$
F(z)=\Phi((K-z)^{-1})
=\bigl(A-z-W^\dagger(D_{\rm c}-z)^{-1}W\bigr)^{-1}.
\tag{2}
$$

The global coupling norm is bounded on the already established event:

$$
\|W\|=O(1).
\tag{3}
$$

Indeed,
$W^\dagger W=L[\Phi(G^2)-\lambda^2G^2]$,
and the grade-$0,4,8$ identity gives an $O(1)$ upper bound using $\|G\|=O(\sqrt L)$, $\|R_4\|=O(L^{-1/2})$, and $\lambda_8^r-\lambda_4^{2r}=O(L^{-2})$. A global positive lower bound is neither needed nor asserted.

Thus the deterministic real-part/damping argument in [channel-schur-damping.md](channel-schur-damping.md) applies to this full pencil. With
$S=W^\dagger(D_{\rm c}-a-i\eta)^{-1}W$,
$T=A-a-\operatorname{Re}S$,
$\mathcal D=\eta I+\operatorname{Im}S$,
and $P=\mathbf1_{[-w,w]}(T)$, a proved inequality $\mathcal D\ge gP$ would give

$$
\|\Phi(\mathbf1_{[a-\eta,a+\eta]}(K))\|
\le C\left(\frac{\eta}{g}+\frac{\eta}{w}+\frac1{w^2}\right),
\qquad 0<\eta\le1.
\tag{4}
$$

There is no exterior localization error in (4). This retains linear Gaussian dependence at the cost of working with the full real pencil. The inequality $\mathcal D\ge gP$ itself remains unproved.

## Exact coefficient reconstruction

Put $B_I=I_m\otimes\Gamma_I$ and define deterministic coefficient matrices

$$
C_I=QB_IQ|_{\operatorname{Ran}Q},
\qquad J_I=QB_IV.
$$

Then $D_{\rm c}=\alpha\sum_Ig_IC_I$ and $W=\alpha\sum_Ig_IJ_I$. The following Hilbert–Schmidt identities are exact:

$$
\boxed{\quad
\operatorname{Tr}_{Q}(C_IC_J)
=d(m-2+\lambda^2)\delta_{IJ},
\qquad
\operatorname{Tr}(J_I^\dagger J_J)
=d(1-\lambda^2)\delta_{IJ}.
\quad}
\tag{5}
$$

The restriction $L>8$ ensures distinct quartic monomials are trace-orthogonal inside a fixed parity sector; no complementary degree-four identification occurs.

To prove the first identity, expand the full trace:

$$
\begin{aligned}
\operatorname{Tr}(QB_IQB_J)
={}&\operatorname{Tr}(B_IB_J)
-\operatorname{Tr}(\Pi B_IB_J)
-\operatorname{Tr}(\Pi B_JB_I)\\
&+\operatorname{Tr}(\Pi B_I\Pi B_J).
\end{aligned}
$$

The four terms are respectively $md\delta_{IJ}$, $d\delta_{IJ}$, $d\delta_{IJ}$, and $\lambda^2d\delta_{IJ}$. Here $\Phi$ is trace preserving and $\Phi(\Gamma_I)=\lambda\Gamma_I$. The second identity follows from
$J_I^\dagger J_J=\Phi(\Gamma_I\Gamma_J)-\lambda^2\Gamma_I\Gamma_J$.
These are ordinary full traces; no partial-trace cyclicity is used.

Since $m-2+\lambda^2>0$, every Gaussian coefficient can be recovered:

$$
\boxed{\quad
g_I=\frac{\operatorname{Tr}_{Q}(C_ID_{\rm c})}
{\alpha d(m-2+\lambda^2)}.
\quad}
\tag{6}
$$

In particular, the coupling is a deterministic linear function of the complementary operator:

$$
W=\frac1{d(m-2+\lambda^2)}
\sum_IJ_I\,\operatorname{Tr}_{Q}(C_ID_{\rm c}).
\tag{7}
$$

Conditioning on the whole $D_{\rm c}$ therefore gives zero conditional covariance for $W$. This is an obstruction to treating the Schur coupling as a fresh Gaussian draw after the complementary bath is revealed. It does not rule out Gaussian integration by parts, conditioning on a genuinely coarser statistic, or concentration that preserves the joint structure.

The information retention also has an exact norm expression. For every quartic coefficient vector,

$$
\frac{\|D_{\rm c}\|_{\rm HS}^2}{\|B\|_{\rm HS}^2}
=\frac{m-2+\lambda^2}{m}
\tag{8}
$$

when $B\ne0$. Removing the Stinespring range loses only an $O(m^{-1})$ fraction of this Hilbert–Schmidt energy and no quartic coefficient information.

## Actual Gaussian covariance

Let $\mathcal C=I_{\rm env}\otimes\Sigma_4$ denote the map applying quartic conjugation averaging to every environment block. For a deterministic operator $X$ on $\operatorname{Ran}Q$, embedded by $QXQ$, the exact covariance is

$$
\mathbb E[D_{\rm c}XD_{\rm c}]
=LQ\mathcal C(QXQ)Q.
\tag{9}
$$

For a deterministic source operator $Y$,

$$
\mathbb E[WYW^\dagger]
=LQ\mathcal C(VYV^\dagger)Q.
\tag{10}
$$

The mixed covariance is retained as well:

$$
\mathbb E[D_{\rm c}XW]
=LQ\mathcal C(QXQ)V.
\tag{11}
$$

All three formulas follow by contracting the same $g_I$ once. They do not replace this Clifford covariance by independent matrix-entry noise. Formula (6) in particular precludes independence of $D_{\rm c}$ and the nonconstant $W$, regardless of whether selected scalar matrix elements have small mixed covariance.

For reference, each coefficient coupling obeys
$J_I^\dagger J_I=(1-\lambda^2)I$,
so

$$
\mathbb E[W^\dagger W]=L(1-\lambda^2)I
=(48r+O(L^{-1}))I.
\tag{12}
$$

The regular mean strength in (12) is compatible with the exact conditional determinism in (7).

## Integration by parts without dropping the mixed term

Let $R_{\rm c}(z)=(D_{\rm c}-z)^{-1}$ for $\operatorname{Im}z>0$. Gaussian integration by parts is legitimate here: resolvents and their fixed derivatives are bounded by powers of $(\operatorname{Im}z)^{-1}$, and $W$ is linear Gaussian. Differentiating once gives

$$
\partial_{g_I}R_{\rm c}=-\alpha R_{\rm c}C_IR_{\rm c},
\qquad
\partial_{g_I}W=\alpha J_I.
$$

Consequently the exact self-energy expectation is

$$
\boxed{\quad
\mathbb E[W^\dagger R_{\rm c}W]
=\alpha^2\sum_IJ_I^\dagger\mathbb E[R_{\rm c}J_I]
-\alpha^2\sum_IJ_I^\dagger
\mathbb E[R_{\rm c}C_IR_{\rm c}W].
\quad}
\tag{13}
$$

The first term is the familiar covariance contraction. The second is the mixed resolvent-current correction generated by the actual shared disorder. An independent-coupling approximation would discard precisely this term. No estimate showing that it is negligible, or that its imaginary part has a favorable sign on the resonant real-pencil subspace, has been proved.

The full deterministic Stinespring representation thus gives a concrete Gaussian setting for the [localized residual-frame problem](localized-damping-frame.md), but not an independent cavity decomposition. A successful angular averaging argument must control the correlated frame or the correction in (13), rather than condition on $D_{\rm c}$ and reuse an independent cubic coupling estimate.
