# A shifted paired-cube column theorem

Date: 2026-10-23. Author: Lacia research team. Status: uniform theoretical deduction, awaiting independent review.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used. This note changes both the ambient dimension and the source degree in the [earlier paired-cube theorem](paired-cube-column-reduction.md); it does not restrict that theorem to a hyperplane.

**Theorem.** Let \(q=2s+3\ge5\) be odd and let \(\dim W=3q-3\). For a generic actual coefficient \(\beta\in\Lambda^qW\) and four generic actual symplectic forms \(\Omega_0,\ldots,\Omega_3\), the map

\[
\boxed{\quad
\Lambda^qW/\mathbb C\beta
\longrightarrow
\left(\Lambda^{2q-3}W/\beta\Lambda^{q-3}W\right)^4,
\qquad
[a]\longmapsto[\Omega_i^s a]_{i=0}^3
\quad}
\tag{1}
\]

is injective. In particular the four induced columns on \(H_\beta^q\) have zero common kernel.

The proof retains the four initially independent boundary primitives. Its special witness is

\[
W=H\oplus U_1\oplus U_2\oplus U_3,\qquad
\dim H=6s,\qquad\dim U_i=2,
\]

\[
L=x+\eta_1+\eta_2+\eta_3,\qquad
\Omega_0=L,\qquad \Omega_i=L+\eta_i,
\tag{2}
\]

where \(x\) and \(\eta_i\) are the symplectic forms of the summands. The change from \(\dim H=6s+2\) in the earlier proof to \(6s\) is essential.

## Primitive row lemma

Write \(P^d=P_H^d\), with a primitive space above degree \(3s\) interpreted as zero. All products in the following table are projected to the indicated primitive summand, with the displayed Lefschetz power removed. The coefficients in a gamma row are actual elements of \(P^{2s+1}\); those in a delta row are actual elements of \(P^{2s}\).

| Row | Source | Target | Power | Range | Incidence slope |
| --- | --- | --- | --- | --- | --- |
| Four gamma | \((\Lambda^{2s-2}H)^4\) | \(P^{2s+1}\) | \(s-1\) | \(s\ge2\) | \(<5/6\) |
| Two gamma and eight delta | \((\Lambda^{2s-2}H)^2\oplus(\Lambda^{2s-5}H)^8\) | \(P^{2s+1}\) | \(s-1,\ s-3\) | \(s\ge3\) | \(<3/4\) |
| Two gamma | \((\Lambda^{2s-4}H)^2\) | \(P^{2s+1}\) | \(s-2\) | \(s\ge2\) | \(<3/16\) |
| Three gamma | \((\Lambda^{2s-3}H)^3\) | \(P^{2s}\) | \(s-1\) | \(s\ge2\) | \(<5/8\) |
| One gamma | \(\Lambda^{2s-7}H\) | \(P^{2s+2}\) | \(s-4\) | \(s\ge4\) | \(<1/64\) |
| One gamma | \(\Lambda^{2s-5}H\) | \(P^{2s+2}\) | \(s-3\) | \(s\ge3\) | \(<1/16\) |
| One gamma | \(\Lambda^{2s-4}H/\mathbb Cx^{s-2}\) | \(P^{2s+3}\) | \(s-3\) | \(s\ge3\) | \(<7/48\) |

Every row in the table is generically injective. Two more rows are needed. Put

\[
B_{\mathrm{up}}=\Lambda^{2s-4}H/\mathbb Cx^{s-2},\qquad
D_{\mathrm{up}}=\Lambda^{2s-3}H/x^{s-2}H.
\]

For \(s\ge4\), the actual upper mixed row

\[
B_{\mathrm{up}}^2\oplus D_{\mathrm{up}}^8
\longrightarrow P^{2s+3},
\qquad
(u,v,g_\sigma)\longmapsto
\Pi\!\left(\gamma_0u+\gamma_1v+\sum_\sigma\delta_\sigma g_\sigma\right)
\tag{3}
\]

is generically injective, where \(\Pi\) extracts \(x^{s-3}P^{2s+3}\). Its incidence slope is less than \(11/12\).

