# Binary-pencil injection for monomials on three nodes

Date: 2026-10-23. Author: Lacia research team.

Status: a proved generic ambient injection theorem for arbitrary degree and source degree, restricted to binary monomials whose roots lie at at most three nodes of the pencil; not independently reviewed. It does not prove injection for arbitrary binary forms or any new RC range.

The unit [entry](../ENTRY.md) was reread in full. The proof uses a symbolic degeneration and the Lefschetz-string decomposition; no finite parameter instance, numerical multiplication rank, or enumeration was used. It extends the finite nodal-root part of the [quadratic theorem](binary-pencil-quadratic-injection.md) to every multiplier degree, with at most three distinct nodal roots.

## Statement

Let

\[
R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad L=\sum_i z_i,
\qquad M=\sum_i\lambda_i z_i,
\]

with each variable of degree one.

**Theorem.** For every \(\ell\ge1\), there is a nonempty Zariski-open set of pairwise distinct configurations \((\lambda_1,\ldots,\lambda_\ell)\) with the following simultaneous property. For every \(j,s\ge0\) satisfying

\[
2j+s\le\ell-1,
\tag{1}
\]

every subset \(I\subseteq\{1,\ldots,\ell\}\) of cardinality at most three, and every positive multiplicity vector \((m_i)_{i\in I}\) with \(\sum_{i\in I}m_i=s\), multiplication by

\[
F_I=\prod_{i\in I}(M-\lambda_iL)^{m_i}
\tag{2}
\]

is injective from \((R_\ell)_j\) to \((R_\ell)_{j+s}\). The empty product is the identity.

The roots in (2) must be nodes of the pencil. The theorem does not quantify over arbitrary forms with three roots, linear combinations of the monomials (2), or nongeneric distinct configurations. For each fixed \(\ell\), the single open set in the statement works for all admissible degrees, node choices, and multiplicities.

## Structural reduction

Fix \(j,s,I,(m_i)\) with \(s>0\), and set \(k=|I|\), so \(1\le k\le3\) and \(s\ge k\). Relabel the marked nodes as \(u_1,\ldots,u_k\). Choose these numbers pairwise distinct, choose \(T\notin\{u_1,\ldots,u_k\}\), and specialize all unmarked parameters to \(T\).

Write \(n=\ell-k\) and let \(L'\) be the sum of the \(n\) unmarked Boolean variables. The standard Lefschetz decomposition of their squarefree algebra, regarded as a graded module over multiplication by \(L'\), is

\[
R_n\cong
\bigoplus_{r=0}^{\lfloor n/2\rfloor}
P_r\otimes\mathbb C[x]/(x^{n-2r+1}),
\tag{3}
\]

