# Normal response of a rank-two actual cubic curl

Date: 2026-11-01. Status: the normal-response theorem and its literal product consequence below are proved by the displayed argument; independent review is pending. They are necessary structural conditions on a generic rank-two curl branch. They do not prove that this branch is absent, and they do not remove the third transferred correction.

The unit entry was reread in full. The [actual quotient-plane transfer](all-dimension-plane.md), [endpoint-action bridge](cubic-endpoint-action.md), and [growing cubic action bound](cubic-growing-action.md) are inputs. No independent matrix model or finite physical-parameter rank calculation is used.

## Actual curl incidence

Fix a full generic concentrated cubic predecessor $C_0\in\Lambda^3W$ with $\dim W=2p+1$, and put

$$
A=H_{C_0}^{p-1},\qquad U=H_{C_0}^{p},\qquad
T=H_{C_0}^{p+1}\cong U^*,\qquad
\mathcal B=\Lambda^2W.
$$

For $D\in\mathcal B$, write $F_D:A\to T$ for its actual cohomological action. Three coefficient directions give

$$
\mathcal K(B_1,B_2,B_3)=
\{(a_1,a_2,a_3)\in A^3:
F_{B_i}a_j=F_{B_j}a_i\text{ for all }i<j\}.
\tag{1}
$$

Suppose an irreducible component of the incidence of projective coefficient-rank-two sources in (1) dominates the full coefficient space $\mathcal B^3$. Work at a general point of that component. This is the relevant hypothesis if rank-two curl sources persist for a generic triple; it does not assert that such a component exists.

A change of basis of the three exterior directions puts the source in the form

$$
(a,b,0),\qquad S=\langle a,b\rangle\subset A,\quad\dim S=2.
$$

The actual equations become

$$
\boxed{F_{B_3}S=0,\qquad F_{B_1}b=F_{B_2}a.}
\tag{2}
$$

The resulting $B_3$ is a source-dependent direction in the coefficient plane. It is not a generic single quadratic coefficient, so the known injectivity of a generic single multiplier does not contradict (2).

## The complete coefficient response modulo the bad direction

Put

$$
Q=T/F_{B_3}(A),\qquad \pi:T\to Q,
\qquad \widehat F_D=\pi\circ F_D|_S\in\operatorname{Hom}(S,Q).
$$

**Normal-response theorem.** At the general incidence point above,

$$
\boxed{
\{\widehat F_D:D\in\mathcal B\}
=\operatorname{span}\{\widehat F_{B_1},\widehat F_{B_2}\},
\qquad \dim\{\widehat F_D\}\le2.}
\tag{3}
$$

More precisely, there are linear functions $u,v$ of the coefficient direction $D$, after choosing a linear tangent lift, such that

$$
\begin{pmatrix}\pi F_Da&\pi F_Db\end{pmatrix}
=u(D)\begin{pmatrix}d&c\end{pmatrix}
+v(D)\begin{pmatrix}c&e\end{pmatrix},
\tag{4}
$$

where the same three actual quotient vectors occur:

$$
d=\pi F_{B_1}a,\qquad
c=\pi F_{B_1}b=\pi F_{B_2}a,\qquad
e=\pi F_{B_2}b.
\tag{5}
$$

Thus the residual response has the correlated symmetric binary form in (4), rather than two independently assigned maps.

**Proof.** In characteristic zero a dominant incidence projection is generically separable, and at a general smooth point its tangent map onto the coefficient space is surjective. Vary only $B_3$ in an arbitrary actual direction $D$, and lift that tangent direction to the rank-two source incidence. Write the source derivative as $(\dot a,\dot b,c_D)$.

The tangent space to the rank-at-most-two tensor locus at $(a,b,0)$ requires $c_D\in S$. This is the usual determinantal tangent condition: the derivative sends the one-dimensional kernel of the source flattening into its image. Write $c_D=u(D)a+v(D)b$. A linear right inverse of the surjective tangent projection makes $u,v$ linear in $D$.

