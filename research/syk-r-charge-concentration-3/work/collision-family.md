# A second collision normal for every even parameter

Date: 2026-10-28. Status: proved by the derivation below; independent review pending.

For every even $q=2s\ge2$, the actual three-cluster degeneration in the inherited projected-power route has a second generic rank gain equal to its known first gain. The new contribution comes from the bare highest primitive source and includes the forced first-order odd-source correction. If $\mathcal S_H$ is the inherited reduced square, then

$$
\operatorname{rank}_{\mathrm{gen}}\mathcal S_H
\ge s_q-\mathcal K_q+2R_q,
\qquad
R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1).
\tag{1}
$$

Consequently the original projected-power square at $p=q+1$ satisfies

$$
\operatorname{rank}_{\mathrm{gen}}M
\ge\binom{3q+2}{q}-\mathcal K_q+2R_q.
\tag{2}
$$

The full determinant scalar remains unresolved. These are uniform symbolic rank bounds, not finite-parameter rank certificates or a complete RC range.

## Source and notation

The dependencies are the pinned research-atlas-cache attempt at commit `3849a09`, specifically its [actual three-cluster normal](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-three-cluster-normal.md), [collision reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-collision-reduction.md), and [weighted-lowering power theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-power.md). Their established conclusions are used with the same actual coefficient family. No new external theorem is imported, and no numerical exterior-algebra computation is needed.

Let

$$
T=T_{3q}=\mathbb C[z_1,\ldots,z_{3q}]/(z_i^2),
\qquad L=\sum z_i,\qquad f=\sum f_i,
$$

where $f_i$ deletes $z_i$ from a squarefree monomial. Let $P_j=\ker(f:T_j\to T_{j-1})$. Split the sites into $C,D$ of sizes $q,2q$, put $X=L_C$, $Y=L_D$, and use the actual base weights

$$
w_C=c=\frac q{q+2},\qquad
w_D=d=-\frac2{q+2}.
\tag{3}
$$

Write $G=\pi_q(W^q)$ and normalize the actual coefficient $S_{2,q+1}(W^{q+1})$ by the fixed scalar $\sigma_q=-4(q+1)/(q+2)^2$; call the result $H$. Thus $H_0=LG_0$ at (3). This is the same fixed normalization as the inherited three-cluster calculation.

The exact augmented map is

$$
\mathfrak A_H(\phi,\beta)
=(a_0,a_1,a_2-G\beta,H\beta),
\quad
(\phi,\beta)\in E\oplus P_q,
$$

$$
E=P_{q+1}\oplus LP_q\oplus L^2P_{q-1},
$$

$$
a_0=H\phi,\qquad
a_1=-\tfrac12\bigl(Hf\phi+(fH)\phi\bigr),
$$

$$
a_2=\tfrac14\bigl(Hf^2\phi+(fH)(f\phi)+(f^2H)\phi\bigr).
\tag{4}
$$

Its independently established eliminations identify it with identity blocks and $\mathcal S_H$, where

$$
s_q=2\left[\binom{3q}{q-2}+\binom{3q}{q-1}\right].
$$

Put $\mu_m(i)=\binom mi-\binom m{i-1}$ in the primitive range and zero elsewhere. The inherited full base kernel has dimension

$$
\mathcal K_q=M_q+Y_q+Z_q,
$$

$$
M_q=\sum_{i=0}^{\lfloor q/2\rfloor}\mu_q(i)\mu_{2q}(q-i),
\qquad
Y_q=\sum_{i=1}^{\lfloor(q-1)/2\rfloor}\mu_q(i)\mu_{2q}(q-i),
$$

$$
Z_q=\sum_{i=1}^{\lfloor q/2\rfloor}\mu_q(i)\mu_{2q}(q+1-i).
\tag{5}
$$

Its bare highest subspace is the direct sum of the pair types with $i+j=q+1$. On the reduced square its value and complete first derivative both vanish, as proved in the source. On the augmented map the first bottom row can instead be an old odd-column image. That image must be canceled before taking the second normal.

## Boundary source and perturbation

Assume $q=2s$. Perturb only the D weights by a centered direction $w=(w_a)_{a\in D}$:

$$
W(\epsilon)=cX+dY+\epsilon Z_w,
\qquad Z_w=\sum_{a\in D}w_az_a,
\qquad \sum_{a\in D}w_a=0,
$$

$$
f_w=\sum_{a\in D}w_af_a.
\tag{6}
$$

The new source is

$$
\mathcal Z_q^{\mathrm{bdry}}
=P_s(T_C)\otimes P_{s+1}(T_D)
\subset P_{q+1}(T).
\tag{7}
$$

