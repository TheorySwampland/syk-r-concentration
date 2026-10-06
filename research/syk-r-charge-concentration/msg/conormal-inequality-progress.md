# Conormal inequality progress

Date: 2026-10-06. This route studies the actual exterior spaces in [the conormal reduction](kernel-incidence.md):

\[
L=\operatorname{Ann}^{q}(\alpha),\qquad
R=\operatorname{Ann}^{q-1}(\alpha),\qquad
T=\operatorname{Ann}^{q+1}(\alpha),\qquad
Q=L^2+RT
\]

for \(\dim V=3q\). Products mean linear spans of literal exterior products. No codimension estimates are added under an unproved transversality assumption.

## Outcome

The unrestricted inequality \(\dim Q\geq\dim L\), if asserted for every odd \(q\geq3\) and every lower-irregular \(\alpha\), is false. Two exact cubic examples distinguish the hypotheses that a useful corrected statement must retain.

* One has \(\dim L=22\), \(\dim Q=21\), and every \(B\in L\) has the same nonzero quadratic annihilator. It is unreachable from a lower-regular \(B\).
* Another has \(\dim L=30\), \(\dim Q=28\), and \(L\) contains a lower-regular \(B\). Nevertheless every \(B\in L\) has middle rank at most \(76\), below the globally maximal cubic rank \(80\).
* The already accepted actual lower-bad member of a globally maximal-rank, lower-regular cubic kernel satisfies \(\dim L=\dim Q=46\).

Thus lower regularity somewhere in \(L\) alone does not rescue the inequality. Global middle-rank reachability remains essential in the surviving formulation. These cubic examples do not decide the unrestricted \(q\geq5\) assertion, and no counterexample to the criterion on globally maximal-rank, lower-regular reachable strata has been obtained.

The symplectic factor family suggested by the root satisfies the inequality strictly and can be calculated uniformly, but it too is unreachable from a lower-regular \(B\).

## First exact failure

On \(V=\mathbb C^9\), put

\[
\alpha=e_{123}+e_{145}+e_{267}+e_{189}+e_{289}.
\tag{1}
\]

The characteristic-zero calculation in [the cubic counterexample note](conormal-counterexample.md), with its [rational certificate](conormal-cubic-certificate.py) and [retained output](conormal-cubic-certificate.json), gives

\[
(\dim R,\dim L,\dim T,\dim L^2,\dim Q)
=(1,22,91,13,21).
\tag{2}
\]

Moreover

\[
R=\mathbb C e_{12},\qquad L\,e_{12}=0.
\tag{3}
\]

Consequently no \(B\in L\) is lower regular. This excludes the entire \(\operatorname{GL}(V)\)-orbit, not merely the displayed representative.

The example has a simple pencil form. Write the variables as \(x,y,z\) and three two-dimensional blocks with volume forms \(A,B,D\). Then (1) is

\[
xyz+x(A+D)+y(B+D).
\]

The fresh review derives its dimensions by that multigrading rather than relying only on a second execution of the same elimination.

## Lower regularity alone is insufficient

The second exact form is

\[
\alpha_1=
2e_{478}-2e_{167}-2e_{157}-2e_{125}
+2e_{123}+e_{236}.
\tag{4}
\]

Its dimensions are

\[
(\dim R,\dim L,\dim T,\dim Q)=(1,30,91,28),
\qquad R=\mathbb C e_{27}.
\tag{5}
\]

Its annihilator contains the explicit form

\[
B=
2e_{123}-2e_{125}+2e_{145}-2e_{157}
+e_{236}+e_{247}+e_{456}+2e_{478}.
\tag{6}
\]

The literal product \(B\alpha_1\) is zero, and a retained \(36\times36\) minor of \(B:\Lambda^2V\to\Lambda^5V\) has determinant \(2^{28}\). Thus \(B\) is lower regular. The full witness and row index certificate are in [the independent product calculation](conormal-product-independent-check.md).

This disproves both proposed repairs

\[
\dim Q<\dim L
\Longrightarrow
\text{every }B\in L\text{ is lower irregular}
\]

and

\[
\dim Q<\dim L
\Longrightarrow
\text{some fixed nonzero lower form annihilates every }B\in L.
\]

The second implication would imply the first, since a lower annihilator can be extended to degree \(q-1\).

