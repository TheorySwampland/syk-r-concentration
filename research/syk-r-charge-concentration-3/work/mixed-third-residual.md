# A repaired mixed third normal detects the remaining top line

Date: 2026-10-28. Status: proved by the symbolic derivation and coefficient certificate below; independent review pending.

For every $q=2s\ge4$, simultaneous C/D splitting detects an additional part of the actual collision kernel at third order. The new map is proportional, after the complete lower-normal quotient, to

$$
\boxed{f_vR_s(v)\otimes f_{w^2}\eta,
\qquad \eta\in\ker(f_w:P_s(T_{4s})\to P_{s-1}(T_{4s})).}
\tag{1}
$$

Its coefficient vector is nonzero for every real $q\ge4$, by an explicit positive polynomial certificate. The [moment-direction theorem](moment-direction-rank.md) consequently gives the additional generic rank

$$
\boxed{\mu_{4s}(s-1)-\mu_{4s}(s-2)>0.}
\tag{2}
$$

This gain is beyond the full rank supplied by the old map and its first two normals, hence also beyond the published second-order lower bound. The construction retains a leading bare-source repair, an order-D middle-source repair, the old lowest-even source, and the complete two-line second-normal image in the target. It does not prove the full projected-power determinant or RC.

## Actual family and source graph

Use the actual normalized augmented family in [the mixed collision note](mixed-collision.md): $|C|=q$, $|D|=2q$, $X=L_C$, $Y=L_D$, $L=X+Y$, and base weights

$$
c=q/(q+2),\qquad d=-2/(q+2).
$$

Perturb the C and D weights by centered directions v and w, with separate formal parameters a and b. Let $\mathfrak A_{ij}$ denote the coefficient of $a^ib^j$, with no factorial included. The actual map is

$$
\mathfrak A(\phi,\beta)
=\left(H\phi,-\tfrac12(Hf\phi+(fH)\phi),
\tfrac14(Hf^2\phi+(fH)(f\phi)+(f^2H)\phi)-G\beta,H\beta\right).
\tag{3}
$$

The normalization is $H=S_{2,q+1}(W^{q+1})/\sigma_q$, with $\sigma_q=-4(q+1)/(q+2)^2$, and $G=\pi_q(W^q)$. At the base $H_0=LG_0$.

Let $R=R_s(v)\in P_s(T_C)$ be the [conformal residual](conformal-kernel.md), and put

$$
\alpha=f_vR\ne0,\qquad f_v\alpha=0.
$$

Take

$$
\eta\in K_s:=\ker(f_w:P_s(T_D)\to P_{s-1}(T_D)),
\qquad \theta=f_{w^2}\eta\in K_{s-1}.
\tag{4}
$$

The leading middle source alone is not generally in the kernel of the full second normal. It must be combined with a leading bare source. Choose $\zeta\in P_{s+1}(T_D)$ and $\nu\in P_s(T_D)$ satisfying

$$
f_w^2\zeta=\theta,\qquad f_w\nu=\theta.
\tag{5}
$$

Both lifts exist on the previously proved generic weighted-lowering open. Define the three scalar repairs $a_q,b_q,c_q$ by the exact system in the next section. The leading kernel vector is

$$
\boxed{x_{00}=
(LR\eta,q^2R\eta/4)+b_q(R\zeta,0).}
\tag{6}
$$

The order-b source also contains $a_q(LR\nu,q^2R\nu/4)$. At order $b^2$ retain the old lowest source $c_q(L^2R\theta,0)$. These are actual source corrections, not replacements of the coefficient family.

The choices in (5) do not change the third quotient below: only $f_w\nu$ and $f_w^2\zeta$ can enter its indicated primitive type.

## Exact top second-order repair

Suppress the common nonzero factor

$$
g_0=\frac{(-1)^q q!}{(q+2)_q}.
$$

In the top C type, use the target coordinates $(a_1,b,a_-)$ along $(Y^{q+2},Y^{q+1},Y^{q+2})R\theta$. The [top repair calculation](mixed-third-repair.md) gives the fully first-lift-corrected middle second coefficient

