# Conic restriction and the retained compound obstruction

Date: 2026-10-28. Status: the restriction factorization, body syzygy splitting, and exact critical-kernel comparison below are proved. They do not yet give a quartic upper bound. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Keep the actual relative spin matrix and notation of [the relative compound theorem](spin-compound-relative-module.md): $h\ge2$, $q=2h+1$, $r=h+1$, $S=\mathbb C[x_+,x_0,x_-]$, $\Omega_g=\rho_h(gX)$, its Pfaffian vector $P_g$, the scalar algebra $A_g=S/(P_g)$, and the ordinary second-compound cokernel $Q_g$. Standard S degree one has physical degree two. The body forms are fixed.

## The actual restriction open

Let

$$
C=V(\Delta)\subset\mathbb P(S_1^*),\qquad
\Delta=x_0^2-x_+x_-,\qquad
[u:v]\longmapsto[u^2:uv:v^2].
\tag{1}
$$

Thus $C\cong\mathbb P^1$ and $\mathcal O_{\mathbb P^2}(1)|_C=\mathcal O_C(2)$. There is a nonempty Zariski-open set of relative changes g on which restriction induces an isomorphism

$$
\boxed{\operatorname{span}(P_{g,1},\ldots,P_{g,q})
\xrightarrow{\ \sim\ }H^0(C,\mathcal O_C(2h)).}
\tag{2}
$$

At $g=1$, the left side is the degree-h harmonic space for the body quadratic. The Fischer decomposition $S_h=\mathcal H_h\oplus\Delta S_{h-2}$ proves (2). Its determinant is a polynomial in g, proving the open assertion. This uses only the accepted actual Pfaffian harmonic identity; no Pfaffian coordinate is replaced independently.

On this open, there is an invertible constant matrix $A_g$ with

$$
P_g(u^2,uv,v^2)=A_g\,m_{2h}(u,v),\qquad
m_n=(u^n,u^{n-1}v,\ldots,v^n)^T.
\tag{3}
$$

The evaluation kernel is balanced:

$$
0\longrightarrow\mathcal O_C(-1)^{2h}
\longrightarrow\mathcal O_C^{2h+1}
\xrightarrow{P_g^T}\mathcal O_C(2h)
\longrightarrow0.
\tag{4}
$$

An explicit matrix for the kernel after the constant normalization in (3) is the $(2h+1)\times2h$ staircase $D(u,v)$ whose ith column is $v e_i-u e_{i+1}$. Its columns are independent at every projective point, and $m_{2h}^TD=0$. This proves (4) without a bundle-stability assumption.

## The matrix data retained by the conic

Normalize the skew matrix by the same actual constant change:

$$
\widehat\Omega_g=A_g^T\Omega_g A_g.
$$

Then its conic restriction has the exact factorization

$$
\boxed{\widehat\Omega_g(u^2,uv,v^2)
=D(u,v)J_gD(u,v)^T,\qquad
J_g\in\Lambda^2\mathbb C^{2h}\text{ nondegenerate and constant}.}
\tag{5}
$$

Indeed the left matrix kills $m_{2h}$, and its image is the bundle in (4). Factoring through D on the left and through $D^T$ on the right leaves an endomorphism of $\mathcal O_C(-1)^{2h}$, hence a constant matrix. Skew-symmetry makes it alternating. The actual matrix has rank $2h$ at every nonzero coefficient point, so $J_g$ is nondegenerate. In particular,

$$
\Lambda^2\widehat\Omega_g|_C
=(\Lambda^2D)(\Lambda^2J_g)(\Lambda^2D^T).
\tag{6}
$$

The matrix $J_g$ is determined by the actual relative spin plane. It is not permitted to vary over arbitrary alternating matrices in (5) while retaining conclusions about that plane. Balanced splitting by itself forgets $J_g$. Conversely, retaining the full factorization (5) retains the original linear matrix: restriction of a linear S form to C is injective, so its quadratic binary coefficients reconstruct it uniquely. The statement below about missing finite-length data concerns the quotient bundle, not this full matrix presentation.

## The exact body syzygy on the conic

Use the [full body presentation](spin-body-decomposition.md). In channel $(a,b)$ put

$$
s=r-a-b\ge0,\qquad
W_0=\operatorname{Sym}^bH,\qquad
W_1=\operatorname{Sym}^{b+2s+2}H.
$$

