# Interior mixed residual and its primitive repair

Date: 2026-10-28. Status: the source condition, factorization, lift theorem, and quotient reduction below are proved; independent review pending. The exact primitive-repair criterion uses the published rational-normal-curve input identified in [higher moment direction](higher-moment-direction.md).

The interior mixed third coefficient has a uniform field factor, and a substantial part of it is already an actual lower-normal image. For $i+j=q$, $A=q-2i\ge2$, take

$$
\xi\in\ker(F_C^2:P_i(T_q)\to P_{i-2}(T_q)),
\qquad
\eta\in\ker(F_D:P_j(T_{2q})\to P_{j-1}(T_{2q})).
$$

Here $F_C=f_v$, $F_D=f_w$, $M_C=f_{v^2}$, and $M_D=f_{w^2}$ use one common centered direction in each cluster. The selected third target is $(i-1,j-1)$, and its complete coefficient is a scalar string vector times

$$
\boxed{\alpha\otimes a,
\qquad\alpha=F_C\xi,\quad a=M_D\eta.}
\tag{1}
$$

For $A\ge3$, the uniform C-squared/CD scalar theorem proves global absorption whenever $\alpha$ has a primitive C-squared preimage. This includes the entire range $3i\le q-1$ and an explicit submodule in every other range. The complementary D-squared lift is automatic for $3i\ge q+1$; its four-column scalar determinant still has specified possible capacity exceptions.

Only on the arithmetic line $q=3i$ can both field-level square-lift obstructions be nonzero. On that line each obstruction is a single explicit quadratic-moment functional. After both are applied, the remaining coefficient problem has two string coordinates and only the two CD lower columns. This gives a precise infinite-family target for the next calculation; no nonzero third coefficient on that line is claimed here.

## Actual first and second kernel

Use the augmented coefficient family, actual normal corrections, and C/D primitive conventions of [mixed collision](mixed-collision.md). The C/D capacities of the pair $(i,j)$ are $(A,B)$ with

$$
A=q-2i\ge2,\qquad B=2i\ge2,
\qquad A+B=q.
$$

There are middle and one-step highest old-kernel copies

$$
x_{mathrm m}(\xi,\eta)=(L\xi\eta,q^2\xi\eta/4),
$$

$$
x_{mathrm h}(\xi,\eta)=(K_1(A,B)\xi\eta,0),
\qquad K_1=Y-(B/A)X.
\tag{2}
$$

Both have zero first normal throughout this interior. A first derivative lowers the pair's total primitive index by at most one. At total index $q-1$, the accessible target pairs have C capacity at least two, and their complete old four-column blocks are invertible. At total index q, the bottom old row is already onto. These are the inherited string-rank statements, with no new generic rank assumption.

The same support argument identifies every possible second old-cokernel component. A component with total primitive index $q-2$ must come from exactly two lowerings. Its C-squared, CD, and D-squared factors are respectively

$$
F_C^2\xi\otimes\eta,\qquad
F_C\xi\otimes F_D\eta,\qquad
\xi\otimes F_D^2\eta.
\tag{3}
$$

All vanish under the hypotheses above. Second components of total index $q-1$ or q are in the old image. Therefore both copies in (2) already belong to the **complete first- and second-normal kernel**. Their first and second coefficients can be corrected through the old image. No leading bare-source graph or boundary first-normal repair is needed in this interior setting.

The statement extends by linearity to the entire tensor subspace

$$
\ker F_C^2\otimes\ker F_D
$$

in each copy, including non-decomposable tensors. The [joint quadratic-kernel note](quadratic-collision-kernel.md) treats its combination with the complementary tensor family.

## Factorization of the selected third target

The target pair $(i-1,j-1)$ has capacities $(A+2,B+2)$ and total primitive index $q-2$. Its old cokernel has four string coordinates: both capacities are at least four, so the old highest $K_3$ source is present.

Every term of bidegree $CD^2$ in this target has the factor (1). There is only one C direction, and lowering its primitive index once gives $F_C\xi$. For the two D directions, the repeated-site term and the two-site term reduce to the same moment on $\eta\in\ker F_D$. More explicitly,

$$
\operatorname{pr}_{Y^3P_{j-1}}(Z_w^2\eta)
=\frac{2Y^3M_D\eta}{B(B+1)(B+2)},
$$

$$
\operatorname{pr}_{Y^2P_{j-1}}(Z_{w^2}\eta)
=-\frac{Y^2M_D\eta}{(B+1)(B+2)}.
\tag{4}
$$

