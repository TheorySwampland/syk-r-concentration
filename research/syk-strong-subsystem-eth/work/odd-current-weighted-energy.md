# Correlated energy weight of the odd-current square

Status: Gaussian integration by parts with the realized spectral weight retained identifies the leading central energy profile of the odd-current square. For each fixed smooth compactly supported test function, its disorder-averaged weighted trace is the exact scalar covariance times the averaged spectral weight, with error $O(L^{-5/2})$. The proof uses the exact mixed Gaussian frame and a centered Hilbert–Schmidt estimate for the derivative frame. This is an averaged result, not a bound on any selected eigenstate or on the largest central column. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Keep the variance-one quartic Hamiltonian $G$, the Hermitian pure-third-chaos current $V=V_8$, and the full normalized spin trace $\tau$. Write

$$
B_I=\partial_{g_I}G=\Gamma_I/\sqrt M,
\qquad A_I=\partial_{g_I}V,
\qquad \mathcal D=\sum_I A_I^2,
\qquad \mathcal C=\sum_I B_IA_I,
\qquad M=\binom L4.
$$

The [exact covariance](odd-current-trace.md) is

$$
\mathbb EV^2=t_LI,
\qquad
t_L=\frac{(L)_8(L^2-5L+30)}{9\binom L4^3}
=\frac{1536}{L^2}+O(L^{-3}).
\tag{1}
$$

## Weighted theorem

For every fixed real $f\in C_c^\infty(\mathbb R)$,

$$
\boxed{
\mathbb E\tau\bigl[f(G)V^2\bigr]
=t_L\,\mathbb E\tau f(G)+O_f(L^{-5/2}).
}
\tag{2}
$$

The test function acts on the same realized Hamiltonian as the current. In particular, (2) does not condition on $G$ and then average $V$ independently.

Here is a quantitative version that records the resolution cost. Use the Fourier convention $f(x)=(2\pi)^{-1}\int\widehat f(t)e^{itx}\,dt$ and put

$$
F_2(f)=\frac1{2\pi}\int_{\mathbb R}|t|^2|\widehat f(t)|\,dt.
$$

Whenever the displayed norms and Fourier integral are finite, the proof gives

