# Boundary exactness in an eighteen-variable septic extension

Date: 2026-10-06. Author: Lacia, /root/novel_bridge. Status: complete conditional analytic criterion, frozen for a fresh whole-source review. The product premise and the length-two existence condition are separate tasks. No numerical rank, matrix construction, or certificate replay was performed here.

The parent proposed the top boundary calculation and quotient-kernel argument. The author derived the lower-offset shadow lemma and assembled the full physical criterion. The child /root/novel_bridge/matching_probe independently checked both shadow arguments. These participants are contributors, not uninvolved reviewers. The dimension-39 proof and all earlier frozen sources remain unchanged.

## Conditional statement

Let $X$ have dimension eighteen. Consider two existence conditions on actual exterior coefficients.

**Product condition.** There is a nonempty open of pairs $(\Psi,\sigma)\in\Lambda^3X\times\Lambda^7X$ for which
$$
\ker\bigl((\Psi\sigma):\Lambda^4X\longrightarrow\Lambda^{14}X\bigr)
=\Psi X.
\tag{P}
$$
Here multiplication by $\Psi$ on $X$ is injective, so the displayed kernel has dimension eighteen.

**Length-two condition.** There is an actual pair $(\sigma,\rho)\in\Lambda^7X\times\Lambda^5X$ for which
$$
T_2:\Lambda^6X\oplus\Lambda^4X
\longrightarrow\Lambda^{13}X\oplus\Lambda^{11}X,
\qquad
T_2(\alpha,\beta)=(\sigma\alpha,\rho\alpha+\sigma\beta)
\tag{Q}
$$
is injective.

**Theorem.** Conditions (P) and (Q), together with the accepted strong-septic depth-two premise at dimension 23 and the accepted exact one-operator model, imply generic GCW and fixed RC at $(q,N)=(7,41)$, with
$$
\boxed{\operatorname{supp}H_C\subseteq[17,24].}
\tag{1}
$$
An actual witness belongs to the family
$$
C=D+\sigma+L\rho+L^2\Psi
\tag{2}
$$
on $V^{23}\oplus X^{18}$, where $D$ is strong of depth two for the same old quadratic $L$.

The proof establishes the length-three condition analytically from (P), including its nonzero incoming boundary. It does not presume that the top outgoing map is injective. Condition (Q) remains a separate existence premise, so this source alone does not claim an unconditional new RC dimension.

## A lower shadow excludes a small top kernel

For a nonzero form $\alpha\in\Lambda^aX$,
$$
\dim\operatorname{Ann}^1(\alpha)\le a.
\tag{3}
$$
Indeed, choose a basis $x_1,\ldots,x_b$ of its linear wedge annihilator and extend it to a basis of $X$. The equality $\alpha x_i=0$ forces every nonzero monomial of $\alpha$ to contain $x_i$. Thus $\alpha$ is divisible by $x_1\cdots x_b$, so $b\le a$. This includes $a=0$, when the annihilator is zero. Consequently
$$
\dim(\alpha X)\ge\dim X-a.
\tag{4}
$$

**Lemma.** Let
$$
M=\mathbb C[t]/(t^r)\otimes\Lambda X,\qquad |t|=2,
$$
and let $\delta$ be left multiplication by a homogeneous odd element $\theta$ of positive total degree $D$. Suppose
$$
\theta\ne0,\qquad
\ker(\delta:M_D\to M_{2D})=\mathbb C\theta,
\qquad
\dim X\ge D+1.
\tag{5}
$$
Then $\delta$ is injective at every total offset $0\le d<D$. In degree $D$ its cohomology is zero, since $\delta(M_0)=\mathbb C\theta$.

