# The inverse boundary pair as a screened vacuum amplitude

Date: 2026-10-28. Status: the exact adjoint-screening formula, finite-boundary correction, and obstruction to a bare screening intertwiner below are proved; independent review is pending. The scalar $\gamma_{p-1}$ is not evaluated, and its nonvanishing remains open.

The unit [entry](../ENTRY.md), [signed alternant pairing](gaudin-alternant-pairing.md), and [screening projection](gaudin-screening-projection.md) were read in full. The actual stable operator and its invertibility in degree $p$ are inherited from the pinned [stable-accretivity theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-stable-accretivity.md), read from its local research-atlas-cache copy. The finite boundary geometry is treated separately in [the Hodge-pair note](gaudin-boundary-hodge-pair.md). No cofactor determinant or finite-parameter rank calculation is used here.

## Stable operator and two kinds of mode

Let $p\ge2$, $n=p-1$, and work in the real stable ring

$$
\Lambda_{\mathbb R}=\mathbb R[s_1,s_2,\ldots],
\qquad \deg s_m=m.
\tag{1}
$$

The states and operators below have real coefficients. Use the positive real Fock form

$$
\langle s_\lambda,s_\mu\rangle_{1/2}
=\delta_{\lambda\mu}\,2^{-\ell(\lambda)}z_\lambda.
\tag{2}
$$

Its complexification has the usual Hermitian convention. Define

$$
q_r=h_r[2X],\qquad E_r=e_r[2X],\qquad
\mathsf a_r=[u^r]\exp\left(\sum_{m\ge1}u^m\partial_{s_m}\right).
\tag{3}
$$

Thus $\mathsf a_rF=[u^r]F[X+u]$ is the ordinary addition-annihilation mode, and $M_{q_r}^*=\mathsf a_r$. Put

$$
c_r=
\begin{cases}
\binom{2n}{r}^{-1},&0\le r\le n,\\
0,&r>n.
\end{cases}
\qquad
\mathcal T_n=\sum_{r\ge0}c_r M_{E_r}\mathsf a_r.
\tag{4}
$$

The cutoff $r\le n$ is part of the actual operator, including in degree $p=n+1$. No extra $r=p$ term is included. The inherited strict accretivity makes $\mathcal T_n$ invertible on $\Lambda_p$.

To distinguish screening from addition-annihilation, write

$$
\begin{aligned}
\mathsf V(t)
&=\exp\left(2\sum_{m\ge1}\frac{s_mt^m}{m}\right)
\exp\left(-\sum_{m\ge1}t^{-m}\partial_{s_m}\right),\\
\mathsf D(z)
&=\exp\left(-2\sum_{m\ge1}\frac{s_mz^m}{m}\right)
\exp\left(\sum_{m\ge1}z^{-m}\partial_{s_m}\right),\\
\mathsf V_p&=[t^p]\mathsf V(t),\qquad
\mathsf S_p=[z^{-p}]\mathsf D(z).
\end{aligned}
\tag{5}
$$

The inherited stable adjunction is $\mathsf V_p^*=\mathsf S_p$. Their finite evaluations are the actual operators $\mathcal V_p$ and $\mathcal D_p$, with the source and target alphabets specified in the screening-projection note.

On homogeneous degree $p$,

$$
\mathsf S_pF=\mathsf a_pF=F[1].
\tag{6}
$$

The positive creation terms in $\mathsf D(z)$ cannot contribute to the coefficient $z^{-p}$ on that degree. In particular,

$$
q_p=\mathsf V_p1,\qquad
\langle q_p,F\rangle_{1/2}=F[1].
\tag{7}
$$

## The exact adjoint of the weighted contraction

Let $\omega(s_m)=(-1)^{m-1}s_m$. It is a selfadjoint orthogonal involution for (2), and $E_r=\omega q_r$. Define

$$
\mathsf a_r^-=\omega\mathsf a_r\omega
=[u^r]\exp\left(
\sum_{m\ge1}(-1)^{m-1}u^m\partial_{s_m}
\right).
\tag{8}
$$

Taking adjoints in the actual order in (4) gives

$$
\boxed{
\mathcal T_n^*
=\sum_{r\ge0}c_rM_{q_r}\mathsf a_r^-
=\omega\mathcal T_n\omega.
}
\tag{9}
$$

Indeed $M_{E_r}^*=\omega\mathsf a_r\omega$, while
$\mathsf a_r^*=M_{q_r}$. Every coefficient and the finite cutoff are unchanged. This is an adjoint identity, not a claim that $\mathcal T_n$ is selfadjoint or positive.

The root state $q_p$ has a short exact adjoint image. Apply the shift in (8) to the generating function

$$
\sum_{j\ge0}q_jv^j
=\exp\left(2\sum_{m\ge1}\frac{s_mv^m}{m}\right).
$$

