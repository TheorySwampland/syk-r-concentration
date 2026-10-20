# A forced line class and its primary annihilator

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. This note treats the actual first even seed

\[
n=3q+1,\qquad p=q+1,\qquad q\ge3\text{ odd}.
\]

On a nonempty open in the full coefficient space, there is always a nonzero class in \(H_\beta^{q+1}\) represented by a form with a linear factor. Its primary coefficient-action rank has a large, explicit defect beyond the universal contraction directions. Consequently the proposed shortcut that every nonzero class has primary rank at least \(m_0-1\) is false at every odd interaction order, not only those with a critical parity defect.

A separate image calculation shows that the primary planes supplied solely by this forced linear factor form a proper closed subset of the primary-plane parameter space. Thus the class is an obstruction to the overly strong pointwise hypothesis, but does not force failure of a generic independent primary pair.

The unit [entry](../ENTRY.md) was read in full. The accepted RC theorem through \(3q+2\) supplies the seed's lower gap. No exterior matrix calculation or independent review of existing proofs was performed.

## Result

Put

\[
M_1=\binom{3q+1}{q-1},\qquad
m_0=M_1-(3q+1),\qquad
a_q=\binom{3q}{q-2}.
\tag{1}
\]

For \(\beta\) in one nonempty full-coefficient open, there is a nonzero class \(a\in H_\beta^{q+1}\) such that the actual primary and secondary evaluation ranks satisfy

\[
\boxed{\qquad
\sigma_1(a)\le m_0-a_q,\qquad
\sigma_2(a)\le a_q.
\qquad}
\tag{2}
\]

Here \(\sigma_1\) uses coefficients in \(\Lambda^{q-1}V\), \(\sigma_2\) uses coefficients in \(\Lambda^{q-2}V\), and \(V=\mathbb C^{3q+1}\). Their targets are \(H_\beta^{2q}\) and \(H_\beta^{2q-1}\), respectively. The primary map has already been quotiented by all \(n\) contraction directions; those directions are not counted twice in (2).

Since \(a_q\ge9\), the assertion

\[
\sigma_1(a)\ge m_0-1
\quad\text{for every nonzero }a\in H_\beta^{q+1}
\]

is impossible on that open.

| \(q\) | \(n\) | \(m_0\) | Forced primary rank defect \(a_q\) | Primary rank upper bound for the constructed class |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 22 | 74591 | 20349 | 54242 |
| 9 | 28 | 3108077 | 888030 | 2220047 |
| 11 | 34 | 131128106 | 38567100 | 92561006 |