$$
\begin{aligned}
\left|\mathbb E\tau[f(G)V^2]-t_L\mathbb E\tau f(G)\right|
\le C\bigg[{}
&L^{-3}\left(\|f\|_\infty+\|(1+x^2)f'(x)\|_\infty\right)\\
&+L^{-5/2}\left(\|f'\|_\infty+F_2(f)\right)
\bigg].
\end{aligned}
\tag{3}
$$

All constants here are independent of the location or width of the test function; those enter through its displayed norms. The result is stated for the full normalized trace. The proof also applies to a normalized parity trace: the trace inequalities hold there, and a positive normalized parity trace is at most twice the full normalized trace.

## Input retaining the Gaussian correlation

The [mixed-frame identity](odd-current-mixed-frame.md) proves exactly

$$
\mathcal C=\mathcal C^\dagger
=\alpha_L(G^2-qI)+(\beta_L-\alpha_L)R_4,
\qquad q=\tau G^2,
\tag{4}
$$

where $R_4=\mathsf P_4G^2$, $\alpha_L=O(L^{-2})$, $\beta_L=O(L^{-1})$, and $\|R_4\|_{L^p(\mathrm{op})}=O_p(L^{-1/2})$ for fixed $p$. It also gives the exact inserted-frame decomposition

$$
\mathcal S_u:=\sum_I B_Ie^{iuG}A_I
=e^{iuG}\mathcal C+\mathcal R_u,
\qquad
\|\mathcal R_u\|
\le |u|\,\|\mathcal J\|^{1/2}\|\mathcal D\|^{1/2},
\tag{5}
$$

with

$$
\mathcal J=\sum_I[G,B_I]^\dagger[G,B_I],
\qquad
\|\mathcal J\|_{L^p(\mathrm{op})}=O_p(L^{-1}),
\qquad
\|\mathcal D\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
\tag{6}
$$

These estimates are full operator statements and hold before taking a trace. In particular the unitary in (5) is the correlated $e^{iuG}$, not an independent copy or an external deterministic matrix.

The centered derivative-frame estimate in [odd-current-frame-hilbert-schmidt.md](odd-current-frame-hilbert-schmidt.md) supplies

$$
\boxed{
\left(\mathbb E\tau\left|\mathcal D-3t_LI\right|^2\right)^{1/2}
=O(L^{-3}).
}
\tag{7}
$$

This is a Hilbert–Schmidt bound on every nonconstant component of the frame, not merely concentration of its scalar trace. Its mean is $3t_LI$ because $V$ has pure third Gaussian chaos. The estimate is used only inside a normalized trace below.

## Weighted integration by parts

The Gaussian number operator $\mathcal N_g=-\Delta_g+g\cdot\nabla_g$ satisfies $\mathcal N_gV=3V$. Pairing it with $Vf(G)$ and retaining the product order gives

$$
\boxed{
3\mathbb E\tau[f(G)V^2]
=\mathbb E\tau[f(G)\mathcal D]+\mathcal T_f,
\qquad
\mathcal T_f=\mathbb E\sum_I\tau\left[A_IV\,\partial_{g_I}f(G)\right].
}
\tag{8}
$$

All derivatives in this identity are Gaussian-coordinate derivatives. For a smooth compactly supported $f$, the bounded Fréchet derivatives and Gaussian polynomial moments justify integration by parts directly; no eigenprojection derivative or inverse spectral gap is introduced.

Duhamel differentiation gives

$$
\partial_{g_I}e^{itG}
=i\int_0^t e^{isG}B_Ie^{i(t-s)G}\,ds,
\tag{9}
$$

with the oriented integral for negative $t$. Cyclicity of the trace, followed by the actual sum over the shared Gaussian index, transforms the mixed term into

$$
\mathcal T_f
=\frac i{2\pi}\int\widehat f(t)\int_0^t
\mathbb E\tau\left[V e^{isG}\mathcal S_{t-s}\right]ds\,dt.
\tag{10}
$$

Inserting (5), the principal term is exactly $\mathbb E\tau[Vf'(G)\mathcal C]$. To bound the remainder, normalized Hilbert–Schmidt Cauchy–Schwarz and disorder Hölder give, for every real $s,u$,

$$
\begin{aligned}
\left|\mathbb E\tau\left[V e^{isG}\mathcal R_u\right]\right|
&\le |u|\,(\mathbb E\tau V^2)^{1/2}
\|\mathcal J\|_{L^2(\mathrm{op})}^{1/2}
\|\mathcal D\|_{L^2(\mathrm{op})}^{1/2}\\
&\le C|u|L^{-5/2}.
\end{aligned}
\tag{11}
$$

The trace factor contributes $L^{-1}$ by (1); the two positive frames contribute $L^{-1/2}$ and $L^{-1}$. Since $\int_0^{|t|}(|t|-s)\,ds=t^2/2$, this proves

$$
\mathcal T_f
=\mathbb E\tau[Vf'(G)\mathcal C]
+O\bigl(L^{-5/2}F_2(f)\bigr).
\tag{12}
$$

Taking real parts is harmless: the left side of (8) and its first right-hand term are real, while (12) is obtained as an identity of complex traces with an absolute error bound.

The explicit mixed frame (4) now gains a central-energy factor. Its first term obeys

$$
\left|\alpha_L\mathbb E\tau\left[Vf'(G)(G^2-qI)\right]\right|
\le CL^{-3}\|(1+x^2)f'(x)\|_\infty,
\tag{13}
$$

using $\mathbb E\tau V^2=O(L^{-2})$ and the bounded moments of $q$. Its second term obeys

$$
\left|(\beta_L-\alpha_L)\mathbb E\tau[Vf'(G)R_4]\right|
\le CL^{-5/2}\|f'\|_\infty.
\tag{14}
$$

Here the normalized Hilbert–Schmidt norm of $V$ and the operator norm of $R_4$ are paired by disorder Cauchy–Schwarz. The factor $G^2$ in (13) is controlled by the deterministic function $x^2f'(x)$; it has not been replaced by a scalar energy inside a Clifford projection.

Finally (7) implies

$$
\left|\mathbb E\tau\left[f(G)(\mathcal D-3t_LI)\right]\right|
\le CL^{-3}\|f\|_\infty.
\tag{15}
$$

Combining (8) and (12)–(15) proves (3), hence (2).

## Resolution and remaining column problem

For a fixed compactly supported smooth profile $f$, let $f_{a,\eta}(x)=f((x-a)/\eta)$ with $|a|\le R$ and $0<\eta\le1$. Fourier scaling and (3) give the uniform absolute estimate

$$
\boxed{
\left|\mathbb E\tau[f_{a,\eta}(G)V^2]
-t_L\mathbb E\tau f_{a,\eta}(G)\right|
\le C_{f,R}L^{-5/2}\eta^{-2}.
}
\tag{16}
$$

The error is $o(L^{-2})$ if $\eta L^{1/4}\to\infty$. A relative statement for shrinking windows additionally needs their spectral mass: if $\mathbb E\tau f_{a,\eta}(G)\ge c\eta$, the relative error in (16), compared with its main term, is at most $C L^{-1/2}\eta^{-3}$. No such local lower bound is assumed in (16).

For a fixed nonnegative central test with positive limiting spectral mass, the supplied macroscopic spectral law makes the denominator nonzero asymptotically. Equation (2) then gives the disorder-averaged, energy-weighted mean square $t_L+O_f(L^{-5/2})$. Thus bounded-energy selection preserves the leading trace scale $1536/L^2$. It does not provide an extra little-o factor for the largest source column.

The exact target remains $\sup_{|E|\le R}L\|V P_E\|^2\to0$, or the equivalent central $\mathcal T_{16}$ compression. Neither (2) nor (16) bounds that maximum. Exact spectral selectors lie outside the controlled Fourier resolution, and a normalized trace still leaves the exponential count of possible exceptional states. The useful new information is the explicit correlated mixed-frame cancellation in (12)–(14), with its resolution cost retained.

The complementary [joint trace law](odd-current-joint-trace-law.md) treats every fixed mixed word of $(G,LV_8)$ and proves quenched convergence to independent Gaussian trace variables. It identifies the same central average on fixed source intervals, while (3)–(16) retain the explicit smooth-filter resolution rate. Neither result permits conditioning on a disorder-selected eigenvector as if the two operators were independent.
