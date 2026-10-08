# Lower normal map on a critical kernel

Date: 2026-10-08. Author: Lacia, /root/generic_rc_independent_reset, with the lower-normal argument and actual counterexample supplied and checked by /root/generic_rc_independent_reset/three_hole_geometry and its contributors. Status: complete contributor handoff; whole-source contributor readback PASS. No generic conormal inequality or new RC case is claimed. No rank scan, certificate replay, aggregate edit, or commit is used.

The new deduction bounds the nilpotent intersection required for failure of an actual lower normal map. An explicit product in an already reviewed cubic kernel also disproves a tempting divisibility inference. Finally, the square-zero kernel identity prevents direct application of the new common-volume universality premise to the kernel tuple itself.

## Setup

Work over $\mathbb C$. Let $q\ge3$ be odd, $\dim V=3q$, $E_i=\Lambda^iV$, and $W=E_q$. Assume that $B\in W$ has globally maximal middle multiplication rank and that $B:E_{q-1}\to E_{2q-1}$ is injective. Put

\[
K=\operatorname{Ann}^q(B),\qquad U=W/K.
\]

The accepted [critical operator theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md) supplies the actual identities

\[
K^2=0,\qquad BS_\beta[x]=\beta x,\qquad S_B=1
\quad(\beta\in K).
\tag{1}
\]

The operators $S_\beta$ commute and are self-adjoint for the symplectic form $\omega([x],[y])=\operatorname{top}(Bxy)$ on $U$. Multiplication by $B$ identifies $U$ with $BW$. These are archived premises, not new claims of this note.

Fix $0\ne\alpha\in K$, and write

\[
L=\operatorname{Ann}^q(\alpha),\qquad
R=\operatorname{Ann}^{q-1}(\alpha),\qquad
T=\operatorname{Ann}^{q+1}(\alpha),\qquad
E=\ker S_\alpha=L/K.
\]

Define

\[
n_\alpha=\dim(\ker S_\alpha\cap\operatorname{im}S_\alpha),\qquad
N_B=\{\rho\in R:B\rho\in\alpha E_{q-1}\}.
\tag{2}
\]

Thus $N_B$ is precisely the kernel of the coefficient direction $B$ in the lower normal map

\[
R\longrightarrow E_{2q-1}/\alpha E_{q-1},\qquad
\rho\longmapsto B\rho\bmod\alpha E_{q-1}.
\tag{3}
\]

This quotient is the actual cokernel of multiplication by $\alpha$ in degree $q-1$.

## Actual product identity

Commutativity in (1) makes every $S_\beta$ preserve $E$. Consequently

\[
KL=BL,\qquad
BL\cap\alpha W
\ \simeq\ \ker S_\alpha\cap\operatorname{im}S_\alpha.
\tag{4}
\]

Indeed $\beta l=BS_\beta[l]$ belongs to $BL$ for $\beta\in K,l\in L$, and the reverse inclusion follows from $B\in K$. Under $B:U\to BW$, the two subspaces $BL$ and $\alpha W$ correspond to $\ker S_\alpha$ and $\operatorname{im}S_\alpha$, proving the second assertion.

For $\rho\in R$, one has $V\rho\subseteq L$. Hence (4) gives $V(KR)\subseteq BL$. The actual boundary intersection is

\[
(KR)\cap(BE_{q-1})=BR.
\tag{5}
\]

To prove the nontrivial inclusion, write $y=B\sigma\in KR$. For every $v\in V$, $B(v\sigma)=-vy\in BL$. Since the kernel of $B:W\to E_{2q}$ is $K\subseteq L$, this implies $v\sigma\in L$. Thus $v(\alpha\sigma)=0$ for every $v$. A form of degree $2q-1<3q$ killed by every vector is zero, so $\sigma\in R$.

In particular, $KR/BR$ injects into the vector socle of the actual cohomology $H_B^{2q-1}$: its representatives are $B$-cycles and their vector multiples are $B$-boundaries. This is an identity retaining the boundary image, not a bound on that socle's dimension.

## Lower normal constraint

**Proposition.** If $N_B\ne0$, then

\[
n_\alpha\ge q+1.
\tag{6}
\]

More generally, suppose an independently established bound

\[
\dim V(B\rho)\ge d\qquad(0\ne\rho\in E_{q-1})
\tag{7}
\]

holds for this same $B$. Then $N_B\ne0$ implies $n_\alpha\ge2\lceil d/2\rceil$. Thus (3) is injective whenever $n_\alpha<2\lceil d/2\rceil$.

For $0\ne\rho\in N_B$, lower injectivity gives $y=B\rho\ne0$. It lies in both $KR$ and $\alpha E_{q-1}$, so

\[
Vy\subseteq BL\cap\alpha W.
\tag{8}
\]

