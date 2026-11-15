# The crossed skew insertion vanishes

Date: 2026-11-15. Status: the complete crossed insertion vanishes by invariant transpose and multiplicity-free symmetry. Combined with the actual commutator and the retained normal decomposition, this removes the weighted critical-lift term. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The exact embedding, transpose row, and lift normalization are those of [the formal crossing](depth-zero-formal-crossing.md) and [the normal split](depth-zero-normal-split.md). No finite physical-parameter enumeration or rank calculation is used.

## Exact middle operator

Let $c\ge2$, $h\ge2c-1$, and retain the complete middle body

$$
B_0=\operatorname{Sym}^c\langle e,f\rangle
\otimes\operatorname{Sym}^c\langle u,v\rangle.
$$

Write $\mathbf J_E,\mathbf J_U$ for its two row angular momenta, and put

$$
\mathbf J_{\rm b}=\mathbf J_E+\mathbf J_U,
\qquad
\mathbf K_{\rm b}=\mathbf J_E-\mathbf J_U.
$$

For the two auxiliary spin-$h$ copies $A,B$, let

$$
\mathbf J_{\rm tot}=\mathbf J_A+\mathbf J_B+\mathbf J_{\rm b},
\qquad
\boxed{\mathcal O=\mathbf K_{\rm b}\cdot\mathbf J_{\rm tot}.}
\tag{1}
$$

The operator $\mathcal O$ is invariant under the full diagonal angular momentum and is unchanged by exchange $\tau$ of the two auxiliary factors.

The actual middle Frobenius pairing is

$$
\mathscr F_c(f,g)
=f(\partial_v,-\partial_u,\partial_f,-\partial_e)g\big|_0.
\tag{2}
$$

Its exact row transpose is

$$
\boxed{
J_{E,i}^{\,t}=-J_{U,i},\qquad
J_{U,i}^{\,t}=-J_{E,i}.
}
\tag{3}
$$

For example, $(e\partial_f)^t=-u\partial_v$, while $(e\partial_e-f\partial_f)^t=v\partial_v-u\partial_u$. The other components follow by the same substitution. The auxiliary invariant transpose sends every $J_{A,i}$ and $J_{B,i}$ to its negative. Consequently

$$
\mathbf K_{\rm b}^{\,t}=\mathbf K_{\rm b},
\qquad
\mathbf J_{\rm tot}^{\,t}=-\mathbf J_{\rm tot}.
$$

The scalar contraction has no ordering correction: $\sum_i[J_{{\rm tot},i},K_{{\rm b},i}]=0$, since $\mathbf K_{\rm b}$ is a vector operator. Thus

$$
\boxed{\mathcal O^t=-\mathcal O.}
\tag{4}
$$

This is the actual Frobenius transpose, with no compact positive pairing substituted.

## Multiplicity-free crossed insertion

The mechanism is a general algebraic lemma. Let $P$ be an orthogonal direct sum of pairwise inequivalent self-dual irreducible representations, each with nondegenerate invariant bilinear form, and let $M$ also carry a nondegenerate invariant bilinear form. Let $\tau_P,\tau_M$ be equivariant isometric involutions. Suppose two equivariant embeddings satisfy $Y_2=\tau_MY_1\tau_P$. If an equivariant endomorphism $O$ of $M$ obeys $O^t=-O$ and $[O,\tau_M]=0$, then

$$
\boxed{Y_1^tOY_2=0.}
$$

Indeed $Z=Y_1^tOY_2$ satisfies $Z^t=-\tau_PZ\tau_P$. Multiplicity one makes $Z$ and $\tau_P$ scalar on every irreducible summand, while nondegeneracy on each summand gives $Z^t=Z$. Thus $Z=-Z$. The lemma concerns the crossed insertion between the two embeddings; neither embedding must be isotropic, and the bilinear form need not be positive.

For the present application, set

$$
P=R_h\otimes R_h,
\qquad M=P\otimes B_0.
$$

Extend the complete one-site embeddings to maps $Y_A,Y_B:P\to M$, by the identity on the other auxiliary factor. Their full transposes are exactly the retained rows $Q_A,Q_B:M\to P$:

$$
Y_A^t=Q_A,\qquad Y_B^t=Q_B.
$$

The exchange operators on $P$ and $M$ satisfy

$$
\tau_M Y_A\tau_P=Y_B,
\qquad \tau_PQ_A\tau_M=Q_B.
\tag{5}
$$

Consider the genuine crossed insertion

$$
Z=Q_A\mathcal OY_B\in\operatorname{End}(P).
$$

Equations (4)–(5) give

