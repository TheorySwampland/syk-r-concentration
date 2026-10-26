# The residual symplectic commutator family

Date: 2026-10-27. Author: Lacia research team.

Status: an exact formulation of the actual residual alternating form and an abstract obstruction to deducing bounded nullity from rectangular injection alone. No bounded endpoint nullity is proved.

The unit entry was reread in full. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual operator

Let \(p=2m+1\), let \(H\) have dimension \(3p+1=6m+4\), and let \(\omega\) be symplectic. Set

\[
X=\Lambda^pH,\qquad Y=\Lambda^{p-1}H,
\qquad a_0=\omega^m.
\]

The alternating form

\[
\Omega(u,v)=\int_H\omega^{m+1}uv
\]

is nondegenerate by symplectic Lefschetz. For each actual \(a\in Y\), define \(J_a\in\operatorname{End}(X)\) by

\[
\Omega(J_au,v)=\int_H\omega a u v.
\tag{1}
\]

Then \(J_{a_0}=I\), and every \(J_a\) is self-adjoint with respect to the alternating form:

\[
\Omega(J_au,v)=\Omega(u,J_av).
\tag{2}
\]

The map \(a\mapsto J_a\) is injective. Indeed, if (1) vanishes for every \(u,v\), then \(\omega a=0\), since products of two degree-\(p\) forms span \(\Lambda^{2p}H\). Lefschetz injection then gives \(a=0\).

Fix an actual \(\beta\in X\), put \(R=H\oplus\langle z\rangle\), and consider

\[
\psi=\beta+za_0,\qquad \eta=\omega\psi.
\]

Orient top degree by \(z\operatorname{vol}_H\). In the decomposition \(\Lambda^pR=X\oplus zY\), its endpoint pairing is

\[
\begin{aligned}
M_\eta(u+za,v+zb)
&=\Omega(u,v)-\Omega(u,J_b\beta)-\Omega(J_a\beta,v)\\
&=\Omega(u-J_a\beta,v-J_b\beta)
  -\Omega(J_a\beta,J_b\beta).
\end{aligned}
\tag{3}
\]

Thus its nullity equals the nullity on \(Y\) of the actual quadratic alternating family

\[
S_\beta(a,b)=\Omega(J_a\beta,J_b\beta)
=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{4}
\]

The equality follows directly from (2). All operators in (4) arise from the same exterior multiplication and all entries use the same coefficient \(\beta\). In particular, neither the operators nor the quadratic entries may be replaced by independent parameters.

The forced vector is \(a_0\): the commutator formula gives \(S_\beta(a_0,b)=0\) for every \(b\). Its graph vector in (3) is \(\beta+za_0=\psi\), the principal cycle.

## Constant radical

The common radical over all coefficients has the exact description

\[
\bigcap_{\beta\in X}\ker S_\beta
=\{a\in Y:[J_a,J_b]=0\text{ for every }b\in Y\}.
\tag{5}
\]

For the converse implication, a commutator \(C=[J_a,J_b]\) is skew-adjoint for \(\Omega\). Hence \((u,v)\mapsto\Omega(u,Cv)\) is symmetric. If its diagonal \(\Omega(\beta,C\beta)\) vanishes identically, polarization and nondegeneracy of \(\Omega\) give \(C=0\).

Equation (5) does not identify the common radical with the radical at generic \(\beta\). The latter may contain moving vectors even when the former consists only of the forced line. Also, the operators \(J_a\) contain higher primitive-degree components; they have not been identified with a representation of the natural symplectic Lie algebra or with a closed Jordan algebra.

## Rectangular injection alone

There is a uniform abstract family with an invertible \(\Omega\), an injective rectangular map \(a\mapsto J_a\beta\), and unbounded residual nullity.

Take

\[
X=\bigoplus_{i=1}^s P_i,\qquad \dim P_i=2,
\qquad \Omega=\bigoplus_i\Omega_i.
\]

Let \(Y\subseteq\mathbf C^s\) be any \(c\)-dimensional subspace containing \((1,\ldots,1)\), and define

\[
J_a|_{P_i}=a_i I_{P_i}.
\]

These operators are \(\Omega\)-self-adjoint and commute. For any \(\beta=(\beta_i)\) with every \(\beta_i\ne0\), the map

\[
Y\longrightarrow X,\qquad a\longmapsto J_a\beta
\]

is injective, but

\[
\Omega(J_a\beta,J_b\beta)
=\sum_i a_i b_i\Omega_i(\beta_i,\beta_i)=0.
\]

Its residual nullity is therefore \(c\), with \(c\) arbitrary. Taking \(s=c+1\) also gives \(\dim Y/\dim X<1/2\). This example preserves actual coefficient sharing and the forced identity operator. It is not asserted to arise from the exterior tensor (1).

The actual [rectangular theorem](alternating-endpoint-symplectic-quadratic-presentation.md) and [two-step primitive exclusion](symplectic-two-step-primitive-kernel-exclusion.md) remain substantive constraints. A bounded endpoint result must additionally use the particular exterior commutators in (4), or an equivalent property of the moving primitive source, beyond those injection statements alone.
