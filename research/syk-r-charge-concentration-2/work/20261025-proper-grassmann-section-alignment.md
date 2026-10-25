# Primitive alignment on a proper Grassmannian section

Date: 2026-10-25. Author: Lacia.

Status: a conditional branch-closing theorem for the actual multiplier kernel, awaiting independent review. A positive-dimensional Grassmannian section of the expected codimension forces one common primitive vector. Consequently every sufficiently low-rank class has an excess-dimensional Grassmannian section. Reducibility and nonreduced structure are allowed. No estimate for the remaining excess-section locus or the nine-column conormal target is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This changes mechanism from the mixed-curvature inequalities to geometric division of the actual primitive map. It complements the elementary [decomposable primitive gluing](20261025-decomposable-primitive-gluing.md), with a different hypothesis that does not require irreducibility or a transverse triple.

## Actual primitive section

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $t=q-3\ge2$, and let $\gamma\in\Lambda^qR$ be balanced. For a nonzero class $b\in H_\gamma^{q+1}$, choose a cycle representative and write

$$
J=\ker\left[\Lambda^tR\xrightarrow{\ b\ }H_\gamma^{2q-2}\right],
\qquad r=\rho(b)=\operatorname{codim}J.
$$

The unique actual primitive map is

$$
P_b:J\longrightarrow\Lambda^{t+1}R,
\qquad Fb=\gamma P_b(F).
\tag{1}
$$

Uniqueness uses the balanced injection in degree $q-2=t+1$.

Consider the scheme-theoretic linear section

$$
X=\operatorname{Gr}(t,R)\cap\mathbb P(J),
\qquad N=\dim\operatorname{Gr}(t,R)=t(n-t)=(q-3)(2q+1).
\tag{2}
$$

Let $\mathcal S,\mathcal Q$ be the universal subbundle and quotient bundle on the Grassmannian. The restriction of (1) determines a section

$$
u_b\in H^0(X,\mathcal Q|_X).
\tag{3}
$$

This holds scheme-theoretically. A local universal decomposable generator $F$ of $\det\mathcal S$ belongs to $J$ on $X$. For every local section $x$ of $\mathcal S$, one has $xF=0$, so (1) gives $\gamma xP_b(F)=0$. The balanced injection in degree $q-1=t+2$ remains injective after any scalar base change. Hence $xP_b(F)=0$ for every $x\in\mathcal S$, and

$$
P_b(F)\in\det\mathcal S\wedge R
\cong\det\mathcal S\otimes\mathcal Q.
$$

Dividing out the universal factor $F$ gives (3). Thus pointwise divisibility is not substituted for a scheme-level statement when $X$ is nonreduced.

## Restriction of the quotient bundle

**Lemma.** Suppose $2\le t\le n-2$, $r<N=t(n-t)$, and the intersection (2) has codimension exactly $r$ in the Grassmannian. Then restriction gives

$$
\boxed{
R\xrightarrow{\sim}H^0(X,\mathcal Q|_X).
}
\tag{4}
$$

Moreover $X$ spans $\mathbb P(J)$ scheme-theoretically.