$$
\boxed{Z^t=-Q_B\mathcal OY_A=-\tau_PZ\tau_P.}
\tag{6}
$$

Every factor of $Z$ is equivariant, so $Z$ commutes with the diagonal auxiliary angular momentum. The parameter representation is multiplicity free:

$$
P=\bigoplus_{T=0}^{2h}R_T.
\tag{7}
$$

It follows that $Z$ is scalar on every $R_T$. The invariant bilinear form is nondegenerate on each distinct summand, so the transpose fixes such a scalar operator: $Z^t=Z$. The auxiliary exchange is also scalar on each summand, with eigenvalue $(-1)^T$, and therefore $\tau_PZ\tau_P=Z$. Substitution into (6) proves

$$
\boxed{Q_A\mathcal OY_B=0\quad\text{on the entire parameter space }P.}
\tag{8}
$$

This identity holds before imposing a crossed root or source antisymmetry. It is stronger than a cancellation of selected highest coefficients.

## Exact commutator and the actual critical lift

Use the literal commuting body vector and scalar transfer

$$
S_j=\tfrac12U^{\mathsf T}\sigma_j\partial_E,
\qquad D=U\cdot\partial_E,
\qquad \Omega_A=2\sum_jJ_{A,j}S_j.
$$

The Pauli anticommutator gives the oscillator identity

$$
\begin{aligned}
[J_{E,i},S_j]&=-\tfrac14U^{\mathsf T}\sigma_j\sigma_i\partial_E,\\
[J_{U,i},S_j]&=\tfrac14U^{\mathsf T}\sigma_i\sigma_j\partial_E,
\end{aligned}
$$

and hence

$$
\boxed{[K_{{\rm b},i},S_j]=-\tfrac12\delta_{ij}D.}
\tag{9}
$$

Because $\Omega_A$ is invariant under the full total angular momentum, equations (1) and (9) imply the complete adjacent-level commutator

$$
\boxed{
[\mathcal O,\Omega_A]=-U_AD,
\qquad U_A=\mathbf J_A\cdot\mathbf J_{\rm tot}.
}
\tag{10}
$$

The same formula uses $\mathcal O$ on its literal critical or middle level as appropriate; its definition preserves both row degrees, and no middle inverse is introduced.

Now let $X$ be the unique actual critical lift at a crossed root, normalized as in the normal-split note:

$$
\Omega_BX=Y_Aw_T,
\qquad
\Omega_AX=\eta Y_Bw_T.
$$

The complete transpose row annihilates the critical first image, $Q_A\Omega_A=0$. Apply (10) to $X$ and then apply $Q_A$. Equation (8) gives

$$
\begin{aligned}
Q_AU_ADX
&=-Q_A[\mathcal O,\Omega_A]X\\
&=-\eta Q_A\mathcal OY_Bw_T
+Q_A\Omega_A\mathcal OX\\
&=0.
\end{aligned}
$$

Thus the formerly unknown weighted lift scalar is exactly

$$
\boxed{\delta=0.}
\tag{11}
$$

Every source correction and the full cokernel remain in this argument. Equation (11) follows from their exact relations; it does not assume that $DX$ is a bare next-kernel vector or that its spectral weights have one sign.

## The resulting self-normal

In the fixed cokernel normalization $L\Omega_B=Q_A$, the [normal-split identity](depth-zero-normal-split.md) is

$$
LVWX=[t\gamma_c(h)+2(c+1)\delta]w_T,
\qquad t=T(T+1).
$$

The [one-site vector theorem](depth-zero-one-site-vector.md) and (11) therefore yield

$$
\boxed{
LVWX=t\gamma_c(h)w_T,
\qquad
\gamma_c(h)=(c!)^2\frac{(c+1)F_c(H)}H>0.
}
\tag{12}
$$

Equivalently the actual projected axial scalar is

$$
\boxed{
\nu_T^{\rm ax}
=\frac{2t(c!)^2(c+1)F_c(H)}
{H(T+1)(2T+3)}\ne0.
}
\tag{13}
$$

Here $H=h(h+1)$ and $F_c(H)=\prod_{r=0}^{c}[H-r(r+1)]$. Every selected root has $T\ge c+2\ge4$, so all factors in (13) are nonzero. The conversion from (13) to the reduced traceless spin-two coefficient uses the existing nonzero highest-spin normalization; no sign choice affects nonvanishing.

The retained root-gap theorem eliminates every spin-two normal between distinct selected roots. Thus (13) supplies the missing self-coefficient for the complete depth-zero deformation argument. The all-channel assembly and its relation to the remaining raw kernel and original RC problem should be recorded separately by the parent research branch; this note establishes the exact missing insertion and normal.