$$
r_{02}=\begin{pmatrix}
-\dfrac{9q^4+19q^3+40q^2+32q+8}{24(q+1)(q+2)}\\[5pt]
\dfrac{40q^5+87q^4+44q^3-2q^2+12q+8}{24(q+1)(q+2)}\\[5pt]
-\dfrac{q^2(73q^3+202q^2+182q+56)}{48(q+1)(q+2)}
\end{pmatrix}.
\tag{7}
$$

Let $D=(q+1)(q+2)$, $h_1=-(7q^2+10q+4)/4$, and $j_1=q(-q^2+2q+2)/2$. The raw first D coefficient of the middle $R\nu$ source is

$$
v_1=\begin{pmatrix}
(qh_1+j_1)/(2D)\\
-q^3(4q+5)/(8D)\\
-h_1q^2/(4D)
\end{pmatrix}.
\tag{8}
$$

The corrected bare second coefficient and old lowest column are

$$
v_2=\begin{pmatrix}
\dfrac{(2q+1)(q^2+8q+4)}{24D}\\[5pt]
\dfrac{(2q+1)(5q^2+4q-4)}{48(q+1)}\\[5pt]
-\dfrac{q(7q^2+10q+4)}{32(q+1)}
\end{pmatrix},
\qquad
\ell=\begin{pmatrix}-(3q+2)/2\\(q+1)^2\\0\end{pmatrix}.
\tag{9}
$$

The three columns are independent by the proved first/second collision determinant. Set

$$
\boxed{\begin{pmatrix}a_q\\b_q\\c_q\end{pmatrix}
=-(v_1\ v_2\ \ell)^{-1}r_{02}.}
\tag{10}
$$

In particular, with $A_q=7q^2+10q+4$, $B_q=13q^2+28q+12$, and

$$
P_q=369q^5+1535q^4+2412q^3+1828q^2+672q+96,
$$

the leading bare coefficient is

$$
\boxed{b_q=-\frac{2P_q}{A_qB_q}.}
\tag{11}
$$

For reproducibility, the other two repairs are

$$
a_q=-\frac{158q^6+2149q^5+7548q^4+11708q^3+9232q^2+3648q+576}{3qA_qB_q},
$$

$$
c_q=-\frac{291q^7+826q^6+1582q^5+4504q^4+8200q^3+7504q^2+3328q+576}{12(q+1)(q+2)A_qB_q}.
\tag{12}
$$

Equation (10) is imposed in all three raw rows. In particular, neither the first-normal component nor the old-image component is discarded before taking the next coefficient.

## Source lift in the mixed row

The first C correction to a middle $R\eta$ source is the universal four-column vector

$$
x_C=\begin{pmatrix}
\dfrac{11q^2+14q+4}{q^2(q+1)(2q+1)}\\[4pt]
-\dfrac{17q^2+26q+8}{q^2(q+2)(2q+1)}\\[4pt]
\dfrac{3q+2}{q(q+1)(q+2)}\\[4pt]
-\dfrac{q}{4(2q+1)}
\end{pmatrix}
\tag{13}
$$

on $\alpha\eta$, in the basis $(K_2,LK_1,L^2;K_1)$ of capacities $(2,q)$. Here

$$
K_1=Y-qX/2,\qquad K_2=Y^2-(q-1)XY+q(q-1)X^2/2.
$$

Write $V_D=H_w\eta/q$, which is primitive since $f_w\eta=0$. The chosen first D lift of the middle source has even component zero and odd component

$$
\beta_D=\frac{q^3(4q+5)}8RV_D.
\tag{14}
$$

The mixed $ab$ source correction on $\alpha V_D$ is

$$
x_{CD}^{\rm mid}=\begin{pmatrix}
\dfrac{(3q+1)(20q^3+49q^2+34q+8)}{4q(q+1)(2q+1)^2}\\[4pt]
-\dfrac{79q^4+202q^3+171q^2+62q+8}{2q(q+2)(2q+1)^2}\\[4pt]
\dfrac{23q^3+51q^2+31q+6}{2(q+1)(q+2)(2q+1)}\\[4pt]
\dfrac{q^3(q+2)}{8(2q+1)^2}
\end{pmatrix}.
\tag{15}
$$

