# A uniform two-dimensional third-normal gain in the interior

Date: 2026-10-28. Status: proved by the actual coefficient calculation and symbolic determinant certificate below; independent review pending.

For every integer $i\ge3$, put $q=3i$. The actual mixed collision family has a third-normal rank gain of two beyond the full rank supplied by its old matrix and first two normals. The two source copies are the middle and one-step highest kernels at primitive pair $(i,2i)$. The target pair is $(i-1,2i-1)$.

The source fields and primitive square-lift quotients are those of [the interior residual theorem](interior-mixed-residual.md). After the genuine field quotients kill both square-image families, the corrected third map is an explicit $2\times2$ rational matrix. Its determinant is nonzero for every $i\ge3$, with a positive coefficient certificate in $i-3$.

When q is even, this gain also adds to the completed [top mixed third gain](mixed-third-residual.md) on one common generic direction pair. These are auxiliary projected-power rank results; they do not settle the full determinant or RC.

## Actual source and global quotient

The Boolean blocks have sizes $|C|=q=3i$ and $|D|=2q=6i$. The initial primitive pair $(i,2i)$ has capacities

$$
A=i,\qquad B=2i,\qquad A+B=q.
$$

Use one centered direction v on C and one centered direction w on D. Put $F_C=f_v$, $F_D=f_w$, $M_C=f_{v^2}$, and $M_D=f_{w^2}$. Choose

$$
\xi\in P_i(T_C)\cap\ker F_C^2,
\qquad
\eta\in P_{2i}(T_D)\cap\ker F_D.
\tag{1}
$$

The two actual old-kernel sources are

$$
x_{00}^{\mathrm m}=(L\xi\eta,q^2\xi\eta/4),\qquad
x_{00}^{\mathrm h}=(K_1(A,B)\xi\eta,0),
\quad K_1=Y-(B/A)X.
\tag{2}
$$

Both are in the complete first- and second-normal kernel by the interior theorem. In particular, there is no leading bare-source repair in this calculation.

The target primitive spaces have one-dimensional square-lift quotients

$$
\overline P_C=P_{i-1}(T_C)/F_C^2P_{i+1}(T_C),
\qquad
\overline P_D=P_{2i-1}(T_D)/F_D^2P_{2i+1}(T_D).
\tag{3}
$$

Use their genuine quotient functionals $\ell_C,\ell_D$, normalized so their restrictions to the corresponding $\ker F$ are

$$
\ell_C|_{\ker F_C}=M_C^{i-1},\qquad
\ell_D|_{\ker F_D}=M_D^{2i-1}.
\tag{4}
$$

Existence of these normalizations follows from the exact primitive-repair criterion and codimension-one statement in [higher moment direction](higher-moment-direction.md). It is important to use the quotient extensions in (3): literal moment powers on the whole primitive spaces are not substituted for functionals annihilating all square images.

The candidate field is

$$
\alpha\otimes\theta=F_C\xi\otimes M_D\eta.
$$

Its scalar residue is

$$
\ell_C(\alpha)\ell_D(\theta)
=M_C^{i-1}F_C\xi\;M_D^{2i}\eta.
\tag{5}
$$

The [explicit resonant source](resonant-collision-source.md) gives, for the same distinct actual v,w, vectors satisfying (1) and

$$
M_C^{i-1}F_C\xi=(i-1)!,\qquad
M_D^{2i}\eta=(2i)!.
\tag{6}
$$

Thus both source copies have the same nonzero field residue. Every C-squared and D-squared lower image is killed by (3). The remaining two CD string columns are removed by the exact quotient in [the resonant quotient note](resonant-collision-quotient.md).

## Coefficient convention

Use the actual two-parameter weight perturbation $W=W_0+aZ_v+bZ_w$ and coefficient notation without factorials. The base is $H_0=LG_0$, where

$$
G_0=\pi_q(X^q),\qquad
g_0=\frac{(-1)^q q!}{(q+2)_q},\qquad
G_r=[X^rY^{q-r}]G_0=g_0(-1)^r\binom{q+r}{r}.
$$

Normalize every raw target row by the common nonzero scalar $G_{i-2}$. The eight target rows are

$$
(a_{0,i+2},a_{1,i+1},a_{1,i+2},b_i,b_{i+1},b_{i+2},a_{-,i+1},a_{-,i+2}),
\tag{7}
$$

