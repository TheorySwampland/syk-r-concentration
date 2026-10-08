# Odd Gaussian Pfaffian coefficients have forced exterior factors

Date: 2026-10-06. This is an exact reduction of a proposed coefficient family, with no numerical rank probe, sweep, or replay. The Markdown style skill is applied. All earlier sources remain unchanged.

## Result

Let $q\geq3$ be odd, let $V$ have dimension $N\geq q$, and fix an odd number of auxiliary indices $A$. For any complex skew-symmetric matrix $K$ on $A\sqcup[N]$, form the actual exterior coefficient

$$
C_q(K)=\sum_{|J|=q}\operatorname{Pf}K_{A\sqcup J}\,e_J,
\tag{1}
$$

where auxiliary indices precede physical indices, and every subset inherits that order. There is no assumption that the auxiliary principal block is invertible.

Put $r=\dim\ker K_A$. Then $r$ is odd. There are linear forms $L_1,\ldots,L_r\in V$, a two-form $\omega_{\mathrm{eff}}\in\Lambda^2V$, and a nonzero scalar $\gamma$ such that

$$
\boxed{
C_q(K)=
\begin{cases}
\displaystyle\gamma\,L_1\cdots L_r\,
\frac{\omega_{\mathrm{eff}}^{(q-r)/2}}{((q-r)/2)!},&r\leq q,\\[6pt]
0,&r>q.
\end{cases}}
\tag{2}
$$

If the $L_i$ are dependent, the whole expression is zero. Otherwise every nonzero $C_q(K)$ has an odd decomposable prefactor and, in particular, a nonzero linear factor. The proof below covers all singular auxiliary blocks directly.

This class includes arbitrary fixed auxiliary Pfaffian-minor prescriptions of the form (1). It also includes taking a fixed auxiliary occupation coefficient of a finite fermionic quadratic exponential. The reduction does not apply to arbitrary sums of different prescriptions as a single Gaussian; Section 5 gives a separate obstruction for small sums.

## Exterior Gaussian identity

For exterior generators $y_1,\ldots,y_s$ and a skew matrix $M$, write

$$
\Omega_M=\frac12\sum_{i,j}M_{ij}y_i y_j
=\sum_{i<j}M_{ij}y_i y_j.
$$

Expanding the finite exterior exponential gives

$$
\exp(\Omega_M)=\sum_{I\text{ even}}\operatorname{Pf}(M_I)y_I.
\tag{3}
$$

Indeed, the degree-$2k$ term chooses a partition of its indices into $k$ pairs; the factor $k!$ from ordering the even pair factors cancels the exponential denominator, and exterior reordering gives exactly the Pfaffian sign. Thus, if $a_A$ is the ordered auxiliary volume, the complete physical generating function

$$
G_K=[a_A]\exp(\Omega_K)
\tag{4}
$$

has degree-$q$ part equal to (1). Here $[a_A]$ means the coefficient after moving the auxiliary volume to the left. This is an algebraic coefficient operation; no analytic integration is used.

Choose an auxiliary basis splitting its alternating form into a nondegenerate block and its radical. In this basis, with generators ordered as $b_1,\ldots,b_{2s},a_1,\ldots,a_r,e_1,\ldots,e_N$, the full matrix is

$$
K=\begin{pmatrix}
B&0&P\\
0&0&D\\
-P^{\mathsf T}&-D^{\mathsf T}&H
\end{pmatrix},
\qquad B^{\mathsf T}=-B,\quad \det B\neq0.
\tag{5}
$$

The auxiliary basis change only multiplies (4) by a nonzero determinant factor. Empty $B$ is allowed, with $\operatorname{Pf}B=1$ and zero Schur correction. Put

$$
L_\mu=\sum_iD_{\mu i}e_i,
\qquad
H_{\mathrm{eff}}=H+P^{\mathsf T}B^{-1}P,
\qquad
\omega_{\mathrm{eff}}=\frac12\sum_{i,j}(H_{\mathrm{eff}})_{ij}e_i e_j.
\tag{6}
$$

The plus sign in $H_{\mathrm{eff}}$ is essential. For any skew $H'$ and rectangular $P'$, the determinant-one congruence

$$
\begin{pmatrix}I&0\\(P')^{\mathsf T}B^{-1}&I\end{pmatrix}
\begin{pmatrix}B&P'\\-(P')^{\mathsf T}&H'\end{pmatrix}
\begin{pmatrix}I&-B^{-1}P'\\0&I\end{pmatrix}
=\begin{pmatrix}B&0\\0&H'+(P')^{\mathsf T}B^{-1}P'\end{pmatrix}
\tag{7}
$$

gives the Pfaffian Schur identity. The congruence rule follows itself by applying a linear change of exterior generators to the top coefficient in (3). Applying (7) to every remaining even subset, then using (3), proves

