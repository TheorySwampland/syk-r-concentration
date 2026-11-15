# Mixed Gaussian frame of the odd current

Status: the mixed Gaussian derivative frame of $G$ and $V_8$ is identified exactly. Its full column on a fixed central source band is $O(L^{-3/2})$, gaining a factor $L^{-1/2}$ over the direct frame bound. The gain persists after insertion of the correlated unitary $e^{itG}$, at cost $1+|t|$. These are actual iid operator estimates; they do not assume that a spectral filter is independent of the current. They are inputs to weighted Gaussian integration by parts, not a proof that the positive odd-current anomaly vanishes. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom L4,
\qquad R_4=\mathsf P_4G^2,
\qquad q=\tau G^2.
$$

The Hermitian current $V=V_8$ is pure third Gaussian chaos and has Clifford degree eight. Its exact polynomial identity is

$$
V=6\mathsf P_8(R_4G)-2\mathsf P_8G^3.
\tag{1}
$$

Put $B_I=\partial_{g_I}G=\Gamma_I/\sqrt M$ and $A_I=\partial_{g_I}V$. Both coefficient matrices are Hermitian. Write

$$
\mathcal C=\sum_I B_IA_I,
\qquad
\mathcal D=\sum_I A_I^2,
\qquad P_R=\mathbf1_{[-R,R]}(G).
$$

## Exact coefficient

For every even $L\ge10$,

$$
\boxed{
\mathcal C=\Pi_2(GV)
=\alpha_L\mathsf P_8(G^2)+\beta_LR_4,
}
\tag{2}
$$

where

$$
\boxed{
\alpha_L=-\frac{32\binom{L-8}{2}}M,
\qquad
\beta_L=\frac{8\binom{L-6}{3}+12\binom{L-6}{2}}M
=\frac{2(L-6)(L-7)(2L-7)}{3M}.
}
\tag{3}
$$

In particular

$$
\alpha_L=-384L^{-2}+O(L^{-3}),
\qquad \beta_L=32L^{-1}+O(L^{-2}),
$$

and the frame is exactly Hermitian:

$$
\mathcal C=\mathcal C^\dagger=\sum_I A_IB_I,
\qquad \sum_I[B_I,A_I]=0.
\tag{4}
$$

The equality with $\Pi_2(GV)$ follows directly from the Gaussian product formula: multiplication of a pure third chaos by $g_I$ has a fourth-chaos creation term and the contraction $\partial_{g_I}V$. No projector depending on $G$ occurs in that formula.

### Pair-support calculation

Fix two distinct residual quartet supports $A,B$, with $r=|A\cap B|$. After the single Gaussian contraction, the coefficient of $g_Ag_B$ in $\mathcal C$ is $M^{-2}$ times the sum over the contracted quartet $I$ of the coefficient of $g_Ig_Ag_B$ in the unnormalized cubic expression (1), multiplied on the left by $\Gamma_I$.

For any three distinct quartets, its coefficient vanishes unless $|I\triangle A\triangle B|=8$. With $s(X,Y)\in\{\pm1\}$ defined by $\gamma_X\gamma_Y=s(X,Y)\gamma_{X\triangle Y}$, its coefficient relative to the ordered output monomial is

$$
c(I,A,B)=\sum_{(X,Y,Z)\in\operatorname{Perm}(I,A,B)}
s(X,Y)s(X\triangle Y,Z)
\left(6\mathbf1_{\{|X\triangle Y|=4\}}-2\right).
\tag{5}
$$

This is (1) expanded in its actual Clifford order. A repeated quartet cannot contribute to degree eight. The needed sign counts are as follows; coefficients in the third column are measured after the left multiplication by $\Gamma_I$, relative to $\Gamma_A\Gamma_B$.

| Residual overlap $r$ | Nonzero contracted-quartet pattern | Relative coefficient | Number of assignments |
| --- | --- | ---: | ---: |
| $0$ | One label from each of $A,B$, two fresh labels | $-4$ | $16\binom{L-8}{2}$ |
| $1$ | One label from $A\setminus B$, three fresh labels | $4$ | $3\binom{L-7}{3}$ |
| $1$ | One label from $B\setminus A$, three fresh labels | $-4$ | $3\binom{L-7}{3}$ |
| $1$ | One label from $A\setminus B$, the common label, two fresh labels | $8$ | $3\binom{L-7}{2}$ |
| $1$ | One label from $B\setminus A$, the common label, two fresh labels | $-8$ | $3\binom{L-7}{2}$ |
| $2$ | One of the two common labels, three fresh labels | $8$ | $2\binom{L-6}{3}$ |
| $2$ | Both common labels, two fresh labels | $24$ | $\binom{L-6}{2}$ |

