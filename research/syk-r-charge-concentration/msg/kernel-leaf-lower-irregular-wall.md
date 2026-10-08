# Lower irregularity and multiplicity on a reachable kernel wall

Date: 2026-10-07. Contributors: Lacia (`kernel_leaf_first_boundary` and `/root`). Status: completed contributor derivation submitted for whole-source review. The uniform factor-avoidance incidence received a focused independent check from `linear_u_refined_index`. These are constraints on actual exterior multiplication; they give no bound on the generic endpoint kernel dimension and no new RC range.

## Setup and imported result

Work over \(\mathbb C\), let \(q\ge3\) be odd, and let \(\dim V=3q\). Write \(E_s=\Lambda^sV\), \(W=E_q\), and \(\mu_\gamma(x)=\gamma x\) on \(W\). Let \(\Omega\subset W\) be the globally maximal-rank open for \(\mu_\gamma\), with constant kernel dimension \(k\). Initially assume only

\[
C\in\Omega,\qquad C:E_{q-1}\longrightarrow E_{2q-1}\text{ injective},
\qquad K=\operatorname{Ann}^q(C),\qquad U=W/K.
\]

The [commuting-operator theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md), with its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-independent-review.md), supplies

\[
K^2=0,\qquad C T_\beta[x]=\beta x\quad(\beta\in K),
\qquad \omega([x],[y])=\operatorname{top}(Cxy).
\]

Here \(\omega\) is symplectic, the \(T_\beta\) commute and are \(\omega\)-self-adjoint, and \(C:U\to CW\) is an isomorphism. For \(\alpha\in K\), put

\[
L=\operatorname{Ann}^q(\alpha),\quad R=\operatorname{Ann}^{q-1}(\alpha),
\quad E=\ker T_\alpha=L/K,\quad j=\dim E=\dim L-k.
\]

Thus \(j\) is the actual middle-rank drop, and it is even. Call \(\alpha\) lower-irregular when \(R\ne0\). Let \(U_0\subseteq U\) be the generalized zero eigenspace of \(T_\alpha\), and set \(m_0=\tfrac12\dim U_0\). This is the sum of all joint-primary blocks with character \(\lambda(\alpha)=0\); each such block is symplectic by the imported theorem, so \(U_0\) is symplectic and contains \(E\).

The square and multiplicity conclusions below require

\[
\dim L^2\le j+1. \tag{H}
\]

This is imported from [Small products at a general reachable critical rank jump](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products.md), with its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products-independent-review.md). Its precise available scope is a general image point of an irreducible component of

