# Scalar Hessian Gram and the size of its quartic remainder

Status: complete proposed Gaussian four-form calculation, awaiting independent review. The scalar auxiliary Hessian square is uniformly isotropic with error $O(N^{-1})$ after multiplying by $N$, with exponentially high probability. The remaining degree-four auxiliary block has an exact nonzero normalized squared size, asymptotic to $144/N$. This isolates the part of the current Gram that still requires exact-eigenstate information; no small adaptive eigenstate expectation of that remainder is claimed.

The [entry](../ENTRY.md) was read in full. The calculation uses the exact Hessian identity retained in [fourth-chaos-operator.md](fourth-chaos-operator.md), without rerunning its algebra diagnostics. Markdown follows the repository style skill.

## Scalar contraction identity

Let

$$
G=\sum_{|I|=4}J_I\Gamma_I,
\qquad J_I\sim\mathcal N(0,M^{-1}),
\qquad M=\binom N4,
$$

with independent real coefficients, and extend $J$ antisymmetrically to ordered indices. Overall Clifford phase conventions do not affect the Gram formulas below. Put

$$
d_a=\partial_aG,
\qquad H_{ab}=\partial_bd_a,
\qquad S=\mathsf P_0(H^2),
\qquad Q=\mathsf P_4(H^2).
$$

Here $H$ is self-adjoint as an auxiliary block matrix, although each entry is anti-Hermitian. Let $T$ be the real contraction Gram

$$
T_{ab}=\sum_{i<j<k}J_{aijk}J_{bijk}.
\tag{1}
$$

Then

$$
\boxed{S=3T.}
\tag{2}
$$

Indeed $H_{ab}=\sum_{i<j}J_{abij}\gamma_i\gamma_j$. In the scalar part of $(H^2)_{ab}=\sum_cH_{ac}H_{cb}$, physical orthogonality retains the same quadratic support in the two factors. The skew auxiliary sign cancels the negative square of that quadratic monomial. Each complementary triple occurs three times, according to the contracted auxiliary label $c$, proving (2).

For any fixed real unit vector $v$, orthogonal invariance of the Gaussian four-form gives the exact distribution

$$
v^{\mathsf T}Tv\ \stackrel d=\ M^{-1}\chi_r^2,
\qquad r=\binom{N-1}{3}=\frac{4M}{N}.
$$

Consequently

$$
\boxed{\frac N{12}v^{\mathsf T}Sv\ \stackrel d=\ \frac{\chi_r^2}{r},
\qquad \mathbb ES=\frac{12}{N}I_N.}
\tag{3}
$$

The shared four-form coefficients do not make the rows of the contraction matrix independent. Equation (3) uses the exact distribution of every fixed-direction quadratic form instead.

## Operator concentration

For $0<t\le1$, the chi-square Chernoff bound gives

$$
\Pr\big[|v^{\mathsf T}(NS-12I)v|>12t\big]
\le2e^{-rt^2/8}.
$$

A $1/4$ net of the real unit sphere has at most $9^N$ points. The self-adjoint quadratic-form net inequality therefore yields

$$
\boxed{
\Pr[\|NS-12I\|>24t]
\le2\exp\left(N\log9-\frac{rt^2}{8}\right).
}
\tag{4}
$$

Taking $t=A/N$ with a sufficiently large fixed $A$ proves

$$
\boxed{\|NS-12I\|\le C/N}
\tag{5}
$$

with failure at most $Ce^{-cN}$. The bound is simultaneous in all auxiliary directions, including directions selected after observing the entire disorder.

Using the full chi-square upper and lower tails in the same net argument, and integrating the resulting tail, gives for every $p\ge1$

$$
\boxed{
\bigl(\mathbb E\|NS-12I\|^p\bigr)^{1/p}
\le C\left[\sqrt{\frac{N+p}{N^3}}+\frac{N+p}{N^3}\right].
}
\tag{6}
$$

In particular the bound is $O(N^{-1})$ uniformly for $1\le p\le N$. All constants above are absolute after excluding finitely many small sizes.

## An exact scalar second moment

The same fixed-direction law gives a useful check and a sharper scalar identity. Since $\operatorname{Tr}T=4\tau G^2$,

$$
\mathbb E(\operatorname{Tr}T)^2=16(1+2/M),
\qquad
\mathbb E(v^{\mathsf T}Tv)^2=16/N^2+8/(NM).
$$

Integrating the quadratic form over the unit sphere and using

$$
\mathbb E_v(v^{\mathsf T}Tv)^2
=\frac{(\operatorname{Tr}T)^2+2\operatorname{Tr}(T^2)}{N(N+2)}
$$