$$
[b_1\cdots b_{2s}]\exp(\Omega_K)
=\operatorname{Pf}(B)
\exp\!\left(\sum_{\mu=1}^r a_\mu L_\mu+\omega_{\mathrm{eff}}\right).
\tag{8}
$$

There are no new radical-radical or radical-physical corrections: the radical columns of the eliminated coupling block are zero in (5).

The even elements $a_\mu L_\mu$ commute, and each squares to zero. Hence

$$
\exp\!\left(\sum_\mu a_\mu L_\mu\right)
=\prod_{\mu=1}^r(1+a_\mu L_\mu),
$$

and extracting all radical variables gives

$$
[a_1\cdots a_r]\prod_{\mu=1}^r(1+a_\mu L_\mu)
=(-1)^{r(r-1)/2}L_1\cdots L_r.
\tag{9}
$$

The sign counts the passages of each $L_\mu$ across later auxiliary generators. Equations (8)–(9) prove, in the adapted basis,

$$
G_K=(-1)^{r(r-1)/2}\operatorname{Pf}(B)
L_1\cdots L_r\exp(\omega_{\mathrm{eff}}).
\tag{10}
$$

Including the auxiliary determinant factor gives (2). Since $|A|$ is odd and the rank of a skew matrix is even, $r$ is necessarily odd and at least one. In particular, the proof never assumes that an odd auxiliary block has an inverse.

For completeness, the remaining possible vanishing is also explicit. If the $L_i$ are independent, let $U$ be their span and let $\bar\omega$ be the image of $\omega_{\mathrm{eff}}$ in $\Lambda^2(V/U)$. Multiplication by the volume $L_1\cdots L_r$ identifies exterior forms on a chosen complement with their image in $\Lambda V$. Therefore, for $r\leq q$, (2) is nonzero exactly when

$$
\operatorname{rank}\bar\omega\geq q-r.
\tag{11}
$$

This follows by putting the alternating form $\bar\omega$ into symplectic normal form: its $k$th exterior power is nonzero exactly when its rank is at least $2k$. Thus (2) handles $r>q$, dependent forced factors, and insufficient residual rank without a genericity assumption.

## A strictly positive Schur Pfaffian family

Take real parameters $0<x_1<\cdots<x_N$ and define

$$
C=\sum_{j_1<\cdots<j_q}
\left(\prod_{1\leq a<b\leq q}
\frac{x_{j_b}-x_{j_a}}{x_{j_b}+x_{j_a}}\right)e_{j_1}\cdots e_{j_q}.
\tag{12}
$$

Every displayed coefficient is strictly positive. Schur's Pfaffian evaluation, stated in [Okada, Proposition 2.2, equation (2.7)](https://arxiv.org/pdf/1706.01029), is

$$
\operatorname{Pf}\left(\frac{y_j-y_i}{y_j+y_i}\right)_{i,j=1}^{2h}
=\prod_{i<j}\frac{y_j-y_i}{y_j+y_i}.
\tag{13}
$$

Adjoin one auxiliary parameter $x_0=0$ preceding the physical parameters. Its matrix entries are $K_{0i}=1$, and every auxiliary factor on the right of (13) equals one. Consequently (12) is exactly the $A=\{0\}$ case of (1). Setting

$$
\ell=\sum_i e_i,
\qquad
\omega=\sum_{i<j}\frac{x_j-x_i}{x_j+x_i}e_i e_j,
\qquad k=\frac{q-1}{2},
$$

gives the exact identity

$$
\boxed{C=\ell\,\frac{\omega^k}{k!}.}
\tag{14}
$$

This follows also by extracting the auxiliary generator from $\exp(a_0\ell+\omega)$. All coefficients in (12) are nonzero, but $\ell C=0$. Thus strict positivity of this explicit Pfaffian coefficient family does not imply the required exterior ranks. No assertion is made here that its coefficient arrays satisfy every definition of total positivity or positive Grassmannian membership.

The reduction (2) is over $\mathbb C$ and needs no order or positivity. The positive real specialization (12) is an example inside that algebraic family, not a hypothesis of the factor theorem. Only the evaluation (13) is imported from the primary paper; the reduction and its cohomology consequences are proved here.

## Cohomology obstruction for one coefficient

For odd $C\in\Lambda^qV$, write

$$
H_C^p=\ker(C:\Lambda^pV\to\Lambda^{p+q}V)
\big/\operatorname{im}(C:\Lambda^{p-q}V\to\Lambda^pV).
$$

Suppose a nonzero coefficient (2) has independent forced factors spanning an $r$-plane $U$. Every member of the ideal $(U)=U\Lambda V$ annihilates $C$. There are no incoming boundaries in degrees $p<q$, so

$$
\boxed{
\dim H_C^p\geq\binom Np-\binom{N-r}p
\qquad(0\leq p<q).}
\tag{15}
$$

