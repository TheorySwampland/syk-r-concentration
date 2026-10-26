# Primitive content of the first Wick Schur operator

Date: 2026-10-27. Author: Lacia research team.

Status: an exact common-radical theorem for the actual inverse-Lefschetz commutator family, awaiting independent review. For a fixed symplectic core form, the common radical over all free-row choices is precisely its Lefschetz-multiple subspace. Consequently the split-core first block has an exact simultaneous-divisibility obstruction. A uniform coefficient also shows that these commutators do not factor through the Lie bracket of the corresponding symplectic self-adjoint endomorphisms. No small-corank theorem for one actual commutator sum is proved.

The [unit entry](../ENTRY.md) was reread in full. This note uses the actual [split-core Schur reduction](20261027-critical-split-core-schur.md). No finite $(q,N)$ instance, enumeration, numerical rank calculation, or repeated review of an unchanged result is used.

## Actual commutator

Let $q=2m+1\ge5$, let $\dim B=2q$, and let $\omega\in\Lambda^2B$ be symplectic. Write
\[
L_\alpha:\Lambda^dB\longrightarrow\Lambda^{d+2}B,
\qquad u\longmapsto\alpha u.
\]
The middle Lefschetz map
\[
L_\omega:\Lambda^{q-1}B\longrightarrow\Lambda^{q+1}B
\]
is an isomorphism. Its inverse below is an inverse of this ordinary finite-dimensional linear map; no exterior element is inverted.

For arbitrary actual two-forms $a,b$, define
\[
S_\omega(a,b)
=L_aL_\omega^{-1}L_b-L_bL_\omega^{-1}L_a:
\Lambda^{q-1}B\longrightarrow\Lambda^{q+1}B.
\tag{1}
\]
With the top-degree pairing, (1) defines an alternating form on $\Lambda^{q-1}B$: multiplication by each even form is self-adjoint for the corresponding Poincaré pairings, and reversing the product in (1) changes its sign.

Put
\[
I_\omega=L_\omega\Lambda^{q-3}B.
\]
Every operator in (1) annihilates this entire subspace. Indeed, for $w\in\Lambda^{q-3}B$,
\[
L_\omega^{-1}L_b(L_\omega w)=L_bw,
\]
so
\[
S_\omega(a,b)(L_\omega w)=L_aL_bw-L_bL_aw=0.
\tag{2}
\]
Thus (1) descends to an alternating form on
\[
Q_\omega=\Lambda^{q-1}B/I_\omega.
\tag{3}
\]

## Exact common radical

**Theorem.** For every symplectic $\omega$,
\[
\boxed{\qquad
\bigcap_{a,b\in\Lambda^2B}\ker S_\omega(a,b)
=L_\omega\Lambda^{q-3}B.
\qquad}
\tag{4}
\]

