# Cubic outlier avoidance for full resolvent vectors

Status: complete proposed derivation, awaiting independent review. The coherent dressing theorem now implies a bound for actual full-Hamiltonian spectral vectors, uniformly over every diagonal-bath seed and every real spectral center. Their normalized outlier weight vanishes whenever the imaginary part satisfies $\eta\sqrt L\to\infty$. A relative resolvent approximation avoids polynomial prefactors in $L$ or $\eta^{-1}$. A matching approximation obstruction explains why this argument does not reach the resonant scale $\eta\asymp L^{-1/2}$ or exact eigenvectors.

The subsequent [imaginary-time and weighted approximation theorem](cavity-imaginary-time-localization.md) proves the missing exponential source moment and controls polynomial growth on the entire real axis. At bounded physical detuning it extends actual full-resolvent avoidance to $\eta\sqrt L\log L\to\infty$, including below resonance. The global-interval obstruction below remains valid for that different approximation requirement; exact eigenvectors remain unresolved.

The [entry](../ENTRY.md) was read in full. The input is [cubic-outlier-dressing.md](cubic-outlier-dressing.md); its bath independence and adaptive-vector quantifiers are retained. No independent-entry replacement or new numerical calculation is used.

## Full Hamiltonian and seed

Use the actual cavity decomposition on the positive-parity sector,

$$
H=\begin{pmatrix}A&\sqrt v\,C\\\sqrt v\,C^*&D\end{pmatrix},
\qquad A=(H_0+K)_+,\quad D=(H_0-K)_-,\quad v\asymp L^{-1},
$$

where $L=N-2$. For a fixed $0<\delta<1$, let

$$
\mathsf P=\operatorname{diag}(P_+,P_-),
\quad P_+=\mathbf1_{\{\operatorname{dist}(CC^*,\{0,2\})>\delta\}},
\quad P_-=\mathbf1_{\{\operatorname{dist}(C^*C,\{0,2\})>\delta\}}.
$$

Let $e_j^+=(u_j^+,0)$ and $e_j^-=(0,u_j^-)$ be the embedded exact eigenvectors of the two actual diagonal baths. Together they form an orthonormal basis of the full selected sector. These seeds depend on $(H_0,K)$ and are independent of $C$; the full resolvent vectors below depend on every coefficient family.

Fix $\alpha>0$ permitted by the dressing theorem and put $s_L=\lfloor\alpha L\rfloor$. On its exponentially high-probability event, for a fixed $\gamma>0$, the direct sum of the two degree-$s_L$ dressing spaces anchored at each seed obeys

$$
\|\mathsf P\mathsf Q_j^\epsilon\|\le\varepsilon_L,
\qquad \varepsilon_L=e^{-\gamma L}.
\tag{1}
$$

Every term of $H$ has bath Clifford degree at most four. Hence every polynomial $p$ of degree at most $\lfloor s_L/4\rfloor$ satisfies

$$
p(H)e_j^\epsilon\in\operatorname{Ran}\mathsf Q_j^\epsilon,
\qquad
\|\mathsf Pp(H)e_j^\epsilon\|
\le\varepsilon_L\|p(H)e_j^\epsilon\|.
\tag{2}
$$

Its coefficients may depend on all the disorder and on a chosen spectral parameter. This statement concerns powers of the actual coupled Hamiltonian, including every intervening bath and cavity factor.

The normalized quartic Gaussian matrix series also gives, for a sufficiently large fixed $C_0$,

$$
\Pr[\|H\|>R_L]\le Ce^{-cL},\qquad R_L=C_0\sqrt L.
\tag{3}
$$

Indeed, its matrix variance is the identity; the Gaussian series bound is $2D_Ne^{-R_L^2/2}$, while $\log D_N=O(L)$. We intersect (1) and (3), without requiring independence of those events.

## Relative polynomial approximation

Let $H$ be any Hermitian matrix with spectrum in $[-R,R]$, let $z=E+i\eta$, $\eta>0$, and let $m\ge1$. With $T_m$ the Chebyshev polynomial, set

$$
q_m(x;z)=\frac{T_m(x/R)}{T_m(z/R)},
\qquad p_{m-1}(x;z)=\frac{1-q_m(x;z)}{x-z}.
\tag{4}
$$

