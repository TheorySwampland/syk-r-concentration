# Euler obstruction and collision continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**, with all its original quantifiers retained. This natural batch closes at Owner's requested weekly-quota threshold. It records an obstruction to a proposed full-linearity argument, an exact conditional residual-detection criterion, and the actual remaining maps in two other approaches. No complete RC range is added. The new results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work used general arguments, without finite exterior instances, enumeration, or numerical rank certificates. The preceding [primitive cycle and actual incidence continuation](continuation-20261027-primitive-cycle.md) contains the new primitive homotopy, complete quadratic-endomorphism presentation, and gauge-uniform lower-gap theorem.

## Four-coefficient obstruction

Let $q=2s+3\ge7$, $\dim U=M=3q-5$, and set

$$
F=\Lambda U/(L^s),\qquad
R=F/(a,b,c,d),\qquad
\deg(a,b,c,d)=(q-2,q-1,q-1,q),\qquad t=2q-5.
$$

The [Euler obstruction theorem](20261027-four-coefficient-euler-obstruction.md) uses the established generic top injection and its lower-degree descent to determine the full Hilbert function:

$$
\dim R_j=\binom Mj-\binom M{j-q+3}-\binom M{j-q+2}
-2\binom M{j-q+1}-\binom M{j-q}+\mathbf1_{j=t}
\quad(0\le j\le t).
\tag{1}
$$

The top coefficient map is injective and its source is smaller than the target. It cannot be replaced by a top-surjectivity assertion. The Euler characteristic simplifies to

$$
\boxed{
\chi(R)=\frac{\binom{3q-6}{q-3}}{q-2}
+\binom{3q-6}{q-5}-1>0.
}
\tag{2}
$$

Since the top degree $t$ is odd, every vector complex $(R,u\wedge-)$ has interior even-degree homology of total dimension at least $\chi(R)$. In particular, the universal-vector complex is not exact in every degree below $t$, even after passing to the generic-vector field. The dual annihilator cannot have a full $q$-linear exterior resolution.

This excludes an attempted extension of the preceding full-linearity mechanism. It does **not** disprove levelness of $R$, or generation of its annihilator in degree $q$. Homology for one vector differs from annihilation by all vectors simultaneously.

## Exact conditional detection

At a fixed deleted vector in the original power-column problem, the remaining symplectic space is $U$ and the odd partner is $f$. In the original top degree $T=t+1$, the deleted joint quotient already equals $fR_t$. The previously constructed contraction image vanishes in that degree, so this top identification does not require further quotienting.

The actual potential evaluates to a pure primitive form $g\in\operatorname{Ann}(L^s)_q$. Its fixed-vector normal products vanish exactly when

$$
\boxed{
E_{q-5}(U)\,g\subseteq(L^s,a,b,c,d)_t,
\qquad\text{equivalently}\qquad
g\,\operatorname{Ann}_{\Lambda U}(L^s,a,b,c,d)_q=0.
}
\tag{3}
$$

Tests containing $f$ give the displayed condition; tests entirely in $U$ lie above the top of $F$. Thus **levelness of $R$ in degree $t$ would suffice for actual leading-normal detection**: it would force $[g]=0$ in $R_q$, and the established primitive-separation theorem would then force $g=0$. Generic-vector evaluation would eliminate the actual polynomial residual.

That level statement remains open. Equation (2) shows that a proof cannot simply import full linearity from the previous three-coefficient quotient. A weaker statement restricted to the placed primitive $g$ in (3) would also suffice.

The alternative proposal that the known contraction image exhausts the ambient failure module in polynomial degree two also remains unproved. The full exterior linear resolution of the original joint annihilator determines dimensions of the relevant Cartan spaces, but does not determine the rank of the actual exterior multiplication map governing their penultimate generators. No degree-two exhaustion or counterexample is claimed.

## Collision residue of the projected power

For the Boolean algebra on $3p-1$ variables, the [collision calculation](20261027-projected-power-collision-normal-map.md) separates a colliding pair with weights $\varepsilon,-\varepsilon$. Put $U_B=T_{3p-3}$, $d=z_1-z_2$, $v=z_1z_2$, and $B_0=\sum_{i\ge3}b_i z_i$. Then

$$
h(\varepsilon)=h_0+\varepsilon p d g+O(\varepsilon^2),
\qquad g=\pi_{p-1}^{U_B}(B_0^{p-1}).
$$

