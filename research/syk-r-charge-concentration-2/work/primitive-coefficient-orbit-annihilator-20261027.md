# Primitive coefficient orbit annihilator

Date: 2026-10-27. Author: Lacia research team.

Status: an exact Casimir reduction for one irreducible coefficient summand and a stronger gradient-annihilator characterization for a primitive coefficient, awaiting independent review. No generic incidence bound or single-coefficient injection is proved. The [unit entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used.

The [full power-radical theorem](20261027-full-power-primitive-radical.md) reduces the remaining forced normal equation to the actual coefficient map $Q_\beta$. A full forced solution also supplies a primitive $p$ with $\beta\rho(\mathfrak{sp}(W))p=0$. This note sharpens that additional condition when the coefficient is chosen in one specified symplectic irreducible summand. It does not mix the distinct Casimir eigenvalues of an unrestricted coefficient.

## Setup and sign convention

Let

\[
q=2s+3\ge5,\qquad \dim W=2n=6s+6=3q-3,
\qquad P=P_L^{q+1}W.
\]

Write $L$ and $\Lambda$ for the symplectic Lefschetz raising and lowering operators, and let $\rho$ be the symplectic Lie-algebra action on the exterior algebra. For an orthonormal basis $g_\nu$ of a compact real form, use the positive Casimir convention

\[
\mathcal C=-\sum_\nu\rho(g_\nu)^2.
\tag{1}
\]

Normalize the invariant metric so that the primitive fundamental representation $P_L^kW$ has eigenvalue

\[
c_k=k(2n+2-k).
\tag{2}
\]

The same eigenvalue holds on its Lefschetz copy $L^rP_L^kW$. The function in (2) is strictly increasing for $0\le k\le n$.

Fix one coefficient summand

\[
\beta\in L^rP_L^{q-2r}W\subset\Lambda^qW,
\qquad 0\le r\le\lfloor q/2\rfloor.
\tag{3}
\]

Thus $\mathcal C\beta=c_\beta\beta$, where

\[
c_\beta=c_{q-2r}<c_{q+1}=c_P.
\tag{4}
\]

## Casimir consequence

**Proposition.** For $p\in P$ and a coefficient satisfying (3),

\[
\boxed{\qquad
\beta\rho(g)p=0\text{ for every }g\in\mathfrak{sp}(W)
\quad\Longleftrightarrow\quad
\begin{cases}
\beta p=0,\\
(\rho(g)\beta)p=0\text{ for every }g\in\mathfrak{sp}(W).
\end{cases}
\qquad}
\tag{5}
\]

Assume the condition on the left. Apply $\rho(g_\nu)$ to $\beta\rho(g_\nu)p=0$ and sum. The Lie-algebra action is an even derivation, so

\[
\sum_\nu(\rho(g_\nu)\beta)(\rho(g_\nu)p)
=c_P\beta p.
\tag{6}
\]

Applying (1) to the product and using (6) gives

\[
\begin{aligned}
\mathcal C(\beta p)
&=(\mathcal C\beta)p+\beta(\mathcal Cp)
-2\sum_\nu(\rho(g_\nu)\beta)(\rho(g_\nu)p)\\
&=(c_\beta-c_P)\beta p.
\end{aligned}
\tag{7}
\]

The Casimir is positive semidefinite on $\Lambda^{2q+1}W$, whereas (4) makes the displayed eigenvalue negative. Hence $\beta p=0$. Differentiating this equality by $\rho(g)$ and using the original hypothesis gives $(\rho(g)\beta)p=0$.

Conversely, differentiating $\beta p=0$ and using the second condition on the right of (5) gives $\beta\rho(g)p=0$. This proves (5).

The single-summand restriction in (3) is essential to this proof. For a sum of primitive coefficient summands, $(\mathcal C\beta)p$ cannot be replaced by one scalar multiple of $\beta p$. Equation (5) is not asserted for an arbitrary such sum.

## Primitive gradient characterization

Suppose now that the actual coefficient is primitive:

\[
\beta\in P_L^qW.
\tag{8}
\]

For $v\in W$, use symplectic contraction

\[
\iota_v=[\Lambda,v\wedge-],\qquad
\rho_v=v\wedge\iota_v.
\]

The operators $\rho_v$, as $v$ varies, span the symplectic Lie algebra.

**Theorem.** For $p\in P_L^{q+1}W$ and (8),

\[
\boxed{\qquad
\beta\rho(\mathfrak{sp}(W))p=0
\quad\Longleftrightarrow\quad
(\iota_v\beta)p=0\text{ for every }v\in W.
\qquad}
\tag{9}
\]

Under these equivalent conditions one also has

\[
\beta p=0,\qquad \beta\iota_vp=0\quad(v\in W).
\tag{10}
\]

For the forward implication, Proposition (5) gives $\beta p=0$. Contracting this identity, with $q$ odd, gives

\[
(\iota_v\beta)p=\beta\iota_vp.
\tag{11}
\]

The hypothesis for the rank-one generator $\rho_v$ therefore implies

\[
v\bigl((\iota_v\beta)p\bigr)=0.
\]

Polynomial vector-Koszul exactness gives a constant $r\in\Lambda^{2q-1}W$ with

\[
(\iota_v\beta)p=vr\qquad(v\in W).
\tag{12}
\]

The constant is unique because $2q-1<2n$.

It remains to show $r=0$. Choose a Darboux basis $e_i,f_i$ with ordinary coordinate contractions $\partial_{e_i},\partial_{f_i}$, so that

\[
\Lambda=\sum_i\partial_{f_i}\partial_{e_i},\qquad
\iota_{e_i}=\partial_{f_i},\qquad
\iota_{f_i}=-\partial_{e_i}.
\]

Apply ordinary coordinate divergence to the linear family on the left of (12). The exterior Leibniz rule gives the identity

\[
\begin{aligned}
&\sum_i\left[
\partial_{e_i}\bigl((\iota_{e_i}\beta)p\bigr)
+\partial_{f_i}\bigl((\iota_{f_i}\beta)p\bigr)
\right]\\
&\hspace{2cm}=-(\Lambda\beta)p+\beta\Lambda p-\Lambda(\beta p)=0.
\end{aligned}
\tag{13}
\]

The last equality uses primitiveness of both factors and $\beta p=0$. Divergence of the right side of (12) is

\[
\sum_i\left[\partial_{e_i}(e_ir)+\partial_{f_i}(f_ir)\right]
=(2n-2q+1)r=(q-2)r.
\tag{14}
\]

Thus $r=0$, proving the right side of (9) and (10).

Conversely, the right side of (9) implies $\beta p=0$ by the exterior Euler identity: all ordinary contractions of $\beta$ annihilate $p$, since symplectic contraction spans the same contraction space. Contracting $\beta p=0$ then gives $\beta\iota_vp=0$. Consequently $\beta\rho_vp=0$ for every $v$, and these operators span $\mathfrak{sp}(W)$. This proves the converse.

## Remaining actual incidence

At the positive distinct-weight power coefficient $\alpha=A^{s+1}$, the existing radical theorem identifies

\[
K_\alpha=P_L^{q+1}W\cap\ker(A^s\wedge-).
\]

If the odd coefficient is restricted to $P_L^qW$, Theorem (9) turns the extra full-forced condition into the exact actual intersection

\[
\boxed{\qquad
K_\alpha\cap
\operatorname{Ann}_{\Lambda W}(\iota_W\beta)^{q+1}.
\qquad}
\tag{15}
\]

Here $\iota_W\beta$ is the gradient space of the same actual coefficient, not an independently chosen space of even forms. Showing that (15) vanishes for one such coefficient, or obtaining a sufficiently strong rank-stratum bound for this family, remains open in this note. The power-family kernel of $C_\alpha$ and the failure of strong alignment on that specialization are also retained; no promotion to the full fixed-column conclusion is claimed.

There is a separate limitation on the existing universal detector for $Q_\beta$. Its proof only uses output sectors with $2s+2$ singleton pairs. Their total dimension is

\[
d_{\rm high}=2^{2s+2}\binom{3s+3}{2s+2},
\]

whereas the source has dimension $\binom{6s+6}{2s-1}$. Stirling's formula gives

\[
\frac{d_{\rm high}}{\binom{6s+6}{2s-1}}
=O\left((16/27)^s\right).
\tag{16}
\]

Thus those projected outputs alone cannot support a one-coefficient injection for all sufficiently large $s$, even though they detect every nonzero source after the coefficient is allowed to vary. This is not a deficiency of the full target: its dimension is treated separately in the [forced-normal target note](20261027-forced-normal-target-dimension.md). Lower-singleton output sectors remain necessary for a proof of injection using one coefficient.
