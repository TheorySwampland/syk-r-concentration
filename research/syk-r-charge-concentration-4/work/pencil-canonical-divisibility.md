# A canonical response subspace obstructs persistent pencil compression

Date: 2026-11-01. Status: the canonical-subspace construction and its arithmetic realization obstruction below have complete derivations; independent review is pending. This excludes an actual generic compression type on an infinite parameter range. It does not prove vanishing of the unrestricted common radical or generic RC.

The [entry](../ENTRY.md) was reread in full. The [pair-envelope theorem](pencil-persistent-envelope.md), the [actual tangent-image theorem](all-dimension-next.md), and the earlier [coefficient-weight divisibility theorem](../../syk-r-charge-concentration-2/work/generic-defect-divisibility.md) are accepted inputs. The divisibility argument itself is not claimed as new. The new point is that pair persistence produces a coefficient-canonical subspace to which that argument applies; the B-parameter weights no longer destroy the obstruction.

## Actual predecessor data

Fix odd q and an even-dimensional predecessor

\[
n=2p+q-1,\qquad \dim W=n,
\]

on a nonempty full generic concentration and two-degree-generation open. Write

\[
U=H_{C_0}^p,\qquad H_{C_0}^{n-p}\simeq U^*\otimes\det W.
\]

For generic actual even multipliers \(B_0,B_1\in\Lambda^{q-1}W\), let

\[
K=\ker\overline B_0\cap\ker\overline B_1,
\qquad
P_0=\bigcap_B\ker\overline B,
\qquad \bar U=U/P_0,
\qquad \bar K=K/P_0.
\tag{1}
\]

Let k be \(\dim K\), b be \(\dim P_0\), and \(\bar k=k-b\). Let \(\ell\) be the number of minimal indices equal to one in the actual multiplier pencil. Its canonical response intersection is

\[
I_{B_0,B_1}=
\overline B_0(\ker\overline B_1)
\cap\overline B_1(\ker\overline B_0),
\qquad \dim I_{B_0,B_1}=\ell.
\tag{2}
\]

For equivariance, regard (2) intrinsically as a subspace of \(H_{C_0}^{n-p}\), rather than suppressing \(\det W\) by a volume choice. The common-radical quotient does not change that subspace.

Suppose the generic pair has the persistent exact-annihilator property

\[
\operatorname{Ann}_{\bar U}(a)=I_{B_0,B_1}^{\perp}
\qquad(0\ne a\in\bar K),
\tag{3}
\]

and \(\bar k>2\ell\). The pair-envelope theorem makes \(I_{B_0,B_1}\) independent of the generic pair, for this fixed \(C_0\). Denote it by \(I(C_0)\).

When \(\ell=1\), property (3) is automatic. The tangent-image theorem gives \(\mathcal B K\subseteq I\), while passage to \(U/P_0\) makes every nonzero class have a nonzero bottom product. Its annihilator is therefore exactly the hyperplane \(I^\perp\). In particular,

\[
\ell=1,\quad \bar k>2
\quad\Longrightarrow\quad
\text{one pair-independent response line }I(C_0).
\tag{4}
\]

## The subspace is canonical in the full coefficient

Assume (3) and \(\bar k>2\ell\) occur for a full generic \(C_0\), not merely for one special coefficient. On a common open, all ranks involved are constant. Kernels, intersections, and the pair-envelope construction are algebraic, so (2) gives a rational Grassmannian-valued map over the full \(C_0,B_0,B_1\) parameter space. Pair independence means that this map descends to a rational subspace

\[
\boxed{I(C_0)\subset H_{C_0}^{n-p},\qquad\dim I(C_0)=\ell,}
\tag{5}
\]

depending only on \(C_0\).

One can see the descent directly by choosing local cohomology frames: the Plücker-coordinate ratios of (2) are rational functions in \(C_0,B_0,B_1\). Their constancy on a dense open of every generic pair fiber makes them elements of the coefficient field \(\mathbb C(C_0)\).

The construction is natural under \(\operatorname{GL}(W)\). Thus (5) is equivariant for its semilinear action on generic cohomology. It is also invariant under scaling \(C_0\): the actual cycle and boundary subspaces, the even multiplier actions, and the uniquely descended response subspace do not change under a nonzero rescaling of \(C_0\).

This is the essential distinction from an arbitrary pencil kernel. A subspace still depending on \(B_0,B_1\) has their additional coefficient weights, and the following one-parameter-space divisibility conclusion would not follow.

## Divisibility of its rank

Put

\[
\mathfrak d(n,q)=
\prod_{\pi\mid\gcd(n,q)}\pi^{v_\pi(n)}.
\tag{6}
\]

This is the full prime-power part of n supported on primes dividing q; the empty product is one.

**Canonical-response theorem.** Under the actual persistent hypotheses (3) and \(\bar k>2\ell\),

\[
\boxed{\mathfrak d(n,q)\mid\ell.}
\tag{7}
\]

Here is the exact application of the accepted coefficient-weight theorem. Let

\[
S=\operatorname{Sym}((\Lambda^qW)^*),\qquad
\mathcal H^{n-p}
\]

