# Central current Gram moment and improved breaking escape

Status: complete proposed iid central all-eigenstate result, awaiting independent review. The current Gram has normalized first moment $4+o(1)$ and second moment at most $64+o(1)$ uniformly over exact bounded-energy eigenstates. A sharp two-moment sphere bound then proves one-Majorana breaking strength at least $1/10$ for every central exact eigenstate, with probability tending to one, simultaneously for all coordinate probes. This replaces the preceding extremely small guaranteed threshold by a definite numerical one. The near-zero cutoff $|V|<1$ and Gram isotropy remain unresolved.

The [entry](../ENTRY.md) was read in full. The new input beyond the preceding sphere/frame estimates is the positive compression of the already proved fourth transfer current. The accompanying [scalar Hessian calculation](scalar-hessian-gram.md) isolates the remaining degree-four block. No previous diagnostic is rerun.

## The remaining Hessian block

Write $G=H_N$ in variance-one normalization, $K=\sqrt N G$, and

$$
d_a=\tfrac12[\gamma_a,G],\qquad
\mathsf H_{ab}=\partial_b d_a,\qquad
x_a=[G,d_a],\qquad J=\sum_a x_a^2.
$$

The Hessian is self-adjoint as an auxiliary operator matrix; its individual entries are anti-Hermitian quadratics and are antisymmetric in $a,b$. For a normalized state define the real current Gram by

$$
(M_\psi)_{ab}
=-\frac N2\langle\psi,\{d_a,d_b\}\psi\rangle.
$$

The retained exact identity is

$$
\{d_a,d_b\}_{a,b}
=-\tfrac23\mathsf P_0(\mathsf H^2)-2\mathsf P_4(\mathsf H^2).
$$

The new scalar calculation proves, with exponentially small failure,

$$
\|N\mathsf P_0(\mathsf H^2)-12I_N\|\le C/N.
$$

Consequently, uniformly over every state,

$$
\boxed{
M_\psi=4I_N+N\langle\mathsf P_4(\mathsf H^2)\rangle_\psi+O(N^{-1}).
}
\tag{1}
$$

The scalar part is therefore not an unresolved source of anisotropy.

The most immediate stationary derivative identity does not remove the quartic part. Exterior differentiation gives

$$
\partial_b[G,d_a]=\{d_a,d_b\}+[G,\mathsf H_{ab}].
\tag{2}
$$

In an exact eigenstate the last commutator has zero expectation. More strongly, it is antisymmetric in the auxiliary indices, so for every real $v$

$$
\sum_{a,b}v_av_b[G,\mathsf H_{ab}]=0
$$

already as an operator. The desired real current Gram is symmetric. Thus replacing it using (2), then invoking stationarity, does not cancel any part of the one-direction quadratic form.

The scalar note also proves

$$
\mathbb E\operatorname{Tr}_{\rm aux}\tau
\bigl[\mathsf P_4(\mathsf H^2)^2\bigr]
=\frac{144(N-4)(N-5)}{(N-1)(N-2)(N-3)}.
\tag{3}
$$

This nonzero natural uncompressed scale does not decide the exact-eigenstate expectation in (1). In particular it is not a lower bound on the anisotropy of any realized eigenstate Gram.

## Positive real compression supplies a second moment

Fix an exact eigenstate $G\psi=E\psi$, and set $e=\sqrt N E$. View the complex Hilbert space as a real Hilbert space with inner product $\operatorname{Re}\langle\cdot,\cdot\rangle$. The map

$$
U_\psi:\mathbb R^N\longrightarrow\mathcal H_{\mathbb R},
\qquad U_\psi v=\gamma(v)\psi
$$

is an isometry: the real part of the Majorana Gram is exactly $I_N$. Put $L_e=(K-e)^2/4$. The exact eigenvalue equation gives

$$
\boxed{M_\psi=U_\psi^*L_eU_\psi.}
\tag{4}
$$

For a real isometry and a positive operator,

$$
(U^*LU)^2\preceq U^*L^2U,
$$

because their difference is $U^*L(I-UU^*)LU\succeq0$. Taking the finite auxiliary trace in (4) yields

$$
\begin{aligned}
\operatorname{Tr}M_\psi^2
&\le\frac1{16}\sum_a\|(K-e)^2\gamma_a\psi\|^2\\
&=\frac{N^2}{4}\langle\psi,J\psi\rangle.
\end{aligned}
\tag{5}
$$

The last equality uses $(G-E)^2\gamma_a\psi=\operatorname{ad}_G^2(\gamma_a)\psi=-2x_a\psi$. No independent direction or eigenvector assumption enters this compression.