For the first assertion at degree $D-1$, suppose $u=\sum_jt^ju_j$ is a nonzero cycle. Right multiplication gives
$$
uX\subseteq\ker(\delta:M_D\to M_{2D})=\mathbb C\theta.
$$
Choose any nonzero component $u_j\in\Lambda^{D-1-2j}X$. Projection to its $t^j$ component and (4) give
$$
\dim(uX)\ge\dim(u_jX)
\ge\dim X-(D-1-2j)\ge2.
$$
This contradicts the one-dimensional target subspace. There is therefore no nonzero degree-$D-1$ cycle.

For a lower degree $d<D-1$, right-wedge a putative nonzero cycle with an auxiliary monomial of degree $D-1-d$ that is nonzero on one component. Such a monomial exists since the resulting exterior degree is at most $D-1<\dim X$. Its product with a chosen nonzero coefficient cannot cancel: a fixed multiplier and output support determine the original input support. The $t$ exponent is unchanged, so truncation creates no issue, and distinct $t$ components cannot cancel. Associativity would give a nonzero cycle in degree $D-1$, a contradiction.

The lemma has no target-degree restriction. It controls the lower offsets while retaining the exact incoming boundary at degree $D$.

## A product kernel descends by one degree

Assume $\Psi:\Lambda^2X\to\Lambda^5X$ is injective and put $T=\Psi\sigma$. Suppose (P) holds. Then
$$
\boxed{\ker(T:\Lambda^3X\to\Lambda^{13}X)=\mathbb C\Psi.}
\tag{6}
$$

First, injection of $\Psi$ on $\Lambda^2X$ implies injection on $X$: a nonzero vector kernel could be wedged with an independent vector to contradict the former injection.

If $T\gamma=0$ for $\gamma\in\Lambda^3X$, then $T(\gamma v)=0$ for every $v\in X$. Condition (P) and the injection of $\Psi$ on $X$ define a unique linear operator $A:X\to X$ with
$$
\gamma v=\Psi A(v)\qquad(v\in X).
$$
Wedging again with $v$ gives $\Psi(A(v)v)=0$. Injection on $\Lambda^2X$ implies $A(v)v=0$. Hence $A$ preserves every line. In a basis, $A(e_i)=\lambda_i e_i$, and preservation of the line through $e_i+e_j$ gives $\lambda_i=\lambda_j$. Thus $A=\lambda I$.

It follows that $(\gamma-\lambda\Psi)X=0$, and (3), with $3<18$, gives $\gamma=\lambda\Psi$. Conversely, $T\Psi=0$ because $\Psi^2=0$ and both $\Psi,\sigma$ are odd. This proves (6).

The cubic injection is a separate nonempty coefficient open. It may be imposed by intersecting (P) with the generic cubic concentration open; it need not hold at any specially displayed product witness.

## The top length-three map is exact

Choose $(\Psi,\sigma)$ simultaneously satisfying (P), generic cubic concentration on $X$, and
$$
\sigma:\Lambda^5X\hookrightarrow\Lambda^{12}X.
\tag{7}
$$
The last condition follows from the accepted generic injection theorem at $(q,p,N)=(7,5,18)$, since $18=7+2\cdot5+1$. It is a nonempty open in the septic coefficient space. Cubic concentration is a nonempty open in the cubic coefficient space. Their inverse images intersect the nonempty product open in the full irreducible pair space.

At dimension eighteen the cubic window is $[8,10]$. The accepted cubic theorem therefore gives
$$
\Psi:\Lambda^2X\hookrightarrow\Lambda^5X,
\qquad
\ker(\Psi:\Lambda^7X\to\Lambda^{10}X)=\Psi\Lambda^4X.
\tag{8}
$$

Set $\rho=0$. The offset-seven map on $R_3=\mathbb C[t]/(t^3)$ is
$$
M_0:\Lambda^7X\oplus t\Lambda^5X\oplus t^2\Lambda^3X
\longrightarrow
\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X,
$$
$$
M_0(\alpha,\beta,\gamma)
=(\sigma\alpha,\ \sigma\beta,\ \Psi\alpha+\sigma\gamma).
\tag{9}
$$

