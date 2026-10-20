# Nonic concentration at dimension 32

Date: 2026-10-20. Status: new research result, awaiting independent review. This note combines the restored finite certificates with the accepted coefficient-action and extension arguments. It does not claim a review of their complete dependency chain or a solution of universal RC.

## Theorem

For a Zariski-generic nine-form \(C\) on \(\mathbb C^{32}\),

\[
H_C^j=0\qquad\text{unless }12\le j\le20.
\]

Thus the R-charge concentration proposition holds at \((q,N)=(9,32)\).

## Restored wall bound

Let \(W=\mathbb C^{31}\). The [complete mixed-family certificate](nonic-mixed-global-closure.md) binds all 18 normalizer orbits, covering all 1024 characters of the coupled rank-ten grading. The accepted bounds are

\[
h^{11}_{(01,b=0)}\le131,\qquad
h^{11}_{(0O,b=0)}\le1,
\]

with respective weights two and twelve. Every other orbit has \(h^{11}=0\). Consequently, on a nonempty open of the selected physical coefficient family,

\[
h_\beta^{11}\le2(131)+12(1)=274.
\tag{1}
\]

The weighted source dimension, rank lower bound, incoming dimension and raw kernel bound are

\[
\begin{aligned}
\dim\Lambda^{11}W&=84\,672\,315,\\
\operatorname{rank}(\beta:\Lambda^{11}W\to\Lambda^{20}W)&\ge84\,671\,576,\\
\operatorname{rank}(\beta:\Lambda^2W\to\Lambda^{11}W)&=465,\\
\dim\ker(\beta:\Lambda^{11}W\to\Lambda^{20}W)&\le739.
\end{aligned}
\tag{2}
\]

The certificate uses actual exterior multiplication, complete factor identities, physical kernels, and the required first- or second-order forms. In particular, the corrected old-101 kernel has dimension 744; the invalid historical value 714 and its false minor play no role in (1)–(2). The [live ledger](nonic-mixed-restored-ledger.json) and its 18 linked aggregates record the accepted evidence.

Each finite-field witness proves that the corresponding physical rank polynomial is nonzero in characteristic zero. The existing whole-family transports place these nonempty rank opens in one irreducible coefficient family. Their finite intersection with the incoming-injection open is nonempty. This does not require the different saved witnesses to use one unchanged coefficient tuple, or a common point over the original finite field.

The family witness therefore supplies a nonempty rank open in the full space \(\Lambda^9W\). Intersecting it with the accepted full-coefficient incoming and lower-gap opens gives (1), (2), and

\[
H_\beta^j=0\qquad(j<11)
\tag{3}
\]

simultaneously for a suitable full-coefficient generic \(\beta\).

## One-variable extension

The [unified correction theorem](unified-correction-route.md), specialized to

\[
(q,t,p,n,r)=(9,2,11,31,3),
\]

gives primary coefficient-action rank at least

\[
\binom{15}{3}=455
\]

for every nonzero class in \(H_\beta^{11}\), on a full-coefficient open chosen before the class. The inherited RC result on 30 variables supplies the theorem's lower-gap premise. This open intersects the wall-rank open from (2).

Fix such a \(\beta\), and write \(h=\dim H_\beta^{11}\le274\). For a nonzero class \([a]\), the actual linear map

\[
\Lambda^8W\longrightarrow H_\beta^{19},
\qquad \gamma\longmapsto[\gamma a]
\]

has rank at least 455. The projective incidence of classes killed by \(\gamma\) has dimension at most

\[
\dim\Lambda^8W+(h-1)-455
<\dim\Lambda^8W.
\]

Hence generic actual \(\gamma\) kills no nonzero class. If \(h=0\), this conclusion is immediate. No independent matrix entries are substituted for the exterior coefficient action.

For

\[
C=\beta+x\gamma\in\Lambda^9(W\oplus\mathbb Cx),
\]

the accepted one-variable cone identifies \(H_C^{11}\) with the kernel of this action, because \(H_\beta^{10}=0\). Thus \(H_C^{11}=0\). Equation (3) and the same cone give \(H_C^j=0\) for \(j<11\). Exterior duality on 32 variables gives vanishing for \(j\ge21\). This proves the stated support interval. Semicontinuity promotes the constructed coefficient to a nonempty full-coefficient open on 32 variables.

## Scope

The sufficient nonic raw threshold was 919; the restored bound 739 meets it. The [coverage consequence](nonic-gap-propagation.md) adds only the new parameter \(N=32\): nonic RC is now established for \(9\le N\le33\) and \(N=35,37,39,41,43\). The first uncovered nonic dimension is 34.

The next degree-twelve wall remains a new problem. A sufficient subsequent raw-kernel target on 33 variables is 5561, while a spectator extension of an RC coefficient on 32 variables retains \(96\,763\,896\) degree-twelve classes. No automatic all-nonic or universal theorem follows from this result.