The second expression is a polynomial of degree at most $m-1$, since $q_m(z;z)=1$. The denominator $T_m(z/R)$ is nonzero because all its zeros are real.

Choose $w=z/R+\sqrt{(z/R)^2-1}$ with $|w|>1$, and write $g(z)=\log|w|$. The representation $z/R=\cosh(g+i\theta)$ gives

$$
\eta/R=\sinh(g)\sin\theta\le\sinh(g),
\qquad g(z)\ge\operatorname{arsinh}(\eta/R).
$$

Since $T_m(z/R)=(w^m+w^{-m})/2$, the reverse triangle inequality gives $|T_m(z/R)|\ge\sinh(mg(z))$. On the real interval, $|T_m(x/R)|\le1$. Thus

$$
\sup_{x\in[-R,R]}|q_m(x;z)|\le d_m(\eta,R),
\qquad
d_m(\eta,R)=\operatorname{csch}\!\left(m\operatorname{arsinh}(\eta/R)\right).
\tag{5}
$$

Functional calculus applied to $(x-z)^{-1}-p_{m-1}(x;z)=q_m(x;z)(x-z)^{-1}$ proves, for every vector $e$,

$$
\boxed{
\|[(H-z)^{-1}-p_{m-1}(H;z)]e\|
\le d_m(\eta,R)\,\|(H-z)^{-1}e\|.
}
\tag{6}
$$

This is a relative error for each spectral vector. An absolute estimate $\eta^{-1}d_m$, followed by a lower bound on the resolvent-vector norm, would introduce an unnecessary polynomial loss.

## Full spectral-vector theorem

Set $m_L=\lfloor s_L/4\rfloor+1$ and define

$$
\xi_{j,\epsilon}(E,\eta)
=\frac{(H-E-i\eta)^{-1}e_j^\epsilon}
{\|(H-E-i\eta)^{-1}e_j^\epsilon\|}.
\tag{7}
$$

The denominator is nonzero. On the common event, (2) and (6) imply

$$
\boxed{
\sup_{j,\epsilon,E\in\mathbb R}
\|\mathsf P\xi_{j,\epsilon}(E,\eta)\|
\le\min\left\{1,\varepsilon_L+(1+\varepsilon_L)d_{m_L}(\eta,R_L)\right\}.
}
\tag{8}
$$

Indeed, put $y=(H-z)^{-1}e_j^\epsilon$ and $y_0=p_{m_L-1}(H;z)e_j^\epsilon$. Then $\|y-y_0\|\le d_{m_L}\|y\|$, while $\|\mathsf P y_0\|\le\varepsilon_L\|y_0\|\le\varepsilon_L(1+d_{m_L})\|y\|$.

For $0<\eta\le R_L$ and $\eta\sqrt L$ larger than a fixed constant, this yields

$$
\boxed{
\sup_{j,\epsilon,E\in\mathbb R}
\|\mathsf P\xi_{j,\epsilon}(E,\eta)\|^2
\le C\left(e^{-cL}+e^{-c\eta\sqrt L}\right),
}
\tag{9}
$$

