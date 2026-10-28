# The actual hook differential after two canonical splittings

Date: 2026-10-28. Status: the generic upper splitting, exact two-end reduction, compression-kernel identity, and rank-faithful gradient existence theorem below are proved. The remaining middle map is not proved injective or singular. No first-wall or full RC conclusion is claimed; independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The accepted [one-hook-ray theorem](matching-superposed-isolation.md) supplies the representation target. This note retains the actual multiplication differential rather than replacing its covariant modules by independent matrices. No finite parameter enumeration or numerical exterior rank calculation is used.

## Actual coefficient and gradient

Let $q\ge5$ be odd, let $N=3q+3$, and put

$$
V=\mathbb C^N,\qquad
S=\operatorname{Sym}((\Lambda^qV)^*),\qquad
G=\mathrm{SL}(V),\qquad R=S^G,\qquad\mathbb K=\operatorname{Frac}R.
$$

Write $\delta=\mathcal C\wedge-$ for the actual universal differential. Let $D\in R$ be the Grassmannian discriminant, of degree $d_D$, and write

$$
D(gC)=\det(g)^{a_D}D(C),\qquad a_DN=qd_D.
$$

Set

$$
\theta=dD_C,\qquad h=\iota_\theta,\qquad
\mathcal L=\delta h+h\delta,\qquad
\sigma=(d_D-a_D)D.
\tag{1}
$$

The accepted [gradient identities](universal-discriminant-homotopy.md) give $h^2=\delta^2=0$, commutation of $\mathcal L$ with both operators, and

$$
h\delta|_V=\sigma I_V.
\tag{2}
$$

The scalar $d_D-a_D=d_D(1-q/N)$ is nonzero. Thus the incoming map $\delta:V\to\Lambda^{q+1}V$ has its known canonical left inverse on $D\ne0$.

## Generic invertibility in degree two