Take $u=\xi\eta$ with $\xi\in P_s(T_C)$ and $\eta\in P_{s+1}(T_D)$. Its C string has capacity zero. A second-order D perturbation can reach the target type

$$
\xi f_w^2\eta\in P_s(T_C)\otimes P_{s-1}(T_D),
\tag{8}
$$

whose C capacity is still zero and D capacity is $q+2$.

For a power series, subscripts denote coefficients rather than derivatives:

$$
H=H_0+\epsilon H_1+\epsilon^2H_2+\cdots,
\qquad G=G_0+\epsilon G_1+\epsilon^2G_2+\cdots.
\tag{9}
$$

This convention avoids a hidden factor of two in the second normal.

## Lowest multiplication component

The following elementary identity is useful beyond this specific calculation. On $T_m$, let $\eta\in P_j$ and let $Z_w=\sum w_iz_i$. If the displayed string exists, the component of $Z_w^k\eta$ in $L^{2k}P_{j-k}$ is

$$
\boxed{
\operatorname{pr}_{L^{2k}P_{j-k}}(Z_w^k\eta)
=\frac{(-1)^kL^{2k}f_w^k\eta}
{(m-2j+2k)^{\underline{2k}}}.}
\tag{10}
$$

Indeed, put $H_w=\sum w_i(1-2z_if_i)$. Then

$$
[f,Z_w]=H_w,\qquad [f,H_w]=-2f_w,\qquad[f,f_w]=0,
$$

so

$$
e^{tf}Z_we^{-tf}=Z_w+tH_w-t^2f_w.
$$

Taking the leading coefficient of $t^{2k}$ in its kth power gives

$$
f^{2k}(Z_w^k\eta)=(-1)^k(2k)!f_w^k\eta.
$$

All higher primitive components are killed by this power of $f$, while

$$
f^{2k}L^{2k}\zeta
=(2k)!(m-2j+2k)^{\underline{2k}}\zeta
\quad(\zeta\in P_{j-k}),
$$

which proves (10). No deletion operator is treated as a derivation of Boolean multiplication.

Here the first lowering of $\eta$ has denominator $q(q-1)$, the first lowering of $f_w\eta$ has denominator $(q+2)(q+1)$, and its second lowering has denominator

$$
(q+2)(q+1)q(q-1).
\tag{11}
$$

## Actual second coefficient

Let

$$
g_0=\frac{(-1)^q q!}{(q+2)_q},
\qquad
G_0=g_0\sum_{r=0}^q(-1)^r\binom{q+r}{r}X^rY^{q-r}.
\tag{12}
$$

Only C-degree zero contributes on (7). Moreover, in a coefficient quadratic in $w$, only terms containing $Z_w^2$ can lower the D primitive index by two. Terms containing $Z_{w^2}$ change that index by at most one, and scalar terms preserve it. We record the $Z_w^2$ coefficient modulo these irrelevant components.

For $F_k=\pi_k(W^k)$, translation invariance permits replacing (3) by $W=X$ when differentiating $F_k$. The C-degree-zero coefficient at order two is

$$
[\epsilon^2F_k]_{C=0}
\equiv
\binom k2\frac{(-1)^{k-2}q^{\underline{k-2}}}
{(3q-2k+2)_{k-2}}\,Z_w^2Y^{k-2}.
\tag{13}
$$

In the primitive projector $\sum_r(-1)^rL^rf^r/[r!(3q-2k+2)_r]$, the relevant term deletes all $k-2$ C factors and no D factor. Extra D deletions produce the excluded one-site or scalar terms. Thus (13) follows directly from the actual projector.

For $U_+=\pi_{q+1}(W^{q+1})$ and $J=\pi_{q-1}(W^{q-1})$, equation (13), divided by $g_0$, gives

$$
U_{+,2}: -q(2q-1)(2q+1),
$$

$$
G_2: \frac{q^2(q-1)(2q+1)}2,
$$

$$
J_2^{\mathrm{der}}:
-\frac{(q-1)(q-2)(q+2)(q+3)(2q+1)}{12}.
\tag{14}
$$

The last expression is zero for $q=2$, as it must be because $J$ then has weight degree one.

To recover the actual H coefficients, use its inherited primitive decomposition

$$
H=\sigma_q^{-1}\left(U_++L\frac{2(q+1)}{q(q+2)}\mathscr R G
+L^2\frac{q}{(q+2)^2(q+3)}\mathscr R^2J\right),
$$

