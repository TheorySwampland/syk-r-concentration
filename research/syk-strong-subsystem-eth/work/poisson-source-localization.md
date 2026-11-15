# Poisson mass localized in the original source energy

Status: the proved coherent transfer tail gives exponentially small off-resonant sharp-window mass and an off-resonant Poisson bound with error $Ce^{-cw}+C\eta^2/w^2$. Positivity makes these errors additive in the full operator norm, without a square-root loss. Recomputing the Schur complement on the original source window gives a conditional damping criterion that avoids the preceding resolution-independent $w^{-2}$ error. The required damping on that recompressed system is not proved. The new derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The input is the established [exponential transfer tail](channel-exponential-tail.md), on its one high-probability event.

## Source window and positive block inequality

Let $K=\sqrt L G$ be the physical bath Hamiltonian, and let $\Phi_r=\Sigma_3^r$, $r=1,2$. Source and target parity sectors are understood. Fix a target center $a$, source half-width $w\ge2$, and define

$$
Q_{a,w}=\mathbf1_{\{|K_{\rm source}-a|\le w\}},
\qquad
P_{a,\delta}=\mathbf1_{\{|K_{\rm target}-a|\le\delta\}}.
$$

For every positive operator $X$ and every orthogonal projection $Q$,

$$
\boxed{\quad
\|X\|\le\|QXQ\|+\|(I-Q)X(I-Q)\|.
\quad}
\tag{1}
$$

Indeed, positivity bounds the mixed quadratic form by the geometric mean of the two diagonal quadratic forms. Writing $b=\|QXQ\|$ and $e=\|(I-Q)X(I-Q)\|$, one obtains

$$
\langle u,Xu\rangle
\le\bigl(\sqrt b\,\|Qu\|+\sqrt e\,\|(I-Q)u\|\bigr)^2
\le(b+e)\|u\|^2.
$$

This controls the norm itself. It does not assert that the operator difference $X-QXQ$ has norm $O(e)$; that difference can have a larger off-diagonal block.

## Sharp-window localization

Uniformly in $a\in\mathbb R$, $w\ge2$, and $0\le\delta\le w/2$, the actual quartic bath obeys

$$
\boxed{\quad
\|(I-Q_{a,w})\Phi_r(P_{a,\delta})(I-Q_{a,w})\|
\le Ce^{-c(w-\delta)}.
\quad}
\tag{2}
$$

Consequently

$$
\boxed{\quad
\|\Phi_r(P_{a,\delta})\|
\le\|Q_{a,w}\Phi_r(P_{a,\delta})Q_{a,w}\|
+Ce^{-c(w-\delta)}.
\quad}
\tag{3}
$$

All statements for $r=1,2$ hold on the same previously established event of failure at most $2e^{-L}$, after increasing constants and taking sufficiently large $L$.

For completeness, choose a Stinespring isometry $V_r$ for $\Phi_r$. Partition the source spectrum outside $Q_{a,w}$ into disjoint physical unit bins, with projections $Q_j$ contained in $\mathbf1_{[j-1,j+1]}(K_{\rm source})$. Only indices satisfying $|j-a|\ge w-1$ occur. Boundary bins can be cut by $I-Q_{a,w}$. The coherent exponential tail implies

$$
Q_j\Phi_r(P_{a,\delta})Q_j
\le C e^{-t(|j-a|-\delta-1)}Q_j
\tag{4}
$$

for a sufficiently small fixed $t>0$, uniformly in the bin and the interval. With
$Y=(I\otimes P_{a,\delta})V_r(I-Q_{a,w})$, orthogonality of the input bins gives

$$
\|Y\|^2\le\sum_j\|YQ_j\|^2
\le C\sum_{|j-a|\ge w-1}e^{-t(|j-a|-\delta-1)}
\le Ce^{-c(w-\delta)}.
$$

The sum is geometric. This proves (2), including coherent combinations of different source bins. Applying (1) proves (3). Neither a Hilbert-space dimension factor nor a square-root cross-block loss is introduced.

The source cutoff here has half-width $w$ in physical energy, and hence only $w/\sqrt L$ in the variance-one normalization. It may grow logarithmically in $L$ while that normalized width shrinks.

## Poisson localization with resolution retained

For $0<\eta\le1$, define the positive Poisson operator

$$
X_{a,\eta}
=\eta\operatorname{Im}\Phi_r((K-a-i\eta)^{-1})
=\Phi_r\left(\frac{\eta^2}{(K-a)^2+\eta^2}\right),
\qquad 0\le X_{a,\eta}\le I.
$$

Its off-resonant source block satisfies

$$
\boxed{\quad
\|(I-Q_{a,w})X_{a,\eta}(I-Q_{a,w})\|
\le Ce^{-cw}+\frac{4\eta^2}{w^2}.
\quad}
\tag{5}
$$