In particular $\dim H_C^1\geq r\geq1$. This proves failure of closed GCW whenever $N\geq q+3$, since then its lower endpoint $\lceil(N-q)/2\rceil$ is at least two. It also excludes every strong critical injection whose source degree lies between one and $q-1$: a nonzero linear-factor multiple can be extended to that source degree. These are quantitative versions of the already known linear-factor obstruction, not new positive RC cases.

## Small superposition and its border

A stronger first-boundary obstruction survives small sums even when the summands have no common factor. Let $N>q$, and suppose

$$
C=C_1+\cdots+C_R,\qquad R\leq q,
\tag{16}
$$

where each nonzero $C_i$ is a degree-$q$ coefficient of the family (1). The summands may use different skew matrices, auxiliary dimensions, and linear coordinate changes on $V$. Choose one nonzero factor $\ell_i$ from every nonzero summand, and let $U$ be their span, of dimension $r\leq R$. Then $C\in(U)$. The case $C=0$ already has full cohomology, so assume $C\neq0$.

For a complement $V=U\oplus W$ and a nonzero volume $\Omega_U\in\Lambda^rU$, the space

$$
Z_U=\Omega_U\Lambda^{q-r}W
\tag{17}
$$

consists of degree-$q$ cycles, since every term of $C$ has a factor in $U$. Its dimension is $\binom{N-r}{q-r}$. The entire boundary space in degree $q$ is the single line $\mathbb C C$. Therefore

$$
\dim H_C^q\geq\binom{N-r}{q-r}-1.
\tag{18}
$$

If $R\leq q-1$, monotonicity in $r$ yields the uniform bound

$$
\boxed{\dim H_C^q\geq\binom{N-R}{q-R}-1.}
\tag{19}
$$

Indeed $\binom{N-r}{q-r}=\binom{N-r}{N-q}$ decreases as $r$ increases. When $r=q$, the one-dimensional cycle space in (17) is nonboundary unless $C$ is proportional to $\Omega_U$. In that exceptional case, write $U=\langle u_1,\ldots,u_q\rangle$ and choose $w\notin U$. The form $u_1\cdots u_{q-1}w$ is a cycle independent of $C$, so again $H_C^q\neq0$. Together with (18) for $r<q$, this proves

$$
\boxed{H_C^q\neq0\quad\text{for every sum (16) with }R\leq q.}
\tag{20}
$$

These assertions persist on the border of the sum family. For fixed $R$, the condition that some $R$-plane $U$ satisfies $C\in(U)$ is Zariski closed: it is the projection of the closed incidence defined by the vanishing of the image of $C$ in $\Lambda^q(V/U)$ over the projective Grassmannian. If the factors initially span fewer than $R$ dimensions, enlarge their span. Hence every limit of sums (16) still lies in such an ideal, and the same proof of (19)–(20) applies. This argument does not interchange a chosen limit of factors with a coefficient limit.

At the first boundary $N=3q+1$, (19) gives $\dim H_C^q\geq2q+1$ for $R\leq q-1$, and (20) still gives a nonzero class for $R=q$. Closed GCW starts at degree $q+1$, so every such family fails it. The residue-zero Euler index here is

$$
1-\binom{3q+1}{q}+\binom{3q+1}{2q}-(3q+1)
=\frac{q}{q+1}\binom{3q+1}{q}-3q>0.
\tag{21}
$$

Thus this is a nonzero-index residue: degree-$q$ cohomology also violates the frozen RC placement, which in this residue permits degree $2q$. At least $q+1$ Gaussian summands are necessary for a successful first-boundary witness, even allowing border sums. This is only a necessary condition; no sufficiency for $q+1$ summands is claimed.

## Archive comparison and scope

The archive already contains an all-chart pure-spinor argument in [the Clifford coherent-orbit obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/primary-so3-clifford-coherent-obstruction.md), and a small-factor obstruction in [the symplectic Schur report](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md). The present contribution identifies the entire fixed-auxiliary Pfaffian-minor family (1) by a direct coefficient calculation, including singular auxiliary blocks; gives the positive coefficient family (12); and retains the scalar boundary when proving the small-superposition obstruction at degree $q$.

The [ballot Vandermonde report](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/ballot-vandermonde-frontier.md) already disproves a blanket total-positivity implication for its different determinant. The [symmetric-chain sign audit](symmetric-chain-sign.md) already exhibits an exterior six-cycle cancellation. Neither is used as a substitute for the explicit factorization here.

The conclusion is a restriction on candidate constructions. It proves no failure for generic odd forms, no new concentration range, and no impossibility for unrestricted sums of Pfaffian coefficients or for nonquadratic fermionic coefficient constructions.

## Provenance

The fixed-auxiliary block reduction and positive Schur Pfaffian specialization were derived by `/root/novel_bridge/width_literature`. The delegated contributor `/root/novel_bridge/width_literature/spinor_candidate` checked the archive overlap and supplied the small-superposition and border obstruction. These contributors are not independent reviewers. A separate source-bound audit is requested from `/root/novel_bridge/width_literature/septic_repair`, which did not contribute to this result.
