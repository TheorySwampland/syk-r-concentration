# A four-quadratic reduction for the strong-quintic25 extension

Date: 2026-10-06. Status: analytic companion, frozen for joint fresh review. This note proves a necessary physical port condition and an exact smaller alternating-form reduction. It does not construct strong25, establish the required small corank, or prove a new RC dimension. All ranks below follow from exact complexes and exterior duality; no numerical matrix or trial is used.

## Input

Work over a field of characteristic zero. Let \(V\) have dimension \(21\), let \(D\in\Lambda^5V\) be an actual strong quintic, and write

\[
U_i=H_D^{9+i},\qquad (\dim U_0,\dim U_1,\dim U_2,\dim U_3)=(a,b,b,a),
\qquad (a,b)=(171875,278125).
\]

Here \(H_D^j=\ker(D:\Lambda^jV\to\Lambda^{j+5}V)/D\Lambda^{j-5}V\), with all incoming boundaries retained. Assume that an actual quadratic \(L\in\Lambda^2V\) injects \(U_0\to U_2\), as in the accepted strong21 input. By Poincare duality, \(L:U_1\to U_3\) is onto. Set

\[
R=\ker(L:U_1\to U_3),\qquad \dim R=b-a=106250.
\]

The companion [strong-quintic25 progress](strong-quintic25-progress.md) studies \(F=D+x_1x_2x_3L\) on \(24\) variables and a further one-variable extension \(F+wA\), where

\[
A=\sum_i x_iP_i+\sum_{i<j}x_ix_jQ_{ij}+x_1x_2x_3v,
\qquad
P_i\in\Lambda^3V,\quad Q_{ij}\in\Lambda^2V,\quad v\in V.
\]

Its exact degree-ten pairing acts on \(R\oplus(U_0\otimes\langle x_1,x_2,x_3\rangle)\), of dimension \(621875\). The \(R\)-diagonal block is the restriction of

\[
g_v(r,s)=\operatorname{top}_V(vrs),
\]

and the three quadratic cross blocks pair \(r\in R\) and \(u\in U_0\) by \(\operatorname{top}_V(Q_i r u)\), up to harmless auxiliary orientation signs. Here \(Q_1,Q_2,Q_3\) denote the three \(Q_{ij}\). The cubic blocks act only on \(U_0\otimes\langle x_1,x_2,x_3\rangle\).

The present note identifies a forced subspace of \(\operatorname{rad}(g_v|_R)\), proves the resulting necessary four-quadratic condition, and reduces the first quadratic's kernel to an explicit \(33895\)-dimensional alternating form.

## Hyperplane profile

Fix \(v\ne0\), choose \(V=W\oplus\mathbf Cv\), and write

\[
D=B+vT,\qquad B\in\Lambda^5W,\quad T\in\Lambda^4W,\quad \dim W=20.
\]

The cohomology of \(D\) is the cone of multiplication by \(T\) on \(H_B\). A homogeneous Jordan string of \(T\), starting in degree \(p\) and of length \(\ell\), contributes two cone classes in degrees \(p+1\) and \(p+4(\ell-1)\). Both must lie in the strong21 interval \([9,12]\). Consequently:

* A length-one string occurs only in degree \(9\), \(10\), or \(11\).
* A length-two string starts in degree \(8\) and ends in degree \(12\).
* No longer string occurs.

Thus \(H_B\) is supported in degrees \(8\) through \(12\), and \(T:H_B^8\to H_B^{12}\) is an isomorphism. Each residue modulo five contains exactly one possible nonzero cohomology degree, so the Euler characteristics of the true degree-five complexes give

| Degree | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(\dim H_B^j\) | 47500 | 124375 | 153750 | 124375 | 47500 |

For example,

\[
\dim H_B^9=\binom{20}{9}-\binom{20}{4}-\binom{20}{14}+\binom{20}{19}=124375.
\]

This holds for every nonzero \(v\) and every strong \(D\), rather than only for a generic hyperplane. It is also the cone calculation in the accepted [hyperplane Jordan audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-hyperplane-jordan-audit.md).

Put \(E=H_B^9\). The cone provides a canonical surjection

\[
\pi:U_0\longrightarrow E,
\qquad
\dim\ker\pi=47500,
\]

and an injection

\[
j:E\longrightarrow U_1,\qquad [\gamma]\longmapsto[v\gamma].
\]

