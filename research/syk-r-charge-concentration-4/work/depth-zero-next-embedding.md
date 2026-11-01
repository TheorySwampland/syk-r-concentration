# An explicit all-label depth-zero next-kernel embedding

Date: 2026-11-01. Status: the product embedding and its exhaustion of the matched next kernel have complete uniform derivations. After Owner resumed the exploration, the [fused spectrum](depth-zero-fused-spectrum.md) and [crossed Racah formula](depth-zero-crossed-racah.md) evaluated the entire crossed scalar. The final antisymmetric lift and all-label generic compound injection remain unresolved. The derivation and original stopping point below are retained with their subsequent continuation identified.

The [entry](../ENTRY.md) was reread in full during this continuation. The complete homogeneous model is [depth-zero-body-model.md](depth-zero-body-model.md). The first-factor character argument is retained in the exhaustion proof below. All parameters remain symbolic; no finite physical-instance rank is used.

## Full physical channel

Let $c\ge2$, $h\ge2c-1$, $n=2h$, and $U=\operatorname{Sym}^{2h}\mathbb C^2$. The physical channel has

$$
(a,b,s)=(h+1-2c,2c,0).
$$

Its complete body module is

$$
M_{0,2c}=\operatorname{Sym}^{2c}
\bigl(\langle e,f\rangle\oplus\langle u,v\rangle\bigr),
$$

with actual commuting actions

$$
x=u\partial_f,\qquad
y=\tfrac12(v\partial_f-u\partial_e),\qquad
z=-v\partial_e.
\tag{1}
$$

The critical, middle, and next body levels have old/new bidegrees $(c+1,c-1)$, $(c,c)$, and $(c-1,c+1)$. Write them as $B_-,B_0,B_+$, respectively. The actual matched first-factor maps are

$$
\Omega_-:U\otimes B_-\longrightarrow U\otimes B_0,
\qquad
\Omega_+:U\otimes B_0\longrightarrow U\otimes B_+,
\tag{2}
$$

where

$$
\Omega=xF-yH-zE
$$

and $E,F,H$ are the same auxiliary spin generators. The fixed invariant auxiliary form supplies the suppressed dual identification.

## One invariant operator polynomial

Put

$$
I=ev-fu,
\qquad
\mathsf Q=euF-\tfrac12(ev+fu)H-fvE.
\tag{3}
$$

Both $I$ and $\mathsf Q$ are invariant under the diagonal body and auxiliary $\operatorname{SL}_2$, the former acting by scalar multiplication. Define

$$
\boxed{
\Psi_c:U\longrightarrow U\otimes B_0,
\qquad
\Psi_c(w)=\prod_{j=1}^{c}(\mathsf Q-jI)\,w.
}
\tag{4}
$$

The factors commute with one another, since each is a polynomial in the single matrix-valued operator $\mathsf Q$ and the scalar $I$. Formula (4) has exact old/new bidegree $(c,c)$ and retains every middle body component. It does not select only a highest harmonic representative.

## The full differential kills the product

By diagonal equivariance, it is enough to evaluate the new spinor at $(u,v)=(1,0)$. Every nonzero new spinor is in its $\operatorname{SL}_2$ orbit, and a polynomial identity on that dense set is global.

At this specialization, let $J=H/2$. Then

$$
I=-f,\qquad\mathsf Q=eF-fJ,
\qquad\Omega=J\partial_e+F\partial_f,
\qquad[J,F]=-F.
\tag{5}
$$

The exact normal-ordered product identity is

$$
\boxed{
\prod_{j=1}^{c}\bigl(eF-f(J-j)\bigr)
=\sum_{i=0}^{c}(-1)^i\binom ci
e^{c-i}f^iF^{c-i}(J-c)_i,
}
\tag{6}
$$

where $(J-c)_i=(J-c)(J-c+1)\cdots(J-c+i-1)$. It follows by induction: commute a polynomial in $J$ past the final $F$ using $g(J)F=Fg(J-1)$, and then use the binomial recurrence. No auxiliary matrix dimension is expanded.

