# Uniform two-form pencil review

Date: 2026-10-06. This is an independent analytic review of the full-form pencil ansatz supplied by the parent agent. The unit entry and input orientation were read in full. The Markdown style skill is applied. No numerical calculation, certificate replay, input edit, or commit was performed.

## Verdict

The obstruction is valid over any characteristic-zero field, after making the specialization argument explicit. Let odd \(q=2s+1\geq3\), let \(V=W\oplus Z\) with \(\dim W=2q\) and \(\dim Z=q+2\), and set \(N=3q+2\). Every form in the family

\[
C=\sum_{i,j\geq0,\ i+j\leq s}\Omega_1^i\wedge\Omega_2^j\wedge G_{ij},
\qquad
\Omega_a\in\Lambda^2W,
\quad
G_{ij}\in\Lambda^{q-2i-2j}Z,
\]

has

\[
\dim H_C^{q+1}\geq2^q.
\]

The coefficients \(G_{ij}\) may vary independently. Requiring coefficients with the same degree to coincide only restricts the family, so does not invalidate the conclusion.

## Pencil

On a nonempty Zariski-open set of pairs \((\Omega_1,\Omega_2)\), there is a decomposition

\[
W=U_1\oplus\cdots\oplus U_q,
\qquad \dim U_a=2,
\qquad
\Omega_b=\sum_a\lambda_{ba}\epsilon_a,
\quad \epsilon_a\in\Lambda^2U_a.
\]

Here one may work over an algebraic closure, which does not change ranks. For completeness, take \(\Omega_1\) nondegenerate and let \(A=\Omega_2^\sharp(\Omega_1^\sharp)^{-1}\) on \(W\). The operator \(A\) is self-adjoint for the alternating form \((\Omega_1^\sharp)^{-1}\). The condition that the Pfaffian pencil have \(q\) distinct roots is nonempty and open: a diagonal pencil with distinct coefficients supplies an example. Its generalized eigenspaces have dimension two, are mutually orthogonal, and inherit nondegenerate alternating forms. A self-adjoint operator on a two-dimensional symplectic space is scalar, so these are actual eigenspaces and give the stated decomposition.

Define

\[
K=U_1\wedge\cdots\wedge U_q\subset\Lambda^qW,
\qquad \dim K=2^q.
\]

Every \(\epsilon_a\) kills \(K\), because an element of \(K\) already has one exterior factor in \(U_a\). Thus both \(\Omega_1\) and \(\Omega_2\) kill \(K\). This assertion concerns the actual exterior algebra, without any quotient or choice of unsigned support signs.

## Cycle

The map

\[
m_{G_{00}}:Z\longrightarrow\Lambda^{q+1}Z
\]

is represented, after top-degree duality, by the bilinear form \(b(u,v)=[u\wedge G_{00}\wedge v]_{\mathrm{top}}\). Because \(q\) is odd, this form is alternating. Its size \(q+2\) is odd, so its kernel contains a nonzero vector \(z\).

All positive \(i+j\) terms in \(C\) kill \(K\), while the constant term kills \(z\). Hence

\[
K\wedge z\subseteq\ker\bigl(C\wedge-:\Lambda^{q+1}V\to\Lambda^{2q+1}V\bigr).
\]

This cycle space has dimension \(2^q\), since \(W\cap Z=0\). More precisely its dimension is \(2^q\dim\ker m_{G_{00}}\) if the entire kernel is used.

## Boundary

Use the direct-sum decomposition of the exterior algebra by the \(U_a\)-degrees and the \(Z\)-degree. Let \(P\) project \(\Lambda^{q+1}V\) onto its component of degree one in every \(U_a\) and degree one in \(Z\). Its image is \(K\wedge Z\), and it fixes every cycle just constructed.

Every monomial in a positive \(i+j\) term contains a full \(U_a\)-pair. Wedge multiplication by an input in \(V\) cannot turn such a monomial into one of degree one in every \(U_a\): it either vanishes or retains that full pair. The \(G_{00}\) term applied to an input in \(V\) has \(W\)-degree at most one, whereas the projected component has \(W\)-degree \(q\geq3\). Therefore