The degree-preserving first component is $YH_w\eta/B$, and

$$
F_D(H_w\eta/B)=-2M_D\eta/B.
\tag{5}
$$

Thus first-source and second-source corrections also have the same final D field. Old-block inverses preserve the separate primitive types. Equations (4)–(5) therefore apply to the fully corrected third coefficient, not only the raw multiplier.

The other cubic bidegrees cannot contribute to this selected target. Pure C-cubed and D-cubed terms do not lower both cluster indices. The $C^2D$ term contains the sole D lowering $F_D\eta=0$. Consequently the actual selected third normal, on a common one-parameter splitting, is exactly its $CD^2$ coefficient with factor (1).

This is a statement about this target. A different pure-C third target can involve $F_CM_C\xi$, which is not forced to vanish by $F_C^2\xi=0$. That distinction is retained below.

## A canonical global CD lift

For either Boolean block, put $F=f_u$, $M=f_{u^2}$, and

$$
H_u=\sum_a u_a(1-2z_af_a).
$$

The exact commutators give

$$
[f,H_u]=-2F,\qquad [F,H_u]=-2M.
$$

For $\eta\in\ker f\cap\ker F$, the vector

$$
\boxed{\zeta=-H_u\eta/2}
\tag{6}
$$

is primitive and satisfies

$$
F\zeta=M\eta,\qquad F^2\zeta=0.
\tag{7}
$$

Thus the two CD lower sources $\xi\otimes\zeta$ are available for the actual candidate (1) **without any surjectivity hypothesis**. Their C-squared collateral output is zero because $F_C^2\xi=0$, and their D-squared collateral output is zero by (7). They produce the field $\alpha\otimes a$ only in the required CD target. This is a global lower-normal lift, not a projected independent choice of equations.

## Complementary square lift

If $\beta\in P_{i+1}(T_C)$ satisfies $F_C^2\beta=\alpha$, then the two C-squared lower sources $\beta\otimes a$ have zero CD and D-squared collateral because $F_Da=0$. The inherited weighted-power theorem supplies such a lift for every $\alpha$ when

$$
q\ge3(i+1)-2,
\qquad\text{equivalently}\qquad3i\le q-1.
\tag{8}
$$

The [uniform interior scalar theorem](interior-mixed-symbol.md) proves that the two C-squared and two CD columns span the whole four-dimensional old cokernel whenever the target capacities satisfy $a_C\ge5$, $a_D\ge3$. Here $a_C=A+2$, $a_D=B+2$. Therefore:

**Absorption theorem.** If $A\ge3$ and $3i\le q-1$, every selected third class with source in $\ker F_C^2\otimes\ker F_D$, in either old-kernel copy, is an actual global second-normal image.

The theorem includes $i=1$ whenever $q\ge5$: the asymmetric scalar extension permits target D capacity four. It uses only the C-squared and CD columns, so the absent D-squared highest source at $i=1$ causes no substitution of a nonexistent column.

The same conclusion holds in every range with $A\ge3$ whenever

$$
\boxed{\xi\in\ker F_C+
\bigl(\ker F_C^2\cap\operatorname{im}(F_C:P_{i+1}\to P_i)\bigr).}
\tag{9}
$$

Indeed the first summand has $\alpha=0$. In the second, write $\xi=F_C\beta$; then $\alpha=F_C^2\beta$ gives the same actual square lift. This is an exact condition for $\alpha$ to lie in $F_C^2P_{i+1}$: if $F_C\xi=F_C^2\beta$, then $\xi-F_C\beta\in\ker F_C$, and $F_C\beta\in\ker F_C^2$.

In the opposite direction, a D-squared lift of a supplies pure D-squared lower sources $\alpha\otimes\vartheta$, because $F_C\alpha=0$. The inherited theorem guarantees $F_D^2\vartheta=a$ for every a when

$$
2q\ge3(j+1)-2,
\qquad\text{equivalently}\qquad3i\ge q+1.
\tag{10}
$$

The two CD and two D-squared scalar columns are generically independent over $\mathbb Q(q,A)$. Their determinant has the explicit degree-nine capacity polynomial in the linked scalar note. Its nonvanishing at every admissible high-index capacity has not been proved; for fixed q there are at most nine possible capacity roots. Accordingly, (10) gives global absorption on that specified scalar open, rather than an unconditional all-capacity theorem.

