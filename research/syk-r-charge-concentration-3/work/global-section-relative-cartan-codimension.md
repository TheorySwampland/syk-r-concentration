# Relative codimension for the actual Cartan equation

Date: 2026-10-28. Status: the relative bad-vector bound, conormal incidence, homogeneous cycle dichotomy, and affine Cartan consequence below are proved. The conclusions retain the alternative that every fixed-source cycle is zero on the free first fiber; that alternative is not identified with vanishing of the Cartan class. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. This note extends the volume-shadow argument in [global-section-two-kernel-volume.md](global-section-two-kernel-volume.md). It uses symbolic exterior identities and algebraic incidence only, with no finite physical parameter enumeration or numerical rank certificate. Earlier notes remain unchanged.

## Volume-type response and the relative quotient

Put $p=2s\ge4$, $N=3p+2$, and

$$
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1},
\qquad
\mathcal A=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
\qquad E=\Lambda W.
$$

Let $\lambda\in\mathcal A^*$ be supported on one space $U\subset W^*$ of dimension $m$, with a nonzero volume component of degree $m$. The two cases needed here are

$$
\begin{array}{c|c|c}
\text{type}&m&\text{volume component}\\\hline
\text{pure critical}&p&\lambda_a\in\Lambda^pU\\
\text{mixed odd volume}&p+1&\lambda_b\text{ or }\lambda_c\in\Lambda^{p+1}U.
\end{array}
\tag{1}
$$

All other components of the tuple are supported on the same $U$. Normalize the selected volume component to $\Omega$.

Set

$$
N_\lambda=\partial\lambda
=\{\iota_w\lambda:w\in W\}\subseteq\mathcal E^*,
\qquad
F=N_\lambda^\perp=\ker f_\lambda,
$$

$$
f_\lambda(\tau)(v)=\lambda(v\tau),
\qquad\rho_v(\tau)=v\tau.
$$

The volume component makes $\dim N_\lambda=m$. Restriction identifies $F^*=\mathcal E^*/N_\lambda$.

For $v\ne0$, the annihilator of the raw wedge kernel is exactly

$$
A_v:=\operatorname{ann}(\ker\rho_v)
=\{\eta\in\mathcal E^*:\iota_v\eta_g=0\text{ in every slot}\}.
\tag{2}
$$

If $\pi:\mathcal E^*\to F^*$ is restriction, then

$$
\boxed{\pi(A_v)=\operatorname{ann}_{F^*}(F\cap\ker\rho_v).}
\tag{3}
$$

This is the exact relative gradient space for a function on $F$ which factors through $\rho_v|_F$.

## A projected contraction rank

**Lemma.** Let $U\subset W^*$, let $d\ge2$, and let $\mu\in\Lambda^dW^*$ have nonzero class modulo $\Lambda^dU$. Then

$$
\boxed{\operatorname{rank}
\left[v\longmapsto\iota_v\mu\bmod\Lambda^{d-1}U\right]\ge d-1.}
\tag{4}
$$

**Proof.** Choose a basis adapted to $U$ and a nonzero monomial coefficient $\mu_I$ whose $d$-element support $I$ contains an outside basis covector $b$. For each $i\in I\setminus\{b\}$, use the contraction column dual to $i$ and the output monomial row $I\setminus\{i\}$. Every selected output contains $b$ and survives the quotient.

The diagonal entries are $\pm\mu_I\ne0$. If $j\ne i$ is another selected column, then $j$ already belongs to $I\setminus\{i\}$, so contraction in $j$ cannot produce that output monomial. The selected off-diagonal entries are zero. This gives a nonzero diagonal minor of size $d-1$. $\square$

This is a uniform symbolic minor argument, not an assembly of any exterior instance.

## The bad-vector locus of one relative conormal class

For a nonzero class $[\mu]\in\mathcal E^*/N_\lambda$, define

$$
\operatorname{Bad}([\mu])
=\{v\ne0:\iota_v\mu\in\iota_vN_\lambda\}.
\tag{5}
$$

It is independent of the representative of $[\mu]$. It is a constructible conic locus; codimension below means codimension of its closure in $W$. Equations (2)--(3) give the exact equivalence

$$
\boxed{v\in\operatorname{Bad}([\mu])
\quad\Longleftrightarrow\quad[\mu]\in\pi(A_v).}
\tag{6}
$$

**Theorem.** Every nonzero relative class satisfies

