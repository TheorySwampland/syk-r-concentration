# A finite noise comparison for adaptive threshold currents

Status: after a specified amount of coefficient OU noise, the conditional expected dephasing energy contracts uniformly for every operator chosen from the original disorder. There is an $O(N^{-1})$ bound for arbitrary traceless operators and a stronger trace-norm bound which gives exponential contraction for the entire rare threshold subspace, its full weighted current, and its residual operator. All Gaussian-chaos components are retained, and no inverse-gap expectation is required. The comparison concerns a new disorder realization; the missing same-Hamiltonian interface is stated explicitly. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. This uses the supplied fixed-direction eigenvector theorem recorded in [literature-route.md](literature-route.md), together with the exact Clifford algebra. It continues the hard-threshold formulation in [weighted-current-regression.md](weighted-current-regression.md).

## The averaged exact dephasing channel

Let $D=2^{N/2-1}$, $n=N/2=4k+1$, and let $\mathcal D_H$ be rank-one energy dephasing in positive parity. Define the deterministic channel

$$
\mathcal T(X)=\mathbb E_J\mathcal D_{H(J)}(X),
\qquad \tau=D^{-1}\operatorname{Tr}.
$$

It is positive, unital, trace preserving, and self-adjoint on Hilbert–Schmidt space. Since each dephasing is an orthogonal projection,

$$
\mathbb E\|\mathcal D_H(X)\|_{2,\tau}^2
=\langle X,\mathcal T(X)\rangle_{2,\tau}.
\tag{1}
$$

There is a uniform estimate over the whole traceless operator space:

$$
\boxed{
\mathbb E\|\mathcal D_H(X)\|_{2,\tau}^2
\le\frac1{n+2}\|X\|_{2,\tau}^2,
\qquad \tau X=0.
}
\tag{2}
$$

To prove it, choose the even Clifford monomials of degrees $0,2,\ldots,n-1$ as an orthonormal basis of the selected operator algebra. Complementary supports give the same selected-sector operator up to phase, and this choice takes exactly one from each pair. There is no even middle degree because $n$ is odd. Thus no self-dual middle representation is omitted.

Even Majorana sign changes make $\mathcal T$ diagonal in this basis; their characters distinguish the chosen supports, since the only ambiguity would be complementary supports. Signed permutations make its multiplier $d_s$ depend only on degree. For a nonidentity representative,

$$
0\le d_s=\mathbb E\frac1D\sum_j
|\langle\psi_j,\Gamma_S\psi_j\rangle|^2
\le\frac1{N-s+1}\le\frac1{n+2}.
$$

The middle inequality is the anticommuting-family estimate from the weak subsystem proof, valid for every even $s$ rather than only fixed small degrees. Equation (2) follows by orthogonality and also applies to non-Hermitian traceless $X$.

## A stronger trace norm estimate

Define

$$
\Lambda_N=\max\left\{1,
D\sup_{\|u\|=1}\mathbb E\max_j|\langle u,\psi_j(H)\rangle|^2\right\}.
$$

The supremum is over deterministic vectors. The supplied [He theorem](../input/arxiv-2609.35024v1/source/SYK_delocalization.tex), Theorem 1.1, gives

$$
\Lambda_N\le\exp[C\sqrt{N\log N}]=\exp[o(N)]
\tag{3}
$$

for a fixed constant $C$ and sufficiently large $N$. Indeed choose a fixed tail parameter so the theorem's exponentially small failure term is $o(D^{-1})$, and integrate the bounded squared overlap. The positive-sector eigenbasis is part of a full parity eigenbasis; replacing its full dimension $2D$ by $D$ only changes a constant. The statement applies to arbitrary deterministic vector sequences, so it also bounds the displayed supremum.

For $X\ge0$, this yields the positive operator inequality

$$
\boxed{\mathcal T(X)\le\Lambda_N\tau(X)I.}
\tag{4}
$$

For a rank-one projector $P_u$ and any unit $v$,

$$
\langle v,\mathcal T(P_u)v\rangle
=\mathbb E\sum_j|\langle u,\psi_j\rangle|^2
|\langle v,\psi_j\rangle|^2
\le\mathbb E\max_j|\langle u,\psi_j\rangle|^2.
$$

This proves (4) for rank one, and positive spectral decomposition proves it in general. This is an averaged-channel use of the fixed-direction theorem; it is not a bound on a sample-dependent subsystem projector in its own eigenbasis.