This does not bound the primary rank of every class from above. It constructs a nonempty low-rank locus that the [independent-plane criterion](uniform-wall-rank-locus.md#independent-primary-plane) must genuinely handle.

## Two distinct generic conditions

We first impose two all-line conditions. They have different purposes and are proved separately.

### Quotient concision

For every line \(L\subset V\), require that

\[
\bar\beta_L=\beta\bmod L\in\Lambda^q(V/L)
\]

be concise: its contraction map \((V/L)^*\to\Lambda^{q-1}(V/L)\) is injective.

For a fixed line \(L\) and a hyperplane \(\bar U\subset V/L\), the condition that \(\bar\beta_L\) be supported in \(\bar U\) has codimension

\[
\binom{n-2}{q-1}
\]

in the full coefficient space. Indeed, after choosing \(V=L\oplus U\oplus\langle z\rangle\), the allowed coefficient space has dimension

\[
\binom{n-2}{q}+\binom{n-1}{q-1},
\]

whereas the full space has dimension \(\binom nq\). The flag parameter \((L,\bar U)\) has dimension \(2n-3=6q-1\). Therefore its incidence image is proper because

\[
\binom{3q-1}{q-1}>6q-1.
\tag{3}
\]

The parameter flag variety is projective, so the bad image is closed. This proves a nonempty open on which every line quotient is concise. It also forces \(\beta\) itself to be concise: if \(\beta\) were supported on a hyperplane, quotienting by a line in that hyperplane would violate the condition.

### Degree-one wedge injection

Separately, require for every line \(L\) that

\[
\bar\beta_L:\Lambda^1(V/L)\longrightarrow\Lambda^{q+1}(V/L)
\quad\text{be injective}.
\tag{4}
\]

Failure means that \(\bar\beta_L\) has a linear factor \(u\). Equivalently, \(\beta\) becomes zero on the quotient by the two-plane spanned by \(L\) and a lift of \(u\). For a fixed two-plane \(P\subset V\), this has codimension \(\binom{n-2}{q}\). The two-plane Grassmannian has dimension \(2n-4=6q-2\), and

\[
\binom{3q-1}{q}>6q-2.
\tag{5}
\]

Thus another projective incidence gives a nonempty open where (4) holds for every line.

For both inequalities, the relevant binomial coefficient is at least \(\binom{3q-1}{2}\), which already exceeds \(6q-1\) for \(q\ge3\). The two opens can be intersected with the accepted seed's lower-gap open.

Concision alone was not used to infer (4). A concise odd form can have a linear factor. Quotient concision will separate primary annihilator directions from contractions; condition (4) will ensure that critical quotient classes remain nonboundaries in the original complex.

## Injection of the critical quotient class

Fix a line \(L=\mathbb C v\), choose a complement \(W\), and write

\[
\beta=\bar\beta+v\gamma,\qquad
\bar\beta\in\Lambda^qW,\quad
\gamma\in\Lambda^{q-1}W.
\]

There is a natural map

\[
L\otimes H_{\bar\beta}^q(W)
\longrightarrow H_\beta^{q+1}(V),
\qquad
v\otimes[\eta]\longmapsto[v\eta].
\tag{6}
\]

If \(\bar\beta\eta=0\), then \(\beta(v\eta)=0\). Changing \(\eta\) by a multiple of \(\bar\beta\) changes \(v\eta\) by a \(\beta\)-boundary, so the map is well-defined.

It is injective under (4). If \(v\eta=\beta w\), write \(w=t v+w_0\) with \(w_0\in W\). The component without \(v\) gives \(\bar\beta w_0=0\), hence \(w_0=0\) by (4). The remaining component says that \(\eta\) is a scalar multiple of \(\bar\beta\). Thus a nonzero critical cohomology class gives an actual nonboundary class in the original degree \(q+1\).

This proof concerns the incoming space \(\beta V\) itself. It does not replace that space by a freely chosen quotient or assume that a quotient cycle automatically survives.

## A critical quotient exists at some line

Write

\[
M=\binom{3q}{q}.
\]

The critical multiplication pairing on \(\Lambda^q(V/L)\) is

\[
(u,w)\longmapsto \bar\beta_L\,u\,w
\in\det(V/L).
\tag{7}
\]

It is alternating because \(q\) is odd, and \(\bar\beta_L\) is a nonzero vector in its radical.

If \(M\) is even, the radical has even dimension and hence dimension at least two. Therefore

\[
H_{\bar\beta_L}^q\ne0
\]

for every line \(L\). This includes \(q=7\) and \(q=11\).

If \(M\) is odd, parity alone permits the radical to equal \(\mathbb C\bar\beta_L\). A bundle argument still forces a line where it is larger.

On \(\mathbb P(V)\), let \(Q\) be the universal quotient bundle of rank \(3q\). The fixed coefficient \(\beta\) gives a nowhere-zero section of \(\mathcal E=\Lambda^q Q\), by (4). Its span is a trivial line subbundle. Put

\[
\mathcal F=\mathcal E/\mathcal O.
\]

The pairing (7) descends to an alternating pairing on the even-rank bundle \(\mathcal F\), with values in \(\det Q\). Its Pfaffian is a section of

\[
\det(\mathcal F)^*\otimes(\det Q)^{(M-1)/2}.
\tag{8}
\]

The determinant of an exterior power gives

\[
\det(\Lambda^q Q)
=(\det Q)^{\binom{3q-1}{q-1}}
=(\det Q)^{M/3}.
\]

The quotient by the trivial line does not change this determinant. Since \(\det Q\) is \(\mathcal O(1)\) up to a fixed one-dimensional factor, the line bundle in (8) is

\[
\mathcal O\!\left(\frac{M-3}{6}\right).
\tag{9}
\]

The degree is a positive integer: \(M\) is an odd multiple of three and \(M>3\). Every section of this positive-degree line bundle vanishes somewhere over \(\mathbb C\), unless it vanishes identically, in which case every line is a zero. At a zero, the alternating pairing on \(\mathcal F\) has radical dimension at least two. Hence

\[
\dim H_{\bar\beta_L}^q\ge2
\tag{10}
\]

at some line \(L\).

The weight in (9) agrees with the inherited [critical Pfaffian invariant](../../syk-r-charge-concentration/msg/critical-pfaffian-invariant.md). The new application is to the moving quotient bundle over the physical line space; no nonvanishing of the universal critical invariant is assumed. If the section is not identically zero, its zero scheme is a hypersurface of degree \((M-3)/6\), equal to \(500\) at \(q=5\) and \(781137\) at \(q=9\). If it is identically zero, the required quotient class exists on every line instead.

Together with (6), this proves the existence of a nonzero line-divisible class in \(H_\beta^{q+1}\) for every odd \(q\ge3\) on the chosen common open.

## Primary and secondary rank defect

For the line \(L\) just obtained, define

\[
T_L=L\wedge\Lambda^{q-2}(V/L)
\subset\Lambda^{q-1}V.
\]

It has dimension \(a_q\), and every coefficient in \(T_L\) annihilates the representative \(v\eta\) literally. The universal contraction space

\[
J_\beta=\{\iota_\xi\beta:\xi\in V^*\}
\]

also annihilates its cohomology class.

These spaces have zero intersection on the quotient-concise open:

\[
J_\beta\cap T_L=0.
\tag{11}
\]

Indeed, suppose \(\iota_\xi\beta=vD\). Applying \(\iota_\xi\) again gives

\[
0=\xi(v)D-v\,\iota_\xi D.
\]

If \(\xi(v)\ne0\), this forces \(D\) to be divisible by \(v\), hence \(\iota_\xi\beta=0\); concision of \(\beta\) then gives \(\xi=0\). If \(\xi(v)=0\), the covector descends to \(V/L\), where the original equation gives \(\iota_{\bar\xi}\bar\beta_L=0\). Quotient concision again gives \(\xi=0\).

Thus the kernel of primary evaluation contains the direct sum \(J_\beta\oplus T_L\), of dimension \(n+a_q\), proving

\[
\sigma_1(a)\le M_1-n-a_q=m_0-a_q.
\]

Similarly, the secondary kernel contains

\[
L\wedge\Lambda^{q-3}(V/L).
\]

Its codimension in \(\Lambda^{q-2}V\) is

\[
\binom{3q+1}{q-2}-\binom{3q}{q-3}
=\binom{3q}{q-2}=a_q.
\]

This proves the secondary bound in (2).

The low-rank locus

\[
\Sigma_{m_0-a_q,\ a_q}
\]

is therefore nonempty on a common full-coefficient open. In particular the independent-primary-plane refinement cannot be justified by declaring all its tested loci empty.

## A partial image bound

The forced line factor does not itself make the bad primary planes dominant.

Choose a complement \(\mathcal A_0\) to \(J_\beta\). By (11), the images \(\bar T_L\subset\mathcal A_0\) have constant dimension \(a_q\). They form a vector subbundle over \(\mathbb P(V)\). Consider only primary planes lying entirely in one of these forced annihilator subspaces:

\[
\mathcal Z
=\bigcup_{L\in\mathbb P(V)}
\operatorname{Gr}(2,\bar T_L)
\subset\operatorname{Gr}(2,\mathcal A_0).
\]

The relative Grassmannian over the projective line space is projective, so its image \(\mathcal Z\) is closed. Its dimension is at most

\[
(n-1)+2(a_q-2).
\]

The full primary-plane Grassmannian has dimension \(2(m_0-2)\). Therefore

\[
\begin{aligned}
\operatorname{codim}\mathcal Z
&\ge2(m_0-a_q)-(n-1)\\
&=2\binom{3q}{q-1}-3(3q+1)+1\\
&>0.
\end{aligned}
\tag{12}
\]

The last inequality follows already from \(\binom{3q}{q-1}\ge\binom{3q}{2}\). Thus a generic independent primary pair modulo contractions avoids every plane arising solely from a common linear factor.

Equation (12) is an actual coefficient-image bound, independent of the unknown critical cohomology dimensions. Its scope is limited: the full annihilator of a line-divisible class can be larger than \(J_\beta+T_L\). A plane outside \(\mathcal Z\) may still annihilate that class through additional cohomological relations. Neither their dimensions nor their image in the primary-plane Grassmannian is bounded here.

## Sharpened target

The first even seed contains unavoidable nonboundary classes with substantial primary evaluation defects. Thus a uniform full-rank or defect-one hypothesis is unavailable even before attempting the first missing even dimension.

The forced defects alone occupy a proper set of primary planes by (12). The useful next target is to control the additional annihilator directions of these classes, together with the classes having no line-divisible representative, and to determine which resulting components dominate the primary-plane parameter space. The present result gives no new RC parameter and no bound sufficient for the full independent-plane criterion.