It solves the complete old four-row system for
$\mathfrak A_{11}x_{00}^{\rm mid}+\mathfrak A_{10}x_D+\mathfrak A_{01}x_C$.

For the bare source $(R\zeta,0)$, the first odd lifts are

$$
\beta_C=\alpha\zeta/2,\qquad
\beta_D^{\rm bare}=-q(q+2)R f_w\zeta/8.
\tag{16}
$$

Its mixed correction, on $\alpha f_w\zeta$ in the same capacity-$(2,q)$ basis, is

$$
x_{CD}^{\rm bare}=\begin{pmatrix}
-\dfrac{2q^4-51q^3-83q^2-48q-12}{4q^2(q-1)(q+1)^2(2q+1)}\\[4pt]
-\dfrac{3(q^3+7q^2+5q+2)}{q^2(q-1)(q+2)(2q+1)}\\[4pt]
\dfrac{(q+4)(2q+1)}{2(q-1)(q+1)^2(q+2)}\\[4pt]
-\dfrac{3q^2-q+1}{4(q-1)(2q+1)}
\end{pmatrix}.
\tag{17}
$$

These two mixed corrections retain the odd-source term $-G\beta$. The partial first D lift of the order-b middle repair $R\nu$ is chosen to be zero: its raw first normal is already included as $v_1$ in (10). Its first C lift is still (13). Other primitive components of these corrections cannot reach the final type $(s-1,s-1)$ with one remaining derivative and are immaterial to the coefficient being computed.

## Coefficient derivation

The following finite recurrence specifies the actual multiplier derivatives used in (15)–(17) and in the third coefficient. It also retains the repeated-site terms involving $w_i^2$.

For $F_k=\pi_k(W^k)$, write its pure D second coefficient, after removing $g_0$, as

$$
Z_w^2\sum_r A_rX^rY^{k-2-r}
+Z_{w^2}\sum_r B_rX^rY^{k-1-r}
+\text{D-invariant terms}.
$$

Its initial coefficients and recurrences are

$$
A_0=\binom k2\frac{(-1)^{k-2}q^{\underline{k-2}}}{g_0(3q-2k+2)_{k-2}},
\qquad B_0=\frac{2A_0}{3q-k},
$$

$$
A_{r+1}=-\frac{(k-2-r)(2q-k-1+r)}{(r+1)(q-r)}A_r,
$$

$$
B_{r+1}=\frac{2A_r-(k-1-r)(2q-k+r)B_r}{(r+1)(q-r)}.
\tag{18}
$$

These follow by applying the actual primitive projector to $\binom k2X^{k-2}Z_w^2$ and using $f_DZ_w^2=-2Z_{w^2}$ modulo D-invariant terms. For a first D derivative $Z_w\sum E_rX^rY^{k-1-r}$, use

$$
E_{r+1}=-\frac{(k-1-r)(2q-k+r)}{(r+1)(q-r)}E_r.
\tag{19}
$$

Only $r=0,1,2$ is needed. On a primitive $\eta\in K_s$, the index-lowering-one projection is exactly

$$
Z_w^2\eta\equiv\frac{2Y^3}{q(q+1)(q+2)}\theta,
\qquad
Z_{w^2}\eta\equiv-\frac{Y^2}{(q+1)(q+2)}\theta.
\tag{20}
$$

Thus its coefficient is $(2A_r/q-B_r)/[(q+1)(q+2)]$. Equation (20) follows from the Boolean commutator formula for $f_D^3Z_w^2\eta$, together with $f_w\eta=0$; it is not an ordinary derivative rule for Boolean multiplication.

For the actual mixed derivative, one has

$$
G_{11}/g_0=2q(2q+1)Z_vZ_w\sum_r(-1)^r\binom{q+r}{r}X^rY^{q-2-r},
$$

$$
H_{11}=LG_{11},\qquad (fH)_{11}=qG_{11},\qquad(f^2H)_{11}=0.
\tag{21}
$$

