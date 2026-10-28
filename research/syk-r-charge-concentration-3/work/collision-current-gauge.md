# The current filtration and the full Schur generating operator

Date: 2026-10-28. Status: the exact split-current Schur formula, its noncanonical grading boundary, and the actual downward first-coefficient block below are proved. No full current-symbol factorization through the collision band is established. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. All previously completed notes remain frozen. This continuation uses the actual H,G family and the scalar-string old-image inverse from [the state-support theorem](collision-state-support.md). It keeps arbitrary old-kernel coordinates. Its purpose is to distinguish the genuine full generating current-degree-two problem from a two-term formula that would require a grading not supplied by the current filtration.

## Actual filtered setup

Work over $K=\mathbb C(v,w)$ with the same actual mixed affine curve. Let

$$
A(t)=A_0+\Delta(t),\qquad
\Delta(t)=\sum_{m\ge1}t^mA_m
$$

be the exact augmented map, including its four rows and the cross term $-G\beta$. Let U be the fixed actual partial inverse satisfying

$$
A_0U=P_{\rm im},\qquad UA_0=P_{\rm src},\qquad
Q=I-A_0U,\qquad K_0=\ker A_0.
$$

The complete old-image Schur operator is

$$
\boxed{\mathcal S(t)=Q\Delta(t)(I+U\Delta(t))^{-1}|_{K_0}.}
\tag{1}
$$

A leading graph $\Gamma_q(z)$ extends to an actual kernel precisely when there is an old-kernel field

$$
k(t)=\Gamma_q(z)+t k_1+t^2k_2+\cdots,\qquad k_i\in K_0,
\tag{2}
$$

with $\mathcal S(t)k(t)=0$. Neither the canonical choice $k(t)=\Gamma_q(z)$ nor a fixed current range for the free coordinates in (2) is imposed.

Let $S_r,T_r$ be the actual current filtrations from the state-support note. Their relevant properties are

$$
A_0S_r\subset T_r,\quad UT_r\subset S_r,\quad
A_mS_r\subset T_{r+\min(m,2)}.
\tag{3}
$$

They are filtrations, not gradings. In particular a local current can move a vector into a lower current layer, and current degree is not determined by its ordinary D spin or primitive index.

## A specified splitting and its limitation

Choose compatible vector-space complements

$$
S=\bigoplus_r S\langle r\rangle,\qquad
T=\bigoplus_r T\langle r\rangle
$$

for (3), such that $A_0,U,Q$ have degree zero. Such choices exist: in each D primitive multiplicity space choose complements to the successive current subspaces, tensor with the C primitive factor, and use the same field complements in every scalar string copy. The actual scalar-string matrices of $A_0$ and U then preserve each complement.

A concrete choice is coefficient-orthogonal complement in the primitive multiplicity spaces. On a real distinct-weight open the coefficient form is positive definite; the resulting projections are rational on a nonempty generic open. This choice retains the already specified U, whose string action is the identity on the field multiplicity. It does not replace U by an unrelated inverse.

For the chosen splitting write

$$
\Delta^{[d]}(t)=\sum_r
\pi^T_{r+d}\Delta(t)\pi^S_r,
\qquad
\Delta(t)=\sum_{d\le2}\Delta^{[d]}(t).
\tag{4}
$$

There are finitely many possible d, including negative values. The degree-two principal map on the associated graded is canonical, but the degree-zero term in (4) is not determined by the filtration. For example, under a change of splitting whose first-order part has degree minus one, the coordinate expression changes by

$$
\Delta\longmapsto
\Delta+\varepsilon(\Delta N_S-N_T\Delta)+O(\varepsilon^2).
$$

Its degree-zero term receives

$$
\varepsilon\bigl(\Delta^{[1]}N_S-N_T\Delta^{[1]}\bigr).
\tag{5}
$$

Thus one cannot canonically resum a degree-zero piece without specifying complements. The full Schur equation is independent of this coordinate choice when the source, target, graph, and free controls are all transformed together. A selected lower-degree component alone need not be invariant.

## Exact resummation of the chosen degree-zero block

For this specified splitting put

$$
B_0(t)=I+U\Delta^{[0]}(t),\qquad
V(t)=\sum_{d\ne0}\Delta^{[d]}(t),
$$

$$
Q_0(t)=Q-Q\Delta^{[0]}(t)B_0(t)^{-1}U.
\tag{6}
$$

