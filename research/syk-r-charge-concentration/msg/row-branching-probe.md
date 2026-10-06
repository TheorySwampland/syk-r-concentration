# Exact first-row extraction from matching chains

This note investigates the boundary layer isolated in [the accepted width report](veronese-width-progress.md) and result 15 of [the result record](../output/RESULT.md). Both were read. No frozen source was edited and no finite matrix certificate was run.

The main result is an exact chain model for the first row \(3q+1\), together with a precise obstruction to combining row extraction with the tempting empty-block cone contraction. It does not prove vanishing of the resulting four-term complex and does not exhibit a retained nonzero class. The orbit model and the content-operator argument were derived independently by collaborating agents and agree.

## Target and notation

Fix odd \(q\ge3\), put

\[
n=qd+2q+1,\qquad r=3q+1,\qquad b=n-r=q(d-1),
\]

and let \(C_{k-1}\) be the augmented oriented \(k\)-matching chain group of \(\mathsf M_q(n)\). Work over \(\mathbb C\). The target is the first-row-\(r\) part of

\[
\widetilde H_{d-1}(\mathsf M_q(n)).
\]

The unresolved general range begins at \(d\ge q+3\). The constructions below apply whenever the sets and chain groups in question are defined.

Partition the labels into \(R\sqcup T\), with \(|R|=r\) and \(|T|=b\). For any label set \(A\), let \(e_A\) be the normalized averaging idempotent of \(\mathfrak S_A\). Write

\[
\mathsf C_A=\sum_{\{i,j\}\subset A}(ij)
\]

for the transposition class sum on that label set, and write

\[
c(\lambda)=\sum_{(i,j)\in\lambda}(j-i)
\]

for the content sum of a partition.

## An exact extraction functor

For an arbitrary \(\mathfrak S_n\)-module \(H\), define the \(\mathfrak S_T\)-module

\[
Q_r(H)=
H^{\mathfrak S_R}\Big/
\sum_{t\in T}H^{\mathfrak S_{R\cup\{t\}}}.
\tag{1}
\]

Every summand in the denominator is a subspace of the numerator. The sum is invariant under \(\mathfrak S_T\).

**Claim.** If \(H=\bigoplus_{\mu\vdash n}M_\mu\otimes[\mu]\), then

\[
\boxed{\displaystyle
Q_r(H)\cong
\bigoplus_{\mu_1=r}M_\mu\otimes[(\mu_2,\mu_3,\ldots)].
}
\tag{2}
\]

In particular, \(Q_r\) is exact and commutes with homology of equivariant chain complexes.

Here is a direct content-operator proof, including why the fixed supersets \(R\cup\{t\}\) suffice; no averaging over arbitrary conjugate subgroups is needed. On \(H^{\mathfrak S_R}\), put

\[
A_r=\sum_{t\in T}e_{R\cup\{t\}}.
\]

The cosets of \(\mathfrak S_R\) in \(\mathfrak S_{R\cup\{t\}}\) give

\[
e_{R\cup\{t\}}\big|_{H^{\mathfrak S_R}}
=\frac1{r+1}
\left(I+\sum_{i\in R}(it)\right).
\]

Consequently

\[
A_r
=\frac1{r+1}
\left(bI+\mathsf C_{[n]}-\mathsf C_R-\mathsf C_T\right)
\quad\text{on }H^{\mathfrak S_R}.
\tag{3}
\]

By the ordinary Pieri branching rule, \([\mu]^{\mathfrak S_R}\) is the multiplicity-free sum of \([\nu]\) for which \(\mu/\nu\) is a horizontal \(r\)-strip. On such a constituent, (3) has eigenvalue

\[
a_{\mu,\nu}
=\frac{
b+c(\mu)-\binom r2-c(\nu)}
{r+1}.
\tag{4}
\]

Let \(j_1<\cdots<j_r\) be the columns occupied by the horizontal strip. In each selected column, \(\mu'_j=\nu'_j+1\). Thus the numerator in (4) equals

\[
\begin{aligned}
b+c(\mu)-c(\nu)-\binom r2
&=
\sum_{j\notin\{j_1,\ldots,j_r\}}\nu'_j
+\sum_{a=1}^r(j_a-a).
\end{aligned}
\tag{5}
\]

Both sums are nonnegative. Equality requires \(j_a=a\) for every \(a\), and no nonzero column outside \(1,\ldots,r\). This is exactly \(\mu_1=r\). In that case every column loses one box, so \(\nu=(\mu_2,\mu_3,\ldots)\). If \(\mu_1<r\), no horizontal \(r\)-strip exists in the first place.

Choose an invariant Hermitian inner product on \(H\). Each \(e_{R\cup\{t\}}\) is an orthogonal projection preserving \(H^{\mathfrak S_R}\). Therefore