be the universal cohomology module in the displayed physical degree. Remove its S-torsion and take the inverse image of the rational subspace (5). This gives a finite graded S-submodule M of rank \(\ell\). It is graded because of scaling invariance, and it is \(\operatorname{GL}(W)\)-equivariant because (5) is canonical. No torsion-freeness theorem for the entire upper universal cohomology is needed for this construction.

Its coefficient-degree-j piece has scalar weight \(n-p-qj\). The determinant-character argument gives

\[
n\mid(n-p-qj)\dim M_j.
\tag{8}
\]

If a prime \(\pi\) divides both n and q, then \(2p-1=n-q\equiv0\pmod\pi\). Because q is odd, \(\pi\) is odd, and p is nonzero modulo \(\pi\). Hence \(n-p-qj\) is a unit modulo \(\pi\) for every j. Equation (8) shows that \(\pi^{v_\pi(n)}\) divides every \(\dim M_j\). The Hilbert numerator then has coefficients divisible by (6), and its value at one is \(\operatorname{rank}_S M=\ell\). This proves (7).

The argument retains the determinant twist of top duality: the physical degree is n−p. Replacing it by −p changes the scalar weight by n and therefore gives the same congruence, but the intrinsic formulation (5) avoids an equivariance ambiguity.

## The primitive common radical has the same rank divisor

The actual common radical \(P_0(C_0)\subset H_{C_0}^p\) is already canonical in \(C_0\), without a pencil-persistence hypothesis. It is the kernel of the literal bottom-product map on generic cohomology. It is algebraic, equivariant, and unchanged under rescaling \(C_0\). Applying the same finite graded submodule construction in physical degree p gives

\[
\boxed{\mathfrak d(n,q)\mid\dim P_0(C_0).}
\tag{8a}
\]

For each common prime \(\pi\), the weight \(p-qj\) is again a unit modulo \(\pi\), because \(2p-1\equiv0\pmod\pi\). Thus (8a) retains the full prime-power part of n in (6), not merely \(\gcd(n,q)\). It is an actual primitive rank restriction, rather than a claim that an arbitrary subspace of cohomology inherits the divisor.

Combining (8a) with the proved cubic primitive inequality in [the all-dimension continuation](all-dimension-next.md), for q=3 and p at least six, yields

\[
\boxed{P_0\ne0\quad\Longrightarrow\quad
\dim G_1\ge p+4+
\left\lceil\frac{\mathfrak d(2p+2,3)}{p-2}\right\rceil.}
\tag{8b}
\]

For the uniform family \(2p+2=2\cdot3^a\), \(a\ge2\), the divisor is \(p+1\), so a nonzero \(P_0\) requires \(\dim G_1\ge p+6\). Hence \(\dim G_1\le p+5\) forces \(P_0=0\) on this family. The primitive generator count is not bounded here; the implication identifies a genuine impossible small-target realization.

## An actual generic compression type is absent

Taking \(\ell=1\) in (7) gives the unconditional exclusion of that persistent type:

\[
\boxed{\gcd(n,q)>1
\quad\Longrightarrow\quad
\text{a full generic predecessor cannot have }
\ell=1\text{ and }\dim(K/P_0)>2.}
\tag{9}
\]

There is no additional exact-annihilator premise in (9), by (4). This is a realization obstruction for the actual exterior principal-cohomology product tensor. Abstract symmetric or alternating matrix spaces may have that compression type; they do not supply the equivariant coefficient-canonical subspace (5).

For higher \(\ell\), conclusion (7) retains the exact-annihilator premise. It cannot be inferred merely from the weaker inclusion \(\mathcal B K\subseteq I\). If that premise holds and \(0<\ell<\mathfrak d(n,q)\), the persistent type is likewise impossible.

## A sharper first-failure alternative

Return to a possible first failure in dimension \(N=n+2=2p+q+1\), with \(q\ge5\), and suppose \(\dim P_0\le1\). Let h be its generic bottom defect. The proved full-secondary budget gives, when h is positive,

\[
k\ge h+q,\qquad\ell\ge1.
\]

Thus \(\dim(K/P_0)\ge h+q-1>2\). If \(\gcd(N-2,q)>1\), (9) rules out \(\ell=1\), so

\[
\boxed{\ell\ge2,\qquad
r\ge h+q+2,\qquad
D-\delta\ge h+q+6.}
\tag{10}
\]

The last inequality uses the actual quotient-pencil identity

\[
D-\delta=k+3\ell+\sum_{a_i\ge2}(2a_i+1).
\]

Consequently, in this arithmetic range and with the stated common-radical bound, either condition

\[
\boxed{r\le q+2\qquad\text{or}\qquad D-\delta\le q+6}
\tag{11}
\]

excludes a first failure. No uniform upper bound on r, on \(D-\delta\), or on \(\dim P_0\) is asserted. The new unconditional content within the explored response stratification is the actual generic type exclusion (9).

## Remaining boundary

The argument does not kill a small constant-kernel quotient of dimension at most two, a nonpersistent higher-rank annihilator family, or a common radical of unrestricted dimension. It also does not apply the old divisibility theorem to a subspace selected using the even multipliers before proving pair independence.

The complete secondary map remains \(\delta_{B_0,B_1}+E\). Equations (10)–(11) use its established rank budget; no primitive correction is set to zero. The original all-q, all-N RC assertion remains open.
