# Mixed cubic repair mechanism

Date: 2026-10-07. Author: Lacia, `/root/mixed_cubic_repair_mechanism`, with a bounded contraction-identity contribution from `/root/mixed_cubic_repair_mechanism/contraction_identity`. Status: bounded analytic contributor result; no independent review is claimed. No numerical rank or parameter scan, certificate replay, input edit, aggregate edit, or commit was performed. The Markdown style skill was applied.

The exploration entry, input guide, and fixed `conj:RC` were read completely. The target remains generic RC for every finite dimension and every odd order. This note does not prove that target, a new finite case, or an iterative fusion theorem.

## Outcome

For the actual mixed quintic candidate in [the fusion reset](higher-order-fusion-reset.md), opposite-block pure cubics give a concrete repair of its identified endpoint sectors. The repair remains injective after quotienting by the primary image from auxiliary degree two. That quotient is essential: injectivity into unreduced old cohomology would not suffice.

More precisely, under the reset's actual compatibility isomorphism \(\Gamma\), and actual cubic isomorphisms \(S_i:B_i\to T_i\), choosing

\[
E_{23}=S_2,\qquad E_{12}=S_1
\tag{1}
\]

identifies the sectors \(U\oplus V\) with the complete \((1,3)\) and \((3,1)\) summands of the relevant primary cokernel. Its remaining summand is exactly

\[
\frac{D_1\otimes D_2}{L_1B_1\otimes L_2B_2}.
\tag{2}
\]

Thus the previously constructed cycles with leading auxiliary class in \(x_1U\oplus x_3V\) cannot be lifted to cycles after (1), even with arbitrary higher-auxiliary corrections. This is an actual multiplication-and-lift implication, rather than classwise coefficient separation.

It does not establish full endpoint injectivity: the other primary-kernel classes and the source with auxiliary degree zero remain. The accepted thirteen- and fifteen-variable blocks supply the cubic-isomorphism input, but they do not supply a compatible \(\Omega\) or prove its preservation after fusion. The final section records why retaining contraction homotopies and allowing two different types of output data remain necessary.

## Actual setup

Let \(C_i\in\Lambda^5V_i\) be actual strong quintics, with

\[
\dim V_i=2m_i+3,\qquad
H_{C_i}^{m_i+j}=H_i^j\quad(0\le j\le3),
\]

and no cohomology outside those degrees. Write

\[
(B_i,J_i,D_i,T_i)=(H_i^0,H_i^1,H_i^2,H_i^3),
\qquad
(\dim B_i,\dim J_i,\dim D_i,\dim T_i)=(a_i,b_i,b_i,a_i).
\]

Let \(L_i\in\Lambda^2V_i\) be actual quadratics with injective maps

\[
l_i:B_i\hookrightarrow D_i.
\]

By exterior duality, their other possible nonzero maps

\[
r_i:J_i\twoheadrightarrow T_i
\]

are surjective. Put \(K_i=\ker r_i\), so \(\dim K_i=b_i-a_i\). All products below denote actual induced exterior multiplication. In particular the two occurrences of \(L_i\) are the actions of the same coefficient, rather than separately prescribed maps.

Set \(M=m_1+m_2\), \(H=H_1\otimes H_2\), \(B=B_1\otimes B_2\), and let \(\Omega\in V_1\otimes V_2\) be an actual mixed quadratic. Define

\[
A_1=\Omega L_2,\qquad A_2=L_1L_2,\qquad A_3=\Omega L_1.
\]

The physical quintic is

\[
\begin{aligned}
F={}&C_1+C_2+x_1A_1+x_2A_2+x_3A_3\\
&+x_1x_2E_{12}+x_1x_3E_{13}+x_2x_3E_{23}
+x_1x_2x_3Q.
\end{aligned}
\tag{3}
\]

Here every \(E_{ij}\) is an actual old cubic and \(Q\) an actual old quadratic. The old auxiliary-degree-zero coefficient remains \(C_1+C_2\). Assume

\[
\Gamma=(\Omega L_1L_2)_*:B\xrightarrow{\sim}T_1\otimes T_2.
\tag{4}
\]

The existence of (4) on the accepted cubic-port inputs is not proved here.

The total dimension is \(N=2M+9\). The relevant endpoint degree is \(p=M+2=(N-5)/2\), one below the desired strong bottom. It belongs to the allowed zero-index residue; an obstruction at this degree would not refute fixed RC or GCW.

## Primary cokernel with its actual splitting

In degree \(p\), the transferred source of auxiliary degree two is \(B\otimes\Lambda^2\langle x_1,x_2,x_3\rangle\). Its primary map, after identifying the top auxiliary line, is

\[
T:B^{\oplus3}\longrightarrow H^{M+4},
\qquad (z_1,z_2,z_3)\longmapsto A_1z_1+A_2z_2+A_3z_3,
\tag{5}
\]