For every complex matrix $X$, polar decomposition and Cauchy–Schwarz give

$$
|\langle\psi,X\psi\rangle|^2
\le\langle\psi,|X|\psi\rangle
\langle\psi,|X^\dagger|\psi\rangle.
$$

Apply Cauchy–Schwarz again over the joint disorder/eigenstate average and use (4) for the two positive factors. Since their traces agree,

$$
\boxed{
\mathbb E\|\mathcal D_H(X)\|_{2,\tau}^2
\le\Lambda_N\|X\|_{1,\tau}^2,
\qquad \|X\|_{1,\tau}=\tau|X|.
}
\tag{5}
$$

For a projector $W$ with rank fraction $p=\tau W$, (5) is $\mathbb E\|\mathcal D_H(W)\|_2^2\le\Lambda_Np^2$, rather than merely a constant times $p/N$.

## Conditional finite coefficient noise

Now draw original disorder $J$ and independent standardized Gaussian disorder $G$, and put

$$
J_t=e^{-t}J+\sqrt{1-e^{-2t}}G,
\qquad M=\binom N4.
\tag{6}
$$

This $t$ is coefficient OU time, not Hamiltonian evolution time. Conditional on $J=x$, the new coefficients have law $N(\rho x,(1-\rho^2)I_M)$, where $\rho=e^{-t}$.

Let $L_{\rho,x}$ be this law's density relative to standard Gaussian measure. Direct Gaussian integration gives, for $q>1$,

$$
\begin{aligned}
\|L_{\rho,x}\|_q
={}&(1-\rho^2)^{-M(q-1)/(2q)}
[1+(q-1)\rho^2]^{-M/(2q)}\\
&\times\exp\left[
\frac{(q-1)\rho^2|x|^2}{2[1+(q-1)\rho^2]}
\right].
\end{aligned}
$$

In particular,

$$
\boxed{
|x|^2\le4M,\quad q\ge2,\quad
\rho^2\le\frac1{16Mq}
\quad\Longrightarrow\quad \|L_{\rho,x}\|_q\le2.
}
\tag{7}
$$

Dropping the negative logarithmic factor and using $-\log(1-u)\le u/(1-u)$ already proves this bound.

For $Y\ge0$ with $Y\le b$, Hölder gives

$$
\mathbb E[Y(J_t)\mid J=x]
\le2b^{1/q}(\mathbb E_\gamma Y)^{1-1/q}.
\tag{8}
$$

Apply this to $Y(H)=\|\mathcal D_H(X)\|_2^2\le\|X\|_2^2$. If $\tau X=0$, equations (2) and (8), with $q\ge\log(n+2)$, imply

$$
\mathbb E[\|\mathcal D_{H(J_t)}X\|_2^2\mid J=x]
\le\frac{C}{n+2}\|X\|_2^2.
\tag{9}
$$

For the trace-norm estimate use (5). Every nonzero $D\times D$ matrix satisfies

$$
\frac{\|X\|_{1,\tau}^2}{\|X\|_{2,\tau}^2}\ge D^{-1}.
$$

Choosing $q\ge\log D$ absorbs the resulting factor $D^{1/q}\le e$ in (8). Thus, with

$$
q_N=\max(2,\log D),\qquad
t_N=\tfrac12\log(16Mq_N)=\tfrac52\log N+O(1),
\tag{10}
$$

the following conditional bounds hold on $|J|^2\le4M$, for every $t\ge t_N$:

$$
\boxed{
\begin{aligned}
\mathbb E[\|\mathcal D_{H(J_t)}X\|_2^2\mid J]
&\le C\Lambda_N\|X\|_{1,\tau}^2,&&\text{all }X,\\
\mathbb E[\|\mathcal D_{H(J_t)}X\|_2^2\mid J]
&\le\frac C{n+2}\|X\|_2^2,&&\tau X=0.
\end{aligned}
}
\tag{11}
$$

The bounds are uniform in $X$, so $X$ may be any measurable function of the original disorder $J$. It may not depend on the fresh Gaussian draw $G$. These are uniform conditional expectation bounds, not one realized event contracting every matrix simultaneously.

For the Hilbert–Schmidt-only estimate (9), the shorter choice $q=\max(2,\log(n+2))$ suffices. Its OU time is $2\log N+\tfrac12\log\log N+O(1)$. An $O(N^{-1})$ conclusion at exactly $2\log N$ is not claimed. The original norm restriction fails with probability at most $e^{-cM}$ by a Gaussian-radius bound.

