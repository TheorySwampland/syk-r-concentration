# A coefficient plane closes the entirely zero response branch

Date: 2026-10-28. Status: the coefficient-plane descent theorem and its actual application below are proved. They exclude a nonzero linear pencil kernel on which every coefficient action is zero, in arbitrary kernel dimension. They do not exclude a proper common annihilator inside a larger linear-kernel space, or prove global-section vanishing in that remaining case.

The unit [entry](../ENTRY.md) was read in full. The new full coefficient-linear universal-syzygy vanishing in [grassmannian-normal-gap.md](grassmannian-normal-gap.md) and [principal-order-descent.md](principal-order-descent.md) is used as an input, without re-review. No finite $(q,N)$ enumeration or numerical rank certificate is used.

## Actual extra input

Use the actual fixed-base spaces $\mathcal A,P,\overline T$ and maps $F_\theta:P\to\overline T$ from [joint-column-separation.md](joint-column-separation.md). Work on a common nonempty open of the actual base coefficients where the base map is injective, the new universal-syzygy vanishing holds, and the stronger common-column bound of [zero-free-rank.md](zero-free-rank.md) holds.

For two independent coefficient directions $a,b$, write

$$
J_{a,b}:P\longrightarrow\overline T^2,
\qquad p\longmapsto(F_a p,F_b p).
$$

The bad-pair estimate in that note gives

$$
\operatorname{codim}_{\mathcal A^2}
\{(a,b):\ker J_{a,b}\ne0\}
>1+\frac{3\rho_s}{44}>2.
\tag{1}
$$

Here $\rho_s=\min\{2R_s,B_s\}$, with the notation of that note. The final inequality follows uniformly from $\rho_s\ge56$: both defining Catalan expressions increase for $s\ge2$, and their displayed lower endpoint values are $2R_2=56$ and $B_2=84$. This is an analytic bound in the general parameter, not a physical-instance calculation.

After restricting to independent ordered pairs, taking the quotient by $\mathrm{GL}_2$ preserves codimension. Thus the bad locus in $\operatorname{Gr}(2,\mathcal A)$ has codimension greater than two. Since the lines in a projective plane have a two-dimensional parameter space, a generic three-dimensional coefficient subspace $V\subset\mathcal A$ has

$$
\boxed{\ker J_{a,b}=0
\quad\text{for every independent }a,b\in V.}
\tag{2}
$$

This is also an immediate consequence of the auxiliary-subspace construction in [zero-free-rank.md](zero-free-rank.md). It is stronger than common-column injection for only one generic pencil. The proof below uses exactly this stronger, actual-family property.

## General coefficient-plane theorem

Let $\mathcal A,P,T$ be finite-dimensional complex vector spaces, and let $F:\mathcal A\to\operatorname{Hom}(P,T)$ be linear. Assume a generic coefficient plane has property (2). Put

$$
\mathbb K=\mathbb C(a_i,b_i),\qquad
K_j=\ker\left[xF_a+yF_b:P\otimes\mathbb K[x,y]_j
\longrightarrow T\otimes\mathbb K[x,y]_{j+1}\right].
$$

In particular $K_0=0$. Let

$$
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}.
$$

Call a nonzero rational subspace $H\subseteq K_1$ closed under the coefficient action if

$$
\mathscr D_i H\subseteq xH+yH
\quad\text{for every }i.
\tag{3}
$$

The condition is independent of the rational basis of $H$: differentiating its scalar coefficients adds only elements of $xH+yH$. For the theorem, also require that $H$ is invariant under changes of the ordered basis $(a,b)$ of the same coefficient two-plane, with the inverse change of pencil coordinates. The full space $H=K_1$ has this invariance automatically.

**Theorem.** If $K_1\ne0$ and every induced coefficient action $D_i:Q_1\to Q_2$ vanishes on the entire space $Q_1=K_1$, there is a nonzero coefficient-linear map $L:\mathcal A\to P$ satisfying

$$
\boxed{F_\theta L(\theta)=0\quad(\theta\in\mathcal A).}
\tag{4}
$$

This conclusion holds for arbitrary $\dim K_1$ under the additional coefficient-plane hypothesis (2). More generally, the same proof applies to every nonzero $H$ satisfying both (3) and the stated basis-change invariance. The proof is written with such an $H$; for the primary statement take $H=K_1$.

### Endpoint descent

Put $r=\dim H$ and choose a rational basis of $H$, written as the columns of

$$
k=xU+yV,
$$

where $U,V$ are $P$-valued matrices with $r$ columns. Both endpoint matrices have rank $r$. Indeed, if a nonzero linear pencil kernel vanishes at any point of $\mathbb P^1$, it is a linear scalar factor times a constant source vector. The pencil equation then puts that constant source in $K_0$, a contradiction. This also proves that the evaluation of $H$ has rank $r$ at every point of the pencil line.