They satisfy \(j\pi=\mu_v|_{U_0}\). Multiplication by \(v\) on \(U_1\) has rank \(153750\), coming from the degree-ten singleton strings, and

\[
\ker(v:U_1\to U_2)=j(E)=vU_0.
\]

By Poincare duality this is exactly the radical of \(g_v\) on \(U_1\).

## Necessary quadratic condition

For an actual quadratic \(Q\) on \(V\), let \(\bar Q\) be its image on \(W=V/\mathbf Cv\). The induced pairing on \(E\) is

\[
q_Q(\gamma,\alpha)=\operatorname{top}_W(\bar Q\gamma\alpha).
\]

It is alternating because \(\gamma\) and \(\alpha\) have odd degree nine. The expression is independent of representatives: changing either cycle by a \(B\)-boundary gives zero after moving \(B\) onto the other cycle. Under Poincare duality it represents \(\bar Q:E\to H_B^{11}=E^*\).

For \(r=j(\gamma)=[v\gamma]\) and any \(u\in U_0\) with \(\pi u=\alpha\), the actual cross pairing is

\[
\operatorname{top}_V(Qru)=\pm\operatorname{top}_W(\bar Q\gamma\alpha).
\]

The global sign depends only on the chosen volume convention. Since \(\pi\) is onto, the corresponding cross covector vanishes if and only if \(\bar Q\gamma=0\) in \(H_B^{11}\). In particular,

\[
R\cap vU_0=j\ker(\bar L:E\to E^*).
\]

The space \(E\) has odd dimension \(124375\), so every alternating \(q_L\) has a nonzero odd-dimensional kernel. Therefore \(R\cap vU_0\ne0\), and it lies in \(\operatorname{rad}(g_v|_R)\).

If a nonzero \(\gamma\in E\) is killed by \(\bar L,\bar Q_1,\bar Q_2,\bar Q_3\), then \((j\gamma,0)\) is in the radical of the entire \(621875\)-dimensional extension pairing, regardless of the three cubics. A necessary condition for that pairing to be nonsingular is consequently

\[
E\longrightarrow(E^*)^4,
\qquad
\gamma\longmapsto(\bar L\gamma,\bar Q_1\gamma,\bar Q_2\gamma,\bar Q_3\gamma)
\quad\text{injective}.
\]

In particular, every member with zero quadratic cross blocks fails. This includes \(Q_i=0\) and \(Q_i\in\mathbf CL\). When \(v=0\), the same failure with zero cross blocks is immediate from \(R\ne0\).

This condition is only necessary. The radical of \(g_v|_R\) can be larger than \(R\cap\operatorname{rad}g_v\), and removing the displayed kernel does not establish nonsingularity of the remaining cubic and quadratic pairing.

## Exact alternating reduction

Now assume that \(\bar L\) is symplectic on \(W\), and denote it by \(\ell\). Symplectic Lefschetz gives an actual isomorphism

\[
\ell:\Lambda^9W\xrightarrow{\sim}\Lambda^{11}W.
\]

Let \(\ell^{-1}\) mean this middle-degree inverse only. Define

\[
M=\frac{\Lambda^6W}{B\Lambda^1W+\ell\Lambda^4W}.
\]

The denominator sum is direct. Indeed, if \(\ell\gamma=B\eta\), with \(\gamma\in\Lambda^4W\) and \(\eta\in W\), then \(\ell B\gamma=0\). Middle-degree invertibility gives \(B\gamma=0\); since \(H_B^4=0\) and there is no incoming degree-four boundary, \(\gamma=0\). Likewise \(H_B^1=0\) gives \(\eta=0\). Thus

\[
\dim M=\binom{20}{6}-\binom{20}{1}-\binom{20}{4}=33895.
\]

Define

\[
\tau_\ell([\beta],[\delta])
=\operatorname{top}_W\bigl((\ell^{-1}(B\beta))B\delta\bigr).
\]

This is an actual alternating form on \(M\). To check alternation, put \(\alpha=\ell^{-1}(B\beta)\) and \(\alpha'=\ell^{-1}(B\delta)\). Then \(\tau_\ell(\beta,\delta)=\operatorname{top}_W(\alpha\ell\alpha')\), which changes sign on swapping the two degree-nine forms. A term \(\beta=B\eta\) is killed by \(B^2=0\). For \(\beta=\ell\gamma\), the inverse gives \(\ell^{-1}B\beta=B\gamma\), and its pairing with \(B\delta\) again vanishes by \(B^2=0\). Alternation gives descent in the second argument as well.

