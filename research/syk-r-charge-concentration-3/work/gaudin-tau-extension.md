# Dimension extension of the exact tau deformation

Date: 2026-10-28. Status: the geometric compression formula, full-operator dimensional reduction, and positivity classification below are proved; independent review is pending. They do not prove or disprove nondegeneracy at the actual parameter.

The unit [entry](../ENTRY.md) was reread in full. The preceding geometric notes remain frozen. This note studies the literal deformation from [gaudin-hook-coefficient.md](gaudin-hook-coefficient.md), keeping its multiplication, complement, and outer primitive projector. No finite parameter enumeration, numerical rank calculation, or result-record edit is used.

## Exact deformation and inner spectrum

Let $p\ge2$, $N=3p-1$, and give the Boolean ring

$$
T_N=\mathbb R[z_1,\ldots,z_N]/(z_i^2)
$$

its orthonormal squarefree basis. Write $L_N=\sum_i z_i$, let $f_N=L_N^*$, and let $P_k(T_N)=\ker(f_N|(T_N)_k)$. Put

$$
\mathsf P_\tau=
\sum_{j=0}^{p}
\frac{(-1)^j}{j!(\tau)_j}L_N^jf_N^j,
\qquad
W_a=\sum_{i=1}^Na_i z_i,
\qquad h_\tau=\mathsf P_\tau W_a^p.
\tag{1}
$$

The parameter changes the inner operator only. The map under study is always

$$
A_\tau\beta=\pi_p^{(N)}\star_N(h_\tau\beta),
\qquad\beta\in(T_N)_{p-1},
\tag{2}
$$

where $\pi_p^{(N)}$ is the actual dimension-$N$ primitive projector. At $\tau=p+1$, the inner operator in (1) is also $\pi_p^{(N)}$.

Use the exact inner-string calculation in [the tau block note](gaudin-tau-block.md): on the orthogonal decomposition

$$
(T_N)_p=\bigoplus_{r=0}^{p}L_N^rP_{p-r}(T_N),
\tag{3}
$$

the eigenvalue of (1) is

$$
\boxed{
\phi_r(\tau)
=\frac{(\tau-p-r)_r}{(\tau)_r}
=\prod_{i=1}^{r}\frac{\tau-p-i}{\tau+i-1}.}
\tag{4}
$$

The value at $r=0$ is one. Formula (4) concerns the inner operator; it does not diagonalize the square matrices of (2).

## Adding zero-weight projective-line factors

Let $s\ge0$ be an integer, put $M=N+s$, and embed $T_N$ into $T_M$ by adding $s$ new variables but using none of them. Write

$$
\iota_s:T_N\hookrightarrow T_M,\qquad
R_s:T_M\longrightarrow T_N,
\qquad R_s(z_{N+1})=\cdots=R_s(z_M)=0.
\tag{5}
$$

In the squarefree metrics, $R_s=\iota_s^*$. The true primitive projector in degree $p$ of $T_M$ is

$$
\pi_p^{(M)}
=\sum_{j=0}^{p}
\frac{(-1)^j}{j!(M-2p+2)_j}L_M^jf_M^j.
\tag{6}
$$

Because no new variable occurs in $\iota_s v$, one has $f_M^j\iota_s v=\iota_s f_N^jv$. Restricting $L_M^j$ back to the old variables leaves $L_N^j$. Thus

$$
\boxed{
\mathsf P_{p+1+s}=R_s\pi_p^{(N+s)}\iota_s.}
\tag{7}
$$

This is a compression of an actual orthogonal projector. In particular,

$$
0\le\mathsf P_{p+1+s}\le I.
\tag{8}
$$

Equation (7) holds on all of $(T_N)_p$, before introducing parameter polynomials or imposing coinvariant relations. It is an identity for every $p$ and every nonnegative integer $s$, not a sequence of finite-instance checks.

Geometrically let