However, (4) uses only the first eight coordinates. Put \(H=\langle e_1,\ldots,e_8\rangle\). The exact calculation gives \(\operatorname{Ann}^2_H(\alpha_1)=\mathbb C e_{27}\), so every \(B'\in L\) has the form

\[
B'=\gamma+t e_9e_{27},\qquad\gamma\in\Lambda^3H.
\]

In the alternating middle pairing on

\[
\Lambda^3V=\Lambda^3H\oplus e_9\Lambda^2H,
\]

the first diagonal block is multiplication by \(t e_{27}\), of rank at most \(\binom63=20\), and the second diagonal block is zero. The two off-diagonal blocks together have rank at most \(2\binom82=56\). Therefore

\[
\operatorname{rank}(B':\Lambda^3V\to\Lambda^6V)\leq76<80.
\tag{7}
\]

The global value \(80\) is an already accepted cubic source result and was not recomputed. Thus (4) is unreachable from the joint globally maximal-rank and lower-regular open set.

The fresh structural review identifies (4) with the same pencil family after deleting the \(xyz\) term. This explains the increase of \(L\) by an eight-dimensional three-block tensor component and gives an independent route to the product dimensions.

## Actually reachable control

Retain the previously accepted lower-bad cubic

\[
\alpha_0=-e_{125}-e_{279}+e_{567}
\]

from [the kernel-leaf test](kernel-leaf-regularity-test.md). That source already supplies a globally maximal-rank, lower-regular form annihilating \(\alpha_0\). Only the new annihilator-product calculation was performed here; neither accepted rank certificate was replayed.

The exact result is

\[
(\dim R,\dim L,\dim T,\dim L^2,\dim Q)
=(9,46,99,46,46).
\tag{8}
\]

Hence the conormal inequality holds with equality at this actual reachable point. Its six-variable support admits a three-plus-three multigrading: it is a form with one factor from one three-dimensional block and two factors from the other. That normal form gives a separate analytic check of (8).

This single example supports retaining global maximal-rank reachability in the question. It is not evidence sufficient to prove the conditional assertion uniformly.

## Symplectic factor family

For odd \(q=2k+1\), write

\[
V=\langle v\rangle\oplus W,\qquad
\dim W=6k+2,\qquad
\alpha=v\omega^k,
\]

where \(\omega\) is a nondegenerate two-form on \(W\). The independently checked [factor-family proof](conormal-factor-family.md) gives

\[
\begin{aligned}
L&=v\Lambda^{2k}W,\\
R&=v\Lambda^{2k-1}W,\\
T&=v\Lambda^{2k+1}W\oplus P^{2k+2}W.
\end{aligned}
\]

Here \(P^{2k+2}W\) is the primitive symplectic component. Although \(L^2=0\), the additional term is large:

\[
\dim RT
=\binom{6k+2}{2k+1}-(6k+2)
=2\dim L-(3q-1)
>\dim L.
\tag{9}
\]

The product does not fill its target. Its precise description is

\[
P^{2k+2}W\cdot\Lambda^{2k-1}W
=
\ker\bigl(\omega^k:\Lambda^{4k+1}W\to\Lambda^{6k+1}W\bigr).
\]

The proof also supplies an elementary monomial lower bound sufficient for the inequality without invoking irreducibility of symplectic representations.

Every \(B\in L\) is divisible by \(v\), so this family is unreachable from lower-regular \(B\). It nevertheless confirms that the \(RT\) term repairs a genuine failure of using \(L^2\) alone.

## Hyperplane reachability filter

The structural exclusion in (7) has a general form. Suppose \(\alpha\in\Lambda^qH\), where \(V=H\oplus\mathbb Cz\), \(\dim H=3q-1\). Every \(B\in\operatorname{Ann}^q_V(\alpha)\) decomposes as

\[
B=\gamma+z\eta,\qquad
\gamma\in\operatorname{Ann}^q_H(\alpha),\quad
\eta\in\operatorname{Ann}^{q-1}_H(\alpha).
\]

The middle pairing decomposes into a block on \(\Lambda^qH\) induced by \(\eta\), a zero block on \(z\Lambda^{q-1}H\), and two rectangular off-diagonal blocks. Thus

\[
\operatorname{rank}m_B^q
\leq
2\binom{3q-1}{q-1}
+
\operatorname{rank}\bigl(\eta:\Lambda^qH\to\Lambda^{2q-1}H\bigr).
\tag{10}
\]

If every possible nonzero \(\eta\) is decomposable, its displayed rank is \(\binom{2q}{q}\). A separately established global middle-rank lower bound larger than the resulting right side excludes such \(\alpha\) from reachable strata. The global comparison must be supplied; (10) does not by itself establish it in all dimensions.

This is a rank bound on actual forms, not an addition of independent codimensions.

## Higher-degree pencil extension

The natural extension of the four-term cubic failure behaves differently above degree three. Write

\[
V=\langle x,y,z\rangle\oplus A\oplus B\oplus D,
\qquad \dim A=\dim B=\dim D=q-1,
\]

and let \(a,b,d\) be the block volume forms. For

\[
\alpha=x(a+d)+y(b+d)
\]

the [pencil-extension proof](conormal-pencil-extension.md) gives, for every odd \(q\geq5\),

\[
\dim Q-\dim L
\geq
\binom{2q}{q}-(8q^2-3q+4)>0.
\tag{11}
\]

Here the estimate comes from actual monomials: the monomial ideal annihilating each of the four terms separately has a degree-\(q\) square of codimension \(8q^2-3q+4\) in \(\Lambda^{2q}V\). Every other target monomial splits into two degree-\(q\) annihilating monomials. A nonzero coefficient of \(\alpha\) independently gives middle rank at least \(\binom{2q}{q}\), establishing (11).

An alternative check counts the omitted monomials through their complementary \(q\)-sets. They form the union of four closed radius-one balls in the graph of \(q\)-sets joined by one-element replacement, centered on the four monomial supports. For \(q\geq5\), the only overlap is between the two supports containing the same block \(D\); that intersection has exactly \(3q\) vertices. The resulting cardinality is \(4(1+2q^2)-3q\), agreeing with the direct occupancy count.

Thus this natural higher-degree pencil is not a source of counterexamples. The completed proof has passed contributor cross-checks and a fresh uninvolved [review](conormal-pencil-extension-review.md), which independently reconstructs the monomial criterion and both counts.

## Review and remaining statement

The cubic dimensions and unreachability distinctions passed the fresh [whole-source review](conormal-cubic-review.md), which supplies independent multigraded proofs and checked the lower-regular witness minor \(2^{28}\). The genuinely reachable control has a separate [analytic review](conormal-reachable-control-review.md), itself independently checked. Neither accepted rank certificate for the form witnessing that reachability was replayed. The factor-family calculation has passed its separate independent check.

The surviving target is still

\[
\dim(L^2+RT)\geq\dim L
\]

at a general point of every lower-irregular stratum actually reachable from a globally maximal-middle-rank, lower-regular \(B\). The examples exclude neither that statement nor its intended odd-\(q\geq5\) scope. No proof of the target or new RC parameter range is claimed.
