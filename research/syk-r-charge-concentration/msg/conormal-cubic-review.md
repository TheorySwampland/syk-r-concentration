# Cubic conormal review

Date: 2026-10-06. Reviewer: Lacia (`conormal_cubic_review`), initially uninvolved in the construction. **Pass** for the two actual cubic failures, their distinct reachability exclusions, and the reachable control. The review read the completed [counterexample note](conormal-counterexample.md), the [first certificate](conormal-cubic-certificate.py) and its [output](conormal-cubic-certificate.json), and the [independent companion](conormal-product-independent-check.md), its [code](../work/conormal_product_check.py), and [output](../work/conormal-product-check.json). The derivation below independently proves both counterexample dimension tuples. The control received the separate analytic verification linked below. No counterexample to RC or to the criterion requiring both globally maximal middle rank and lower regularity follows.

## Literal convention

Both implementations use increasing coordinate subsets, and the wedge sign is the parity of pairs in which a left index exceeds a right index. Overlap gives zero. Their multiplication matrices represent literal left multiplication by the displayed cubic. The spaces called $R,L,T$ are full kernels in degrees $2,3,4$, respectively, with no cohomology quotient. Products of distinct $L$-basis vectors span $L^2$ because degree three is odd and the field has characteristic zero; all $R$-by-$T$ products are included. Consequently the exact rational ranks computed in either script are the dimensions intended in the note, and remain the same over $\mathbf C$.

The first JSON displays an actual basis of $L$ and a basis of $Q$. The structure below checks both completeness and dimension, beyond checking that the displayed vectors are cycles. It also identifies the first 13 displayed $Q$ vectors with the full $L^2$ and the last eight with the missing direct summand. The finite-field search record is used only as a discovery record.

## Shared block model

Take a direct sum
\[
V=\langle x,y,z\rangle\oplus P\oplus J\oplus H,
\qquad \dim P=\dim J=\dim H=2,
\]
with respective nonzero plane volumes $A,D,C$, and put
\[
W=P\oplus J\oplus H,\quad U=\langle z\rangle\oplus W,
\quad a=A+C,\quad b=D+C,
\quad \alpha_\lambda=\lambda xyz+xa+yb.
\tag{1}
\]
Only $\lambda=1$ and $\lambda=0$ are needed. Define
\[
\Gamma=PJH\subset\Lambda^3W,\qquad \dim\Gamma=8.
\]
Direct comparison of the three plane degrees gives
\[
\begin{aligned}
\operatorname{Ann}^2_W(a)\cap\operatorname{Ann}^2_W(b)&=0,\\
\operatorname{Ann}^3_W(a)\cap\operatorname{Ann}^3_W(b)&=\Gamma,\\
\{av-bu:u,v\in W\}&\oplus\Gamma=\Lambda^3W.
\end{aligned}
\tag{2}
\]
The last map is injective on $W\oplus W$: for $u,v$ in $P$, the components $DP$ and $CP$ independently recover them; for inputs in $J$, use $AJ$ and $CJ$; and for inputs in $H$, use $AH$ and $DH$. These images are exactly the twelve degree-three components other than $PJH$. The first identity follows by decomposing degree two into the three plane volumes and three pairwise mixed components. On each mixed component at least one of $a,b$ acts injectively; the simultaneous equations on a linear combination of $A,D,C$ have only the zero solution.

The map
\[
F:\Lambda^2W\oplus\Lambda^2W\longrightarrow\Lambda^4W,
\qquad F(p,q)=aq-bp,
\tag{3}
\]
is onto. Each of the twelve mixed degree-four coordinates is hit by multiplication with the unused plane volume. The other three coordinates $AD,AC,DC$ are spanned because $aA=AC$, $bD=DC$, and $aD=AD+DC$.

Let $E$ be the simultaneous degree-four kernel of $a,b$. Its decomposition is
\[
E=(AJH)\oplus(DPH)\oplus(CPJ)
\oplus\mathbf C(AD-AC-DC),
\qquad\dim E=12+1=13.
\tag{4}
\]
The twelve mixed components vanish on multiplication by either $a$ or $b$. On $uAD+vAC+wDC$, the two equations are $u+w=0$ and $u+v=0$, proving (4).

## Annihilator dimension