Perfect duality between \(\Lambda^{14}W\) and \(\Lambda^6W\) shows that

\[
[\beta]\in\operatorname{rad}\tau_\ell
\quad\Longleftrightarrow\quad
B\ell^{-1}(B\beta)=0.
\]

There is therefore a well-defined map

\[
\operatorname{rad}\tau_\ell
\longrightarrow
\ker(\ell:H_B^9\to H_B^{11}),
\qquad
[\beta]\longmapsto[\ell^{-1}(B\beta)].
\]

It is onto: a cycle \(\alpha\) whose \(\ell\)-multiple is a boundary satisfies \(\ell\alpha=B\beta\) for some \(\beta\in\Lambda^6W\). It is one-to-one: if \(\ell^{-1}(B\beta)=B\gamma\), then \(B(\beta-\ell\gamma)=0\); since \(H_B^6=0\), this means \(\beta-\ell\gamma\in B\Lambda^1W\). Thus

\[
\boxed{\operatorname{rad}\tau_\ell\cong\ker(\ell:H_B^9\to H_B^{11}).}
\]

In particular, the exact corank of the quadratic port equals the corank of this \(33895\)-dimensional alternating form. It is odd and at most \(33895\), so every such symplectic port has rank at least \(124375-33895=90480\).

For fixed nonzero \(v\), symplecticity of \(\bar L\) and bottom injectivity of \(L\) are simultaneous nonempty open conditions on \(\Lambda^2V\), whenever the latter is known attainable for the fixed \(D\). Thus imposing the symplectic hypothesis loses no existence opportunity at this preliminary choice of \(L\). It does not assert that every previously fixed bottom-injective \(L\) has symplectic image on every quotient.

## Generic small-corank target

This paragraph requires a generic moving strong \(D\), in the nonempty coefficient open established in [uniform quotient avoidance](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic21-uniform-quotient-avoidance-rank-fourteen.md) and its [complete fresh review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic21-uniform-quotient-avoidance-rank-fourteen-fresh-review.md). That source proves, simultaneously for every nonzero \(h\in H_D^j\), \(j=9,10,11\),

\[
\dim(Vh)\ge25-j.
\]

For nonzero \(r\in U_1=H_D^{10}\), choose \(z\in V\) with \(zr\ne0\). The vector products of this degree-eleven class span at least \(14\) dimensions. They are quadratic products of \(r\), so

\[
\operatorname{rank}\bigl[\Lambda^2V\to U_3,\ Q\mapsto Qr\bigr]\ge14.
\]

For \(r=j\gamma\), this evaluation is exactly the quotient quadratic evaluation on \(\gamma\in E\); coefficients containing \(v\) vanish. Thus the same rank bound applies using actual \(\bar Q\in\Lambda^2W\).

Suppose, in addition, that the particular symplectic \(\ell\) above satisfies \(\operatorname{corank}\tau_\ell\le41\). On the fixed space \(K=\ker\ell\), each nonzero point imposes at least \(14\) independent linear conditions on a quadratic coefficient. For three independent quadratic coefficients, the zero-incidence over \(\mathbf P(K)\) has coefficient codimension at least \(42\), greater than \(\dim\mathbf P(K)\). Its projection is closed because \(\mathbf P(K)\) is projective. Hence a nonempty open of actual triples \((\bar Q_1,\bar Q_2,\bar Q_3)\) jointly injects \(K\), proving the necessary four-quadratic injection in this conditional situation.

The threshold could be written \(\operatorname{corank}\tau_\ell\le42\); odd parity makes it equivalent to \(\le41\). No such bound is proved here. Even a successful four-quadratic tuple would leave the remaining symmetric extension pairing to be proved nonsingular. The exact reduction identifies these unresolved tasks without replacing any exterior-multiplication block by an arbitrary matrix.

## Provenance

The author derived the radical and extension comparison with the parent investigation. A contributing subagent derived the hyperplane profile and the \(33895\)-dimensional alternating reduction; a further analytic component check confirmed its dimension, descent, and kernel isomorphism. These are contributor checks, not a fresh independent review of this complete source. The parent will request joint fresh review with the main progress note. Earlier sources, input material, and aggregate files are unchanged.