By (3), for each coefficient index $i$ there are rational $r\times r$ matrices $X_i,Y_i$ such that

$$
\mathscr D_i k=xkX_i+ykY_i.
$$

Comparing the outer coefficients gives

$$
-\partial_{b_i}U=UX_i,
\qquad
\partial_{a_i}V=VY_i.
\tag{5}
$$

Consequently the rational Grassmannian point $\operatorname{im}U$ depends only on $a$, and $\operatorname{im}V$ depends only on $b$. For example, on a Grassmannian chart normalize one invertible minor of $U$ to the identity; (5) makes all $b_i$ derivatives of the remaining chart coordinates zero. In characteristic zero these rational functions belong to $\mathbb C(a_i)$.

The basis-change invariance of $H$ identifies these two rational maps. It also makes the resulting map invariant under scaling its coefficient argument. We obtain

$$
E:\mathbb P(\mathcal A)\dashrightarrow\operatorname{Gr}(r,P),
\qquad E([a])\subseteq\ker F_a.
\tag{6}
$$

For a generic coefficient pencil, basis-change invariance further gives

$$
E([xa+yb])=\operatorname{im}(xU+yV)
\tag{7}
$$

wherever the rational map is defined. Thus the endpoint subspaces are generated along a generic line by this one linear matrix, rather than by unrelated source choices.

### Saturated sheaf and its generic line

Let $X=\mathbb P(\mathcal A)$ and let $\mathcal M\subseteq P\otimes\mathcal O_X$ be the saturated coherent subsheaf defined by the generic subspace (6). Its quotient is torsion-free. The depth lemma on the smooth variety $X$ shows that $\mathcal M$ satisfies Serre's $S_2$ condition; together with torsion-freeness, this makes $\mathcal M$ reflexive. Hence its singular locus has codimension at least three. The locus where its inclusion into the trivial bundle is not a subbundle has codimension at least two, because the quotient is torsion-free and therefore locally free at codimension-one points.

The actual universal map

$$
\phi:P\otimes\mathcal O_X\longrightarrow T\otimes\mathcal O_X(1)
$$

kills $\mathcal M$: it does so at the generic point by (6), hence everywhere.

Take a generic coefficient line avoiding the codimension-two locus just described. Formula (7) gives a map $H\otimes\mathcal O(-1)\to\mathcal M|_{\ell}$. Its evaluation has rank $r$ at every point by the $K_0=0$ argument above. It is therefore an isomorphism:

$$
\boxed{\mathcal M|_{\ell}\simeq\mathcal O_{\ell}(-1)^r.}
\tag{8}
$$

In particular, $c_1(\mathcal M)=-r$ in the hyperplane normalization. This step uses the actual evaluation of the entire chosen pencil subspace at every point of the line.

### Every line of a good plane

Choose a generic projective coefficient plane $\Pi\simeq\mathbb P^2$ with all of the following properties:

* Every line of $\Pi$ satisfies common-column injection (2).
* $\Pi$ avoids the singular locus of $\mathcal M$.
* $\Pi$ meets the non-subbundle locus of $\mathcal M\subseteq P\otimes\mathcal O_X$ in at most finitely many points.

These conditions hold simultaneously by (1), the codimension-three singular bound, and the codimension-two bound for the inclusion. Thus $\mathcal M|_{\Pi}$ is a vector bundle. For every line $\ell\subset\Pi$, its map to $P\otimes\mathcal O_{\ell}$ is generically injective, hence is injective as a map of sheaves on the line. Its composition with the actual pencil map is zero. Taking sections gives

$$
H^0(\ell,\mathcal M|_{\ell})
\subseteq\ker J_{a,b}=0.
\tag{9}
$$

Write $\mathcal M|_{\ell}=\bigoplus_{j=1}^r\mathcal O_{\ell}(d_j)$. Equation (9) implies $d_j\le-1$ for every $j$. Its total degree is $-r$ by (8), so every $d_j=-1$. Therefore

$$
\mathcal M(1)|_{\ell}\simeq\mathcal O_{\ell}^{r}
\quad\text{for every line }\ell\subset\Pi.
\tag{10}
$$

Here the conclusion is uniform on every line of a plane selected using an actual bad-pair bound. It is not inferred from generic-line splitting alone.

For completeness, a vector bundle $\mathcal B$ on $\mathbb P^2$ trivial on every line is trivial. Blow up a point, with $\pi:Y\to\mathbb P^2$, and let $q:Y\to\mathbb P^1$ be the ruling by its lines. Every fiber restriction of $\pi^*\mathcal B$ is trivial, so cohomology and base change makes $q_*\pi^*\mathcal B$ a rank-$r$ bundle and the evaluation map $q^*q_*\pi^*\mathcal B\to\pi^*\mathcal B$ an isomorphism; fiberwise it is the evaluation isomorphism for $\mathcal O_{\mathbb P^1}^r$. On the exceptional section, $\pi^*\mathcal B$ is the constant fiber at the blown-up point. Thus $q_*\pi^*\mathcal B$ is trivial. Pushing down along $\pi$, using $\pi_*\mathcal O_Y=\mathcal O_{\mathbb P^2}$, gives triviality of $\mathcal B$.

