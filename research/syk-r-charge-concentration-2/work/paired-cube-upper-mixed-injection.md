# Upper primitive injection for the paired cube

Date: 2026-10-23. Author: Lacia research team.

Status: uniform coefficient-rank lemma. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

This note supplies the larger mixed tensor needed by the [full column residual calculation](paired-cube-column-residual.md). Its source differs from the smaller mixed tensor in [primitive row injection](primitive-row-compatibility-injection.md).

## Statement

Let \(s\ge4\), let \(H\) have dimension \(6s+2\), and write \(x\) for its symplectic form. Put

\[
\begin{aligned}
A_\gamma&=P_H^{2s+1},&
B_\gamma&=\Lambda^{2s-3}H/x^{s-2}H,\\
A_\delta&=P_H^{2s},&
B_\delta&=\Lambda^{2s-2}H/
\bigl(\mathbb Cx^{s-1}+x^{s-2}P_H^2\bigr),\\
C&=P_H^{2s+4}.
\end{aligned}
\tag{1}
\]

Both products below have exterior degree \(4s-2\). Let \(\Pi\) denote projection onto \(x^{s-3}C\), followed by division by that injective power of \(x\).

**Theorem.** For generic actual coefficients

\[
(\gamma_0,\gamma_1,\delta_1,\ldots,\delta_8)
\in A_\gamma^2\oplus A_\delta^8,
\]

the map

\[
\boxed{\quad
B_\gamma^2\oplus B_\delta^8\longrightarrow C,
\qquad
(u,v,g_1,\ldots,g_8)
\longmapsto
\Pi\!\left(\gamma_0u+\gamma_1v+
\sum_{j=1}^8\delta_jg_j\right)
\quad\text{is injective}.
\quad}
\tag{2}
\]

The quotient sources are legitimate: multiplying the omitted primitive degrees by the corresponding coefficient cannot reach primitive degree \(2s+4\).

## Nonzero primitive block

The two source decompositions are

\[
B_\gamma=\bigoplus_{j=1}^{s-2}x^{s-j-2}P_H^{2j+1},
\qquad
B_\delta=\bigoplus_{j=2}^{s-1}x^{s-j-1}P_H^{2j}.
\tag{3}
\]

Choose a Darboux basis \(e_i,f_i\), with \(3s+1\) pair indices. For a highest-weight vector \(x^{s-j-2}e_1\cdots e_{2j+1}\) in the first source, choose \(j-1\) of its indices as \(J\), and a disjoint set \(T\) of \(2s+2-j\) indices. The primitive coefficient \(f_Je_T\) has degree \(2s+1\). Its unpaired product with the source is an isotropic monomial \(\rho\) of degree \(2s+4\).

The complement of \(\rho\) has symplectic rank \(s-3\). The \(j-1\) occupied pairs and the \(s-j-2\) powers of \(x\) fill that complement. Thus the product has nonzero projection onto \(x^{s-3}\rho\).

For a highest-weight vector \(x^{s-j-1}e_1\cdots e_{2j}\) in the second source, take \(|J|=j-2\), \(|T|=2s+2-j\), and coefficient \(f_Je_T\). Its degree is \(2s\), its unpaired product again has degree \(2s+4\), and its occupied pairs and powers of \(x\) again fill the same complement. The projection is nonzero.

The required disjoint index sets exist throughout (3): their largest union sizes are respectively \(2s+j+3\le3s+1\) and \(2s+j+2\le3s+1\). Hence every retained primitive block couples nontrivially.

## Rank-stratum estimate

Write \(a_\gamma,b_\gamma,a_\delta,b_\delta,c\) for the dimensions of the five spaces in (1). The balanced source argument from [primitive row injection](primitive-row-compatibility-injection.md#row-gram-estimate) applies to these actual exterior tensors.

For clarity, the two source families have opposite parity, and their primitive blocks are pairwise inequivalent. Rescale their invariant metrics so that the source Gram is the identity. Equivariance under the compact symplectic group and \(U(2)\times U(8)\) then gives coefficient Gram scalars \(b_\gamma/a_\gamma\) and \(b_\delta/a_\delta\), and target Gram scalar \((2b_\gamma+8b_\delta)/c\). The resulting rank-stratum slope is

\[
\theta=
\max\!\left\{\frac{b_\gamma}{a_\gamma},
\frac{b_\delta}{a_\delta}\right\}
+\frac{2b_\gamma+8b_\delta}{c}.
\tag{4}
\]

If \(\theta<1\), each projective rank-\(R\) stratum of nonzero source tuples has dimension at most \(\theta R-1<R\). Its vanishing imposes \(R\) linear conditions on the actual coefficient space, so projective incidence proves (2). This uses no independent-entry assumption.

## Uniform dimension inequality

Put

\[
r=2s+1,\qquad R_0=\binom{3r-1}{r}.
\]

Omitting the quotient subtractions only enlarges the source dimensions. Adjacent-binomial ratios give

\[
\frac{b_\gamma}{R_0}<\frac1{16},\qquad
\frac{b_\delta}{R_0}<\frac18,\qquad
\frac{a_\gamma}{R_0}>\frac34,\qquad
\frac{a_\delta}{R_0}>\frac38.
\tag{5}
\]

In particular the first term of (4) is less than \(1/3\). Direct cancellation of adjacent binomial factors gives

\[
\frac c{R_0}
=\frac{3r(2r-1)(r-5)}{(r+1)(r+2)(r+3)}.
\tag{6}
\]

Each of the three factors \(r/(r+1)\), \((2r-1)/(r+2)\), and \((r-5)/(r+3)\) increases with \(r\). For \(r\ge11\), (6) is at least \(693/364\). Therefore

\[
\theta<\frac13+
\frac{2(1/16)+8(1/8)}{693/364}
=\frac13+\frac{13}{22}
=\frac{61}{66}<1.
\tag{7}
\]

At the remaining symbolic endpoint \(r=9\), still enlarging each source by omitting its quotient, the exact dimension ratios are

\[
\frac{b_\gamma}{R_0}\le\frac2{95},\quad
\frac{b_\delta}{R_0}\le\frac7{95},\quad
\frac{a_\gamma}{R_0}=\frac{15}{19},\quad
\frac{a_\delta}{R_0}=\frac{81}{190},\quad
\frac c{R_0}=\frac{153}{110}.
\]

Consequently

\[
\theta\le\frac{14}{81}+\frac{440}{969}<\frac23<1.
\tag{8}
\]

Equations (7) and (8) prove the theorem throughout \(s\ge4\).

## Shared actual coefficient

The residual calculation uses \(\gamma_0\) and \(\Gamma=\gamma_1+\gamma_2+\gamma_3\) in (2). The map from the actual four gamma coefficients to \((\gamma_0,\Gamma)\) is surjective. Thus (2) pulls back to a nonempty open in the same affine slice as the four-row, upper single-row, and zero-compatibility witnesses. All their finitely many nonempty opens intersect.

The conclusion is a new mixed injection for this actual primitive projection. The application to independent column primitives is proved in the companion residual and reduction notes.