\[
P(C\wedge V)=0.
\]

Since \(P\) fixes \(K\wedge z\), this cycle space meets the entire boundary space trivially. This proves the claimed cohomology bound on the generic pencil locus, for every choice of the \(G_{ij}\).

## Specialization

The extension to every pencil is valid, but the inequality \(\operatorname{rank}D_{\mathrm{in}}\leq N\) alone is not enough to convert the generic cohomology bound into \(\operatorname{rank}D_{\mathrm{out}}\leq\binom N{q+1}-N-2^q\). There are two complete repairs.

For the shortest proof, write

\[
D_{\mathrm{in}}=C\wedge-:V\to\Lambda^{q+1}V,
\qquad
D_{\mathrm{out}}=C\wedge-:\Lambda^{q+1}V\to\Lambda^{2q+1}V,
\quad b=\binom N{q+1}.
\]

The block diagonal polynomial matrix \(D_{\mathrm{in}}\oplus D_{\mathrm{out}}\) has rank at most \(b-2^q\) on the dense pencil locus, because \(C\wedge C=0\) and

\[
\dim H_C^{q+1}
=b-\operatorname{rank}D_{\mathrm{in}}-\operatorname{rank}D_{\mathrm{out}}.
\]

Its minors of size \(b-2^q+1\) therefore vanish identically on the affine parameter space of all \(\Omega_1,\Omega_2,G_{ij}\). The same combined rank bound holds at every specialization, and gives the desired cohomology inequality directly. A separate analytic check of this specialization step confirmed the argument.

Alternatively, the family does have generically injective incoming multiplication. Choose \(\Omega_1\) symplectic on \(W\), a basis \(z_1,\ldots,z_{q+2}\) of \(Z\), and

\[
C=\Omega_1^s\wedge z_1+z_2\wedge\cdots\wedge z_{q+1}.
\]

For \(v=w+z\in W\oplus Z\), the four terms of \(C\wedge v\) have distinct \(W\)-degrees \(q,q-1,1,0\). The degree-one term forces \(w=0\); the degree-\(q-1\) term then forces \(z\in\langle z_1\rangle\); and the degree-zero term forces \(z=0\). This proves injectivity. Its nonempty open locus intersects the dense pencil locus, so there

\[
\operatorname{rank}D_{\mathrm{out}}\leq b-N-2^q.
\]

Polynomial minors extend this stronger outgoing-rank bound to all parameters. Finally \(\operatorname{rank}D_{\mathrm{in}}\leq N\) gives \(\dim H_C^{q+1}\geq2^q\). This version is useful if an explicit outgoing-rank statement is also desired.

## Scope

The conclusion is an obstruction for the displayed full-form family, including degenerate pairs of two-forms. It does not obstruct an unrestricted \(q\)-form. It also does not automatically apply to a deformation obtained by adding fixed odd \(W\)-degree terms, such as \(\operatorname{vol}_A+\operatorname{vol}_B\) with \(W=A\oplus B\): those terms are outside this ansatz and can destroy the constructed cycles. A nongeneric family with endpoint cohomology does not refute the generic RC conjecture.

## Source binding

The subsequently written [main addendum](uniform-twoform-pencil-obstruction.md) was read in full on 2026-10-06 and compared with this independent proof, without rerunning calculations. Its equations (1)–(4), common-plane argument, cycle and boundary argument, incoming-rank witness, and polynomial specialization agree with the reviewed reasoning. In particular, its stronger outgoing-rank bound holds for **every** datum because the explicit incoming-injective locus intersects the regular-pencil locus in the full irreducible parameter space. The proof then propagates outgoing minors, rather than improperly assuming that incoming rank stays maximal at a specialization.

The inclusion of the family with shared \(G_{ij}\) at equal \(i+j\) is correct: that family is a restriction of the independent-coefficient parameter space, and the already established all-data outgoing-rank bound restricts to it. No separate genericity or incoming-injectivity premise for the smaller family is needed. The source's equality \(h_C^{q+1}=h_C^{2q+1}\) follows from top exterior duality. The requested mathematical source binding passes; the odd-\(W\)-degree scope caveat above should accompany any application to deformations of a fixed reference coupling.