The [fourth-current theorem](fourth-chaos-operator.md) and its [exact Wick decomposition](channel-fourth-algebra.md) imply, for every fixed $R<\infty$ and $P_R=\mathbf1_{[-R,R]}(G)$,

$$
\mathbb E\|P_R(NJ-256I)P_R\|^2\le C_R/N.
\tag{6}
$$

To retain the rate explicitly: the fourth chaos contributes $O(N^{-1/2})$ in operator $L^2$ after multiplication by $N$; the degree-four second-chaos term is a bounded coefficient times $\mathsf P_4(G^2)=O_{L^2}(N^{-1/2})$; the degree-eight term has coefficient $O(N^{-1})$ after central compression; and the scalar terms are smaller. This is the retained decomposition, not an assumed scalar replacement of the current.

Together with $\operatorname{Tr}M_\psi=N(4q_N+2\langle\mathsf P_4(G^2)\rangle_\psi)$, equations (5)–(6) prove

$$
\boxed{
\sup_{|E|\le R}\left|\frac{\operatorname{Tr}M_\psi}{N}-4\right|=o_{\Pr}(1),
\qquad
\sup_{|E|\le R}\frac{\operatorname{Tr}M_\psi^2}{N}\le64+o_{\Pr}(1).
}
\tag{7}
$$

Both suprema include every normalized vector in every corresponding exact eigenspace. For any fixed tolerance $\varepsilon>0$, their common exceptional probability is at most $C_{R,\varepsilon}/N+Ce^{-cN}$. Exact sector simplicity will only be used when counting eigenstate rays below.

## A sharp determinant bound from two moments

Let $M\succeq0$ be a real $N\times N$ matrix. For $c>0$, put $f(x)=\log(1+cx)$. For any $b>0$, the quadratic polynomial