Differentiate the $(1,3)$ and $(2,3)$ curl equations. They give

$$
F_{B_1}c_D-F_Da-F_{B_3}\dot a=0,
\qquad
F_{B_2}c_D-F_Db-F_{B_3}\dot b=0.
$$

Passing to $Q$ yields (4), using (2) for the common middle entry. Thus the left side of (3) is contained in its right side. The reverse inclusion holds because $B_1,B_2$ are themselves actual coefficient directions. This proves (3). The argument uses the complete coefficient variation of the dominating actual incidence, not independent replacement entries in the multiplication maps. $\square$

A consequence for the full collective image is

$$
\boxed{
\mathcal B S\subseteq
F_{B_3}(A)+F_{B_1}(S)+F_{B_2}(S),
\qquad
\dim\pi(\mathcal B S)\le3.}
\tag{6}
$$

The last bound uses exactly the three shared vectors $d,c,e$ in (5), rather than four unrelated output vectors.

## Literal dual product constraint

By the actual top pairing, the dual of $Q$ is

$$
J_3=\ker\left[F_{B_3}^*:U\to A^*\right]
=F_{B_3}(A)^\perp.
$$

The transpose is the actual degree-two action on $U$, up to the fixed top-pairing convention. For $s\in S$ and $j\in J_3$, define the complementary quadratic form

$$
\omega_{s,j}(D)=\operatorname{top}_W(Dsj),
\qquad D\in\Lambda^2W.
$$

These are literal products of old cycle representatives; changes by incoming boundaries give zero products. The transpose of the map in (3) has image precisely their span. Hence

$$
\boxed{
\dim\operatorname{span}\{\star(sj):s\in S,\ j\in J_3\}\le2.}
\tag{7}
$$

Equation (7) involves the actual large target subspace $J_3$, defined by the same bad direction $B_3$. It is stronger than saying that one chosen coefficient acts with a small rank. It is not a claim that the full inverse-quadratic space of a nonzero endpoint class has dimension at most two.

In particular, there is a subspace $\mathcal B_0\subseteq\mathcal B$ of codimension at most two for which

$$
F_D(S)\subseteq F_{B_3}(A)
\qquad(D\in\mathcal B_0).
\tag{8}
$$

All literal Jacobian contraction directions $\iota_\xi C_0$ act by zero on cohomology, and therefore belong to the kernel of the residual response. They are included in (8); no separate genericity of those directions is assumed.

## What the actual action floor forces

Let $M_p$ be a simultaneous actual lower bound for

$$
m(s)=\dim(\mathcal B s)\qquad(0\ne s\in A).
$$

The endpoint bridge gives $M_p=p+1$ throughout the first-failure range. For $p\ge7$, the growing bound permits

$$
M_p=p+\max\left\{4,\ 2+\left\lfloor\frac{\sqrt{p-1}}{48}\right\rfloor\right\}.
\tag{9}
$$

Since the quotient response of every nonzero $s\in S$ has rank at most two by (3),

$$
\boxed{
\dim\bigl(\mathcal B s\cap F_{B_3}(A)\bigr)\ge M_p-2
\quad(0\ne s\in S).}
\tag{10}
$$

Thus the same actual image $F_{B_3}(A)$ must absorb at least $M_p-2$ response directions for every nonzero member of the source plane. In particular,

$$
\operatorname{rank}F_{B_3}\ge M_p-2,
\qquad
\dim A\ge M_p,
\tag{11}
$$

because $B_3$ has a kernel containing the two-plane $S$. If the quotient response at a particular $s$ has rank below two, (10) strengthens correspondingly to $m(s)$ minus that exact quotient rank.

The point of (10) is the common image and its correlated response, not merely the numerical consequence (11). No existing action-floor theorem excludes this large-intersection configuration.

## The third correction remains separate

The source in (2) gives a pure quotient-plane section $v=x_1a+x_2b$. On the full three-dimensional added space, write