## Adaptive threshold current and residual

For a fixed Hermitian bilinear involution $A=i\gamma_a\gamma_b$, take the exact diagonal $B=\mathcal D_H(A)$ and the hard threshold projector

$$
W=\mathbf1_{[-1,1]}(H)\mathbf1_{\{|B|>\epsilon\}},
\qquad p=\tau W.
$$

For any positive regularization chosen measurably from the original disorder, let $K_\eta,B_\eta$ have the definitions in the current record and put

$$
Q_\eta=\tfrac12(WK_\eta+K_\eta W),
\qquad
Y_\eta=W\left[\mathcal D_H(AB_\eta)-B^2\right].
\tag{12}
$$

The second bracket is the positive diagonal operator with entries $R_{j,\eta}$ from the weighted regression record. Thus $Y_\eta\ge0$ is precisely the threshold residual operator. Their ranks satisfy

$$
\operatorname{rank}Q_\eta\le2\operatorname{rank}W,
\qquad \operatorname{rank}Y_\eta\le\operatorname{rank}W.
$$

Normalized Schatten Cauchy–Schwarz and (11) prove, conditionally on the original disorder in its norm event,

$$
\boxed{
\begin{aligned}
\mathbb E\|\mathcal D_{H(J_t)}W\|_2^2&\le C\Lambda_Np\,\|W\|_2^2,\\
\mathbb E\|\mathcal D_{H(J_t)}Q_\eta\|_2^2&\le2C\Lambda_Np\,\|Q_\eta\|_2^2,\\
\mathbb E\|\mathcal D_{H(J_t)}Y_\eta\|_2^2&\le C\Lambda_Np\,\|Y_\eta\|_2^2.
\end{aligned}
}
\tag{13}
$$

Every current component is retained. The bound is multiplicative in its realized norm, so it does not assume that an unregularized current has an integrable squared inverse-gap norm across the original disorder.

The [selected-eigenstate sphere tail](selected-subsystem-eth.md) makes (13) exponentially strong for a fixed $\epsilon>0$. Put $b_N=(N-1)\epsilon^2/4$. Summing the fixed-index tail and applying Markov gives

$$
\Pr[p>e^{-b_N}]\le2e^{-b_N}.
$$

On its complement, each conditional retained-energy ratio in (13) is at most $C\exp[-b_N+o(N)]$. Conditional Markov and a union over the three specified operators show that, for any chosen measurable $\eta(J)>0$, with joint failure probability at most

$$
e^{-cM}+2e^{-b_N}+C\Lambda_Ne^{-b_N/2}
=\exp[-\epsilon^2N/8+o(N)],
$$

all three ratios are at most $e^{-b_N/2}$. A zero input operator is assigned ratio zero. No simultaneous statement over choices made after observing the fresh disorder is intended.

Thus the whole exceptional spectral subspace, its full threshold current, and its positive residual become almost entirely off diagonal in the new energy basis, at an exponentially small relative-energy rate.

## The same Hamiltonian interface remains

The theorem controls exact dephasing in $H(J_t)$ of an operator selected using $H(J)$. It does not compare the original threshold selector $W(J)$ with the newly selected $W(J_t)$, or the transported current $Q_\eta(J)$ with $Q_\eta(J_t)$. Those are additional correlated questions.

In particular, dephasing preserves $\tau Y_\eta$. Its small squared diagonal norm in a new basis does not make the original positive residual mass small. Likewise an exponentially sparse but exponentially large bad eigenspace can lose its diagonal structure under disorder noise without being absent in either realization. The supplied fixed-direction theorem and spin invariance also hold for the quadratic control ensemble, so this finite-noise comparison alone cannot imply the quartic strong-ETH assertion.

The new quantitative input is (11), with all adaptive conditioning specified, and its exponential threshold consequence (13). A same-Hamiltonian signed comparison or a justified relation between the two disorder-dependent selectors is still required to turn it into an exact high-moment amplitude estimate.

The subsequent [two-time spectral-selector theorem](two-time-spectral-selector.md) supplies such a relation for low-rank operators commuting with their own Hamiltonian. It compares the same adaptive rule at both OU endpoints, proves decorrelation at times much larger than $\log N/N$, and expresses the original bad-subsystem probability through a positive selector noise budget at the exact $D^{-1}$ scale. The required budget upper bound remains unproved; the off-diagonal current is not covered automatically by this commuting-operator extension.