For $r=0$, choosing two labels from just one residual quartet produces the disconnected double-overlap class, whose coefficient in $V$ is zero. For $r=2$, choosing no common label produces that same zero class. The condition $|I\triangle A\triangle B|=8$ leaves no other patterns in these cases. The four $r=1$ terms cancel in pairs. For $r=3$ or $r=4$, that output degree is impossible.

Thus the total coefficient sums are

$$
-64\binom{L-8}{2}\quad(r=0),
\qquad
16\binom{L-6}{3}+24\binom{L-6}{2}\quad(r=2),
\tag{6}
$$

and zero otherwise. The coefficient of $g_Ag_B$ in $\mathsf P_8(G^2)$ for $r=0$, or in $R_4$ for $r=2$, is $2M^{-1}\Gamma_A\Gamma_B$. Dividing (6) by that coefficient proves (2)–(3). There is no diagonal $g_A^2$ contribution and hence no scalar or constant term.

The new finite [sign calculation](odd_current_mixed_frame.py) retains all support patterns and produces the [exact certificate](odd-current-mixed-frame.json). It also records the coefficient sums at $L=10,12,16$. This is a coefficient calculation, not a repeat of the previous trace or exact-state diagnostics. Reproduce it with

```sh
uv run --no-project python research/syk-strong-subsystem-eth/work/odd_current_mixed_frame.py
```

## Central column and commutator

Since $G^2=qI+R_4+\mathsf P_8(G^2)$, the exact frame can be written without an internal Clifford projection:

$$
\boxed{
\mathcal C=\alpha_L(G^2-qI)+(\beta_L-\alpha_L)R_4.
}
\tag{7}
$$

The established bounds are $\|R_4\|_{L^p(\mathrm{op})}=O_p(L^{-1/2})$, $\|[G,R_4]\|_{L^p(\mathrm{op})}=O_p(L^{-1})$, $\|G\|_{L^p(\mathrm{op})}=O_p(\sqrt L)$, and $\|q\|_{L^p}=O_p(1)$ for each fixed finite $p$. The first and the commutator estimate are used in [sixth-second-degree-remainder.md](sixth-second-degree-remainder.md). Therefore, for every fixed $R,p<\infty$,

$$
\boxed{
\|\mathcal C\|_{L^p(\mathrm{op})}=O_p(L^{-1}),
\qquad
\|\mathcal C P_R\|_{L^p(\mathrm{op})}=O_{p,R}(L^{-3/2}).
}
\tag{8}
$$

The second estimate is a full column bound. Indeed $\|(G^2-qI)P_R\|\le R^2+|q|$ in (7), while the term containing $R_4P_R$ is bounded globally. No substitution $G=E$ is made inside a Clifford projection. Hermiticity also gives the same row estimate.

Moreover,

$$
\boxed{
[G,\mathcal C]=(\beta_L-\alpha_L)[G,R_4],
\qquad
\|[G,\mathcal C]\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
}
\tag{9}
$$

## Correlated unitary insertion

Define the two inserted frames, for real deterministic $t$,

$$
\mathcal S_t=\sum_I B_Ie^{itG}A_I,
\qquad
\widetilde{\mathcal S}_t=\sum_I A_Ie^{itG}B_I.
$$

For every fixed $R,p<\infty$,

$$
\boxed{
\|\mathcal S_tP_R\|_{L^p(\mathrm{op})}
+\|\widetilde{\mathcal S}_tP_R\|_{L^p(\mathrm{op})}
\le C_{p,R}(1+|t|)L^{-3/2}.
}
\tag{10}
$$

The same scalar random bounds below work for all real $t$ at once. In particular (10) can be integrated against a deterministic Fourier kernel without a time net or a union bound.

To prove it, put

