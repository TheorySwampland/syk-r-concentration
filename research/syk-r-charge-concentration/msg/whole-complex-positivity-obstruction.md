# Whole-complex positivity obstruction

Date: 2026-10-06. This note records an analytic obstruction to a simultaneous positive model for the universal odd exterior complex. The Markdown style skill is applied. No numerical rank computation or certificate replay is used.

## Result

Let $V=\mathbb R^N$, let $q\geq1$ be odd, and suppose $N\geq2q$. There are no coefficient-independent real bases of $\Lambda^0V$, $\Lambda^qV$, and $\Lambda^{2q}V$ in which both maps

$$
\Lambda^0V\xrightarrow{\,d_0(C)\,}\Lambda^qV
\xrightarrow{\,d_q(C)\,}\Lambda^{2q}V,
\qquad d_p(C)(u)=C\wedge u,
$$

are entrywise nonnegative for every $C$ in a nonempty Euclidean-open subset of the full coefficient space $\Lambda^qV$.

The bases may be arbitrary invertible real changes of basis, rather than just sign changes or permutations. The obstruction therefore rules out a fixed simultaneous subtraction-free path model of the entire universal complex on any full-dimensional real-open coefficient set. It does not rule out a model for a single map or minor, or a model after a coefficient-dependent boundary quotient.

This is independent of the local determinant cancellation in [symmetric-chain sign](symmetric-chain-sign.md) and [uniform color weight](uniform-color-weight.md): the proof uses only the first two differentials and $d_qd_0=0$. It proves no new RC parameter case and gives no additional rank deficit.

## Nonnegative chain lemma

Let $A$ and $B$ be finite entrywise nonnegative real matrices with compatible dimensions and $BA=0$. For every intermediate index $j$, either row $j$ of $A$ is zero or column $j$ of $B$ is zero.

Indeed, if $A_{jk}>0$ and $B_{ij}>0$, then

$$
(BA)_{ik}=\sum_\ell B_{i\ell}A_{\ell k}
\geq B_{ij}A_{jk}>0,
$$

which is impossible. Conversely, the stated row-or-column condition makes every summand of $BA$ vanish. Thus a nonnegative complex has no intermediate basis vertex carrying both a nonzero incoming edge and a nonzero outgoing edge.

In particular, if $A$ has one column and every entry of that column is strictly positive, then $B=0$.

## Proof of the obstruction

Suppose fixed bases and a nonempty Euclidean-open set $O\subseteq\Lambda^qV$ satisfy the claimed simultaneous nonnegativity. Write the chosen basis of $\Lambda^0V$ as $\{a\}$, where $a\in\mathbb R\setminus\{0\}$, and the fixed basis of $\Lambda^qV$ as $\{b_1,\ldots,b_M\}$, where $M=\binom Nq$. The column representing $d_0(C)$ is the coordinate vector of $aC$ in this basis.

Each coordinate of this column is a nonzero linear functional of $C$, and the $M$ coordinate functionals are linearly independent. A finite union of their zero hyperplanes cannot contain $O$. Choose $C\in O$ outside that union. Every coordinate of $d_0(C)$ is then strictly positive, since all are nonnegative on $O$ and none vanishes at this point. In particular, $C\neq0$.

Because $q$ is odd and the field has characteristic zero,

$$
C\wedge C=(-1)^{q^2}C\wedge C=-C\wedge C,
\qquad C\wedge C=0.
$$

Consequently $d_q(C)d_0(C)=0$. The nonnegative chain lemma forces the entire matrix of $d_q(C)$ to vanish.

This contradicts $N\geq2q$ and $C\neq0$. To see this directly, expand $C$ in an exterior coordinate basis and choose a $q$-set $I$ whose coefficient $c_I$ is nonzero. Choose a disjoint $q$-set $J$, which is possible because $N\geq2q$. The coefficient of $e_{I\cup J}$ in $C\wedge e_J$ is $\pm c_I$: among terms disjoint from $J$, the only support whose union with $J$ is $I\cup J$ is $I$ itself. Hence $d_q(C)(e_J)\neq0$.

This proves the assertion for arbitrary fixed real bases.

## Consequence for a path model

A directed path transfer matrix whose entries are finite sums of products of nonnegative edge weights is entrywise nonnegative. Therefore two such matrices cannot simultaneously represent $d_0(C)$ and $d_q(C)$ in fixed bases on a full-dimensional real-open set when $N\geq2q$. The intermediate basis must be the same in both matrices so that their composition represents the complex.

The argument applies whenever the proposed model retains these two maps. In particular, if “strictly below the midpoint” means $p<(N-q)/2$ for the map $d_p$, then both $p=0$ and $p=q$ belong to that range whenever $N>3q$. Thus deleting only midpoint maps does not remove the obstruction in the first-boundary range $N>3q$.

The following possibilities remain outside the theorem:

* A positive model of one selected map or minor, without a simultaneous model of the adjacent differential.
* A specialization confined to a proper lower-dimensional coefficient family.
* A signed path model or a determinant expansion that uses cancellation.
* Bases or quotient coordinates depending on $C$.

The theorem alone decides none of these possibilities.

## Coefficient-dependent quotient

For a fixed $C$, every finite real complex admits bases adapted to its boundaries, homology representatives, and preimages of boundaries. In those bases each differential has only $0$ and $1$ entries. Thus the obstruction concerns a common choice of bases over an open coefficient family, not the existence of a nonnegative normal form at one coefficient vector.

For the first nontrivial map, the compulsory boundary is the moving line $\mathbb RC\subseteq\Lambda^qV$. A fixed linear quotient map

$$
\pi:\Lambda^qV\longrightarrow Q
$$

that satisfies $\pi(C)=0$ for every $C$ in a nonempty Euclidean-open set must be zero: its kernel would contain an open set and hence the entire vector space. In particular, a fixed quotient cannot remove exactly this universal moving boundary line.

A legitimate quotient chart is nevertheless available. Fix a nonzero linear functional $\ell$ on $\Lambda^qV$ and put $H=\ker\ell$. On the chart $\ell(C)\neq0$,

$$
\Lambda^qV=\mathbb RC\oplus H,
\qquad
P_C(v)=v-\frac{\ell(v)}{\ell(C)}C
$$

identifies $\Lambda^qV/\mathbb RC$ with $H$. The projection $P_C$ depends rationally on $C$, even though the complement $H$ is fixed. Since $d_q(C)C=0$, the induced quotient differential is represented by the restriction $d_q(C)|_H$ under this identification.

Removing the incoming boundary in this way removes the hypothesis used by the nonnegative chain argument. A positive quotient model is therefore not excluded by this note; it would still need a separate construction and proof.
