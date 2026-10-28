# Why one shared variable cannot absorb many repair columns

Date: 2026-10-28. Status: complete general argument, with independent review pending. This is a limitation of a proposed extension architecture, not a counterexample to generic RC.

The [two-degree seed law](cohomological-column.md) leaves one actual repair coefficient D to control the full even radical. Replacing D by several independent repair coefficients in additional variables would provide joint detection, but the same common-variable construction then creates a forced low-degree class. This prevents that substitution from yielding larger even-dimensional RC steps.

## General common variable extension

Let q be odd, let $\dim V=N$ be even, and let C be an RC witness with bottom degree

$$
p=\frac{N-q+1}{2},\qquad A=H_C^p\ne0.
$$

Add a spectator space X of dimension m and one variable y. Allow an arbitrary even form

$$
\Omega\in\Lambda^{q-1}(V\oplus X),
\qquad C^+=C+y\Omega.
$$

Thus $\Omega$ may contain B, any number of terms $x_iD_i$, and arbitrary higher X-degree terms. The coefficients remain actual exterior forms of the required total degree.

As in [mixed induction](mixed-induction.md), the repeated y factor kills all higher perturbation corrections. Put $K=H_C\otimes\Lambda X$ and let $L=\bar\Omega$ be its degree-$(q-1)$ action. The exact module sequence contains

$$
0\longrightarrow y\operatorname{coker}L
\longrightarrow H_{C^+}\longrightarrow\ker L\longrightarrow0.
$$

Since $K^k=0$ for $k<p$, no image of L can reach $K^p=A$. Consequently

$$
\boxed{yA\longhookrightarrow H_{C^+}^{p+1}.}
\tag{1}
$$

This conclusion is independent of every coefficient of $\Omega$, including all proposed repair columns.

## Even dimensional obstruction

Suppose m is odd and $m\ge3$, so the new dimension $N+m+1$ is even. Its RC window has lower edge

$$
\frac{N+m+1-q+1}{2}=p+\frac{m+1}{2}\ge p+2.
$$

The nonzero class in (1) is strictly below this window. Even dimensions have no zero-index residue, so it violates the displayed RC condition itself. Thus

$$
\boxed{\dim X\ge3\text{ odd}\quad\Longrightarrow\quad
C+y\Omega\text{ cannot satisfy RC}.}
\tag{2}
$$

The case $m=1$ is exactly the viable two-variable architecture of [mixed-induction.md](mixed-induction.md): its forced $yA$ lies in the new bottom degree and is allowed. The argument does not rule out extensions with several independent new variables appearing in different terms, for which the common-y transfer no longer applies.

Accordingly, collective faithfulness of the D family cannot be converted into a successful larger even step merely by allocating one new $x_i$ to each chosen detector. The remaining one-step question is genuinely whether one actual D repairs the radical, or whether a different mixed architecture controls its additional corrections.