The extra factor is $(1+uv)^2$. Therefore

$$
\mathsf a_r^-q_p=\binom2r q_{p-r},
\tag{10}
$$

with $q_j=0$ for $j<0$. Substitution into (9) proves

$$
\boxed{
\mathcal T_n^*q_p
=q_p+2c_1q_1q_{p-1}+c_2q_2q_{p-2}.
}
\tag{11}
$$

Here $2c_1=1/n$, while $c_2$ is zero when the actual cutoff excludes that mode. Equation (11) is uniform for every $p\ge2$.

It also gives the exact boundary screening defect. On $\Lambda_p$,

$$
\boxed{
\mathsf S_p\mathcal T_n-\mathcal T_n\mathsf S_p
=2c_1\mathsf a_{p-1}\mathsf a_1
+c_2\mathsf a_{p-2}\mathsf a_2.
}
\tag{12}
$$

The $\mathcal T_n$ on the second term acts on degree zero and is the identity. Formula (12) follows either by adjunction from (11) or by evaluating (4) at $[1]$, where $E_r[1]=e_r[2]=\binom2r$.

**Bare-intertwiner obstruction.** There is no degree-preserving stable operator $B$ such that

$$
\mathcal T_n^*\mathsf V_p=\mathsf V_pB
\tag{13}
$$

even just on the vacuum line $\Lambda_0$. Equivalently, no scalar action on the vacuum turns (12) into a screening intertwiner on $\Lambda_p$.

To prove this, a degree-preserving $B$ acts on the vacuum by a scalar, so (13) would make $q_p$ an eigenvector of $\mathcal T_n^*$. The polynomials $q_1,q_2,\ldots$ are algebraically independent: $q_j=(2/j)s_j$ plus lower weighted-degree generators. In (11), the monomial $q_1q_{p-1}$ has strictly positive coefficient after combining any coincident monomials, and it differs from $q_p$. Thus (11) is not proportional to $q_p$. This proves the obstruction without a finite-degree matrix calculation.

A dressed or parameter-changing screening map is not excluded. It must account for the two actual correction channels in (11)--(12).

## The elementary state and its exact finite-boundary correction

The elementary state $e_p$ has an exact stable realization through the opposite screening, but it comes from a different vacuum state than $q_p$. For every $s\ge0$,

$$
\boxed{
\mathsf S_ph_{2p+s}=(-1)^{p+s}e_{p+s}.
}
\tag{14}
$$

Indeed expanding $h_{2p+s}[X+z^{-1}]$ gives

$$
\mathsf S_ph_{2p+s}
=\sum_{j=0}^{p+s}(-1)^j e_j[2X]h_{p+s-j}[X].
$$

The generating product $E_X(-z)^2H_X(z)=E_X(-z)$ proves (14). No finite evaluation is required for this identity.

In the other direction there is an essential stable correction:

$$
\boxed{
\mathsf V_pe_{p+s}
=(-1)^{p+s}\left(
h_{2p+s}
-\sum_{j=p+s+1}^{2p+s}
(-1)^j e_jq_{2p+s-j}
\right).
}
\tag{15}
$$

To see this, expand
$e_{p+s}[X-t^{-1}]
=\sum_{k=0}^{p+s}(-1)^ke_{p+s-k}[X]t^{-k}$.
Its product with $H_X(t)^2$ gives the partial convolution in (15). Completing that convolution uses
$E_X(-t)H_X(t)^2=H_X(t)$.

After evaluation in $p$ variables, every term in the sum in (15) vanishes. This gives the finite formula
$\mathcal V_p(e_{p+s})=(-1)^{p+s}h_{2p+s}$ from the screening-projection note. The further Grassmannian quotient kills $h_{2p+s}$. The finite opposite map kills the corresponding $e_{p+s}$ in $p-1$ variables.

At the first boundary $s=0$, the relevant diagram is therefore exact but degenerate after evaluation:

$$
h_{2p}\xrightarrow{\ \mathsf S_p\ }(-1)^pe_p
\quad\text{stably},\qquad
[h_{2p}]=0\text{ in }\mathcal G_p,\qquad
[e_p]=0\text{ in }\mathcal G_{p-1}.
\tag{16}
$$

Thus the nonzero stable boundary state $e_p$ cannot be recovered as a nonzero finite class by applying the finite generator exchange. Its source in (14) is precisely a defining complete-function relation of the finite input. Formula (15) identifies the discarded variable-count terms explicitly.

## Exact two-screening formula for the inverse pair

Let

$$
u=\mathcal T_n^{-1}e_p,\qquad
v=(\mathcal T_n^*)^{-1}q_p.
\tag{17}
$$

The actual boundary scalar is