At bidegree $(1,2)$, only C-degree zero after removing $Z_v$ is needed. Write its $Z_vZ_w^2$ and $Z_vZ_{w^2}$ coefficients as $(A,B)$. For the three primitive powers they are

| Multiplier | A | B |
| --- | --- | --- |
| $\pi_{q+1}(W^{q+1})/g_0$ | $2(q-1)(4q^2-1)$ | $2(4q^2-1)$ |
| $G/g_0$ | $-q(q-2)(4q^2-1)$ | $-2q(q-2)(2q+1)$ |
| $\pi_{q-1}(W^{q-1})/g_0$ | $(q-2)(q-3)(q+2)(q+3)(2q+1)/2$ | A divided by q |

These coefficients follow directly by deleting the C factors in the primitive projector. The weight operator $\mathscr R=\sum w_i-\sum w_i^2\partial_{w_i}$ must also be differentiated. At this bidegree its relevant identities are

$$
(\mathscr RG)_{12}=\frac{2-q}{q+2}G_{12}-G_{11}(v,w^2),
$$

$$
(\mathscr R^2J)_{12}=-\frac{2q}{q+2}\bigl(J_{12}-J_{11}(v,w^2)\bigr),
\tag{22}
$$

where $J=\pi_{q-1}(W^{q-1})$ and
$J_{11,C=0}/g_0=-(q-2)(q+2)(q+3)(2q+1)Z_vZ_wY^{q-3}/q$.
Substitution in the actual primitive decomposition of H gives all four rows of $\mathfrak A_{12}$. In particular the $w^2$ terms in (22) are retained.

## Complete repaired third vector

The target primitive pair has capacities $(2,q+2)$. Use the eight coordinates

$$
(a_0[X^2],\ a_1[X],a_1[X^2],\ b[1],b[X],b[X^2],\ a_-[X],a_-[X^2]),
\tag{23}
$$

with Y powers fixed by total degree. All scalar vectors below are divided by $g_0$ and the common factor $\alpha\theta$.

Let $R_{m mid}$ and $R_{m bare}$ be the coefficient vectors obtained from

$$
R_{m mid}:
\mathfrak A_{12}x_{00}^{\rm mid}
+\mathfrak A_{11}x_D
+\mathfrak A_{02}x_C
+\mathfrak A_{01}x_{CD}^{\rm mid},
$$

$$
R_{m bare}:
\mathfrak A_{12}x_{00}^{\rm bare}
+\mathfrak A_{11}x_D^{\rm bare}
+\mathfrak A_{02}x_C^{\rm bare}
+\mathfrak A_{01}x_{CD}^{\rm bare}.
\tag{24}
$$

Retain also the order-b middle and old-lowest transfers

$$
T_\nu:\mathfrak A_{11}x_{00}^{\nu}+\mathfrak A_{01}x_C^{\nu},
\qquad
T_{\rm old}:\mathfrak A_{10}(L^2R\theta,0).
\tag{25}
$$

The complete third vector is

$$
\boxed{R_{12}=R_{m mid}+b_qR_{m bare}+a_qT_\nu+c_qT_{\rm old}.}
\tag{26}
$$

Equations (13)–(25) define every term by explicit coefficient extraction. The exact eight-component vectors, with no suppressed terms, are saved under the corresponding names in [the symbolic certificate](../check/mixed_third_residual.json); [the generating script](../check/mixed_third_residual.py) works over $\mathbb Q(q)$ and imports the already published quotient coordinates without rerunning their derivation.

## Complete lower quotient and nonvanishing

Let Q be the five-row old-cokernel projection in [the mixed second quotient](mixed-second-quotient.md). The old source here has only three columns: the highest $K_3$ source is absent at C capacity two. Let $m,h\in\mathbb C^5$ be the two actual D-squared normal columns from the middle and one-step highest sources. They are independent and satisfy $m_4\ne0$, $h_3\ne0$, $h_4=0$ for $q\ge4$.

For $z=QR_{12}$, the final quotient vector is explicitly

$$
\boxed{F_a=z_a-\frac{h_a}{h_3}z_3
-\frac{m_a-h_am_3/h_3}{m_4}z_4,
\qquad a=0,1,2.}
\tag{27}
$$

