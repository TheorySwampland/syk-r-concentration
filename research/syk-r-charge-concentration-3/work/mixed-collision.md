# Reciprocal cluster coordinates and a uniform mixed rank gain

Date: 2026-10-28. Status: proved by the derivation below; independent review pending.

The actual projected-power collision family admits reciprocal coordinates in which one whole cluster varies linearly while the primitive multiplier G stays fixed. This gives corrected second normals on the middle and one-step highest primitive types. Their two-copy diagonal is uniformly invertible, and the mixed C/D terms are triangular in the primitive index. Their ranks therefore add for one actual simultaneous splitting of both clusters.

Here q is an auxiliary collision parameter, not the odd interaction order in RC. The original projected-power degree is $p=q+1$. No full determinant or complete RC range is claimed.

## Rank statement

Retain the actual three-cluster base, the reduced square $\mathcal S_H$, its size $s_q$, and its full base-kernel dimension $\mathcal K_q$ from [the preceding collision proof](collision-family.md). Put

$$
\mu_m(j)=\binom mj-\binom m{j-1},\qquad
\rho_{q,i}=\operatorname{rank}_{\rm gen}\left(f_v^2:P_i(T_q)\to P_{i-2}(T_q)\right).
\tag{1}
$$

For $q=2s\ge4$, define

$$
\mathcal G_{2s}
=2\sum_{i=2}^{s-1}\rho_{2s,i}\mu_{4s}(2s-i)
+\rho_{2s,s}\bigl[\mu_{4s}(s)-\mu_{4s}(s-1)\bigr].
\tag{2}
$$

For $q=2s+1\ge5$, define

$$
\mathcal G_{2s+1}
=2\sum_{i=2}^{s-1}\rho_{2s+1,i}\mu_{4s+2}(2s+1-i)
+\rho_{2s+1,s}\left[2\mu_{4s+2}(s+1)-\mu_{4s+2}(s)\right].
\tag{3}
$$

The inherited first-normal rank is

$$
R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1),\qquad
R_{2s+1}=\mu_{2s+1}(s)\mu_{4s+2}(s).
\tag{4}
$$

Then one actual mixed cluster family proves

$$
\boxed{
\operatorname{rank}_{\rm gen}\mathcal S_H
\ge s_q-\mathcal K_q+
\begin{cases}
2R_q+\mathcal G_q,&q\text{ even},\\
R_q+\mathcal G_q,&q\text{ odd}.
\end{cases}}
\tag{5}
$$

The original projected-power square consequently satisfies

$$
\boxed{
\operatorname{rank}_{\rm gen}M
\ge\binom{3q+2}{q}-\mathcal K_q+
\begin{cases}
2R_q+\mathcal G_q,&q\text{ even},\\
R_q+\mathcal G_q,&q\text{ odd}.
\end{cases}}
\tag{6}
$$

The new gain $\mathcal G_q$ is positive for every $q\ge4$. The even case retains the preceding bare-source second gain; the odd case uses both the full surviving middle/highest graph and the highest-only first-normal kernel at its boundary. The independent highest-source calculation is proved in [the two-copy second-normal note](highest-mixed-second.md).

The ranks in (1) are explicit. By the pinned [weighted-lowering theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md),

$$
\rho_{q,i}=\mu_q(i)-B_{q,i,2},
\tag{7}
$$

where $B_{q,i,2}$ counts length-q nearest-neighbor walks from 0 to $q-2i$ constrained to $[0,q-2i+1]$. Equivalently,

$$
B_{q,i,2}=\sum_{m\in\mathbb Z}
\left[\binom q{i+m(q-2i+3)}-\binom q{i-1+m(q-2i+3)}\right].
$$

In particular,

$$
\rho_{2s,s}=\mu_{2s}(s)-1,\qquad
\rho_{2s+1,s}=\mu_{2s+1}(s)-2^s.
\tag{8}
$$

The second formula follows because the confined walk has height one at every odd time and either zero or two at each positive even time. Here $\mu_{2s}(s)=\operatorname{Cat}_s$ and $\mu_{2s+1}(s)=\operatorname{Cat}_{s+1}$; the Catalan ratio $(4m+2)/(m+2)>2$ for $m>1$, starting with $\operatorname{Cat}_3=5>4$, proves both ranks positive for $s\ge2$. Also

$$
\mu_{4s}(s)-\mu_{4s}(s-1)
=\frac{2(2s^2+2s+1)}{(3s+1)(3s+2)}\binom{4s}{s}>0,
$$

