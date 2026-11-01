# A maximal-excess boundary for the actual spin compound

Date: 2026-11-01. Status: a new uniform representation-theoretic constraint, pending independent review. It gives a necessary boundary condition on every highest raw kernel tensor of the fixed actual spin net. It does not prove a coefficient-rank floor growing with \(h\), and does not replace the actual eta incidence.

The unit [entry](../ENTRY.md) was read in full. This continues the [positive-label rank-two theorem](positive-label-rank-two.md). The present argument is symbolic and uses no finite physical-parameter calculation.

## Actual normalization and representation

Put \(n=2h\), \(U=V_n=\operatorname{Sym}^n\mathbb C^2\), \(A=\Lambda^2U\), and retain

\[
\Omega_*=xF-yH-zE.
\]

Let \(B=(M_{s,2c})_d\) be one complete positive-label body source, \(c\ge1\), \(d=s+c-1\), and identify its quadratic target with \(B\) by the accepted isomorphism \(\Delta=xz-y^2\). The normalized actual compound is

\[
\mathcal K=(1\otimes\Delta^{-1})\Lambda^2\Omega_*:
A\otimes B\longrightarrow A\otimes B.
\tag{1}
\]

The inverse in (1) is the inverse of the proved linear isomorphism between these two specific body degrees. It is not localization of the body ring.

Use spin notation

\[
A=\bigoplus_{J=1,3,\ldots,n-1}V_{2J},
\qquad B=\bigoplus_{L\ge0}W_L\otimes V_{2L},
\tag{2}
\]

retaining every multiplicity space \(W_L\). The actual compound is diagonal-\(\operatorname{SL}_2\)-equivariant. Its nonconstant tensor-operator part is the contraction of two spin-two operators, since the body quadratic representation is \(V_4\oplus V_0\). The invariant part is proportional to \(\Delta\), and after (1) is a spin-zero operator.

For each \(L\), define the actual upward body map

\[
X_L:W_L\longrightarrow W_{L+2}
\tag{3}
\]

by applying \(\Delta^{-1}x^2\) to the highest vector in \(W_L\otimes V_{2L}\). It lands in highest weight \(2L+4\), so (3) is well-defined. In particular, \(X_Lc=0\) means literal vanishing of \(x^2\gamma_c\) in the full quadratic body target.

## Coefficient rank bounds every Clebsch–Gordan excess

Fix a highest tensor of total spin \(T\). For each pair \((J,L)\) occurring in its decomposition, set

\[
k=J+L-T.
\tag{4}
\]

The Clebsch–Gordan highest vector is nonzero precisely in the usual range \(0\le k\le\min(2J,2L)\), and has a binary-polynomial representative

\[
h^T_{J,L}
=(uf-ve)^k u^{2J-k}e^{2L-k}.
\tag{5}
\]

Expanding the bracket shows that its tensor rank between the two representation factors is exactly \(k+1\): all \(k+1\) binomial coefficients are nonzero, and both lists of monomials are independent.

For a general highest tensor \(a\), its \((J,L)\)-component has the form \(h^T_{J,L}\otimes c_{J,L}\), with \(c_{J,L}\in W_L\). Project to the auxiliary summand and apply a multiplicity functional that is nonzero on \(c_{J,L}\). These operations cannot increase coefficient rank. Consequently

\[
\boxed{c_{J,L}\ne0\quad\Longrightarrow\quad
\operatorname{rank}_{\mathrm{coeff}}(a)\ge J+L-T+1.}
\tag{6}
\]

Thus a rank-at-most-\(r\) highest tensor only uses excesses \(0,\ldots,r-1\). The converse is not asserted: different allowed components can have independent coefficient images and raise the total rank.

## The simultaneous upward transition is nonzero

For \(J<n-1\), the upward auxiliary spin-two map from \(V_{2J}\) to \(V_{2J+4}\) is nonzero. Indeed its highest component is \(E_1E_2\), and on the actual auxiliary highest vector

\[
w_m=(u_1v_2-v_1u_2)^m(u_1u_2)^{n-m},
\qquad m=n-J\ge3,
\]

one has the exact identity

\[
E_1E_2w_m=-m(m-1)w_{m-2}\ne0.
\tag{7}
\]

The simultaneous transition

\[
(J,L)\longrightarrow(J+2,L+2)
\tag{8}
\]

of the actual contracted operator is a nonzero scalar multiple of \(X_L\) on every allowed total-spin channel. A direct polynomial argument avoids any possible zero from a recoupling convention. Each upward intertwiner is a Cartan product with \(V_4\). Contracting the two \(V_4\) factors with their nondegenerate invariant pairing is, in binary-polynomial coordinates, multiplication by

\[
(uf-ve)^4.
\]

It sends (5) exactly to a nonzero multiple of \(h^T_{J+2,L+2}\). Multiplication in the polynomial ring is injective; the auxiliary reduced scalar is nonzero by (7). Thus the transition in (8) has no additional recoupling zero.

This assertion concerns the actual spin net after the proved body normalization, not an independently chosen quadratic matrix.

## Every maximal excess lies on an actual boundary

Let \(a\ne0\) be a highest tensor in \(\ker\mathcal K\), of total spin \(T\). Choose any nonzero component \(c_{J,L}\) at maximal excess \(k_{max}\), equivalently at maximal \(J+L\).

Project \(\mathcal K a\) to auxiliary spin \(J+2\), body spin \(L+2\), and the same total spin \(T\). The spin-two selection rule permits only source auxiliary spins \(J,J+2,J+4\), because all auxiliary spins in (2) are odd. The body source spin is at least \(L\), since a spin-two operator changes spin by at most two. Every other possible parent therefore has larger \(J'+L'\) than \(J+L\), and is absent by maximality. The spin-zero part also has an absent parent at the output pair itself.

Accordingly this output receives only the transition (8) of \(c_{J,L}\). If \(J<n-1\), its nonzero coefficient from the preceding section forces

\[
\boxed{X_Lc_{J,L}=0.}
\tag{9}
\]

The full statement is therefore

\[
\boxed{
\text{Every maximal-excess component of a highest raw kernel lies either at }
J=n-1\text{ or in }\ker X_L.}
\tag{10}
\]

For positive body labels, the highest-line trichotomy proved from the full null window in [positive-label-rank-two.md](positive-label-rank-two.md) gives the concrete interpretation

\[
X_Lc_{J,L}=0
\quad\Longrightarrow\quad
\dim S_2\gamma_{c_{J,L}}\in\{3,5\}.
\tag{11}
\]

The rank-three case has \(x\gamma=0\); the rank-five case has exact quadratic annihilator \(\mathbb Cx^2\). Thus the highest kernel cannot terminate at a lower auxiliary spin and a body highest coefficient with six independent quadratic outputs.

## Scope of propagation

Equations (6) and (10) give a finite-band necessary condition for low-rank kernel tensors, and identify exactly where a proposed propagation argument must stop or change direction. They do not prove that every boundary coefficient propagates across a growing number of nonzero components. The body upward map may have a real kernel, and the top auxiliary spin is a real boundary.

In particular the smallest positive body block \(M_{0,2}\) has critical source \(V_2\) only, so its upward map \(X_1\) is identically zero. The separate [spin resonance calculation](spin-rank-propagation.md) identifies an infinite actual rank-three resonance in that block. Its already established complete generic injection remains available; the special spin witness alone cannot supply an increasing coefficient-rank floor uniformly in \(h\).

The useful next version of this method must therefore combine (10) with a different actual witness or a deformation that removes the surviving boundary components, while retaining all source multiplicities and the full Cartan relations. No generic RC obstruction follows from the fixed-witness boundary.