A degree-two form uniquely has the shape $cxy+xu+yv+w$, with $u,v\in U$ and $w\in\Lambda^2U$. In the equation $\alpha_\lambda(cxy+xu+yv+w)=0$, the components of $x$- and $y$-degree one give $aw=bw=0$. Writing $w=zw_1+w_2$, injectivity of $a:W\to\Lambda^3W$ and the first identity in (2) give $w=0$. The remaining equation is $av-bu=0$. Its $z$-component uses linear independence of $a,b$, and its $W$-component uses the last identity in (2), so $u=v=0$. Thus for both values of $\lambda$,
\[
R=\mathbf Cxy,\qquad\dim R=1.
\tag{5}
\]

A degree-three form has the shape $xyu+xp+yq+w$, with $u\in U$, $p,q\in\Lambda^2U$, and $w\in\Lambda^3U$. The components of $x$- and $y$-degree one force $w\in\Gamma$. Write $p=zp_1+p_2$ and $q=zq_1+q_2$. The other equations are
\[
\lambda w+aq_1-bp_1=0,\qquad aq_2-bp_2=0.
\]
By (2), $p_1=q_1=0$ and $\lambda w=0$. Put
\[
\mathcal M=\{xp+yq:p,q\in\Lambda^2W,\ aq=bp\},
\qquad\mathcal D=xyU\oplus\mathcal M.
\]
Surjectivity of (3) gives $\dim\mathcal M=30-15=15$. Therefore
\[
L_1=\mathcal D,\quad\dim L_1=7+15=22;
\qquad
L_0=\mathcal D\oplus\Gamma,\quad\dim L_0=30.
\tag{6}
\]
In both cases, top exterior duality identifies multiplication in degree four with the transpose, up to sign and invertible pairing matrices, of multiplication in degree two. Its rank is $36-1=35$, so
\[
\dim T=\binom94-35=126-35=91.
\tag{7}
\]

## Product dimension

An explicit direct-sum presentation is
\[
\begin{aligned}
\mathcal M={}&(x+y)PJ\oplus yPH\oplus xJH\\
&\oplus\operatorname{span}\{(x+y)(A+D),\ x(C-D),\ y(C-A)\}.
\end{aligned}
\tag{8}
\]
It satisfies the equation in (6), and its dimensions are $4+4+4+3=15$. Products of the three four-dimensional summands pairwise span the twelve mixed coordinates of $xyE$. Products of the last three vectors span precisely $xy\mathbf C(AD-AC-DC)$. Products of a last vector with a mixed vector remain in the mixed part. The summand $xyU$ kills all of $\mathcal D$. Consequently
\[
\mathcal D^2=xyE,\qquad\dim\mathcal D^2=13.
\tag{9}
\]

For either $\lambda$, the projection of $T$ onto $\Lambda^4U$ is exactly
\[
z\Gamma\oplus E.
\tag{10}
\]
Indeed, the necessary equations are $at=bt=0$, whose solutions are precisely this space by (2) and (4). If $t=z\gamma+k$, the remaining equation is canceled by adding $xp+yq$ with $p=zp_2$, $q=zq_2$ and $aq_2-bp_2=-\lambda k$. Such $p_2,q_2$ exist by (3). Multiplication by $R=\mathbf Cxy$ therefore gives
\[
RT=xyE\oplus xyz\Gamma,\qquad\dim RT=13+8=21.
\tag{11}
\]
For $\lambda=1$, equations (9) and (11) prove
\[
\dim L^2=13,\qquad Q=RT,\qquad\dim Q=21<22.
\tag{12}
\]

For $\lambda=0$, the additional products with $\Gamma$ are explicit. The products $(xyU)\Gamma$ give $xyz\Gamma$ and mixed coordinates already in $xyE$. The products of the mixed summands in (8) with $\Gamma$ give
\[
\mathcal J=(x+y)ADH\oplus yACJ\oplus xDCP,
\qquad\dim\mathcal J=2+2+2=6.
\]
The last three vectors in (8) kill $\Gamma$, and $\Gamma^2=\Lambda^6W$ has dimension one. Separating by $x,y,z$ degree proves the direct decomposition
\[
L_0^2=xyE\oplus xyz\Gamma\oplus\mathcal J\oplus\Lambda^6W.
\tag{13}
\]
Thus
\[
\dim L_0^2=13+8+6+1=28,
\quad RT\subset L_0^2,
\quad Q=L_0^2,
\quad\dim Q=28<30.
\tag{14}
\]
Also $RL_0=xy\Gamma$ has dimension eight, whereas $RL_1=0$.

## Application to the two forms