$$
\boxed{\operatorname{codim}_W\overline{\operatorname{Bad}([\mu])}
\ge m-2.}
\tag{7}
$$

**Proof.** Consider the component of $\mu$ in the selected volume slot; it has degree $m-1$. If this component does not lie in $\Lambda^{m-1}U$, membership in (5) requires its contraction to lie in $\Lambda^{m-2}U$. Equation (4) puts the bad locus inside a linear kernel of codimension at least $m-2$.

Otherwise that component is $\iota_{w_0}\Omega$ for a unique projected vector $w_0\in U^*$. Subtract $\iota_{w_0}\lambda\in N_\lambda$ and call the new representative $\mu'$. Its volume-slot component is zero, and $\mu'\ne0$ because the relative class is nonzero.

In this case the bad locus is exactly the ordinary joint vector annihilator of $\mu'$. Indeed, for $v|_U\ne0$, an equality $\iota_v\mu'=\iota_v\iota_w\lambda$ forces $\iota_v\iota_w\Omega=0$. Thus the projections of $v,w$ to $U^*$ are proportional, making every component on the right zero. If $v|_U=0$, the right side is zero from the outset. Conversely $\iota_v\mu'=0$ always satisfies (5).

A nonzero exterior $d$-form has contraction rank at least $d$. Every nonzero component of $\mu'$ has degree at least $p-1$, so this joint annihilator has codimension at least $p-1\ge m-2$. This proves (7). $\square$

In particular, the bounds are $p-2$ in the pure case and $p-1$ in the mixed case. In the pure case, after the volume component has been removed, only higher-degree noncritical components remain and their ordinary bound is even stronger; the projected-contraction case is the limiting one.

The estimate for one class is sharp as linear algebra. Take only one volume slot, choose $b\notin U$ and a decomposable $\rho\in\Lambda^{m-2}U$, and put $\mu=b\wedge\rho$ in its omitted-dual slot. The bad locus has dense part given by $\iota_v\rho=0$ and $v|_U\ne0$, so its closure has codimension $m-2$. This example concerns the conormal estimate only and does not construct an actual transport or global section.

## A small relative conormal misses a generic vector

**Corollary.** For every linear subspace $C\subseteq F^*$ with

$$
\dim C\le m-2,
$$

one has

$$
\boxed{C\cap\pi(A_v)=0\quad\text{for generic }v\in W.}
\tag{8}
$$

**Proof.** Choose a linear lift of $C$ to $\mathcal E^*$. Over $\mathbb P(C)$, the constructible incidence (5) has fibers of dimension at most $N-(m-2)$. Its total dimension is at most

$$
(\dim C-1)+N-(m-2)\le N-1.
$$

Its projected closure is therefore proper in $W$. Equation (6) gives (8). Rank stratification of the linear contraction matrix makes this an algebraic constructible incidence even where its image rank changes; no unwarranted closedness of (5) is used. $\square$

## The homogeneous relative cycle dichotomy

Let $Q_v:\mathcal E\to Y_0$ be a collection of homogeneous quadratic maps, polynomial in $v$, with finite-dimensional target $Y_0$. Assume each map factors through the actual raw wedge map $\rho_v$. Restrict it to $F$.

**Theorem.** Exactly the following alternative is relevant:

$$
\boxed{
\text{either }Q_v|_F=0\text{ for every }v,
\quad\text{or}\quad
\operatorname{codim}_F\bigcap_v\{Q_v|_F=0\}\ge m-1.
}
\tag{9}
$$

**Proof.** Suppose an irreducible component $X$ of the common zero locus has codimension $c\le m-2$. At a general smooth point $\sigma\in X$, all scalar restricted differentials belong to the relative conormal $N^*_\sigma X\subset F^*$ of dimension $c$. Since $Q_v$ factors through $\rho_v$, they also belong to $\pi(A_v)$. Equation (8) makes them zero for generic $v$, and polynomial dependence makes them zero for every $v$.

Thus all restricted cycle gradients vanish on a dense subset of $X$. They are linear in $\sigma$, so their common radical $R\subseteq F$ is a linear subspace containing $X$, with $\operatorname{codim}_F R\le c$. Symmetry of the polarized quadratics makes every gradient value annihilate $R$.

Apply (8) again, now to the fixed space $R^\perp\subset F^*$ of dimension at most $c$. Every restricted gradient everywhere lies both in this space and in $\pi(A_v)$. Hence every gradient is zero for generic $v$, then for every $v$. Homogeneous quadraticity gives $Q_v|_F=0$ for all $v$.

