# Coherent endpoint profile

Date: 2026-11-15. The entry, coherent-transfer note, and fixed-grade Liouvillian result were read for this batch. This note identifies the limiting endpoint measure of the *adaptive* field $W$ directly, without replacing it by a deterministic Clifford monomial. It improves the small-window bound for the associated interval measure.

The later [adaptive transfer limit](adaptive-transfer-limit.md) identifies the scaled transfer law as \(\mu_4\) by a separate seeded Wick argument; [adaptive transfer rate](adaptive-transfer-rate.md) quantifies its convergence. The endpoint and interval profiles below remain inputs to that work.

## Result

Use

\[
B_4=P_4(H^2),\quad R^2=\tau H^2,\quad a=\tau H^3/R^2,
\quad W=B_4-aH,\quad X=\tau W^2,
\]

\[
M=\binom N4,\quad \ell=6\binom{N-4}{2},\quad
y=\mathbb E\tau B_4^2=2\ell/M\asymp N^{-2}.
\]

The adaptive endpoint probability measure and its Stieltjes transform are

\[
\mu_N^W(dE)=\mathbb E\frac{\tau[W^2\mathbf1_{dE}(H)]}{X},
\qquad m_N^W(z)=\int\frac{\mu_N^W(dE)}{E-z}.
\]

For every fixed $L$, uniformly for $|\operatorname{Re}z|\le L$ and $0<\eta=\operatorname{Im}z\le1$,

\[
\boxed{\qquad
|m_N^W(z)-m_N(z)|\le C_Ly\eta^{-5},
\qquad m_N(z)=\mathbb E\tau(H-z)^{-1}.
\qquad}
\tag{1}
\]

Consequently $\mu_N^W$ converges weakly, and in every fixed polynomial moment, to the standard Gaussian law. More quantitatively, for fixed $\varphi\in C_c^\infty(\mathbb R)$ and $r_N=N^{-\delta}$,

\[
\frac1{r_N}\int\varphi(E/r_N)\,\mu_N^W(dE)
\longrightarrow\rho_G(0)\int\varphi,
\qquad 0<\delta<2/5.
\tag{2}
\]

There is also a uniform endpoint upper bound

\[
\boxed{\quad
\mu_N^W([-t,t])\le Ct,
\qquad y^{1/5}\le t\le1,
\quad}
\tag{3}
\]

for sufficiently large target $N$. Thus the interval measure $\widehat\nu_N$ satisfies the improved bound

\[
\boxed{\qquad
\widehat\nu_N([-r,r])\le C\bigl(\sqrt r+y^{1/5}\bigr)
=O(\sqrt r+N^{-2/5}).
\qquad}
\tag{4}
\]

In particular, at $r=N^{-2+\delta}$ this improves the earlier uncertainty mass to $O(N^{-1+\delta/2}+N^{-2/5})$. It is $O(N^{-2/5})$ for $0<\delta\le6/5$. This remains much larger than the exponentially small mass capable of producing a finite real loop background.

## Exact matrix-chaos decomposition

Write the symmetric matrix-valued quadratic kernel

\[
q_{AB}=\frac1M\mathbf1_{|A\cap B|=2}\,Q_AQ_B,
\qquad B_4=\sum_{A,B}q_{AB}J_AJ_B.
\]

The retained monomials commute, so $q_{AB}=q_{BA}$ and each is Hermitian. Also $q_{AA}=0$. Let

\[
\mathcal Q_4=\sum_{A,B,C,D}q_{AB}q_{CD}:J_AJ_BJ_CJ_D:
\]

be the matrix-valued fourth Gaussian chaos, where colons denote Wick ordering. Its exact lower-chaos complement can be obtained from the conditional variance

\[
\mathcal V(J)=\sum_BL_B(J)^2
=\frac1M\left[36H^2+(\ell-36)R^2I+(\nu_c-36)B_4\right],
\]

\[
\nu_c=\binom{N-6}{2}+8(N-6)+1.
\tag{5}
\]

