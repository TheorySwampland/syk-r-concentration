# Uniform cubic-channel anti-concentration

Status: proposed complete deductions from the [quartic-square operator estimate](quartic-square-channel.md) and the [uniform cubic fourth-commutator bound](channel-fourth-moment.md). The resulting channel bound is uniform over all coherent source vectors, including vectors chosen after seeing the bath. These arguments await independent review. They concern the conditional covariance channel of the cubic coupling, not the smallest singular value of a realized Gaussian cubic matrix and not the original eigenstate supremum.

The complete entry and current report were read before this batch. This route seeks operator estimates at the resonant energy width $L^{-1/2}$, rather than another tracial or fixed-direction result.

## Setup and input

Let $G$ be the variance-one Gaussian quartic bath on $L$ Majoranas. Write

$$
q_L=\tau(G^2),\qquad R_4=\mathsf P_4(G^2),
\qquad
\Sigma(X)=\Sigma_3(X)=\binom L3^{-1}\sum_{|S|=3}\Gamma_SX\Gamma_S.
$$

The cubic Clifford monomials are Hermitian unitaries and reverse bath parity. The map is completely positive and unital, either on the full space or as a map from one target parity block to the other source block. The symbol $q_L$ here is the random scalar spectral second moment, not an interaction order.

The two cited sibling calculations supply, on events of probability tending to one,

$$
q_L\to1,\qquad \|R_4\|=O(L^{-1/2}),\qquad \|G\|\le4\sqrt L,
\tag{1}
$$

and the dimension-free column estimate

$$
\frac1{\binom L3}\sum_{|S|=3}
(\operatorname{ad}_G^2\Gamma_S)^\dagger
(\operatorname{ad}_G^2\Gamma_S)
\le\frac{c_4}{L^2}I
\tag{2}
$$

for an absolute, unoptimized constant $c_4$. Their probability estimates can be intersected once; no energy-dependent union bound is used below. The proof of (2), based on the supplied $F_1,F_2$ Jacobian bounds and the cubic product rule, remains in its own record.

The exact cubic-channel eigenvalue on even Clifford degree $s$ is

$$
\lambda_s
=1-\frac{6s}{L}
+\frac{12s(s-1)}{L(L-1)}
-\frac{8s(s-1)(s-2)}{L(L-1)(L-2)}.
$$

In particular, $\lambda_4=1-24/L+O(L^{-2})$, $\lambda_8=1-48/L+O(L^{-2})$, and

$$
1+\lambda_8-2\lambda_4
=\frac{384(L-8)}{L(L-1)(L-2)},
\qquad
\lambda_8-\lambda_4^2=O(L^{-2}).
\tag{3}
$$

The grade-$0,4,8$ decomposition of $G^2$ gives the exact operator identity

$$
\Sigma(G^2)
=\lambda_8G^2+(1-\lambda_8)q_LI
+(\lambda_4-\lambda_8)R_4.
\tag{4}
$$

## Main operator bound

Fix $E_*>0$ and $0\le w_0<\sqrt{48}$. There is a constant $c_{w_0,E_*}>0$ such that, with probability tending to one,

$$
\boxed{
\sup_{|E|\le E_*}\sup_{0\le w\le w_0}
\left\|\Sigma\left(\mathbf1_{\{|G-E|\le w/\sqrt L\}}\right)\right\|
\le1-c_{w_0,E_*}.
}
\tag{5}
$$

The norm may be taken in either source parity sector. The projection inside the channel then lies in the opposite target sector. In particular, (5) controls every disorder-dependent coherent source vector, not merely eigenstates or vectors in the target window.

## Stinespring intertwiner

Fix a source parity block and let

$$
V\psi=\binom L3^{-1/2}(\Gamma_S\psi)_{|S|=3}.
$$

This is an isometry from the source block to the direct sum of target blocks, and $\Sigma(X)=V^\dagger(I\otimes X)V$. Put $A=\sqrt L\,G_{\rm source}$, $B=I\otimes\sqrt L\,G_{\rm target}$ and define the rectangular intertwiners

$$
W_1=BV-VA,\qquad W_2=BW_1-W_1A.
$$

Equation (2) is precisely $\|W_2\|\le\sqrt{c_4}$. Also

$$
V^\dagger W_1=(\lambda_4-1)\sqrt L\,G,
$$

and

$$
W_1^\dagger W_1
=L\left[(1+\lambda_8-2\lambda_4)G^2
+(1-\lambda_8)q_LI+(\lambda_4-\lambda_8)R_4\right].
\tag{6}
$$

Equations (1), (3), and (6) imply $\|W_1\|=O(1)$ uniformly on the full source block. In unscaled units,

$$
\|(I\otimes G)V-VG\|=O(L^{-1/2}).
\tag{7}
$$

Let $Q_R=\mathbf1_{[-R,R]}(G)$ for a fixed $R$. The part of $W_1$ orthogonal to the range of $V$ has squared column norm

