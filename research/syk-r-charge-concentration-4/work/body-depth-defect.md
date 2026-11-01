# Normalized multiplication defects have exact support at every Lefschetz depth

Date: 2026-11-01. Status: the uniform identity and support theorem below have complete derivations; independent review is pending. They extend the middle primitive factorization to every negative Lefschetz weight. Identifying these deeper operators with the successive actual axial Schur complements is a separate, unresolved step.

The [entry](../ENTRY.md) was reread in full. The actual commuting body multipliers and complete finite-dimensional Lefschetz module are the accepted inputs. No finite physical-parameter enumeration or numerical rank certificate is used.

## Definition at an arbitrary depth

Let $M=M_{s,2c}$, let $m=s+c$, and let $e$ be multiplication by the actual symplectic body form $y$. The relative degree $d$ has Lefschetz weight $2(d-m)$. Fix $1\le j\le m$ and put

$$
\mathcal B_j=M_{m-j},\qquad
\mathcal B_j^+=M_{m+j}.
\tag{1}
$$

Hard Lefschetz makes $e^{2j}:\mathcal B_j\to\mathcal B_j^+$ an isomorphism. For commuting body multipliers $i,k\in\{x,z\}$ define endomorphisms of $\mathcal B_j$ by

$$
T_i^{(j)}=(e^{2j})^{-1}e^{2j-1}i,
\qquad
R_{ik}^{(j)}=(e^{2j})^{-1}e^{2j-2}ik.
\tag{2}
$$

At $j=1$, these are exactly the normalized operators in [the axial Schur note](axial-star-schur.md).

At the next degree there is the direct Lefschetz decomposition

$$
M_{m-j+1}=e\mathcal B_j\oplus P_{j-1},
\tag{3}
$$

where $P_{j-1}$ consists of the lowest-weight lines of the spin-$(j-1)$ strings. Let $\Pi_{j-1}$ be the projection onto this summand. Equivalently,

$$
P_{j-1}=\ker\bigl(e^{2j-1}:M_{m-j+1}\longrightarrow M_{m+j}\bigr).
\tag{4}
$$

This is a primitive space at negative weight when $j>1$; it is not then the kernel of a single multiplication by $y$.

## Exact factorization

The definition (2) gives

$$
e^{2j-1}\bigl(eT_i^{(j)}-i\bigr)=0.
\tag{5}
$$

The first term inside parentheses lies in $e\mathcal B_j$. Using (3)–(4) therefore yields

$$
\boxed{eT_i^{(j)}=(1-\Pi_{j-1})i.}
\tag{6}
$$

The underlying body multipliers commute, so

$$
\begin{aligned}
e^{2j}T_i^{(j)}T_k^{(j)}
&=e^{2j-1}iT_k^{(j)}\\
&=ie^{2j-2}(1-\Pi_{j-1})k.
\end{aligned}
\tag{7}
$$

Subtracting from the normalized quadratic product proves the general defect formula

$$
\boxed{
e^{2j}\bigl(R_{ik}^{(j)}-T_i^{(j)}T_k^{(j)}\bigr)
=ie^{2j-2}\Pi_{j-1}k.}
\tag{8}
$$

In particular,

$$
\boxed{
e^{2j}[T_x^{(j)},T_z^{(j)}]
=ze^{2j-2}\Pi_{j-1}x
-xe^{2j-2}\Pi_{j-1}z.}
\tag{9}
$$

Every multiplication, projection, and inverse in (8)–(9) belongs to the same full actual body module. No scalar quotient or independent choice of a relation map is substituted.

## Support on the lowest available spin

The subspace $eM_{m-j-1}\subset\mathcal B_j$ consists exactly of the spin-$J$ strings with $J\ge j+1$. For $u\in M_{m-j-1}$,

$$
\Pi_{j-1}k(eu)=\Pi_{j-1}e(ku)=0.
\tag{10}
$$

Thus every defect in (8) kills all those strings. Its image, after multiplication by $e^{2j}$, lies in $\ker e$ at weight $2j$, since

$$
e\,ie^{2j-2}\Pi_{j-1}k
=ie^{2j-1}\Pi_{j-1}k=0.
\tag{11}
$$

The kernel of $e$ at this weight consists precisely of the top lines of spin $j$. The isomorphism $e^{2j}$ identifies them with the lowest lines of those same strings in $\mathcal B_j$. Hence

$$
\boxed{
R_{ik}^{(j)}-T_i^{(j)}T_k^{(j)}
=\operatorname{pr}_{J=j}
\bigl(R_{ik}^{(j)}-T_i^{(j)}T_k^{(j)}\bigr)
\operatorname{pr}_{J=j}.}
\tag{12}
$$

The commutator in (9) has the same exact support. This is the all-depth form of the spin-one support theorem used in the first axial Schur reduction.

## Relation to the two-variable primitive module

Let $N=\operatorname{Ann}_M(y)$. Raising to the top of each string gives canonical isomorphisms

$$
e^{2j-2}:P_{j-1}\xrightarrow{\sim}N_{m+j-1},
\qquad
e^{2j}:(\mathcal B_j)_{J=j}\xrightarrow{\sim}N_{m+j}.
\tag{13}
$$

Under these identifications, the final step on the right side of (8) is exactly multiplication by $i$ between two consecutive degrees of the actual $T=\mathbb C[x,z]$ module $N$. The complete resolutions and canonical splitting

$$
N=T\cdot P\oplus T\cdot Q
\tag{14}
$$

are recorded in [the middle quotient note](body-middle-quotient.md), including every degree where binary relations enter. Thus the deeper defect is controlled by the literal binary primitive module, rather than only by its dimensions.

The identities above do not prove that an already repaired axial Schur complement equals the depth-$j$ normalized compound of (2). Establishing that equality, a controlled conjugacy, or a sufficiently strong replacement remains necessary before these support formulas can furnish an induction on Lefschetz depth. All moving-kernel corrections and the exceptional auxiliary weights must remain in that step.
