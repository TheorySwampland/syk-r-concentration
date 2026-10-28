# The deformed block factor and its source filtration

Date: 2026-10-28. Status: the exact degree-one factor, its polynomial kernel at a positive deformation value, and the source filtration below are proved; independent review pending. They do not decide the actual intermediate blocks at $\tau=p+1$. No finite parameter enumeration or numerical rank calculation is used.

The actual deformation has a new uniform singular value

$$
\boxed{\tau_*=\frac{(p-1)^2}{p+1}.}
\tag{1}
$$

Its degree-one block vanishes there, and this lifts to an explicit polynomial kernel of the full parameter matrix. The value lies strictly below the actual primitive value $p+1$; for $p>3$ it lies above the complete-function seed $\tau=1$. Thus nonsingularity along the entire positive interval $\tau>1$ is unavailable as a deformation argument. A source filtration gives an exact finite expansion of every block, but a compatible target filtration or a sign theorem for the remaining block determinants is still missing.

## The inner string decomposition

Use the notation and conventions of [gaudin-grassmannian-operator.md](gaudin-grassmannian-operator.md). In particular,

$$
N=3p-1,\qquad p\ge2,\qquad
T_N=\mathbb C[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2),
$$

and $P_s=\ker(f:T_s\to T_{s-1})$. The pairing makes the subset basis orthonormal, $L^*=f$, and $\star z_I=z_{I^c}$. Put

$$
W_a=\sum_i a_i z_i,\qquad
\mathcal P_\tau=\sum_{j=0}^{p}
\frac{(-1)^j}{j!(\tau)_j}L^jf^j\bigm|_{T_p},\qquad
h_\tau=\mathcal P_\tau W_a^p,
$$

$$
A_\tau\beta=\pi_p\star(h_\tau\beta),
\qquad \beta\in T_{p-1}.
\tag{2}
$$

The outer $\pi_p$ is always the primitive projector for the fixed Boolean dimension $N$. Only $\mathcal P_\tau$ changes. In general $h_\tau$ is not primitive.

Write the unique Boolean string decomposition as

$$
W_a^p=\sum_{r=0}^{p}L^r w_r,
\qquad w_r\in R\otimes P_{p-r},
\qquad R=\mathbb C[a_1,\ldots,a_N].
\tag{3}
$$

Every $w_r$ has parameter degree $p$, and $w_0=h=\pi_pW_a^p$. The scalar of $\mathcal P_\tau$ on the $r$-th string is

$$
\boxed{
\mathcal P_\tau(L^rw_r)=\phi_r(\tau)L^rw_r,\qquad
\phi_r(\tau)=\frac{(\tau-p-r)_r}{(\tau)_r}.}
\tag{4}
$$

Indeed, $f^jL^rw_r=r^{\underline j}(p+r)_jL^{r-j}w_r$, so the scalar is the finite sum

$$
\sum_{j=0}^{r}\frac{(-r)_j(p+r)_j}{j!(\tau)_j}
=\frac{(\tau-p-r)_r}{(\tau)_r}.
\tag{5}
$$

For example, average the binomial identity $\sum_j(-r)_jx^j/j!=(1-x)^r$ against the beta density with parameters $p+r$ and $\tau-p-r$, initially for real $\tau>p+r$. The beta integral gives the ratio in (5); rational continuation proves the identity generally. The case $r=0$ is the constant $1$.

At $\tau=p+1$, all $\phi_r$ with $r>0$ vanish. The first components needed below are

$$
\phi_0=1,\qquad
\phi_1=1-\frac{p+1}{\tau},\qquad
w_1=\frac1{p+1}\pi_{p-1}fW_a^p.
\tag{6}
$$

The last identity follows by applying $\pi_{p-1}f$ to (3): all terms except $r=1$ are killed, and $fLw_1=(p+1)w_1$.

## Exact source filtration

Define the actual channel map

$$
A^{(r)}\beta=\pi_p\star\bigl((L^rw_r)\beta\bigr).
\tag{7}
$$