$$
\mathcal J=\sum_I[G,B_I]^\dagger[G,B_I]\ge0.
$$

For the quartic conjugation channel $\Sigma_4(X)=M^{-1}\sum_I\Gamma_IX\Gamma_I$, let $\lambda_s$ be its multiplier on Clifford degree $s$:

$$
\lambda_s=M^{-1}\sum_{r=0}^4(-1)^r\binom sr\binom{L-s}{4-r}.
$$

Expanding the positive frame in its written order gives the exact identity

$$
\begin{aligned}
\mathcal J
&=\Sigma_4(G^2)-2\lambda_4G^2+G^2\\
&=(1-2\lambda_4+\lambda_8)G^2
+(\lambda_4-\lambda_8)R_4
+(1-\lambda_8)qI.
\end{aligned}
\tag{11}
$$

Here $1-2\lambda_4+\lambda_8=O(L^{-2})$, $\lambda_4-\lambda_8=O(L^{-1})$, and $1-\lambda_8=O(L^{-1})$. Retaining the full $G^2$ term and using $\|G\|_{L^{2p}}^2=O_p(L)$ proves

$$
\|\mathcal J\|_{L^p(\mathrm{op})}=O_p(L^{-1}).
\tag{12}
$$

Every $[G,B_I]$ is anti-Hermitian, so its coefficient row and column have the same norm $\|\mathcal J\|^{1/2}$. Write $U_t=e^{itG}$. Duhamel's identity, with unitary factors common to all coefficients at each integration time, implies

$$
\|([B_I,U_t])_I\|_{\rm row},\quad
\|([B_I,U_t])_I\|_{\rm col}
\le |t|\,\|\mathcal J\|^{1/2}.
\tag{13}
$$

The [Gaussian derivative frame](odd-current-lower-chaos-square.md) gives $\|\mathcal D\|_{L^p(\mathrm{op})}=O_p(L^{-2})$. Hermiticity of $A_I$ makes its row and column norms both $\|\mathcal D\|^{1/2}$. Therefore the exact decompositions

$$
\mathcal S_t=U_t\mathcal C+\sum_I[B_I,U_t]A_I,
\qquad
\widetilde{\mathcal S}_t=\mathcal C U_t+\sum_I A_I[U_t,B_I]
$$

give the two global insertion errors

$$
\boxed{
\|\mathcal S_t-U_t\mathcal C\|,
\quad \|\widetilde{\mathcal S}_t-\mathcal C U_t\|
\le |t|\,\|\mathcal J\|^{1/2}\|\mathcal D\|^{1/2}.
}
\tag{14}
$$

This is multiplication of actual coefficient rows and columns. It does not interchange a row with an uncontrolled transpose. Hölder's inequality and (12) bound the right side in $L^p$ by $C_p|t|L^{-3/2}$. Finally $U_t$ commutes with $P_R$, so (8) and (14) prove (10). Adjointing the two orientations also proves the corresponding central row bounds.

## Spectral-filter scale

For a deterministic function with Fourier representation

$$
f(x)=\frac1{2\pi}\int_{\mathbb R}\widehat f(t)e^{itx}\,dt,
\qquad
\int_{\mathbb R}(1+|t|)|\widehat f(t)|\,dt<\infty,
$$

Bochner integration of (10) gives

$$
\left\|\left(\sum_I B_If(G)A_I\right)P_R\right\|_{L^p(\mathrm{op})}
\le\frac{C_{p,R}}{L^{3/2}}
\frac1{2\pi}\int(1+|t|)|\widehat f(t)|\,dt,
\tag{15}
$$

and the same bound holds with $A_I,B_I$ exchanged. The insertion is the realized $f(G)$ and remains correlated with both frames.

For a fixed test function $f$ and $f_{a,\eta}(x)=f((x-a)/\eta)$, the Fourier norm in (15) is bounded by $C_f(1+\eta^{-1})$, uniformly in the center $a$. Hence the inserted central frame is $o(L^{-1})$ whenever $\eta\sqrt L\to\infty$. At the physical transfer width $\eta\asymp L^{-1/2}$, (15) gives only $O(L^{-1})$; finer filters incur a larger error. No exact-energy maximum or shrinking-width estimate for $V^2$ follows from this frame bound alone.
