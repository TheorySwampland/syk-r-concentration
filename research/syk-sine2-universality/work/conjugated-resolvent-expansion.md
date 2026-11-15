# Conjugated-resolvent expansion

Date: 2026-11-15. The entry was reread in full, and the precise higher-order mean-law and derivative-profile statements in the supplied source were inspected. This note extracts the leading partial-Wick contractions instead of bounding every resulting resolvent separately. It extends actual adaptive endpoint conditioning to every fixed polynomial height strictly above $N^{-1/2}$.

## Result

Let $\mathcal F_N(z,t)$ be the actual $W/X$ endpoint-resolvent and even-transfer insertion from poisson-conditioned-transfer.md:

\[
\mathcal F_N(z,t)=\mathbb E_{\pi_N^W}
\frac{\cos(t\sqrt N(E_2-E_1))}{E_1-z}.
\]

For every fixed $\delta<1/2$ and bounded real energy range, there are a fixed complex disk $|t|\le t_\delta$ and $\epsilon_\delta>0$ such that

\[
\boxed{\quad
\mathcal F_N(z,t)=m_N(z)\phi_4(t)+O_\delta(N^{-\epsilon_\delta}),
\qquad N^{-\delta}\le\operatorname{Im}z\le1.
\quad}
\tag{1}
\]

The estimate retains the actual adaptive dependence. It is not a microscopic local law. Applying the already proved positive Poisson-conditioning argument gives

\[
d_{\rm K}(\omega_{N,z}^{P},\mu_4)
\le C_\delta(\log\log N)^{-1/2}
\tag{2}
\]

uniformly on the same heights and bounded energy range. At the central source no transfer symmetrization is needed. Sharp central-window short-transfer bounds consequently hold at every fixed width $h\ge N^{-\delta}$ with $\delta<1/2$, improving the previous restriction $\delta<1/3$.

The new step is an exact finite-depth resolvent-word recursion. No expansion order is allowed to grow with $N$ in the use of the supplied mean law.

## Exact conjugated-word recursion

For a fixed Clifford monomial unitary $C$, put

\[
H_C=CHC^*,\qquad G_C(z)=(H_C-z)^{-1}.
\]

Conjugation changes the sign of a quartic coefficient precisely when its label has odd overlap with the support of $C$. If that support has size at most $s$, at most $4sM/N$ quartic labels change sign.

Consider an averaged word with $r$ resolvents and conjugator supports at most $s$:

\[
\mathcal W_r=\mathbb E\tau(G_{C_1}\cdots G_{C_r}).
\]

Then there is an exact identity

\[
\boxed{\quad
\mathcal W_r=\mathbb E\tau G^r+
\sum_\xi\beta_\xi\,
\mathbb E\tau(G_{C'_{\xi,1}}\cdots G_{C'_{\xi,r+2}}),
\qquad
\sum_\xi|\beta_\xi|\le\frac{8r(r+1)s}{N}.
\quad}
\tag{3}
\]

Each new conjugator has support at most $s+4$. The coefficients are real, deterministic signed sums over quartic labels and do not depend on $z$.

To prove (3), telescope the product against $G^r$. In its $j$th difference use

\[
G_C-G=G_C(H-H_C)G,
\qquad
H-H_C=\frac2{\sqrt M}\sum_{B:\,CQ_B=-Q_BC}J_BQ_B.
\tag{4}
\]

The word now has $r+1$ resolvents and one coupling factor. Gaussian IBP differentiates one of those resolvents:

\[
\partial_{J_B}G_D=-\frac{\sigma_D(B)}{\sqrt M}G_DQ_BG_D,
\qquad \sigma_D(B)\in\{-1,1\}.
\]

There are now $r+2$ resolvents and two copies of $Q_B$. Move one copy through the intervening resolvents and cancel them. This only replaces some conjugators by their product with $Q_B$, increasing support by at most four. There are $r$ telescoping positions, at most $r+1$ derivative positions, at most $4sM/N$ labels, and coefficient magnitude $2/M$. This proves the total-variation bound in (3).

