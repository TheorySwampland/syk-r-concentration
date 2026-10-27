# Source-plane incidence for the actual commutator

Date: 2026-10-27. Author: Lacia research team.

Status: an exact same-coefficient incidence, a universal source-centroid lemma, dimension bounds separating active from invisible quadratic strata, and a large common-isotropic-space condition retaining the actual cycles. The invisible rank-zero stratum is empty. No dimension bound for the remaining plane strata, or resulting generic corank theorem, is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. The [commuting-transport factorization](20261027-full-pair-commuting-kernel-transport.md) is an established input.

## Actual plane incidence

Put

$$
q=2s+3\ge5,\qquad N=3q-3,\qquad E=\Lambda W,
\qquad X=E^{q-3},\qquad B=E^q,
\qquad d_X=\dim X,\quad d_B=\dim B.
$$

Fix any $D\in X$ for which $D:B\to E^{2q-3}$ is invertible. Write

$$
M=D^{-1},\qquad C_a=M(a\mathbin{\cdot}):B\to B,
\qquad \Omega_D(u,v)=\int_W Duv.
\tag{1}
$$

Each $C_a$ is self-adjoint for the nondegenerate alternating form $\Omega_D$, and $C_D=I$. Three-dimensional source planes containing $D$ are parametrized by

$$
\mathcal G_D=\operatorname{Gr}(2,X/\mathbb CD),
\qquad \dim\mathcal G_D=2(d_X-3).
$$

For $P=\langle D,a,b\rangle$, set

$$
J_P=[C_a,C_b],\qquad L_P=\ker J_P,
\qquad \mathcal S_r=\{P\in\mathcal G_D:\operatorname{rank}J_P=r\}.
\tag{2}
$$

Changing the basis modulo $D$ multiplies $J_P$ by a nonzero scalar, so its rank and kernel are intrinsic. The same-$\beta$ fiber is

$$
\boxed{
\mathcal V_P=
\{[\beta]\in\mathbb P(L_P):
\beta C_a\beta=0,\quad\beta C_b\beta=0\}.
}
\tag{3}
$$

The two quadratic conditions are also independent of the chosen lifts and basis, because $\beta C_D\beta=\beta^2=0$. They retain the actual mirror cycles $z_a=C_a\beta$, $z_b=C_b\beta$: one has $Dz_a=\beta a$, $Dz_b=\beta b$, and $J_P\beta=0$ is exactly $az_b=bz_a$.

The relevant incidence is (3) intersected with the lower-gap open and, when applying full-pair conclusions, the actual full-pair maximal-rank open. These intersections can only decrease its dimension. At such a full-pair point, a plane in the source kernel also satisfies the established correction-factor bound

$$
r\le2(d_X-\kappa-1)\le2(d_X-3)
\qquad\text{if }\kappa\ge2.
\tag{4}
$$

Equation (4) is imposed only on actual generic kernel planes. It is not an arbitrary-plane rank bound.

## Universal source-centroid lemma

**Lemma.** If $N\ge2q+1$ and an endomorphism $T$ of $\Lambda^qW$ satisfies

$$
u\,T(v)=T(u)\,v\qquad(u,v\in\Lambda^qW),
\tag{5}
$$

then $T$ is scalar.

Choose an exterior monomial basis. For distinct $q$-sets $I,K$, take $i\in I\setminus K$. There is a $q$-set $J$ disjoint from $K$ and avoiding $i$, because $N-q-1\ge q$. In (5), with $u=e_I,v=e_J$, the coefficient of $e_{K\cup J}$ vanishes on the left, since that monomial omits $i$. On the right it is, up to a nonzero sign, the coefficient $T_{K,I}$. Thus all off-diagonal entries of $T$ vanish.

For disjoint $q$-sets $I,J$, equation (5) equates their diagonal entries. If $I,I'$ differ by one element, their union has size $q+1$, so a $q$-set disjoint from both exists. Their diagonal entries therefore agree as well. One-element changes connect all $q$-sets, proving the lemma.

**Corollary.** For every central-invertible $D$ in the present parameters,

$$
\boxed{
\{a\in X:\beta C_a\beta=0\text{ for every }\beta\in B\}
=\mathbb CD.
}
\tag{6}
$$

Indeed, polarization of the displayed quadratic identity gives
$uC_av+vC_au=0$. Since $q$ is odd, this is (5). The lemma applies because $3q-3\ge2q+1$ for $q\ge5$, so $C_a=\lambda I$. Then $(a-\lambda D)B=0$. A nonzero form of degree $q-3$ has a nonzero product with some $q$-form, so $a=\lambda D$.

