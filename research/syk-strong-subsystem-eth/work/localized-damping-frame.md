# Localized damping as a residual frame

Status: the localized Schur damping inequality has exact shorted-operator, inverse-compression, and residual-frame formulations. They retain cancellation between resonant and nonresonant source directions. A concrete Gaussian Kraus model shows that large realized near-dark subspaces can coexist with uniformly positive localized damping and vanishing target-window channel mass. Thus the known realized-cubic near-dark construction alone does not disprove this criterion. No estimate of the required residual frame is established for quartic SYK. The new deductions await independent review.

The [entry](../ENTRY.md) was read in full. The notation follows [channel-schur-damping.md](channel-schur-damping.md). The [realized resonant obstruction](resonant-kernel-obstruction.md) concerns a different, random contraction of a coefficient leg and is kept distinct below.

## Positive frame

At a fixed spectral point $z=a+i\eta$, $\eta>0$, write the complementary bath operator as $B_{\mathrm c}$, the root coupling as $W$, and

$$
S(z)=W^\dagger(B_{\mathrm c}-z)^{-1}W,\qquad
\mathcal D=\eta I+\operatorname{Im}S(z).
$$

Let $T$ be the full real part of the root Schur denominator and let $P=\mathbf1_{[-w,w]}(T)$, $Q=I-P$. The criterion under consideration is the full Loewner inequality $\mathcal D\ge gP$, not just its compression by $P$.

Define

$$
Y=\sqrt\eta\,(B_{\mathrm c}-z)^{-1}W,\qquad
\mathcal L=
\begin{pmatrix}
\sqrt\eta\,I\\
Y
\end{pmatrix}.
$$

Then the resolvent identity gives

$$
\boxed{\qquad \mathcal D=\mathcal L^\dagger\mathcal L\ge\eta I.\qquad}
\tag{1}
$$

The frame $\mathcal L$ depends on the actual complementary operator. Replacing its resolvent by an independent scalar law would change the object being estimated.

## Exact equivalent condition

For $P\ne0$, define the shorted operator on $\operatorname{Ran}P$ by

$$
\mathcal S_P
=P\mathcal DP-P\mathcal DQ(Q\mathcal DQ)^{-1}Q\mathcal DP.
\tag{2}
$$

The inverse is taken on $\operatorname{Ran}Q$; if $Q=0$, the second term is zero. Since $\mathcal D\ge\eta I$, every required inverse exists. The following conditions are equivalent:

$$
\boxed{
\begin{aligned}
\mathcal D&\ge gP,\\
\mathcal S_P&\ge gI_{\operatorname{Ran}P},\\
P\mathcal D^{-1}P&\le g^{-1}I_{\operatorname{Ran}P}.
\end{aligned}}
\tag{3}
$$

The first equivalence is the ordinary block Schur complement with the positive $Q$ block. The second follows because $P\mathcal D^{-1}P=\mathcal S_P^{-1}$ on $\operatorname{Ran}P$. Equivalently, conjugating the first inequality by $\mathcal D^{-1/2}$ gives $g\|\mathcal D^{-1/2}P\|^2\le1$.

Thus the largest admissible coefficient is

$$
g_*=\lambda_{\min}(\mathcal S_P)
=\|P\mathcal D^{-1}P\|^{-1}.
\tag{4}
$$

In particular the trivial inequality $\mathcal D\ge\eta I$ gives only $g_*\ge\eta$, while the channel criterion needs a quantitative improvement $g_*/\eta\to\infty$.

## Residual-frame formulation

Let $\Pi_{\mathcal LQ}$ be the orthogonal projection onto $\operatorname{Ran}(\mathcal LQ)$. Since $\mathcal L$ is injective,

$$
\Pi_{\mathcal LQ}
=\mathcal LQ(Q\mathcal DQ)^{-1}Q\mathcal L^\dagger.
$$

Define the residual frame

$$
\mathcal B_P=(I-\Pi_{\mathcal LQ})\mathcal LP.
$$

Then

$$
\boxed{\qquad \mathcal B_P^\dagger\mathcal B_P=\mathcal S_P.\qquad}
\tag{5}
$$

Consequently $\mathcal D\ge gP$ is equivalent to the least-singular-value bound
$s_{\min}(\mathcal B_P|_{\operatorname{Ran}P})\ge\sqrt g$. Its variational form is

$$
\langle v,\mathcal S_Pv\rangle
=\inf_{q\in\operatorname{Ran}Q}\|\mathcal L(v+q)\|^2,
\qquad v\in\operatorname{Ran}P.
\tag{6}
$$

The minimizing completion is $q=-(Q\mathcal DQ)^{-1}Q\mathcal DPv$. Formula (6) makes the missing cross-block control explicit: an apparently well-observed resonant vector can be canceled by a nonresonant completion.

A useful sufficient pair of estimates is obtained by writing

$$
A=P\mathcal DP,\quad C=Q\mathcal DQ,\quad B=P\mathcal DQ,
\qquad
\kappa=\|A^{-1/2}BC^{-1/2}\|.
$$

The exact factorization

$$
\mathcal S_P
=A^{1/2}\bigl[I-A^{-1/2}BC^{-1}B^\dagger A^{-1/2}\bigr]A^{1/2}
$$

shows that

$$
A\ge dP,\quad \kappa\le\kappa_0<1
\quad\Longrightarrow\quad
\mathcal D\ge (1-\kappa_0^2)dP.
\tag{7}
$$

The normalized cross block $\kappa$ is the angle between the two whitened frame ranges. The estimates must apply to the actual random $P$, $Y$, and complementary resolvent. Positivity alone does not keep this angle away from one.

