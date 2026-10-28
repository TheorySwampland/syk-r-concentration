# The finite boundary pairing and its metric obstruction

Date: 2026-10-28. Status: the finite Grassmannian interpretation, induced Poincaré--Fock pairing, and metric obstruction below are proved; independent review pending. They do not determine the sign or nonvanishing of the actual boundary scalar.

At the first admissibility boundary, the source and output are represented by different Fock hyperplanes with orthogonal normal vectors. The actual adjoint primitive projection removes $q_p=h_p[2X]$, whereas finite-variable evaluation removes $e_p$. Consequently the boundary scalar is a mixed pairing, and no positive Hermitian change of metric can make $e_p$ the Riesz representative of the given evaluation functional. This obstructs that specific diagonal Hodge reduction; it does not exclude every possible geometric argument.

## The two finite boundary operations

Fix $p\ge2$, $N=3p-1$, and $r=p-1$. Write $H=\Lambda_p$ for the stable symmetric functions of homogeneous degree $p$, and

$$
\mathcal G_k=
\mathbb C[x_1,\ldots,x_k]^{S_k}/
(h_{N-k+1},\ldots,h_N).
$$

All cohomology gradings are complex codimension gradings. Retain the selected-root convention of [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md): $\int_k$ extracts the top Schur class with coefficient one, and

$$
\widehat{\int}_k=(-1)^{\binom{k}{2}}\int_k.
\tag{1}
$$

In degree $p$, no complete-function relation has appeared in $\mathcal G_p$, and evaluation in $p$ variables identifies $\mathcal G_p^p$ with $H$. The exact screening adjoint and primitive projector from [gaudin-screening-projection.md](gaudin-screening-projection.md) become

$$
D(P)=P[1],\qquad q=q_p=h_p[2X],\qquad D(q)=p+1,
$$

$$
\boxed{\pi_p^\dagger P=P-\frac{P[1]}{p+1}q.}
\tag{2}
$$

Here $P[1]$ is the one-letter specialization $p_m\mapsto1$ for every power sum. It does not substitute $1$ for every selected variable.

The output of the rectangle operator is evaluated in $r=p-1$ variables. Its complete-function relations also have not appeared in degree $p$, so

$$
\operatorname{ev}_r:H\longrightarrow\mathcal G_r^p,
\qquad
\boxed{\ker\operatorname{ev}_r=\mathbb C e,\quad e=e_p.}
\tag{3}
$$

Among partitions of size $p$, the only one with more than $p-1$ rows is $(1^p)$. The map (3) and the functional $D$ in (2) are different finite operations.

## Geometric identification of the two vectors

Let $G_p=\operatorname{Gr}(p,\mathbb C^N)$ with tautological bundle $S_p$. In the selected-root convention, $e=c_p(S_p)$.

Fix a line $\ell\subset\mathbb C^N$. The locus of $p$-planes containing it gives

$$
\iota:\operatorname{Gr}(p-1,\mathbb C^N/\ell)\longrightarrow G_p,
\qquad
0\longrightarrow\underline{\ell}\longrightarrow\iota^*S_p
\longrightarrow S_{p-1}\longrightarrow0.
\tag{4}
$$

Thus $\iota^*$ sets one tautological root to zero and kills $e$. In degree $p$, it has exactly the kernel in (3). The ambient inclusion
$\operatorname{Gr}(p-1,N-1)\hookrightarrow\operatorname{Gr}(p-1,N)$
induces an isomorphism in this degree: their first complete-function relations have degrees $2p$ and $2p+1$, respectively. Therefore (3) is precisely the restriction (4), followed by this degree-$p$ identification. The choices of line and inclusion do not change the induced cohomology map.

The Euler-class sign is explicit. A nonzero linear functional on $\mathbb C^N$ gives a section of $S_p^*$ whose transverse zero locus is $\operatorname{Gr}(p,N-1)$. In the complex orientation,

$$
[\operatorname{Gr}(p,N-1)\subset G_p]
=c_p(S_p^*)=(-1)^p e.
\tag{5}
$$

Equation (5) uses the complex orientation of the zero locus; the adjunction formulas retain the top-Schur trace conventions (1). No Euler sign is changed to obtain positivity.

By contrast, $q$ is the exact screening-adjoint class

$$
q=\mathcal V_p1=F_0^\dagger1.
\tag{6}
$$

For any complementary-degree class $Z$, its geometric characterization is

$$
\widehat{\int}_p Zq=\widehat{\int}_r F_0Z,
\qquad
\boxed{\int_p Zq=(-1)^{p-1}\int_r F_0Z.}
\tag{7}
$$

Here $F_0$ is the actual Euler-corrected deletion transfer. Formula (7) includes its vertical Euler factor through the proved finite adjoint; it does not replace that transfer by ordinary flag pushforward.

Thus $e$ is the Euler class lost when a trivial tautological line is added, whereas $q$ represents the adjoint deletion transfer. Before applying the unknown rectangle operator, one already has

$$
\boxed{D(e)=0,\qquad D(q)=p+1,\qquad
\pi_p^\dagger e=e,\qquad \pi_p^\dagger q=0.}
\tag{8}
$$

## The exact Fock Riesz geometry

Use the inherited positive Fock form, conjugate-linear in its first argument,

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
\tag{9}
$$

The expansion $q=\sum_{\lambda\vdash p}2^{\ell(\lambda)}p_\lambda/z_\lambda$ gives

$$
\boxed{\langle q,P\rangle_{1/2}=P[1].}
\tag{10}
$$