The edge $A=2$ must keep its source count: the C-squared highest lower source has capacity zero and is absent. The four-column C-squared/CD theorem above is not specialized across that missing source. The CD/D-squared criterion and the field conditions below still apply where their actual columns exist.

## Primitive weighted Euler lift

The [quadratic-kernel note](quadratic-collision-kernel.md) strengthens the D repair condition. In degree r of a block of dimension N, define

$$
\widehat H_r=H_u+\frac{2LF}{N-2r+2}.
$$

It preserves $P_r$. On $\chi\in P_r\cap\ker F^2$, with $b=N-2r$, its exact identity gives

$$
F^2\widehat H_r\chi
=-\frac{4(b+3)}{b+2}MF\chi.
\tag{11}
$$

Consequently, if $\eta=F_D\chi$ is in $\ker F_D$, then

$$
\vartheta=-\frac{N-2j}{4(N-2j+1)}\widehat H_{j+1}\chi
\quad\text{satisfies}\quad F_D^2\vartheta=M_D\eta.
\tag{12}
$$

Thus the D-square lift is automatic already on $\ker F_D\cap\operatorname{im}F_D$, without the range (10). Its possible failure is confined to the quotient of $\ker F_D$ by this subspace, namely the F-Jordan strings of length one ending at degree j. This is stronger than requiring $\eta\in\operatorname{im}F_D^2$.

Equation (11) also shows that the possible pure-C third field $F_CM_C\xi$ has a primitive C-squared preimage. A nonzero such field alone is therefore not evidence of a new collision rank; its full string quotient still matters.

## Exact square-lift quotient dimension

For a block of dimension N and degree r, let $\rho_{r,k}$ be the exact rank of $F^k:P_r\to P_{r-k}$ on the distinct-weight locus. Define

$$
E_{N,r}=
\frac{\operatorname{im}(F:P_r\to P_{r-1})\cap\ker F}
{\operatorname{im}(F^2:P_{r+1}\to P_{r-1})\cap\ker F}.
\tag{13}
$$

This quotient consists of the F-Jordan strings of length exactly two ending at degree $r-1$, and

$$
\dim E_{N,r}
=\rho_{r,1}-\rho_{r,2}-\rho_{r+1,2}+\rho_{r+1,3}.
\tag{14}
$$

For the walk formula assume $r\ge2$ and $A=N-2r\ge2$. Put

$$
c_m(t)=\sum_{k=0}^{\lfloor m/2\rfloor}(-1)^k\binom{m-k}{k}t^k.
$$

The inherited confined-walk ranks give the compact exact formula

$$
\boxed{\dim E_{N,r}=[t^{3r-N}]
\frac1{c_A(t)c_{A+1}(t)c_{A+2}(t)}.}
\tag{15}
$$

Here a negative coefficient index means zero. To prove it, let $C_m(x)=c_m(x^2)$; these polynomials satisfy $C_m=C_{m-1}-x^2C_{m-2}$. The generating function for walks confined to $[0,h]$ and ending at b is $x^bC_{h-b}/C_{h+1}$. Substituting the four walk terms corresponding to (14) gives

$$
x^{A-2}\left(\frac1{C_A}-\frac1{C_{A+1}}+\frac{x^2}{C_{A+2}}\right)
=\frac{x^{3A}}{C_AC_{A+1}C_{A+2}}.
$$

The final equality is the Cassini identity
$C_AC_{A+1}-C_{A-1}C_{A+2}=x^{2A}$, proved directly from the same recurrence. Extracting the coefficient with $N=A+2r$ gives (15). The reciprocal $1/c_m$ has nonnegative coefficients, since it is the normalized top-endpoint walk generating function. For $A\ge2$, the product in (15) has positive coefficients in every nonnegative degree. Therefore

$$
\dim E_{N,r}=0\ (3r<N),\qquad
\dim E_{N,r}=1\ (3r=N),\qquad
\dim E_{N,r}>0\ (3r>N).
\tag{16}
$$

Apply this to $(N,r)=(q,i)$ on C and $(2q,j)$ on D. Their coefficient indices are respectively $3i-q$ and $q-3i$. Hence **both field-level square-lift quotients can be nonzero only at $q=3i$**, where both have dimension one. This statement is independent of the remaining scalar-minor exceptions.

## Exact moment criterion and the arithmetic line