For \(2\le s\le3\), the endpoint row

\[
(P^{2s-3})^8\longrightarrow P^{4s-3},
\qquad
(b_\sigma)\longmapsto\Pi\sum_\sigma\delta_\sigma b_\sigma
\tag{4}
\]

is generically injective, with slope less than \(3/4\).

Here are the tensor and dimension checks. On a source block \(x^uP^d\), let the coefficient degree be \(a\) and the target primitive degree be \(c\). Set

\[
j=\frac{a+d-c}{2}.
\]

For a highest-weight source \(x^ue_1\cdots e_d\), choose \(j\) of its indices as a set \(J\), and choose \(a-j\) disjoint isotropic indices as \(T\). The actual primitive coefficient \(f_Je_T\) gives an unpaired primitive monomial \(\rho\) of degree \(c\), with a nonzero projection onto \(x^{u+j}\rho\). Indeed, its occupied pair factors are among those of \(x^{u+j}\rho\), and all terms contributing to their invariant inner product have one sign.

For the four-row and middle gamma terms, \(j=d/2\); for the middle delta terms, \(j=(d-1)/2\). In (3), the two values are \(j=(d-2)/2\) and \(j=(d-3)/2\). The omitted scalar and \(P^1\) source blocks are exactly those requiring \(j<0\). The auxiliary rows likewise have \(j=d/2,(d+1)/2,(d-1)/2\), or \((d-2)/2\). Every retained block has \(0\le j\le d\) and enough indices, since \(d+a-j\le3s\). For (4), wedge disjoint isotropic monomials; their union has size \(4s-3\le3s\).

