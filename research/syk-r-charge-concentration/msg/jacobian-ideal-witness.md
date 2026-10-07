# Full cubic Jacobian ideal witness test

Date: 2026-10-07. Author: Lacia, `/root/jacobian_ideal_witness`. Status: bounded route record, **unresolved**; no new concentration theorem, family-wide obstruction, or parameter coverage. Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently checked the block quotient and boundary issue. This is not a fresh whole-source review. No numerical rank trial, parameter scan, certificate replay, or external source claim was used. The fixed [RC statement](../input/conjectures.baseline.tex), [ENTRY](../ENTRY.md), and [input description](../input/README.md) were read; the Markdown style skill was applied.

## Family

Let

$$
V=U_1\oplus\cdots\oplus U_k\oplus W,
\qquad \dim U_i=3,\quad \dim W=s,\quad N=3k+s,
$$

and choose volume forms $D_i\in\Lambda^3U_i$. Set

$$
D=\sum_iD_i,\qquad
J=(\iota_vD:v\in V^*)
  =\bigl(\Lambda^2U_1,\ldots,\Lambda^2U_k\bigr)\subset E=\Lambda V.
$$

The tested family is the **entire** space $C\in J\cap\Lambda^qV$ for odd $q\ge5$. Its supported monomials need only contain two coordinates in at least one triple. All other factors, including spectator factors and further factors from those same triples, are permitted. The question concerns the actual homogeneous complex $(E,\mu_C)$.

## Exact quotient and boundary limitation

The monomial calculation gives

$$
\operatorname{Hilb}(E/J;t)=(1+3t)^k(1+t)^s,
\qquad
\operatorname{Ann}_E(J)
=\bigotimes_{i=1}^k(\Lambda^2U_i\oplus\Lambda^3U_i)\otimes\Lambda W.
$$

Thus the common annihilator starts in degree $2k$, with Hilbert polynomial

$$
t^{2k}(3+t)^k(1+t)^s.
$$

Every element of this annihilator is a $C$-cycle, but the resulting cohomology space is

$$
\operatorname{Ann}(J)^p\big/
\bigl(\operatorname{Ann}(J)^p\cap C E^{p-q}\bigr).
$$

The intersection with incoming boundaries has not been proved proper. In particular, a common cycle in degree $2k$ is not a certified class in that degree. In the cofinal regime with $q,s$ fixed, these common cycles start above the center, rather than supplying low-degree representatives.

There is a precise necessary condition worth retaining. If $k>s+q$, all of $\operatorname{Ann}(J)$ is strictly above the upper GCW edge. GCW for this $C$ would therefore imply

$$
\operatorname{Ann}(J)\subseteq(C),
\qquad\text{equivalently}\qquad
\operatorname{Ann}(C)\subseteq J.
$$

The equivalence follows from the perfect top-wedge pairing and the double-annihilator identity for ideals in $E$. No contradiction to this condition was found. It is a necessary condition, not a family-wide obstruction.

For completeness, when $q>k+s$ the quotient has zero degree-$q$ piece and $J_q=E_q$. Consequently the full family is not uniformly excluded merely by its ideal presentation.

## Cubic nullhomotopy and nonzero higher transfer

Write $C=\sum_jA_j\iota_jD$, where $A_j\in\Lambda^{q-2}V$, and let $X=\sum_j\mu_{A_j}\iota_j$. Its degree $q-3$ is even, and the exact operator identity is

$$
[X,\mu_D]=\mu_C.
$$

Hence $C$ acts trivially on $H_D$. This says nothing by itself about $H_C$. In particular it does not say $DC=0$.

Choose a homogeneous contraction $(i,\pi,h)$ of $(E,\mu_D)$, with $h$ of degree $-3$. The homological perturbation formula for the **inhomogeneous parity complex** $\mu_D+t\mu_C$ is finite because $h\mu_C$ raises exterior degree by $q-3>0$. Its transferred differential on

$$
H_D\cong\bigotimes_i(\Lambda^1U_i\oplus\Lambda^2U_i)\otimes\Lambda W
$$

has terms

$$
\Delta_n=(-1)^{n-1}\pi\mu_C(h\mu_C)^{n-1}i,
\qquad \deg\Delta_n=3+n(q-3).
$$

The commutator identity forces $\Delta_1=0$. It does not force later terms to vanish. Here is an explicit check for every odd $q\ge5$. Use one triple $x,y,z$, put $m=q-2$, and take disjoint spectator monomials $A=a_1\cdots a_m$ and $B=b_1\cdots b_m$. Let

$$
D=xyz,\qquad C=xyA+yzB\in J_q.
$$

Order triple coordinates before spectator coordinates and take the contraction $h(xyz\gamma)=\gamma$, zero on the other triple degrees. Then

$$
Cx=-xyzB,\qquad hCx=-B,\qquad ChCx=-xyAB,
$$

so

$$
\Delta_2[x]=[xyAB]\ne0.
$$

Its degree is exactly $2q-3$. This example disproves an all-order-collapse inference from Jacobian membership. It is only a member of the family; it does not prove any universal failure or success for arbitrary $C\in J_q$.

Even knowledge of every $\Delta_n$ would describe $D+tC$, not automatically the charge-graded cohomology of the pure degree-$q$ coefficient $C$. No argument here controls that specialization or removes its actual incoming boundaries.

## Archive comparison and stopping point

The independent calculations above preceded archive comparison. The current [result summary](../output/RESULT.md), particularly its Jacobian, derivative-family, and balanced-ideal entries, was then checked. The [ordinary-socle note](jacobian-ordinary-socle-note.md) concerns a different module; its quotient Hilbert series cannot replace $H_C$. The full [degree-band obstruction](degree-raising-join-and-channel-obstruction.md) restricts global auxiliary bidegrees and does not cover this family, which permits all such degrees. The full [inhomogeneous-transfer note](inhomogeneous-degree-transfer-and-homogenization.md) already records the general distinction between an inhomogeneous model and a homogeneous higher-order coefficient.

No simple existing obstruction was identified for the complete $J_q$ family. No uniform RC or GCW mechanism was established either. The missing assertion is an actual bound on $H_C$ for arbitrary size, with incoming boundaries retained; quotient Hilbert data, absence or presence of common monomial cycles, and cubic nullhomotopy do not provide that bound. This route is left unresolved rather than promoted to a canonical theorem.