If (9) vanishes, multiplying its last row on the left by $\Psi$ gives $T\gamma=0$. Equation (6) gives $\gamma=c\Psi$. Since $\sigma\Psi=-\Psi\sigma$, the last row becomes
$$
\Psi(\alpha-c\sigma)=0.
$$
By (8), $\alpha=c\sigma+\Psi a$ for some $a\in\Lambda^4X$. The first row becomes
$$
\sigma\alpha=\sigma\Psi a=-Ta=0.
$$
Condition (P) gives $a=\Psi v$ for some $v\in X$, so $\Psi a=0$ and $\alpha=c\sigma$. The middle row and (7) give $\beta=0$. Conversely, $(\sigma,0,\Psi)$ is killed by (9). Hence
$$
\boxed{\ker M_0=\mathbb C(\sigma,0,\Psi).}
\tag{10}
$$

This is exactly the incoming image of the scalar:
$$
\delta(1)=\sigma+t^2\Psi
\quad\text{for}\quad
\delta=\sigma+t^2\Psi.
$$
Thus the cohomology at offset seven is zero. The shadow lemma, with $D=7$ and $\dim X=18$, also makes this same differential injective at every lower offset.

For arbitrary actual $(\sigma,\rho,\Psi)$, the odd differential
$$
\delta=\sigma+t\rho+t^2\Psi
$$
has square zero. Its degree-zero image is the line spanned by $(\sigma,\rho,\Psi)$ whenever this vector is nonzero. The conditions
$$
\delta(1)\ne0,\qquad
\dim\ker(\delta:M_7\to M_{14})=1
\tag{11}
$$
therefore give exactness at degree seven. They form an open condition in the full triple space: the universal nonzero boundary bounds the rank by $\dim M_7-1$, and equality is a maximal-rank open on the locus $\delta(1)\ne0$. The witness (9) makes this open nonempty. For every triple in it, the same shadow lemma supplies all lower-offset injections.

## Complete physical assembly

Choose a strong septic $D$ on $V^{23}$ of depth two for one quadratic $L$, as supplied by the accepted depth assembly. Its possible homogeneous strings, with bottom $a$ and length $r$, are
$$
(a,r)=(9,3),(10,3),(10,2),(11,2),(11,1),(12,1).
\tag{12}
$$
The exact one-operator model identifies the cohomology of (2) with the direct sum of the shifted complexes
$$
R_r\otimes\Lambda X,\qquad
\delta=\sigma+t\rho+t^2\Psi,\qquad |t|=2.
\tag{13}
$$
On each old string, the tensor sign is the common scalar $(-1)^a$, since every old degree has parity $a$. Removing it gives the literal left-wedge formulas used above.

To obtain the lower endpoint seventeen, remove every physical degree at most sixteen. The largest required offsets, determined by the smallest starts for each length, are

| Length | Smallest start | Largest offset | Needed condition |
| --- | --- | --- | --- |
| $1$ | $11$ | $5$ | $\sigma:\Lambda^5X\hookrightarrow\Lambda^{12}X$ |
| $2$ | $10$ | $6$ | The injection (Q) |
| $3$ | $9$ | $7$ | Exactness (11), with one incoming scalar |

The first row is offset five, not four. Its nonempty injectivity open is (7). The second row has a nonempty injectivity open by (Q); $\Psi$ is arbitrary there. The third row has a nonempty exactness open by the proof from (P). All are opens in the same irreducible coefficient space
$$
\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$
Their finite intersection is nonempty. Separate witness choices are not imposed simultaneously.

For lengths one and two, top injection propagates to lower offsets by right wedging. For length three, use the shadow lemma to obtain lower injection from the boundary-exact top map. Thus every physical degree below sixteen has zero cohomology: an incoming source would lie in degree at most eight, below every old bottom nine.