which proves the asserted positivity in (2)–(3). The published Cox–Nagata input to (7) is inherited with the actual-operator duality and generic-coordinate normalization established in the cited note; it is not replaced by a maximal-rank assumption.

## Actual reciprocal factorization

Let $T=T_{3q}$, split its sites into C and D of sizes q and $2q$, and write $X=L_C$, $Y=L_D$, $L=X+Y$. Keep all D weights equal to

$$
d=-\frac2{q+2}.
$$

Let the C weights $a_i$ vary, and set

$$
b_i=a_i-d,\qquad K=\prod_{i\in C}b_i,\qquad t_i=b_i^{-1}.
\tag{9}
$$

Work on the nonempty chart $K\ne0$. Let

$$
G_0=\pi_q(X^q),\qquad
\sigma_q=-\frac{4(q+1)}{(q+2)^2},
$$

$$
G=\pi_q(W^q),\qquad
H=\sigma_q^{-1}S_{2,q+1}(W^{q+1}).
$$

The normalization of H is exactly that of the preceding collision proof. The following identity holds throughout this actual C-weight family:

$$
\boxed{
G=KG_0,\qquad
H=G\ell_t,\qquad
\ell_t=\sum_{i\in C}t_i z_i+
\frac{q+2+\sum_{i\in C}t_i}{2(q+1)}Y.}
\tag{10}
$$

Thus, after dividing all four augmented target rows by the common nonzero scalar K, the family has fixed $G_0$ and H equal to $G_0\ell_t$, linear in the reciprocal coordinates.

### Derivation

Translation invariance of primitive projection reduces G to the projected qth power supported on the q C sites. Hence $G=KG_0$. The degree-$(q+1)$ primitive projected power vanishes identically on this family.

Use the actual coefficient decomposition from the preceding proof:

$$
H=\sigma_q^{-1}\left(
U_++\frac{2(q+1)}{q(q+2)}L\mathscr RG
+\frac{q}{(q+2)^2(q+3)}L^2\mathscr R^2J\right),
$$

$$
J=\pi_{q-1}(W^{q-1}),\qquad
\mathscr R=\sum_iw_i-\sum_iw_i^2\partial_{w_i}.
\tag{11}
$$

On the present family, $U_+=0$ and $\mathscr RG=qdG$. For the latter identity, translation invariance replaces the sum of D derivatives by minus the sum of C derivatives, so

$$
\mathscr RG=\left(\sum_Ca_i+2qd-\sum_C(a_i+d)\right)G=qdG.
$$

This makes the middle term of (11) exactly LG.

Write $P_i=\prod_{j\in C\setminus\{i\}}b_j$. Before primitive projection, the coefficient of $z_{C\setminus\{i\}}$ in J is $(q-1)!P_i$. Direct application of $\mathscr R$ gives $(a_i+(q+1)d)P_i$. For the second application use

$$
\left[\sum_i\partial_{w_i},\mathscr R\right]J=(q+2)J.
$$

It gives the coefficient

$$
(q+1)d(2a_i+qd)P_i
=2(q+1)d(b_i-1)P_i
$$

in $\mathscr R^2J$. Put $c_i=(b_i-1)P_i$. The normalized lowest primitive coefficient of H is therefore

$$
\frac{q}{(q+2)(q+3)}\,
\pi_{q-1}\left((q-1)!\sum_i c_i z_{C\setminus\{i\}}\right).
\tag{12}
$$

For every coefficient vector c, the exact consecutive-primitive identity is

$$
\boxed{
L^2\pi_{q-1}\left((q-1)!\sum_i c_i z_{C\setminus\{i\}}\right)
=-\frac{(q+2)(q+3)}qG_0
\left(\sum_i c_i z_i+\frac{\sum_i c_i}{2(q+1)}Y\right).}
\tag{13}
$$

For the constant vector this is the inherited consecutive-primitive identity. For a centered vector, the primitive projector gives the coefficient series $(1+x)^{-q-3}$, while multiplication by $L^2$ multiplies it by $(1+x)^2$. This gives $(1+x)^{-q-1}$, the coefficient series of $G_0$, with the scalar displayed in (13). Terms past the C capacity vanish. Constant and centered vectors span the whole coefficient space, proving (13).

Combining (12)–(13) with LG and using $c_i=K(1-t_i)$ gives (10).

## The linear C direction