proves

$$
\boxed{
\mathbb E\operatorname{Tr}(T^2)
=\frac{16}{N}+\frac{4(N-2)}M.
}
\tag{7}
$$

For example $\mathbb E\operatorname{Tr}(NS-12I)^2=36N^2(N-2)/M=O(N^{-1})$, consistent with (5) after averaging its $N$ eigenvalues.

## Exact size of the degree-four block

Let $X_a=id_a$, which is Hermitian. The retained Hessian anticommutator identity is equivalent to

$$
Q_{ab}=\frac12\{X_a,X_b\}-T_{ab}I.
\tag{8}
$$

Thus $Q_{ab}=Q_{ba}$ is Hermitian, $\tau Q_{ab}=0$, and $\operatorname{Tr}_{\rm aux}Q^2=\sum_{a,b}Q_{ab}^2$ is a positive physical operator. Define the intersection probabilities of two independent uniform quartets by

$$
p_r=\frac{\binom4r\binom{N-4}{4-r}}{M},\qquad 0\le r\le4.
$$

A direct Wick calculation gives

$$
\mathbb E\sum_{a,b}\tau\left(\frac12\{X_a,X_b\}\right)^2
=10p_1+14p_2+4p_3+12p_4.
\tag{9}
$$

Here is the complete contraction count. Write $X_a=M^{-1/2}\sum_Ig_I A_{aI}$, with $A_{aI}=i\gamma_a\Gamma_I$ when $a\in I$ and zero otherwise. For a fixed pair of quartets with intersection size $r$, the two noncrossing Wick pairings in $\sum_{a,b}\tau(X_aX_bX_aX_b)$ each contribute $2r-r^2$. The crossing pairing contributes

$$
(-1)^{r+1}(16-18r+4r^2).
$$

To see the latter coefficient, sum over $a\in I,b\in J$. Their cubic supports have intersection size $r-\mathbf1_{a\in J}-\mathbf1_{b\in I}+\mathbf1_{a=b}$. The four cases, neither removed label shared, exactly one shared, two distinct shared, and the same shared label, give the displayed polynomial with the cubic commutation sign.

The resulting coefficients of $p_r$ for this alternating product are $(-16,4,4,-8,-24)$. The other trace in the anticommutator square is

$$
\mathbb E\tau\left(\sum_aX_a^2\right)^2
=16+8p_2+32p_4,
$$

because $\sum_aX_a^2=4qI+2R$ with $q=\tau G^2$, $R=\mathsf P_4(G^2)$, $\mathbb E q^2=1+2/M$, and $\mathbb E\tau R^2=2p_2$. Half the sum of these two traces is (9).

Subtracting (7), as required by (8), gives

$$
\begin{aligned}
\mathbb E\operatorname{Tr}_{\rm aux}\tau(Q^2)
&=9p_1+12p_2+p_3+(16-4N)p_4\\
&=\boxed{\frac{144(N-4)(N-5)}{(N-1)(N-2)(N-3)}}\\
&=\frac{144}{N}+O(N^{-2}).
\end{aligned}
\tag{10}
$$

For the simplification, use $\sum_r r p_r=16/N$. The last two terms then cancel in the binomial numerator, leaving $[36\binom{N-4}{3}+72\binom{N-4}{2}]/M$.

For the task's $N\ge10$, spin invariance makes the expectation of the positive physical operator $\operatorname{Tr}_{\rm aux}Q^2$ scalar. Its Clifford degree is at most eight, so no parity term can occur. Thus (10) is also the coefficient of the identity in that operator expectation, not only its normalized trace.

## Current Gram consequence and remaining part

For the physical current $D_a=\sqrt N\,d_a$ and its real state Gram, the exact block identity gives

$$
M_\psi=N\left[\frac13S+\langle Q\rangle_\psi\right].
$$

Equation (5) therefore isolates the remaining term as

$$
\boxed{
M_\psi=4I_N+N\langle Q\rangle_\psi+O(N^{-1})
}
\tag{11}
$$

uniformly over all states, where only the scalar error is asserted uniformly. The scalar contraction Gram no longer contributes an order-one uncertainty.

The nonzero size in (10) does not prove that $N\langle Q\rangle_\psi$ stays large for exact eigenstates. Conversely, normalized trace control of $Q$ cannot be promoted to a vanishing adaptive eigenstate block. An exact stationarity cancellation, a compressed positive-square estimate, or additional control of that degree-four state expectation remains necessary for fixed-direction isotropy or a stronger near-zero breaking exclusion.