There are no missing second-normal target types in this projection. A C-squared source would require C primitive index $s+1$, which does not exist. A CD source from the boundary middle copy has factor $f_v\otimes f_w$ and vanishes on its first-normal kernel. The remaining two D-squared source types are exactly m and h.

Moreover these are actual global lower-normal images on the factor $\alpha$: since $f_v\alpha=0$, their collateral CD and C-squared components vanish. Generic surjectivity of the same $f_w^2$ supplies the needed D lifts. Thus (27) retains the full relevant second-normal quotient, rather than only a quotient of projected independent equations.

Define

$$
\begin{aligned}
\mathcal D_q={}&24q^2(q+1)^2(q+2)^2
(7q^2+10q+4)(13q^2+28q+12)\\
&\times(59q^4+341q^3+288q^2-152q-104)\\
&\times(26q^5+296q^4+859q^3+973q^2+450q+72).
\end{aligned}
$$

Every factor is positive for $q\ge4$. Direct simplification of (27) gives a polynomial

$$
\boxed{\mathcal D_q\left(F_0+\frac4{q+1}F_2\right)=P(q).}
\tag{28}
$$

All coefficients of $P(4+t)$ are strictly positive. In ascending order, they are

```text
562672340372599603200,
2614232258902232137728,
6467318115313438900224,
10741960107150553976832,
12876100432726921623552,
11570156476787121392640,
8010198295287787672576,
4364333149104356822784,
1901997707666011746176,
670941375191124094976,
193133913299021690112,
45579134991750707904,
8831608933046423728,
1402468492626461868,
181542724234275308,
18970332899119010,
1575762124654425,
101616141213909,
4903295215561,
166554241833,
3551015810,
35737556.
```

This proves $F\ne0$ throughout $q\ge4$, without checking any individual physical parameter. The full three rational components and the unshifted polynomial are also retained in the certificate.

## Actual rank consequence

The leading graph (6), together with (10) and the old source lifts, lies in the kernel of the complete first two normals. Its selected third target receives only the bidegree $ab^2$ term computed above. Pure C-cubed and D-cubed coefficients cannot lower both primitive indices. On the middle source, the alternative $a^2b$ channel contains $f_w\eta=0$; on the bare source, it cannot lower the D index twice with only one D derivative. The order-b middle repair also cannot change its D primitive index under two C derivatives. Thus (27) is the selected actual cubic normal on a common one-parameter splitting, not only an isolated coefficient of a possibly rank-canceling polynomial matrix.

The nonzero functional (28) identifies this map with (1), up to an invertible scalar. By the moment-direction theorem, the actual map

$$
f_{w^2}:K_s\twoheadrightarrow K_{s-1}
$$

is generically onto, with target dimension (2). One generic pair of directions v,w realizes this surjection, the required $f_w$ and $f_w^2$ lifts, and the earlier normal ranks, by intersection of their nonempty parameter opens.

Let $\rho_{\le2}$ denote the full rank supplied by the old matrix and its first two actual normals at that generic pair. The normal-minor argument therefore gives

$$
\boxed{\operatorname{rank}_{\rm gen}\mathfrak A
\ge\rho_{\le2}+\mu_{4s}(s-1)-\mu_{4s}(s-2).}
\tag{29}
$$

The same gain transfers through the proved identity-block eliminations to the reduced collision square and through the original pair-splitting rescaling to the actual projected-power matrix. In particular it adds to the previously recorded general lower bound, even though the full second-normal rank itself has not been evaluated here.

The remaining kernel can still be nonzero. The pure C cancellation in [the fourth-normal note](fourth-collision-residual.md) remains valid and is compatible with this genuinely mixed direction. No complete RC parameter range is asserted.

## Verification scope

The symbolic certificate checks the shared CD transfer and top repair, retains every raw vector in (26), applies the published old and second quotient maps, and verifies the positive expansion in (28). It treats q as an indeterminate throughout. No finite-(q,N) enumeration, physical exterior matrix, or numerical rank certificate is used.