Then $A_\tau=\sum_r\phi_r(\tau)A^{(r)}$, with $A^{(0)}=A_{p+1}$. These maps retain the Boolean product, literal complement, and outer projection.

**Source-filtration lemma.** On the source channel $L^{p-1-s}P_s$, the map $A^{(r)}$ vanishes whenever $r>s$.

For the proof, pair with $u\in P_p$. The Boolean Frobenius pairing is $\langle\star(xy),u\rangle=[z_1\cdots z_N]xyu$. For $\beta=L^{p-1-s}v_s$ it gives

$$
\langle A^{(r)}\beta,u\rangle
=[z_1\cdots z_N]\,
L^{p-1+r-s}w_rv_su.
\tag{8}
$$

The primitive degree-$p$ string has length $N-2p=p-1$, so $L^pu=0$. When $r>s$, the exponent in (8) is at least $p$, and the expression vanishes. Nondegeneracy on $P_p$ proves the lemma. This is an exact product identity.

In particular $A^{(p)}=0$ on the entire source. Although the literal inner sum in (2) uses $(\tau)_p$, the full map has the improved common denominator $(\tau)_{p-1}$.

For its graded version, let

$$
\mathcal C=R/(e_1,\ldots,e_N),\qquad
K_t(\tau):
(\mathcal C\otimes T_{p-1})^{S_N}_t
\longrightarrow
(\mathcal C\otimes P_p)^{S_N}_{t+p}
\tag{9}
$$

be the actual constant block in the free covariant bases of [gaudin-covariant-shift.md](gaudin-covariant-shift.md). The Boolean source splitting is equivariant and has parameter degree zero.

The covariant module of $P_s$ has no terms below parameter degree $s$. Its Hilbert numerator is

$$
\begin{bmatrix}N\\s\end{bmatrix}_q
-
\begin{bmatrix}N\\s-1\end{bmatrix}_q.
\tag{10}
$$

For $s\ge1$ and degree below $s$, both rectangles count the same partitions; at degree $s$ their first difference is the column of height $s$. Their widths impose no restriction in these degrees because $N\ge2s$. Multiplying by the symmetric-invariant denominator introduces no lower term. The assertion for $s=0$ is immediate.

Thus a degree-$t$ source covariant has only channels $s\le t$. Combining this with (8) yields

$$
\boxed{
K_t(\tau)=
\sum_{r=0}^{d_t}\phi_r(\tau)B_{r,t},
\qquad
d_t=\min(t,p-1),\qquad
B_{0,t}=K_t(p+1).}
\tag{11}
$$

Here $B_{r,t}$ is induced by the literal map (7), in fixed bases independent of $\tau$; it kills the direct sum of source channels with $s<r$.

The entries of $(\tau)_{d_t}K_t(\tau)$ are polynomials of degree at most $d_t$. If $m_t$ is the block dimension, then

$$
\det K_t(\tau)=
\frac{F_t(\tau)}{(\tau)_{d_t}^{m_t}},
\qquad
\deg F_t\le d_tm_t.
\tag{12}
$$

Cancellation may lower the numerator and denominator. This does not assert that $F_t$ is nonzero. Nor does the source support establish triangularity: the channel images have not been placed in a corresponding target flag.

## The exact degree-zero and degree-one map

Use the polynomial source covariants

$$
\beta_0=\sum_{|J|=p-1}z_J=\frac{L^{p-1}}{(p-1)!},\qquad
\beta_1=\sum_{|J|=p-1}\left(\sum_{i\in J}a_i\right)z_J
=\frac{W_aL^{p-2}}{(p-2)!}.
\tag{13}
$$

Write $e_1=\sum_i a_i$ and

$$
\Gamma_1=
\pi_p\left(\sum_{|I|=p}H_{p+1}(a_I)z_I\right),
\qquad h=\pi_pW_a^p,
\tag{14}
$$

where $H_d$ is the complete symmetric function. The actual identities before passing to coinvariants are

$$
\boxed{A_\tau\beta_0=(-1)^p h,}
\tag{15}
$$