$$
\mathscr R=\sum_iw_i-\sum_iw_i^2\partial_{w_i}.
\tag{15}
$$

For the lowest D-index component at order $\ell$ of a translation-invariant homogeneous primitive polynomial of degree $k$, application of $\mathscr R$ multiplies the coefficient by

$$
\lambda_{k,\ell}(c,d)
=(q-k+\ell)c+(2q-k-\ell)d.
\tag{16}
$$

This follows by differentiating its factor $(c-d)^{k-\ell}$ and including $-2d\epsilon\partial_\epsilon$. The remaining term $-\epsilon^2\sum w_i^2\partial_{w_i}$ has only one-site support at order two and cannot lower the D index by two. Applying $\mathscr R$ twice replaces $\lambda^2$ by

$$
\lambda^2-c^2\partial_c\lambda-d^2\partial_d\lambda.
\tag{17}
$$

At (3), $(k,\ell)=(q,2)$ gives $\lambda=4/(q+2)$. At $(k,\ell)=(q-1,2)$, equation (17) gives $-2(q-2)/(q+2)$. Therefore the normalized middle primitive coefficient of H at order two is $-2G_2/q$, and its normalized lowest primitive coefficient is

$$
\frac{q(q-2)}{2(q+1)(q+2)(q+3)}J_2^{\mathrm{der}}.
\tag{18}
$$

Since lowering the three primitive pieces of H gives

$$
fH=qK+2(q+1)LJ_H,\qquad
f^2H=2(q+1)(q+2)J_H,
$$

equations (14)–(18) imply the following actual order-two coefficients, with the factors $g_0Z_w^2$ removed:

| Coefficient | Y power | Scalar |
| --- | ---: | --- |
| $(fH)_2$ | $q-2$ | $-q(q-1)(2q+1)(q^2+8q+4)/12$ |
| $(f^2H)_2$ | $q-3$ | $-q(q-1)(q-2)^2(q+2)(2q+1)/12$ |

The second entry is identically zero at $q=2$ and is then interpreted without the nominal negative Y power.

## Forced first-order correction

The inherited actual first coefficients at C degree zero, with $g_0Z_w$ removed, are

$$
G_1: -q(2q+1)Y^{q-1},
$$

$$
H_1: -\frac{7q^2+10q+4}{4}Y^q,
\qquad
(f^2H)_1: \frac{q^2(q-1)(q+2)}2Y^{q-2}.
\tag{19}
$$

For $u=\xi\eta$ in (7), $a_2(u)_1=\tfrac14(f^2H)_1u$. Equation (10) for $k=1$ gives

$$
a_2(u)_1
=-g_0\frac{q(q+2)}8Y^q\xi f_w\eta
=G_0\beta_1,
$$

$$
\boxed{\beta_1=-\frac{q(q+2)}8\xi f_w\eta.}
\tag{20}
$$

Here $\beta_1\in P_q$, and $H_0\beta_1=LG_0\beta_1=0$ by its pair-index capacity. Consequently the exact augmented lift $(u,\epsilon\beta_1)$ has zero coefficient at order one in every row. Its coefficient at order two is

$$
\boxed{
\left(H_2u,-\tfrac12(fH)_2u,
\tfrac14(f^2H)_2u-G_1\beta_1,H_1\beta_1\right).}
\tag{21}
$$

The terms $-G_1\beta_1$ and $H_1\beta_1$ are both necessary. Formula (21) represents the corrected second normal modulo the old image. Different first-order lifts change its class only by the already extracted first normal.

## Independent second cokernel line

The target pair type (8) has C capacity zero. There is no a0 coordinate. Write the other coordinates $(a_1,b,a_-)$ along

$$
(Y^{q+2},Y^{q+1},Y^{q+2})\xi f_w^2\eta.
$$

The old image is the line $g_0(-(3q+2)/2,(q+1)^2,0)$, so exact old-cokernel coordinates are

$$
\left((q+1)^2a_1+\frac{3q+2}{2}b,\ a_-\right).
\tag{22}
$$

Using (10), (19), and (20), the coefficients in (21), divided by $g_0$, are

$$
a_1=\frac{(2q+1)(q^2+8q+4)}{24(q+1)(q+2)},
$$

$$
b=\frac{(2q+1)(5q^2+4q-4)}{48(q+1)},
\qquad
a_-=-\frac{q(7q^2+10q+4)}{32(q+1)}.
\tag{23}
$$

Thus the corrected second vector in (22), with the common multiplier $g_0\xi f_w^2\eta$ removed, is