The right side has dimension $n_\alpha$ by (4). Every nonzero $(2q-1)$-form on a $3q$-dimensional space has vector shadow dimension at least $q+1$: choose one nonzero support coefficient and the $q+1$ complementary vector columns and corresponding support-union rows. Their submatrix is diagonal with nonzero entries. This proves (6), and (7) gives $n_\alpha\ge d$.

The rounding is justified independently. Self-adjointness gives $E^\perp=\operatorname{im}S_\alpha$, so $E\cap\operatorname{im}S_\alpha$ is the radical of the alternating form restricted to $E$. Also $\dim E$ is even, since $\omega(S_\alpha-,-)$ is alternating and $U$ has even dimension. Thus $n_\alpha$ is even.

The accepted [uniform shadow theorem](kernel-leaf-lower-irregular-wall.md), equation (7), supplies (7) simultaneously for every nonzero $\rho$, on one nonempty full-coefficient open for each fixed odd $q\ge5$. Intersect that open with the globally maximal middle-rank open. Its precise values give:

| Hypothesis on the same $B$ | Accepted shadow bound $d$ | Necessary $n_\alpha$ if $N_B\ne0$ |
| --- | ---: | ---: |
| Globally maximal middle rank and lower injection, odd $q\ge3$ | $q+1$ | $q+1$ |
| Additionally in the accepted uniform shadow open, $q=5$ | $9$ | $10$ |
| Additionally in that open, odd $q\ge7$ | $2q$ | $2q$ |

The stronger rows do not follow from lower injectivity alone. No small-product hypothesis on $L^2$, general-wall assumption, or generic semisimplicity is used.

A further consequence of (8) is

\[
\ker S_\alpha\cap\operatorname{im}S_\alpha=0
\quad\Longrightarrow\quad
KR\cap\alpha E_{q-1}=0.
\tag{9}
\]

For any $y$ in the latter intersection, (8) still holds, so $Vy=0$ and $y=0$. The hypothesis means exactly that zero is a semisimple eigenvalue. It need not hold on the whole maximal-rank locus.

## Actual divisibility failure

Use the already reviewed [nilpotent cubic](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md) and its [lower-regularity verification](kernel-leaf-regularity-test.md):

\[
\begin{aligned}
B={}&e_{123}+e_{456}+e_{178}+e_{249}
     +e_{367}+e_{258}+e_{169}+e_{359},\\
\alpha={}&-e_{125}-e_{279}+e_{567},\\
\beta={}&-3e_{126}+e_{137}+e_{145}-2e_{235}
          -e_{479}-e_{569}+e_{578}.
\end{aligned}
\]

The imported results give globally maximal middle rank $80$, lower rank $36$, and $\alpha,\beta\in K$. Those certificates were not replayed. For $\rho=e_{27}$, direct exterior multiplication gives

\[
\alpha\rho=0,\qquad
y:=\beta\rho=e_{12457}-e_{25679}
          =\alpha(e_{47}+e_{29}).
\tag{10}
\]

Thus $y\in KR\cap\alpha E_2$ and $Vy\subseteq BL$ by (4). Nevertheless $y\notin BE_2$: none of the displayed support triples of $B$ is contained in $\{1,2,4,5,7\}$, so every product $B\sigma$ has zero coefficient on $e_{12457}$, whereas $y$ has coefficient one.

This disproves $Vy\subseteq BL\Rightarrow y\in BE_{q-1}$ even for the correlated actual products $y\in KR$. It exhibits a nonzero vector-socle class in $H_B^5$. Because $y\in\alpha E_2$, it annihilates $T$ under top pairing and does not itself furnish a new conormal direction. This is a cubic counterexample to that inference, not a generic failure; it does not settle an assertion restricted to $q\ge5$.

## Strength restriction and limit

For independent $\beta,\gamma\in K$, no common linear quotient can send them to nonzero volumes on two disjoint $q$-dimensional blocks: (1) gives $\beta\gamma=0$, while the target volumes have nonzero product. The same obstruction applies to disjoint nonzero sums of volume blocks in two separate colors.

Consequently the accepted [collective universality proposition](exterior-collective-strength-universality.md) implies

\[
\operatorname{cstr}(\beta,\gamma)\le C(q,2,2q).
\tag{11}
\]

Indeed collective strength greater than that threshold would realize the forbidden pair by one common map. This is an ineffective upper bound on the strength of an actual kernel pair. It gives no upper bound on either individual member's strength and does not rule out universality for a different derived tuple.

The desired conormal estimate is still

\[
\dim(L^2+RT)\ge\dim L,
\quad\text{equivalently}\quad
\dim\bigl((L^2+RT)/BL\bigr)\ge\dim K.
\]

The lower-normal constraint controls a particular map (3); it does not supply this many independent product directions. The actual socle in (5) can be large, and neither the common-quotient obstruction nor the counterexample makes the reachable lower-irregular incidence dominant. The first universal boundary remains unresolved.