At physical degree sixteen the only possible incoming source is degree nine. By (12), this consists precisely of the scalar bottoms of the strings with $(a,r)=(9,3)$. On each such string, its offset-seven kernel is exactly the image of that scalar by (11). Every other string at physical degree sixteen has a lower offset or length at most two and has injective outgoing map. The direct sum therefore also has zero cohomology in degree sixteen.

The exact graded model transfers these vanishings to the actual exterior coefficient (2). Perfect exterior duality on dimension 41 removes degrees at least twenty-five. The remaining support is
$$
[17,24]
=\left[\frac{41-7}{2},\frac{41+7}{2}\right],
$$
proving the conditional GCW statement.

The finitely many cohomology vanishings are open in the full septic coefficient space, so the actual witness supplies a nonempty full coefficient open. The accepted fixed GCW-to-RC implication gives the prescribed RC multiplicities in the nonzero-index residues, with the permitted zero-index endpoint treatment. No strongness of the resulting form is inferred.

## Exact meaning of the remaining length-two condition

On the nonempty open where $\sigma:\Lambda^4X\to\Lambda^{11}X$ is injective, (Q) is equivalent to the existence of a quintic inducing an injection
$$
\boxed{\rho:H_\sigma^6\hookrightarrow H_\sigma^{11}.}
\tag{14}
$$

Indeed $H_\sigma^6=\operatorname{Ann}^6(\sigma)$ because degree six has no incoming boundary. The first row of $T_2=0$ makes $\alpha$ such a cycle. Multiplication by the odd quintic sends it to another $\sigma$-cycle, since $\sigma\rho=-\rho\sigma$. Its degree-eleven class vanishes exactly when
$$
\rho\alpha\in\sigma\Lambda^4X,
$$
which is the second equation of $T_2=0$ for some $\beta$. That $\beta$ is unique by degree-four injectivity. Thus the two kernels identify.

The degree-eleven target is the actual cohomology
$$
H_\sigma^{11}
=\ker(\sigma:\Lambda^{11}X\to\Lambda^{18}X)
\big/\sigma\Lambda^4X.
$$
The outgoing map is retained; the target is not replaced by the full quotient of $\Lambda^{11}X$. This source does not prove (14), infer it from the solved sixteen-variable case, or duplicate its assigned separate investigation.

## Dependency and scope

The exact model, strong old pair, and full genericity conventions are those already bound in the [reviewed dimension-39 assembly](septic-sixteen-auxiliary-extension.md). Their relevant fixed versions are

| Source | SHA-256 |
| --- | --- |
| msg/nonic-seed-bridge.md | fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81 |
| msg/nonic-seed-bridge-review.md | 077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800 |
| msg/odd-q-eight-auxiliary-extension.md | 917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4 |
| msg/septic-sixteen-auxiliary-extension.md | ca1bbe51ca81d774ea70cb90ef31e9e3e02f7be71071c1fc3938ae079018946d |
| msg/septic-sixteen-auxiliary-extension-review.md | 210066019cbf1291e773481982a39825b4da444e4bfbf1e7079f9f7d58e00351 |
| input/upstream/work/exterior-product-density-rank-stratum-injectivity.md | 69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079 |
| Its exterior-product-density-compressed-independent-review.md | 1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b |
| input/upstream/output/cubic-concentration-all-dimensions.tex | b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c |
| input/conjectures.baseline.tex | 774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365 |

All these premises were read in the preceding work of this agent and are imported through their completed reviews. Conditions (P) and (Q) are explicit additional hypotheses, not consequences attributed to those sources. The product author is separately preparing an actual eighteen-variable certificate; no unreviewed coefficient or rank is used to remove a hypothesis here.

The new proved result is the conditional criterion, the boundary shadow lemma, and the complete length-three argument. Establishing (P) and (Q) on their required actual coefficient spaces, then completing a fresh source-bound assembly review, is necessary before promoting a new septic dimension 41.