where the second subscript is the X exponent and the Y exponent is fixed by total degree. This is exactly the normalization of the resonant quotient artifact.

Let $\mathcal A_{ab}$ denote an actual coefficient matrix of the augmented family. For multiplier coefficients $(H,fH,f^2H,G)$ its four row formulas are

$$
\mathcal A_{ab}(\phi,\beta)=
\left(
H_{ab}\phi,
-\frac{H_{ab}f\phi+(fH)_{ab}\phi}{2},
\frac{H_{ab}f^2\phi+(fH)_{ab}f\phi+(f^2H)_{ab}\phi}{4}-G_{ab}\beta,
H_{ab}\beta
\right).
\tag{8}
$$

All four rows, including $-G_{ab}\beta$, are retained.

## Repeated-site derivative identity

The calculation uses actual primitive-projector derivatives, including the $w_a^2$ terms. The following identity is useful for making those coefficients uniform.

For $F_k=\pi_k(W^k)$, write the first D coefficient as $Z_wE_k(X,Y)$. Write the pure D second coefficient, modulo D-invariant parameter terms, as

$$
(F_k)_{02}=Z_w^2A_k(X,Y)+Z_{w^2}B_k(X,Y).
$$

Then the coefficient polynomials satisfy

$$
\boxed{B_k=\frac{YA_k+(k-1)E_k/2}{q-1}.}
\tag{9}
$$

Likewise, write the mixed coefficients as

$$
(F_k)_{11}=Z_vZ_wE_k^C(X,Y),
$$

$$
(F_k)_{12}=Z_vZ_w^2A_k^C(X,Y)+Z_vZ_{w^2}B_k^C(X,Y)
+\text{terms invariant on D}.
$$

Then

$$
\boxed{B_k^C=\frac{YA_k^C+(k-2)E_k^C/2}{q-1}.}
\tag{10}
$$

To prove these identities, the degree-two D decomposition gives

$$
Z_w^2=\pi_2^D(Z_w^2)-\frac{Y}{q-1}Z_{w^2}^{\mathrm{centred}}
+\text{D-invariant term}.
$$

In the global primitive projector, $\pi(X^rY\gamma)=-\pi(X^{r+1}\gamma)$ because $Y=L-X$ and the L-divisible part is killed. The ratios of the original binomial/multinomial coefficients give $(k-1)/2$ in (9) and $(k-2)/2$ in (10). This proves the identities at every C coefficient, not just at C degree zero.

The maximally lowered parts $E_k,A_k,E_k^C,A_k^C$ come from the bounded primitive recurrence in [the mixed coefficient record](mixed-second-quotient.md). For completeness, put $g_r=(-1)^r\binom{q+r}{r}$. The mixed coefficients needed here, divided by $g_0g_r$, are

| k | $E^C_{k,r}/(g_0g_r)$ | $A^C_{k,r}/(g_0g_r)$ |
| --- | --- | --- |
| $q+1$ | 0 | $2(q-1)(4q^2-1)q(q-1)/[(q+r)(q+r-1)]$ |
| q | $2q(2q+1)$ | $-q(q-2)(4q^2-1)(q-r-2)q/[(q-2)(q+r)]$ |
| $q-1$ | $-(q+2)(q+3)(2q+1)(q-r-2)(q+r+1)/[q(q+1)]$ | $(q+2)(q+3)(2q+1)(q-r-2)(q-r-3)/2$ |

All powers of X and Y are determined by the source degree. No coefficient of H or G is varied independently. The normalized H derivatives are obtained through its actual primitive decomposition and the weight-operator derivatives (22) of [the boundary mixed calculation](mixed-third-residual.md); those identities hold at every C coefficient.

On $\eta\in\ker F_D$ of D capacity B, the relevant primitive projections are

$$
Z_w\eta\equiv YV_D,\quad V_D=H_w\eta/B,
\qquad F_DV_D=-2M_D\eta/B,
$$

$$
Z_w^2\eta\equiv\frac{2Y^3M_D\eta}{B(B+1)(B+2)},\qquad
Z_{w^2}\eta\equiv-\frac{Y^2M_D\eta}{(B+1)(B+2)}.
\tag{11}
$$

The C lowering is $Z_v\xi\equiv-X^2F_C\xi/[(A+1)(A+2)]$. These formulas specify the primitive fields on every retained term.

## Complete source correction

For a primitive pair of capacities $(a,b)$ and total primitive index $q-1$, denote its complete old four-column matrix by $B(a,b)$. Its source basis is