\[
\ker A_r
=\bigcap_{t\in T}\ker e_{R\cup\{t\}},
\qquad
\operatorname{im}A_r
=\sum_{t\in T}H^{\mathfrak S_{R\cup\{t\}}}.
\tag{6}
\]

Equations (4)–(6) prove (2). Equivalently, the quotient (1) is canonically represented by \(\ker A_r\). A spectral projector onto this kernel is a polynomial in \(A_r\), and all the averaging maps commute with the matching boundary. Hence chain homology commutes with this extraction. There is no assumption that unipotent invariants are exact.

Bare \(\mathfrak S_R\)-invariants would instead detect every \(\mu_1\ge r\); they do not isolate the boundary. Likewise, sign-isotypic restriction to \(\mathfrak S_R\) detects a column-length condition, not the required first row. Formula (1) removes the wider rows exactly.

## Orbit chain model

There is a concrete basis of \(C_{k-1}^{\mathfrak S_R}\). Its elements are oriented tuples

\[
[T_1,\ldots,T_k]
\]

such that the \(T_i\subseteq T\) are pairwise disjoint, \(0\le|T_i|\le q\), and

\[
\sum_i(q-|T_i|)\le r.
\tag{7}
\]

There is at most one empty \(T_i\). The tuple records the intersections with \(T\) of the occupied \(q\)-blocks; the remaining \(q-|T_i|\) labels of that block lie in \(R\).

To check the basis assertion, average a representative oriented matching by \(e_R\). Two blocks contained entirely in \(R\) can be interchanged by a permutation of \(R\), reversing the simplex orientation, so their average is zero. If there is at most one such block, every other block is pinned by its nonempty \(T\)-intersection; the stabilizer preserves orientation, and the average is nonzero. Distinct tuples describe distinct orbits. With normalized averages, the differential is exactly

\[
\partial[T_1,\ldots,T_k]
=\sum_i(-1)^{i-1}
[T_1,\ldots,\widehat T_i,\ldots,T_k].
\tag{8}
\]

No factorial factors are needed in (8).

## Explicit row relation

The denominator in (1) also has an explicit presentation. Fix \(t\in T\), and take disjoint subsets \(U_i\subseteq T\setminus\{t\}\), with at most one empty subset, describing an \(\mathfrak S_{R\cup\{t\}}\)-orbit. Put

\[
a_i=q-|U_i|,\qquad a=\sum_i a_i\le r+1.
\]

Its image in \(C_{k-1}^{\mathfrak S_R}\), multiplied by \(r+1\), is

\[
\boxed{\displaystyle
(r+1-a)[U_1,\ldots,U_k]
+\sum_i a_i
[U_1,\ldots,U_i\cup\{t\},\ldots,U_k].
}
\tag{9}
\]

The coefficient \(r+1-a\) counts the positions in the enlarged special set where \(t\) is unused; \(a_i\) counts its positions in block \(i\). If \(a=r+1\), the first term has coefficient zero and is omitted, since its tuple would exceed capacity \(r\). If \(a_i=0\), that summand is likewise omitted.

Quotienting the orbit chains (7)–(8) by all relations (9) produces \(Q_rC_\bullet\), whose target homology is exactly

\[
\bigoplus_{\mu_1=r}
m_\mu(d,2q+1,q)
[(\mu_2,\mu_3,\ldots)].
\tag{10}
\]

In particular, the tail has size \(q(d-1)\). This is the symmetric-group analogue of the determinant cancellation in the accepted bridge.

## Four possible chain degrees

The oriented \(k\)-matching chain representation has a symmetric unused-label factor of size \(n-qk\). By Pieri, every partition in this chain representation has first row at least \(n-qk\). If \(k\le d-2\), then

\[
n-qk\ge4q+1>r,
\]

so its exact-row-\(r\) extraction is zero. Since \(k\le\lfloor n/q\rfloor=d+2\), the extracted complex has only four possible terms:

\[
Q_rC_{d+1}
\longrightarrow
Q_rC_d
\longrightarrow
Q_rC_{d-1}
\longrightarrow
Q_rC_{d-2}.
\tag{11}
\]

The required group is the homology at \(Q_rC_{d-1}\), second from the bottom. This four-term reduction does not assert that any of its maps has maximal rank.

The relations give a useful spanning reduction. If a tuple in (7) leaves some \(t\in T\) unused and has total defect \(a\le r\), the positive coefficient \(r+1-a\) in (9) expresses it as a sum of tuples in which \(t\) is occupied and the defect is reduced by one. Iteration shows that each chain quotient is spanned by tuples covering every label in \(T\). In a term with \(k\) blocks these spanning tuples have defect

\[
qk-b=q(k-d+1).
\tag{12}
\]

