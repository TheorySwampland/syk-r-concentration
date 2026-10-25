# Dual Gram Lefschetz-height exclusion

Date: 2026-10-25. Author: Lacia research team. Status: a new actual source-family exclusion, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [sharp dual Gram theorem](dual-gram-highest-weight-rank.md) gives a polynomial uniform rank over the entire even source space. Its exact highest-weight formula is much stronger on a source subspace of bounded Lefschetz height. This note uses that formula to exclude a whole linear family of critical sources, including families whose dimensions grow exponentially with the degree.

## Statement

Let $q=2p+5\ge11$ be odd, let $U$ have dimension $M=6p+10=3q-5$, and let $L\in\Lambda^2U$ be symplectic. Write

$$
\mathcal A=\Lambda^{2p}U/\mathbb CL^p,
\qquad
\mathcal C=\Lambda^{2p+4}U,
\qquad
\mathcal P=P_U^{2p+6}.
\tag{1}
$$

Use the invariant Lefschetz complement to represent the quotient. As in the sharp rank theorem, define the actual coefficient map and its dual Gram by

$$
L^{p-1}T_a(\delta)=\Pi_{L^{p-1}\mathcal P}(a\delta),
\qquad
D_a=T_a^*QT_a,
\qquad
Q(z,z')=\int_U L^{p-1}zz'.
\tag{2}
$$

For $1\le T\le\lfloor2p/5\rfloor$, put

$$
\mathcal A_{\le T}
=\frac{L^{p-T}\Lambda^{2T}U}{\mathbb CL^p}
=\bigoplus_{t=1}^T L^{p-t}P_U^{2t},
\qquad
b_T=\binom M{2T}.
\tag{3}
$$

The dimension of this source subspace is $b_T-1$.

**Theorem.** Every nonzero $a\in\mathcal A_{\le T}$ satisfies

$$
\boxed{\operatorname{rank}D_a>15b_T.}
\tag{4}
$$

Consequently, the actual coefficients $\delta$ admitting any nonzero $a\in\mathcal A_{\le T}$ with

$$
aT_a(\delta)=0
\tag{5}
$$

form a closed locus of codimension greater than $14b_T+2$. In particular, a generic actual coefficient has no critical source in this entire linear subspace.

The estimate is uniform over moving source lines in the secondary problem. For $W$ of dimension $N=6p+12=3q-3$ and fixed symplectic $X\in\Lambda^2W$, let $H=X^p$. For a line $\ell=\mathbb Cx$, write $U_\ell=x^\perp/\ell$ and let $L_\ell$ be its induced symplectic form. Define the canonical source family

$$
\mathcal C_{\ell,T}
=xL_\ell^{p-T}\Lambda^{2T}U_\ell
\subset\Lambda^{q-4}W.
\tag{6}
$$

There is a nonempty Zariski-open set of actual $\eta\in\Lambda^qW$ such that

$$
\boxed{
\ker(\eta H^{-1}\eta)\cap\mathcal C_{\ell,T}
=\mathbb CHx
\qquad\text{for every line }\ell.
}
\tag{7}
$$

Thus an extra secondary source cannot lie in (6). This result concerns the fixed symplectic-power specialization of $H$; no general-$H$ promotion is asserted.

## Rank on the truncated source

A highest-weight source in the $t$-th summand of (3) is

$$
a_t=L^{p-t}e_1\cdots e_{2t}.
$$

The exact formula in the sharp rank theorem implies, by retaining just its first primitive coefficient summand,

$$
\operatorname{rank}D_{a_t}
\ge\binom{n_t}{k_t}-\binom{n_t}{k_t-2},
\qquad
n_t=6p-4t+10,
\quad
k_t=2p-2t+4.
\tag{8}
$$

For $t\ge1$,

$$
\frac{\binom{n_t}{k_t-2}}{\binom{n_t}{k_t}}
=\frac{k_t(k_t-1)}{(n_t-k_t+2)(n_t-k_t+1)}<\frac14.
\tag{9}
$$

Indeed $2k_t<n_t-k_t+1$, because this inequality is equivalent to $2t>1$. The other factor is smaller still. Hence

$$
\operatorname{rank}D_{a_t}>\frac34\binom{n_t}{k_t}.
\tag{10}
$$

For $t\le T$, one has $n_t=n_T+4(T-t)$ and $k_t=k_T+2(T-t)$. Choosing a fixed set of $2(T-t)$ new elements gives a direct injection of the $k_T$-subsets of an $n_T$-set into the $k_t$-subsets of an $n_t$-set. Therefore

$$
\binom{n_t}{k_t}\ge\binom{n_T}{k_T}.
\tag{11}
$$

The projective orbit closure of every nonzero source in (3) contains one of these highest-weight lines with $t\le T$. Matrix rank cannot increase under specialization, so (10)–(11) give

$$
\operatorname{rank}D_a>\frac34\binom{M-4T}{2p-2T+4}
\qquad(0\ne a\in\mathcal A_{\le T}).
\tag{12}
$$

This step uses the actual exterior covariant and its computed highest-weight ranks. It makes no assumption about arbitrary Gram matrices.

## Binomial comparison

The hypothesis $T\le2p/5$ gives

$$
2p-2T+4\ge3T+4,
\qquad
2p-2T+4<\frac{M-4T}{2}.
$$

Binomial unimodality thus permits replacing the lower index in (12) by $3T+4$. The comparison to $b_T=\binom M{2T}$ splits into two products. First,

$$
\frac{\binom{M-4T}{3T+4}}{\binom{M-4T}{2T}}
=\prod_{j=2T+1}^{3T+4}\frac{M-4T-j+1}{j}
\ge\left(\frac{15}{7}\right)^{T+4}.
\tag{13}
$$

The smallest factor is at $j=3T+4$. Since $6p\ge15T$, it is at least

$$
\frac{8T+7}{3T+4}\ge\frac{15}{7},
$$

where the final inequality is equivalent to $T\ge1$. Second,

$$
\begin{aligned}
\frac{\binom{M-4T}{2T}}{\binom M{2T}}
&=\prod_{j=0}^{2T-1}\frac{M-4T-j}{M-j}\\
&\ge\left(\frac{6p-6T+11}{6p-2T+11}\right)^{2T}
>\left(\frac9{13}\right)^{2T}.
\end{aligned}
\tag{14}
$$

Combining (12)–(14),

$$
\begin{aligned}
\frac{\operatorname{rank}D_a}{b_T}
&>\frac34\left(\frac{15}{7}\right)^4
\left[\frac{15}{7}\left(\frac9{13}\right)^2\right]^T\\
&=\frac{151875}{9604}
\left(\frac{1215}{1183}\right)^T
>15.
\end{aligned}
\tag{15}
$$

This proves (4) throughout the stated range, using one general inequality rather than finite exterior instances.

## Actual coefficient incidence

For each fixed nonzero $a$, the sharp dual Gram calculation identifies the literal product equation as

$$
aT_a(\delta)=0\quad\Longleftrightarrow\quad D_a\delta=0.
\tag{16}
$$

Thus (5) imposes more than $15b_T$ independent linear conditions on the full actual coefficient space. The projective source space in (3) has dimension $b_T-2$. Its incidence with (5) is projective over the coefficient space. Its image is closed and has codimension greater than

$$
15b_T-(b_T-2)=14b_T+2.
\tag{17}
$$

No assertion that $a$ or $T_a\delta$ is generic inside its ambient space is used.

## Moving line and secondary source

For each line $\ell=\mathbb Cx$, use a Darboux splitting

$$
W=U_\ell\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L_\ell+xy,
$$

and write the actual coefficient as

$$
\eta=\beta+x\alpha+y\delta+xy\varepsilon.
\tag{18}
$$

The map from $\eta$ to the even coefficient $\delta$ is surjective. Intrinsically, $U_\ell$ is the image of the induced maximal-rank bivector on $W/\ell$, and $\delta$ is its coefficient in the one-dimensional quotient $(W/\ell)/U_\ell$. Changing the local Darboux coordinates only changes bundle coordinates and a nonzero scalar. The critical equation (16) is intrinsic.

Allowing the line to move costs $N-1$ parameters. Therefore the coefficient locus admitting a line and a nonzero class in (3) satisfying (16) has codimension greater than

$$
14b_T-N+3>0.
\tag{19}
$$

The positivity is immediate from $b_T\ge\binom{N-2}{2}$ and $N\ge30$. The projective incidence over the source bundle is proper, so its complement is a nonempty Zariski open.

Intersect that open with the generic constant-rank open of the actual secondary family $K_{\eta,H}=\eta H^{-1}\eta$ for fixed $H=X^p$. For a kernel source $c$ there, put $d=H^{-1}\eta c$. Differentiation of the actual symmetric secondary form in all $\eta$ directions gives the established radical identity

$$
cd=0.
\tag{20}
$$

Suppose $c=xa\in\mathcal C_{\ell,T}$. Reduction of $Hd=\eta c$ modulo $x$ shows that the image of $d$ in $W/\ell$ lies in the kernel of $L_\ell^p$. Its component containing $y$ vanishes, because $L_\ell^p$ is an isomorphism on $\Lambda^{q}U_\ell$. Its remaining component is the primitive form

$$
z=-p^{-1}T_a(\delta)\in P_{U_\ell}^{q+1}.
\tag{21}
$$

Equation (20) therefore implies $az=0$, hence (16). By (19), the source class of $a$ in (3) must vanish. Thus $a\in\mathbb CL_\ell^p$ and $c\in\mathbb CHx$. Conversely, $Hx$ is always a secondary kernel source, because $H^{-1}\eta Hx=\eta x$ and $\eta^2=0$. This proves (7).

## Scope

For $T$ proportional to $p$, the family (3) has exponential dimension. The exclusion therefore goes beyond a bound on a fixed polynomial number of decomposable summands. It controls a precise source family through an actual rank estimate that is much larger than that family's parameter count.

It does not bound the dual-rank strata on the whole source space. Sources with larger primitive components, and the mixed line-factor source $xa+xyb$ with $b\ne0$, remain outside (7). The high-corank obstruction in the full even-source block is not eliminated by this theorem.