All three operators in (6) have current degree zero, and $B_0$ is invertible as a formal series because $B_0(0)=I$. The resolvent identity applied to (1) gives the exact formula

$$
\boxed{
\begin{aligned}
\mathcal S(t)
={}&Q\Delta^{[0]}B_0^{-1}|_{K_0}\\
&+Q_0V\bigl(I+B_0^{-1}UV\bigr)^{-1}B_0^{-1}|_{K_0}.
\end{aligned}}
\tag{7}
$$

Every factor is the corresponding actual coefficient operator or its actual old-image inverse. No common coefficients are freed in this identity.

Consequently the current-degree-two component in this splitting is the full path sum

$$
\boxed{
\mathcal S^{[2]}(t)
=Q_0\sum_{h\ge0}(-1)^h
\sum_{\substack{d_0+\cdots+d_h=2\\d_i\ne0}}
\Delta^{[d_0]}B_0^{-1}U\Delta^{[d_1]}
\cdots B_0^{-1}U\Delta^{[d_h]}B_0^{-1}|_{K_0}.}
\tag{8}
$$

The sum converges t-adically because each $\Delta^{[d]}$ starts at positive parameter order. A term with h+1 nonzero-degree steps has parameter order at least h+1.

If all negative-degree blocks vanished, the only allowed positive partitions of two would be 2 and $1+1$, reducing (8) to

$$
Q_0\bigl(\Delta^{[2]}
-\Delta^{[1]}B_0^{-1}U\Delta^{[1]}\bigr)B_0^{-1}|_{K_0}.
\tag{9}
$$

That extra hypothesis has not been proved for the actual family. In the natural coefficient-orthogonal splitting it is false, by the next calculation. Thus (9) cannot replace (8) merely because each coefficient has filtered degree at most two. Paths containing $+2,+1,-1$, or longer balanced positive/negative excursions, must remain unless their actual correlated sum is proved zero.

## An actual downward block already occurs in the first coefficient

This calculation uses an actual odd source and one of the four actual rows. It is not an arbitrary filtered-matrix example.

Take $z\in Z\subseteq\ker(F_w^3|P_q(T_D))$ with $F_wz\ne0$, and put $\eta=F_wz\in P_{q-1}(T_D)$. The odd source

$$
\beta_1=(X-\tfrac q2Y)\eta
\tag{10}
$$

is globally primitive: its C and D capacities are q and two, so $f(X\eta)=q\eta$ and $f(Y\eta)=2\eta$. It belongs to current grade one in the natural splitting. Its D spin is one and its C primitive index is zero, whereas grade zero has D spin zero.

Retain the coefficient of the D direction in the actual first variation. Translation invariance of primitive projection, with $c-d=1$, gives

$$
G_1=q\pi_q(X^{q-1}Z_w).
\tag{11}
$$

This coefficient is C invariant and has the D primitive factor $Z_w$. Its maximal X coefficient is

$$
\boxed{
G_1=\alpha_q X^{q-1}Z_w+Y(\cdots),\qquad
\alpha_q=\frac{q(q+1)}{2(2q-1)}\ne0.}
\tag{12}
$$

For the scalar calculation, apply the actual projector to $X^{q-1}Z_w$. Since $f_DZ_w=0$,

$$
\alpha_q
=q\sum_{k=0}^{q-1}(-1)^k\binom{q-1}{k}
\frac{(2)_k}{(q+2)_k}
=q\frac{(q)_{q-1}}{(q+2)_{q-1}},
$$

which simplifies to (12). The finite sum identity follows, for example, by inserting the beta integral for $(2)_k/(q+2)_k$ and summing $(1-x)^{q-1}$; no parameter instance is evaluated.

The b row of $A_1(0,\beta_1)$ is $-G_1\beta_1$. Project its D factor to $P_q(T_D)$ and retain the C volume. All terms with an outside Y disappear under primitive projection. Therefore the exact row component is

$$
\boxed{-\alpha_q X^q T_wz,\qquad
T_w=\pi_q^D Z_wF_w.}
\tag{13}
$$

The C first variation cannot cancel (13), because it preserves the D primitive index $q-1$. Thus (13) is also the indicated component of the complete simultaneous C/D first coefficient.

The grade-zero target component is obtained by projecting $T_wz$ to Z. At real distinct weights,

$$
\langle z,T_wz\rangle
=\langle F_wz,F_wz\rangle>0.
\tag{14}
$$