**Proof.** The inclusion from right to left is (2). The quotient $Q_\omega$ is isomorphic to the primitive exterior power $P_\omega^{q-1}$. It is the irreducible fundamental representation of $\operatorname{Sp}(B,\omega)$ of highest weight $\varpi_{q-1}$. This is the standard symplectic construction of the fundamental modules as kernels of contraction; see [Fulton–Harris, §17.2–17.3](https://www.cimat.mx/~gil/docencia/2008/representaciones/fulton-harris.pdf).

The family (1) is equivariant under this symplectic group. Its common radical on $Q_\omega$ is therefore an invariant subspace. By irreducibility, it is either zero or all of $Q_\omega$. It remains to show that one of its descended forms is nonzero.

Choose symplectic pairs $x_i,y_i$ with
\[
\omega=\sum_{i=1}^q E_i,\qquad E_i=x_iy_i,
\]
and take
\[
a=E_1,\qquad b=E_2.
\]
Let
\[
X=x_4x_5\cdots x_q,\qquad
Y=y_4y_5\cdots y_q.
\]
These are spectator singles. On the sector containing either $X$ or $Y$, every $E_i$ with $i\ge4$ acts by zero. The relevant Lefschetz inverse is therefore the exact three-pair inverse
\[
L_\omega^{-1}(E_1E_2\,Y)
=\frac12(E_1+E_2-E_3)Y,
\tag{5}
\]
and the analogous expressions obtained by permuting $1,2,3$. This is a restriction of the same full inverse in (1), since multiplication preserves the spectator sector and its restricted middle map is an isomorphism.

Writing $S=S_\omega(E_1,E_2)$, one obtains
\[
\begin{aligned}
S(E_1Y)&=\tfrac12(E_1E_2-E_1E_3)Y,\\
S(E_2Y)&=\tfrac12(-E_1E_2+E_2E_3)Y,\\
S(E_3Y)&=\tfrac12(E_1E_3-E_2E_3)Y.
\end{aligned}
\tag{6}
\]
Both
\[
u=(E_1-E_3)X,\qquad
v=(E_2-E_3)Y
\]
are primitive: contraction kills the difference of the two indicated pairs and kills every spectator single. Relative to the volume $E_1E_2E_3XY$, equation (6) gives
\[
\operatorname{top}_B\bigl(u\,S(v)\bigr)=\frac32\ne0.
\tag{7}
\]
The descended family is therefore nonzero. Its invariant common radical is zero, proving (4). $\square$

This calculation is uniform in $q$. It uses a fixed coefficient with arbitrary spectator singles, not a finite exterior instance or rank enumeration.

## A Lie-bracket reduction fails

The same coefficient rules out a tempting simplification of (1). Associate to a two-form $a$ the $\omega$-self-adjoint endomorphism $A_a$ defined by
\[
a(u,v)=\omega(A_au,v),
\]
with the equivalent dual convention if the exterior generators are regarded as vectors. For $a=E_1$ and $b=E_2$, the endomorphisms $A_a,A_b$ are coordinate-plane projectors and hence commute:
\[
[A_a,A_b]=0.
\]
Nevertheless (7) shows
\[
S_\omega(a,b)|_{P_\omega^{q-1}}\ne0.
\tag{8}
\]
Thus the primitive commutator family cannot be expressed solely as the action of $[A_a,A_b]$. A reduction retaining only that Lie-algebra component would lose a genuine contribution to the actual Schur form.

This does not exclude a representation-theoretic description containing additional components. It also does not establish a common sign after a separate complex-structure or Hodge identification.

## Exact forced radical for the split core

Retain the actual split-core coefficient with $m$ symplectic forms $\omega_1,\ldots,\omega_m$ and free row pairs $(a_i,b_i)$. Its first-block Schur operator is
\[
S(\mathbf a,\mathbf b)
=\sum_{i=1}^mS_{\omega_i}(a_i,b_i)
\tag{9}
\]
on $\Lambda^{q-1}B$.

Because the free row pairs are independent parameters, (4) gives
\[
\boxed{\qquad
\bigcap_{\mathbf a,\mathbf b}
\ker S(\mathbf a,\mathbf b)
=
\bigcap_{i=1}^m
\omega_i\Lambda^{q-3}B.
\qquad}
\tag{10}
\]
For the nontrivial inclusion, set every free pair except the $i$th to zero. A vector killed by every sum in (9) must then be killed by every $S_{\omega_i}(a_i,b_i)$ separately, and (4) applies.

The canonical product
\[
p=\omega_1\omega_2\cdots\omega_m
\]
belongs to the right side of (10). It is nonzero on the nonempty open containing the common symplectic specialization. No assertion that this intersection is only $\mathbb Cp$ is made here.

There is also an exact quotient formulation. Let
\[
\pi_i:\Lambda^{q-1}B\longrightarrow Q_{\omega_i},
\qquad
\Phi=(\pi_1,\ldots,\pi_m).
\]
Then
\[
\ker\Phi=\bigcap_i\omega_i\Lambda^{q-3}B,
\]
and (9) is the pullback along $\Phi$ of the direct sum of the actual descended forms:
\[
S(\mathbf a,\mathbf b)
=
\Phi^{\mathsf T}
\left(\bigoplus_{i=1}^m\overline S_{\omega_i}(a_i,b_i)\right)
\Phi.
\tag{11}
\]
Each quotient has dimension
\[
\dim Q_{\omega_i}
=\binom{2q}{q-1}-\binom{2q}{q-3}.
\tag{12}
\]
Equations (10)–(11) separate two necessary rank questions: simultaneous divisibility by the distinct core forms, and the radical of the particular direct-sum pairing restricted to $\operatorname{im}\Phi$.

## Rank target

The theorem concerns the common radical over all free-row choices. It does not show that one generic choice has this radical, nor that one generic individual commutator is nondegenerate on its primitive quotient. A family of alternating forms can have zero common radical while every member remains singular.

For the split-core route to produce a small-corank actual $M_1$, the next requirements are therefore concrete:

* Bound $\dim\bigcap_i\omega_i\Lambda^{q-3}B$ for a uniform actual collection of distinct symplectic forms.
* Control the radical of the single pairing in (11) on $\operatorname{im}\Phi$, retaining its actual $m$ decomposable free-row pairs.
* If a compact-conjugation construction is used, prove the required common sign or blockwise sign directly; the Lie-bracket shortcut is unavailable by (8).

No lower-degree injection theorem or new critical witness follows from this common-radical result alone.