For the four terms this is \(0,q,2q,3q\). If there are more labels in \(T\) than total block capacity, the same process reaches defect zero with an unused label, and (9) kills the tuple. This gives another elementary explanation of the bottom truncation. Additional relations among these spanning tuples remain; they cannot be treated as a free basis.

## The cone contraction does not descend automatically

Before exact-row extraction, let \(K_a(T)\) be the complex of pairwise disjoint **nonempty** subsets of \(T\), of sizes at most \(q\), with total defect at most \(a\). The row-invariant chain complex is the augmented chain complex of

\[
K_r(T)\ \cup\
\bigl(\{\varnothing\}*K_{r-q}(T)\bigr).
\]

The empty-block cone is contractible, so there is an \(\mathfrak S_T\)-equivariant quasi-isomorphism

\[
C_\bullet^{\mathfrak S_R}
\simeq
C_\bullet(K_r(T),K_{r-q}(T)).
\tag{13}
\]

At \(r=3q+1\), this relative model retains nonempty tuples of defects \(2q+2,\ldots,3q+1\).

However, (13) is not automatically compatible with \(A_r\) or the relations (9). The issue is visible in one averaging operation. Take a tuple with one empty block, total defect \(r\), and a label \(t\) unused. It belongs to the cone. In (9), the term inserting \(t\) into the empty block has coefficient \(q\). It has no empty block and defect \(r-1=3q\), which is greater than \(r-q=2q+1\). Hence this term lies outside the cone, while the other terms retain an empty block and lie inside it. Its nonzero orbit coefficient cannot cancel with those other terms.

Such tuples exist in the target degree throughout the unresolved range. For \(q\ge5\), start with an empty block and three nonempty blocks of sizes \(2,1,q-4\), whose combined defect is \(r\), and add disjoint \(q\)-blocks as needed. For \(q=3\), use an empty block and nonempty block sizes \(1,1,1,2\). At \(k=d\), there are still unused labels available to choose \(t\).

Thus the trace maps do not preserve the cone subcomplex. One cannot first remove the empty-block Koszul generator and then simply take the kernel or quotient of the same row-averaging operators. Any transferred extraction would require additional maps or a justified derived construction. In particular, combining (12), whose target defect is \(q\), with the relative cutoff in (13) would spuriously kill the whole target chain group: those two simplifications are not compatible in that manner.

## The adapted ghost map is the codifferential

The all-\(T\)-covered spanning reduction suggests a more careful map than the cone contraction: add a pure-\(R\) block to such a representative. This adapted map **does** descend to the exact-row quotient, but it is a rescaled existing codifferential.

Give the original oriented matching chains their standard orthonormal inner product, and write \(\partial^*\) for the adjoint of the boundary. It adds every available disjoint \(q\)-block, with the corresponding orientation. It is \(\mathfrak S_n\)-equivariant, so it commutes with the exact-row extraction and induces the adjoint of the extracted boundary under the orthogonal realization \(\ker A_r\).

An all-\(T\)-covered tuple of defect \(a\) has exactly \(s=r-a\) unused labels, all in \(R\). Each of the \(\binom sq\) choices of a new block gives, after averaging, the same ghost tuple. Hence

\[
\partial^*[T_1,\ldots,T_k]
=\binom sq[\varnothing,T_1,\ldots,T_k].
\tag{14}
\]

Since these tuples span the quotient and \(\partial^*\) already descends, the ghost map is well defined there whenever \(s\ge q\), and

\[
h=\binom sq^{-1}\partial^*.
\tag{15}
\]

At the target term \(k=d\), one has \(s=2q+1\); at the next lower term \(k=d-1\), one has \(s=3q+1\). Thus

\[
\partial h+h\partial
=
\frac{\partial\partial^*}{\binom{2q+1}{q}}
+
\frac{\partial^*\partial}{\binom{3q+1}{q}}.
\tag{16}
\]

This is a positively weighted matching Laplacian. Its kernel is exactly the harmonic representative space of the desired homology. Therefore its positivity does not prove invertibility: invertibility is precisely the missing vanishing assertion.

Thus the adapted straightening proposal has an exact interpretation and no descent defect, but it does not by itself supply a contracting homotopy. One would still need a uniform estimate excluding zero from the spectrum of (16) on the target first-row layer.

## Remaining step

Equations (7)–(9) provide a direct finite chain presentation for the exact first-row layer at every \(d\), and (11) restricts its relevant length to four terms. A proof that its middle homology vanishes uniformly would exclude the retained layer and, by the accepted saturation and bridge, settle the first physical boundary. It would not by itself settle higher physical degrees of universal RC.

No contraction or rank argument proving that vanishing has been obtained here. The precise obstruction to the simplest contraction is the nonpreservation of the empty-block cone just exhibited, rather than an ambiguity between first row and partition length.
