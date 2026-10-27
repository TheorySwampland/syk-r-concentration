# Primitive universal-vector cycle

Date: 2026-10-27. Author: Lacia research team.

Status: an explicit homotopy parametrizes every polynomial primitive universal-vector cycle, and the established symbol-kernel theorem gives its exact relations and full linear resolution. These results await independent review. This is the kernel of exterior multiplication by the universal vector on primitive forms, rather than another proof of the kernel of the quadratic symbol.

The [unit entry](../ENTRY.md) was reread in full during this batch and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let \(W\) be symplectic of dimension \(N=2n\), let \(2\le p\le n\), and write
\[
S=\operatorname{Sym}(W^*),\qquad
P^p=\ker(\Lambda:E_p\to E_{p-2}),\qquad
A=v\wedge-,\qquad B=[\Lambda,A],\qquad\rho_v=AB.
\]
Define the graded polynomial module
\[
Z_d=\{\Theta\in S_d\otimes P^p:A\Theta=0\},
\qquad Z=\bigoplus_{d\ge0}Z_d.
\tag{1}
\]

**Theorem.** One has \(Z_0=Z_1=0\), and for every \(d\ge2\),
\[
\boxed{\qquad
Z_d=\rho_v(S_{d-2}\otimes P^p).
\qquad}
\tag{2}
\]
In particular, the entire module is generated in polynomial degree two by the constant-primitive symbols \(\rho_v h\), \(h\in P^p\).

The preimage in (2) has an explicit degreewise linear choice. Its exact ambiguity is the previously determined kernel of \(\rho_v\), rather than an additional assumed cycle relation.

## Explicit homotopy

Choose a Darboux basis \(e_i,f_i\), with dual exterior contractions \(\iota_{e_i^*},\iota_{f_i^*}\), and write
\[
L=\sum_i e_if_i,\qquad
\Lambda=\sum_i\iota_{f_i^*}\iota_{e_i^*},
\qquad
v=\sum_i(x_ie_i+y_if_i).
\]
Then
\[
B=\sum_i\left(x_i\iota_{f_i^*}-y_i\iota_{e_i^*}\right).
\]
Introduce the polynomial differential operators
\[
a=\sum_i\left(
\partial_{x_i}\iota_{e_i^*}
+\partial_{y_i}\iota_{f_i^*}\right),
\qquad
b=\sum_i\left(
f_i\wedge\partial_{x_i}
-e_i\wedge\partial_{y_i}\right).
\tag{3}
\]
The operator \(a\) lowers both polynomial and exterior degree by one, while \(b\) lowers polynomial degree by one and raises exterior degree by one. Let \(P_{\mathrm{pol}}\) and \(P_{\mathrm{ext}}\) be the respective degree operators.

Direct exterior contraction and polynomial differentiation give
\[
\begin{aligned}
\{A,a\}&=N+P_{\mathrm{pol}}-P_{\mathrm{ext}},&
\{B,b\}&=P_{\mathrm{pol}}+P_{\mathrm{ext}},\\
\{B,a\}&=-2\Lambda,&
[\Lambda,b]&=-a,&
[\Lambda,a]&=0,&a^2&=0.
\end{aligned}
\tag{4}
\]
Here braces denote anticommutators of the odd exterior operators. These identities are uniform operator identities, not tests on selected exterior parameter values.

For \(\Theta\in Z_d\), primitivity and \(A\Theta=0\) imply
\[
B\Theta=[\Lambda,A]\Theta=0.
\]
Equation (4) then gives
\[
Ba\Theta=0,\qquad
\Lambda ba\Theta=b\Lambda a\Theta-a^2\Theta=0.
\tag{5}
\]
Thus \(ba\Theta\) is primitive and has polynomial degree \(d-2\). Applying (4) once more,
\[
\begin{aligned}
ABba\Theta
&=A\left((P_{\mathrm{pol}}+P_{\mathrm{ext}})a\Theta-bBa\Theta\right)\\
&=(d+p-2)Aa\Theta\\
&=(d+p-2)(N+d-p)\Theta.
\end{aligned}
\tag{6}
\]
Both factors are nonzero for \(d\ge2\). Therefore
\[
\boxed{\qquad
H_\Theta=
\frac{ba\Theta}{(d+p-2)(N+d-p)}
\in S_{d-2}\otimes P^p,
\qquad
\Theta=\rho_vH_\Theta.
\qquad}
\tag{7}
\]

When \(d=1\), \(ba\Theta=0\) for polynomial-degree reasons, while the scalar in (6) is still nonzero. Hence \(Z_1=0\). In degree zero, a constant form annihilated by every vector must be a top form; since \(p<N\), it is zero. Finally, \(\rho_vH\) is primitive and is killed by \(A\) for every primitive \(H\), so (7) proves equality in (2).

## Exact relation

The established [polynomial symbol-kernel theorem](20261027-polynomial-primitive-symbol-kernel.md#operator-and-statement) determines the ambiguity in (7). If \(\rho_vH'=\rho_vH\), then
\[
H'-H=B H_++\pi_p(vH_-),
\tag{8}
\]
where, in total cycle degree \(d\),
\[
H_+\in S_{d-3}\otimes P^{p+1},\qquad
H_-\in S_{d-3}\otimes P^{p-1}.
\]
The first term is absent at \(p=n\), and both terms are absent at \(d=2\). Conversely every expression (8) is an ambiguity. Thus the minimal generator and first relation presentation is
\[
\boxed{\qquad
S(-3)\otimes(P^{p+1}\oplus P^{p-1})
\longrightarrow S(-2)\otimes P^p
\xrightarrow{\ \rho_v\ }Z\longrightarrow0,
\qquad}
\tag{9}
\]
exact at the last two terms, with the same finite-rank omission.

This uses the old theorem only after proving surjectivity onto the new cycle module. It does not infer surjectivity merely from knowing \(\ker\rho_v\).

## Full polynomial resolution

Put
\[
r=n-p,\qquad D'=L^{r+1},\qquad F=E/(D'),\qquad t=N-p.
\]
The top degree of \(F\) is \(t\), and \(F_t=L^rP^p\). The old symbol-kernel theorem identifies the kernel of \(\rho_v:S\otimes P^p\to Z(2)\) with
\[
v\bigl(S(-1)\otimes F_{t-1}\bigr)
\subseteq S\otimes F_t,
\]
using the Lefschetz identification \(F_t\cong P^p\).