$$
\begin{aligned}
W_1^\dagger(I-VV^\dagger)W_1
&=L\left[\Sigma(G^2)-\lambda_4^2G^2\right]\\
&=L\left[(\lambda_8-\lambda_4^2)G^2
+(1-\lambda_8)q_LI+(\lambda_4-\lambda_8)R_4\right].
\end{aligned}
$$

On the broad central source block, $\|GQ_R\|\le R$. Therefore

$$
\boxed{
Q_RW_1^\dagger(I-VV^\dagger)W_1Q_R
\ge(48-o(1))Q_R.
}
\tag{8}
$$

The $o(1)$ is uniform on the whole range of $Q_R$. This orthogonal variance, rather than the full derivative $W_1$, is the part that produces strict channel contraction.

## A strict characteristic-operator contraction

Define the isometry

$$
F(t)=e^{itB}Ve^{-itA},
\qquad
T(t)=V^\dagger F(t)
=\Sigma(e^{it\sqrt LG})e^{-it\sqrt LG}.
$$

Its first two derivatives satisfy

$$
F'(t)=ie^{itB}W_1e^{-itA},\qquad
F''(t)=-e^{itB}W_2e^{-itA}.
$$

For real $t$, all outer factors are unitary. Hence the operator-norm Taylor remainder is uniform in $L$:

$$
\|F(t)-V-itW_1\|\le\frac{t^2}{2}\sqrt{c_4}.
\tag{9}
$$

Choose $v_0\in(w_0^2,48)$. For all sufficiently large $L$, (8) gives, for every unit $\psi\in\operatorname{Ran}Q_R$,

$$
\|(I-VV^\dagger)F(t)\psi\|
\ge t\sqrt{v_0}-\frac{t^2}{2}\sqrt{c_4}.
$$

Because $F(t)$ is an isometry,

$$
\|T(t)\psi\|^2
=1-\|(I-VV^\dagger)F(t)\psi\|^2.
$$

Take a sufficiently small fixed $t>0$ such that

$$
a_t:=\sqrt{v_0}-\frac t2\sqrt{c_4}>w_0,
\qquad t\sqrt{v_0}\le\frac12.
$$

Then

$$
\boxed{
\|\Sigma(e^{it\sqrt LG})Q_R\|
=\|T(t)Q_R\|
\le q_t:=\sqrt{1-t^2a_t^2}<\cos(tw_0).
}
\tag{10}
$$

The equality of the two restricted norms uses the fact that $e^{it\sqrt LG}$ commutes with $Q_R$. The strict final inequality follows from $\sin(tw_0)\le tw_0<ta_t$ and $tw_0<\pi/2$.

This is an actual operator-valued characteristic-function estimate at a fixed physical time. It does not identify the operator with the scalar tracial limit $C(t)^3e^{it\sqrt LG}$; that stronger convergence has not been proved and is unnecessary for (5).

## Positive cosine majorant

For $P_{E,w}=\mathbf1_{\{|G-E|\le w/\sqrt L\}}$, elementary scalar functional calculus gives

$$
P_{E,w}
\le\frac{I+\cos(t\sqrt L(G-E))}{1+\cos(tw)},
\qquad 0\le w\le w_0.
$$

The right side is positive on the entire real line and is at least one on the target interval. Apply the completely positive map and compress to $Q_R$. Equation (10) gives, uniformly in $E$,

$$
\|Q_R\Sigma(P_{E,w})Q_R\|
\le\frac{1+q_t}{1+\cos(tw_0)}
=1-d_{w_0},
\qquad d_{w_0}>0.
\tag{11}
$$

The phase $e^{-it\sqrt LE}$ has modulus one, so no net in $E$ is needed. This argument controls all broad-central coherent source vectors, not only vectors already inside $P_{E,w}$.

## Global localization of the source

Choose $R>E_*+1$ and retain $Q_R$ from above. Let $P=P_{E,w}$ with $|E|\le E_*$, $w\le w_0$. In unscaled units the target spectrum inside $P$ is separated by a fixed positive gap from the source spectra on $Q_+=\mathbf1_{(R,\infty)}(G)$ and $Q_-=\mathbf1_{(-\infty,-R)}(G)$.

The operators $Y_\pm=(I\otimes P)VQ_\pm$ satisfy the Sylvester equations

$$
(I\otimes G)Y_\pm-Y_\pm G
=(I\otimes P)[(I\otimes G)V-VG]Q_\pm.
$$

For ordered, separated self-adjoint spectra, the inverse Sylvester map has norm at most the reciprocal of the gap, as follows directly from its convergent exponential-integral representation. Equation (7) consequently implies

$$
\|(I\otimes P)V(I-Q_R)\|=O(L^{-1/2})
$$

uniformly in the target interval. Thus, for $X=\Sigma(P)$,

$$
\|(I-Q_R)X(I-Q_R)\|=O(L^{-1}).
$$