$$
v_2=\begin{pmatrix}
\displaystyle\frac{q(2q+1)(19q^3+92q^2+124q+48)}{96(q+1)(q+2)}\\[6pt]
\displaystyle-\frac{q(7q^2+10q+4)}{32(q+1)}
\end{pmatrix}.
\tag{24}
$$

On the middle source $P_s(T_C)\otimes P_s(T_D)$, the inherited first normal in these identical cokernel coordinates is $g_0v_1(\mathrm{id}\otimes f_w)$, where

$$
v_1=\frac{q^2}{16(q+1)(q+2)}
\begin{pmatrix}
-(3q+2)(10q^2+17q+6)\\
7q^2+10q+4
\end{pmatrix}.
\tag{25}
$$

A direct rational simplification gives

$$
\boxed{
\det(v_1,v_2)
=\frac{q^3(2q+1)(7q^2+10q+4)(13q^2+28q+12)}
{768(q+1)(q+2)^2}>0.}
\tag{26}
$$

Therefore the second normal survives the quotient by the first-normal image. The old-image quotient and first-normal quotient have both been retained.

## Rank consequence

The weighted-lowering power theorem gives simultaneous surjectivity

$$
f_w:P_s(T_{4s})\twoheadrightarrow P_{s-1}(T_{4s}),
$$

$$
f_w^2:P_{s+1}(T_{4s})\twoheadrightarrow P_{s-1}(T_{4s}).
\tag{27}
$$

One actual centered direction witnesses both: divide D into two blocks of size $2s$ and give them weights $1,-1$. The theorem's two-block string argument applies to the first map and to the second map at its stable threshold $4s=4(s+1)-4$. No claim about powers of two unrelated operators is used.

The first normal therefore fills one copy of the type (8), of dimension $R_q$. Equations (24)–(27) fill its other cokernel copy at second order from the distinct highest source (7). Choose source complements on which the two surjections in (27) are isomorphisms. After eliminating a nonzero old maximal minor, the first chosen block has leading order one and the second has leading order two. Their leading coefficient determinant is nonzero by (26). Together with the old minor they produce a nonzero actual minor of size

$$
\operatorname{rank}\mathfrak A_{H_0}+2R_q.
$$

This proves (1) after removing the inherited identity blocks. The inherited rescaling of the original pair-splitting family has $\mathfrak A_H$ as its triangular limit, so the same actual minor gives (2). Both rank bounds hold on nonempty Zariski-open subsets of the full relevant weight space.

The D-only direction retains the C collision. It supplies this rank improvement but is not a complete determinant witness. The remaining generic invertibility of $\mathcal S_H$, the projected-power determinant scalar, and RC are still open.

## Continuation boundary

The new mechanism uses the second available cokernel line at the even parity boundary. For odd q the inherited first normal already fills the sole boundary line, so this particular second-order construction cannot supply the same gain. Other highest pair types have no second-order access to an unfilled old-cokernel type through two pure lowerings. Higher corrected normals and mixed C/D splitting are therefore the next requirements for this degeneration.

Only the rational simplifications in (24) and (26) were checked with SymPy. The rank theorem rests on the displayed actual coefficient calculation, quotient correction, and symbolic lowering theorem; no finite-instance exterior matrix was assembled.

## Collective detection and the retained cluster obstruction

The new second normal is jointly faithful on the entire boundary source (7) as the centered D direction varies. Indeed,

$$
f_w^2\eta=0\text{ for every centered }w
\quad\Longrightarrow\quad
f_if_j\eta=0\text{ for all }i\ne j
\quad\Longrightarrow\quad\eta=0.
\tag{28}
$$

Centering does not change $f_w^2$ on a primitive source because $f$ commutes with every $f_w$. The last implication follows coefficientwise: a nonzero coefficient of a monomial of degree $s+1\ge2$ survives deletion of any two of its sites. Quantitatively, in the coefficient inner product,

$$
\sum_{i<j}\|f_if_j\eta\|^2
=\binom{s+1}{2}\|\eta\|^2.
\tag{29}
$$

One may use a fixed functional on the two cokernel coordinates which kills $v_1$ and takes $v_2$ to one. Thus these statements apply to the actual second-normal quotient, with the normalization in (26). They do not assert injection for one direction; its target dimension is smaller than its source dimension. An explicit smaller finite family is developed in [finite jet detection](finite-jet-detection.md).

In fact, no deformation that keeps the whole C cluster equal can make the full original projected-power square injective. This has an exact representation-theoretic obstruction. Keep $q=2s$, $p=2s+1$, and split the original $6s+2$ Boolean sites into C of size $2s$ and its complement B of size $4s+2$. The $S_C$ type $P_s(T_C)$ has C string capacity zero. Its multiplicity spaces in the original source and target are respectively