\[
\mathcal I_{\rm bad}=\{(C',\alpha):C'\in\Omega,\ C'\alpha=0,\ \alpha\notin\Omega\}
\longrightarrow W,\qquad (C',\alpha)\longmapsto\alpha.
\]

It is not asserted at every special point of a character hyperplane or every reachable rank-drop point. At such a general image point, our chosen \(C\in\Omega\cap L\) must also satisfy whichever lower-regularity or generic hypothesis is stated below.

## Rank estimate

For every nonzero \(\theta\in\Lambda^sV\) on an \(N\)-dimensional space and \(0\le t\le N-s\),

\[
\operatorname{rank}(\theta:\Lambda^tV\to\Lambda^{s+t}V)
\ge\binom{N-s}{t}. \tag{1}
\]

Choose a basis monomial \(e_S\) with nonzero coefficient in \(\theta\), where \(|S|=s\). Take the columns \(e_I\) indexed by the \(t\)-subsets of the complement of \(S\), and the corresponding rows \(e_{S\cup I}\). A nonzero entry in row \(S\cup I\) and column \(I'\) requires \(I'\subseteq S\cup I\). Since \(I'\) avoids \(S\) and has the same size as \(I\), this forces \(I'=I\). This square submatrix is diagonal, with nonzero diagonal entries equal up to sign to the coefficient of \(e_S\), proving (1).

## Uniform avoidance of many linear factors

Put \(M=\dim W\), \(B=\binom{2q}{q}\), and let \(F_a\subset E_{2q-1}\) consist of zero and the forms divisible by the volume of some \(a\)-dimensional subspace of \(V\), where \(1\le a\le2q-1\). It is a closed cone and

\[
\dim F_a\le D_a+1,\qquad
D_a=a(3q-a)+\binom{3q-a}{2q-1-a}-1. \tag{2}
\]

Indeed its projectivization is the image of the projective bundle over \(\operatorname{Gr}(a,V)\) with fiber \(\mathbf P(\Lambda^a A\otimes\Lambda^{2q-1-a}(V/A))\) over \(A\). Properness makes this image closed; its total dimension is the displayed \(D_a\). For a nonzero form \(\theta\), membership in \(F_a\) is equivalent to \(\dim\operatorname{Ann}^1(\theta)\ge a\): in a basis of an annihilating \(a\)-space, the equation \(v\theta=0\) for each basis vector forces every nonzero monomial of \(\theta\) to contain all those vectors.

For \(0\ne\eta\in E_{q-1}\), let \(r_\eta\) be the rank of \(\eta:W\to E_{2q-1}\). The accepted [density rank-stratum theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), with its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-betti-independent-review.md), bounds its projective exact-rank stratum by \(\lfloor\vartheta r_\eta\rfloor-1\), where

\[
\vartheta=\binom{3q}{q-1}\left[\binom{3q}{q}^{-1}+\binom{3q}{q+1}^{-1}\right]
=\frac{3q+1}{4q+2},\qquad
r_\eta\ge\binom{2q+1}{q},\qquad
(1-\vartheta)\binom{2q+1}{q}=\frac B2. \tag{3}
\]

The rank lower bound is (1). For fixed \([\eta]\), the inverse image of \(F_a\) under \(C\mapsto C\eta\) has dimension at most \(M-r_\eta+D_a+1\), by its linear kernel and (2). Summing with the projective stratum dimension gives

\[
\dim\{(C,[\eta]):r_\eta=r,\ C\eta\in F_a\}
\le M-(1-\vartheta)r+D_a\le M-\frac B2+D_a. \tag{4}
\]

The complete incidence in \(W\times\mathbf P(E_{q-1})\) is closed: the cone condition is homogeneous in \(\eta\). Its projection to \(W\) is closed because the second factor is projective. The finitely many ranks in (4) show that if \(D_a<B/2\), its complement is a nonempty Zariski-open set, with bad-locus codimension at least \(B/2-D_a\). On this one open, every \(\eta\ne0\) has \(C\eta\notin F_a\), including \(C\eta\ne0\), and therefore

\[
\dim V(C\eta)=3q-\dim\operatorname{Ann}^1(C\eta)\ge3q-a+1. \tag{5}
\]

For \(q\ge7\), take \(a=q+1\). The codimension lower bound is

\[
\frac B2-D_{q+1}=\frac1{q+1}\binom{2q}{q}-(q+1)(2q-1)+1>0. \tag{6}
\]

At \(q=7\) it is \(429-104+1=326\). The Catalan term \(\operatorname{Cat}_q=\binom{2q}{q}/(q+1)\) grows by \(2(2q+1)/(q+2)>2\), whereas \(P_q=(q+1)(2q-1)\) grows by less than two for \(q\ge3\), since \(2P_q-P_{q+1}=2q^2-3q-4>0\). Thus positivity persists for every integer \(q\ge7\). At \(q=5\), instead take \(a=7\); then \(D_7=56+28-1=83\), \(B/2=126\), and the codimension bound is \(43\).

Consequently, for each fixed odd \(q\ge5\), a nonempty open in the full coefficient space, fixed before \(\eta\) is chosen, satisfies

\[
\dim V(C\eta)\ge d\quad\text{for every }\eta\ne0,
\qquad d=\begin{cases}9,&q=5,\\2q,&q\ge7.\end{cases} \tag{7}
\]

This open also gives lower injectivity and intersects \(\Omega\). For a merely lower-regular \(C\), (1) always gives the weaker bound \(d=q+1\).

The image-avoidance assertion itself extends to every \(N\ge3q\), with a separate nonempty coefficient open for each \((N,q)\): retain \(a=q+1\) for \(q\ge7\), or \(a=7\) for \(q=5\), and set

\[
\vartheta_N=\binom N{q-1}\left[\binom Nq^{-1}+\binom N{2q-1}^{-1}\right],\quad
S_N=(1-\vartheta_N)\binom{N-q+1}{q},\quad
T_N=a(N-a)+\binom{N-a}{2q-1-a}.
\tag{7a}
\]

The same incidence has codimension at least \(S_N-T_N+1\). Both ratios in \(\vartheta_N\) strictly decrease with \(N\), so \(S_{N+1}/S_N\) exceeds \(R_N=(N-q+2)/(N-2q+2)\). Each positive summand of \(T_N\) grows by a smaller factor than \(R_N\): for \(a=q+1\), the binomial and linear factors are respectively \((N-q)/(N-2q+2)\) and \((N-q)/(N-q-1)\), with the latter comparison reducing to \((q-1)(N-q)-2>0\); for \(q=5,a=7\), they are \((N-6)/(N-8)\) and \((N-6)/(N-7)\), with the latter comparison reducing to \(4N-27>0\). At \(N=3q\), \(S_N-T_N>0\) by (6) without its final \(+1\), or by the quintic value \(126-84=42\). Induction therefore proves positivity for all \(N\ge3q\). Formula (5) becomes

\[
\dim V(C\eta)\ge
\begin{cases}N-6,&q=5,\\N-q,&\text{odd }q\ge7,\end{cases}
\quad\text{for every }\eta\ne0\text{ on one generic open.}
\tag{7b}
\]

Only this image-avoidance lemma is extended here; all kernel, symplectic, and wall conclusions below retain \(N=3q\).

## Rank-drop and square filter

If \(\alpha\in K\) is lower-irregular, choose \(0\ne\eta\in R\). Since \(\alpha\eta=0\), one has \(V\eta\subseteq L\) and \([V\eta]\subseteq E\). Multiplication by \(C:U\to CW\) identifies this image with \(C(V\eta)=-V(C\eta)\). Thus

\[
\dim[V\eta]=\dim V(C\eta)\ge d,\qquad
\boxed{j\ge2\lceil d/2\rceil.} \tag{8}
\]

The rounding uses evenness of the actual middle-rank drop. This holds for every lower-irregular \(\alpha\in K\); (H) is unnecessary. It gives \(j\ge q+1\) for every lower-regular \(C\), and strengthens to \(j\ge10\) at \(q=5\) and \(j\ge2q\) at odd \(q\ge7\) on the generic open just constructed.

Under (H), one additionally has

\[
\boxed{j<\binom{q+2}{2}-1\quad\Longrightarrow\quad R^2=0.} \tag{9}
\]

Indeed, even degree of \(\eta\in R\) gives \((v\eta)(w\eta)=vw\eta^2\), so \(\Lambda^2V\,\eta^2\subseteq L^2\). If \(\eta^2\ne0\), (1) with \(s=2q-2,t=2\) gives

\[
\binom{q+2}{2}\le\dim(\Lambda^2V\,\eta^2)\le\dim L^2\le j+1. \tag{10}
\]

Thus the strict inequality in (9) forces \(\eta^2=0\) for every \(\eta\in R\). Since \(q-1\) is even and the characteristic is zero, polarization gives \((\eta+\xi)^2=2\eta\xi=0\) for all \(\eta,\xi\in R\), proving (9).

## Multiplicity and nilpotent filter

Assume (H) and \(R\ne0\). For each of the preceding choices of \(d\),

\[
\boxed{m_0\ge d.}\qquad
\boxed{\text{If zero is a semisimple eigenvalue of }T_\alpha,\text{ then }j\ge2d.} \tag{11}
\]

Choose \(0\ne\eta\in R\). If \(C\eta^2=0\), then \(\omega([v\eta],[w\eta])=\operatorname{top}(Cvw\eta^2)=0\). Hence \([V\eta]\) is isotropic in the symplectic space \(U_0\), and its dimension is at least \(d\); therefore \(m_0\ge d\). If \(C\eta^2\ne0\), then \(\eta^2\ne0\), and (10) yields

\[
2m_0\ge j\ge\binom{q+2}{2}-1=\frac{q(q+3)}2\ge2d. \tag{12}
\]

The last inequality holds for \(d=q+1\) at every \(q\ge3\), for \(d=9\) at \(q=5\) since \(20\ge18\), and for \(d=2q\) at \(q\ge7\) since \(q(q+3)/2\ge4q\) for \(q\ge5\). This proves the first assertion in (11) without any semisimplicity assumption. If zero is semisimple, \(E=U_0\), so \(j=2m_0\), proving the second.

For interpretation on a leaf, write its joint-primary decomposition as \(U=\bigoplus_iU_i\), with distinct characters \(\lambda_i\) normalized by \(\lambda_i(C)=1\), and \(\dim U_i=2m_i\). The imported theorem gives the normalized Pfaffian \(\prod_i\lambda_i^{m_i}\). Away from intersections with other character hyperplanes, a point of \(\lambda_i=0\) has \(U_0=U_i\), so \(m_0=m_i\) is precisely that wall's Pfaffian multiplicity. Thus (11) constrains a lower-irregular wall at points satisfying (H), in particular at its general reachable points when that imported hypothesis applies. At intersections, the pointwise conclusion concerns the sum of the zero-character multiplicities.

These general wall points are available for one common generic \(C\). Indeed the imported theorem makes \(\mathcal I_{\rm bad}\) pure of dimension \(M+k-1\), and every fiber over \(\Omega\) is a union of hyperplanes of dimension \(k-1\). The dimension-of-fibers inequality therefore forces every irreducible component to dominate \(\Omega\). On each component, the failure of the open subset where (H) is supplied lies in a proper closed subset of dimension at most \(M+k-2\). After shrinking \(\Omega\), its fibers have dimension at most \(k-2\). Intersecting the finitely many resulting opens with the image-avoidance open ensures that (H) holds at a general point of every leaf wall. This does not extend (H) to special lower-irregular points inside a wall.

| Hypothesis on \(C\) | Every lower-irregular \(\alpha\in K\): \(j\ge\) | Additionally (H): \(m_0\ge\) | Additionally (H) and semisimple zero: \(j\ge\) |
| --- | ---: | ---: | ---: |
| Globally maximal rank and lower injectivity, odd \(q\ge3\) | \(q+1\) | \(q+1\) | \(2q+2\) |
| The full-coefficient generic open above, \(q=5\) | \(10\) | \(9\) | \(18\) |
| The full-coefficient generic open above, odd \(q\ge7\) | \(2q\) | \(2q\) | \(4q\) |

In particular, under (H), a lower-irregular point with \(j<2d\) necessarily has a nonzero nilpotent part of \(T_\alpha\) on a zero-character primary block. The basic case is \(q+1\le j<2q+2\); the stronger generic cases are \(10\le j<18\) at \(q=5\) and \(2q\le j<4q\) at odd \(q\ge7\). Here zero is semisimple exactly when \(\ker T_\alpha\cap\operatorname{im}T_\alpha=0\), equivalently \(T_\alpha|_{U_0}=0\); no diagonalizability of the other operators or primary blocks is assumed.

Semisimplicity cannot be supplied automatically: the accepted [actual nilpotent cubic example](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md), with its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-nilpotent-and-generic-nonclosure-independent-review.md), has nonzero nilpotent kernel operators at a globally maximal-rank point; [the leaf-regularity test](kernel-leaf-regularity-test.md) also verifies lower injectivity for that same \(C\). This special example does not decide generic semisimplicity. The filters above leave large or nilpotent lower-irregular walls possible, and do not prove whole-leaf lower regularity, bound \(k\), or settle \(N=3q+1\).