with fixed exterior signs absorbed into the three source identifications. The target has exactly the three bidegrees

\[
H^{M+4}=(J_1\otimes T_2)\oplus(D_1\otimes D_2)\oplus(T_1\otimes J_2).
\tag{6}
\]

The three terms of (5) land in the respective summands. Condition (4) makes each term injective. More is true for the first and third terms. On the first summand,

\[
(r_1\otimes1)A_1=\Gamma,
\qquad
\ker(r_1\otimes1)=K_1\otimes T_2.
\]

Therefore

\[
J_1\otimes T_2=A_1B\oplus(K_1\otimes T_2).
\tag{7}
\]

The projection onto the second term is the actual formula

\[
\pi_{13}=1-A_1\Gamma^{-1}(r_1\otimes1).
\tag{8}
\]

Similarly,

\[
T_1\otimes J_2=A_3B\oplus(T_1\otimes K_2),
\qquad
\pi_{31}=1-A_3\Gamma^{-1}(1\otimes r_2).
\tag{9}
\]

Finally, \(A_2B=l_1B_1\otimes l_2B_2\). Combining (6)–(9) gives the explicit quotient identification

\[
\boxed{
\operatorname{coker}T\simeq
(K_1\otimes T_2)
\oplus
\frac{D_1\otimes D_2}{l_1B_1\otimes l_2B_2}
\oplus
(T_1\otimes K_2).
}
\tag{10}
\]

No arbitrary complements of \(J_i\) have been chosen. Its dimensions are respectively

\[
(b_1-a_1)a_2,\qquad b_1b_2-a_1a_2,\qquad a_1(b_2-a_2).
\tag{11}
\]

## Literal repair and the quotient obstruction

The reset exhibits the old sectors

\[
U=K_1\otimes B_2,\qquad V=B_1\otimes K_2.
\tag{12}
\]

For \([u]\in U\), choose old representatives and a primitive with

\[
d_0u=0,\qquad d_0v=L_1u,\qquad d_0=C_1+C_2.
\]

If \(Y=x_2L_2+x_3\Omega\), then \(Y^2=0\), and the actual expression

\[
\alpha(u)=x_1(u+Yv)
\tag{13}
\]

is a cycle for (3) when its three cubic coefficients vanish. Every top coefficient \(x_1x_2x_3Q\) vanishes on (13). A companion formula in the ideal \((x_3)\) produces the corresponding cycle for \([v]\in V\).

Add (1), leave \(E_{13}\) arbitrary, and keep \(Q\) arbitrary. On (13), the only newly nonzero term is, up to a fixed sign,

\[
x_1x_2x_3S_2u.
\tag{14}
\]

Its action on the correction in (13) has excessive auxiliary degree. The companion residual is \(x_1x_2x_3S_1v\). In particular \(E_{13}\) cannot change this restriction.

Assume now that the actual cubics give isomorphisms

\[
s_i=(S_i)_*:B_i\xrightarrow{\sim}T_i.
\tag{15}
\]

The residual of a combination of (13) and its companion, projected to (10), is

\[
\begin{aligned}
\overline J:U\oplus V&\longrightarrow\operatorname{coker}T,\\
(u,v)&\longmapsto
\bigl((1\otimes s_2)u,\ 0,\ \pm(s_1\otimes1)v\bigr).
\end{aligned}
\tag{16}
\]

Both components are isomorphisms onto the two outer summands in (10). Thus \(\overline J\) is injective, with precisely the middle cokernel (2).

The passage to this quotient accounts for all relevant lifts. To see this without discarding incoming boundaries, contract the old complex onto its actual cohomology. If \(\delta_a\) denotes the perturbation of auxiliary degree \(a\), the exact transferred components are

\[
\begin{aligned}
\mathcal D_1&=p\delta_1i,\\
\mathcal D_2&=p\delta_2i-p\delta_1h\delta_1i,\\
\mathcal D_3&=p\delta_3i-p\delta_1h\delta_2i-p\delta_2h\delta_1i
+p\delta_1h\delta_1h\delta_1i.
\end{aligned}
\tag{17}
\]

There are no further components with three auxiliaries. A leading class in auxiliary degree one has only an auxiliary-degree-two correction in total degree \(M+2\): the putative old cohomology degree for an auxiliary-degree-three source is \(M-1\), below the tensor bottom. Changing that correction changes its top-auxiliary residual by exactly \(\operatorname{im}T\). Formula (13) proves that the secondary obstruction from the quartic coefficients alone is zero modulo that image. The added cubics change it by (16). Since (16) is injective, no nonzero leading class in \(x_1U\oplus x_3V\) admits a cycle lift after (1).