Iterating (3) a fixed number $k$ of times adds two resolvents and one factor $O_{r,k,s}(N^{-1})$ at each stage. Every extracted term is a power $\mathbb E\tau G^{r+2j}$, and the unexpanded remainder is still an explicit finite sum of conjugated-resolvent words.

## Application to partial Wick contractions

Retain the notation

\[
F_n^B(z)=\frac{N^n}{y}\mathbb E\tau\left[G(z)B_4\operatorname{ad}_H^{2n}(B_4)\right],
\qquad \overline m_{N,2n}=\frac{N^n}{y}\mathbb E\tau\left[B_4\operatorname{ad}_H^{2n}(B_4)\right].
\]

The complete Gaussian pairings give $m_N(z)\overline m_{N,2n}$ exactly. A partial pairing with $2l$ unpaired couplings differentiates the single endpoint resolvent $2l$ times. After moving its fixed Clifford factors to one side, every such trace is a scalar sign times a word of $2l+1$ conjugated resolvents.

Crucially, the initial conjugator supports are at most $8l$, independently of $n$. The paired labels occur an even number of times and reduce to scalar signs; the prefix conjugators involve only the $2l$ unpaired quartic labels. This keeps the word recursion at every fixed extraction depth independent of the growing transfer Taylor cutoff.

The partial-Wick index count in poisson-conditioned-transfer.md supplies one factor $N^{-l}$. Apply (3) another $j-l$ times and extract the scalar resolvent power. The resulting term has order $N^{-j}$ and contains

\[
\mathbb E\tau G^{2j+1}=\frac{m_N^{(2j)}(z)}{(2j)!}.
\tag{5}
\]

This extracts the first few contractions as derivatives of the actual mean resolvent, instead of bounding them by $\eta^{-2j-1}$.

## Finite differential expansion

Fix an extraction depth $K\ge0$. For a sufficiently small fixed transfer disk, there are deterministic even analytic coefficient functions $p_{N,j}^{(K)}(t)$, $1\le j\le K$, satisfying

\[
|p_{N,j}^{(K)}(t)|\le C_KN^{-j},
\tag{6}
\]

such that, for every fixed $\delta_0<1/2$,

\[
\boxed{
\mathcal F_N^B(z,t)
=m_N(z)\phi_N^B(t)
+\sum_{j=1}^Kp_{N,j}^{(K)}(t)\frac{m_N^{(2j)}(z)}{(2j)!}
+O_K\left(\frac1{N^{K+1}\eta^{2K+3}}\right),
\quad \eta\ge N^{-\delta_0}.
}
\tag{7}
\]

Here $\mathcal F_N^B$ and $\phi_N^B$ use $B_4/y$. At $K=0$, (7) is the previous $C/(N\eta^3)$ estimate.

For precision, one construction of the coefficient functions is to truncate the transfer Taylor series at $n_*=\lfloor A_K\log N\rfloor$ and sum the extracted coefficients for those terms. They are even polynomials in $t$, hence analytic. The cutoff is part of this finite approximation, not a claim that an infinite asymptotic series has been summed.

The estimates making this construction uniform are as follows.

* For fixed $l\le K$, the partial-pairing count, divided by $(2n)!$, is bounded by $C^n(n+2)^{2l+2}N^{-l}$ before any resolvent norm is used.
* Each further word-recursion step costs $C_K/N$: its factor count and conjugator support are bounded in terms of $K$ alone.
* Stopping at total order $K+1$ leaves exactly $2K+3$ resolvents. The combined normalized remainder is bounded by

\[
\frac{C_KC^n(n+2)^{2K+4}}{N^{K+1}\eta^{2K+3}}.
\]