Here is the required cohomology calculation. The Borel–Weil–Bott rule used below is stated, for example, in Theorem 2.3 of Guo–Lu–Sharpe, [*Classical sheaf cohomology rings on Grassmannians*](https://arxiv.org/abs/1605.01410). The particular weights and the restriction argument are computed here.

Put $\ell=n-t$. In the convention in which $\mathcal Q$ has coefficient block of length $\ell$, the shifted weight for $\mathcal Q(-j)$ is

$$
(n-j,\ n-j-2,\ n-j-3,\ldots,t-j\ ;\ t-1,t-2,\ldots,0).
\tag{5}
$$

For $1\le j\le n-2$, the interval $[t-j,n-j-2]$ overlaps $[0,t-1]$, so the weight repeats and all cohomology vanishes. At $j=n-1$, the exceptional entry $1$ repeats because $t\ge2$; at $j=n$, the exceptional entry $0$ repeats. For $j\ge n+1$, the two blocks are disjoint in reversed order, and sorting requires exactly $t\ell=N$ inversions. Therefore

$$
\boxed{
H^i(\operatorname{Gr}(t,R),\mathcal Q(-j))=0
\quad(j\ge1,\ i<N).
}
\tag{6}
$$

Also $H^0(\mathcal Q)=R$ and its higher cohomology vanishes.

Since the Grassmannian is smooth and the $r$ defining linear equations have codimension $r$, they form a regular sequence. Tensor their Koszul resolution by $\mathcal Q$. Its terms are direct sums of $\mathcal Q(-j)$, $0\le j\le r$. By (6), every possible contribution from a negative twist has total cohomological degree $N-j\ge N-r>0$. Thus the degree-zero edge map is exactly the isomorphism (4). This argument permits singular, reducible, and nonreduced complete intersections.

The same Koszul calculation for $\mathcal O(1)$ proves

$$
H^0(X,\mathcal O_X(1))
\cong (\Lambda^tR)^*/J^\perp
\cong J^*.
\tag{7}
$$

For clarity, the required negative line-bundle twists are acyclic until the top cohomology range, by the same Bott rule; $\mathcal O$ contributes precisely the $r$ defining equations in the first Koszul term. Since $r<N$, no top cohomology contributes to degree zero. Equation (7) says precisely that no additional linear equation vanishes on $X$, proving the spanning statement.

## Common primitive and rank

**Theorem.** In the actual setup (1)–(2), if $r<N$ and $X$ has codimension $r$, then one vector $u\in R$ satisfies

$$
\boxed{P_b(F)=Fu\qquad(F\in J).}
\tag{8}
$$

Consequently

$$
\boxed{\rho(b)\ge\binom{2q-3}{q-3}.}
\tag{9}
$$

Indeed, (4) extends the section (3) to one vector $u$. The linear map $F\mapsto P_b(F)-Fu$ vanishes on the entire scheme $X$. Its components are linear equations on $\mathbb P(J)$, so (7) makes that linear map zero on all of $J$, proving (8).

Set $b'=b-\gamma u$. Equations (1) and (8) give $Fb'=0$ for every $F\in J$. Conversely, if $Fb'=0$, then $Fb=\gamma Fu$, so $F\in J$. Therefore

$$
J=\ker\left[\Lambda^tR\xrightarrow{\ b'\ }\Lambda^{2q-2}R\right].
\tag{10}
$$

Since $b$ is nonzero in cohomology, the actual form $b'$ is nonzero. Multiplication by any nonzero degree-$(q+1)$ exterior form has rank at least $\binom{n-q-1}{t}$. One direct argument degenerates that form projectively to a nonzero decomposable leading monomial; rank can only decrease in the limit, and wedge multiplication by the decomposable limit has that binomial rank. Applying this to (10) yields (9). This is a uniform exterior-algebra argument, not a finite-instance calculation.

## Excess-section consequence

The contrapositive is an unconditional geometric restriction on low-rank classes for every balanced coefficient:

$$
\boxed{
0<\rho(b)<\min\left\{(q-3)(2q+1),\binom{2q-3}{q-3}\right\}
\quad\Longrightarrow\quad
\dim\left(\operatorname{Gr}(q-3,R)\cap\mathbb P(J_b)\right)
\ge(q-3)(2q+1)-\rho(b)+1.
}
\tag{11}
$$

Projective dimension gives at least the expected dimension $N-r$ for this nonempty positive-dimensional intersection. If equality held, the theorem would contradict the stated rank range. Thus an additional dimension is forced. No assumption that the actual $J_b$ is a generic linear subspace enters (11).

The regular-section branch is therefore closed, including reducible sections. What remains is the actual excess-intersection locus, as well as ranks at or above the threshold in (11). A bound for that locus must retain its origin from the common coefficient and primitive map. Neither (11) nor the mixed-curvature identity presently gives the required $9\rho(b)$ restricted conormal estimate.