Since $0\le X\le I$, positivity bounds its off-diagonal block by the square root of this quantity. Hence

$$
\|\Sigma(P)-Q_R\Sigma(P)Q_R\|=O(L^{-1/2}).
\tag{12}
$$

Combining (11) and (12), and taking $c_{w_0,E_*}=d_{w_0}/2$ after increasing the threshold on $L$, proves (5).

## Resolvent consequence

Let $z=E+i\eta$, $\eta>0$, and fix $0<w\le w_0$. Scalar spectral calculus gives

$$
\eta\operatorname{Im}(G-z)^{-1}
\le rI+(1-r)P_{E,w},
\qquad r=\frac{L\eta^2}{w^2+L\eta^2}.
$$

Therefore the global channel gap implies the uniform operator bound

$$
\boxed{
\left\|\eta\operatorname{Im}\Sigma((G-E-i\eta)^{-1})\right\|
\le1-c_{w_0,E_*}\frac{w^2}{w^2+L\eta^2},
\qquad |E|\le E_*.
}
\tag{13}
$$

At $\eta\asymp L^{-1/2}$ this is a strict constant improvement over the trivial unital-channel bound. It is a uniform anti-concentration estimate, not a full scalar or operator-valued local law.

The exact covariance identity from the earlier compression calculation also gives

$$
P_{E,w}\Sigma^2(P_{E,w})P_{E,w}
\le(1-c_{w_0,E_*})P_{E,w}.
\tag{14}
$$

This follows by applying the positive unital map once more to $\Sigma(P_{E,w})\le(1-c)I$. It improves the conditional Gram-variance bound, while leaving a nonzero variance scale.

## Simpler moment consequences and their distinction

The second-moment identity alone supplies a weaker global gap. Completing the square in (4) gives

$$
\begin{aligned}
\Sigma((G-E)^2)
={}&\lambda_8\left(G-\frac{\lambda_4}{\lambda_8}E\right)^2
+(1-\lambda_8)q_LI+(\lambda_4-\lambda_8)R_4\\
&+E^2\left(1-\frac{\lambda_4^2}{\lambda_8}\right)I.
\end{aligned}
$$

For bounded $E$, this is at least $(48-o(1))I/L$. Combining it with

$$
(G-E)^2\le\frac{w^2}{L}I+\|G-E\|^2(I-P_{E,w})
$$

gives only $\|\Sigma(P_{E,w})\|\le1-c_w/L^2$. This already excludes exact common source vectors, but it is much weaker than (5).

Likewise, the sibling fourth-moment estimate directly gives a constant bound on $\|P_{E,w}\Sigma(P_{E,w})P_{E,w}\|$: for a unit source vector in this window, scaled output moments obey $m_2\ge48-o(1)$ and $m_4\le C_4(w)$. Since the inside-window contribution to $m_2$ is at most $w^2$, Cauchy–Schwarz yields outside mass at least $(48-w^2-o(1))^2/C_4(w)$. That argument is restricted to source vectors already in the same window. The Stinespring characteristic estimate and macroscopic localization above are the additional steps needed for the global norm statement.

## Further functional-calculus information

The unscaled intertwining bound (7) also gives

$$
\|\Sigma(e^{itG})-e^{itG}\|\le |t|\,O(L^{-1/2}).
$$

For every fixed smooth $f$ whose Fourier transform satisfies $\int|t\widehat f(t)|\,dt<\infty$, it follows that $\|\Sigma(f(G))-f(G)\|=O(L^{-1/2})$. At resonant spectral resolution, the frequency is of order $\sqrt L$, so that bound alone is merely order one; (10) uses the orthogonal Stinespring variance to obtain strict contraction there.

There is also an exact channel identity

$$
\Sigma_3
=\frac{L^2\Sigma_1^3-(3L-2)\Sigma_1}{(L-1)(L-2)},
\qquad \Sigma_1(X)=L^{-1}\sum_i\gamma_iX\gamma_i.
$$

It follows by separating repeated from distinct indices in three successive conjugations, and gives $\|\Sigma_3-\Sigma_1^3\|_{\rm cb}=O(L^{-1})$. It does not by itself identify the resonant operator-valued transition measure with $\mu^{*3}$. The strict characteristic contraction proved here is the strongest operator conclusion presently obtained in this route.

## Remaining target

Every source vector now loses a fixed fraction of its *conditional mean cubic transition weight* from every sufficiently narrow central resonant window. This is stronger than an averaged trace statement or a rowwise bound. It does not imply that a particular realized cubic Gaussian map is bounded below on that window: its correlated coefficients can still select coherent singular directions, and the conditional Gram variance in (14) remains order one.

The original eigenstate problem couples these cubic directions to the diagonal bath blocks. Converting the new channel contraction into a lower singular-value or eigenvector mass-balance estimate is the remaining step; no such implication is claimed here.