The universal-vector complex of \(F\) is exact in every exterior degree below \(t\). For clarity, if \(vT=D'R\) in such a degree, then \(D'vR=0\), and the exterior degree of \(vR\) is at most \(p-1\). Lefschetz injectivity through the central degree \(p-1\) gives \(vR=0\). Two ambient Koszul lifts then make the class of \(T\) a boundary in \(F\).

Consequently (9) extends to the full minimal polynomial resolution
\[
\boxed{\quad
0\longrightarrow S(-t-2)\otimes F_0
\longrightarrow\cdots\longrightarrow
S(-3)\otimes F_{t-1}
\longrightarrow S(-2)\otimes F_t
\longrightarrow Z\longrightarrow0.
\quad}
\tag{10}
\]
All free differentials are multiplication by the same universal vector and are linear. The final generator map is \(\rho_v\), after identifying \(F_t\) with \(P^p\). Thus \(Z\) has a full \(2\)-linear resolution over the polynomial ring \(S\).

For \(0\le i\le t\), its only nonzero graded Betti number in homological degree \(i\) is
\[
\boxed{\qquad
\beta_{i,i+2}^S(Z)
=\dim F_{t-i}
=\binom N{p+i}-\binom N{p-2-i}.
\qquad}
\tag{11}
\]
A binomial coefficient with negative lower index is zero. These formulas include the boundary \(p=n\).

The already established symplectic Pieri calculation also gives
\[
Z_d\cong V_{(d-1,1^{p-1})}\qquad(d\ge2),
\tag{12}
\]
as the image of the Cartan component of \(S_{d-2}\otimes P^p\). No new representation calculation is required for the homotopy or resolution.

## Actual potential

If a potential \(g\in S_{d-1}\otimes E_{p-1}\) has primitive residual \(\Theta=vg\), equations (2) and (7) give
\[
v(g-BH_\Theta)=0.
\]
Ambient polynomial Koszul exactness therefore yields
\[
\boxed{\qquad
g=BH_\Theta+vc,\qquad
c\in S_{d-2}\otimes E_{p-2}.
\qquad}
\tag{13}
\]
The formula retains every universal-vector gauge; changes of \(H_\Theta\) are exactly (8).

For the actual power column, \(N=3q-3\), \(p=q+1\), and a quadratic potential has cubic residual. Its canonical primitive parameter is therefore linear:
\[
\boxed{\qquad
H_\Theta=\frac{ba\Theta}{(q+2)(2q-1)}
\in S_1\otimes P^{q+1}.
\qquad}
\tag{14}
\]
This covers every potential with the even placement condition \(D(vg)=0\), including \(q=5\). The older compatible normal form already represented its particular cubic image by a constrained linear primitive parameter. The new statement identifies the whole ambient primitive cycle module and all its polynomial relations. It does not remove the actual coefficient-image, annihilator, or mixed normal-form equations.

## Cubic coefficient map

The operators in (3) also satisfy \(\{a,b\}=0\) and \(b^2=0\), by commuting polynomial derivatives and the exterior contraction identities. Therefore the canonical parameter in (7) obeys
\[
aH_\Theta=0,\qquad bH_\Theta=0.
\tag{15}
\]
In cubic cycle degree, \(H_\Theta\) is linear. Under \(W^*\cong W\) by the symplectic form, \(b\) is the first Cartan differential on \(W\otimes P^p\). Its kernel is the symplectic hook first-syzygy space
\[
\operatorname{Tor}_1^E(\operatorname{Ann}(D),\mathbb C)_{p+1},
\qquad p=q+1.
\]
The source has no incoming Cartan term, since \(\operatorname{Ann}(D)_{p-1}=0\). The decomposition in the [symbol-kernel note](20261027-polynomial-primitive-symbol-kernel.md#symplectic-decomposition), or the primitive wedge decomposition, identifies this kernel with the hook \(V_{(2,1^{p-1})}\).

This is precisely the source already retained by the [relative Tor connection](20261027-relative-tor-normal-connection.md#one-connecting-map). Indeed, for \(F=E/(D)\),
\[
\operatorname{Tor}_2^E(DE)_{2q-1}^*
\cong\operatorname{Tor}_3^E(F)_{2q-1}^*
\cong Z_3,
\]
where the last identification is exterior duality, with no incoming universal-vector term. The actual inclusion \(J=\operatorname{Ann}(D,\alpha,\beta)\subseteq\operatorname{Ann}(D)\) then gives
\[
\boxed{\qquad
\{\Theta\in Z_3:\alpha\Theta=\beta\Theta=0\}
=\operatorname{Tor}_3^E(Q)_{2q-1}^*
=\ker\psi_3^*.
\qquad}
\tag{16}
\]
The equalities use those canonical identifications. Consequently the new homotopy makes the existing source and its gauge explicit; it does not shrink the source or add an independent coefficient condition. A positive rank bound for the normal first variation, or an actual mixed Cartan lift, remains necessary. The further compatible normal-form rows still restrict the subspace of (16) relevant to the cubic obstruction.