$$
(K_2(a,b),\ LK_1(a,b),\ L^2;\ K_1(a,b)).
\tag{12}
$$

The actual old blocks

$$
B_C=B(A+2,B),\qquad B_D=B(A,B+2)
$$

are invertible for $i\ge3$. They have the exact source and target string coordinates of the inherited interior calculation.

Batch the two leading columns in (2) as $X_0$. The first C correction is

$$
X_C=-B_C^{-1}(\mathcal A_{10}X_0)_{\alpha\eta}.
\tag{13}
$$

The middle column in (13) is the established universal q-only correction; the highest column is computed in the same actual block. The first D correction has only an odd source, on $\xi V_D$, with respective scalar coefficients

$$
\boxed{\beta_D^{\rm m}=\frac{3i^2(90i^2+27i-4)}{16},
\qquad
\beta_D^{\rm h}=\frac{3i^2(3i+2)(6i-1)}8.}
\tag{14}
$$

Call this two-column odd correction $X_D$. The mixed and pure-D second corrections needed in the final target are exactly

$$
\boxed{X_{CD}=-B_C^{-1}
\left(\mathcal A_{11}X_0+\mathcal A_{10}X_D+\mathcal A_{01}X_C\right)_{\alpha V_D},}
\tag{15}
$$

$$
\boxed{X_{D^2}=-B_D^{-1}
\left(\mathcal A_{02}X_0+\mathcal A_{01}X_D\right)_{\xi\theta},
\qquad\theta=M_D\eta.}
\tag{16}
$$

Equation (16) is an ordinary old-image correction in a full four-column interior block. It is not the boundary leading-bare repair. Omitting its next C variation would change the answer.

The corrected third vector is therefore the eight-by-two matrix

$$
\boxed{
R_i=\left(
\mathcal A_{12}X_0+\mathcal A_{11}X_D+
\mathcal A_{02}X_C+\mathcal A_{01}X_{CD}+
\mathcal A_{10}X_{D^2}
\right)_{\alpha\theta}.}
\tag{17}
$$

Every term uses the same v,w. Pure-C second corrections cannot contribute to bidegree $ab^2$. Other primitive components of (13)–(16) cannot reach the target $(i-1,2i-1)$ with the remaining derivatives.

The exact old matrices, both first C columns, the odd coefficients (14), all second source columns, and the full raw matrix (17) are retained in [the symbolic certificate](../check/resonant_third_normal.json). Its [generating script](../check/resonant_third_normal.py) derives them over $\mathbb Q(i)$ from (8)–(11).

## The actual two-by-two matrix

Let $Q_i$ be the exact two-row composite quotient from [the resonant quotient](resonant-collision-quotient.md). It first removes all old source columns and then both CD string columns. Define

$$
\boxed{M_i=Q_iR_i.}
\tag{18}
$$

The four entries are saved in the `third_matrix` field of the certificate. They are exact rational functions of i, with the source columns ordered middle and one-step highest. Their determinant simplifies to

$$
\boxed{
\det M_i=
\frac{243i^3(3i-1)(12i^2-3i-1)(12i^2+2i-1)T_iP_i}
{128(i-1)^2(i+1)^4(i+2)^2(2i+1)^2(3i+1)^2(4i-1)^2(6i+1)},}
\tag{19}
$$

where

$$
T_i=135i^5+468i^4+312i^3+28i^2-17i-2
$$

and

$$
\begin{aligned}
P_i={}&3478641840562176i^{20}+6614296311840768i^{19}
-510820219998720i^{18}-5100891106996224i^{17}\\
&-684359592947712i^{16}+1573931580008256i^{15}
+166986207704448i^{14}-354102052178448i^{13}\\
&-40552526287080i^{12}+48006301891824i^{11}
+6894602277768i^{10}-3603485155348i^9\\
&-615450530343i^8+144446107033i^7+28359514444i^6
-2760856288i^5-638765549i^4\\
&+14158431i^3+5401768i^2+168604i+9408.
\end{aligned}
\tag{20}
$$

All factors other than $P_i$ are positive for $i\ge3$. The coefficients of $P_{3+t}$, in ascending order, are