where \(P_r\) lies in degree \(r\) and \(x\) acts as \(L'\). At the specialization, both pencil generators preserve each summand tensored with the marked Boolean algebra:

\[
L=x+\sum_{i=1}^k z_i,
\qquad
M=Tx+\sum_{i=1}^k u_i z_i.
\tag{4}
\]

On a summand that meets source degree \(j\), put \(t=j-r\ge0\) and \(d=n-2r\). Condition (1) gives

\[
d\ge 2t+s+1-k.
\tag{5}
\]

Thus it suffices to prove injection in degree \(t\) for the multiplier

\[
F(x,z)=
\prod_{r=1}^k
\left((T-u_r)x+\sum_{i=1}^k(u_i-u_r)z_i\right)^{m_r}
\tag{6}
\]

in

\[
\mathcal A_{d,k}
=\mathbb C[x,z_1,\ldots,z_k]/(x^{d+1},z_1^2,\ldots,z_k^2).
\tag{7}
\]

It is enough to take the smallest value \(d_0=2t+s+1-k\): the quotient \(\mathcal A_{d,k}\to\mathcal A_{d_0,k}\) is injective in source degree \(t\), since \(d_0\ge t\), and a kernel in the larger algebra would project to a kernel in the smaller one.

Let

\[
c=\prod_{r=1}^k(T-u_r)^{m_r}\ne0.
\tag{8}
\]

As a polynomial in \(x\) over the marked Boolean algebra, \(F\) has leading term \(cx^s\). If \(t\ge k-1\), then \(t+s\le d_0\). Multiplication by the monic polynomial \(c^{-1}F\) is injective before the \(x\)-truncation, and no source polynomial of total degree \(t\) produces an \(x\)-power above \(d_0\). This proves injection in every such summand.

Only the structural cases

\[
(k,t)=(2,0),\quad(3,0),\quad(3,1)
\tag{9}
\]

remain. These are string degrees, not finite \((q,N)\) instances.

## Coefficient identity

Define affine functions and a symmetric bilinear form by

\[
q_r(u)=\frac{u-u_r}{T-u_r},
\qquad
A(u)=\sum_{r=1}^k m_rq_r(u),
\qquad
B(u,v)=\sum_{r=1}^k m_rq_r(u)q_r(v).
\tag{10}
\]

Here affine functions of \(u\) are linear functions of the vector \((u,1)\), so \(B\) is a bilinear form on \(\mathbb C^2\). Expanding (6), for \(i\ne a\), gives

\[
\begin{aligned}
[x^{s-1}z_i]F&=cA(u_i),\\
[x^{s-2}z_i z_a]F
&=c\bigl(A(u_i)A(u_a)-B(u_i,u_a)\bigr).
\end{aligned}
\tag{11}
\]

For the second identity, the product \(A(u_i)A(u_a)\) counts every choice of one linear factor supplying each marked variable. The correction \(B(u_i,u_a)\) removes choices of the same factor twice. Each repeated factor is counted \(m_r\) times in that correction, giving exactly (11).

The values at \(T\) are

\[
A(T)=s,
\qquad B(T,T)=s.
\tag{12}
\]

We also use an elementary fact. If \(u_1,u_2,u_3\) are distinct and a symmetric bilinear form \(H\) on \(\mathbb C^2\) satisfies

\[
H((u_i,1),(u_a,1))=0\qquad(i\ne a),
\tag{13}
\]

then \(H=0\). Indeed, the first two vectors form a basis, and the third has nonzero coefficients on both. Its orthogonality to both basis vectors, together with their mutual orthogonality, forces both diagonal entries to vanish.

## Exceptional string

For \(k=2,t=0\), one has \(d_0=s-1\). A vanishing multiplier would force both coefficients \([x^{s-1}z_i]F\) to vanish. By (11), the affine function \(A\) would vanish at two distinct points and hence identically, contradicting \(A(T)=s\ne0\). Thus the scalar source has zero kernel.

For \(k=3,t=0\), one has \(d_0=s-2\). If \(F=0\), all coefficients \([x^{s-2}z_i z_a]F\) vanish. The symmetric bilinear form

\[
H_-(u,v)=A(u)A(v)-B(u,v)
\]

then satisfies (13), so it is zero. But

\[
H_-(T,T)=s(s-1)\ne0,
\]

since \(s\ge3\). This is a contradiction.

Finally, take \(k=3,t=1\), so \(d_0=s\), and suppose

\[
F\left(\alpha x+\sum_{i=1}^3 b_i z_i\right)=0.
\tag{14}
\]

The coefficient of \(x^s z_i\) is \(c(b_i+\alpha A(u_i))\), so

\[
b_i=-\alpha A(u_i).
\tag{15}
\]

Using (11) and (15), the coefficient of \(x^{s-1}z_i z_a\), for \(i\ne a\), becomes

\[
-\alpha c\bigl(A(u_i)A(u_a)+B(u_i,u_a)\bigr).
\tag{16}
\]

If \(\alpha\ne0\), the symmetric bilinear form \(H_+=A\otimes A+B\) satisfies (13), so it vanishes. This contradicts

\[
H_+(T,T)=s(s+1)\ne0.
\]

Therefore \(\alpha=0\), and (15) then gives every \(b_i=0\). This finishes the structural reduction and proves injectivity at the specialized configuration.

## Generic conclusion

For fixed \(j,s,I,(m_i)\), the multiplication matrix of (2) has entries polynomial in the \(\lambda_i\). The specialization above has full column rank, so its full-column-rank locus is a nonempty Zariski-open subset of \(\mathbb C^\ell\). Although the chosen specialization has repeated unmarked parameters, that open set intersects the nonempty open set of pairwise distinct configurations.

For a fixed \(\ell\), only finitely many \(j,s\) satisfy (1), and there are finitely many node subsets and positive multiplicity vectors of the required types. The intersection of all their nonempty open loci and the distinct-configuration locus is nonempty because \(\mathbb C^\ell\) is irreducible. This proves the simultaneous theorem.

The argument establishes an actual ambient multiplication theorem. It does not use a quotient-power map at an incompatible degree, nor does it claim that the arbitrary-root binary-pencil problem follows from the new class.