$$
q_s:X_M=(\mathbb P^1)^M\longrightarrow
X_N=(\mathbb P^1)^N
$$

forget the last $s$ factors, with every factor equipped with the area-one product metric from [the geometric Lefschetz note](gaudin-geometric-lefschetz.md). Then $\iota_s=q_s^*$, while $R_s$ is pullback along a section fixing points in the new factors. The larger primitive coefficient is

$$
\widehat h_s=
\pi_p^{(M)}\left(\sum_{i=1}^Na_i z_i\right)^p,
\qquad
R_s\widehat h_s=h_{p+1+s}.
\tag{9}
$$

Thus the integer deformation really comes from the same weighted class with $s$ additional zero weights.

For real old weights, the larger projected class can also be obtained from a genuine Kähler class. Choose $c>0$ with $a_i+c>0$ for every old index, and replace the weighted class by

$$
\sum_{i=1}^{N}(a_i+c)z_i+c\sum_{i=N+1}^{M}z_i
=\sum_{i=1}^{N}a_i z_i+cL_M.
$$

Its $p$th power has the same primitive projection, because every additional term is divisible by $L_M$. Thus the zero weights are not the essential limitation of this model. The unresolved issue is what the primitive projection and subsequent dimensional reduction do to the full multiplier.

## Dimensional reduction of the full operator

The geometric realization also retains the product and the two outer operations. Let $q_{s*}:T_M\to T_N$ be integration over the new projective-line factors; it extracts the coefficient of $z_{N+1}\cdots z_M$. On every squarefree monomial,

$$
\boxed{q_{s*}\star_M=\star_NR_s.}
\tag{10}
$$

Indeed the complement contains all new variables exactly when the original monomial contains none. This proves (10) including its normalization; all cohomology degrees are even, so no extra permutation sign occurs.

Multiplying (9) by $q_s^*\beta$, using that $R_s$ is a ring map, and then applying (10) gives

$$
\boxed{
A_{p+1+s}\beta
=\pi_p^{(N)}q_{s*}\star_{N+s}
\bigl(\widehat h_s\,q_s^*\beta\bigr).}
\tag{11}
$$

Both primitive operations are visible in (11): the genuine larger-dimensional projection defining $\widehat h_s$, and the original dimension-$N$ projection outside the pushforward. Intermediate Boolean degrees are $2p-1$ before $\star_{N+s}$, $p+s$ after it, and $p$ after $q_{s*}$.

The same identity holds coefficientwise over the old parameter ring and after its old coinvariant specialization. No new parameter invariant ring is substituted: the additional weights are literally zero, and all parameter classes remain those of the original $N$ variables.

## Exact positivity locus

Restrict to real $\tau>0$, so none of the denominators in (4) vanishes. Every summand of (3) is nonzero. Formula (4) therefore classifies positivity without estimating any matrix.

**Proposition.** On all of $(T_N)_p$,

$$
\boxed{
\mathsf P_\tau\ge0
\quad\Longleftrightarrow\quad
\tau\in\{p+1,p+2,\ldots,2p-1\}\cup[2p,\infty).}
\tag{12}
$$

To prove this, if $0<\tau<p+1$, then $\phi_1(\tau)<0$. If $p+j<\tau<p+j+1$ with $1\le j\le p-1$, then $\phi_j>0$ but $\phi_{j+1}<0$. At an integer $\tau=p+j$, $1\le j\le p$, the eigenvalues with $r<j$ are positive and those with $r\ge j$ are zero. Finally all numerators are nonnegative when $\tau\ge2p$. These cases exhaust the positive real axis.

The last string $L_N^pP_0$ is invisible to (2): multiplication by $L_N^p$ kills every target primitive vector when the map is tested in the top pairing. More precisely, [the tau spectral note](gaudin-tau-spectral.md) proves that

$$
\Phi:(T_N)_p\longrightarrow
\operatorname{Hom}((T_N)_{p-1},P_p),
\qquad
\Phi(v)(\beta)=\pi_p^{(N)}\star_N(v\beta)
$$

