# A decisive secondary bound on a G2 bottom stratum

Date: 2026-10-06. Author: Lacia, `/root/generic_obstruction`. Contributor `/root/generic_obstruction/conormal_factor` independently checked the physical primitive formula, Fano grading, vector evaluation, five independent diagonal conditions, and determinant-fiber dimension argument. The author and contributor are not uninvolved reviewers. Status: complete analytic source, awaiting fresh whole-source review. No numerical rank trial, coefficient search, differential-matrix construction, or certificate replay was performed. The Markdown style skill is applied.

This note proves that the actual secondary codimension closes a genuine deficit in the reviewed sufficient incidence bound on a nonempty open stratum of an actual good principal block. The old block is the seven-variable G2 cubic with one free spectator. Its bottom dimension is $27$, while the two-primary-plus-odd evaluation bound is only $22$. On a nonempty open of bottom classes, the actual secondary solvability locus has codimension at least five. No estimate for the complementary bottom strata and no new concentration parameter is claimed.

## Actual old block

On $V=\langle e_1,\ldots,e_7\rangle$ take

$$
\varphi=e_{123}+e_{145}+e_{167}+e_{246}
-e_{257}-e_{347}-e_{356}.
\tag{1}
$$

The accepted seven-variable calculation gives

$$
H_\varphi^3=U,\qquad H_\varphi^4=U^*,\qquad
\dim U=27,
$$

with every other cohomology group zero. In particular, actual multiplication $\varphi:\Lambda^2V\to\Lambda^5V$ is an isomorphism. Only these seven-variable statements are imported; no doubled-block determinant or Casimir spectrum is used or replayed.

Adjoin a free vector $z$ and put $X=V\oplus\mathbf Cz$, $A=\Lambda X$, $\delta=\varphi$. This is the weighted setup at

$$
q=3,\quad r=1,\quad s=8,\quad\ell=3.
$$

Its actual cohomology is $H_\varphi\otimes\Lambda(z)$, supported in $[3,5]$. The relevant spaces are

$$
H^3=U,\quad
G=H^4=H_\varphi^4\oplus zU,\quad
H^5=zH_\varphi^4,
$$

$$
P=A^2=\Lambda^2V\oplus zV,\qquad Q=A^1=V\oplus\mathbf Cz.
\tag{2}
$$

For a bottom class $a\in U$, write $V a$ for the image of the actual vector evaluation $V\to H_\varphi^4$, $v\mapsto[va]$. On the nonempty open where that evaluation has rank seven,

$$
P_a=\Lambda^2V,\qquad \rho(a)=7,
\qquad L_a=V a\oplus\mathbf Cza,\qquad \epsilon(a)=8.
\tag{3}
$$

Indeed, every old quadratic acts trivially from $H_\varphi^3$ to $H_\varphi^5=0$, while $zv$ acts as $z[va]$. The two summands of the odd evaluation in (3) are independent. The required nonempty rank-seven locus is exhibited explicitly below.

The relative-product term is zero throughout this open. Every $B\in P_a=\Lambda^2V$ kills every bottom class in cohomology, so the $[P_aF_a]$ summand vanishes. Also $Q_a=0$, because $Q$ has dimension eight and its evaluation rank is eight. Hence

$$
u=27,\qquad \rho=7,\qquad \epsilon=8,\qquad\mathcal C_a=0.
\tag{4}
$$

Without a secondary contribution, the pointwise sufficient inequality would read $22\ge27$ and fail. The projective bottom space has dimension $26$, so its dense-stratum test also fails with $22$ alone.

## Actual secondary and derivative quotient

For $B,C\in\Lambda^2V$ and a cycle representative $a\in\Lambda^3V$, let $b,c\in\Lambda^2V$ be the unique primitives

$$
\varphi b=Ba,\qquad \varphi c=Ca.
$$

The secondary class is exactly

$$
\kappa_a(B,C)=[Bc-Cb]\in H_\varphi^4\subset G.
\tag{5}
$$

The incoming quotient in this target is $\varphi V$, and it remains present throughout. The ordinary odd-action quotient of (5) is $H_\varphi^4/(Va)$, since its $zU$ component is zero.

Let

$$
J=\{\iota_v\varphi:v\in V^*\}\subset\Lambda^2V.
$$