$$
q_b(x)=A_bx-B_bx^2,
\quad
A_b=\frac{2f(b)}b-f'(b)>0,
\quad
B_b=\frac{f(b)-bf'(b)}{b^2}>0
$$

interpolates $f$ at zero and matches its value and derivative at $b$. Since $f'''(x)>0$ for $x\ge0$, the Hermite interpolation remainder has the sign of $x(x-b)^2$, and therefore

$$
\log(1+cx)\ge A_bx-B_bx^2\qquad(x\ge0).
\tag{8}
$$

If $\mu=\operatorname{Tr}M/N$ and $\nu=\operatorname{Tr}M^2/N$, taking $b=\nu/\mu$ gives

$$
\boxed{
\frac1N\log\det(I+cM)
\ge\frac{\mu^2}{\nu}\log\left(1+c\frac\nu\mu\right).
}
\tag{9}
$$

The zero matrix is treated separately. Equality occurs when the eigenvalues take only the values $0$ and $\nu/\mu$. This is the sharp moment-only determinant bound; it does not assume that an actual current Gram has that spectrum.

For uniform $v$ on $S^{N-1}$, write $v=g/\|g\|$. For $0<t<\mu$ and $0<s<(2t)^{-1}$,

$$
\Pr_v[v^{\mathsf T}Mv\le t]
\le\det(I+2s(M-tI))^{-1/2}.
\tag{10}
$$

Insert (9) with $c=2s/(1-2st)$ and optimize in $s$. With

$$
\rho=\mu^2/\nu,\qquad b=\nu/\mu,
$$

the result is

$$
\boxed{
\Pr_v[v^{\mathsf T}Mv\le t]
\le\exp\left[-\frac N2\mathsf D\left(\rho\middle\Vert t/b\right)\right],
}
\tag{11}
$$

where $\mathsf D(p\Vert x)=p\log(p/x)+(1-p)\log((1-p)/(1-x))$. If $\rho=1$, the Gram is scalar and the event is empty for $t<\mu$.

For (7) it is enough to use (8) at the fixed interpolation point $b=16$. For each fixed $t\in(0,4)$ choose the limiting Chernoff parameter $s=(4-t)/(2t(16-t))$. Since $A_{16}>0$ and $B_{16}>0$, the bounds $\mu\ge4-\varepsilon$, $\nu\le64+\varepsilon$ give

$$
\Pr_v[v^{\mathsf T}M_\psi v\le t]
\le\exp\left[-N\left\{\frac12\mathsf D\left(\frac14\middle\Vert\frac{t}{16}\right)-O_t(\varepsilon)\right\}\right]
\tag{12}
$$

uniformly over all central exact states on the common moment event. No operator upper bound on $M_\psi$ is needed in this improved tail.

## A numerical-strength lower bound without a numerical fit

Let $t_c\in(0,4)$ be the unique solution of

$$
\mathsf D\left(\frac14\middle\Vert\frac{t_c}{16}\right)=\log2,
\qquad\text{equivalently}\qquad
t_c(16-t_c)^3=432.
\tag{13}
$$

For every fixed $0<t<t_c$, choose a sufficiently small fixed tolerance in (7). The rate in (12) then exceeds the eigenstate entropy $(\log2)/2$. A union over at most $D_N=2^{N/2-1}$ exact eigenstates, followed by the same iid spin-rotation transfer used in the earlier current theorem, proves

$$
\boxed{
\Pr\left[
\inf_{\substack{G\psi=E\psi, |E|\le R\\P_N\psi=\psi,\ \|\psi\|=1}}
\|V(v_0)\psi\|^2\ge t
\right]
\ge1-\frac{C_{R,t}}N-C_te^{-c_tN}
}
\tag{14}
$$

for every prescribed real unit direction $v_0$, with the auxiliary empty infimum equal to $+\infty$. The original problem's empty-band failure convention is unchanged. The shared moment event is spin invariant and is not union-bounded over states or probes. A further union over the directional sphere error makes (14) simultaneous for all coordinate Majoranas, or any prescribed $\exp(o(N))$ family of directions. Directions optimized after observing the disorder are not covered.

The explicit value $t=1/10$ is admissible, with an exact arithmetic certificate:

$$
\mathsf D\left(\frac14\middle\Vert\frac1{160}\right)-\log2
=\frac14\log\frac{20^4}{53^3}>0,
\qquad20^4=160000>148877=53^3.
\tag{15}
$$

Thus no numerical root calculation or asymptotic fit is needed to obtain the advertised lower bound $1/10$. The probability is $1-O_R(N^{-1})$, rather than the exponential probability of the earlier much smaller threshold, because (6) is currently an operator $L^2$ estimate.

## Consequence for a prescribed near-zero projection

Retain the common Jacobian bound $\|V(v)\|\le B$ from [uniform-breaking-strength.md](uniform-breaking-strength.md). For every fixed $\delta<\sqrt{t_c}$ choose $t$ with $\delta^2<t<t_c$. Equation (14) then gives, uniformly over central exact eigenstates,

$$
\boxed{
\left\langle\psi,\mathbf1_{\{|V(v_0)|<\delta\}}\psi\right\rangle
\le1-\frac{t-\delta^2}{B^2}
}
\tag{16}
$$

with the same asymptotic probability. For example, $t=1/10$ and $\delta=1/4$ give an outside mass of at least $3/(80B^2)$ for every central exact eigenstate and every coordinate probe.

This is a fixed-direction improvement in the actual iid model, rather than a frame-average result. It still gives a nonzero ceiling on near-zero mass, not convergence of that mass to zero.

## What remains for cutoff one

The two-moment bound is sharp for its input. An abstract positive label matrix with one quarter of its eigenvalues equal to $16$ and the remainder zero has mean $4$ and second moment $64$. Its sphere lower-tail exponent at $t=1$ is only $\tfrac12\mathsf D(1/4\Vert1/16)<(\log2)/2$, so those moments alone do not absorb the full eigenstate count at strength one. This is a limitation of the supplied spectral information, not a claim about the realized current-Gram spectrum.

A stronger one-direction theorem must therefore improve the current Gram beyond (7), control its small eigenvalues directly, or exploit the correlated exact-state family more effectively than the full eigenstate union. Equation (1) identifies the remaining operator, while (2) explains why the first stationary Hessian derivative does not remove it. Neither scalar Hessian concentration nor the uncompressed size (3) resolves that exact-eigenstate compression.

The positive-polynomial [full transfer-matrix criterion](transfer-christoffel-criterion.md) describes a different sufficient moment input: all fixed even probe-matrix limits to the actual atom-free Dyson laws would imply local ETH. The trace-of-Gram bound used here is weaker than that matrix hypothesis and is not promoted to it.

The subsequent [current-dilation theorem](current-dilation-defect.md) improves the uniform norm cap to $25+o(1)$ and uses the sixth lower moment together with the proved eighth upper bound to lower the central second-moment ceiling from $64$ to $12544/205$. It also makes the cutoff-$1/4$ outside mass at least $3/2080$. Individual cutoff-one exclusion and vanishing anisotropy remain unproved.
