# Integrable radical direction

Date: 2026-10-23. Author: Lacia research team. Status: a uniform actual-extension dimension theorem and an affine deformation family, awaiting review. Extension through a fourth independent exterior direction remains unproved. The unit entry was reread in full. No finite instance or numerical rank calculation was used.

The large common radical in the [joint-curvature theorem](joint-curvature-lift-incidence.md) supplies first-order candidates. The result here proves that many of them genuinely lift through two existing exterior directions. Each resulting cross-relation gives an affine family of full zero-product triples, preserving every product for all parameters. A failure of this lift contributes an additional rank to the derivative of the existing third equation.

## Statement

Let $q\ge51$ be odd, let $V$ have dimension $3q+3$, and put
$$
E=\binom{3q-2}{q-1},\qquad M=\binom{3q+1}{q}.
$$
There is one nonempty full coefficient open with the following property. Take a moving two-plane quotient $T=V/U$, an actual independent zero-product triple $W=\langle\beta,h,u\rangle$ on $T$ with $\beta=C\bmod U$, and a balanced three-plane quotient $R=T/A$. Let
$$
K=T_{q-1}(R,W_R),\qquad t=\dim K\le E/2,
$$
where $T_s$ denotes the actual cross-relation module from the [commutator note](commutator-lift-incidence.md). Write $H=\mathcal R_C\subset K$ for the common curvature radical of the three actual first transverse columns.

For every line $A_1\subset A$, put $Q=T/A_1$ and define
$$
L_{A_1}
=H\cap\operatorname{im}\left[
T_{q-1}(Q,W_Q)\longrightarrow T_{q-1}(R,W_R)
\right].
\tag{1}
$$
Then
$$
\boxed{\qquad \dim L_{A_1}>E/10.\qquad}
\tag{2}
$$
This restriction map retains the complete equations of the same actual generators on $Q$, including its second transverse coefficient. Here $\dim Q=3q$; the earlier [intermediate theorem](intermediate-cross-module-incidence.md), which concerns dimension $3q-1$, is not applied to $Q$.

Intersecting with the previous small-commutator open leaves the moderate range $2E/5<t\le E/2$. The theorem strengthens its required structure; it does not exclude that range.

## Tangent saving

Fix the balanced base triple $b$ on $R$. Put $r=q-2$ and
$$
v=\dim T_r,\quad w=\dim T_{r-1},\quad
h=\dim H,\quad \ell=\dim L_{A_1},\quad J=t-h.
$$
Choose coordinates $A=\langle x_1,x_2,x_3\rangle$ with $A_1=\mathbb Cx_1$, and retain the full expansion
$$
w_i=b_i+\sum_jx_jc_{ij}
+\sum_{j<k}x_jx_ke_{i,jk}+x_1x_2x_3f_i.
\tag{3}
$$
Let $\mathcal I_b\subset K^3$ be the first-column variety cut out by the three quadratic curvature equations. The joint theorem proves the actual tangent bound
$$
\dim T_c\mathcal I_b\le3t-J.
\tag{4}
$$
Choose a constant right inverse of $D_r$ on its image. The second equations over $\mathcal I_b$ then have the exact parametrization
$$
e_{jk}=e^0_{jk}(c^{(j)},c^{(k)})+k_{jk},\qquad k_{jk}\in T_r,
$$
with each particular solution depending only on its indicated pair. The remaining third obstruction is a map
$$
\Psi:\mathcal I_b\times T_r^3\longrightarrow\operatorname{coker}D_{r-1}.
$$
For a zero of $\Psi$, the final $f$ column has an affine fiber of dimension $w$. This is a parametrization of the original inhomogeneous equations.

Vary only $c^{(1)}$ by $d\in H$. These are tangent directions to $\mathcal I_b$, since $Q(c^{(j)},d)=0$ for every $j$. Allow the two adjacent second columns $e_{12},e_{13}$ to vary through all their primitives and keep $e_{23}$ fixed. The resulting tangent subspace has dimension $h+2v$.

The kernel of $d\Psi$ on this subspace projects onto exactly $L_{A_1}$ in its $d$ coordinate. Indeed, after a final primitive is supplied, the associated full variation has the form
$$
\dot w_i=x_1z_i,\qquad
z_i=d_i+x_2a_i+x_3a'_i+x_2x_3a''_i\in\Lambda^{q-1}Q.
\tag{5}
$$
The derivative of a zero-product equation is, up to one common sign,
$$
x_1\bigl((w_i\bmod A_1)z_j-(w_j\bmod A_1)z_i\bigr).
$$
Multiplication by $x_1$ identifies forms on $Q$ with their one-factor subspace on $T$. Thus all derivative equations vanish exactly when $z\in T_{q-1}(Q,W_Q)$, with restriction $d$ on $R$. This proves the identification with (1).