$$
C_2=x_1x_2E_{12}+x_1x_3E_{13}+x_2x_3E_{23},
\qquad E_{ij}\in W.
$$

With these exterior orders, the direct degree-three coefficient of $C_2v$ is

$$
E_{13}b-E_{23}a.
$$

The actual transferred obstruction on this pure curl section is therefore

$$
\boxed{
D_2v=
E_{13}b-E_{23}a
-\bigl[PT_1hT_1I(v)\bigr]_{x_1x_2x_3}.}
\tag{12}
$$

Its direct coefficient image is exactly $Wa+Wb$, while the last term is the same primitive correction from the complete transfer. For a general plane section $(u,v)$, the full ambient condition is still $D_3u+D_2v=0$. The free cubic scalar acts on $u$ and does not delete (12).

The normal-response theorem concerns the existence of rank-two sources in the first curl relation. It neither asserts that such a source satisfies (12) nor concludes that an ambient kernel consists of pure curl sections. Both distinctions are necessary when using the result in the original RC problem.

## Remaining actual realization question

A generic rank-two curl branch must supply the plane $S$, a source-dependent bad quadratic $B_3$, the at-most-two-dimensional literal product space (7), and the shared large response intersection (10), all for one full generic predecessor $C_0$. These constraints come from actual coefficient variation and dual exterior products. A free matrix-space example meeting analogous dimensions does not establish their realization.

The unresolved step is to rule out this restricted product compression for actual cohomology, or to prove that the retained third correction removes every source realizing it. The full quadratic-action lower bound alone controls products with all of $U$, whereas (7) concerns only $J_3$. Replacing that restricted space by all of $U$ would falsely convert the result into the already excluded low-image case.

## A recursive bridge to an actual even defect component

Allow the predecessor $C_0$ to vary in its full generic odd coefficient space. Suppose rank-two curl sources persist for generic $(C_0,B_1,B_2,B_3)$, as would be needed for a dominating rank-two branch. There is then a further actual consequence involving full even coefficients, not only their restricted quadratic directions.

For fixed $C_0$, let

$$
\mathcal D_2(C_0)=
\{[B]\in\mathbb P(\Lambda^2W):\dim\ker F_B\ge2\}.
$$

Equation (2) says that the generic projective coefficient plane $\mathbb P\langle B_1,B_2,B_3\rangle$ meets this closed locus. The direction is nonzero because a generic triple of coefficients is linearly independent. The projective dimension theorem therefore gives

$$
\operatorname{codim}\mathcal D_2(C_0)\le2.
\tag{13}
$$

Now add one exterior generator $z$, set $V'=W\oplus\mathbb Cz$, and write the full even cubic coefficient as

$$
F=C_0+zB\in\Lambda^3V',\qquad \dim V'=2p+2.
$$

On the generic odd lower-gap open, the cone sequence identifies

$$
H_F^{p-1}\cong\ker(F_B:A\to T).
\tag{14}
$$

Thus (13), as $C_0$ varies, proves that the closed full-coefficient locus