Every secondary value with one leg in $J$ lies in $Va$. To check this directly, take $B=\iota_v\varphi$ and choose its primitive $b=\iota_va$. Since $\varphi a=0$, the contraction identity gives $\varphi b=Ba$. Applying the same identity to the other primitive $c$ yields

$$
Bc-C\iota_va
=\varphi\iota_vc+(\iota_vC)a.
\tag{6}
$$

The first term is an actual incoming boundary and the second is an allowed linear action. Thus the projected alternating map descends to $\Lambda^2V/J$ in each primary argument. The seven derivative coordinates in each argument are free coordinates of its zero locus. No arbitrary secondary operator is introduced.

## Fano grading and an explicit bottom class

Label the indices $1,\ldots,7$ by the nonzero elements of $\mathbf F_2^3$, using their binary expansions. Give $e_i$ grade $i$ and exterior monomials the sum of their grades. The seven triples in (1) are precisely the Fano lines, each of grade zero. Thus the differential, its boundary quotient, and its unique degree-two-to-five inverse preserve this finite grading.

Write $\varphi_L$ for the signed monomial in (1) attached to the Fano line $L$. For $S=(S_1,\ldots,S_7)\in\mathbf C^7$, define

$$
a_S=\sum_L\left(\sum_{i\in L}S_i\right)\varphi_L.
\tag{7}
$$

Every such form is a cycle. Indeed, $\Lambda^6V$ has no grade-zero part: its basis monomial missing index $i$ has grade $i\ne0$. The grade-zero part of $H_\varphi^3$ is the seven-dimensional line-monomial space modulo $\mathbf C\varphi$, hence has dimension six.

The map $S\mapsto[a_S]$ is onto that six-dimensional space, with kernel the constant vectors. For if all Fano line sums equal a scalar $c$, then summing all lines gives $3\sum_iS_i=7c$. Summing the three lines through a fixed point $v$ gives $2S_v+\sum_iS_i=3c$, so $S_v=c/3$ for every $v$. Constants plainly map to multiples of $\varphi$.

Use the explicit choice

$$
S_1=S_2=S_4=1,\qquad S_3=S_5=S_6=S_7=0,
\qquad a=[a_S].
\tag{8}
$$

In the line order $123,145,167,246,257,347,356$, its seven signed-line weights are

$$
(2,2,1,2,1,1,0).
\tag{9}
$$

The class is nonzero, since these weights are not constant. For each $v$, $e_va_S$ has grade $v$. Its only possible incoming boundary in that grade is a multiple of $e_v\varphi$. Such proportionality holds exactly when the four weights on lines not containing $v$ are equal. In (9) they are not equal for any $v$. Thus all seven classes $[e_va_S]$ are nonzero. They have distinct grades and are independent, proving the rank-seven assertion used in (3).

All direct old-vector actions on this class have nonzero grade. Consequently grade-zero projection of $H_\varphi^4$ kills $Va$. Also every incoming boundary $\varphi e_v$ has nonzero grade. The grade-zero part of $H_\varphi^4$ is therefore the literal kernel of $\varphi\wedge$ on the seven grade-zero four-monomials, with no incoming quotient. It has dimension six and pairs perfectly with the grade-zero part described after (7).

## Same-grade physical primitive

Fix $v\ne0$. The other six indices partition into the three pairs whose binary sum is $v$. Choose signed pair monomials $\Omega_1,\Omega_2,\Omega_3$ so that the three terms of $\varphi$ containing $e_v$ are

$$
e_v(\Omega_1+\Omega_2+\Omega_3).
$$

The other four line terms contain one index from each pair. Wedge multiplication by any $\Omega_i$ kills each of those four terms. Thus the grade-$v$ part of $\Lambda^2V$ is the span of the three $\Omega_i$, and its derivative direction is their sum. Choose the complementary plane

$$
W_v=\{b_1\Omega_1+b_2\Omega_2+b_3\Omega_3:b_1+b_2+b_3=0\}.
$$

The seven grade components give an actual direct-sum complement

$$
\Lambda^2V=J\oplus\bigoplus_{v\ne0}W_v,
\qquad\dim W_v=2.
\tag{10}
$$