The common determinant twist is suppressed in this section; it does not affect the S maps. Let $R_{s,b}$ be the actual Cartan relation map and let $\mathcal K_{s,b}$ be its projective kernel:

$$
0\longrightarrow\mathcal K_{s,b}
\longrightarrow\mathcal O_{\mathbb P^2}(-s-1)\otimes W_1
\xrightarrow{R_{s,b}}\mathcal O_{\mathbb P^2}\otimes W_0
\longrightarrow0.
\tag{7}
$$

The arrow is surjective because its graded cokernel is the finite-length actual body module. Its restriction has the uniform splitting

$$
\boxed{\mathcal K_{s,b}|_C
\cong\mathcal O_C(-2s-b-3)^{2s+2}.}
\tag{8}
$$

Here is a direct proof retaining the map. Put $k=2s+2$ and $d=b+k$. At a null quadratic represented by $[u:v]$, the Cartan relation is, up to its fixed nonzero normalization, directional contraction of order k on binary forms of degree d. Its kernel consists of forms divisible by the annihilating linear form to power $b+1$, with arbitrary residual binary form of degree $k-1$. Before the input twist this is $\mathcal O_C(-b-1)\otimes\operatorname{Sym}^{k-1}H$. The input twist in (7) restricts to $\mathcal O_C(-k)$. This proves (8), including rank and degree.

Thus this restriction uses the full body relation channel, including every b, rather than treating the body as a scalar quotient.

## An exact comparison for the critical kernel

Retain the full actual extension proved in the relative note:

$$
T_g=A_g(-1),\qquad
0\longrightarrow T_g\longrightarrow Q_g\longrightarrow R_g\longrightarrow0,
\qquad
0\longrightarrow R_g\longrightarrow N_g\longrightarrow C_g\longrightarrow0,
\tag{9}
$$

where

$$
N_g=\ker[P_g^T:S(h)\otimes U^*\to S(2h)],
\qquad C_g=M_{1,g}(h-1).
$$

The symbol $C_g$ in (9) denotes this finite-length module, not the conic C. Both $Q_g$ and $R_g$ are zero in negative S degrees. The saturated module $N_g$ has

$$
(N_g)_d=H^0(\mathbb P^2,\widetilde N_g(d)),\qquad
\widetilde N_g|_C\cong\mathcal O_C(2h-1)^{2h}.
\tag{10}
$$

The first identity follows from its actual resolution
$0\to S(-1)\xrightarrow{P_g}S(h-1)\otimes U\to N_g\to0$
and the vanishing of $H^1(\mathbb P^2,\mathcal O(d))$. The second follows by twisting (4) by $\mathcal O_C(2h)$.

For the even body sector write $b=2j$; for its exterior-spectator sector write $b=2j+1$. Set $\epsilon=0$ or 1 accordingly. At total physical degree $q+3=2h+4$, the relative S degree in the body resolution is

$$
t=s+j+1.
\tag{11}
$$

The second body-resolution term has coefficient degree
$t-(s+b+2)=-j-\epsilon-1<0$.
Hence, for Q, R, and T in (9), there is no incoming boundary at this degree. Define the actual finite-dimensional space

$$
\boxed{
\mathcal Z_{g;s,b}=
\ker\!\left[
H^0\!\left(\mathbb P^2,
\widetilde N_g\otimes\mathcal K_{s,b}(t)\right)
\longrightarrow (C_g)_j\otimes W_1
\right].}
\tag{12}
$$

The arrow is the coefficientwise actual quotient $N_g\to C_g$ on the inclusion into $(N_g)_j\otimes W_1$. It is not a generic linear map. There is an exact sequence

$$
\boxed{
0\longrightarrow
\operatorname{Tor}_1^S(T_g,M_{a,b})_t
\longrightarrow
\operatorname{Tor}_1^S(Q_g,M_{a,b})_t
\longrightarrow\mathcal Z_{g;s,b}
\xrightarrow{\delta_{g;s,b}}
(T_g\otimes_S M_{a,b})_t.}
\tag{13}
$$

All exterior bottom shifts and the fixed Sp(E) multiplicity are added after this relative-S statement.