with overall failure at most $Ce^{-c'L}$. The constants depend on the fixed outlier threshold and dressing fraction. The event is simultaneous in all positive $\eta$ and all real centers; (9) simply states a useful simplification of (8).

For every deterministic $\eta_L$ with $\eta_L\sqrt L\to\infty$, all normalized full resolvent vectors therefore have vanishing outlier weight in probability. At $\eta_L=A\log L/\sqrt L$, the bound is a negative power of $L$ with exponent proportional to $A$. At fixed positive $\eta$, it is exponentially small in $\sqrt L$.

These are actual full-Hamiltonian vectors. Their expansion uses the full coupled eigenpairs:

$$
(H-E-i\eta)^{-1}e_j^\epsilon
=\sum_a\frac{\langle\psi_a,e_j^\epsilon\rangle}{E_a-E-i\eta}\psi_a.
\tag{10}
$$

The conclusion controls this coherent sum, not only a trace or an independent bath vector. The center, resolution and seed index may all be selected after observing the disorder, within the simultaneous bound.

## Positive spectral filter

The same argument applies to the positive Lorentzian filter

$$
f_{E,\eta}(x)=\frac{\eta^2}{(x-E)^2+\eta^2}.
$$

Use conjugate polynomials from (4), with $m$ chosen so that $2(m-1)\le\lfloor s_L/4\rfloor$. The polynomial

$$
\widetilde p(x)=\eta^2p_{m-1}(x;E+i\eta)p_{m-1}(x;E-i\eta)
$$

has degree at most $2m-2$. For real $x$, the two residual polynomials are conjugate, so

$$
\left|1-\frac{\widetilde p(x)}{f_{E,\eta}(x)}\right|
=|q_m+\overline q_m-|q_m|^2|
\le2d_m+d_m^2.
\tag{11}
$$

The relative estimate (6) therefore holds for $f_{E,\eta}(H)e_j^\epsilon$ with error $2d_m+d_m^2$. The analogue of (9), with changed constants, follows for every normalized positive-filter vector

$$
\frac{f_{E,\eta}(H)e_j^\epsilon}{\|f_{E,\eta}(H)e_j^\epsilon\|}.
\tag{12}
$$

No sharp spectral-projector statement is inferred by discontinuously truncating this analytic filter.

## Resolution obstruction

There is a matching obstruction for polynomial approximation required to work relatively over the whole spectral interval. Suppose $p$ has degree at most $m-1$ and set $q(x)=1-(x-z)p(x)$. Then $q$ has degree at most $m$, $q(z)=1$, and the maximum relative resolvent error is $\|q\|_{[-R,R]}$.

The function

$$
F(w)=w^m q\!\left(\frac R2(w+w^{-1})\right)
$$

is a polynomial of degree at most $2m$. On $|w|=1$, its modulus is at most $\|q\|_{[-R,R]}$. Applying the maximum principle to its reversed polynomial gives, for $|w|>1$,

$$
\left|q\!\left(\frac R2(w+w^{-1})\right)\right|
\le\|q\|_{[-R,R]}|w|^m.
$$

At $z=i\eta$, the corresponding $|w|$ equals $e^{\operatorname{arsinh}(\eta/R)}$. Hence

$$
\boxed{
\inf_{\deg p\le m-1}\sup_{x\in[-R,R]}
|1-(x-i\eta)p(x)|
\ge e^{-m\operatorname{arsinh}(\eta/R)}.
}
\tag{13}
$$

The Chebyshev construction is optimal at this exponential scale. With $m=O(L)$ and $R\asymp\sqrt L$, this lower bound stays positive when $\eta\sqrt L=O(1)$, and tends to one if $\eta\sqrt L\to0$. A better whole-interval polynomial cannot remove this restriction while staying inside the proved degree budget.

This is a limitation of uniform approximation on the global spectral interval, not a theorem that actual full resolvent vectors acquire outlier weight there. A source-weighted approximation could do better if spectral tails and polynomial growth outside a narrow interval were controlled together. A narrow-interval Chebyshev approximation plus a tail estimate alone is insufficient: its growth outside that interval must also be bounded in the actual source spectral measure. No such weighted argument is established here.

## Exact eigenvector extraction

At fixed size and a simple full eigenvalue $E_a$, any seed with $b=\langle\psi_a,e_j^\epsilon\rangle\ne0$ satisfies $\xi_{j,\epsilon}(E_a,\eta)\to\psi_a$ up to phase as $\eta\downarrow0$. This limit is outside the proved vanishing-error regime.

The scale dependence is explicit. If $g_a=\min_{b\ne a}|E_b-E_a|$, the non-pole remainder in (10), at $E=E_a$, has norm at most $\sqrt{1-|b|^2}/g_a$. The pole has norm $|b|/\eta$. Isolating the eigenvector by this estimate therefore requires

$$
\frac{\eta}{|b|g_a}\longrightarrow0.
\tag{14}
$$

No uniform lower bound on $|b|g_a$ at scale $L^{-1/2}$ is available. The exponential basis size guarantees only that some $|b|\ge D_N^{-1/2}$; it does not connect (14) to $\eta\sqrt L\to\infty$.

The result supplies full coherent spectral-vector localization above the resonant scale. Sharp spectral subspaces and exact eigenvectors still require information beyond bounded-degree dressing and global analytic approximation. The half-dimensional main cubic dark branch is not part of the outlier projection and remains outside this result.