Therefore a component of codimension at most $m-2$ is possible only in the first alternative of (9), proving the theorem. $\square$

All scalar cycle coordinates and their coefficients in $v$ form a finite-dimensional polynomial collection. The common radical and zero locus above are therefore ordinary finite-type algebraic objects, despite the notation ranging over every $v$.

## The actual Cartan potential

For a fixed actual source with a coefficient-linear transport $T_k$, the quadratic cycle has the required form

$$
Q_{k,v}(\sigma)=F_{v\sigma}T_k(v\sigma).
\tag{10}
$$

The common actual base quotient is retained in this expression. If $\mathcal P_k|_F$ denotes its quadratic Cartan potential, its zero locus is contained in the cycle zero locus, because multiplication by the universal vector is a well-defined linear operation on the Cartan quotient.

Consequently, unless every cycle in (10) vanishes on $F$,

$$
\boxed{
\operatorname{codim}_F\{\mathcal P_k|_F=0\}\ge
\begin{cases}
p-1,&\lambda\text{ pure critical volume},\\
p,&\lambda\text{ mixed odd volume}.
\end{cases}}
\tag{11}
$$

The transport can be the generalized actual lift with a response defect, provided the quadratic leading term on $F=\ker f_\lambda$ is the same actual expression (10). No assertion that the Cartan class is determined by its cycle is used.

## The inhomogeneous affine equation is a separate step

Let $\tau_0+F$ be a genuine affine first-compatible fiber for one fixed source. Its first correction is uniquely affine in $\sigma\in F$. Write the complete second obstruction there as

$$
\Theta(\sigma)=\Theta_2(\sigma)+\Theta_1(\sigma)+\Theta_0,
\tag{12}
$$

with values in the same fixed Cartan quotient. Its homogeneous quadratic cycle is assumed to be (10) restricted to $F$, as in the exact second-jet formula. The constant first term determines $\tau_0$ and is not discarded.

**Theorem.** If the cycles (10) are not all zero on $F$, every component of the full affine zero locus $\{\Theta=0\}$ has codimension at least $m-1$ in $F$.

**Proof.** Let $X\subseteq F$ be an irreducible component of the affine zero locus. Form the dilation family

$$
\mathfrak X=\overline{\{(t\sigma,t):\sigma\in X,\ t\ne0\}}
\subseteq F\times\mathbb A^1.
$$

It is irreducible of dimension $\dim X+1$. Its coordinate ring is torsion-free over $\mathbf k[t]$, hence flat. Its special fiber is nonempty, since scaling any fixed point of $X$ approaches the origin. Equivalently this is the Rees degeneration for the total-degree filtration. The support of the special fiber is a cone of dimension $\dim X$; minimal components of the nonzero principal equation $t=0$ have codimension one in this finite-type irreducible family.

Each coordinate of (12) vanishes on $X$. The polynomial

$$
\Theta_2(y)+t\Theta_1(y)+t^2\Theta_0
$$

therefore vanishes on $\mathfrak X$, since it equals $t^2\Theta(y/t)$ for $t\ne0$. On the special fiber only $\Theta_2$ remains. Thus its support, of dimension $\dim X$, is contained in the zero locus of the leading Cartan potential and hence in the cycle zero locus from (9).

If those cycles are nonzero, (9) bounds this dimension by $\dim F-(m-1)$. Therefore $\operatorname{codim}_F X\ge m-1$, as claimed. $\square$

The degeneration uses all leading equations simultaneously and preserves the dimension of the chosen affine component. It does not infer a codimension statement for the inhomogeneous equation merely from individual leading monomials or discard its lower-degree corrections.

## Exact consequence and limitation

For a fixed actual volume-type response and its first-compatible affine fiber, a full global fiber of relative codimension at most $p-2$ in the pure case, or at most $p-1$ in the mixed case, forces every leading cycle to vanish on the corresponding linear free fiber. The same bounds apply directly to a homogeneous Cartan zero locus there.

What follows from that cycle identity still depends on the actual source family and paired transport. The theorem itself does not replace it by a Cartan boundary, does not make a moving source fixed, and does not prove unrestricted global-section vanishing or RC. All statements are geometric over an algebraic closure of the characteristic-zero coefficient field and remain valid under coefficient-field extension.