$$
\boxed{
\begin{aligned}
A_\tau\beta_1={}&
(-1)^{p+1}p!
\left(p+1-\frac{(p-1)^2}{\tau}\right)\Gamma_1\\
&+(-1)^p
\left(p+1-\frac{p(p-1)}{\tau}\right)e_1h.
\end{aligned}}
\tag{16}
$$

Thus the degree-zero block is independent of the inner deformation. In the target normalization $\gamma_0=[\Pi_pH_p(S_p)]=[h/p!]$ and $\gamma_1=[\Gamma_1]$, the two actual constant blocks are

$$
\boxed{
K_0(\tau)=(-1)^pp!,\qquad
K_1(\tau)=
(-1)^{p+1}p!\,
\frac{(p+1)\tau-(p-1)^2}{\tau}.}
\tag{17}
$$

At $\tau=p+1$, these specialize to [gaudin-grassmannian-operator.md, equation (18)](gaudin-grassmannian-operator.md).

To derive them without dropping nonprimitive inner components, use the primitive string identity

$$
\star(L^jv_s)
=(-1)^s\frac{j!}{(N-2s-j)!}L^{N-2s-j}v_s
\qquad(v_s\in P_s).
\tag{18}
$$

After multiplying (3) by $\beta_0$, the outer projector kills every $r>0$ term in (18), proving (15). For $\beta_1$, put $f_a=\sum_i a_i f_i$, $N_a=\sum_i a_iN_i$, and $H_a=e_1-2N_a$, where $N_i$ is the Boolean occupation operator. The relations $\star W_a=f_a\star$, $[f_a,L]=H_a$, and $[H_a,L]=-2W_a$ give

$$
f_aL^j=L^jf_a+jL^{j-1}H_a-j(j-1)L^{j-2}W_a.
\tag{19}
$$

Using (18)--(19) on each inner string, the outer projector retains only $r=0,1$. Including their factorials gives

$$
A_\tau\beta_1
=(-1)^p\pi_p\left(
H_ah+(p-1)\phi_1(\tau)W_aw_1
\right).
\tag{20}
$$

In particular, (18) has not been applied directly to the generally nonprimitive vector $h_\tau$.

Use the primitive test vector and polynomials

$$
u=\prod_{i=1}^{p}(z_i-z_{p+i}),\qquad
\Delta=\prod_{i=1}^{p}(a_i-a_{p+i}),\qquad
S=\sum_{i=1}^{2p}a_i.
\tag{21}
$$

The frozen Grassmannian note proves the pairings

$$
\begin{aligned}
\langle h,u\rangle&=p!\Delta,&
\langle\Gamma_1,u\rangle&=\Delta S,\\
\langle N_ah,u\rangle
&=\frac{p\,p!}{p+1}\Delta(2S-e_1),&
\langle W_a^p,Lf_au\rangle
&=p!\Delta\bigl(pe_1-(p-1)S\bigr).
\end{aligned}
\tag{22}
$$

Since $f_au$ is primitive of degree $p-1$, equation (6) implies

$$
\langle W_aw_1,u\rangle
=\frac1{p+1}\langle W_a^p,Lf_au\rangle
=\frac{p!}{p+1}\Delta\bigl(pe_1-(p-1)S\bigr).
\tag{23}
$$

Substitution into (20) gives

$$
\begin{aligned}
\langle A_\tau\beta_1,u\rangle
={}&(-1)^pp!\Delta
\left[
\left(p+1-\frac{p(p-1)}{\tau}\right)e_1
\right.\\
&\left.\hspace{36mm}
-\left(p+1-\frac{(p-1)^2}{\tau}\right)S
\right].
\end{aligned}
\tag{24}
$$

The free-covariant shift gives $\dim\operatorname{Cov}(P_p)_{p+1}=2$. The covariants $\Gamma_1,e_1h$ form a basis: their pairings in (22) are independent because $p-1$ variables are unused in (21). Hence (24) proves the full vector identity (16). Passing to coinvariants removes $e_1h$ and gives (17).

