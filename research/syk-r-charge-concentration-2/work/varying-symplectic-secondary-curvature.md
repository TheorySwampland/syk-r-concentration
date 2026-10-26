# Primitive four-form curvature of the secondary kernel

Date: 2026-10-27. Author: Lacia.

## Status

With the actual odd coefficient fixed, the second variation of the remaining secondary kernel is governed exactly by a primitive four-form component of the product of two cycle classes. The formula retains the changing kernel and its actual cycle and boundary equations. It also isolates a sufficient positivity condition that would eliminate the kernel; that condition is not established here.

The first two variations do not by themselves force the kernel to be constant or the primitive four-form to vanish. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Fixed coefficient and moving symplectic form

Let

$$
q=2p+5,\qquad p\ge2,\qquad N=6p+12=2n,
\qquad n=3p+6.
\tag{1}
$$

Fix one actual coefficient $\eta\in E^q$. Impose the ordinary lower gap and the all-symplectic-form injections of [secondary-almost-lefschetz-injection.md](secondary-almost-lefschetz-injection.md). When invoking the positivity implication below, also impose the coefficient open from [secondary-cohomological-multiplier-rank.md](secondary-cohomological-multiplier-rank.md). These are compatible nonempty full-coefficient opens.

The cohomology space

$$
C=H_\eta^{q+1}
$$

is fixed while the symplectic two-form $L$ varies. Its actual symmetric pairing is

$$
B_L(d,e)=\int_W L^pde,
\qquad K_L=\ker B_L.
\tag{2}
$$

Choose a nonempty constant-rank open of symplectic forms, for example the maximum-rank open for this fixed $\eta$. Then $K_L$ is a vector bundle, and $B_L$ induces a nondegenerate symmetric form $\overline B_L$ on $C/K_L$.

The products in (2) and below are independent of cycle representatives even before taking a top coefficient. Replacing a cycle $d$ by $d+\eta v$ changes $de$ by $(\eta v)e=0$, because $e$ is an $\eta$-cycle. Products of two boundary corrections vanish by $\eta^2=0$.

Fix a base point $L$ in this open. For $M\in E^2$ and $d\in K_L$, extend $d$ to a local kernel section and define its intrinsic derivative

$$
\phi_M(d)=[\partial_Md]\in C/K_L.
\tag{3}
$$

The class is independent of the extension: the derivative of a kernel section vanishing at the base point lies in $K_L$. Tangent directions are arbitrary elements of $E^2$, because symplectic forms form an open subset there.

There are actual cycle and boundary representatives behind this derivative. Choose local cycle lifts, still denoted $d(L)$, and the unique source $c(L)\in E^{q-4}$ such that

$$
L^pd=\eta c,\qquad \eta d=0.
$$

Existence follows from the cohomological radical equation; uniqueness uses the ordinary lower gap. Differentiation with $\eta$ fixed gives the literal equations

$$
\boxed{
L^p d_M+pL^{p-1}Md=\eta c_M,
\qquad \eta d_M=0.
}
\tag{4}
$$

Changing a cycle lift by $\eta v(L)$ changes $c(L)$ by $L^pv(L)$ and preserves (4). Thus no independent representative or coefficient is introduced.

## First variation

For $d,e\in K_L$, differentiation of $B_L(d,e)=0$ eliminates the derivatives of the two kernel sections, since either remaining argument is radical. It gives

$$
\int L^{p-1}Mde=0\qquad(M\in E^2).
$$

Top exterior duality therefore yields the literal identity

$$
\boxed{L^{p-1}de=0\qquad(d,e\in K_L).}
\tag{5}
$$

The kernel derivative is characterized without a choice of extension by

$$
\boxed{
\overline B_L(\phi_M(d),[u])
=-p\int L^{p-1}Mdu
\qquad(u\in C).
}
\tag{6}
$$

The right side vanishes on $u\in K_L$ by (5), so it defines the stated quotient covector. In particular $\phi_L=0$, consistently with the fact that rescaling $L$ does not change its kernel.

## Actual second variation

For $M,N\in E^2$ and $d,e\in K_L$, one has

$$
\boxed{
\begin{aligned}
&\overline B_L(\phi_N(d),\phi_M(e))
+\overline B_L(\phi_M(d),\phi_N(e))\\
&\qquad=p(p-1)\int L^{p-2}MNde.
\end{aligned}}
\tag{7}
$$

Indeed, differentiate the first conormal equation $(\partial_MB_L)(d,e)=0$ in the constant direction $N$. Its second derivative contributes $p(p-1)\int L^{p-2}MNde$. The two derivatives of the kernel sections contribute the negatives of the two terms on the left of (7), by (6).

For one source, this specializes to

$$
\boxed{
\overline B_L(\phi_M(d),\phi_N(d))
=\frac{p(p-1)}2\int L^{p-2}MN d^2.
}
\tag{8}
$$