* Partial pairings starting with $l>K$ obey the same remainder bound by the geometric estimate in the preceding note. It is valid for $n\le n_*$ because $(n+2)^2/(N\eta^2)=o(1)$ on every fixed range $\eta\ge N^{-\delta_0}$, $\delta_0<1/2$.

The factors polynomial in $n$ are summable against $|t|^{2n}$ on a small disk. The full transfer-moment bound controls $n>n_*$ by $C\eta^{-1}e^{-cn_*}$; take $A_K$ large enough to absorb this into the remainder in (7). These steps prove (6)–(7). The recursion determines all coefficients by finite signed Clifford sums and contains no unknown microscopic correlator.

## The first extracted correction

The coefficient of $m_N''/2$ is explicit. Define

\[
d_{n,N}=\frac{N^n}{y}\mathbb E\tau\left[H^2B_4\operatorname{ad}_H^{2n}(B_4)\right]-\overline m_{N,2n}.
\tag{8}
\]

Then the first coefficient in the finite construction is

\[
p_{N,1}^{(K)}(t)
=\sum_{n=0}^{n_*}\frac{(-1)^nt^{2n}}{(2n)!}\,d_{n,N},
\qquad K\ge1.
\tag{9}
\]

To verify this identification, expand the additional $H^2$. Pairing its two Gaussian labels with one another gives $\overline m_{N,2n}$. Every other pairing attaches both labels to the original seeded word. These are exactly the two-unpaired-coupling contractions whose scalar resolvent replacement gives $G^3$, including the two derivative orders. Thus the coefficient is (8), with the factor $1/2$ supplied by $m_N''=2\mathbb E\tau G^3$.

For example, at $n=0$, the exact matrix-chaos decomposition in coherent-endpoint.md gives

\[
d_{0,N}=\frac4M+\frac{4\nu_c}{M}+\frac{144y_8}{My},
\quad \nu_c=\binom{N-6}{2}+8(N-6)+1,
\quad y_8=\frac{2\binom{N-4}{4}}M.
\tag{10}
\]

This particular coefficient is $O(N^{-2})$; the general transfer insertion only requires the bound $O(N^{-1})$ in (6).

## The precise derivative input

The required derivative bounds do not follow by differentiating the leading local law alone. They follow from the *higher-order mean expansion* already supplied to this unit.