Let $x_i$ be the coefficient of $e_v\Omega_i$ in $a_S$, so $x_i=S_v+\sum_{j\in\text{pair }i}S_j$. For $B=\sum b_i\Omega_i$, its primitive $b=\sum d_i\Omega_i$ is specified by the actual equations

$$
d_i+d_j=b_ix_j+b_jx_i\qquad(i\ne j).
\tag{11}
$$

They follow by multiplying both sides of $\varphi b=Ba_S$ and comparing $e_v\Omega_i\Omega_j$. There are no contributions from the other four lines. Each $d_i$ is half the sum of the two right sides involving $i$ minus the third right side, so this is the unique actual inverse, with all coefficients determined.

For the basis

$$
B=\Omega_1-\Omega_2,\qquad C=\Omega_2-\Omega_3
$$

of $W_v$, substitution into (11) and then (5) gives the literal four-form

$$
d_v(S)=\frac32\bigl((x_1-x_2)\Omega_1\Omega_2
+(x_3-x_1)\Omega_1\Omega_3
+(x_2-x_3)\Omega_2\Omega_3\bigr).
\tag{12}
$$

It is closed, and it has grade zero. For arbitrary $B_v,C_v\in W_v$, the same-grade secondary is $\det(B_v,C_v)d_v(S)$ in these fixed coordinates.

If the two primary grades differ, the secondary has their nonzero sum as grade, and contributes nothing to grade-zero projection. Derivative legs contribute nothing to the quotient by (6). It follows that the complete grade-zero part of the projected secondary is

$$
\sum_{v\ne0}\det(B_v,C_v)d_v(S).
\tag{13}
$$

This retains all primary coefficient choices: the derivative coordinates are accounted for by (6), the remaining fourteen coordinates by (10), and the cross-grade terms are omitted only from this necessary grade-zero vanishing condition.

## Five independent secondary conditions

Pair (12) with $a_T$ from (7). Up to the nonzero orientation factor $\pm3/2$, the resulting scalar is

$$
\det\begin{pmatrix}
1&1&1\\
\sum_{i\in\text{pair }1}S_i&\sum_{i\in\text{pair }2}S_i&\sum_{i\in\text{pair }3}S_i\\
\sum_{i\in\text{pair }1}T_i&\sum_{i\in\text{pair }2}T_i&\sum_{i\in\text{pair }3}T_i
\end{pmatrix}.
\tag{14}
$$

The common additions $S_v,T_v$ disappear from the determinant. Column permutations and orientation signs do not change its zero condition.

For the fixed $S$ in (8), the pair partitions and their $S$ sums are

| $v$ | Pair partition | Pair sums |
| --- | --- | --- |
| $1$ | $23,45,67$ | $(1,1,0)$ |
| $2$ | $13,46,57$ | $(1,1,0)$ |
| $3$ | $12,47,56$ | $(2,1,0)$ |
| $4$ | $15,26,37$ | $(1,1,0)$ |
| $5$ | $14,27,36$ | $(2,1,0)$ |
| $6$ | $17,24,35$ | $(1,2,0)$ |
| $7$ | $16,25,34$ | $(1,1,1)$ |

The seven vanishing conditions (14) are exactly

$$
\begin{aligned}
T_2+T_3&=T_4+T_5,\\
T_1+T_3&=T_4+T_6,\\
T_1+T_2+T_5+T_6&=2(T_4+T_7),\\
T_1+T_5&=T_2+T_6,\\
T_1+T_4+T_3+T_6&=2(T_2+T_7),\\
2(T_1+T_7)&=T_2+T_4+T_3+T_5,
\end{aligned}
\tag{15}
$$

with no equation for $v=7$. The first two give $T_5=T_2+T_3-T_4$ and $T_6=T_1+T_3-T_4$; the fourth is then redundant. The third gives $T_7=T_1+T_2+T_3-2T_4$. Substitution into the fifth gives $T_2=T_4$, and the sixth then gives $T_1=T_4$. Thus the complete solution space is

$$
T_1=T_2=T_4,\qquad T_3=T_5=T_6=T_7.
\tag{16}
$$

Conversely these equalities satisfy every equation. The solution space is precisely $\operatorname{span}\{\mathbf1,S\}$, of dimension two. By the surjection and kernel description after (7), its image in grade-zero $H_\varphi^3$ has dimension one. Perfect pairing with the six-dimensional grade-zero target therefore proves