```text
18953529896085575660627424,
124586406489143364451713112,
388681036074003580225327264,
765225198666360553435798710,
1066265260952815230179648710,
1117741378683769529462078861,
914624533716908795539230805,
598226901517384818907641985,
317643462605910949124040141,
138268256275467245226637916,
49610961378450476179333704,
14698101417172040604886704,
3589281142355393601933672,
718525789529335517958192,
116761092733614580102080,
15164754588095885838144,
1537261202277125180928,
117219312693439792128,
6324981616916246016,
215332806745571328,
3478641840562176.
```

They are strictly positive. Equations (19)–(20) therefore prove

$$
\boxed{\operatorname{rank}M_i=2\qquad\text{for every integer }i\ge3.}
\tag{21}
$$

This is a uniform polynomial certificate, not a collection of finite-instance ranks.

## Third-normal interpretation

The target pair has total primitive index $q-2$. A middle or highest source in (2) has total primitive index q. The only cubic bidegrees that could lower both cluster indices once are $CD^2$ and $C^2D$. The latter contains the sole D lowering $F_D\eta=0$ and vanishes, including its type-preserving old-image corrections. Pure C-cubed or D-cubed coefficients cannot change both indices. Thus (17) is the complete selected third normal on a common splitting, rather than one coefficient in a cubic matrix whose other coefficients could cancel its rank.

The two field quotients in (3) kill every lower C-squared and D-squared image, including images whose primitive fields are not in $\ker F$. The remaining lower image consists of the two CD columns killed by $Q_i$. Equation (21), together with the explicit nonzero common residue (6), therefore supplies two independent third-normal images of actual second-normal kernel vectors.

If $\rho_{\le2}(q)$ denotes the full generic rank supplied by the old matrix and the first two actual normals, then

$$
\boxed{\operatorname{rank}_{\rm gen}\mathfrak A
\ge\rho_{\le2}(q)+2,
\qquad q=3i,\ i\ge3.}
\tag{22}
$$

The actual old-image eliminations transfer the gain to the reduced collision square. The original pair-splitting rescaling then transfers it to the projected-power square of degree $p=q+1=3i+1$, on $3p-1=9i+2$ Boolean sites. No independence from unrelated earlier witness families is inferred.

## Additivity with the completed parity result

For odd q, all the previously selected parity gains are already included in $\rho_{\le2}$, so (22) adds to them directly.

For even $q=3i$, i is even and at least four; put $s=3i/2$. The completed top third target is

$$
T_{\rm top}=(s-1,s-1),
$$

whereas the present target is

$$
T_{\rm int}=(i-1,2i-1).
$$

The selected third cross projections vanish. A total-index-q source reaching a total-index-$(q-2)$ target in three derivatives cannot raise either primitive index: one raising step would leave too few steps for the required total decrease. The interior source cannot reach $T_{\rm top}$ because its C index would rise from i to $s-1$. The top middle source cannot reach $T_{\rm int}$ because its D index would rise from s to $2i-1$.

The top leading bare source has indices $(s,s+1)$ and total index $q+1$. Reaching $T_{\rm int}$ requires three lowering steps. For $i>4$ it would also require raising the D index, which is impossible. For $i=4$ the D index stays fixed, so all three lowerings must occur in C; the factor is $F_C^3R_s=0$. The top order-D middle repair and old lowest-source repair obey the same support bound and cannot produce a cross component.

Choose the old right inverses separately on each fixed C/D primitive type, with no extra kernel component. Then these support statements apply to every source correction as well as the raw derivatives. A change of this gauge changes the third normal only by the lower images already quotiented. The two selected third minors are therefore block diagonal on one common generic open in (v,w).

Consequently, for even $q=3i$,

$$
\boxed{\operatorname{rank}_{\rm gen}\mathfrak A
\ge\rho_{\le2}(q)
+\mu_{4s}(s-1)-\mu_{4s}(s-2)+2,
\qquad s=3i/2.}
\tag{23}
$$

This is additivity of the two specific actual third-normal gains. It is not a claim that all previously known rank bounds may be added.

## Verification and remaining target

The symbolic certificate verifies the inherited universal first C middle lift in the present coordinate system, the exact determinant factorization, and all positive coefficients after $i=3+t$. It records every raw and corrected matrix used in (17)–(19), and reads the established resonant quotient without rewriting it. No physical finite-(q,N) matrix or numerical rank certificate is assembled.

The new result removes two additional actual residual directions across an infinite interior family. It does not prove the remaining normal maps injective, nor the projected-power determinant nonzero. The universal RC proposition remains unresolved.