The transferred complex has no incoming source in total degree \((M+2)-5=M-3\). Thus no possible incoming boundary was substituted for a quotient in this argument. Conversely, (16) does not assert that the full endpoint kernel is zero: a source with an auxiliary-degree-zero component has additional equations and can interact with these blocks.

## The remaining primary kernel

There is a direct physical description of one remaining issue. Put

\[
X=J_1\otimes B_2,\qquad Y=B_1\otimes J_2,
\]

and denote the four actual maps by

\[
\begin{array}{ll}
P=(\Omega L_2)_*:X\to D_1\otimes T_2,
&H=(L_1L_2)_*:Y\to D_1\otimes T_2,\\
G=(L_1L_2)_*:X\to T_1\otimes D_2,
&R=(\Omega L_1)_*:Y\to T_1\otimes D_2.
\end{array}
\tag{18}
\]

Write a source of old level one and auxiliary degree one as \(\sum_{j=1}^3x_j(u_j+v_j)\), where \(u_j\in X\), \(v_j\in Y\). Its primary cycle equations, with a consistent exterior sign convention, are

\[
Gu_1=0,\quad Hv_3=0,
\qquad
Pu_2=Hv_1,\quad Rv_1=0,
\qquad
Pu_3=0,\quad Gu_3=Rv_2.
\tag{19}
\]

The first two equations are exactly the free sectors \(x_1U\) and \(x_3V\). The other four describe possible additional primary-kernel classes. If both square physical maps \(P,R\) are invertible, (19) has only \(x_1U\oplus x_3V\). Condition (4) alone does not establish either isomorphism.

For the choice (1) and \(E_{13}=0\), the direct cubic term is zero on the two additional groups described by the last four equations: \(S_2\) is zero on \(Y\), \(S_1\) is zero on \(X\), and the \(x_2\) components encounter no opposite cubic coefficient. Their original secondary operation is not asserted to vanish. This records exactly what the chosen repair detects and what it does not detect.

Even after hypothetical invertibility of \(P,R\), full endpoint injectivity also involves old level two at auxiliary degree zero. Its outgoing components include every term in \(\mathcal D_2\) and \(\mathcal D_3\) of (17). The quadratic \(Q\) and the cubic-dependent homotopy terms enter there. Replacing that remaining condition by an arbitrary nonsingular matrix would neither prove existence in the physical coefficient family nor establish closure. No such replacement is made.

## Contraction and inheritance boundary

The second-contraction candidate was checked separately. For one quintic \(C\), let \(\iota_a,\iota_b\) be contractions, \(A_a=\iota_aC\), \(A_b=\iota_bC\), and \(S=\iota_b\iota_aC\). The exact operator identities are

\[
\{d_C,\iota_a\}=M_{A_a},
\qquad
[d_C,\iota_b\iota_a]
=M_{A_b}\iota_a-M_{A_a}\iota_b-M_S.
\tag{20}
\]

Thus, on a cycle \(u\),

\[
Su=A_b\iota_a u-A_a\iota_bu-d_C(\iota_b\iota_a u).
\tag{21}
\]

The inputs \(\iota_a u\) and \(\iota_bu\) need not be cycles, so the nullhomotopies of the quartics do not make \(S_*\) zero. Conversely, they give no injectivity assertion. For \(C=C_1+C_2\), double contractions have only pure-block cubic terms: cross-block derivatives vanish. On (12), they therefore give precisely a restricted choice of the opposite-block maps in (16), not another independent repair operation.

The fully correlated coefficient

\[
C+y\,\iota_aC+z\,\iota_bC+yz\,\iota_b\iota_aC
\tag{22}
\]

is a coordinate shear of \(C\). Its apparent cubic action is cancelled by the corresponding derivative primaries in the full extension. This is consistent with the retained secondary term; it does not erase the standalone cubic action in (1). Equations (20)–(22) are already present in the archived derivative mechanism and are not claimed as new here.

A natural possible next step would exchange cubic data for vector-and-quadratic data after fusion. Set \(E_{13}=0\) for the following quotient discussion. For the output vector \(x_2\), the quotient of (3) by \(x_2\) is

\[
D=C_1+C_2+x_1\Omega L_2+x_3\Omega L_1,
\tag{23}
\]

independent of the two repair cubics. Under (4) and invertibility of \(P,R\), its transferred leading maps do eliminate the two lower degrees \(M,M+1\), so duality gives the even-dimensional GCW window \([M+2,M+6]\). This alone does not prove the quotient quadratic isomorphisms required by a vector-complement property of the output.

