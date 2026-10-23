# Constant relation in the rank-five source locus

Date: 2026-10-23. Author: Lacia research team. Status: proved structural restriction on the actual source space, awaiting independent review. The unit entry and compatibility continuation were read in full. No finite exterior instance, numerical rank computation, or enumeration was used. This does not exclude compatibility rank five or prove RC.

The subsequent [zero-compatibility witness](paired-cube-zero-compatibility-witness.md) makes the subspace $M_0$ below zero on a nonempty intersecting open. On that open, the theorem describes the rank-five locus in the entire common-column source space $M$.

## Actual source space

Use the simultaneous generic setup of the [high-rank compatibility criterion](high-rank-compatibility-criterion.md). Thus $q=2s+3\ge5$, $\dim W=3q-1$, $E=\Lambda W$, $L=\langle Q_1,Q_2,Q_3,Q_4\rangle$, $Q_1=\omega$, and $H=\omega^{s-1}$. Fix $(\beta,\omega,L)$ on all its stated opens. The actual common-column source space is the vector space

$$
M=\{[a]\in H_\beta^{q+1}:[Q_iHa]=0\text{ for every }i\}.
\tag{1}
$$

For a cycle representative $a$, the unique division primitives satisfy

$$
\beta b_i=Q_iHa,\qquad b_i\in E^{q-2},\qquad
k_{ij}(a)=Q_i b_j-Q_j b_i.
\tag{2}
$$

Uniqueness uses injectivity of $\beta$ on $E^{q-2}$. These primitives depend linearly on $a$. A boundary change $a\mapsto a+\beta v$, $v\in W$, changes $b_i$ to $b_i+Q_iHv$, so every literal $k_{ij}$ is unchanged. Hence, with $F=\mathbb C^4$, there is a well-defined linear map

$$
K:M\longrightarrow\operatorname{Hom}(\Lambda^2F,E^q),
\qquad K_a(e_i\wedge e_j)=k_{ij}(a).
\tag{3}
$$

Its values are $\beta$-cycles. Ideal avoidance makes their literal linear relations identical to their cohomological relations. Put $M_0=\ker K$ and $V=M/M_0$; write $K_v$ for the induced compatibility map. The earlier criterion says that every nonzero $v\in V$ has rank five or six, and any relation of a rank-five map is a nondegenerate bivector.

## Finite relation theorem

**Theorem.** The rank-five locus in $\mathbb P(V)$ is a finite disjoint union

$$
\boxed{\qquad
D_5=\coprod_{[\nu]\in S}\mathbb P(V_\nu),
\qquad
V_\nu=\{v\in V:K_v(\nu)=0\},
\qquad}
\tag{4}
$$

where $S\subset\mathbb P(\Lambda^2F)$ is finite and each $\nu$ is nondegenerate. Every nonzero source in $V_\nu$ has the same unique relation line $\mathbb C\nu$. The set $S$ may be empty. If $V\ne0$ and no rank-six source occurs, then $S$ consists of one point and $V_\nu=V$.

To prove this, consider the closed projective incidence

$$
Z=\{([v],[\nu])\in\mathbb P(V)\times\mathbb P(\Lambda^2F):K_v(\nu)=0\}.
\tag{5}
$$

Its image under the second projection is closed and projective. It avoids the Klein quadric

$$
\mathcal Q=\{[\nu]:\nu\wedge\nu=0\},
\tag{6}
$$

because a decomposable relation would collapse all compatibility and force $v=0$. The complement $\mathbb P(\Lambda^2F)\setminus\mathcal Q=D_+(\operatorname{Pf})$ is affine. A projective subvariety of an affine variety has dimension zero, so this image is a finite set $S$.

The fiber over $[\nu]$ is exactly $\mathbb P(V_\nu)$, a projective linear subspace. Distinct such subspaces are disjoint: a common nonzero vector would have two independent relations and therefore compatibility rank at most four. This proves (4). If these subspaces cover all of $\mathbb P(V)$, its irreducibility forces one of them to equal the whole space, proving the last assertion. Equivalently, on each rank-five component the regular kernel-line map is constant; regularity follows from its fixed one-dimensional kernel.

## Product polarization

Intersect with the generic coefficient open in [actual compatibility product identity](actual-compatibility-product-identity.md). For one $[\nu]\in S$, let $M_\nu\subset M$ be the inverse image of $V_\nu$, and choose a linear section of cycle representatives. The product identity gives, for every $a\in M_\nu$,

$$
\sum_{i<j}\nu_{ij}b_i(a)b_j(a)=0.
\tag{7}
$$

Applying (7) to $a+a'$ and subtracting its values at $a$ and $a'$ proves the mixed identity

$$
\sum_{i<j}\nu_{ij}
\bigl(b_i(a)b_j(a')+b_i(a')b_j(a)\bigr)=0
\qquad(a,a'\in M_\nu).
\tag{8}
$$

After one change of basis in $F$, the fixed relation on this entire source component is $k_{12}+k_{34}=0$, and (7) is $b_1b_2+b_3b_4=0$. The statement concerns actual source components, including fibers that also contain rank-six sources. It neither removes these components nor excludes the rank-six complement. It also leaves the rank-zero source space $M_0$ intact and does not supply the unresolved $H$-cycle lift of the primitive products.