Apply $J\partial_e+F\partial_f$ to the right side of (6). The coefficient of $e^{c-i-1}f^i$ from the first term is

$$
(-1)^i\binom ci(c-i)
F^{c-i}(J-c)_{i+1}.
$$

The contribution from the next index through the second term is its negative, since $(c-i)\binom ci=(i+1)\binom c{i+1}$. Thus every coefficient cancels, proving the full polynomial identity

$$
\boxed{\Omega_+\Psi_c=0.}
\tag{7}
$$

The map is nonzero: at $(u,v)=(1,0)$, the coefficient of $e^c$ in (6) is $F^c$, which is nonzero for $c\le2h$. That condition holds throughout the physical range. Since (4) is equivariant and $U$ is irreducible, it is injective.

## Exhaustion of the next kernel

The accepted matched critical first-factor theorem in [spin-compound-product-kernel.md](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md) has its entire kernel in the trivial symplectic body type. The present type $(2^a,1^{2c})$ is nontrivial, so $\Omega_-$ in (2) is injective. The complete body Frobenius transpose makes $\Omega_+$ surjective.

Now

$$
\dim B_0=(c+1)^2,
\qquad\dim B_+=c(c+2),
$$

so

$$
\dim\ker\Omega_+=(2h+1)
\bigl((c+1)^2-c(c+2)\bigr)=2h+1.
\tag{8}
$$

Equivariantly, $B_0=R_0\oplus\cdots\oplus R_c$ and $B_+=R_1\oplus\cdots\oplus R_c$. Exact character subtraction therefore identifies the whole next kernel with one $R_h$.

The injective map (4) has precisely that dimension. Consequently

$$
\boxed{
\Psi_c:U\xrightarrow{\sim}\ker\Omega_+
\subset U\otimes B_0.
}
\tag{9}
$$

This is the actual embedding of the entire next kernel. Its coefficients are fixed by the original matched matrix and the full body realization, not by an arbitrary representation isomorphism.

## The retained crossed pairing and exact stopping point

Let $\mathscr F_c$ be the complete nondegenerate middle-body Frobenius pairing on $B_0$, in any one fixed nonzero normalization. Write

$$
\Psi_c(w)^a=\sum_iY_{ai}\,w_i,
\qquad
Y=\prod_{j=1}^{c}(\mathsf Q-jI).
$$

The actual crossed pairing on $U\otimes U$ is then explicitly

$$
\boxed{
\mathcal C_c((b,i),(a,j))
=\mathscr F_c(Y_{ai},Y_{bj}).
}
\tag{10}
$$

The auxiliary positions are crossed as displayed. Replacing (10) by the ordinary Gram contraction of the embeddings changes the first-factor image condition.

The pairing is invariant, and $U\otimes U=\bigoplus_{T=0}^{2h}R_T$ is multiplicity free. Thus (10) reduces the crossed radical to one scalar on each total spin. The subsequent [complete Racah evaluation](depth-zero-crossed-racah.md) proves that this scalar is $(-1)^T(c!)^2\mathcal P_c^{(h)}(T(T+1))$, where $\mathcal P_c^{(h)}$ is an explicit real monic polynomial of degree $c$. Its coefficients retain the actual middle Frobenius pairing and crossed auxiliary placement.

Even after the crossed radical is known, the unique preceding first-factor lift must satisfy the original auxiliary antisymmetry condition before it gives a raw second-compound kernel vector. That condition has not been removed or evaluated. The complete $c=2$ generic injection proved in [depth-zero-four-injection.md](depth-zero-four-injection.md) remains separate evidence, not a substitute for this all-$c$ calculation.

At the earlier quota stop, the uncompleted task was the contraction of (4) against the full middle pairing. That contraction is now recorded in the linked continuation. The remaining obligation is the antisymmetric lift and an actual uniform treatment of the crossed kernel, for example through its integer-spin zeros or a full normal deformation. No all-label injection or RC conclusion is asserted.