Thus the universal constant-source kernel of $\beta M\beta$ is exactly its prescribed scalar $D$ line. This does not identify the kernel at a single generic coefficient.

## Active and invisible strata

On a fixed-rank stratum $\mathcal S_r$, the spaces $L_P$ form a vector bundle of rank $d_B-r$. Call a plane active if at least one of the mirror quadrics in (3), including its scalar components, is nonzero on $L_P$. Call it invisible if every such restricted quadric is identically zero. Write

$$
\mathcal S_r^{\mathrm{act}}\subseteq\mathcal S_r,
\qquad
\mathcal S_r^{\mathrm{inv}}=\mathcal S_r\setminus\mathcal S_r^{\mathrm{act}}.
$$

The active locus is open in $\mathcal S_r$ and the invisible locus is closed there, by restriction of the quadratic bundle map to $L_P$. Let $\mathcal I_r^{\mathrm{act}}$ and $\mathcal I_r^{\mathrm{inv}}$ be the corresponding incidences (3). A nonzero homogeneous quadric cuts projective dimension by at least one. Therefore

$$
\boxed{\begin{aligned}
\dim\mathcal I_r^{\mathrm{act}}
&\le\dim\mathcal S_r^{\mathrm{act}}+d_B-r-2,\\
\dim\mathcal I_r^{\mathrm{inv}}
&\le\dim\mathcal S_r^{\mathrm{inv}}+d_B-r-1.
\end{aligned}}
\tag{7}
$$

Empty fibers cause no difficulty. In particular, an active stratum cannot dominate $\mathbb P(B)$ if its dimension is at most $r$; an invisible stratum cannot dominate if its dimension is strictly less than $r$.

These are estimates for the same coefficient $\beta$ satisfying the linear commutator equation and both mirror quadrics. No independent choice of quadratic coefficients is made.

## Exact invisible-plane criterion

For $a,c\in X$, self-adjointness gives the identity

$$
\int_W c\,\beta C_a\beta
=\frac12\Omega_D\bigl(\beta,[C_c,C_a]\beta\bigr).
\tag{8}
$$

The bilinear form $\Omega_D(u,[C_c,C_a]v)$ is symmetric. Perfect top pairing with all $c\in X$, followed by polarization on $L_P$, proves

$$
\boxed{
P\in\mathcal S_r^{\mathrm{inv}}
\quad\Longleftrightarrow\quad
[C_c,C_a]L_P\subseteq L_P^{\perp_{\Omega_D}}
\quad\text{for every }c\in X,\ a\in P.
}
\tag{9}
$$

This is an exact characterization of the exceptional planes where the quadratic codimension in (7) disappears. In particular,

$$
\boxed{
P\in\mathcal S_r^{\mathrm{inv}}
\quad\Longrightarrow\quad
\operatorname{rank}[C_c,C_a]\le2r
\quad(c\in X,\ a\in P).
}
\tag{10}
$$

To see the bound, $L_P$ has codimension $r$ and its symplectic orthogonal has dimension $r$. Equation (9) bounds the image from $L_P$ by $r$; a complementary domain contributes at most another $r$. No nondegeneracy of $L_P$ is assumed.

Equivalently, exhibiting one pair $a\in P,c\in X$ with $\operatorname{rank}[C_c,C_a]>2r$ certifies that $P$ is active. Such a witness is a sufficient test, not an asserted universal bound.

At rank zero the exceptional locus is completely excluded:

$$
\boxed{\mathcal S_0^{\mathrm{inv}}=\varnothing.}
\tag{11}
$$

Here $L_P=B$. Invisibility would make $\beta C_a\beta$ identically zero for every $a\in P$, contradicting (6) because $P$ is three-dimensional. Thus an operator-commuting source plane still carries a genuine same-$\beta$ mirror quadratic condition. As another consequence of (6) and (8), the only operators $C_a$ commuting with the entire family $\{C_c:c\in X\}$ are scalar multiples of $I$.

## Full coefficient scope

The construction is algebraic over the central-invertible $D$ open: $M$ is regular there, the quotients $X/\mathbb CD$ form a vector bundle, and the plane and kernel constructions are relative bundles on the indicated rank strata. For a stratum allowing $D$ to vary, the same estimates (7) hold with its total base dimension. The target $(D,[\beta])$ has dimension $d_X+d_B-1$, so the respective sufficient non-dominance conditions become

$$
\dim\mathcal S_r^{\mathrm{act}}\le d_X+r,
\qquad
\dim\mathcal S_r^{\mathrm{inv}}<d_X+r.
\tag{12}
$$