The primitive variables contribute at most $2v$ dimensions to that kernel, so
$$
\operatorname{rank}d\Psi\ge h-\ell.
\tag{6}
$$
Equations (4) and (6) give the full transverse fiber bound
$$
\boxed{\qquad
\dim\mathcal L(b)
\le(3t-J)+3v-(h-\ell)+w
=2t+3v+w+\ell.
\qquad}
\tag{7}
$$
The cancellation uses $J=t-h$. Thus a large radical either contributes genuinely liftable directions or forces an additional tangent deficit in the existing full lift.

## Uniform deficit

Set $m=\binom{3q-2}{q}$ and $e_r=\binom{3q-2}{q-2}$. The base-triple tangent bound is $3m-3e_r+v$, hence
$$
\dim\mathcal Z_{T,A_1}\le3m-3e_r+2t+4v+w+\ell.
\tag{8}
$$
Use the cross-module shadow bounds $v\le\alpha t$, $w\le\gamma v$, where
$$
\alpha=\frac{q-1}{2q},\qquad
\gamma=\frac{q-2}{2q+1},\qquad C_q=3+4\alpha+\gamma\alpha.
$$
Then (8) is at most $3m-3e_r+(C_q-1)t+\ell$. Under $t\le E/2$ and $\ell\le E/10$, exact binomial simplification gives
$$
\boxed{\qquad
\dim\mathcal Z_{T,A_1}\le M-\Delta_q,
\qquad
\Delta_q=\frac{q^2-17q+10}{30(9q^2-1)}M.
\qquad}
\tag{9}
$$
This follows by adding $2E/5$ to the deficit of $3m-3e_r+C_qE/2$ in the coupled note, using $E/M=2q(2q+1)/[3(9q^2-1)]$.

For $q\ge51$, the numerator in (9) exceeds $q^2/2$, and
$$
\Delta_q>\frac M{540}
\ge\frac{q^4}{360}>15q-2.
$$
Here $M\ge\binom{3q+1}{4}\ge\tfrac32q^4$. The flag $A_1\subset A\subset T$ costs $9q-4$ dimensions; the outer two-plane costs $6q+2$. Their sum is $15q-2$. Condition (1) is intrinsic, so no frame or splitting parameter is added.

Stratify the finitely many kernel, image, and intersection dimensions. Projection to the distinguished coefficient cannot increase incidence dimension, and coefficient restriction is surjective. After all moving costs, (9) therefore gives positive full-coefficient codimension. Removing the incidence closure proves (2) simultaneously for every indicated flag.

## Affine family

Choose a linear section of the restriction map onto $L_{A_1}$:
$$
s:L_{A_1}\longrightarrow T_{q-1}(Q,W_Q),\qquad
s(d)\bmod A=d.
$$
For arbitrary $d\in L_{A_1}$ define
$$
\boxed{\qquad w_i(d)=w_i+x_1s(d)_i.\qquad}
\tag{10}
$$
Every product $w_i(d)w_j(d)$ vanishes for every parameter $d$. The linear term vanishes by the actual cross-relation defining $s(d)$, and the quadratic term vanishes because both factors contain $x_1$. Thus (10) is an affine $\ell$-dimensional family of full zero-product triples, not just tangent vectors.

All coefficients in (3) remain part of this statement. Terms already divisible by $x_1$, including the existing third coefficient, have zero product with the variation because $x_1^2=0$. Their disappearance is exact. Every generator has unchanged image on $R$, so the full triples remain independent and the distinguished base coefficient remains balanced for all parameters.

The distinguished coefficient also varies in an affine space of dimension $\ell$. The restriction of $s(d)_0$ to $R$ is $d_0$, and the balanced inverse makes $K\to\Lambda^{q-1}R$, $d\mapsto d_0$, injective. Thus no parameter is lost under projection to that coefficient.

The defined quotient Cartan space $\mathcal C_b$ of dimension $3q-2$ lies in $L_{A_1}$: contract the actual triple on $Q$ and restrict to $R$. Hence
$$
\dim(L_{A_1}/\mathcal C_b)>E/10-(3q-2).
\tag{11}
$$
Contractions on $Q$ include up to two additional leading directions, so the excess modulo their full image is greater than $E/10-3q$. If all contractions on $T$ are included instead, their leading image has dimension at most $3q+1$, and the corresponding excess remains greater than $E/10-(3q+1)$.

This theorem proves an actual two-direction cross lift and a full affine deformation using the remaining existing direction. It does not prove extension to $T_{q-1}(T,W)$ through all three existing directions. A fourth independent exterior direction would require its additional top compatibility equation, which is not established here. No large-branch exclusion or new RC vanishing is asserted.