Hence this component is nonzero. It proves a nonzero rational block over the generic direction field, and is available for the actual full choice $Z=K_3(w)$. The central vector $R_q$ already provides an explicit $F_wz\ne0$ example uniformly in q. A representative of a nonzero extra graph class can also be used: adding a real multiple of $R_q$ preserves that quotient class and makes $F_wz\ne0$ except possibly at one scalar value. This does not define a representative-independent action on the quotient.

The whole grade-zero target is an old image: an odd source $\beta=z$ has b row $-G_0z$, whose nonzero C-volume coefficient is $-(q+1)/(2q+1)\,X^qz$; its other grade-zero rows vanish by C capacity. Since $A_0U$ is the identity on this target, (13)–(14) imply

$$
\boxed{\pi^S_0UA_1\pi^S_1\ne0}
\tag{15}
$$

for the natural orthogonal current splitting. This is a genuine downward old-image transition in the actual family.

The calculation does not prove that a particular downward path contributes nontrivially to the final Schur residual on $\Gamma_q$, or survives the controls (2). It proves that such paths cannot be removed from the generating calculation by a grading assumption.

## The whole graph and the free controls

The leading graph is inhomogeneous in this current splitting:

$$
\Gamma_q(z)=\gamma_0(z)+\gamma_1(z)+\gamma_2(z),
\qquad\gamma_l(z)\in S\langle l\rangle.
\tag{16}
$$

The D factor of $\gamma_l$ is the primitive $F_w^lz$ of spin l, and the C primitive index is l. Thus this statement is exact for the chosen primitive multiplicity splitting, rather than only an upper bound.

For the bottom-zero graph the quadratic band cancellation occurs in target current grade two. Its D², CD, and C² channels have current increments two, one, and zero on the three respective source positions. Hence the complete target-grade-two Schur expression is

$$
\pi^T_2\mathcal S(t)\Gamma_q(z)
=\mathcal S_{2,0}(t)\gamma_0(z)
+\mathcal S_{2,1}(t)\gamma_1(z)
+\mathcal S_{2,2}(t)\gamma_2(z).
\tag{17}
$$

It is not given by $\mathcal S^{[2]}(t)$ alone. Moreover arbitrary free coordinates in (2) require the full equation

$$
\boxed{\sum_b\mathcal S_{2,b}(t)k_b(t)=0,}
\tag{18}
$$

where $k_b$ is the current-grade-b component. Negative paths allow grades above two to feed this target. All the other target-grade equations must also hold. Confining the controls to the three displayed graph positions would impose an additional source ansatz already excluded by the coupled-repair discussion.

At parameter order two, expansion of (1) gives the complete actual operator

$$
\mathcal S_2=Q(A_2-A_1UA_1)|_{K_0}.
\tag{19}
$$

After the first-normal restriction and quotient, its total-primitive-index-$q-2$ part is the actual band $\Phi_q$, and its remaining parity component is the one retained in the full second-kernel reduction. Formula (19) vanishes on the completed graph after those actual lower quotients. It does not imply that all the functions in (17) vanish, or that the path sum (8) factors through $\Phi_q$.

## Canonical principal growth versus the lower current component

There is a separate canonical associated-graded statement. The coefficient $\mathcal S_n$ has filtered degree at most n. Its degree-n principal symbol only uses compositions of $A_1$ and $A_2$: any factor $A_m$ with $m\ge3$ contributes at most two current degrees but consumes m parameter orders. This is the principal companion transition studied in the companion current-principal route.

That maximal-growth symbol is independent of complements. It is different from the full generating current-degree-two component at every parameter order. The latter includes subprincipal pieces of every $A_m$, every allowed positive/negative path in (8), and every source control in (18).

Likewise, total primitive drop is not current degree. The spin-zero field $T_wz$ in (13) can contain a new degree-two current component as well as its nonzero grade-zero projection. The companion calculation of $F_w^3T_wz$ identifies this same-spin leakage explicitly. Replacing every same-weight current word by a maximal primary lowering would omit it.

The completed result here is an exact all-order formula for the chosen split-current Schur component, plus an actual uniform obstruction to the simpler nonnegative-degree formula. A useful next factorization must be stated on the full path expression and the full graph/control system, or on a separately proved invariant associated-graded quotient. No actual higher-normal rank, rational kernel, determinant constant, or RC conclusion is inferred.