Thus every retained source block couples nontrivially. The source blocks are pairwise inequivalent under the compact symplectic group; the mixed families have opposite parity. Balance their invariant metrics to make the source Gram the identity, exactly as in the [actual primitive row argument](primitive-row-compatibility-injection.md#row-gram-estimate). For coefficient dimensions \(a_j\), single-source dimensions \(b_j\), row multiplicities \(m_j\), and target dimension \(c\), the resulting rank-stratum slope is

\[
\theta=\max_j\frac{b_j}{a_j}+\frac{\sum_jm_jb_j}{c}.
\tag{5}
\]

The coefficient-index unitary groups give the stated scalar coefficient and target Grams. Consequently \(\theta<1\) proves generic injection of the actual exterior tensor by projective rank incidence.

For completeness, put \(B=\binom{6s}{2s}\). For \(s\ge2\),

\[
\frac{\dim P^{2s+1}}B
=\frac{2s(6s+1)}{(2s+1)(4s+1)}>1,\qquad
\frac{\dim P^{2s}}B>\frac34,
\qquad
\frac{\binom{6s}{2s-j}}B<2^{-j}\quad(j\ge1).
\tag{6}
\]

Writing \(b=\binom{6s}{2s-2}\) and \(a=\dim P^{2s+1}\), one has

\[
\frac ba=\frac{2s-1}{2(6s+1)}.
\]

The four-row slope is therefore \(5(2s-1)/[2(6s+1)]<5/6\). For the middle mixed row, the coefficient term is less than \(1/6\), the two-gamma target term is less than \(1/3\), and the eight-delta target term is less than \(1/4\).

The additional target ratios are

\[
\frac{\dim P^{2s+2}}B
=\frac{2(6s+1)(s-1)}{(2s+1)(2s+2)}>1
\quad(s\ge3),
\]

\[
\frac{\dim P^{2s+3}}B
=\frac{8s(6s+1)(s-2)}{(2s+1)(2s+2)(2s+3)}.
\tag{7}
\]

The second expression increases with \(s\), is at least \(19/21>3/4\) for \(s\ge3\), and is at least \(160/99>3/2\) for \(s\ge4\). In (3), enlarge the two source dimensions to \(B/16\) and \(B/8\). Formula (5) then gives

\[
\theta<\frac16+\frac{2/16+8/8}{3/2}
=\frac{11}{12}.
\]

The same bounds give the auxiliary slopes in the table. In (4), for \(2\le s\le3\),

\[
\frac{\dim P^{2s-3}}B
\le\frac{\binom{6s}{2s-3}}B
\le\frac4{91}<\frac1{16},
\qquad
\frac{\dim P^{4s-3}}B\ge\frac{19}{21}>\frac34.
\]

Together with (6), these give \(\theta<1/12+2/3=3/4\). These are symbolic primitive-dimension bounds for the endpoint range; no exterior multiplication matrix is constructed.

## Residual system

Let \(D=L^{s-1}\) and

\[
I=\bigcap_{i=1}^3\operatorname{Ann}(\eta_i).
\]

Every monomial of \(I\) occupies every plane, and \(L|_I=x\). Lefschetz decomposition gives, for \(s\ge2\),

\[
\Lambda^{2q-5}W
=D\Lambda^qW\oplus T,\qquad
T=\ker L|_{\Lambda^{2q-5}W}=L^{s-2}P_W^{q+2}.
\tag{8}
\]

For \(s=1\), \(D=1\) and \(T=0\). Let \(\pi_T\) be the indicated projection. Define

\[
K_\beta=
\left\{(b,r,h)\in
I^{q-3}\oplus I^{2q-5}\oplus\Lambda^{q-5}W:
\beta b=xr,\quad \pi_T(\beta h+r)=0\right\}.
\tag{9}
\]

It always contains

\[
F_\beta=
\left\{(xu,\beta u,-u+Dc):
u\in I^{q-5},\ c\in\mathbb C\right\}.
\tag{10}
\]

The parametrization is injective, since \(x\) is injective in every relevant low body degree. Thus \(\dim F_\beta=\dim I^{q-5}+1\), independently of \(\beta\).

We prove that \(K_\beta=F_\beta\) on a nonempty open in the full coefficient space. The witness for \(s\ge2\) is the actual slice

\[
\beta=x\gamma_0+\sum_{i=1}^3\eta_i\gamma_i
+\sum_\sigma t_\sigma\delta_\sigma,
\qquad
\gamma_i\in P_H^{2s+1},\quad
\delta_\sigma\in P_H^{2s},
\tag{11}
\]

where the eight \(t_\sigma\) select one vector from each plane.

The residual gauge

\[
(b,r,h)\longmapsto(b-xu,\ r-\beta u,\ h+u),
\qquad u\in I^{q-5},
\tag{12}
\]

preserves (9). So does adding a scalar multiple of \(D\) to \(h\).

## Projection and zero compatibility

Under the symplectic star, \(I\cap T\) corresponds to the common pair-contraction kernel

\[
J=\bigoplus_{S\subseteq\{1,2,3\}}
\left(\bigotimes_{i\in S}U_i\right)\otimes P_H^{q+2-|S|}.
\tag{13}
\]

We first prove that, on a nonempty coefficient open in (11),

\[
\pi_T(\beta h)\in I\cap T
\quad\Longrightarrow\quad h\in\mathbb CD.
\tag{14}
\]

Fix the set of single-vector planes and write its size as \(k\). A source component is

\[
\left(\bigotimes_{i\in S}u_i\right)
\sum_{A\subseteq S^c}\eta_Ah_A,\qquad
h_A\in\Lambda^{2s-2-k-2|A|}H.
\tag{15}
\]

The paired part of (11) preserves \(k\). The cubic carrier part kills any paired source position and exchanges \(k\) with \(3-k\). Hence the invariant blocks are \(\{0,3\}\) and \(\{1,2\}\).

All projection coefficients below follow from a single string calculation. An \(H\)-primitive vector of degree \(d\) has string \(\mathbb C[x]/(x^{3s-d+1})\). Tensor this with the remaining square-zero paired variables and quotient by \((x+\sum\eta_i)^{s-1}\). Relative to the earlier paired-cube calculation, \(d\) decreases by one and the symplectic rank decreases by one, so the string length is unchanged. Thus its coefficient eliminations are unchanged. This checks the projection on the genuinely changed body; it does not identify the two ambient exterior algebras.

First set \(\delta_\sigma=0\) in the \(\{1,2\}\) block. For \(k=2\), write the source as \(h_0+\eta h_1\). Its \(P_H^{2s+1}\) quotient equation is

\[
\Pi\!\left[
\gamma_0(xh_1-(s-1)h_0)+\gamma_1h_0
\right]=0.
\tag{16}
\]

The two-gamma row gives \(h_0=h_1=0\).

For \(k=1\), write the paired variables as \(\eta_a,\eta_b\), and put \(A=s-1\). The \(P_H^{2s}\) channel gives the three expressions

\[
\begin{aligned}
H_0&=sA h_0-Ax(h_a+h_b)+x^2h_{ab},\\
H_a&=-Ah_0+xh_b,\qquad
H_b=-Ah_0+xh_a.
\end{aligned}
\tag{17}
\]

The three-gamma row makes them zero. For \(s\ge3\), this gives

\[
h_0=x^2v,\qquad h_a=h_b=Axv,\qquad
h_{ab}=A(A-1)v,\qquad v\in\Lambda^{2s-7}H.
\]

The source is absent when \(s=3\); for \(s\ge4\), the component antisymmetric in \(\eta_a,\eta_b\) gives

\[
\Pi\bigl((\gamma_a-\gamma_b)v\bigr)=0
\quad\text{in }x^{s-4}P_H^{2s+2}.
\]

Its one-gamma row is injective, so \(v=0\). At \(s=2\), the absent lower source positions in (17) directly give \(h_0=0\). Hence the whole block vanishes. This proves a nonempty rank open at \(\delta=0\), which persists in the full slice.

For the \(\{0,3\}\) block, write

\[
h=\sum_{A\subseteq\{1,2,3\}}\eta_Ah_A,\qquad
x_A=x^{|A|}h_A\in\Lambda^{2s-2}H,
\]

and let \(g_\sigma\in\Lambda^{2s-5}H\) be the three-single source coefficients. Only their product
\(\eta_1\eta_2\eta_3\sum_\sigma\delta_\sigma g_\sigma\)
contributes across this block outside \(J\).

The two differences in the \(P_H^{2s+1}\) channel give, by the four-gamma row,

\[
x_i=Ax_\varnothing,\qquad
x_{12}=x_{13}=x_{23}=y.
\tag{18}
\]

Writing \(z=x_{123}\) and \(\Gamma=\gamma_1+\gamma_2+\gamma_3\), the remaining equation in that channel is the actual middle mixed row

\[
\Pi_\gamma(\gamma_0U+\Gamma V)
+\sum_\sigma\Pi_\delta(\delta_\sigma g_\sigma)=0,
\]

\[
U=z-2(A-1)y+A^2(A-1)x_\varnothing,\qquad
V=y-A(A-1)x_\varnothing.
\tag{19}
\]

For \(s\ge3\), the row lemma gives \(U=V=0\) and every \(g_\sigma=0\). In particular

\[
x_i=Ax_\varnothing,\quad
x_{ij}=A(A-1)x_\varnothing,\quad
x_{123}=A(A-1)(A-2)x_\varnothing.
\tag{20}
\]

There is no scalar remainder in the delta source: its lowest primitive degree is one, and it couples to \(P_H^{2s+1}\).

For \(2\le s\le4\), the divisibility \(x_A\in x^{|A|}\Lambda H\), together with (18)--(20), gives \(x_\varnothing\in\mathbb Cx^{s-1}\). At \(s=2\), the three-single and paired-degree-two sources are absent, and (18) alone gives this conclusion.

For \(s\ge5\), use the upper \(P_H^{2s+3}\) channel. Its body string length is \(s-3\); only paired positions of size two and three occur, and their quotient relation is

\[
B_{123}=(s-3)B_{ij}.
\]

Substitution of (20), with \(w=x^{-1}x_\varnothing\), gives

\[
\Pi\bigl((\gamma_i+\gamma_j+(A-1)\gamma_k)w\bigr)=0,
\qquad \{i,j,k\}=\{1,2,3\}.
\]

The coefficient matrix has eigenvalues \(s\) and \(s-3\), so the upper one-gamma row forces \(w\in\mathbb Cx^{s-2}\). Again \(x_\varnothing\in\mathbb Cx^{s-1}\).

Equations (20) now say exactly that \(h\in\mathbb CD\). This proves (14). Every coefficient condition used is a nonempty rank open in the same actual slice; coordinate, sum, and difference coefficient maps are surjective, so their pullbacks intersect.

## Full residual in the upper range

Assume \(s\ge4\). In a sector of \(I\) with \(k\) single planes, the body degrees of \(b,r\) are

\[
2s-6+k,\qquad 4s-5+k.
\tag{21}
\]

In a sector containing a paired plane, the cubic coefficient part vanishes. Thus \(\beta b=xr\) gives \(r=\gamma_0b+\rho\), with \(x\rho=0\), after a fixed exterior sign is absorbed. Its ambiguity belongs to \(I\cap T\); it disappears only after passage to the quotient by that space.

At \(\delta=0\), the \(k=2\) equation (16) becomes

\[
\Pi\!\left[
\gamma_0(xh_1+b-Ah_0)+\gamma_1h_0
\right]=0.
\]

The two-gamma row gives \(h_0=0\) and \(b=-xh_1\). The gauge (12), followed by (14) in this block, removes the sector.

For \(k=1\), the first expression of (17) acquires the term \(xb\). The three-row conclusion is

\[
h_0=xv,\qquad h_a=h_b=Av,\qquad
xh_{ab}+b=A(s-2)v,\qquad v\in\Lambda^{2s-5}H.
\tag{22}
\]

The antisymmetric upper channel contains no contribution from \(\gamma_0b\). It gives

\[
\Pi\bigl((\gamma_a-\gamma_b)v\bigr)=0
\quad\text{in }x^{s-3}P_H^{2s+2}.
\]

This one-gamma row is injective on the entire odd source, so \(v=0\), and \(b\) is divisible by \(x\). The gauge and (14) again remove the sector. The resulting minimum-kernel condition in the full \(\{1,2\}\) block is a nonempty rank open after the delta coefficients are restored.

It remains to handle \(\{0,3\}\). Let \(b_0\in\Lambda^{2s-6}H\) be the all-paired coefficient of \(b\), and let

\[
b_\sigma\in\Lambda^{2s-3}H,\qquad
h_\sigma\in\Lambda^{2s-5}H
\]

be its three-single coefficients and those of \(h\). Set

\[
g_\sigma=xh_\sigma+b_\sigma,\qquad
z=x^3h_{123}+x^2b_0.
\tag{23}
\]

The all-paired equation in \(\beta b=xr\) is

\[
xr_0=x\gamma_0b_0+\sum_\sigma\delta_\sigma b_\sigma.
\tag{24}
\]

Hence, in the projected lift equation, the contribution of \(r_0\) combines with the cubic term on \(h\) as
\(x^{-1}\sum_\sigma\delta_\sigma g_\sigma\).
This is division on the relevant nonzero body string; existence comes from (24), and its ambiguity is discarded only modulo \(I\cap T\).

The middle-channel differences remain (18). Put

\[
v=x^{-1}x_\varnothing,\qquad
w=x^{-1}y,\qquad t=x^{-1}z.
\]

They are honest elements of \(\Lambda^{2s-4}H\), using low-degree injectivity and the divisibility already present in their definitions. The upper channel gives

\[
\Pi\!\left[
\gamma_0(t-(A-2)w)+\Gamma w
-A(A-2)(\gamma_i+\gamma_j)v
+\sum_\sigma\delta_\sigma g_\sigma
\right]=0
\tag{25}
\]

for each pair \(\{i,j\}\), with target \(x^{s-3}P_H^{2s+3}\).

Subtract two equations. The entire delta row cancels, and \(A(A-2)\ne0\). The upper one-gamma injection therefore gives \(v\in\mathbb Cx^{s-2}\). Subtract the corresponding forced scalar multiple of \(D\) from \(h\). This sets \(x_\varnothing=x_i=0\).

Equation (25) is now exactly (3), with the same actual coefficients \(\gamma_0,\Gamma,\delta_\sigma\). It yields

\[
w,\ t-(A-2)w\in\mathbb Cx^{s-2},
\qquad
g_\sigma\in x^{s-2}H.
\tag{26}
\]

Therefore every \(b_\sigma=g_\sigma-xh_\sigma\) is divisible by \(x\). Also \(z=xt\in\mathbb Cx^{s-1}\subset x^3\Lambda H\), since \(s\ge4\). Equation (23) and low-degree injectivity of \(x^2\) give \(b_0\in x\Lambda H\).

We have proved \(b\in xI^{q-5}\). Apply the gauge to make \(b=0\). Then \(xr=0\), so \(r\in I\cap T\), and (14) gives \(h\in\mathbb CD\) and \(r=0\). Undoing the gauge proves \(K_\beta=F_\beta\) for \(s\ge4\).

## Residual at the endpoint

For \(s=1\), \(I^{q-3}=I^2=0\). Every component of \(r\in I^{2q-5}=I^5\) has body degree at most two, and \(x\) is injective in those degrees on the six-dimensional body. Thus \(xr=0\) forces \(r=0\). The remaining scalar \(h\) is precisely \(\mathbb CD\). In this case \(K_\beta=F_\beta\) for every coefficient.

Suppose \(2\le s\le3\). Modulo the gauge, the three-single coefficients of \(b\) lie in \(P_H^{2s-3}\). The all-paired component of \(\beta b=xr\), reduced modulo \(x\), is

\[
\Pi_{P_H^{4s-3}}\sum_\sigma\delta_\sigma b_\sigma=0.
\]

The endpoint row (4) forces these primitive residues to vanish. Thus the whole three-single part of \(b\) is divisible by \(x\).

The \(k=2\) equation above still gives \(b=-xh_1\). For \(k=1\), the coefficient of \(b\) is absent when \(s=2\). At \(s=3\), (22) has \(v\in H\); the antisymmetric one-gamma row to \(P_H^{2s+2}\) is injective, and again gives \(b\in x\Lambda H\). As before, the \(\{1,2\}\) block is first proved at \(\delta=0\) and then retained on a rank open.

The all-paired coefficient \(b_0\) is absent when \(s=2\). At \(s=3\), it is scalar. Gauge away every already divisible part of \(b\). The middle differences give \(x_i=2x_\varnothing\) and \(x_{ij}=y\). Since \(h_{123}\) is absent, the modified top amplitude is \(z=x^2b_0\). The remaining middle mixed row has

\[
U=z-2y+4x_\varnothing,\qquad V=y-2x_\varnothing,
\]

and the eight delta sources are now \(h_\sigma\in H\). The middle row is injective, so \(U=V=0\), whence \(z=0\) and \(b_0=0\).

Thus \(b\) is divisible by \(x\) at both endpoints. The gauge and (14) finish the proof of \(K_\beta=F_\beta\).

All conditions just used are nonempty opens in the same irreducible slice (11). In particular the paired-block open contains a point with \(\delta=0\), while the endpoint row uses the independently variable actual delta coefficients. Their opens intersect.

## Full coefficient open and independent primitive

The equations (9) form a matrix polynomial in the unrestricted coefficient \(\beta\). The constant-dimensional forced subspace (10) lies in its kernel for every \(\beta\). The slice witness attains its dimension, so

\[
K_\beta=F_\beta
\tag{27}
\]

holds on a nonempty open of the full space \(\Lambda^qW\).

We intersect this with three further generic coefficient conditions: multiplication by \(\beta\) is injective through degree \(q-2\), and

\[
\begin{aligned}
\beta\eta_i b=0&\Longrightarrow\eta_i b=0
&&\text{for }b\in\Lambda^{q-3}W,\\
\beta\eta_i\eta_j h=0&\Longrightarrow\eta_i\eta_jh=0
&&\text{for }h\in\Lambda^{q-5}W.
\end{aligned}
\tag{28}
\]

These are nonempty full-coefficient opens. The ordinary exterior tensor coefficient-injection criterion is

\[
\frac{\binom np}{\binom nq}
+\frac{\binom np}{\binom n{p+q}}<1.
\]

For the first condition take \((n,p)=(3q-3,q-2)\); its slope is \((3q-2)/[2(2q-1)]<1\). The two quotient conditions in (28) take \((n,p)=(3q-5,q-3)\) and \((3q-7,q-5)\). Their slopes are respectively

\[
\frac{q}{4(2q-3)}+\frac{q-2}{2(q-1)}<1,
\]

\[
\frac{q(q-4)}{8(2q-5)(2q-3)}
+\frac{(q-3)(q-4)}{4(q-1)(2q-3)}<1.
\tag{29}
\]

Restriction of the original coefficient to each coordinate quotient is surjective. These opens can therefore be intersected with (27) in the full coefficient space; no claim that they meet the special slice is needed.

Let \(a\in\Lambda^qW\) satisfy the four boundary equations

\[
LDa=\beta b_0,\qquad \eta_iDa=\beta b_i,\qquad
b_i\in\Lambda^{q-3}W.
\tag{30}
\]

The primitives \(b_0,b_1,b_2,b_3\) are independent at this point. Multiplying the \(i\)-th pair equation by either basis vector of \(U_i\), and using coefficient injectivity in degree \(q-2\), gives \(b_i=\eta_i h_i\) with \(h_i\in\Lambda^{q-5}W\).

Comparison of two pair equations, followed by (28), gives
\(\eta_i\eta_j(h_i-h_j)=0\).
These coordinate relations glue to a single \(h\) with \(\eta_i h=\eta_i h_i\): for each monomial avoiding both planes, its two relevant coefficients agree.

Set

\[
r=Da-\beta h,\qquad b=b_0-Lh.
\]

Then \(r\in I\), \(\beta b=Lr=xr\), and the first quotient condition in (28) gives \(b\in I\). Thus \((b,r,h)\in K_\beta\). By (27),

\[
b=xu,\qquad r=\beta u,\qquad h=-u+Dc.
\]

Consequently \(Da=D\beta c\). Lefschetz injectivity of \(D\) on \(\Lambda^qW\) yields

\[
\boxed{\quad a=c\beta.\quad}
\tag{31}
\]

This proves ambient boundary alignment without assuming that \(a\) is a \(\beta\)-cycle.

Finally, since \(\eta_i^2=0\),

\[
(L+\eta_i)^s=L^s+sL^{s-1}\eta_i.
\]

All four forms in (2) are symplectic, and their powers span exactly the four witness multipliers in (30). On the coefficient-injection open, the source and target quotients in (1) are vector bundles of constant rank. Injection is therefore open in the full joint coefficient and quadric parameter space. The actual witness proves that this open is nonempty, establishing (1) for generic four symplectic powers.

## Vertical application

Let \(R=W\oplus\mathbb Cz\), \(\dim R=3q-2\), and let \(\gamma=\beta+z\alpha\). Assume \(\beta\) lies in the full coefficient open above. The map

\[
H_\beta^q\longrightarrow H_\gamma^{q+1},
\qquad [y]\longmapsto[zy]
\]

is injective: a boundary \(\gamma(v+t z)\) with zero component on \(W\) has \(\beta v=0\), hence \(v=0\), and its vertical component is a scalar multiple of \(\beta\).

For \(F\in\Lambda^{q-3}W\), if \(Fzy=\gamma(b+zc)\), then \(\beta b=0\) with \(b\in\Lambda^{q-2}W\). Coefficient injectivity forces \(b=0\), so \(Fy\) is a \(\beta\)-boundary. Conversely every such boundary lifts vertically. Thus the four powers proved above eliminate the entire vertical common kernel inside \(H_\gamma^{q+1}\).

This vertical conclusion does not yet eliminate a general odd-dimensional class with a nonzero \(W\) component. That remaining sector requires a separate argument.