Take a centered vector v on C and set $t_i=1-\epsilon v_i$. The normalized actual family is exactly

$$
G=G_0,\qquad H=G_0(L-\epsilon Z_v),\qquad
Z_v=\sum_{i\in C}v_i z_i.
\tag{14}
$$

It has no second or higher coefficient. Define

$$
g_0=\frac{(-1)^qq!}{(q+2)_q},\qquad
g(x)=\sum_{r\ge0}(-1)^r\binom{q+r}{r}x^r,
$$

$$
j(x)=\sum_{r\ge0}(-1)^r\binom{q+r+2}{r}x^r.
$$

These series are used only up to the available C degree. In homogeneous notation, the actual first coefficients are

$$
H_1=-Z_vG_0,
$$

$$
(fH)_1=-2(q+1)g_0Z_vL\,j(X,Y),\qquad
(f^2H)_1=-2(q+1)(q+2)g_0Z_v\,j(X,Y),
\tag{15}
$$

where $j(X,Y)=\sum_r(-1)^r\binom{q+r+2}{r}X^rY^{q-2-r}$. These follow either from (11) or by the same primitive string lowering as before. In particular, the second normal below comes entirely from the source correction to this linear family.

## Universal first correction on a middle type

Take

$$
\xi\in P_i(T_C),\qquad\eta\in P_{q-i}(T_D),\qquad
A=q-2i,\quad B=2i=q-A.
$$

The old middle kernel vector is

$$
x_0=(L\xi\eta,c_v\xi\eta),\qquad c_v=q^2/4.
\tag{16}
$$

For string capacities a,b, denote the primitive lift normalized at its highest Y term by

$$
K_r(a,b)=\sum_{h=0}^r(-1)^h\binom rh
\frac{(b-r+1)_h}{a^{\underline h}}X^hY^{r-h}.
\tag{17}
$$

The C-lowering component of the first correction is on the primitive pair $f_v\xi\otimes\eta$, with capacities $A+2,B$. It is

$$
x_1^{\downarrow}=
\left(u_qK_2+v_qLK_1+t_qL^2,\ b_qK_1\right)
(f_v\xi\otimes\eta),
\tag{18}
$$

where the K factors in (18) use capacities $A+2,B$, and

$$
\boxed{
u_q=\frac{11q^2+14q+4}{q^2(q+1)(2q+1)},\quad
v_q=-\frac{17q^2+26q+8}{q^2(q+2)(2q+1)},}
$$

$$
\boxed{
t_q=\frac{3q+2}{q(q+1)(q+2)},\qquad
b_q=-\frac{q}{4(2q+1)}.}
\tag{19}
$$

These coefficients are independent of A. They satisfy

$$
\mathfrak A_0x_1^{\downarrow}
=-\operatorname{pr}_{i-1,q-i}(\mathfrak A_1x_0).
\tag{20}
$$

Here $\mathfrak A$ is the exact augmented operator in the preceding proof, and the projection selects the indicated separate primitive pair. Any degree-preserving part of the first correction cannot contribute to a subsequent drop of two in the C index.

### Four-row verification

Put

$$
d_1=(A+1)(A+2),\quad
N_A=(2A+3)q+2A+2,\quad
\gamma_A=g_0(-1)^A\binom{q+A}{A}.
$$

Use the rows consisting of a1, the two bottom-even positions, and the odd position. After multiplying by $d_1/\gamma_A$, the old block on $(K_2,LK_1,L^2,K_1^{\rm odd})$ is

$$
\begin{pmatrix}
-q^2(2q+1)&-q^2(2q+1)&-(3q+2)q(q-1)/2&0\\
0&-c_vN_A&-(q+1)^2q(A+2)&N_A\\
0&2c_v(q+1)(q+A+1)&(q+1)^2q(q+A+1)&-2(q+1)(q+A+1)\\
0&0&0&q(2q+1)
\end{pmatrix}.
\tag{21}
$$

The first derivative in these same coordinates is

$$
\begin{pmatrix}
-(3q+2)/2\\-(q+1)A\\(q+1)(q+A+1)\\q^2/4
\end{pmatrix}.
\tag{22}
$$

The product of (21) with the column in (19) is minus (22). All denominators are nonzero for the stated range. This supplies an actual first source lift, not a replacement by an arbitrary block.

The lowering coefficients used here are the exact Boolean identities from the preceding proof:

$$
\operatorname{pr}_{X^2P_{i-1}}(Z_v\xi)
=-\frac{X^2f_v\xi}{(A+2)(A+1)}.
\tag{23}
$$

They follow from the three-term commutator expansion of $e^{tf_C}Z_ve^{-tf_C}$, so no deletion-as-derivation rule is used.

## A nonzero second-normal coordinate for every middle type

Assume $i\ge2$. The second C-lowering target is

$$
P_{i-2}(T_C)\otimes P_{q-i}(T_D),
\tag{24}
$$

with capacities $A+4,B$ and total primitive index $q-2$. In the odd row, use the two positions with C exponents $A+3,A+4$.

Only the old odd source contributes to that row. Its K2 column, with the factor $\gamma_A$ removed, is

$$
\frac{2q(2q+1)}{D_A}
\begin{pmatrix}
-M_A\\(q+1)(q+A+1)
\end{pmatrix},
$$

$$
D_A=(A+1)(A+2)(A+3)(A+4),\qquad
M_A=(A+3)q+A+1.
\tag{25}
$$

Therefore the functional

$$
\Lambda_A=\bigl((q+1)(q+A+1),\ M_A\bigr)
\tag{26}
$$

annihilates the entire old image in that pair type.

The actual second coefficient is $\mathfrak A_1x_1$, since (14) is linear. Its odd row depends only on $b_qK_1$ in (18). Applying (23) once more, its two positions are

$$
\gamma_A\frac{b_q}{D_A}
\begin{pmatrix}
-N_A\\2(q+1)(q+A+1)
\end{pmatrix}
(f_v^2\xi\otimes\eta).
\tag{27}
$$

Since $2M_A-N_A=3q$, equations (19), (26), and (27) give

$$
\boxed{
\Lambda_A[\mathfrak A_1x_1]
=-\gamma_A\frac{3q^2(q+1)(q+A+1)}{4(2q+1)D_A}
(f_v^2\xi\otimes\eta).}
\tag{28}
$$

Every scalar factor in (28) is nonzero. This is a corrected normal in the actual old cokernel. It includes the inverse of the old block through (18), rather than testing the uncorrected second coefficient, which is zero along (14).

The inherited first-normal image has total primitive index $q-1$, whereas (24) has index $q-2$. Thus (28) also survives the first-normal quotient.

## The independent highest-source normal

When $A\ge1$, the same pair also has the one-step highest old kernel source

$$
\left(K_1(A,B)\xi\eta,0\right).
$$

The [complete highest calculation](highest-mixed-second.md) gives its first correction and constructs a bottom-row functional $\Theta_A$ that annihilates the full old bottom image. The relevant first odd-source correction is zero. In the actual old-cokernel coordinates $(\Lambda_A,\Theta_A)$, the middle and highest second normals have the exact common factorization

$$
\boxed{
Q_C^{(2)}\big|_{(m,h)}
=\gamma_A\frac{(q+1)(q+A+1)}{qD_A}
\begin{pmatrix}
-\dfrac{3q^3}{4(2q+1)}&0\\[4pt]
13q+6&6(2q+1)
\end{pmatrix}
\otimes(f_v^2\otimes\mathrm{id}).}
\tag{28a}
$$

Its scalar determinant, excluding $\gamma_A^2$, is

$$
-\frac{9q(q+1)^2(q+A+1)^2}{2D_A^2}\ne0.
\tag{28b}
$$

Thus both source copies contribute independently whenever they exist. The separate proof supplies the full old-image quotient, rather than inferring independence from two nonzero raw coefficients. At $A=0$ the highest source is absent, and only (28) is used.

## Simultaneous C and D splitting

Now use the actual two-parameter family

$$
a_i=d+(1-\epsilon v_i)^{-1}\quad(i\in C),\qquad
a_j=d+\delta w_j\quad(j\in D),
\tag{29}
$$

with v and w centered in their own clusters. The scalar normalization used in (10) is an invertible analytic row operation near zero and does not alter any normal rank. Set $\epsilon=\delta$ after computing the two-variable coefficients.

A first weight derivative changes a separate primitive index by at most one. To map an old middle type of total index q to the target (24), a second coefficient must lower the total index by exactly two. Hence its only possible contributions are:

* C² from source index i;
* CD from source index $i-1$;
* D² from source index $i-2$.