The exact primitive-repair theorem in [higher moment direction, equation (15)](higher-moment-direction.md) identifies these field obstructions, not merely their dimensions. It gives

$$
\boxed{\alpha\in F_C^2P_{i+1}
\quad\Longleftrightarrow\quad M_C^{A-1}\alpha=0,}
$$

$$
\boxed{a=M_D\eta\in F_D^2P_{j+1}
\quad\Longleftrightarrow\quad M_D^{2i}\eta=0.}
\tag{17}
$$

This uses the same distinct actual weights and the published exceptional-divisor restriction-image theorem specified in that note. The ambient preimage $-L_D\eta/2$ would not suffice: although $F_D^2(-L_D\eta/2)=a$, its ordinary lowering is $-i\eta$ and it is not primitive.

On $q=3i$, one has $A=i$, $j=2i$, and the two obstructions are the scalars

$$
\boxed{\lambda_C=M_C^{i-1}F_C\xi,
\qquad \lambda_D=M_D^{2i}\eta.}
\tag{18}
$$

Both are generically nonzero functionals on the specified source spaces. The moment-power theorem makes $M_D^{2i}:K^{(2)}_{2i}(T_{6i})\to\mathbb C$ onto. On C, $F_C:P_i(T_{3i})\to P_{i-1}$ is onto; hence $F_C(\ker F_C^2)=\ker F_C$ at the target, and the same power theorem makes $M_C^{i-1}$ onto constants there.

For $i\ge3$, the target capacities are $(i+2,2i+2)$ and the old cokernel has four coordinates. Use the genuine one-dimensional quotient maps of $P_{i-1}(T_C)$ and $P_{2i-1}(T_D)$ by their square images, normalized so their restrictions to $\ker F_C$ and $\ker F_D$ are respectively $M_C^{i-1}$ and $M_D^{2i-1}$. The exact repair theorem and codimension-one statement guarantee these global quotient functionals; literal moment powers on the whole primitive target are not substituted for them. Applying their tensor product kills every C-squared and D-squared lower image, while the two CD columns remain. On the candidate field their value is exactly the product in (18). The two CD columns are independent by the uniform C-squared/CD determinant. Thus the outstanding selected third test on this arithmetic family is exactly a two-coordinate string quotient multiplied by $\lambda_C\lambda_D$.

The source in (2) is already a full second-normal kernel here. Its D-squared lower-one coefficient has an ordinary old-image correction in the invertible four-column block of capacities $(i,2i+2)$. That correction must contribute $\mathfrak A_Cx_{02}$ to the actual $CD^2$ coefficient; no boundary bare repair is inserted. The actual corrected coefficient in the two-coordinate quotient remains to be calculated separately.

## A different third target is not automatically zero

The condition $F_C^2\xi=0$ does not imply $F_CM_C\xi=0$ in this interior. A uniform construction demonstrates the distinction for every $i\ge2$ and $q\ge2i+2$.

On five C sites put

$$
U=z_1-z_2,\qquad
V=\frac{z_3-z_4}{v_3-v_4}-\frac{z_3-z_5}{v_3-v_5}.
$$

Then $fU=fV=F_CV=0$ and

$$
F_C^2(UV)=0,\qquad
F_CM_C(UV)=(v_1-v_2)(v_4-v_5)\ne0.
\tag{19}
$$

On the remaining $q-5\ge2(i-2)+1$ sites choose a nonzero primitive $\psi$ of degree $i-2$ annihilated by $F_C$; the standard barycentric vector $R_{i-2}$ supplies one by Lagrange interpolation. Put $\xi=UV\psi$. Deletion is a derivation across these disjoint supports, so $f\xi=F_C^2\xi=0$. The base-degree-zero component of $F_CM_C\xi$ is exactly the nonzero scalar in (19) times $\psi$; its other term has base degree one and cannot cancel it.

Thus the selected-target factorization (1) is not a claim that all cubic channels vanish. Equation (11) supplies a primitive square preimage for this other field, but an actual pure-C third vector must still be compared with the complete C-squared string image before any rank conclusion.

## Continuation boundary

The completed family theorem is global absorption in the full low-index range and on the explicit C-image submodule, plus an exact reduction of all field-level square-lift failures to shared moment operators. The high-index CD/D-squared scalar exceptions remain as recorded in the scalar note. The arithmetic family $q=3i$, $i\ge3$, has a concrete two-coordinate third-normal test with generically nonzero field factors. No new RC parameter range is inferred from these auxiliary results.