Indeed, on the target spectrum,

$$
\frac{\eta^2}{(x-a)^2+\eta^2}
\le\mathbf1_{\{|x-a|\le w/2\}}+\frac{4\eta^2}{w^2}I.
$$

Apply the positive unital map and use (2) with $\delta=w/2$. Equation (1) then gives

$$
\boxed{\quad
\|X_{a,\eta}\|
\le\|Q_{a,w}X_{a,\eta}Q_{a,w}\|
+Ce^{-cw}+\frac{4\eta^2}{w^2}.
\quad}
\tag{6}
$$

The off-resonant error now retains $\eta^2$. This is a proved estimate for the actual Gaussian bath, not a conditional self-energy hypothesis. With $\eta=L^{-\beta}$ and $w=A\log L$, it becomes
$CL^{-cA}+CL^{-2\beta}(\log L)^{-2}$.
The resonant compression on the right is still uncontrolled.

## Recomputed Schur complement

The positive localization estimate can be combined with a different Schur construction. Start with the full deterministic Stinespring isometry $V_r$ and let

$$
B=I\otimes K_{\rm target},\qquad
A=V_r^\dagger BV_r=\lambda_4^r K_{\rm source}.
$$

Fix $Q=Q_{a,w}$ and regard $V_Q=V_r|_{\operatorname{Ran}Q}$ as an isometry from the original-energy source window. Define

$$
\Pi_Q=V_QV_Q^\dagger,\qquad
W_Q=(I-\Pi_Q)BV_Q,\qquad
B_Q=(I-\Pi_Q)B(I-\Pi_Q)|_{\operatorname{Ran}(I-\Pi_Q)}.
$$

Because $A$ commutes with $Q$, $W_Q=WQ$, where $W=(I-V_rV_r^\dagger)BV_r$ is the full coupling. The complementary operator $B_Q$, however, also contains the discarded source subspace $V_r\operatorname{Ran}(I-Q)$.

The exact recompressed resolvent is

$$
F_Q(z)=Q\Phi_r((K-z)^{-1})Q
=\bigl(A|_{\operatorname{Ran}Q}-z-S_Q(z)\bigr)^{-1},
\qquad
S_Q(z)=W_Q^\dagger(B_Q-z)^{-1}W_Q.
\tag{7}
$$

The self-energy $S_Q$ is not $QSQ$ for the former full-source self-energy $S$. It includes the effect of eliminating the additional source directions. A lower bound for one cannot be substituted for a lower bound for the other.

Suppose at the target spectral point one could prove

$$
\operatorname{Im}S_Q(a+i\eta)\ge gI_{\operatorname{Ran}Q},
\qquad g>0.
\tag{8}
$$

This is an explicit unproved hypothesis on the recompressed system. It gives $\|F_Q(a+i\eta)\|\le(\eta+g)^{-1}$. Combining with (3), for $\eta\le w/2$,

$$
\boxed{\quad
\|\Phi_r(P_{a,\eta})\|
\le\frac{2\eta}{\eta+g}+Ce^{-cw}.
\quad}
\tag{9}
$$

Here the factor two comes from
$\mathbf1_{|x-a|\le\eta}\le2\eta\operatorname{Im}(x-a-i\eta)^{-1}$.
Alternatively, (6) gives the Poisson form

$$
\boxed{\quad
\|X_{a,\eta}\|
\le\frac{\eta}{\eta+g}+Ce^{-cw}+\frac{4\eta^2}{w^2}.
\quad}
\tag{10}
$$

These bounds avoid the resolution-independent $w^{-2}$ error from the previous argument based on the entire real pencil. In particular, $w=A\log L$ allows the localization error to be polynomially small; a suitable proved bound (8) would then turn a quantitative damping gain into a polynomial mass estimate.

No such gain is asserted here. In particular, the original-source window still contains many energies, and the recompressed complementary measure remains correlated with the bath. The point is the sharper inference from a prospective estimate, not a claimed solution of that estimate.

## Scope

Equations (2)–(6) are new quantitative bounds using only the already established transfer tail. They localize the norm of positive spectral observables to an original-energy source window, with an exponentially small sharp-window error and a Poisson error retaining its spectral resolution.

Equations (9)–(10) give a conditional route that can certify polynomial mass without choosing a polynomial source width. The actual local damping hypothesis (8) remains the required new ensemble input. The obstruction to polynomial widths in [schur-width-obstruction.md](schur-width-obstruction.md) concerned a different real-pencil projection and cannot be transferred automatically to this recomputed self-energy. The subsequent [complementary exponential transfer bound](complementary-exponential-transfer.md) provides a separate proof that sufficiently large logarithmic source windows also make (8) ineffective at polynomial damping resolution; the constants must be coordinated, and narrower logarithmic windows remain open.