In the pinned [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Proposition `pro:higherstab` gives

\[
|m_N(z)-\Phi_R(z)|
\le\frac{C_R\alpha^{R+1}}{\eta^{2R+2}(1+\eta)},
\qquad \alpha\le c_R^*\eta^2.
\tag{11}
\]

Lemma `lem:thetastruct`, equation `eq:thetabounds`, bounds every fixed derivative of every fixed profile term $\Theta_s$ uniformly for $0<\eta\le2$. The fixed-order cumulant coefficients used there are uniformly bounded, as established in the discussion leading to `pro:higherstab`. Hence every fixed derivative of the finite profile $\Phi_R$ is uniformly bounded.

Cauchy's formula on a disk of radius $\eta/2$ gives

\[
|m_N^{(k)}(z)-\Phi_R^{(k)}(z)|
\le C_{R,k}\alpha^{R+1}\eta^{-2R-2-k}.
\tag{12}
\]

For $\eta\ge N^{-\delta}$ and fixed $\delta<1/2$, choose a fixed $R$ satisfying

\[
(R+1)(1-2\delta)>k\delta.
\tag{13}
\]

Then (12) tends to zero, and the condition in (11) holds eventually on the Cauchy disk. Therefore

\[
\sup_{|\operatorname{Re}z|\le E_*,\ N^{-\delta}\le\eta\le1}
|m_N^{(k)}(z)|\le C_{k,\delta,E_*}.
\tag{14}
\]

Only finitely many derivative orders are used for each fixed $K,\delta$. The source's parity-sector and sufficiently-large-$N$ assumptions are then satisfied eventually. No growing-order derivative estimate or control at the exact lower logarithmic boundary is inferred.

## Improved endpoint threshold for actual $W$

Insert (14) into (7), and use the small-disk estimate $\phi_N^B-\phi_4=O(N^{-1})$. The actual adaptive replacement remains

\[
|\mathcal F_N(z,t)-\mathcal F_N^B(z,t)|
\le CM^{-1/2}\eta^{-1},
\tag{15}
\]

by the explicit normalization and diagonal radial-subtraction comparison in poisson-conditioned-transfer.md. It is not discarded or identified with independence.

Consequently,

\[
|\mathcal F_N(z,t)-m_N(z)\phi_4(t)|
\le C_{K,\delta}\left[
N^{-1}+N^{-2+\delta}
+N^{-(K+1)+(2K+3)\delta}\right].
\tag{16}
\]

Depths $K=0,1,2,\ldots$ permit respectively $\delta<1/3,2/5,3/7,\ldots$. For every fixed $\delta<1/2$, choose a finite $K$ with

\[
(K+1)-(2K+3)\delta>0.
\tag{17}
\]

This proves (1). It also gives $m_N^W(z)-m_N(z)=o(1)$ uniformly on these heights by taking $t=0$.

The positive Poisson-conditioning proof now applies unchanged: the exact endpoint mass is bounded above and below using (1) at $t=0$ and the ordinary mean law; evaluating at a small imaginary transfer time gives a common exponential strip for the conditioned probability measure; the small-disk error is a negative power of $N$. The existing analytic propagation and Hölder smoothing give (2). This use of positivity normalizes the actual conditioned law and preserves its dependence on $H$.

## Sharp central window and background consequence

Fix $\delta<1/2$. Poisson domination gives the joint upper bound

\[
\pi_N^W\{|E_1|\le h,\ |\sqrt N(E_2-E_1)|\le s\}
\le C_\delta h\left[\sqrt s+(\log\log N)^{-1/2}\right],
\quad h\ge N^{-\delta}.
\tag{18}
\]

The endpoint mass is bounded below by $ch$. One direct argument avoids a sharp indicator in IBP. Choose $\delta<\delta'<1/2$. The bound on $m_N^W$ at all heights above $N^{-\delta'}$ implies $\mu_N^W([-r,r])\le Cr$ there. At height $\varepsilon h$, with fixed small $\varepsilon>0$, the Poisson mass is at least a positive constant. Its contribution from $|E|>h$ is at most $C\varepsilon$, by dyadic summation using that upper count. Hence $\mu_N^W([-h,h])\ge c\varepsilon h$ after choosing $\varepsilon$ small. Since $\varepsilon h\ge N^{-\delta'}$ eventually, the argument is valid uniformly in the stated range. Dividing (18) gives the conditional short-transfer estimate.

The improved endpoint count also sharpens the central interval measure bound. For every fixed $\delta<1/2$,

\[
\widehat\nu_N([-r,r])\le C_\delta(\sqrt r+N^{-\delta}),
\tag{19}
\]

by the same interval-length split used in coherent-endpoint.md. Thus the unresolved central mass can be bounded by $N^{-1/2+\varepsilon}$ at sufficiently narrow polynomial windows. When the loop mobility $a_N$ is bounded below, the layer-integral argument for the coherent first loop gives cancellation at physical heights $\eta=N^{-s}$ for every fixed $s<9/4$, by choosing $\delta<1/2$ sufficiently close to one half in (19). This is still polynomial rather than mean-spacing resolution.

## Limitation

The word recursion and the supplied finite-order mean expansion reach every fixed power above the $N^{-1/2}$ scale. The later [growing-order argument](growing-order-control.md) supplies explicit uniform cumulant, Fourier, and word-depth bounds and reaches $(\log N)^2/\sqrt N$. It bypasses the source's finite-order stability induction rather than assuming its constants are uniform. The absolute recursion still does not cross $N\eta^2=O(1)$, and the transfer convergence error remains logarithmic. The canonical-density boundary and microscopic contact hierarchy remain unresolved.