has kernel exactly $\mathbb R L_N^p$. On the visible coefficient space

$$
E_{\mathrm{vis}}=
\bigoplus_{r=0}^{p-1}L_N^rP_{p-r}(T_N),
\tag{13}
$$

the corresponding positivity locus is therefore

$$
\boxed{
\mathsf P_\tau|_{E_{\mathrm{vis}}}\ge0
\quad\Longleftrightarrow\quad
\tau\in\{p+1,\ldots,2p-2\}\cup[2p-1,\infty).}
\tag{14}
$$

For $p=2$ the discrete set in (14) is empty. For every $p\ge3$, the actual value $\tau=p+1$ is isolated in this positivity locus.

The potentially negative channels are also present after coinvariant specialization of the actual coefficient. Write the specialized coefficient as

$$
h_\tau=\sum_{r=0}^{p-1}\phi_r(\tau)\,v_r,
\qquad v_r\in\mathcal C_p\otimes L_N^rP_{p-r}.
\tag{15}
$$

The scalar string vanished because its coefficient is a positive-degree symmetric invariant. Every $v_r$ in (15) is nonzero. Indeed the [exact hook formula](gaudin-hook-coefficient.md#hook-formula), after multiplication by $(\tau)_{p-1}$, has coefficients proportional to $(\tau-1)_k$, $0\le k\le p-1$, on the $p$ distinct hook Schur classes $s_{(p-k,1^k)}(S_p)$. These classes are independent in $H^{2p}(\operatorname{Gr}(p,N))$: all their diagrams fit the $p\times(2p-1)$ rectangle. The coefficient polynomials have distinct degrees, so the specialized family spans a $p$-dimensional space. If any of the $p$ summands $v_r$ were zero, (15) would span at most $p-1$ dimensions, a contradiction.

Choose any positive inner product on $\mathcal C_p$ and the Boolean metric on the second factor. The vectors $v_r$ are orthogonal because their second factors lie in distinct orthogonal strings. Thus (14) also describes the restriction to the actual $p$-dimensional coefficient-deformation span. It is not an artifact of unused abstract strings.

## The tangent at the actual value

For $r\ge1$, differentiating (4) at the actual parameter gives

$$
\boxed{
\phi_r'(p+1)
=\frac{(-1)^{r-1}(r-1)!}{(p+1)_r}.}
\tag{16}
$$

In particular, when $p\ge3$, the visible $r=1$ and $r=2$ tangent directions have opposite signs. The same is true on the specialized coefficient span in (15), where both channels are nonzero. Hence this exact real-$\tau$ family cannot move continuously from the actual projector toward the unprojected endpoint while remaining a positive inner compression. The integer extensions (7) are positive, but the intervening parameters are not generally positive.

This is a limitation on a proposed positive deformation argument. It is not a singularity criterion for $A_\tau$: the transformation $\Phi$ involves multiplication, star, and projection and is not a congruence that preserves positive definiteness or matrix rank. Conversely, the larger-dimensional primitive class in (9) is not a positive Lefschetz multiplier merely because its defining projector is positive.

## Remaining full-map gap

Equation (11) gives a genuine geometric realization of the integer deformation, retaining the exact operations. Equations (12)--(16) show precisely where positivity of its inner projector can and cannot persist. Neither result supplies a positive pairing for the full operator.

The complementary [tau block note](gaudin-tau-block.md) gives an exact degree-one block factor and a polynomial kernel at its non-actual root. The [tau spectral note](gaudin-tau-spectral.md) gives a full-operator tensor recurrence; it does not diagonalize the square coinvariant blocks. A proof that those blocks are nonsingular at $\tau=p+1$, or an explicit actual kernel, is still required. Positive hook coefficients, positive integer compressions, and equal shifted dimensions do not settle that rank question.
