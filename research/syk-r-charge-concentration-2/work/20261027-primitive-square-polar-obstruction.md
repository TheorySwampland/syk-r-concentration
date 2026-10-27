# Linear polar obstruction for the primitive square map

Date: 2026-10-27. Author: Lacia research team.

Status: for every $p\ge3$, the actual primitive square map cannot be transformed into the gradient of a homogeneous cubic by invertible linear changes of source and target. Thus the positive definite quadratic form in its coordinate span cannot be used through such a cubic-gradient identification to prove dominance. This is a restriction on that proof mechanism, not a failure of dominance.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The proof uses the established [scalar commutant theorem](20261027-primitive-square-linear-stabilizer.md), without rechecking its matching argument.

## Actual tensor

Put $m=3p-1$ and

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
\ell=\sum_i z_i,\qquad V=P_p(T),\qquad E=T_{p-1}.
$$

The top pairing identifies $T_{2p}$ with $E^*$, and

$$
\dim V=\dim E=d=\binom{3p-1}{p-1}.
$$

Retain the trilinear tensor

$$
\tau(x,y,v)=\operatorname{top}_T(vxy),
\qquad x,y\in V,\quad v\in E.
\tag{1}
$$

Write $B_v(x,y)=\tau(x,y,v)$. Relative to the standard coefficient inner product on $V$, let $S_v$ be the operator representing $B_v$. The previous theorem gives

$$
\{D\in\operatorname{End}(V):[D,S_v]=0\text{ for every }v\in E\}
=\mathbb C I.
\tag{2}
$$

Moreover, for $v_0=(-1)^p\ell^{p-1}/(p-1)!$, one has $S_{v_0}=I$.

## Symmetrizer rigidity

Call a linear map $J:V\to E$ a symmetrizer if

$$
c_J(x,y,z):=\tau(x,y,Jz)
\tag{3}
$$

is symmetric in all three arguments. The set of symmetrizers is a vector subspace of $\operatorname{Hom}(V,E)$.

If an invertible symmetrizer $J_0$ existed, every symmetrizer would be a scalar multiple of it. Indeed, write $J=J_0D$. Symmetry of both $c_{J_0}$ and $c_J$ gives

$$
c_{J_0}(Dx,y,z)=c_{J_0}(x,Dy,z)=c_{J_0}(x,y,Dz).
$$

Since $J_0$ is onto $E$, the first equality implies

$$
D^*S_v=S_vD\qquad(v\in E).
\tag{4}
$$

Taking $v=v_0$ makes $D^*=D$. Equation (4) then puts $D$ in the commutant (2), so $D$ is scalar. This argument does not require the second symmetrizer $J$ to be invertible.

## Representation contradiction

The symmetric group $G=S_m$ preserves the actual tensor (1). Consequently the symmetrizer space is stable under

$$
J\longmapsto \rho_E(g)J\rho_V(g)^{-1}.
\tag{5}
$$

If $J_0$ were invertible, the preceding rigidity would make this space the single line $\mathbb CJ_0$. There would therefore be a character $\chi:G\to\mathbb C^\times$ such that

$$
\rho_E(g)J_0=\chi(g)J_0\rho_V(g).
\tag{6}
$$

This would identify $E$ with a character twist of the irreducible Specht representation $V=P_p(T)$. But $E=T_{p-1}$ is reducible: it contains the invariant line $\mathbb C\ell^{p-1}$, and $\dim E>1$. This contradiction proves

$$
\boxed{\text{No invertible symmetrizer }J:V\longrightarrow E\text{ exists for }p\ge3.}
\tag{7}
$$

## Polar-map consequence

The square map is $q:V\to E^*$, with $q(h)(v)=\tau(h,h,v)$. An invertible target identification $A:E^*\to V^*$ makes $Aq$ the gradient of a homogeneous cubic exactly when the transpose map $J=A^*:V\to E$ is a symmetrizer. This follows by polarizing the cubic, or equivalently by requiring the Jacobian of $Aq$ to be symmetric.

An additional invertible source change does not alter this criterion: if $Aq(Bx)=\nabla_xG(x)$, then $B^{-*}Aq(h)=\nabla_h(G\circ B^{-1})(h)$. Hence (7) excludes all such source and target changes.

There is still an exact cubic in twice as many variables,

$$
F(h,v)=\tau(h,h,v),\qquad(h,v)\in V\oplus E.
$$

If $M_h:V\to E^*$ is $k\mapsto hk$, its Hessian has block form

$$
\operatorname{Hess}F=
\begin{pmatrix}
2S_v&2M_h^*\\
2M_h&0
\end{pmatrix},
\qquad
\det\operatorname{Hess}F=(-1)^d2^{2d}(\det M_h)^2.
\tag{8}
$$

Thus this doubled-variable Hessian is nonzero exactly when the original square map is dominant. Equation (8) retains the actual tensor but does not supply the missing nonvanishing argument. The moving nonlinear kernel of $M_h$ remains unresolved.