Applied to (10), this proves

$$
\boxed{\mathcal M(1)|_{\Pi}\simeq\mathcal O_{\Pi}^r.}
\tag{11}
$$

### Plane section to one full coefficient-linear map

Fix a generic ordered pair $(a,b)$ and a nonzero $k=xu+yv\in H$. Condition (3) implies its first free response is zero. Equivalently, for every $\theta\in\mathcal A$ the pair $(F_\theta u,F_\theta v)$ lies in $\operatorname{im}J_{a,b}$. Hence there is a unique coefficient-linear transfer $L:\mathcal A\to P$ with

$$
F_aL(\theta)=-F_\theta u,
\qquad
F_bL(\theta)=-F_\theta v.
\tag{12}
$$

The pencil equations give $L(a)=u$, $L(b)=v$, so $L\ne0$.

For generic $\theta$, the plane $\Pi=\mathbb P\operatorname{span}(a,b,\theta)$ can be chosen with all the preceding properties. Since (11) is trivial and its restriction to the pencil line is also trivial, restriction induces an isomorphism on sections. The section $k$ therefore extends to a section of $\mathcal M(1)|_{\Pi}$. Composing with its inclusion into $P\otimes\mathcal O_{\Pi}(1)$ gives a linear map $L_\Pi:\operatorname{span}(a,b,\theta)\to P$ satisfying

$$
F_cL_\Pi(c)=0,
\qquad L_\Pi(a)=u,
\qquad L_\Pi(b)=v.
$$

Polarization at $a$ and $b$ puts $L_\Pi(c)$ in the two equations (12). Uniqueness of the transfer gives $L_\Pi(c)=L(c)$ on that coefficient plane. In particular $F_\theta L(\theta)=0$ for generic $\theta$. This polynomial identity holds on all of $\mathcal A$, proving (4).

The choice of a generic fixed pair is legitimate: the good-plane locus is a dense open in $\operatorname{Gr}(3,\mathcal A)$, so for a generic pair its containing planes are generically good. No independent source section is chosen for different values of $\theta$ in the resulting map: every plane extension is forced to equal the same transfer (12).

## Application to the actual pencil

In the actual exterior multiplication family, (1)--(2) hold on the inherited generic base open. The new universal-syzygy theorem states that (4) has only the zero solution after that same base quotient. Applying the coefficient-plane theorem with $H=K_1$ proves

$$
\boxed{
K_1\ne0
\quad\Longrightarrow\quad
\text{at least one actual }D_\theta:Q_1\to Q_2\text{ is nonzero}.
}
\tag{13}
$$

In particular,

$$
\boxed{Q_2=0\ \Longrightarrow\ K_1=0.}
\tag{14}
$$

Equivalently, writing $h_j=\dim K_j$ and using $h_0=0$, a nonzero $K_1$ forces

$$
h_2\ge2h_1+1.
\tag{15}
$$

Unlike the earlier rank-one implication, (13)--(14) allow arbitrary $\dim K_1$. They depend essentially on the actual high-codimension common-column estimate. A generic arbitrary $2\times4$ matrix family has a codimension-one bad-pair determinant locus, so it does not satisfy the coefficient-plane hypothesis and is not a counterexample to this theorem.

The same proof excludes every nonzero basis-change-invariant rational subspace $H\subseteq K_1$ satisfying the stronger closure condition (3).

## Exact remaining gap

Let

$$
Z_1=\bigcap_{\theta\in\mathcal A_{\mathbb K}}
\ker[D_\theta:Q_1\to Q_2].
$$

For a section $h\in Z_1$, the known condition says only

$$
\mathscr D_i h\in xK_1+yK_1.
$$

It does not say $\mathscr D_i h\in xZ_1+yZ_1$. The correction may mix $h$ with generators on which some other coefficient action is nonzero. Consequently endpoint descent of $Z_1$ is not established. Commutativity of the induced degree-raising actions does not by itself supply this stronger closure.

The theorem therefore rules out the entirely zero action branch, but it does not prove $Z_1=0$, injectivity of one omitted-coefficient first obstruction on all of $K_1$, or injectivity of the exact second Cartan obstruction in [second-jet-compatibility.md](second-jet-compatibility.md). A sufficient new mechanism would be to prove that every nonzero actual common annihilator contains a nonzero basis-change-invariant rational subspace satisfying (3). Alternatively, the genuine mixed action and the common omitted coefficients can be used directly to establish the required incidence or second-obstruction bound.

No global-section or RC conclusion beyond the stated branch exclusion is asserted.