Consequently

$$
\|q\|_{1/2}^2=q[1]=p+1,\qquad
\boxed{\langle q,e\rangle_{1/2}=e_p[1]=0.}
\tag{11}
$$

The other norm is also explicit:

$$
\nu_p:=\|e\|_{1/2}^2
=\sum_{\lambda\vdash p}\frac{2^{-\ell(\lambda)}}{z_\lambda}
=[t^p](1-t)^{-1/2}
=\frac{(1/2)_p}{p!}>0.
\tag{12}
$$

The signs in the power-sum expansion of $e_p$ disappear upon taking its norm. Both boundary vectors are therefore nonzero and orthogonal.

Put $K=q^\perp=\ker D$, $U=e^\perp$, and $W=\{e,q\}^\perp$. The exact decompositions are

$$
\boxed{K=\mathbb Ce\oplus W,\qquad U=\mathbb Cq\oplus W,}
\tag{13}
$$

as Fock orthogonal sums. The source projector is exactly (2). The canonical orthogonal representative of an output class uses

$$
P_U(P)=P-\frac{\langle e,P\rangle_{1/2}}{\nu_p}e.
\tag{14}
$$

The restriction $\operatorname{ev}_r|_U$ identifies $U$ with the actual quotient $H/\mathbb Ce$. This is an explicit subspace realization using the existing Fock form. It does not declare that the form descends to the quotient: its nonzero kernel vector $e$ has positive norm.

## The actual boundary Poincaré pairing

Let $T=\mathcal T_{p-1}$ be the proved stable lift of the actual rectangle operator. Its first-boundary map is $G\mapsto\operatorname{ev}_r(TG)$ for $G\in K$. Under (14), it is exactly

$$
\boxed{M=P_UT\bigm|_K:K\longrightarrow U.}
\tag{15}
$$

Both finite boundaries remain: the source is $K$, and the output quotient is represented by $U$.

Write $D_s=2p(p-1)$. The finite Poincaré--Fock Riesz map is defined on $U$, not all of $H$. For $F\in U$, it is the unique class $J_r(F)\in\mathcal G_r^{D_s-p}$ satisfying

$$
\int_r J_r(F)\operatorname{ev}_r(P)=b_{1/2}(F,P)
\qquad(P\in H),
\tag{16}
$$

where $b_{1/2}$ is the bilinear version of (9). Independence of the lift $P$ is exactly the condition $F\perp e$; uniqueness follows from finite Poincaré duality.

The signed alternant adjunction gives the actual pairing

$$
\boxed{
(-1)^p\int_p
\Phi_p\!\left(\overline A_h\beta_{J_r(\overline F)}\right)G
=C_p\langle F,TG\rangle_{1/2},
\quad F\in U,\quad G\in K,
\qquad C_p=\frac{p!p}{2p-1}.}
\tag{17}
$$

This is [gaudin-alternant-pairing.md, equations (9)--(12)](gaudin-alternant-pairing.md) with its finite Riesz domain explicit at $d=p$. The sign $(-1)^p$ and scalar $C_p$ are unchanged.

Below the boundary the two Fock domains coincide, allowing $F=G$ throughout. Here $F=G$ is available only for $F\in W$. The inherited accretivity controls that common subspace, while the remaining source line is $\mathbb Ce$ and the remaining output test line is $\mathbb Cq$. These are orthogonal directions. Equation (17) therefore does not become a diagonal positive form on the whole boundary block.

## Obstruction to a positive Riesz identification

Suppose a positive-definite Hermitian form on $H$ made $e$ a nonzero scalar multiple of the Riesz vector of $P\mapsto P[1]$. Relative to (9), such a form has a positive-definite self-adjoint Gram operator $G$. The proposed identification would require

$$
Ge=cq\qquad(c\ne0).
\tag{18}
$$

This contradicts

$$
0<\langle e,Ge\rangle_{1/2}
=c\langle e,q\rangle_{1/2}=0.
\tag{19}
$$

Thus no positive Hermitian change of metric can give this specific identification while preserving the boundary class and evaluation functional.

There is also a projection obstruction: no invertible comparison operator commuting with $\pi_p^\dagger$ can send $e$ to a nonzero multiple of $q$, because (8) puts them in its $1$- and $0$-eigenspaces. The same holds for a conjugate-linear comparison preserving this real projector.

These statements do not exclude a new identity involving $T$ or additional correspondences. They exclude the direct diagonalization that identifies the existing boundary vectors by a positive Riesz map, or by a comparison preserving the actual primitive projector.

## Meaning of the unresolved scalar

The actual scalar is

$$
\boxed{\gamma_{p-1}
=\langle q,T^{-1}e\rangle_{1/2}
=(T^{-1}e)[1].}
\tag{20}
$$

Its exact source-normal decomposition is

$$
T^{-1}e=\frac{\gamma_{p-1}}{p+1}q+k,\qquad k\in K.
\tag{21}
$$

It measures whether the inverse image of the finite-output Euler-class line has a nonzero component normal to the screening hyperplane. Its nonvanishing is the transversality condition for the actual finite map (15). Accretivity of $T$ controls diagonal pairings; (20) involves the two distinct boundary vectors and is not covered by that estimate.

The remaining assertion is precisely that the component in (21) is nonzero, or an additional identity deciding the actual mixed pairing. No sign or nonvanishing of $\gamma_{p-1}$, no new full constant block, and no resolution of RC are claimed here.