## A polynomial kernel at the new singular value

At $\tau=\tau_*$, the $\Gamma_1$ coefficient in (16) is zero, and the remaining coefficient is $(-1)^{p+1}(p+1)/(p-1)$. Together with (15), this proves

$$
\boxed{
A_{\tau_*}(a)\left(
\beta_1(a)+\frac{p+1}{p-1}e_1(a)\beta_0
\right)=0.}
\tag{25}
$$

The vector in parentheses is not the zero polynomial covariant: already on $e_1=0$ its selected-subset sums are not all zero. Therefore

$$
\boxed{\det A_{\tau_*}(a)\equiv0.}
\tag{26}
$$

This is a kernel identity for the actual matrix with its fixed outer projector, rather than only a coinvariant rank inference. The root satisfies

$$
p+1-\tau_*=\frac{4p}{p+1}>0,\qquad
\tau_*-1=\frac{p(p-3)}{p+1}.
\tag{27}
$$

For $p>3$ it is consequently an interior singular point between the complete-function coefficient and the actual coefficient. Its existence does not imply a singularity at $\tau=p+1$.

## The known determinant factors

Let $T=2p(p-1)$ be the top source degree. The inherited top factor in [gaudin-hook-boundary.md, equation (1)](gaudin-hook-boundary.md), with its current endpoint basis, is

$$
K_T(\tau)=
\frac{(-1)^pp!}{p}\,
\frac{\tau-1}{\tau+p-2}.
\tag{28}
$$

Choose the bases in degrees $0,1$ as in (17), that top basis, and any fixed bases elsewhere. Define $D_{\mathrm{mid}}(\tau)=\prod_{t=2}^{T-1}\det K_t(\tau)$. Then

$$
\boxed{
\det K(\tau)
=\frac{(-1)^{p+1}(p!)^3}{p}\,
\frac{(p+1)\tau-(p-1)^2}{\tau}\,
\frac{\tau-1}{\tau+p-2}\,
D_{\mathrm{mid}}(\tau).}
\tag{29}
$$

Changing the fixed bases changes only the nonzero constant multiplier. In the full parameter matrix, the same rational factor multiplies the fixed Vandermonde power and basis constant from the covariant-shift note.

Both explicit factors in (29) are nonzero at $\tau=p+1$. The actual determinant question is therefore exactly whether $D_{\mathrm{mid}}(p+1)\ne0$. In the inherited singular unprojected limit $\tau\to\infty$, the factors (17) and (28) are nonzero; at least one remaining intermediate block loses rank in that limit. Neither endpoint supplies a nonzero full determinant from which continuation could begin.

## Geometric meaning and remaining gap

The exact correspondence in [gaudin-grassmannian-operator.md, equations (11)--(16)](gaudin-grassmannian-operator.md) deforms by replacing its inserted class with

$$
\eta_{h_\tau}
=\sum_{j=0}^{p}
\frac{(-1)^j}{j!(\tau)_j}
\mathsf L^j\mathsf f^j\bigl(p!c_p(S_p)\bigr).
\tag{30}
$$

The vertical Euler factors, disjoint-incidence pushforward, Hermitian orthogonal-complement pullback, and outer $\Pi_p$ remain unchanged. Equations (7)--(11) describe how the inner components meet the source filtration; they do not remove those operations.

For $p>3$, every coefficient of the hook expansion from [gaudin-hook-coefficient.md](gaudin-hook-coefficient.md) is strictly positive at $\tau_*>1$. Equation (25) is thus a uniform obstruction to using strict positivity of the hook coefficients as a full-rank criterion for this operator.

The missing assertion must control the actual matrices $B_{r,t}$ in (11), for example through a common target filtration and computable diagonal maps, or through a pairing that constrains the zeros of their determinants. The source filtration alone gives neither. Equation (12) is a degree bound, not a real-rootedness, interlacing, or nonvanishing theorem. The new factor and kernel locate a failure of the deformation; they do not decide the critical determinant or RC.