The same support statement holds for the source-correction term: the base inverse preserves the pair type, and each of its two adjacent derivatives changes the index by at most one. Thus, after applying the available old-cokernel coordinates, the second-normal matrix from the middle/highest source pairs to these targets is triangular in i, with diagonal (28a); at the even top boundary it has the single diagonal (28). Unknown mixed off-diagonal blocks do not enter its determinant.

For each i, choose a source complement on which $f_v^2$ has rank $\rho_{q,i}$, and choose corresponding target coordinates. One generic centered v realizes all these ranks simultaneously by the inherited theorem. The D direction can independently be chosen on the simultaneous open needed for the inherited first normal and, when q is even, the earlier bare-source second normal. The diagonal rank contributions then add by the triangular determinant.

### Even boundary

If $q=2s$, the middle type at $i=s$ contributes to the first D normal through

$$
\mathrm{id}_{P_s(T_C)}\otimes f_w:P_s(T_C)\otimes P_s(T_D)
\longrightarrow P_s(T_C)\otimes P_{s-1}(T_D).
$$

To avoid reusing its first-normal source, restrict its new second source to

$$
P_s(T_C)\otimes\ker f_w.
$$

The D map is generically surjective, so this contributes the last term of (2). All lower middle/highest pairs have zero first normal and contribute twice their full terms by (28a). The previously proved bare-source second gain has total target index $q-1$, so it is disjoint from all the new index-$(q-2)$ targets. This proves the even addition in (5).

### Odd boundary

If $q=2s+1$, there is also a one-step highest old-kernel copy on the same boundary pair $P_s(T_C)\otimes P_{s+1}(T_D)$. In the inherited normalization its first D normal is

$$
g_0(\mathrm{id}\otimes f_w)(\mu(q)v+\nu(q)u),\qquad\nu(q)\ne0.
\tag{30}
$$

Here v denotes the middle coordinate and u the normalized one-step highest coordinate; these are source coordinates, not the C direction in (29). The exact scalars and source normalization are in the pinned [three-cluster calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-three-cluster-normal.md), equations (23)–(26).

Use the full kernel graph $u=-\mu(q)v/\nu(q)$ together with the highest-only subspace $(0,u)$ for $u\in P_s(T_C)\otimes\ker f_w$. The graph's middle coordinate is unrestricted. The one-step highest source has initial odd coordinate zero. Its first C derivative consequently has zero odd row, and the nonzero old odd column in the one-lowering target forces the relevant first odd-source correction to vanish. Therefore its C² contribution to (26) is zero. The graph preserves the middle detector (28) exactly, while $\Theta_A$ independently detects the highest-only kernel by (28a).

Their CD and D² contributions only enter later triangular rows, as in the preceding support argument. The D lowering is generically surjective, so the two pieces together contribute

$$
\rho_{q,s}\left[\mu_{2q}(s+1)+\dim\ker(f_w|_{P_{s+1}(T_D)})\right]
=\rho_{q,s}\left[2\mu_{2q}(s+1)-\mu_{2q}(s)\right].
$$

A complement in the highest source supplies the inherited first-normal rank independently of both pieces. All interior middle/highest pairs contribute their doubled terms by (28a), proving (3) and the odd addition in (5).

Finally, selecting the old maximal minor, a first-normal minor, the previous even bare second minor when present, and the triangular new second minor gives a nonzero actual minor of the asserted size. The established identity-block eliminations transfer it to $\mathcal S_H$. The inherited rescaling of the original pair-splitting matrix has the augmented matrix as its triangular limit, yielding (6).

## Remaining mechanism

The new rank sum detects parts of every middle and available one-step highest primitive type with $i\ge2$ while allowing both clusters to split. It does not determine the whole coupled square. The remaining kernels of these two-copy symbols and the bare highest types still require their actual quotient normals.

The reciprocal factorization makes the C contribution a controlled linear matrix family. It supplies a concrete recurrence: lift a surviving source through the old image, apply the same linear C coefficient, and quotient by every lower normal image. Two completed higher calculations show why that last quotient matters. The [bare third normal](bare-mixed-third.md) is an explicit combination of the middle and highest C² normals in its maximal three-C-lowering channel. The [top residual through order four](fourth-collision-residual.md) likewise has its entire fourth old-cokernel vector in the existing second-normal image. Neither coefficient supplies an additional rank gain. Genuinely mixed higher channels remain the next target.

The only symbolic computation used for the present theorem was rational simplification of the four-row first lift and the boundary coordinate. The formulas (21)–(28) provide their uniform algebraic verification. No finite-parameter exterior matrix or numerical rank certificate was used.