For example, for \(L_{\mathrm{new}}=\Omega+\lambda x_1x_3\), the surviving bottom sectors with leading terms \(x_1X\) and \(x_3Y\) have cross pairing under \(L_{\mathrm{new}}^2\) given by the actual \(\Omega^2\) pairing; the \(\lambda\) term vanishes on both sectors. This cross block is not the full pairing. If a leading product \(\Omega^2u\) is old-exact, corrections to the cycle and to that product can produce a genuine auxiliary-degree-two operation. Couplings to bottom classes of auxiliary degree zero also remain. Consequently neither injectivity nor failure of the full quadratic-square map follows just from that cross block, including when its two dimensions differ. No port-exchange theorem is established in this pass.

## Obstruction to preserving cubic isomorphism

The pure-cubic repair cannot by itself serve as a preserved input property for three-auxiliary fusion. This limitation is independent of the coefficient family (3).

For a strong quintic on \(n=2m+3\) variables, its profile \((a_n,b_n,b_n,a_n)\) is forced by the residue indices. The recurrence established in the [fusion reset](higher-order-fusion-reset.md) is

\[
(a_{n+2},b_{n+2})=(2a_n+b_n,a_n+3b_n),
\qquad (a_5,b_5)=(5,10).
\]

Modulo two this becomes \((a,b)\mapsto(b,a+b)\), with period-three orbit \((1,0),(0,1),(1,1)\). Therefore

\[
a_n\text{ is even}\quad\Longleftrightarrow\quad n\equiv1\pmod6.
\tag{24}
\]

For any actual cubic \(S\), the induced bottom-to-top pairing is

\[
\beta_S(u,v)=[uSv]_{\mathrm{top}},
\qquad
\beta_S(v,u)=(-1)^m\beta_S(u,v).
\]

If \(m\) is odd, a cubic isomorphism requires the alternating pairing to have even dimension \(a_n\). Combining (24) with \(n\equiv1\pmod4\) gives \(n\equiv1\pmod{12}\).

If \(m\) is even, strongness itself requires \(n\equiv3\pmod{12}\). The [vector repair note](mixed-fusion-vector-repair.md), in its parity argument, proves this using the actual hyperplane quotient \(D\): strongness makes its quartic cone map \(H_D^{m-1}\to H_D^{m+3}\) an isomorphism. Its pairing is alternating since \(m-1\) is odd. The quotient index recurrence gives even endpoint dimension precisely when \(n-1\equiv2\pmod6\); together with \(n\equiv3\pmod4\), this yields the stated congruence. Thus

\[
\boxed{
\text{strong quintic with an actual cubic bottom-to-top isomorphism}
\quad\Longrightarrow\quad n\equiv1\text{ or }3\pmod{12}.
}
\tag{25}
\]

Two input dimensions satisfying (25), followed by three new variables, have output dimensions

\[
(1,1)\mapsto5,\qquad (1,3)\mapsto7,\qquad (3,3)\mapsto9
\pmod{12}.
\]

None satisfies (25). Consequently no three-auxiliary fusion operation can preserve both strongness and this same cubic-isomorphism property, regardless of its physical coefficients or higher transfer terms. This does not preclude a one-step repair by (16).

It also does not preclude alternating two different properties. The vector-complement property studied in the [companion note](mixed-fusion-vector-repair.md) requires dimensions \(3\) or \(5\pmod{12}\). Successive self-fusions \(5\to13\to29\to61\) alternate residues \(5,1,5,1\), consistent with vector-complement data at the first and third stages and cubic-isomorphism data at the second and fourth. The volume-five vector example and the accepted strong-thirteen cubic example supply actual individual starting data. Neither a fusion between these data nor either direction of their preservation is proved here. The possible exchange remains open; same-type cubic preservation is excluded.

## Archive comparison

The [multicone framework](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-multicone-framework.md), with [its theory review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-multicone-theory-review.md), already retains the complete finite transfer and gives a conditional sufficient endpoint criterion. It does not prove its hypotheses are preserved. This note does not claim another abstract Schur criterion as progress.

The accepted [actual quadratic–cubic gluing](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range.md), [fifteen-variable cubic-port construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-full-cubic-port-isomorphism-oct4.md), and [two-block transfer](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-oct4.md) already supply actual strong thirteen- and fifteen-variable blocks with compatible cubic isomorphism and bottom quadratic injection. Their later acceptance is recorded in [result 57](../output/RESULT.md); the earlier sources retain historical pending wording. No certificate was replayed. Their construction does not establish (4), (18), or output cubic-port inheritance for (3).

The [derivative auxiliary family](derivative-auxiliary-family.md), with [its corrected review](derivative-auxiliary-family-review.md), already establishes the shear and secondary identities used in (20)–(22). They supply a scope check, not a new positive construction.

The new bounded implication is the explicit primary-cokernel decomposition (10) and the actual bijective repair (16) of its two outer summands. It removes the literal protected sectors identified in the reset under physical input hypotheses. A complete mixed fusion, and a preserved mechanism sufficient for full generic RC, remain unproved.