$$
\gamma_n=\langle q_p,u\rangle_{1/2}
=\langle v,e_p\rangle_{1/2}.
\tag{18}
$$

Using (7), (14), and the actual adjunction in (5), one obtains

$$
\boxed{
\gamma_n
=(-1)^p
\left\langle
\mathsf V_p(\mathcal T_n^*)^{-1}\mathsf V_p1,\,
h_{2p}
\right\rangle_{1/2}.
}
\tag{19}
$$

This is a literal two-screening vacuum amplitude with the inverse of the actual truncated operator inserted in the middle. Replacing the middle inverse by the identity would change the quantity.

There is also a precise plethystic evaluation form. A scalar alphabet $[c]$ means $s_m[c]=c$ for every $m$; it does not mean a single variable of value $c$. The Fock reproducing identity makes $h_d$ the Riesz vector of evaluation at $[1/2]$. For every $F\in\Lambda_p$,

$$
\begin{aligned}
(\mathsf V_pF)[1/2]
&=[t^p](1-t)^{-1}F[1/2-t^{-1}]\\
&=F[-1/2].
\end{aligned}
\tag{20}
$$

The last equality holds because $F[1/2-t^{-1}]$ is a polynomial in $t^{-1}$ with exponents between zero and $p$, and every coefficient of $(1-t)^{-1}$ is one. Hence

$$
\boxed{
\gamma_n=(-1)^p
\left((\mathcal T_n^*)^{-1}q_p\right)[-1/2].
}
\tag{21}
$$

All data are real, so the real bilinear convention in (2) fixes the adjoint order without conjugation ambiguities. With complex coefficients, the corresponding Hermitian expression has the usual conjugation on its first entry.

The unweighted two-screening amplitude is zero for $p\ge2$:

$$
\langle q_p,e_p\rangle=e_p[1]=0,
\qquad
\left\langle\mathsf V_p^2 1,h_{2p}\right\rangle=0.
\tag{22}
$$

The second identity follows from (14) and adjunction, or from
$q_p[-1/2]=h_p[-1]=(-1)^pe_p[1]$. Thus a bare vacuum norm is not concealed in (19). The unknown scalar is the mixed boundary amplitude generated by the actual inverse.

Equation (9) gives one further exact form,

$$
v=\omega\mathcal T_n^{-1}E_p,
\qquad
\gamma_n
=\left\langle\mathcal T_n^{-1}E_p,h_p\right\rangle_{1/2}.
\tag{23}
$$

This remains a cross pairing of distinct states. The adjoint symmetry does not make it a positive diagonal quadratic form.

The companion [boundary-duality note](gaudin-boundary-duality.md) uses (9) to identify the exact signature of the Hermitian operator $\omega\mathcal T_n$ and records the $J_2=\omega_2$ conversion between the two boundary states. Those identities retain the finite source and quotient, but likewise do not evaluate the cross pairing in (23).

## Keeping the finite projection in the inverse test

At degree $p$, the actual adjoint primitive projection is

$$
\Pi_\partial
=I-\frac{|q_p\rangle\langle q_p|}{p+1},
\qquad
\operatorname{im}\Pi_\partial
=\ker(F\mapsto F[1]).
\tag{24}
$$

This is the inherited finite projector, realized orthogonally in the stable degree-$p$ space. Its removal of the $q_p$ line is distinct from the output evaluation quotient by $\mathbb Ce_p$. The [boundary Hodge-pair note](gaudin-boundary-hodge-pair.md) supplies the exact finite geometric interpretation of these two spaces.

In particular, the admissibility test is still

$$
\boxed{
\gamma_n=0
\quad\Longleftrightarrow\quad
\Pi_\partial u=u
\quad\Longleftrightarrow\quad
v\perp e_p.
}
\tag{25}
$$

The first equivalence retains the actual primitive projection. The second uses (18), not a replacement of the finite quotient by a positive norm. A zero scalar would place the nonzero stable preimage of the killed output line inside the admissible source hyperplane.

The finite screening formulas by themselves cannot decide (25): after passing to the finite quotients, the two classes in (16) are already zero, while (19) still requires their nonzero stable representatives and the intervening inverse. The inverse also cannot be moved past a bare screening, by (11)--(13). An effective intertwiner would have to retain the stable boundary correction (15), the finite projection (24), and the extra adjoint channels in (11).

The completed result is the exact screened realization (19)--(21) and the uniform bare-intertwiner obstruction. No sign or nonvanishing conclusion for $\gamma_n$ follows. A useful continuation must control the dressed inverse state $v$ at the negative scalar alphabet in (21), or construct a corrected screening identity that computes the same boundary amplitude. All operator identities here were derived directly from the stated generating functions; no external vertex-algebra rank theorem is imported.