The [two-form nullcone theorem](matching-upper-nullcone.md#every-point-of-this-support-is-unstable) says that a nonzero two-form $\alpha$ satisfying $C\alpha=0$ forces $C$ into the $G$ nullcone when $N>2q$. In particular,

$$
D(C)\ne0\quad\Longrightarrow\quad
\delta_C:\Lambda^2V\longrightarrow\Lambda^{q+2}V
\text{ is injective}.
\tag{3}
$$

This does not by itself make $h\delta$ invertible, because the discriminant gradient is not generally the Hermitian adjoint of $C$. A specific extremal coefficient supplies the missing existence argument.

**Theorem.** The invariant polynomial

$$
\boxed{J_2(C)=\det\bigl(\mathcal L_2(C)\bigr)
=\det\bigl(h\delta|_{\Lambda^2V}\bigr)}
\tag{4}
$$

is nonzero.

**Proof.** Give $\Lambda^qV$ the standard Hermitian norm and maximize $|D(C)|^2$ on its unit sphere. Since $D$ is a nonzero polynomial, a maximizing point $C_*$ has $D(C_*)\ne0$. The complex Lagrange-multiplier equations and Euler homogeneity give

$$
\boxed{dD_{C_*}=d_DD(C_*)\,\overline{C_*}.}
\tag{5}
$$

Indeed $\overline D\,\partial_iD=\lambda\overline C_i$ at a critical point, and contraction with $C$ gives $\lambda=d_D|D|^2$ on the unit sphere. Consequently

$$
h_{C_*}=d_DD(C_*)\,\delta_{C_*}^{\dagger}.
$$

Because $q>2$, $h$ vanishes on $\Lambda^2V$, so

$$
\mathcal L_2(C_*)
=d_DD(C_*)\,\delta_{C_*}^{\dagger}\delta_{C_*}
\quad\text{on }\Lambda^2V.
$$

Equation (3) makes this a nonzero scalar times a positive definite Gram matrix. Hence its determinant is nonzero, proving (4). $\square$

The argument is uniform and does not compute any particular exterior matrix. It proves existence of a nonempty open set where the actual discriminant-gradient matrix is invertible. It does not assert invertibility at every point of $D\ne0$.

The operator $\mathcal L_2$ transforms by conjugation times the relative character of $D$, so $J_2$ is an $\mathrm{SL}(V)$ invariant. Thus $D$ and $J_2$ can both be inverted inside the invariant-field construction.

## The top matrix is the exact transpose

Fix a volume form and use the nondegenerate pairing $\langle x,y\rangle=\operatorname{top}(xy)$ between complementary exterior degrees. For homogeneous $x$ of degree $j$, the graded transpose formulas are

$$
\operatorname{top}((\delta x)y)
=(-1)^j\operatorname{top}(x\delta y),
$$

$$
\operatorname{top}((h x)y)
=(-1)^{j+1}\operatorname{top}(x h y).
\tag{6}
$$

The second identity follows by moving the $q$ single contractions through the top pairing one at a time; reversal of their order contributes the compensating sign $(-1)^{q(q-1)/2}$. Both formulas use that $q$ is odd.

Applying (6) to the two compositions shows that the signs cancel:

$$
\boxed{
\operatorname{top}((\mathcal L_jx)y)
=\operatorname{top}(x\mathcal L_{N-j}y).}
\tag{7}
$$

In particular $\mathcal L_{N-2}$ is the Poincaré transpose of $\mathcal L_2$. Since the outgoing map from degree $N-2$ is zero,

$$
\mathcal L_{N-2}
=\delta h|_{\Lambda^{N-2}V}.
\tag{8}
$$

Therefore it is invertible on the same open set $J_2\ne0$. This gives a canonical right inverse for the actual last map, rather than only a dimension count proving its generic surjectivity.

## Exact cancellation of both ends

Put

$$
p=q+1,\qquad s=2q+1,\qquad t=N-2=3q+1,
\qquad S_\circ=S[(DJ_2)^{-1}].
$$

On the actual four-term complex

$$
S_\circ\otimes V
\xrightarrow{\delta_1}
S_\circ\otimes\Lambda^pV
\xrightarrow{\delta_p}
S_\circ\otimes\Lambda^sV
\xrightarrow{\delta_s}
S_\circ\otimes\Lambda^tV,
\tag{9}
$$

define

$$
\ell=\sigma^{-1}h_p,\qquad
U=h_t\mathcal L_t^{-1},
$$

$$
\boxed{P=I-\delta_1\ell,
\qquad Q=I-U\delta_s.}
\tag{10}
$$

Then

$$
\ell\delta_1=I,\qquad\delta_sU=I,
\qquad
\operatorname{im}P=\ker h_p,
\qquad
\operatorname{im}Q=\ker\delta_s.
\tag{11}
$$

Both $P$ and $Q$ are idempotent. Moreover

$$
\delta_pP=\delta_p,\qquad Q\delta_p=\delta_p,
\tag{12}
$$

because $\delta^2=0$. Thus cancellation of the two split endpoint pairs leaves exactly

$$
\boxed{
A_D:\ E_D\longrightarrow F_D,
\qquad
E_D=\ker h_p,\quad F_D=\ker\delta_s,
\quad A_D=\delta_p|_{E_D}.}
\tag{13}
$$

Its kernel is the actual first-wall cohomology localized on this open set. The respective ranks are

$$
\operatorname{rank}E_D=\binom N{q+1}-N,
\qquad
\operatorname{rank}F_D=\binom N{q+2}-\binom N2.
\tag{14}
$$

The target rank is larger. Its excess is the known nonzero Euler index, not evidence that (13) is injective.

## The finite invariant-field hook map

For each physical degree $j$ in (9), let

$$
\mathscr C_j=
\left(S\otimes\Lambda^jV\otimes V^*\right)^G
\otimes_R\mathbb K.
\tag{15}
$$

The [generic-orbit covariant theorem](matching-superposed-isolation.md#rank-of-the-actual-covariant-module) gives

$$
\dim_{\mathbb K}\mathscr C_j=N\binom Nj.
$$

The central characters agree because every degree in (9) is congruent to one modulo $g=\gcd(N,q)$. The actual $\delta,h,P,Q$ are equivariant and have invariant denominators, so they act on (15). The two-end reduction is therefore the finite $\mathbb K$-linear map

$$
\boxed{
\mathscr A_D:\mathscr E_D=P\mathscr C_p
\longrightarrow\mathscr F_D=Q\mathscr C_s,
\qquad \mathscr A_D=Q\delta_pP.}
\tag{16}
$$

Its dimensions are $N$ times the two ranks in (14), and

$$
\boxed{
\dim_{\mathbb K}\ker\mathscr A_D
=N h_{N,q}^{q+1,\mathrm{gen}}.}
\tag{17}
$$

The exactness of invariants in characteristic zero and flat invariant-field localization justify taking homology here. Equation (17) is the actual differential underlying the one-hook-ray multiplicities, not an Euler approximation.

This field reduction is equivalent to the first-wall rank question. The invariant coefficient field and canonical endpoint projectors do not make the remaining entries independent, and no explicit basis of (15) with bounded coefficient degree is supplied. Its finite size does not by itself furnish a nonzero maximal minor.

By first-wall torsionfreeness and the one-hook-ray theorem, $\ker\mathscr A_D=0$ is equivalent to vanishing of the entire specified hook-homology ray, not merely to a zero leading density. The compatible division-algebra structure and its splitting-field interpretation are recorded separately in [the hook descent](matching-hook-descent.md); they are not used as an injectivity argument here.

## The exact compression defect

The gradient gives a reverse map $B_D=h_s|_{F_D}:F_D\to E_D$, since $h^2=0$. Its square compression is

$$
G_D=B_DA_D=h\delta|_{E_D}.
\tag{18}
$$

There is an exact sequence

$$
\boxed{
0\longrightarrow\ker A_D
\longrightarrow\ker G_D
\xrightarrow{\ A_D\ }
\operatorname{im}A_D\cap\ker B_D
\longrightarrow0.}
\tag{19}
$$

Surjectivity onto the last space follows by choosing a preimage under $A_D$; that preimage is killed by $B_DA_D$. Thus (19) measures precisely why invertibility of the fixed discriminant compression is a stronger demand than injectivity of the desired middle map. A nonzero trace, an eigenvalue calculation in one coefficient channel, or the endpoint invertibilities do not make the last intersection zero.

On the incoming image, $\mathcal L_p$ acts by $\sigma I$, and on $E_D$ it acts by $G_D$. Hence

$$
\mathcal L_p\cong\sigma I_{\mathcal C V}\oplus G_D,
\qquad
\det\mathcal L_p=\sigma^N\det G_D.
\tag{20}
$$

These are exact identities for the actual gradient. They still do not evaluate the determinant on the right.

## An invariant gradient can preserve the unknown generic rank

The fixed discriminant may introduce the defect in (19). There is nevertheless a precise existence theorem for a suitable invariant gradient.

**Theorem.** Let $\rho$ be the generic rank of the actual map $\delta_p:\Lambda^pV\to\Lambda^sV$. There exists a nonzero homogeneous $\mathrm{SL}(V)$ invariant $F$ such that the gradient construction with $D$ replaced by $F$ satisfies

$$
\boxed{
\operatorname{rank}_{\mathrm{gen}}(h_F\delta|_{E_F})=\rho,
\qquad
\ker(h_F\delta|_{E_F})=\ker(\delta|_{E_F})
\text{ generically}.}
\tag{21}
$$

**Proof.** Let $Z$ be the closed conical invariant locus where $\operatorname{rank}\delta_p<\rho$. The number $\rho$ is positive, since disjoint exterior monomials give a nonzero product when $p+q\le N$; hence $0\in Z$. Choose a generic closed $G$-orbit outside $Z\cup V(D)$; existence follows from the accepted generic closed-orbit theorem and the nonempty rank-open set. This orbit is disjoint from $Z$. Separating the two closed invariant sets and applying the Reynolds operator gives an invariant in $I(Z)$ that is nonzero on the chosen orbit. Because $I(Z)$ is homogeneous and contains no nonzero constant, some positive-degree homogeneous invariant component $f\in I(Z)$ remains nonzero there. Set $F=Df$.

Maximize $|F|^2$ on the unit sphere. At a maximizing coefficient $C_*$, one has $F(C_*)\ne0$, hence $C_*\notin Z$ and $D(C_*)\ne0$. The Lagrange argument (5) now gives

$$
h_F(C_*)=(\deg F)F(C_*)\,\delta_{C_*}^{\dagger}.
$$

The incoming projector is the orthogonal projector onto $\ker\delta_{C_*}^{\dagger}$, and the upper projector is the orthogonal projector onto $\ker\delta_{C_*}$ in degree $s$. Thus, on $E_F(C_*)$, the operator $h_F\delta$ is a nonzero scalar times the Gram matrix of the actual residual map. Its rank is $\rho$.

For every coefficient where the construction is defined,

$$
\operatorname{rank}(h_F\delta|_{E_F})
\le\operatorname{rank}(\delta_p)\le\rho.
$$

The attained value therefore equals the generic rank. Since $\ker\delta\subseteq\ker(h_F\delta)$ and the two generic dimensions agree, their kernels agree on a nonempty open set. This proves (21). $\square$

For such an adapted $F$, the induced square endomorphism on the hook covariant source has kernel dimension exactly $N h_{N,q}^{q+1,\mathrm{gen}}$. After division by $F$, it is a homogeneous degree-zero rational equivariant endomorphism, whose determinant over $\mathbb K$ vanishes precisely when the generic first-wall group is nonzero.

This is a limited rank-faithful existence result. The construction of $F$ uses the unknown generic rank locus $Z$; it supplies neither that rank nor an explicit invariant or a nonzero determinant certificate. It does not show that the original discriminant itself satisfies (21). The concrete new splitting result is (4), while (13), (16), and (19) retain the unresolved actual middle differential.