The mixed statement is the symmetrized relation (7); it does not identify its two left-hand terms separately. If $M$ is decomposable, $M^2=0$, and (7) with $N=M$ shows that the whole subspace $\phi_M(K_L)$ is totally isotropic. This is also consistent with the exact affine pencil $(L+tM)^p=L^p+ptL^{p-1}M$.

## Primitive four-form component

Put

$$
\Omega_{d,e}=L^{p-2}de\in E^{N-4}.
$$

Equation (5) says $L\Omega_{d,e}=0$. The kernel of $L:E^{N-4}\to E^{N-2}$ is exactly the top Lefschetz string of primitive degree four. Hence there is a unique $\omega_{d,e}\in P_L^4$ with

$$
\boxed{
\Omega_{d,e}=L^{n-4}\omega_{d,e}.
}
\tag{9}
$$

Thus (7) sees precisely this primitive four-form component. The scalar and primitive-two-form components have already been removed by first variation.

A small quantitative observation is available. For any nonzero $\omega\in P_L^4$, the bilinear form

$$
(M,N)\longmapsto\int L^{n-4}\omega MN
\quad\text{on }E^2
$$

has rank at least six. By symplectic highest-weight degeneration it suffices to evaluate at $\omega=e_1e_2e_3e_4$. Torus weights make its entire support the six-dimensional space spanned by $f_if_j$, $1\le i<j\le4$, and there it pairs complementary two-sets nondegenerately. Consequently

$$
\omega_{d,d}\ne0
\quad\Longrightarrow\quad
\operatorname{rank}\bigl[M\mapsto\phi_M(d)\bigr]\ge6.
\tag{10}
$$

This is a derivative constraint, not a useful upper bound on the secondary radical. Conversely, $\omega_{d,d}=0$ only makes the derivative-image span isotropic; it does not make that span zero.

## A precise positivity condition

The two-jet formula identifies the additional input a compact argument would need. Suppose, at every point of a nonempty constant-rank open, there are antilinear involutions $\tau_K$ on $K_L$ and $\tau_Q$ on $C/K_L$, together with a compact symplectic conjugation $\sigma$ on $W$, such that

$$
\sigma L=L,\qquad
\tau_Q\phi_M(d)=\phi_{\sigma M}(\tau_Kd),
\tag{11}
$$

and the Hermitian form

$$
h(v,w)=\overline B_L(v,\tau_Qw)
$$

is definite, up to one fixed sign, on the span of all actual derivative images $\phi_M(d)$.

**Conditional consequence.** Under these hypotheses, $K_L=0$ on that open.

To prove it, choose an orthonormal basis $M_j$ of $E^2$ for an invariant compact Hermitian metric. The invariant four-form $\sum_jM_j\sigma M_j$ is a scalar multiple of $L^2$. Apply (7) to $e=\tau_Kd$ and to $M_j,\sigma M_j$, and sum over $j$. Compatibility (11) makes the left side twice the sum of the squared Hermitian norms of $\phi_{M_j}(d)$. The right side is a scalar multiple of

$$
\int L^p d\tau_Kd=B_L(d,\tau_Kd)=0.
$$

Definiteness forces every $\phi_M(d)$ to vanish. Thus the kernel subspace is locally constant in the fixed space $C$.

If a nonzero class $d$ belonged to this locally constant kernel, then $L^p[d]=0$ for every $L$ in a nonempty symplectic open. Such powers span $E^{2p}$: a linear functional vanishing on them vanishes polynomially on all two-forms, and polarization then makes it vanish on every product of $p$ two-forms, which span $E^{2p}$. Hence every multiplier in $E^{q-5}$ would kill $[d]$ in cohomology. This contradicts the accepted positive multiplier-rank bound for every nonzero class. Therefore the locally constant kernel is zero.

The conjugations in (11) must act on the cohomology for the same actual $\eta$. The usual compact conjugation does not automatically do so: it sends $\eta$-cycles to $\sigma\eta$-cycles, and its square on the odd coefficient is $-1$. No construction of the required same-coefficient involutions or definite derivative pairing is supplied here.

## Cancellation obstruction

Equation (4) cannot be simplified by canceling $L^{p-1}$ after passing to cohomology. It gives

$$
L^{p-1}\bigl(L[d_M]+pM[d]\bigr)=0
\quad\text{in }H_\eta^{2q-4}.
\tag{12}
$$

The class in parentheses has degree $q+3$. The all-degree near-mirror theorem provides only the exponent $p-3$ at that degree when $p\ge4$; for $p=2,3$, that degree lies beyond the theorem's source range. It therefore gives no injection for the power appearing in (12).

The explicit term (9) records the resulting nonzero second-order possibility. Without a further condition such as (11), commuting quadratic directions and the near-mirror rows do not eliminate it. The multiplicity of the remaining strings $[q+1,2q-6]$ is still unresolved.