$$
\boxed{\dim\operatorname{span}\{d_v(S):v\ne0\}=5.}
\tag{17}
$$

This is a symbolic linear-equation proof, not a rank test on a sampled matrix.

## Actual solvability codimension

For each two-dimensional $W_v$, the determinant map $W_v\times W_v\to\mathbf C$ has every fiber of dimension three. For a nonzero determinant this is the usual invertible $2\times2$ determinant level; for determinant zero it is the rank-at-most-one hypersurface, also of dimension three. Hence the product of the seven determinant maps has every fiber of dimension $21$ over $\mathbf C^7$.

Let $D:\mathbf C^7\to H_\varphi^4$ send the $v$-th basis vector to $d_v(S)$. Equation (17) gives $\dim\ker D=2$. Consequently the zero locus of the necessary diagonal condition (13) has dimension

$$
21+2=23
$$

inside the $28$-dimensional space of pairs in $\bigoplus_vW_v$. The fourteen free derivative coordinates of the two full primary arguments raise this bound to $37$ inside $P_a^2$, whose dimension is $42$. Every actual secondary-solvable pair must satisfy (13), even though it must also satisfy other possible grade conditions. Therefore

$$
\dim Y_a\le37,
\qquad
\boxed{\eta(a)\ge5.}
\tag{18}
$$

No equality for $\eta$ is claimed. The argument does not replace the seven determinant values by independent secondary entries: it computes the full dimension of their actual joint fibers.

## Open stratum and precise consequence

On the rank-seven vector-evaluation open, $P_a=\Lambda^2V$ is fixed and $L_a$ is an algebraic rank-eight subbundle of $G$. The projected secondary in (5) is regular in $a$ and homogeneous quadratic in the pair $(B,C)$. Its zero locus $Y_a$ is a cone containing the origin. Projectivize this cone inside the fixed projective space $\mathbb P(P_a\oplus P_a)$. The resulting closed family is projective over the class parameter space, so fiber-dimension upper semicontinuity applies. Since $Y_a$ always contains all pairs $(B,0)$, it is nontrivial, and its affine dimension is one more than its projective dimension.

Thus (18) persists on a nonempty Zariski-open set $\mathcal O\subset\mathbb P(U)$. On that open the actual pointwise incidence inequality is

$$
2\rho+\epsilon+\eta+\dim\mathcal C_a
\ge14+8+5+0=27=u.
\tag{19}
$$

After refining by the constructible value of $\eta$, its dense locally closed stratum has dimension $26$ and satisfies

$$
26<2\rho+\epsilon+\eta.
$$

This is a reachable good principal example where the secondary contribution repairs the deficit of the two-primary-plus-odd sufficient bound on a dense bottom stratum. Every old and new coefficient is an actual exterior form, the primitive is the actual inverse of $\varphi:\Lambda^2V\to\Lambda^5V$, and both incoming target boundaries and all direct odd actions are retained.

The complementary class strata are not controlled here. In this particular spectator block, the coefficient $E=z$ already acts injectively on the whole bottom, so the example does not establish a new extension. Its new content is the lower bound for the constrained secondary zero locus and its effect on the previously failing dense-stratum dimension test. It gives no general bound for other old blocks and no all-class or all-parameter induction theorem.

## Source binding

The complete mixed-incidence source and review were read at SHA-256 `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` and `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b`. They supply the definitions and sufficient inequality used here. The complete two-variable criterion and review retain hashes `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` and `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`; their earlier full reads are reused.

The complete archived `input/upstream/work/g2-double-independent-review.md`, SHA-256 `8bd61e961181463f956c1c5c51a5660fbb45eb86a630a4e070ca38bcf373a163`, was read. Only its accepted seven-variable cohomology and exact form (1) are imported. The complete `g2-double-casimir-proof.md`, SHA-256 `2758f803f2b1671fe8bc18f969da98d49d951a3f7df66675bef2616337c62ded`, and `g2-double-actions.md` were read for context; their representation spectra, doubled maps, and correction certificates are not premises of this proof. The Fano-graded primitive and secondary calculation above is given directly to avoid assigning arbitrary operators to those representations.

The new source requires an uninvolved complete review before promotion. No frozen dependency, aggregate, or certificate was edited, and no commit was made.