The four single cross-contractions in $B_4^2$ give $4(\mathcal V-\mathbb E\mathcal V)$, and the two complete cross-contractions give $yI$. Since $\mathbb E\mathcal V=(y/2)I$ and $H^2=R^2I+B_4+B_8$, this yields

\[
\boxed{\quad
B_4^2
=yI+2y(R^2-1)I
+\frac{4\nu_c}{M}B_4
+\frac{144}{M}B_8
+\mathcal Q_4.
\quad}
\tag{6}
\]

The formula is matrix-valued. The trace of its second-chaos part reduces to the scalar identity for $Y=\tau B_4^2$, but the $B_4$ and $B_8$ terms must be retained before a resolvent is inserted.

## Four Gaussian integrations

Let $G=(H-z)^{-1}$. Wick integration by parts differentiates a resolvent four times in the term $\mathcal Q_4$. Every derivative contributes $M^{-1/2}$, every resulting word has five resolvents and unitary Clifford insertions, and there are at most $4!$ words. There are $(M\ell)^2$ ordered choices of the two retained pairs. Therefore

\[
\boxed{\quad
|\mathbb E\tau(\mathcal Q_4G)|
\le\frac{24\ell^2}{M^2}\eta^{-5}
=6y^2\eta^{-5}.
\quad}
\tag{7}
\]

This bound uses the polynomial structure of the adaptive field. No independence between $B_4$ and $G$ is assumed, and no microscopic eigenvector estimate enters.

The lower-chaos terms in (6) are also bounded by direct Gaussian IBP:

\[
|\mathbb E[(R^2-1)\tau G]|\le\frac2M\eta^{-3},
\qquad
|\mathbb E\tau(B_4G)|\le y\eta^{-3},
\]

\[
|\mathbb E\tau(B_8G)|
\le\frac{2\binom{N-4}{4}}M\eta^{-3}.
\tag{8}
\]

For the first formula use $R^2-1=M^{-1}\sum_A(J_A^2-1)$. For the others, use the ordered quadratic expansions for $B_4$ and $B_8$ and differentiate twice; the pair counts are $M\ell$ and $M\binom{N-4}{4}$, respectively.

Consequently (6) gives

\[
\begin{aligned}
|\mathbb E\tau(B_4^2G)-ym_N(z)|
\le{}&6y^2\eta^{-5}\\
&+\left[\frac{4y}{M}+\frac{4\nu_cy}{M}
+\frac{288\binom{N-4}{4}}{M^2}\right]\eta^{-3}.
\end{aligned}
\tag{9}
\]

The coefficient in square brackets is $O(y^2)$, uniformly for sufficiently large target $N$. Hence the right side is $O(y^2\eta^{-5})$ for $0<\eta\le1$.

## Radial subtraction and normalization

Because $G$ commutes with $H$, and $\tau B_4=\tau H=0$,

\[
\tau(W^2G)
=\tau(B_4^2G)-2az\tau(B_4G)
+a^2\bigl[z+z^2\tau G\bigr].
\tag{10}
\]

The known estimates $\|a\|_2=O(N^{-3})$ and $\mathbb E\tau B_4^2=y$ give

\[
\mathbb E|a\tau(B_4G)|
\le\|a\|_2\frac{\sqrt y}{\eta}
=O(y^2\eta^{-1}).
\]

The last term in (10) is smaller. Uniformly on bounded real energy sets,

\[
|\mathbb E\tau(W^2G)-\mathbb E\tau(B_4^2G)|
\le C_Ly^2\eta^{-1}.
\tag{11}
\]

The random denominator $X$ can be handled without inverse moments. Positivity gives the pathwise bound $|\tau(W^2G)|\le X/\eta$. Therefore

\[
\left|\mathbb E\frac{\tau(W^2G)}X
-\frac1y\mathbb E\tau(W^2G)\right|
\le\eta^{-1}\mathbb E|1-X/y|.
\tag{12}
\]

The established norm concentration and radial subtraction imply $\mathbb E|1-X/y|=O(M^{-1/2})=O(y)$. Combining (9), (11), and (12) proves (1).

## Limit and shrinking window

