# Exterior shadow bound and its limitation

Date: 2026-10-20. Status: direct shadow bound, explicit exterior-algebra construction, and method limitation, awaiting independent review. This note concerns the coupled-cubic candidate's evaluation space
\[
U_\alpha=\operatorname{span}(a_1\alpha,\ldots,a_4\alpha)
\subseteq\Lambda^{15}\mathbb C^{35},
\qquad
\operatorname{rank}(\mathrm{ev}_\alpha)
=\dim(U_\alpha\wedge\Lambda^8\mathbb C^{35}).
\]
The spaces constructed below are abstract test spaces. They are not claimed to occur as \(U_\alpha\) for the candidate.

## Result

For a \(t\)-dimensional subspace \(U\subseteq\Lambda^{15}\mathbb C^{35}\) containing a nonsimple form, the following lower bounds hold. The last column gives explicit \(t\)-dimensional spaces containing no nonzero decomposable form, with the indicated exact growth:

| \(t\) | Proved lower bound | Explicit nonsimple-space example |
| ---: | ---: | ---: |
| 2 | 233376 | 291720 |
| 3 | 277134 | 335478 |
| 4 | 301444 | 405548 |

Consequently, a uniform lower bound using only \(t\), the ambient dimensions, and the absence of decomposable elements cannot exceed the corresponding number in the last column. In particular those hypotheses alone cannot provide a million-dimensional evaluation-rank bound. The statement is an upper restriction on a possible universal lower-bound theorem; it is not an upper bound for the actual coupled-cubic evaluation.

## A projection bound

