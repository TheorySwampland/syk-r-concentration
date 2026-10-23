# Commutator kernel and full lift incidence

Date: 2026-10-23. Author: Lacia research team. Status: uniform dimension theorem, awaiting review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The full transverse equations give an incidence exclusion that does not require a bound on the Schubert common kernel $g_A$. For every odd $q\ge51$, a generic full coefficient on dimension $3q+3$ has the following property. If a moving two-plane quotient has an actual independent zero-product triple $W=\langle\beta,h,u\rangle$, then on **every balanced three-plane quotient** the commutator kernel from the [surface operator model](fixed-syzygy-schubert-surface.md#balanced-transverse-operator) satisfies
\[
\boxed{\qquad
\dim\ker[A_h,A_u]
>\frac25\binom{3q-2}{q-1}.
\qquad}
\tag{1}
\]
The [restriction-core theorem](restriction-core-quotient-cap.md) supplies such balanced quotients uniformly. This result removes the complementary branch; it does not prove RC or bound $g_A$ in the remaining large-commutator-kernel branch. The new incidence estimate itself does not use the principal raw-kernel cap or the unspecified FKN threshold.

## Cross-relation module

Let $R$ have dimension $m_0=3q-2$, and let $b=(b_0,b_1,b_2)$ be an ordered independent triple of $q$-forms satisfying $b_ib_j=0$. Assume multiplication by $b_0$ is invertible from degree $q-1$ to degree $2q-1$. Write
\[
e_s=\binom{3q-2}{s},\qquad m=e_q,\qquad r=q-2,
\]
and define the actual cross-relation spaces
\[
T_s(b)=\left\{(z_0,z_1,z_2)\in(\Lambda^sR)^3:
b_i z_j=b_j z_i\text{ for every }i<j\right\},
\qquad t_s=\dim T_s(b).
\tag{2}
\]
Their direct sum is an exterior submodule of $(\Lambda R)^3$. Consequently
\[
(m_0-s)t_s\le(s+1)t_{s+1}.
\tag{3}
\]
One direct proof uses an orthonormal basis and the creation operators $L_j$ on the three copies of the exterior algebra. If $U=T_s$ and $V=\sum_jL_jU\subset T_{s+1}$, then $\sum_jL_j^*L_j=(m_0-s)1$ on degree $s$, while $\sum_jL_jL_j^*=(s+1)1$ on degree $s+1$. Taking traces with the orthogonal projections onto $U,V$ gives $(m_0-s)\dim U\le(s+1)\dim V$, proving (3).

In particular,
\[
t_r\le\frac{q-1}{2q}t_{q-1},\qquad
t_{r-1}\le\frac{q-2}{2q+1}t_r.
\tag{4}
\]
The balanced inverse $B=(b_0\wedge)^{-1}$ identifies
\[
\boxed{\qquad t_{q-1}=\dim\ker[A_1,A_2],\qquad
A_i=(b_0\wedge)^{-1}\circ(b_i\wedge).
\qquad}
\tag{5}
\]
Indeed, the equations involving $b_0$ determine $z_i=A_i z_0$, and the remaining cross equation is precisely $[A_1,A_2]z_0=0$.

## Base dimension

Consider the affine zero-product triple variety on $R$, defined by the three equations $b_ib_j=0$. Their values lie in three copies of $\Lambda^{2q}R$, each of dimension $e_r$. At a given triple, the transpose of the derivative is, up to signs and a permutation of the three coordinates, the cross map
\[
(\Lambda^rR)^3\longrightarrow(\Lambda^{2q-2}R)^3,
\qquad z\longmapsto(b_i z_j-b_j z_i)_{i<j}.
\]
Its kernel has dimension $t_r$. Thus on any smooth constant-rank stratum of the base triple variety,
\[
\boxed{\qquad \dim X\le3m-3e_r+t_r.\qquad}
\tag{6}
\]
This is an upper bound by the actual Zariski tangent space; it does not assume that the three quadratic equations have independent coefficients.

## Full transverse fiber

Fix a three-dimensional space $A=\langle x_1,x_2,x_3\rangle$ and set $T=R\oplus A$. Expand a full ordered triple as
\[
w_i=b_i+\sum_jx_jc_{ij}
+\sum_{j<k}x_jx_ke_{i,jk}+x_1x_2x_3f_i.
\tag{7}
\]
All equations $w_iw_j=0$ are retained. Their successive transverse degrees have the following fibers over the previously fixed data:

* At degree one, each of the three coefficient columns $(c_{0j},c_{1j},c_{2j})$ belongs to $T_{q-1}(b)$, giving dimension $3t_{q-1}$.
* At degree two, each coefficient column $(e_{0,jk},e_{1,jk},e_{2,jk})$ solves an affine cross equation with homogeneous kernel $T_r(b)$. Its inhomogeneous term is the prescribed quadratic expression in the already fixed $c$ coefficients. The total fiber dimension is at most $3t_r$.
* At degree three, the column $(f_0,f_1,f_2)$ solves an affine cross equation with homogeneous kernel $T_{r-1}(b)$. Its inhomogeneous term uses the same $c,e$ coefficients. Its fiber dimension is at most $t_{r-1}$.

Empty affine fibers only reduce the dimension. Therefore the full lift fiber over $b$ has dimension at most $3t_{q-1}+3t_r+t_{r-1}$. Combining this with (6), and stratifying by the finitely many possible kernel dimensions, gives
\[
\boxed{\qquad
\dim\mathcal Z_T
\le3m-3e_r+3t_{q-1}+4t_r+t_{r-1}.
\qquad}
\tag{8}
\]
Here the right side is maximized over the base strata in the family under consideration. In particular, (8) does not replace the second- or third-order coefficients by unconstrained choices. The homogeneous cross kernels bound the fibers of their original affine equations.

## Explicit deficit

Suppose $t_{q-1}\le\theta e_{q-1}$. Equations (4) and (8) give
\[
\dim\mathcal Z_T
\le3m-3e_r+
\frac{21q^2-q-2}{2q(2q+1)}\theta e_{q-1}.
\tag{9}
\]
Put $M=\binom{3q+1}{q}=\dim\Lambda^qT$. Exact binomial simplification yields
\[
\boxed{\qquad
M-\dim\mathcal Z_T
\ge
\frac{3q(3q-1)-\theta(21q^2-q-2)}
{3(3q+1)(3q-1)}M.
\qquad}
\tag{10}
\]
Thus every fixed $\theta<3/7$ gives a positive limiting fractional deficit. The convenient explicit choice $\theta=2/5$ gives
\[
\boxed{\qquad
\dim\mathcal Z_T
\le M-\delta_q,
\qquad
\delta_q=\frac{q-4}{15(3q+1)}M.
\qquad}
\tag{11}
\]
Projection to $w_0=\beta$ cannot increase this dimension. No subtraction of a change-of-generator fiber is needed for (11).

## Moving coefficient

For fixed $T$ and $A$, (11) bounds the coefficient locus admitting such a triple by codimension at least $\delta_q$. Allowing $A$ to move costs at most
\[
\dim\operatorname{Gr}(3,T)=9q-6.
\]
The further two-plane quotient $T=V/U$, with $\dim V=3q+3$, costs $6q+2$. Coefficient restriction is surjective, so the combined bad full-coefficient incidence has codimension at least
\[
\delta_q-(15q-4).
\tag{12}
\]
This is strictly positive for $q\ge51$. Indeed, $(q-4)/(15(3q+1))>1/60$ for $q>17$, and
\[
M\ge\binom{3q+1}{4}\ge\tfrac32q^4
\]
gives $\delta_q>M/60\ge q^4/40>15q-4$ throughout that range.

Removing the closure of this incidence gives one nonempty full coefficient open on which no moving quotient has an independent zero-product triple with any balanced $A$ satisfying $t_{q-1}\le(2/5)e_{q-1}$. Intersecting with the restriction-core open ensures that balanced $A$ exist for every moving quotient. This proves (1).

The result is an exclusion of one full incidence branch. It leaves triples for which every balanced quotient has a commutator kernel larger than forty percent. Neither that large-kernel condition nor the principal raw-kernel cap currently supplies the required bound on the Schubert common kernel.