$$
P_{s+1}(T_B),\qquad (T_B)_{3s+2}\simeq(T_B)_s.
$$

When all C weights agree, the actual multiplication matrix is $S_C$-equivariant. Its source-minus-target multiplicity is

$$
\delta_s
=\mu_{4s+2}(s+1)-\binom{4s+2}{s}
=\frac{s}{s+1}\binom{4s+2}{s}>0.
\tag{30}
$$

Consequently its kernel has dimension at least

$$
\boxed{\mu_{2s}(s)\,\delta_s}
\tag{31}
$$

everywhere on that collision locus, regardless of the weights outside C. In the augmented pair-collision coordinates the same difference is

$$
\delta_s
=\binom{4s}{s+1}-3\binom{4s}{s-1}-2\binom{4s}{s-2}.
\tag{32}
$$

This follows either by Pascal's identity or directly from the C-top domain $P_{s+1}(T_D)\oplus P_s(T_D)^{\oplus2}\oplus P_{s-1}(T_D)$ and its four target rows. Thus combining independent D directions supplies genuine collective detection, but moving the C weights is necessary for a full determinant witness. Equations (28) and (31) are compatible: a collectively faithful family can have a large kernel at each individual parameter.

More generally, for the original square at any $p\ge2$, a cluster of $2r$ equal weights, with $1\le r\le p-1$, forces

$$
\boxed{
\operatorname{corank}M\ge
\mu_{2r}(r)\frac{r}{p-r}
\binom{3p-1-2r}{p-r-1}.}
\tag{33}
$$

On the cluster-top type $P_r(T_{2r})$, put $n=3p-1-2r$ and $j=p-r$. The source and target multiplicities are $\mu_n(j)$ and $\binom n{j-1}$, so their difference is

$$
\binom nj-2\binom n{j-1}
=\frac{r}{p-r}\binom n{j-1}.
$$

This proves (33) by equivariance alone. The case $r=1$ recovers the inherited reflection-hyperplane defect $\kappa_p$; equation (31) is the case $(p,r)=(2s+1,s)$. All complements remain unrestricted, so the obstruction persists to every order of a deformation that retains the indicated cluster.

## Retained higher coefficient setup

There is an exact starting formula for a further D-only calculation on a general bare source. Let

$$
u=\xi\eta,\quad
\xi\in P_i(T_C),\quad
\eta\in P_{q+1-i}(T_D),\quad
A=q-2i.
$$

The forced odd first-order lift remains

$$
\boxed{\beta_1=-\frac{q(q+2)}8\xi f_w\eta}
\tag{34}
$$

for every admissible i, not only the even boundary $A=0$. To see this, the C-degree-A coefficient of the first derivative of J, divided by that of $G_0$, has the extra factor

$$
\frac{(q-A)(q-A-1)}{q(q-1)}.
$$

The D lowering denominator in (10) is exactly $(q-A)(q-A-1)$, so these factors cancel and leave (34).

For $A\ge2$, the two-lowering target pair has total primitive index $q-1$. Its complete old augmented block is square and invertible: the bottom row eliminates the odd source, the remaining lowest-even row eliminates the lowest source, and the two nonzero base maps $G_0u$ and $LG_0v$ fill the two Q coordinates. This is the same nonboundary string calculation used in the inherited first-normal analysis. Let $\operatorname{pr}_k$ select the pair obtained by lowering the D primitive index by k. Then

$$
r_2=\operatorname{pr}_2\left(\mathfrak A_2(u,0)+\mathfrak A_1(0,\beta_1)\right)
$$

has a unique correcting source $x_2$ in that pair type, defined by

$$
\mathfrak A_0x_2=-r_2.
\tag{35}
$$

The maximal three-lowering coefficient that must next be tested is therefore

$$
\boxed{
r_3=\operatorname{pr}_3\left(\mathfrak A_3(u,0)+\mathfrak A_2(0,\beta_1)+\mathfrak A_1x_2\right).}
\tag{36}
$$

Other second-order correction types cannot enter (36), since one further derivative changes their primitive index by at most one. The coefficient must first pass to the old cokernel and then to the quotient by the **second-normal images of the old middle and one-step highest kernel types with this same C index**. For these nonboundary types the first normal is zero, but the second normal on those other source summands has not been eliminated. Computing a nonzero coefficient of (36) modulo only the old image would therefore be insufficient for a third rank gain. The present batch claims no such gain. Equations (34)–(36) retain the same-parameter correction needed to resume that calculation.