At each fixed nonreal spectral parameter, (1) tends to zero. The ordinary mean spectral law is Gaussian, so Stieltjes convergence proves $\mu_N^W\Rightarrow\rho_G(E)\,dE$.

Every fixed moment converges as well. The endpoint domination in coherent-transfer.md implies

\[
\int |E|^k\,\mu_N^W(dE)
\le C\left(\mathbb E\tau|H|^{2k}\right)^{1/2},
\]

and the Wick bound on any higher fixed even moment gives uniform integrability. Thus this adaptive endpoint law has the standard Gaussian moments in the limit.

For $f_r(E)=\varphi(E/r)$, apply the Helffer–Sjöstrand representation to the difference in (1), using an almost-analytic extension of order at least six. Scaling area, one derivative, and $\eta^{-5}$ gives

\[
\left|\int f_r\,d\mu_N^W-\int f_r\,d\overline\mu_N\right|
\le C_\varphi y r^{-4}.
\tag{13}
\]

The ordinary mesoscopic counting law gives

\[
r_N^{-1}\int\varphi(E/r_N)\,\overline\mu_N(dE)
\longrightarrow\rho_G(0)\int\varphi
\]

whenever $r_N=N^{-\delta}$ with $\delta<1/2$. For example, choose a smoothing scale strictly between $N^{-1/2}$ and $r_N$ in the supplied counting estimate. In (13), the relative error is $O(yr_N^{-5})=o(1)$ for $\delta<2/5$. This proves (2).

For the upper bound (3), take $z=it$. At $t\ge y^{1/5}$, (1) is bounded by a constant. This scale is above the lower scale of the ordinary local law, so $\operatorname{Im}m_N(it)$ is bounded as well. The Poisson kernel is at least $(2t)^{-1}$ on $[-t,t]$, proving $\mu_N^W([-t,t])\le Ct$.

## Improved interval bound and profile

The interval geometry from coherent-transfer.md says

\[
\widehat\nu_N([-r,r])\le2r/s+\mu_N^W([-r-s,r+s]).
\]

Use (3) and choose $s=\max(y^{1/5},\sqrt r)$, for small $r$. This gives (4).

The interval measure also inherits a Gaussian shrinking-window profile, though at a different scale. For a twice differentiable function $f$, the trapezoid error on each energy segment gives

\[
\left|\int f\,d\widehat\nu_N-\int f\,d\mu_N^W\right|
\le\frac{\|f''\|_\infty}{12}
\mathbb E_{\pi_N}(E_1-E_2)^2.
\tag{14}
\]

The actual-$W$ transfer bound in coherent-transfer.md is $64/N+O(N^{-2})$. Therefore, for $f_r(E)=\varphi(E/r)$, the difference in (14) is $O_\varphi(N^{-1}r^{-2})$. Combining with (2),

\[
\boxed{\quad
\frac1{r_N}\int\varphi(E/r_N)\,\widehat\nu_N(dE)
\longrightarrow\rho_G(0)\int\varphi,
\qquad r_N=N^{-\delta},\quad 0<\delta<1/3.
\quad}
\tag{15}
\]

Globally, the pair measure $\pi_N$ converges to the law of $(G,G)$ for a standard Gaussian $G$: its endpoint marginal is now identified and its unscaled energy difference tends to zero in $L^2$. The interval measure has the same global Gaussian limit.

## Distinction from the fixed-grade transfer law

The [fixed-grade Liouvillian limit](liouvillian-limit.md) proves a joint macroscopic-energy and $\sqrt N$-scaled transfer law for a deterministic Clifford observable. Here the insertion is the correlated polynomial $W(H)$, normalized by its random squared norm. Equations (6)–(12) handle that dependence directly. No transfer law for deterministic monomials has been substituted for the adaptive one.

This note identifies the adaptive endpoint law and the unscaled pair and interval limits. It does not identify the limiting distribution of $\sqrt N(E_1-E_2)$ under $\pi_N$, nor does it condition on a microscopic energy window. The interval estimate (4) improves the amount of possibly troublesome central mass, but it still does not control its signed transform after the exponential prefactor $D^2/M$ in the loop equation.