If these inequalities were established for every rank permitted by (4), no generic full-pair kernel could contain a three-plane through $D$. That would give $\kappa\le1$, and parity would select the minimal permitted corank. The present note does not prove these stratum-dimension inequalities. Its unconditional conclusions are the centroid lemma, the same-coefficient incidence bounds, the exact criterion (9), and the empty invisible rank-zero stratum.

## Common isotropic space containing the actual cycles

There is a further geometric restriction at a generic full pair. Use the canonical decomposition from the [transport theorem](20261027-full-pair-commuting-kernel-transport.md#actual-multiplication-commutator):

$$
Q=\overline X\oplus B,\qquad
\Omega=-\overline\omega\oplus\Omega_D,
\qquad m=\dim\overline X=d_X-\kappa-1.
$$

Here $\widetilde K=\ker(\beta M\beta)$, $\overline X=X/\widetilde K$, and $R(a)=C_a\beta$. Regard $\beta$ as the vector $(0,\beta)$ of $Q$. For every $a\in\widetilde K$, the transport operator satisfies

$$
\boxed{T_{(a,Ra)}\beta=Ra\in B.}
\tag{13}
$$

Indeed, its $B$ component is $C_a\beta=Ra$. Its other component is $-F_a^*\beta$. For every $c\in X$,

$$
\overline\omega([c],F_a^*\beta)
=\int_W(aRc-cRa)\beta=0:
$$

the first term is $-\omega(a,c)=0$, and the second vanishes because $\beta Ra=0$.

Let $\mathcal A$ be the commutative unital algebra generated by the transport operators, and put $I=\mathcal A\beta$. Every element of $\mathcal A$ is $\Omega$-self-adjoint, since its generators commute and are self-adjoint. For $P,Q\in\mathcal A$,

$$
\Omega(P\beta,Q\beta)=\Omega(\beta,PQ\beta)=0.
$$

The last equality follows because $PQ$ is self-adjoint and $\Omega$ is alternating. Thus $I$ is invariant and isotropic, and (13) gives

$$
\boxed{Z:=R(\widetilde K)\subseteq I\cap B.}
\tag{14}
$$

The commuting self-adjoint operators admit a common invariant Lagrangian $\mathcal L$ containing $I$. To prove this directly, descend to the symplectic quotient $I^\perp/I$. A commuting family over $\mathbb C$ has a common eigenvector. Its line is isotropic, its orthogonal is invariant by self-adjointness, and induction on the symplectic dimension constructs an invariant Lagrangian in that quotient. Its inverse image gives $\mathcal L$.

Set $U=\mathcal L\cap B$. Since $B$ has codimension $m$ in $Q$, one obtains

$$
\boxed{\begin{aligned}
Z&\subseteq U,\\
\dim U&\ge\frac{d_B-m}{2}>\frac{7d_B}{16},\\
\int_W a u v&=0
\qquad(a\in\widetilde K,\ u,v\in U).
\end{aligned}}
\tag{15}
$$

For the strict inequality, use $m<d_X<d_B/8$. For the last assertion, the defining transport identity gives $\int_W auv=\Omega(T_{(a,Ra)}u,v)$; this vanishes because $\mathcal L$ is invariant and isotropic. In particular, $U$ contains $\beta$ and the same actual cycles $C_a\beta$ occurring in (3). No independent choice of cycle vectors is made.

If $\kappa\ge2$, define

$$
t_0=\left\lceil\frac{d_B-d_X+3}{2}\right\rceil.
$$

Every three-plane $P\subseteq\widetilde K$ through $D$ then lies in the closed locus

$$
\boxed{
\mathcal H_{t_0}
=\{P\in\mathcal G_D:\text{some }U\in\operatorname{Gr}(t_0,B)
\text{ satisfies }\Omega_a|_U=0\text{ for all }a\in P\},
\quad \Omega_a(u,v)=\int_W auv.
}
\tag{16}
$$

Closedness follows from the simultaneous isotropy equations and properness of the Grassmannian projection. The space in (15) can be trimmed to dimension $t_0$ while retaining $Z$: indeed $\dim Z=\kappa+1\le d_X<t_0$. Thus one may also retain the linear incidence conditions $\beta,C_a\beta,C_b\beta\in U$ for $P=\langle D,a,b\rangle$, in addition to both mirror quadrics.

Accordingly the strata in (7) and (12) may be restricted to $\mathcal H_{t_0}$ when excluding generic kernels with $\kappa\ge2$. This is an actual exterior-form restriction, not an assertion about three independent arbitrary alternating matrices. No dimension estimate for this restricted locus is proved here. Also, $U$ need not be invariant under the operators $C_a$: the off-diagonal transport blocks can leave $B$. The argument supplies common isotropy and containment of the actual cycles, not a primitive flag preserved by the exterior multiplication operators.
