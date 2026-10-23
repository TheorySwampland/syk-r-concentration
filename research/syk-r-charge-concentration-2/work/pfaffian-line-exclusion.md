# Pfaffian line exclusion

Date: 2026-10-23. Author: Lacia research team.

Status: a general geometric deduction from the canonical form and orbit codimension of skew pencils, awaiting independent review. This note removes a pencil-selection obstruction; it does not prove four-column separation or RC.

The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

## Statement

Let \(W\) be a complex vector space of dimension \(2n\), with \(n\ge4\), and put

\[
A=\Lambda^2W,\qquad M=\dim A=\binom{2n}{2}.
\]

**Theorem.** A nonempty Zariski-open set of four-dimensional spaces \(L\subset A\) has both properties:

* Every nonzero \(Q\in L\) has corank at most two.
* Every two-dimensional pencil \(P\subset L\) contains a nonsingular form.

Equivalently, the Pfaffian surface in \(\mathbb P(L)\) contains no projective line. The open can also be intersected with the nonempty open where this surface is smooth.

More quantitatively, inside the open where every nonzero member of \(L\) has corank at most two, the locus of \(L\) containing an everywhere-singular pencil has codimension at least \(n-3\).

In the application \(2n=3q-1\), the range \(q\ge5\) gives \(n\ge7\). Together with pointwise ambient exactness for regular pencils of corank at most two, this theorem permits that exactness to be used for every pair in the same fixed \(L\), including pencils with repeated Pfaffian roots.

## Constant-corank pencil

Write \(\mathcal M_a\) for the skew Kronecker block of size \(2a+1\), whose mixed rectangular block is the \(a\times(a+1)\) pencil

\[
[\,sI_a\ \ 0\,]+[\,0\ \ tI_a\,].
\]

It has rank \(2a\) at every \([s:t]\in\mathbb P^1\). The index \(a=0\) is allowed and gives a one-dimensional zero block.

Let an independent ordered pair \((Q_0,Q_1)\in A^2\) span an everywhere-singular pencil whose every nonzero member has corank two. The skew Jordan–Kronecker canonical form gives

\[
(Q_0,Q_1)\sim\mathcal M_a\oplus\mathcal M_b,
\qquad 0\le a\le b,\qquad a+b=n-1.
\tag{1}
\]

Indeed, the number of singular blocks is the generic corank, hence is exactly two. A nonempty regular block has a root in \(\mathbb P^1\), where it adds at least two to the corank. Constant corank two therefore excludes every regular block. The total size then gives the last equality in (1). The canonical-form statement used here is [Das–Dmytryshyn, Theorem 2.6](https://research.chalmers.se/publication/552056/file/552056_Fulltext.pdf#page=7).

There are only finitely many types (1). For one such type, the congruence-orbit codimension in the affine space of ordered skew pairs is

\[
c_{a,b}=2\max\{a,b\}+\varepsilon_{a,b},
\qquad
\varepsilon_{a,b}=\begin{cases}2,&a=b,\\1,&a\ne b.\end{cases}
\tag{2}
\]

This is the two-singular-block case of the Dmytryshyn–Kågström–Sergeichuk formula, reproduced in [Das–Dmytryshyn, Theorem 5.1](https://research.chalmers.se/publication/552056/file/552056_Fulltext.pdf#page=22): the individual-block contribution is \(2+2(a+b)=2n\), cancelling the matrix-size term, and the sole remaining contribution is (2).

If \(a=b\), then \(c_{a,b}=a+b+2=n+1\). If \(a<b\), then

\[
c_{a,b}-(n+1)=2b+1-(a+b+2)=b-a-1\ge0.
\]

Thus every relevant orbit has codimension at least \(n+1\).

## Passage to a pencil space

The open subset of independent ordered pairs in \(A^2\) is the frame bundle over \(\operatorname{Gr}(2,A)\), with fibers \(\operatorname{GL}_2\) of dimension four. Each type (1) is invariant under changes of the two pencil generators. For example, its two minimal indices are the splitting degrees of the polynomial kernel bundle on \(\mathbb P^1\), and an automorphism of \(\mathbb P^1\) preserves those degrees. The canonical form therefore puts every change of generators in the same congruence orbit.

Consequently the image \(Z_{a,b}\subset\operatorname{Gr}(2,A)\) of that orbit has the same codimension \(c_{a,b}\). In particular, the finite union \(Z\) of all constant-corank-two, everywhere-singular pencils satisfies

\[
\dim Z\le2(M-2)-(n+1)=2M-n-5.
\tag{3}
\]

Passing to its closure does not increase this dimension. No eigenvalue parameter is omitted in this count: (1) has no regular part and hence no eigenvalue to vary.

## Incidence with a four-space

For a fixed pencil \(P\in\operatorname{Gr}(2,A)\), the four-spaces containing it form

\[
\{L:P\subset L\}\cong\operatorname{Gr}(2,A/P),
\]

of dimension \(2(M-4)\). The incidence over the closure of \(Z\) therefore has dimension at most

\[
(2M-n-5)+2(M-4)=4M-n-13.
\tag{4}
\]

The ambient \(\operatorname{Gr}(4,A)\) has dimension \(4(M-4)=4M-16\). Its image under the projective incidence projection is closed and has codimension at least

\[
\boxed{\quad n-3.\quad}
\tag{5}
\]

Independently, the projective locus of skew forms of corank at least four has codimension six in \(\mathbb P(A)\). A general \(\mathbb P^3\) avoids it. On this nonempty open of four-spaces, any everywhere-singular pencil would have constant corank two and hence belong to \(Z\), already excluded by (5). Since \(n-3>0\), the two nonempty opens intersect and prove the theorem.

The smooth-Pfaffian open established in [distinct-pencil Koszul exactness](distinct-pencil-koszul-exactness.md#pair-inside-every-plane) can be intersected as well. All three conditions concern the same irreducible Grassmannian. Smoothness alone was not used to infer absence of lines.

## Scope

The result makes every pencil in a suitable fixed four-space regular. It does not make every pencil have distinct roots: tangent lines to the Pfaffian surface still occur. The pointwise repeated-root extension of the pair exactness theorem is therefore a separate necessary input for a uniform statement about every pair.

No principal-cohomology injection or vanishing follows from (5) alone. Its purpose is to allow actual primitive-division arguments to use an arbitrary independent pair in the chosen quadratic four-space.