For example, with $P=\operatorname{diag}(1,0)$ and
$\mathcal D=\begin{psmallmatrix}1&1-\eta\\1-\eta&1\end{psmallmatrix}$ for $0<\eta<1$, one has $\mathcal D\ge\eta I$ and $P\mathcal DP=P$, but
$g_*=1-(1-\eta)^2=2\eta-\eta^2$. This is why a strong compressed diagonal block does not suffice.

## A regularized capture identity

Put

$$
H_\eta=(B_{\mathrm c}-a)^2+\eta^2I.
$$

The matrix inversion lemma applied to (1) gives

$$
\boxed{\quad
\mathcal D^{-1}
=\eta^{-1}\left[I-W^\dagger(H_\eta+WW^\dagger)^{-1}W\right].
\quad}
\tag{8}
$$

Therefore the localized condition is also equivalent to

$$
\boxed{\quad
P W^\dagger(H_\eta+WW^\dagger)^{-1}WP
\ge (1-\eta/g)P.
\quad}
\tag{9}
$$

This is a positive formulation on the resonant subspace which already includes the optimal nonresonant completion. Its left side lies between zero and $I$. A gain $g\gg\eta$ asks that it approach the identity uniformly on that subspace. The inverse contains both the complementary detuning square and the actual coupling Gram operator; neither may be dropped.

## Compatibility with realized near-dark subspaces

The following model shows that even large near-dark subspaces of a realized Gaussian Kraus map do not logically force $g_*=O(\eta)$. It is a comparison model, not a quartic SYK ensemble.

Take source and target spaces $\mathbb C^D$. Use Kraus matrices

$$
L_{ij}=D^{-1/2}|i\rangle\langle j|,
\qquad 1\le i,j\le D.
$$

Their covariance channel is exactly depolarizing:

$$
\Phi(X)=\sum_{ij}L_{ij}^\dagger XL_{ij}
=\frac{\operatorname{Tr}X}{D}I.
\tag{10}
$$

Let the target Hamiltonian have the symmetric simple grid
$x_j=-1+(2j-1)/D$ on $[-1,1]$. The root Hamiltonian in its Stinespring Schur decomposition is
$A=\Phi(K)=0$. At $z=i\eta$,

$$
F(i\eta)=\Phi((K-i\eta)^{-1})=ih_D(\eta)I,
\qquad
h_D(\eta)=\frac1D\sum_j\frac{\eta}{x_j^2+\eta^2}.
$$

Since the grid is symmetric, the real part vanishes exactly. From $F^{-1}=T-i\mathcal D$,

$$
T=0,\qquad \mathcal D=h_D(\eta)^{-1}I.
\tag{11}
$$

The midpoint Riemann-sum estimate, using the total variation of the integrand, gives

$$
h_D(\eta)=\arctan(1/\eta)+O((D\eta)^{-1}).
$$

Thus for any $\eta_D\to0$ with $D\eta_D\to\infty$,
$\mathcal D\to(2/\pi)I$. For every $w>0$, the resonant projection is $P=I$ and the localized damping coefficient stays positive. At the same time every target interval satisfies

$$
\|\Phi(\mathbf1_{[a-\delta,a+\delta]}(K))\|
=\frac{\#\{j:|x_j-a|\le\delta\}}D
\le\delta+D^{-1}.
\tag{12}
$$

Now realize the Gaussian Kraus map

$$
C_D=\sum_{ij}z_{ij}L_{ij}
=D^{-1/2}(z_{ij}),\qquad z_{ij}\sim\mathcal N_{\mathbb C}(0,1)
$$

independently. It has covariance $\mathbb E[C_D^\dagger XC_D]=\Phi(X)$.

Choose an integer $k<D$, and let $\mathcal U_D$ be the kernel of the first $D-k$ rows of $C_D$. Almost surely $\dim\mathcal U_D=k$. An orthonormal basis of this kernel depends only on those rows. Conditional on that basis, the remaining $k$ rows restricted to $\mathcal U_D$ form a $k\times k$ matrix of independent complex Gaussians with entry variance $1/D$. A two-sided $1/4$-net of the complex unit sphere has at most $9^{4k}$ pairs, while every fixed bilinear matrix element has tail $e^{-Dt^2}$. The standard net interpolation factor of two therefore gives, with absolute constants,

$$
\boxed{\quad
\Pr\left[\|C_D|_{\mathcal U_D}\|>C\sqrt{k/D}\right]\le2e^{-ck}.
\quad}
\tag{13}
$$

Hence for every $k_D\to\infty$ with $k_D/D\to0$, there is a whole $k_D$-dimensional near-dark subspace with high probability, while the localized damping (11) and small-window bound (12) both hold. For example $k_D=\lfloor D/\sqrt{\log D}\rfloor$ has almost the full exponential dimension when $D$ itself is exponential in system size, yet its coupling norm tends to zero. All these input vectors have the same exact root energy $A=0$.

The mechanism is elementary: a realized $C_D$ contracts the Kraus index with one random coefficient vector, permitting cancellation after selecting the input. The covariance channel and its residual frame retain all Kraus components. A near-kernel of that one contraction need not be a near-kernel of $\mathcal B_P$.

## Consequence for the current route

The existing quartic/cubic near-dark vectors concern a realized independent Gaussian cubic contraction. Their existence, including large multiplicity and energy localization, does not by itself estimate the residual frame (5) or violate the localized damping criterion. Conversely, the comparison model does not prove that the actual SYK residual frame is bounded below.

A concrete next input would be the joint bound (7), or the positive capture estimate (9), for the actual resonant projection of the full real Schur pencil. These formulas preserve the adaptive projection and all nonresonant cancellation. The [Gaussian reconstruction identity](gaussian-schur-reconstruction.md) shows that the full deterministic Stinespring complement retains every quartic coefficient, so conditioning on it leaves no independent coupling noise. Angular averaging would have to preserve that joint structure.