To prove (12)–(13), the degree-t first homology for R is exactly
$\ker[(R_g)_j\otimes W_1\to(R_g)_t\otimes W_0]$.
Embedding R into the saturated N identifies this kernel with (12), by (7) and (10). The long exact sequence for the first extension in (9) gives (13); its initial injection follows because the degree-t second body-resolution term tensored with R is zero. Explicitly, for $z\in\mathcal Z_{g;s,b}$ choose a coefficientwise lift to $(Q_g)_j\otimes W_1$. Its body-relation image lies in $(T_g)_t\otimes W_0$. Its class modulo the actual body relation on T is $\delta_{g;s,b}(z)$. This description retains every possible source lift and the complete connecting map.

The left term of (13), at the physical degree under discussion, is already classified by the relative scalar theorem. It is zero except in the even channel $(a,b)=(0,2)$, where it is the simultaneous harmonic space of the two quadrics. Thus (13) isolates the entire additional upper-bound obligation in the actual kernels of $\delta_{g;s,b}$ on (12).

## What balanced restriction does and does not bound

Combining (8), (10), and (11) gives

$$
\boxed{
\left(\widetilde N_g\otimes\mathcal K_{s,b}(t)\right)|_C
\cong
\begin{cases}
\mathcal O_C(2h-2)^{4h(s+1)},&b\text{ even},\\
\mathcal O_C(2h-3)^{4h(s+1)},&b\text{ odd}.
\end{cases}}
\tag{14}
$$

These are positive bundles for $h\ge2$. The splitting does not yield the hoped-for large-channel vanishing. Its normal layer of order n is obtained by subtracting $4n$ from the displayed line-bundle degree, because the conormal bundle of the conic is $\mathcal O_C(-4)$.

There is nevertheless an exact finite normal-layer bound. Write $\mathcal F=\widetilde N_g\otimes\mathcal K_{s,b}(t)$ and let $C^{[m]}$ be the subscheme cut out by $\mathcal I_C^m$. Then

$$
\boxed{
H^0(\mathbb P^2,\mathcal F)\longrightarrow
H^0(C^{[m]},\mathcal F|_{C^{[m]}})
\text{ is injective for }
m=\begin{cases}\lceil h/2\rceil,&b\text{ even},\\
\lfloor h/2\rfloor,&b\text{ odd}.
\end{cases}}
\tag{14a}
$$

Indeed after m layers the restriction of $\mathcal F(-2m)$ to C has negative degree. The same is true after every further twist by $-2$. The restriction sequence then identifies $H^0(\mathcal F(-2m))$ with all its further negative twists; these eventually have no sections, so it is zero. Summing the dimensions of the preceding normal layers gives

$$
\boxed{
h^0(\mathbb P^2,\mathcal F)\le
4h(s+1)\begin{cases}
\binom{h+1}{2},&b\text{ even},\\
\lfloor h^2/2\rfloor,&b\text{ odd}.
\end{cases}}
\tag{14b}
$$

This is an upper bound for an individual multiplicity space, not for the full exterior kernel: the large Sp(E) factor must still be retained. It controls the projective normal layers needed to reconstruct an ambient section, but does not impose the two actual module conditions in (12)–(13).

There is a precise reason to retain those conditions. The modules T and $C_g$ in (9) have finite length at the irrelevant origin. Therefore

$$
\widetilde Q_g=\widetilde R_g=\widetilde N_g
$$

on $\mathbb P^2$, and their quotient bundles agree on every formal normal neighborhood of C. The bundle alone cannot distinguish the known injected primitive two-form Tor classes or the actual higher-factor quotient $C_g$. A normal-jet argument based only on this quotient bundle forgets information already known to affect critical Tor. The full restricted matrix (5), together with its graded source/target lattices, retains that information and remains a possible route.

The concrete outstanding condition is therefore an estimate, over the actual relative g family, for

$$
\bigoplus_{a,b}
V_{\operatorname{Sp}(E)}(2^a,1^b)
\otimes\ker\delta_{g;s,b}\big|_{\mathcal Z_{g;s,b}}.
\tag{15}
$$

Neither the balanced RNC restriction nor the positive line-bundle splitting proves that these kernels vanish. No connecting map in (13) has been discarded. A uniform bound for (15), together with the known primitive two-form contribution and canonical source, would give the requested full upper bound; it is not established here.

No finite physical instance, numerical rank calculation, independent re-review, incidence calculation, RESULT edit, or commit was used.