$$
\mathcal Y_2=
\{F\in\Lambda^3V':\dim H_F^{p-1}\ge2\}
$$

has an irreducible component $Y$ of codimension $c\le2$ which dominates the odd restriction space. In the first-failure setting $\mathcal Y_2$ is proper, since generic concentration is already known in the smaller even dimension $2p+2$. Hence $c=1$ or $2$.

The locus is invariant under $\operatorname{GL}(V')$, and the connected group preserves each of its finitely many irreducible components. Therefore the resulting $Y$ is an actual invariant coefficient component. At a general point its generic hyperplane restriction is the full generic odd predecessor, and the one-variable filtration gives

$$
\operatorname{supp}H_F\subseteq[p-1,p+3],\qquad
\dim H_F^{p-1}\ge2.
\tag{15}
$$

This is an exceptional even coefficient, not a generic counterexample in that smaller dimension.

## All coefficient derivatives constrain the exceptional module

Choose a smooth general point $F\in Y$ where every cohomology dimension is constant along $Y$, and write $H'=H_F$. For a tangent direction $\Gamma\in T_FY$ and any cohomology class, lift it locally to a cycle section $\alpha(F)$. Differentiating $F\alpha(F)=0$ gives

$$
\Gamma\alpha+F\,\partial_\Gamma\alpha=0.
$$

Thus every tangent coefficient annihilates every class in $H'$. The full cubic action therefore factors through the normal space of $Y$:

$$
\boxed{
\operatorname{rank}\left[
\Lambda^3V'\longrightarrow\operatorname{End}(H'),
\quad\Gamma\longmapsto(\Gamma\wedge-)
\right]\le c\le2.}
\tag{16}
$$

This uses variation of the full even coefficient, including the $C_0$ part. It is stronger than the quotient response (3), and follows on the actual cohomology bundle over the component, with all incoming boundaries retained.

Equation (16) forces

$$
\boxed{\Lambda^{\ge4}V'\,H'=0.}
\tag{17}
$$

Indeed, if one decomposable fourfold vector product acted nontrivially, its four degree-three subproducts would be linearly independent as operators. Multiplying a putative relation among them by the omitted vector isolates its corresponding coefficient times the nonzero fourfold product. This contradicts (16). Every degree-four form is a sum of decomposables, so all degree-four actions vanish, and then so do higher actions.

Let $A'=H'^{p-1}$ and $J'=H'^p$. Top duality and (17) give the exact literal consequence

$$
\boxed{A'A'=0,\qquad
\operatorname{Ann}_{A'}(A')=A'.}
\tag{18}
$$

For every $a,b\in A'$ and every $D\in\Lambda^4V'$, the class $Da$ vanishes, so $\operatorname{top}(Dab)=0$. The perfect ambient exterior pairing forces $ab=0$ literally. Equivalently, a nonzero product would define a complementary four-form whose first contraction space has dimension at least four, already contradicting (16). Here this is a bottom-product radical, equivalently a common quartic-action radical: the exceptional support width is four. It is not a claim that the actual quadratic coefficient family annihilates $A'$, and the concentrated-module equivalence of the two notions must not be used here.

The same full coefficient action has the literal transpose description

$$
\boxed{
\dim\operatorname{span}\{\star(aj):a\in A',\ j\in J'\}\le2.}
\tag{19}
$$

By (15), these are the only potentially nonzero complementary products for cubic action; the transpose therefore retains the entire bottom-next-degree product, rather than restricting it to $J_3$ as in (7).

There is also a generator bound from the accepted Cartan argument. The component $Y$ dominates the full odd restriction space, and its further generic quotients are full generic smaller coefficients. Their cohomology is concentrated by the first-failure hypothesis. The [moving Cartan generator argument](../../syk-r-charge-concentration-3/work/all-dimension-cartan-obstruction.md#a-conditional-moving-bound-on-every-betti-row) uses these proper quotient supports and applies to a generic coefficient on $Y$ as well: its source-target support estimates do not require the remaining quotient multiplier to be independent. It yields no generator above

$$
\left\lfloor\frac{(2p+2)-3+3}{2}\right\rfloor=p+1.
$$

Consequently $H'$ is generated in the three degrees $p-1,p,p+1$, while satisfying (17)–(19).

## Limit of the recursive bridge

A generic rank-two curl branch would thus force a genuine codimension-one or codimension-two even defect component whose entire bottom is its common product radical, whose full cubic operator space has dimension at most two, and whose generic proper quotients are concentrated. These are actual principal-cohomology requirements, not free matrix-space data.

The lower-gap factor theorem applies to this exceptional bottom and still gives a large linear-action rank. It does not contradict (19): cubic inverse forms can have large essential support, and the primitive degree-$(p+1)$ generators remain available. No result here excludes those exceptional components or controls their final primitive multiplication. Establishing their absence would exclude the dominating rank-two curl branch. The retained third equation (12), and its $D_3u$ companion for general plane sections, remain part of the ambient problem throughout.
