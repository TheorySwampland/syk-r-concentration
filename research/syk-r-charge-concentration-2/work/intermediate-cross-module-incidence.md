# Intermediate quotient and curvature rank

Date: 2026-10-23. Author: Lacia research team. Status: uniform incidence theorem, awaiting review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [three-direction lift bound](commutator-lift-incidence.md) excluded a small balanced commutator kernel. Applying the actual lift incidence at the intermediate two-plane quotient gives a different saving: it excludes sufficiently large second-order curvature rank even when the balanced commutator kernel is large. All coefficients in the intermediate quotient and in its remaining lift are coefficients of the same three forms.

## Intermediate incidence

Put $\dim T=3q+1$ and $M=\binom{3q+1}{q}$. Fix a two-plane $L\subset T$, write $Q=T/L$, and let $w_0,w_1,w_2$ be an ordered independent zero-product triple on $Q$. Set
\[
e=\binom{3q-1}{q-1},\qquad
m=\binom{3q-1}{q}=2e,
\]
and define its actual cross-relation module by
\[
U_s=\{(z_i)\in(\Lambda^sQ)^3:
w_i z_j=w_j z_i\text{ for }i<j\},
\qquad u_s=\dim U_s.
\]
No balanced inverse on $Q$ is assumed in this paragraph.

The transpose of the derivative of the three zero-product equations has kernel $U_{q-1}$, because the dual degree of their degree-$2q$ output on $Q$ is $q-1$. Hence a smooth constant-rank stratum of base triples has dimension at most
\[
3m-3e+u_{q-1}=3e+u_{q-1}.
\]
Lifting this triple through the two directions of $L$ gives two first coefficient columns in $U_{q-1}$. The second coefficient column solves its original affine cross equation, whose homogeneous kernel is $U_{q-2}$. Its inhomogeneous term is the product of those same two first columns. Thus the full lift family has dimension at most
\[
3e+3u_{q-1}+u_{q-2}.
\tag{1}
\]
The creation-operator shadow inequality for this exterior submodule gives
\[
u_{q-2}\le\frac{q-1}{2q+1}u_{q-1}.
\tag{2}
\]
As in the three-direction argument, stratification by kernel dimensions justifies applying these bounds to the full constructible incidence.

Consequently, if $u_{q-1}\le\theta e$, projection to the distinguished coefficient in $\Lambda^qT$ has dimension at most
\[
\left(3+\frac{7q+2}{2q+1}\theta\right)e,
\]
and its codimension is at least
\[
\boxed{\qquad
\frac{3q-\theta(7q+2)}{3(3q+1)}M.
\qquad}
\tag{3}
\]
In particular, $\theta=2/5$ gives the same positive deficit as before:
\[
\delta_q=\frac{q-4}{15(3q+1)}M.
\tag{4}
\]

Allowing $L$ to move costs $\dim\operatorname{Gr}(2,T)=6q-2$. The original moving quotient $T=V/U$, with $\dim V=3q+3$, costs $6q+2$. Thus the total cost is $12q$. For $q\ge51$, the estimate $\delta_q>M/60\ge q^4/40>12q$ proves a positive full-coefficient codimension. Coefficient restriction is surjective, so there is one nonempty full coefficient open on which
\[
\boxed{\qquad
u_{q-1}(Q,W_Q)>\frac25\binom{3q-1}{q-1}
\qquad}
\tag{5}
\]
for every relevant moving quotient and every further two-plane quotient retaining an independent zero-product triple. This incidence theorem needs neither the FKN threshold nor the principal raw-kernel cap. Independence of the projected triple is part of its stated scope.

## Exact curvature restriction

Now choose a balanced three-plane quotient $R=T/A$ as in the [balanced lift](balanced-transverse-lift.md). Use the notation
\[
E=\binom{3q-2}{q-1},\qquad
e_r=\binom{3q-2}{q-2},\qquad
\alpha=\frac{e_r}{E}=\frac{q-1}{2q},\qquad
t=\dim T_{q-1}(R),\quad t_r=\dim T_{q-2}(R).
\]
The balanced inverse gives $t\le E$, while the exterior shadow gives $t_r\le\alpha t$. Choose a quotient $A\to\mathbb Cz$, whose kernel is a two-plane $L$. On $Q=T/L=R\oplus\mathbb Cz$, the same three generators are
\[
w_i=b_i+zc_i,
\qquad c=(c_0,c_1,c_2)\in T_{q-1}(R).
\tag{6}
\]
The column $c$ is an actual linear combination of the three first transverse columns. All terms with at least two $A$ factors vanish in this quotient.

Write
\[
D_r:(\Lambda^rR)^3\longrightarrow(\Lambda^{q+r}R)^3,
\qquad D_r(e)=(b_i e_j-b_j e_i)_{i<j},
\]
and define the actual second-order curvature map
\[
\mathcal Q_c:T_{q-1}(R)\longrightarrow\operatorname{coker}D_r,
\qquad
\mathcal Q_c(d)=[(c_i d_j-c_j d_i)_{i<j}],
\qquad \rho(c)=\operatorname{rank}\mathcal Q_c.
\tag{7}
\]
Then the intermediate cross-module dimension satisfies the exact identity
\[
\boxed{\qquad
u_{q-1}(Q)=t+t_r-\rho(c).
\qquad}
\tag{8}
\]
Indeed, expand a cross relation on $Q$ as $d_i+ze_i$. Its constant equation puts $d\in T_{q-1}(R)$. Its $z$ equation is
\[
D_r(e)=(c_i d_j-c_j d_i)_{i<j}.
\]
Thus the image of the constant-coefficient projection is exactly $\ker\mathcal Q_c$, while its kernel is $zT_r(R)$. This proves (8) by an exact sequence, with no independence assumption on repeated coefficients.

Combining (5) and (8) gives a necessary restriction on every surviving actual first transverse direction:
\[
\boxed{\qquad
\rho(c)<t+t_r-\frac25(E+e_r).
\qquad}
\tag{9}
\]
The equality $E+e_r=\binom{3q-1}{q-1}$ is Pascal's identity. On a balanced quotient, restriction of the cycle space $W$ to $R$ is injective by the lower gap, so every intermediate triple in (6) is independent. Consequently this application of (5) meets its independence hypothesis.

## Large-kernel exclusion

Equation (9) is an additional curvature restriction, rather than a larger numerical threshold for $t/E$. For example, a single actual first direction satisfying
\[
\boxed{\qquad
\rho(c)\ge\frac{9q-3}{10q}\,t
\qquad}
\tag{10}
\]
would exclude the triple throughout the entire range $0\le t\le E$. In fact, the factor on the right is $\frac35(1+\alpha)$, and therefore
\[
t+t_r-\rho(c)
\le\frac25(1+\alpha)t
\le\frac25(E+e_r),
\]
contradicting (5). The simpler sufficient condition $\rho(c)\ge(9/10)t$ also works.

More precisely, retaining the actual $t_r$ in (9) excludes any triple having an actual direction with
\[
\rho(c)\ge t+t_r-\frac25(E+e_r).
\]
This can be much weaker than (10). Thus a remaining large balanced commutator kernel must also have low curvature rank along the entire span of its three actual first coefficient columns. The [coupled curvature calculation](coupled-transverse-curvature-incidence.md) separately charges the dimension of each curvature-rank stratum and the third-stage compatibility; it can add savings when these low-rank strata themselves have small dimension.

Neither a sufficiently large curvature rank nor a small low-rank-stratum dimension is proved for every remaining triple. The new result excludes those branches by an actual intermediate-quotient incidence and records a stricter necessary condition for the residual branch.
