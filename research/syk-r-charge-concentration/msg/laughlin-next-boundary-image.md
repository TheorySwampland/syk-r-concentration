# Laughlin next-boundary jet image obstruction

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction`, with a complete contributor check by `/root/linear_u_koszul_construction/jet_lift_audit`. Status: complete contributor derivation, awaiting separate whole-source review. No parameter scan, rank experiment, certificate replay, aggregate edit, or commit was used.

The accepted [higher-degree first-jet theorem](laughlin-higher-degree-first-jet-quotient.md) reduces the degree-\(q+1\) boundary question to the image of an actual first jet. This note proves a limitation of a proposed further reduction: even after imposing the expected strong divisibility, **every residual tensor jet is the jet of an actual physical alternating polynomial**. Thus source-jet integrability does not reduce that tensor space to the incoming image. The actual cycle equation remains essential.

## Setup

Let \(q\ge3\) and \(m\ge5\) be odd, and put
\[
k=q-1,\qquad p=k+2=q+1,\qquad d=mk,\qquad N=d+1,
\qquad V=\mathbb C[z]_{\le d},\qquad C=\Delta_{k+1}^{m}.
\tag{1}
\]
For an actual alternating source \(\alpha\in\Lambda^pV\), use the increasing Slater convention and define
\[
j_t\alpha(U)=\lim_{\eta\to0}
\frac{\alpha(U,t+\eta,t-\eta)}{-2\eta},
\qquad U=(u_1,\ldots,u_k).
\tag{2}
\]
Write
\[
Q(U,t)=\prod_{i=1}^{k}(t-u_i),\qquad
w=(m-1)k-1,\qquad
A=\frac{(m+1)k}{2}-1,\qquad T=2A.
\tag{3}
\]
The integer \(A\) is nonnegative because \(k\) is even. Define the proposed divisible-jet space
\[
\mathcal W=
\left\{
\Delta_k(U)^m Q(U,t)^{m-1}G(U,t):
\begin{array}{l}
G\text{ is symmetric in }U,\\
\deg_{u_i}G\le1\text{ for every }i,\quad\deg_tG\le T
\end{array}
\right\}.
\tag{4}
\]
The separate bounds in (4) are exactly the physical bounds after factoring out the displayed divisor. Indeed, each \(u_i\) has degree at most \(d\) in (2), and the divisor has degree
\(m(k-1)+(m-1)=d-1\) in that variable. Also \(j_t\alpha\) has degree at most \(2d-2\) in \(t\), leaving
\(2d-2-k(m-1)=(m+1)k-2=T\).

Every incoming jet lies in \(\mathcal W\). It is not established here that every actual cycle jet lies in \(\mathcal W\). All the assertions below about lifting \(\mathcal W\) are unconditional and require neither the cycle condition nor the nontriangular hypothesis on \(m\).

## Physical lift

**Proposition.** Every element of \(\mathcal W\) is the first jet of an actual \(\alpha\in\Lambda^pV\).

Take a residual polynomial \(G\) from (4). Choose a polynomial
\(\widetilde G(U;a,b)\), symmetric in \(U\) and symmetric in \(a,b\), satisfying
\[
\deg_{u_i}\widetilde G\le1,\qquad
\deg_a\widetilde G,\deg_b\widetilde G\le A,
\qquad
\widetilde G(U;t,t)=G(U,t).
\tag{5}
\]
Such a choice always exists. For each monomial \(t^r\), \(0\le r\le2A\), put
\(a_r=\min(r,A)\), \(b_r=r-a_r\), and replace it by
\((a^{a_r}b^{b_r}+a^{b_r}b^{a_r})/2\). Apply this replacement coefficientwise in \(U\).

For \(z=(z_1,\ldots,z_p)\), sum over all unordered pairs of positions \(\{a,b\}\). In the formula below, the same letters denote their coordinate values, and \(U_{ab}\) is the list of the other \(k\) coordinates in their inherited order. Set
\[
\begin{aligned}
S_G(z)
={}&\sum_{\{a,b\}}
\Delta_k(U_{ab})^{m-1}
\prod_{u\in U_{ab}}\bigl[(u-a)(u-b)\bigr]^{(m-3)/2}
\widetilde G(U_{ab};a,b),\\
\alpha_G(z)={}&\Delta_p(z)S_G(z).
\end{aligned}
\tag{6}
\]
The polynomial \(S_G\) is symmetric. The Vandermonde power on the complement has even exponent, the cross factor is separately symmetric in the complement and the selected pair, and summing over all unordered pairs makes the expression symmetric in all coordinates.

The physical cutoff follows term by term. A coordinate in the complement has degree at most
\[
(m-1)(k-1)+(m-3)+1=w;
\tag{7}
\]
a coordinate in the selected pair has degree at most
\[
\frac{m-3}{2}k+A=w.
\tag{8}
\]
Multiplication by \(\Delta_p\) adds \(p-1=k+1\) in each coordinate, and \(w+k+1=d\). Thus \(\alpha_G\) belongs to the literal physical source \(\Lambda^pV\).

Evaluate \(S_G\) at \((U,t,t)\). The summand selecting the two equal coordinates is
\(\Delta_k(U)^{m-1}Q(U,t)^{m-3}G(U,t)\). Every other summand vanishes. If neither equal coordinate is selected, both belong to its complementary Vandermonde. If exactly one is selected, the cross factor contains their zero difference to exponent \((m-3)/2\ge1\). Therefore
\[
S_G(U,t,t)=\Delta_k(U)^{m-1}Q(U,t)^{m-3}G(U,t).
\tag{9}
\]
Meanwhile
\[
\lim_{\eta\to0}\frac{\Delta_p(U,t+\eta,t-\eta)}{-2\eta}
=\Delta_k(U)Q(U,t)^2.
\tag{10}
\]
Combining (9) and (10) proves the exact identity
\[
\boxed{j_t\alpha_G(U)=\Delta_k(U)^mQ(U,t)^{m-1}G(U,t).}
\tag{11}
\]
There is no unspecified scalar and no division by an outgoing Vandermonde.

## Incoming quotient

The full incoming space at degree \(p=q+1\) is \(C\wedge V\). Let
\(f(U,t)=\Delta_k(U)^mQ(U,t)^m=C(U,t)\). The exact contraction identity gives
\[
j_t(C\wedge v)=fv'-f'v
=\Delta_k(U)^mQ(U,t)^{m-1}
\{Q(U,t)v'(t)-m\partial_tQ(U,t)v(t)\}.
\tag{12}
\]
Hence its residual numerator is
\[
G_v(U,t)=Q(U,t)v'(t)-m\partial_tQ(U,t)v(t),
\qquad v\in\mathbb C[t]_{\le d}.
\tag{13}
\]
This has degree at most one in each \(u_i\). Its apparent top \(t\)-degree is \(d+k-1\), but the only potential term of that degree comes from \(v(t)=c_dt^d+\cdots\); its coefficient is \((d-mk)c_d=0\). Thus the actual degree is at most \(d+k-2=T\), verifying directly that all incoming jets belong to \(\mathcal W\).

The map \(v\mapsto G_v\) is injective. Expand
\(Q=\sum_{r=0}^k(-1)^r e_r(U)t^{k-r}\). The coefficient of \(e_k\) in \(G_v\) is \((-1)^k v'\); if \(G_v=0\), then \(v\) is constant. The coefficient of \(e_{k-1}\) is then \((-1)^{k-1}(-mv)\), forcing \(v=0\).

The numerator \(G=1\) supplies an explicit jet in \(\mathcal W\) outside the entire incoming image. Indeed, because \(k\ge2\), both \(e_k\) and \(e_{k-1}\) have positive degree in \(U\). Comparing their coefficients in \(G_v=1\) again forces \(v'=0\) and \(v=0\), a contradiction. Its lift \(\alpha_1\) from (6) is an actual nonboundary source. No assertion is made that it is a cycle.

Let \(\mathcal K=\ker j\) in the physical source and \(\mathcal E=j^{-1}(\mathcal W)\). Alternation gives
\(\mathcal K=\Delta_p^3\mathbb C[z]^{S_p}\cap\Lambda^pV\). Surjectivity (11) and the full incoming map (12) yield the exact source-level quotient
\[
\boxed{
\mathcal E/(\mathcal K+C\wedge V)
\simeq\mathcal W/j(C\wedge V).
}
\tag{14}
\]
Thus passing to genuine physical jets, and retaining every incoming boundary, does not remove any further element of this quotient.

## Representation and size

The preceding construction also respects the natural \(SL_2\) structure. Homogenize the coordinates on \(\mathbb P^1\), replace every difference by its invariant bracket, and regard each source variable as homogeneous of degree \(d\). After the jet divisor in (4) is removed, the residual homogeneous degrees are one in each of the \(k\) ordinary variables and \(T\) in the double-cluster variable. Therefore
\[
\mathcal W\simeq
\operatorname{Sym}^{k}\mathbb C^2\otimes
\operatorname{Sym}^{T}\mathbb C^2
\simeq
\bigoplus_{r=0}^{k}
\operatorname{Sym}^{(m+2)k-2-2r}\mathbb C^2.
\tag{15}
\]
The first isomorphism uses symmetry of the \(k\) degree-one ordinary slots, and the second is Clebsch--Gordan. Here \(T\ge k\), so every displayed summand occurs. A homogeneous version of (5) may be chosen equivariantly by using the Cartan inclusion
\(\operatorname{Sym}^{2A}\mathbb C^2\hookrightarrow\operatorname{Sym}^2(\operatorname{Sym}^{A}\mathbb C^2)\), normalized so that diagonal restriction is the identity. Equations (6)--(11) then provide an equivariant physical lift as well.

The invariant coefficient \(C\) makes the incoming jet map equivariant, and (13) proves it is injective. Its image is the unique copy of \(\operatorname{Sym}^{d}\mathbb C^2\) in (15), namely the summand with \(r=k-1\). Consequently
\[
\mathcal W/j(C\wedge V)
\simeq
\left(\bigoplus_{r=0}^{k-2}
\operatorname{Sym}^{(m+2)k-2-2r}\mathbb C^2\right)
\oplus\operatorname{Sym}^{mk-2}\mathbb C^2,
\tag{16}
\]
and
\[
\dim\bigl(\mathcal W/j(C\wedge V)\bigr)
=(k+1)((m+1)k-1)-(mk+1)
=(m+1)k^2-2.
\tag{17}
\]
For \(q=3\), this residual space is
\(\operatorname{Sym}^{2m+2}\oplus\operatorname{Sym}^{2m-2}\). This is a decomposition of the candidate jet quotient, not a calculation of actual cohomology.

## Consequence for the open image problem

The proposed intermediate implication
\[
C\wedge\alpha=0
\quad\Longrightarrow\quad
\Delta_k(U)^mQ(U,t)^{m-1}\mid j_t\alpha(U)
\tag{18}
\]
is still unproved. Even if (18) is obtained, equations (11)--(17) show why ordinary source integrability cannot complete the proof: the entire residual quotient already has physical lifts. A further use of the actual outgoing cycle equation must eliminate its \(k=q-1\) irreducible components, or identify which really survive.

If (18) is eventually proved and \(m\) is nontriangular, meaning \(m\ne c(c+1)/2\) for every integer \(c\ge1\), the accepted first-jet faithfulness gives a conditional injection
\[
H_C^{q+1}\hookrightarrow\mathcal W/j(C\wedge V).
\tag{19}
\]
Nothing here establishes equality or vanishing in (19). The parameters also include endpoint situations, such as \((q,m,N)=(3,5,11)\), where \(q+1=4\) lies on the lower edge of the concentration window; one must not presume strict lower-window exactness uniformly across this full parameter set.

This note changes the next step from an integrability argument to an actual cycle-image calculation. It supplies no new generic RC case and no counterexample to RC.
