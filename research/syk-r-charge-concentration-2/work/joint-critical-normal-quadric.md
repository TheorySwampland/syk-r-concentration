# Joint critical normal quadric

Date: 2026-10-25. Author: Lacia research team. Status: an actual common-coefficient codimension gain and a filtered repair inequality, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The [normal-rank theorem](dual-gram-normal-rank-gap.md) controls the source derivative of the actual dual Gram form. On the kernel of that form, these normal matrices are exactly the quadrics expressing the second critical equation with the **same** coefficient. Their minimum rank therefore gives a new coefficient-codimension gain, beyond the one-sided dual-rank incidence. The resulting theorem is proved on the minimum source stratum. The large thick-filtration family remains unresolved, but an exact repair inequality identifies the mixed rank required there.

## Actual mixed operator

Let $q=2p+5\ge31$, let $U$ be symplectic of dimension $6p+10$, and set

$$
\mathcal A=\Lambda^{2p}U/\mathbb CL^p,
\qquad
\mathcal C=\Lambda^{2p+4}U,
\qquad
\mathcal P=P_U^{2p+6}.
\tag{1}
$$

Write the actual bilinear row as

$$
T_a(\delta)=R_\delta(a),
\qquad
L^{p-1}T_a(\delta)=\Pi_{L^{p-1}\mathcal P}(a\delta).
\tag{2}
$$