If \(U\subseteq\Lambda^kV\) has dimension \(t\), a general quotient of \(V\) of dimension \(k+t-1\) preserves the dimension of \(U\), provided that quotient dimension does not exceed \(\dim V\). To prove this, take generic coordinates and the degree-\(k\) part of the exterior generic initial ideal of \((U)\). It has exactly \(t\) monomials and is strongly stable. A monomial whose largest index is \(j\) has \(j-k\) distinct predecessors obtained by lowering that index, so \(j-k+1\le t\). All pivot monomials therefore lie in the first \(k+t-1\) variables, and projecting to those variables retains their nonzero pivot minor. The required strong stability is recalled in [Nagel–Römer–Vinai, Section 2](https://arxiv.org/html/math/0512521#S2).

If \(U\) contains a fixed nonsimple form, a nonempty open of quotients of dimension \(k+2\) retains its nonsimplicity, by the projection argument in the [individual nonsimple-form bound](coupled-cubic-singleton-stratum.md). This open intersects the dimension-preserving quotient open whenever \(t\le3\).

Choose such a quotient \(W\), with \(\dim W=k+2\). Scaling its kernel to zero degenerates \(U\) to its injective image \(U_0\subseteq\Lambda^kW\). Top-wedge duality identifies \(U_0\) with a \(t\)-dimensional space of two-forms on \(W^*\). Its multiplication-image dimensions in degrees \(0,1,2\) are \(t,s,1\), where \(s\) is the common support dimension of those two-forms. The retained nonsimple member gives \(s\ge4\). Spectator decomposition and semicontinuity imply, for \(t=2,3\),
\[
\dim(U\wedge\Lambda^pV)
\ge
t\binom{n-k-2}{p}
+4\binom{n-k-2}{p-1}
+\binom{n-k-2}{p-2}.
\tag{1}
\]
Substituting \(n=35,k=15,p=8\) gives \(233376\) and \(277134\).

For \(t=4\), project instead to dimension \(k+3\), retaining injectivity and a nonsimple member. A three-dimensional subspace containing that member has first shadow at least seven by (1). The individual nonsimple-form estimate gives second shadow at least five, and the top shadow has dimension one. The four local image dimensions are therefore at least \((4,7,5,1)\). With seventeen spectator variables this yields
\[
\dim(U\wedge\Lambda^8\mathbb C^{35})
\ge
4\binom{17}{8}+7\binom{17}{7}
+5\binom{17}{6}+\binom{17}{5}
=301444.
\tag{2}
\]
These lower bounds do not require every member of \(U\) to be nonsimple. The examples below show the limitation even under that stronger assumption.

## Reduction to a small quadratic ideal

Write \(V=G\oplus X\oplus Z\), with \(\dim G=13\), and let \(\gamma\) be a nonzero volume form on \(G\). Given \(Q\subseteq\Lambda^2X\), set \(U=\gamma\wedge Q\). If \(Q\) contains no nonzero decomposable two-form, neither does \(U\).

Let
\[
h_d=\dim\bigl(Q\wedge\Lambda^{d-2}X\bigr),\qquad 2\le d\le\dim X.
\]
Multipliers involving a \(G\)-variable vanish, and decomposition by \(X\)-degree gives
\[
\dim(U\wedge\Lambda^8V)
=\sum_{d=2}^{\dim X}h_d\binom{\dim Z}{10-d}.
\tag{3}
\]
Thus all required image dimensions can be computed in at most six variables.

## A pencil in five variables

Use \(e_{ij}=e_i\wedge e_j\), and let
\[
Q_2=\operatorname{span}(e_{13}+e_{24},\,e_{14}+e_{25})
\subseteq\Lambda^2\mathbb C^5.
\]
A nonzero member is
\[
e_1\wedge(ae_3+be_4)+e_2\wedge(ae_4+be_5).
\]
The two vectors in parentheses are independent whenever \((a,b)\ne(0,0)\), so every nonzero member has skew rank four.

The cubic part of the generated ideal is the span of all cubic monomials except \(e_{345}\). To see this directly, writing the displayed generators as \(q_1,q_2\), its nine monomials are
\[
\begin{array}{lll}
e_{123}=-q_1e_2,&e_{124}=q_1e_1,&e_{125}=q_2e_1,\\
e_{134}=q_1e_4,&e_{135}=q_1e_5+q_2e_4,&e_{145}=q_2e_5,\\
e_{234}=-q_1e_3,&e_{235}=-q_2e_3-q_1e_4,&e_{245}=-q_2e_4.
\end{array}
\]
Every generated cubic has a factor \(e_1\) or \(e_2\), so \(e_{345}\) is absent. Multiplication of these nine monomials generates all fourth and fifth exterior powers. Therefore
\[
(h_2,h_3,h_4,h_5)=(2,9,5,1).
\]
With \(\dim Z=17\), equation (3) yields
\[
2\binom{17}{8}+9\binom{17}{7}
+5\binom{17}{6}+\binom{17}{5}=291720.
\]

## A net in five variables

Let
\[
Q_3=\operatorname{span}(q_1,q_2,q_3),\quad
q_1=e_{14}-3e_{23},\quad
q_2=e_{25}-3e_{34},\quad
q_3=e_{15}-2e_{24}.
\]
For \(q=aq_1+bq_2+cq_3\), the Plücker quadrics indexed by \(1234,1235,1245,1345,2345\) are
\[
-3a^2,\quad-3ac,\quad-ab-2c^2,\quad-3bc,\quad-3b^2.
\]
Their common zero is \(a=b=c=0\). Thus every nonzero member of \(Q_3\) has rank four.

Its degree-three ideal is all of \(\Lambda^3\mathbb C^5\), as witnessed by
\[
\begin{array}{lll}
e_{123}=-q_1e_1/3,&e_{124}=-q_1e_2,&e_{125}=-q_3e_2,\\
e_{134}=-q_1e_3,&e_{135}=-q_3e_3-(2/3)q_1e_4,&e_{145}=-q_3e_4,\\
e_{234}=-q_1e_4/3,&e_{235}=-q_2e_3,&e_{245}=-q_2e_4,\\
e_{345}=-q_2e_5/3.&&
\end{array}
\]
It follows that \((h_2,h_3,h_4,h_5)=(3,10,5,1)\), and
\[
3\binom{17}{8}+10\binom{17}{7}
+5\binom{17}{6}+\binom{17}{5}=335478.
\]

## A four-dimensional space in six variables

Extend the preceding five-dimensional space \(W\) by \(z=e_6\), and put
\[
Q_4=Q_3+\mathbb C(e_{56}+e_{12})
\subseteq\Lambda^2(W\oplus\mathbb Cz).
\]
Suppose \(q=q_0+d(e_{56}+e_{12})\) is decomposable and \(d\ne0\). Contraction with \(e_6^*\) shows that \(e_5\) lies in the support plane of \(q\), so \(e_5\wedge q=0\). But its \(e_{125}\)-coefficient is \(d\), since no element of \(Q_3\) has an \(e_{12}\)-coefficient. This is impossible. The case \(d=0\) was excluded above.

The cubic ideal already contains \(\Lambda^3W\). Modulo that space, it is
\[
z\wedge\bigl(Q_3+e_5\wedge W+\mathbb Ce_{12}\bigr).
\]
The first two summands have zero intersection: every nonzero element of \(e_5\wedge W\) is decomposable. Their dimensions are three and four, and \(e_{12}\) is independent of their sum. Hence \(h_3=10+8=18\). The full \(\Lambda^3W\) then generates all of \(\Lambda^4(W\oplus\mathbb Cz)\), and all higher degrees. Therefore
\[
(h_2,h_3,h_4,h_5,h_6)=(4,18,15,6,1).
\]
Now \(\dim Z=16\), and
\[
4\binom{16}{8}+18\binom{16}{7}
+15\binom{16}{6}+6\binom{16}{5}+\binom{16}{4}
=405548.
\]

## A separate tensor-rank limitation

One must not multiply minimum ranks of arbitrary local matrix spaces to estimate the minimum rank in their tensor product. This proposed inequality is false even over \(\mathbb C\).

Cubitt, Harrow, Leung, Montanaro, and Winter construct two channels from dimension four to dimension three whose individual minimum output ranks are three, while a joint output has rank at most eight. Their Stinespring image spaces give matrix subspaces \(M,N\) with
\[
\minrank M=\minrank N=3,
\qquad
\minrank(M\otimes N)\le8<9,
\]
where the tensor product is regrouped as a matrix space. See [the primary paper, Theorem 1 and Section III](https://arxiv.org/html/0712.3628#S3). This does not disprove a tensor-rank theorem for the special exterior multiplication spaces; such a theorem needs hypotheses beyond being matrix subspaces.

## Consequence for the candidate

The coupled-cubic construction carries more data than these test spaces: all four actions arise from the same \(\alpha\), satisfy \(a_i(a_j\alpha)=-a_j(a_i\alpha)\), and lie in the fixed third ideal power. A successful stronger evaluation-rank bound must retain some of those constraints or control the dimension of its low-rank strata. The examples above rule out obtaining the needed bound from nonsimplicity and the number of active directions alone.