For the five-term cubic, take $x=e_1,y=e_2,z=e_3$, $A=e_{45}$, $D=e_{67}$, $C=e_{89}$ in (1), with $\lambda=1$. Equations (5)–(12) independently prove every claimed dimension. The 22 vectors in its JSON are exactly the seven coordinates of $xyU$ and the 15 coordinates in (8). Every one has an $x$ or $y$ factor, so every $B\in L$ is annihilated by the nonzero two-form $xy=e_{12}$. This property is invariant under invertible changes of basis. The entire orbit is therefore excluded by lower regularity alone.

For the six-term cubic, set
\[
\begin{gathered}
x=e_2,\quad y=-e_7,\quad z=e_9,\\
A=(e_3-2e_1)(2e_1+e_6),\quad
D=2e_4e_8,\quad
C=2e_1(e_6+e_5).
\end{gathered}
\tag{15}
\]
The three displayed plane volumes have independent supporting planes, complementary to $\langle x,y,z\rangle$. Expanding $x(A+C)+y(D+C)$ gives exactly
\[
2e_{478}-2e_{167}-2e_{157}-2e_{125}+2e_{123}+e_{236}.
\]
Thus this is the $\lambda=0$ model, proving $(\dim R,\dim L,\dim T,\dim L^2,\dim Q,\dim RL)=(1,30,91,28,28,8)$ and $R=\mathbf C e_{27}$ without another nullspace computation.

The claimed lower-regular witness was checked separately with a new tuple-based wedge implementation and rational Gaussian determinant calculation in [conormal_review_minor.py](../work/conormal_review_minor.py). It reads the frozen integer witness and the 36 specified rows, verifies the literal product $\alpha B=0$, and computes the specified determinant as $268435456=2^{28}$. Its successful output was

```json
{"alpha_wedge_B_zero": true, "minor_size": 36, "determinant": 268435456}
```

Reproduction command:

```sh
uv run python research/syk-r-charge-concentration/work/conormal_review_minor.py
```

This verifies the new lower-regular witness only; it does not repeat either full nullspace calculation or the previously accepted global rank-80 certificate.

The uniform upper bound on the six-term annihilator is also correct. Since this cubic has no $e_9$, the identity $\operatorname{Ann}^2_H\alpha=\mathbf Ce_{27}$ implies every annihilating cubic is $\gamma+t e_9e_{27}$. In the alternating degree-three pairing split as $\Lambda^3H\oplus e_9\Lambda^2H$, the first diagonal block has rank at most $\binom63=20$, the second is zero, and the off-diagonal block pair has rank at most $2\dim\Lambda^2H=56$. Rank subadditivity therefore gives $76<80$ for every such cubic. The accepted global maximum $80$ is imported from [Kernel leaf regularity test](kernel-leaf-regularity-test.md); its older certificate was not rerun.

## Reachable control

The newly stated control dimensions were independently derived in [Reachable cubic control review](conormal-reachable-control-review.md), which was read in full. Its actual form $\alpha_0=-e_{125}-e_{279}+e_{567}$ is expressed as $\sum_i\omega_iq_i$ on a six-dimensional active space, with three unused directions. This is not assumed equivalent to a sum of two disjoint volumes. Its active annihilators have dimensions $\dim E=9$, $\dim F=19$, and literal products satisfy
\[
E^2\text{ has dimension }9,\qquad EF=\Lambda^5S,\qquad F^2=\Lambda^6S.
\]
The six-dimensional $E^2$ component in bidegree $(2,2)$ is exactly the symmetric cofactor-matrix space; the complementary component has dimension three. The explicit spanning products in that review verify both directions of the dimension count. After adjoining the unused three-space $K$, the exterior degrees split directly and give
\[
(\dim R,\dim L,\dim T,\dim L^2,\dim Q)=(9,46,99,46,46),
\qquad RT\subseteq L^2.
\]
The accepted maximal-rank, lower-regular cubic annihilating this control is a source input from the leaf-regularity note. Its ranks $80$ and $36$ were not recomputed. This verifies the new product assertion with independent analytic evidence and preserves the exact reachability hypotheses.

## Scope decision

The five-term form refutes the unrestricted inequality when $q=3$ is included. The six-term form also refutes its weakening that requires only the existence of a lower-regular cubic in $L$. Neither form is reachable from the simultaneous globally maximal-middle-rank and lower-regular open. The actual reachable control satisfies equality. No general claim for odd $q\ge5$, no failure on the intended reachable locus, and no new RC result is proved by these examples.

The main note's pointer to the separate volume-times-Lefschetz-power family is a source reference, not an input needed in the counterexample proof. This review does not promote that separate family theorem; its independent whole-source review is a separate task. No correction to the cubic dimension or reachability claims was required. The structural normal form (15) and the stronger identity $L_0^2=Q$ are additional checks supplied by this review.