For $Q(z,z')=\int_U L^{p-1}zz'$, define

$$
D_a=T_a^*QT_a,
\qquad
G_\delta=R_\delta^*QR_\delta,
\qquad
z=T_a\delta.
\tag{3}
$$

Exterior duality identifies the two critical equations with the literal products

$$
D_a\delta=az=0,
\qquad
G_\delta a=\delta z=0.
\tag{4}
$$

The common-coefficient mixed operator is

$$
N_{a,\delta}:\mathcal C\longrightarrow\mathcal A^*,
\qquad
N_{a,\delta}(\gamma)
=\gamma z+\delta T_a\gamma.
\tag{5}
$$

Its adjoint is the actual map

$$
N_{a,\delta}^*(b)=bz+aR_\delta b.
\tag{6}
$$

Indeed, pairing (5) with $b$ and using the primitive projection gives

$$
\int_U b\,N_{a,\delta}(\gamma)
=\int_U\gamma\bigl(bz+aR_\delta b\bigr).
\tag{7}
$$

In particular, no independent multiplier has replaced either occurrence of $\delta$.

## The normal quadratic system

Fix a nonzero source $a$, and put $K_a=\ker D_a$. On this coefficient subspace, the first equation in (4) holds identically. For every source variation $b\in\mathcal A$, define the actual quadratic form

$$
q_{a,b}(\gamma)
=Q(T_a\gamma,T_b\gamma)
=\int_U b\,\gamma T_a\gamma,
\qquad \gamma\in K_a.
\tag{8}
$$

Its polarization is the source derivative of the dual Gram matrix,

$$
\mathscr B_{a,b}(\gamma,\gamma')
=Q(T_a\gamma,T_b\gamma')
+Q(T_b\gamma,T_a\gamma'),
\qquad\gamma,\gamma'\in K_a.
\tag{9}
$$

Thus the joint critical fiber over $a$ is exactly

$$
\boxed{
\{\delta:D_a\delta=0,\ G_\delta a=0\}
=\{\delta\in K_a:q_{a,b}(\delta)=0\text{ for every }b\in\mathcal A\}.
}
\tag{10}
$$

Moreover, the Jacobian of the system (8) at $\delta\in K_a$ is precisely the restriction of (5):

$$
(\partial_\gamma q_{a,b})(\delta)
=\mathscr B_{a,b}(\delta,\gamma)
=\langle b,N_{a,\delta}(\gamma)\rangle,
\qquad\gamma\in K_a.
\tag{11}
$$

If $a$ lies on a smooth constant-rank source stratum $Z$ for $a\mapsto D_a$, every tangent direction $b\in T_aZ$ satisfies $\mathscr B_{a,b}|_{K_a^2}=0$. Consequently the common-cycle system (8) takes values in the conormal of the source rank stratum. Its Jacobian is additional data, rather than a restatement of the number $\operatorname{rank}D_a$.

## A quadric rank lemma

Let $E$ be a vector space and let $\mathcal Q\subseteq\operatorname{Sym}^2E^*$ be a linear system of dimension $h$ in which every nonzero form has rank at least $R$. Then its common affine zero locus has codimension at least

$$
\boxed{\min\left(h,\left\lfloor\frac{R+1}{2}\right\rfloor\right).}
\tag{12}
$$

Choose $m\le h$ independent forms with $R\ge2m-1$. If their common zero locus had a component of codimension $c<m$, the $m$ gradients would be linearly dependent at a general point of that component. Such a point lies in the radical of some nonzero combination of the forms. The incidence of a projective combination and a point in its radical has dimension at most

$$
(m-1)+\dim E-R.
$$

Hence the component would have codimension at least $R-m+1\ge m$, a contradiction. This proves that the selected $m$ quadrics have codimension $m$, and then gives (12).

The same incidence supplies a useful Jacobian bound. Let $J_x:E\to\mathcal Q^*$ be the Jacobian of the full quadratic system at $x$. For $0\le s<h$,

$$
\boxed{
\operatorname{codim}_E\{x:\operatorname{rank}J_x\le s\}
\ge R-s.
}
\tag{13}
$$

Indeed, over such a point the projective space of combinations with vanishing gradient has dimension at least $h-s-1$. The incidence of all combination radicals has dimension at most $h-1+\dim E-R$. Subtracting the fiber dimension proves (13). Neither argument assumes that the coefficient of a quadric is generic.

Applied to the actual system (8), the lemma gives the following bridge. If $\operatorname{rank}D_a=r$ and an $h$-dimensional subspace of its normal quadratic system has minimum matrix rank $R$, then the joint critical coefficient fiber has codimension at least

$$
\boxed{
r+\min\left(h,\left\lfloor\frac{R+1}{2}\right\rfloor\right)
}
\tag{14}
$$

in the full actual coefficient space $\mathcal C$. This is the common-coefficient gain missing from an incidence estimate using only $D_a\delta=0$.

## Actual gain on the minimum source stratum

Let

$$
r_0=\binom{q+5}{4},
\qquad
R_q=4\binom{q+3}{3},
\qquad
s_q=2\binom{q+3}{3},
\qquad
g_q=\frac32(q-5)(q+2).
\tag{15}
$$

The [minimum-rank classification](minimum-dual-rank-locus.md) gives the source stratum

$$
Z_0=\operatorname{IG}(q-5,U),
\qquad
\dim Z_0=g_q,
\qquad
\operatorname{rank}D_a=r_0\quad([a]\in Z_0).
\tag{16}
$$

At every such source, the actual normal-rank theorem says that every nonzero form in the normal system (9) has rank at least $R_q$. The dimension of that system is the normal-space dimension

$$
h_q=\dim\mathcal A-g_q-1,
$$

which is larger than $s_q$. An elementary verification uses $k=q-5$ and $\binom{3k+10}{k}\ge\binom{3k+10}{3}$; six times the resulting lower bound for $h_q-s_q$ is

$$
25k^3+192k^2+371k+36>0.
\tag{17}
$$

The bridge (14), with $R_q=2s_q$, therefore gives codimension at least $r_0+s_q$ for every fixed-source joint fiber. Allowing the projective isotropic source to move costs $g_q$ parameters. The full actual even-coefficient locus admitting any such source has codimension at least

$$
\boxed{
\binom{q+5}{4}
+2\binom{q+3}{3}
-\frac32(q-5)(q+2).
}
\tag{18}
$$

The previous one-sided estimate omitted the middle positive term. Equation (18) uses the same actual coefficient in both products of (4). It remains valid if one additionally requires $z\ne0$, and the proof itself does not need to discard the $z=0$ branch.

There is a corresponding bound for small mixed rank. For $0\le s<h_q$, equations (11) and (13) imply that the coefficient locus admitting a source in $Z_0$ with

$$
D_a\delta=0,
\qquad
\operatorname{rank}\bigl(N_{a,\delta}|_{K_a}\bigr)\le s
$$

has codimension at least

$$
\boxed{r_0+R_q-s-g_q.}
\tag{19}
$$

One may also impose $G_\delta a=0$ in (19); doing so cannot decrease its codimension. Thus the actual mixed Jacobian, rather than only the one-sided dual Gram, has a quantitative rank-stratum estimate on this source orbit.

If the symplectic quotient $U$ varies with the source line in the secondary problem, the established surjective map from the full coefficient to $\delta$ permits the usual subtraction of the line dimension $N-1$, where $N=3q-3$. No choice of Darboux partner adds parameters.

## Filtered repair inequality

The preceding normal-rank theorem is not available on the whole thick-filtration family. There is nevertheless an exact necessary inequality on any joint incidence over a prescribed linear source space.

Fix a linear subspace $S\subseteq\mathcal A$ of dimension $f$. Let $Y$ be a smooth joint-critical incidence stratum with nonzero $a\in S$, and work at a point where its projection to the actual coefficient image has surjective differential. Let $T\subseteq\mathcal C$ be the tangent to that image, of codimension $c$. Put

$$
K=\ker D_a,
\qquad
m=\operatorname{rank}(N_{a,\delta}|_K),
\qquad
n_S=\operatorname{rank}(N_{a,\delta}^*|_S),
\tag{20}
$$

$$
h_S=\dim\bigl(S\cap\ker N_{a,\delta}^*\cap\ker G_\delta\bigr).
\tag{21}
$$

Then

$$
\boxed{c\ge m+n_S-f+h_S\ge m+n_S-f+1.}
\tag{22}
$$

To prove this, take $\gamma\in T\cap K$ and choose a tangent lift $(b,\gamma)\in T_{(a,\delta)}Y$, with $b\in S$. Differentiating the two literal equations (4) gives

$$
G_\delta b+N_{a,\delta}\gamma=0,
\qquad
N_{a,\delta}^*b+D_a\gamma=0.
\tag{23}
$$

Because $\gamma\in K$, the second equation places $b$ in $S\cap\ker N_{a,\delta}^*$. The first equation therefore implies

$$
\dim N_{a,\delta}(T\cap K)
\le f-n_S-h_S.
\tag{24}
$$

On the other hand, intersecting $K$ with a codimension-$c$ tangent space can reduce the image rank by at most $c$, so the left side of (24) is at least $m-c$. This proves the first inequality in (22).

The source itself belongs to the intersection in (21): $G_\delta a=0$ and

$$
N_{a,\delta}^*a=2az=0.
$$

Since $a\ne0$, one has $h_S\ge1$, proving the final inequality. This is the radial saving that would also appear after projectivizing the source.

For $S=\mathcal A$, $n_S=\operatorname{rank}N_{a,\delta}\ge m$, and (22) in particular gives

$$
2m\le\dim\mathcal A+c-1.
\tag{25}
$$

For a fixed thick filtration $S=\mathscr F_r(V)$, the actual source dimension in (22) is instead $f=\dim\mathscr F_r(V)$. Allowing the Lagrangian to vary can be handled on its incidence bundle and costs at most its Grassmannian dimension. The inequality retains the common coefficient and the source repair, rather than estimating the mixed operator as an arbitrary matrix.

## Combination with the actual free equation

The repair inequality can be combined with the remaining coefficient equations without charging the radical fiber twice. This gives a direct sufficient criterion for excluding a prescribed pure even secondary source family.

Return to the line splitting of the actual secondary problem,

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad H=(L+xy)^p,
\qquad
\eta=\beta+x\alpha+y\delta+xy\varepsilon,
\tag{26}
$$

and restrict to a nonforced source $c=xa$, with $a\in S$. The primitive output is a nonzero scalar multiple of $z=R_\delta a$. The actual global kernel equations imply $\delta z=0$, while the generic radical identity $cd=0$ implies $az=0$. Thus every such generic secondary source lies in the joint incidence (4). The equation $\beta z=0$ may be dropped for the present upper bound.

The remaining actual equations are affine in $(\alpha,\varepsilon)$, with linear part

$$
(\alpha,\varepsilon)\longmapsto(\alpha z,\varepsilon z).
\tag{27}
$$

Let $\rho(z)$ be its rank. Its right sides are the actual expressions involving $\beta$, $\delta$, and the other components of $H^{-1}\eta c$, as retained in the [even-block analysis](source-factor-even-block-barrier.md#actual-block). No offset is discarded. For fixed $(a,\delta,\beta)$, these equations either have no solution or impose exactly $\rho(z)$ independent affine conditions.

Take a conical smooth joint-incidence stratum on which all ranks in (20)–(21), the free rank $\rho$, and the coefficient-projection fiber dimension $k$ are constant. The affine source fiber tangent lies in

$$
S\cap\ker G_\delta\cap\ker N_{a,\delta}^*.
$$

Therefore $k\le h_S$. After projectivizing the nonzero source, that fiber has dimension $k-1$. Allowing the independent coefficient $\beta$ adds its whole parameter dimension. Imposing (27) then gives full-coefficient bad-image codimension at least

$$
c+\rho-k+1.
$$

Using (22) and $k\le h_S$ proves the actual combined bound

$$
\boxed{
\operatorname{codim}_{\eta}(\text{bad image at the fixed line and }S)
\ge m+n_S+\rho-f+1.
}
\tag{28}
$$

The radical dimension has canceled through the fiber estimate. Adding $\rho$ directly to an already projected coefficient codimension, without retaining that fiber, would not justify (28).

For a family of source spaces $S$ of parameter dimension $g$, and a moving source line of dimension $N-1$, a sufficient uniform exclusion criterion is consequently

$$
\boxed{m+n_S+\rho>f+g+N-2.}
\tag{29}
$$

For the fixed thick filtration $S=\mathscr F_r(V)$ one has $g=0$. If its Lagrangian $V$ also varies, one may take $g=n(n+1)/2$, where $\dim U=2n$. A uniform bound (29) on the relevant actual joint strata, after restriction to the established row-injective open, would exclude every such nonforced pure even secondary source. Finite algebraic stratification then removes the proper coefficient-image closures.

Equation (29) is a sufficient criterion, not a proved lower bound for the three ranks on the thick family. It does, however, retain the same even coefficient, the source repair, and the actual free affine equations in one dimension estimate.

## Remaining target

The note proves a positive common-coefficient gain on the minimum source stratum and a necessary mixed-rank inequality on every prescribed linear source family. For the [severe thick-filtration cone](thick-lagrangian-dual-rank-cone.md), no uniform lower bound for $m+n_S$ strong enough to contradict (22) has been obtained. Nor has a minimum-rank theorem for its full normal quadratic system been proved.

Those are now precise actual targets, with (29) giving their direct connection to the remaining free coefficient equations. A source-only bound on $\operatorname{rank}D_a$ does not supply them, and no conclusion about generic exclusion of the near-middle thick family, the whole secondary kernel, or RC is claimed here.