The pair-free coefficient $H$ of $h_0$ contains three primitive levels. If $B_0^p=\beta_0+L\beta_1+L^2\beta_2+\cdots$, then

$$
\boxed{H=\beta_0+\frac2{p+1}L\beta_1+
\frac2{(p+1)(p+2)}L^2\beta_2.}
\tag{4}
$$

The even collision block $A_0$ must be injective, and the odd block

$$
D_0:P_{p-1}(U_B)\to(U_B)_{2p-1},\qquad k\mapsto Hk
$$

must be surjective. Under these two hypotheses, both $K=\ker D_0$ and $C=W^+/A_0(V^+)$ have dimension

$$
\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1}.
$$

The actual quotient normal map is

$$
\boxed{N:K\to C,\qquad k\mapsto[-2p\,v gk],}
\tag{5}
$$

and its Schur block is $\varepsilon N+O(\varepsilon^3)$. Every correction starts at cubic order; the quotient by the full even image remains essential.

At distinct nonzero remaining weights, the established Vandermonde formula makes $c_p\ne0$ equivalent to both collision-block rank statements and invertibility of (5). None of those rank statements has been proved. The attempted lift by a linear form retains an uncontrolled middle component, so this calculation does not provide a smaller-parameter recurrence or replace the quotient map by raw multiplication by $g$.

## Three-form invariant obstruction

Let $X=\Lambda^{q-3}W$, $B=\Lambda^qW$, and $V=X\oplus B$, with $\dim W=3q-3$. The fixed three-form behind the full-pair transport is

$$
\tau((a,u),(a',u'),(a'',u''))
=\int_W(au'u''+a'u''u+a''uu').
$$

The [nullcone theorem](20261027-three-form-nullcone-boundary.md) uses $c=\dim X$, $b=\dim B$, and the special-linear weights $-b$ on $X$, $c$ on $B$. The three-form has positive weight $b-2c$, since $b/c>8$, and consequently degenerates to zero. Every positive-degree scalar special-linear invariant of three-forms vanishes on this actual family. Its zero radical also excludes a reductive Cartan three-form model: semisimple Cartan tensors have a balanced norm and cannot degenerate to zero.

This does not imply excess contraction corank. The uniform model $e^*\wedge\Omega$ is likewise unstable and has exactly its forced generic one-dimensional radical.

When $c$ is odd, the actual maximal-Pfaffian vector has the form

$$
\boxed{P(D,\beta)=F(D,\beta)(D,\beta),\qquad
\deg_D F=\frac{b-c-1}{2},\quad\deg_\beta F=c-1.}
\tag{6}
$$

Minimal contraction corank is equivalent to nonvanishing of this polynomial; that nonvanishing remains unresolved. For even $c$, the corresponding bivector-valued Pfaffian covariant is the relevant object. Scalar invariants of $\tau$ alone cannot replace either actual covariant.

## Remaining boundary

The final focused checks did not extend the source-plane or saturation exclusions. For an invisible plane with a decomposable symbol $a$, let $A=C_a$, $K=\ker A$, $J=[A,C_b]$, and $L=\ker J$. Writing $h=\operatorname{rank}(J|_K)$ gives

$$
\operatorname{codim}_B(L\cap K)=\binom{2q}{q}+h,
\qquad 0\le h\le\binom{2q}{q}.
$$

The restricted centroid identity makes $(L\cap K)A(L)=0$. Hence every actual cycle $z=A\beta$ has exterior multiplication rank at most $2\binom{2q}{q}$. Excluding the remaining cycles would require a stronger multiplication-dimension estimate in $E/(a)$; no containment in the canonical centroid space was proved.

For a linear Gram denominator, the actual principal lift reduces to a same-coefficient alignment on its hyperplane, but the known bound on vector annihilators supplies no additional exclusion: annihilation by the exterior coefficient is a different condition. Alternative Wick constructions removed the common-body-line defect without establishing a nondegenerate full second block. These are limitations, not additional corank evidence.

The most direct unresolved detection question is now (3), with levelness of the explicit four-coefficient quotient as one sufficient route. Independent alternatives are the actual rank-stratum estimate, determinant-origin saturation exclusion, collision quotient nonvanishing, and the complete critical seed. Resuming work should preserve these distinctions and the original full RC objective.
