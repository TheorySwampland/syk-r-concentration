# Two old sites in the corrected Gaudin Schur square

Date: 2026-10-28. Status: the complete pair-parity representation, exact coefficient filters, rectangular core deficit, and nonzero inverse-variation statement below are proved. They give a precise obstruction to replacing the reduced block by the smaller critical determinant. No determinant recurrence or full-rank conclusion is established.

The unit entry was reread in full. The accepted [one-site Schur operator](gaudin-hierarchy-schur.md) is retained, including every source correction and varying inverse. The pinned pair-collision formulas are used for algebraic identities, without assuming their unresolved diagonal or normal ranks. No finite-instance matrices, numerical ranks, RESULT edit, or commit is used.

## The critical core and the correct filter

Write

$$
r=p-1,\qquad n=3r-1,\qquad
T_{\rm old}=T_n\otimes T_{\{y_1,y_2\}},
$$

so the old algebra has $3r+1=3p-2$ sites. Let $L,f,W$ refer to the core $T_n$, and put

$$
X=y_1+y_2,\qquad \alpha=y_1-y_2,\qquad
X^3=0,\quad X\alpha=0,\quad\alpha^2=-X^2.
$$

The old raising and deletion operators are $\Lambda=L+X$ and $F=f+f_{y_1}+f_{y_2}$. The final, already separated site is denoted $z$, with

$$
q=z-\frac{\Lambda}{p}.
$$

Give the two old pair sites weight zero. The old primitive coefficient is

$$
G=\pi_r^{\rm old}(W^r).
$$

Its constant pair coefficient is exactly

$$
\boxed{
g=S_{2,r}^{\rm old}(W^r),\qquad
S_{2,r}^{\rm old}
=\sum_{j=0}^r\frac{(-1)^jL^jf^j}{j!(r+3)_j}.}
\tag{1}
$$

The denominator is $r+3$. It is not the denominator $r+1$ of the primitive projector in degree $r$ on the critical core $T_{3r-1}$.

For an allowed core Lefschetz component $L^t\xi$, $\xi\in P_{r-t}(T_n)$, the finite Chu–Vandermonde computation gives

$$
\boxed{S_{2,r}^{\rm old}(L^t\xi)
=\frac{2_{\underline t}}{(r+3)_t}L^t\xi.}
\tag{2}
$$

This is the general zero-cluster filter computation in the pinned [all-order cluster reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-all-order-cluster.md), applied with old ambient size $3r+1$. In particular $f^3g=0$.

Write the ordinary core Lefschetz decomposition as

$$
W^r=h_r+L\xi_{r-1}+L^2\xi_{r-2}+\cdots,\qquad
h_r=\pi_r^{\rm core}(W^r).
$$

Then

$$
\boxed{
g=h_r+\frac2{r+3}L\xi_{r-1}
+\frac2{(r+3)(r+4)}L^2\xi_{r-2}.}
\tag{3}
$$

Impossible grades are zero. The last two terms in (3) are actual correlated coefficients. The critical multiplier $h_r$ cannot replace $g$.

## Every pair coefficient

For a core polynomial $c$ with $f^3c=0$, define its pair-symmetric primitive lift by

$$
\mathcal K(c)=c-\frac X2fc+\frac{X^2}{4}f^2c.
\tag{4}
$$

The old coefficients of the accepted Schur pencil are

$$
G=\mathcal K(g),\qquad
H=\mathcal K(\eta),\qquad
B_0=\mathcal K(b),
$$

where

$$
\boxed{
\begin{aligned}
\eta&=\sum_{j=0}^{r+1}\frac{(-1)^jL^jf^j}{j!(r+1)_j}W^{r+1},\\
b&=-\frac1{r+2}S_{2,r}^{\rm old}\bigl(fW^{r+1}\bigr).
\end{aligned}}
\tag{5}
$$

Here $H=\pi_{r+1}^{\rm old}(W^{r+1})$ and $B_0=-\pi_r^{\rm old}F(W^{r+1})/(r+2)$ exactly as before. Each of $\eta,b$ lies in $\ker f^3$. Parameter differentiation also gives

$$
b=\frac{r+1}{r+2}(\mathscr D_2-S_1)g,
\qquad
\mathscr D_2=\sum_{\rm core}a_i^2\partial_{a_i},
\tag{6}
$$

but (5) fixes all coefficients without introducing independent parameters.

On the three even pair coordinates $(v_0,v_1,v_2)$ representing $v_0+Xv_1+X^2v_2$, multiplication by $\mathcal K(c)$ is the exact matrix

$$
\mathsf T(c)=
\begin{pmatrix}
c&0&0\\
-\frac12fc&c&0\\
\frac14f^2c&-\frac12fc&c
\end{pmatrix}.
\tag{7}
$$

The old raising and deletion operators on those coordinates are

$$
\mathbf L=
\begin{pmatrix}L&0&0\\1&L&0\\0&1&L\end{pmatrix},
\qquad
\mathbf f=
\begin{pmatrix}f&2&0\\0&f&2\\0&0&f\end{pmatrix}.
\tag{8}
$$

On an odd coordinate $\alpha v$, the operators in (7)--(8) reduce to multiplication by $c$, $L$, and $f$, respectively. These formulas give every entry, including the pair-degree corrections.

## The proved inverse remains available at the collision

The accepted inverse is

$$
I=M_{\Lambda G}: (T_{\rm old})_r
\xrightarrow{\sim}(T_{\rm old})_{2r+1}.
$$

It remains invertible for generic core weights with the old pair fixed at zero. The actual witness in the pinned [forced-kernel theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-forced-kernel.md) can be chosen with $r$ weight-one sites in the core and all other sites weight zero, including this pair. At that witness, the residual raising exponent for $\Lambda G$ is $r+1$, larger than its source degree $r$. The theorem therefore gives the required square inverse at this same specialization. Openness gives the generic core statement.

Its exact parity blocks are

$$
\boxed{I_- = M_{Lg}:T_{r-1}(T_n)\xrightarrow{\sim}T_{2r}(T_n),}
\tag{9}
$$

and

$$
\boxed{
I_+=\mathbf L\mathsf T(g)=
\begin{pmatrix}
Lg&0&0\\
g-\frac12Lfg&Lg&0\\
-\frac12fg+\frac14Lf^2g&
g-\frac12Lfg&Lg
\end{pmatrix}.}
\tag{10}
$$

The source degrees in (10) are $r,r-1,r-2$ and the target degrees are $2r+1,2r,2r-1$. Its diagonal blocks are rectangular; the inverse of the whole matrix is used. In particular, invertibility of (10) does not justify inverting each displayed diagonal multiplication independently. Both (9) and (10) are available without assuming $c_r\ne0$.

## Complete parity form of the corrected Schur operator

Put $\nu=\binom{3r+1}{r-1}=\binom{3p-2}{p-2}$. The source $U=P_p(T_{\rm old})$ of the accepted $2\nu$ Schur square decomposes as

$$
\boxed{
U_+=\{\mathcal K(\phi):\phi\in\ker f^3|_{T_{r+1}(T_n)}\},
\qquad
U_-=\alpha P_r(T_n).}
\tag{11}
$$

The eliminated source $V=P_r(T_{\rm old})$ decomposes as

$$
V_+=\{\mathcal K(\psi):\psi\in\ker f^3|_{T_r(T_n)}\},
\qquad
V_-=\alpha P_{r-1}(T_n).
\tag{12}
$$

For the retained target $F\oplus D$, with $F=(T_{\rm old})_{r-1}$ and $D=(T_{\rm old})_{2r+2}$, the even core degree lists are

$$
F_+:(r-1,r-2,r-3),\qquad
D_+:(2r+2,2r+1,2r),
$$

and the odd pieces are

$$
\boxed{F_-=\alpha T_{r-2}(T_n),\qquad
D_-=\alpha T_{2r+1}(T_n).}
\tag{13}
$$

Here is an entrywise recipe for the entire even block, rather than an unspecified quotient. In the accepted Schur formula replace

$$
L,f,G,H,B_0,I
\quad\text{by}\quad
\mathbf L,\mathbf f,\mathsf T(g),\mathsf T(\eta),\mathsf T(b),I_+.
$$

Use the source lift (11), and use the literal old primitive projector in degree $r$,

$$
\Pi_+=\sum_{j=0}^r
\frac{(-1)^j\mathbf L^j\mathbf f^j}{j!(r+3)_j},
\qquad
C_+=(\mathbf f\mathbf L|_{F_+})^{-1}\mathbf f.
\tag{14}
$$

All inverses here are either (10) or the fixed Lefschetz inverse. This specifies the complete even source, target, coefficients, and corrections.

The odd block is especially transparent. Omit its common factor $\alpha$ and define

$$
R_-=I_-^{-1}M_g,\quad
R_{0,-}=I_-^{-1}M_b,\quad
Z_-=I_-^{-1}\left(M_\eta-\frac2pM_{Lb}\right),
$$

with $R_-,R_{0,-}$ restricted to $P_r(T_n)$ when used as source maps. Let $\Pi_-=\pi_{r-1}^{\rm core}$ and $C_-=(fL|_{T_{r-2}})^{-1}f$. Put

$$
V_-(\epsilon)=
\frac p2
\left(1-\frac{p\epsilon}{2}\Pi_-Z_-|_{P_{r-1}}\right)^{-1}
\Pi_-(R_-+\epsilon R_{0,-}).
$$

Then the exact odd Schur block is

$$
\boxed{
\begin{aligned}
\mathcal S_-(\epsilon):P_r(T_n)&\longrightarrow
T_{r-2}(T_n)\oplus T_{2r+1}(T_n),\\
u&\longmapsto
\left(
C_-[(R_-+\epsilon R_{0,-})u+\epsilon Z_-V_-(\epsilon)u],\
\epsilon\eta u-\frac1{p^2}L^2(g+\epsilon b)V_-(\epsilon)u
\right).
\end{aligned}}
\tag{15}
$$

The scalar $p=r+1$ in this formula is unchanged from the original one-site branching. No coefficient in (15) is replaced by the critical primitive $h_r$.

## The critical source is in a rectangular block

The critical core has

$$
d_r=\dim P_r(T_{3r-1})=\binom{3r-1}{r-1}.
$$

The target of (15) has dimension $2\binom{3r-1}{r-2}$. Hence

$$
\boxed{
\dim U_- -\dim(F_-\oplus D_-)
=d_r-2\binom{3r-1}{r-2}
=\frac{3d_r}{2r+1}
=\kappa_p,}
\tag{16}
$$

where $\kappa_p=r^{-1}\binom{3r}{r-1}$ is the original reflection exponent. The even block has target excess $\kappa_p$, since the full Schur square has equal source and target dimension.

Thus the smaller critical source appears literally, but its block is not the smaller critical square. For every $\epsilon$, the odd block has kernel dimension at least $\kappa_p$. An actual pair-splitting normal must connect that surplus to the even cokernel. No maximal rank of either diagonal block is inferred from (16).

## Pair splitting and the nonzero inverse correction

Now give the old pair weights $\delta,-\delta$. Let

$$
J=\pi_{r-1}^{\rm core}(W^{r-1}),\qquad
K=\pi_{r-2}^{\rm core}(W^{r-2}).
$$

For $r=1$, set $K=0$ and omit the quadratic term below.

The exact old coefficient is

$$
\boxed{
\begin{aligned}
G(\delta)=\mathcal K(g)
&+r\delta\alpha J\\
&-\frac{r(r-1)\delta^2}{(r+3)(r+4)}
\left[L^2-(r+2)XL+
\frac{(r+2)(r+3)}2X^2\right]K.
\end{aligned}}
\tag{17}
$$

The quadratic term is omitted when $r=1$. This follows by expanding $(W+\delta\alpha)^r$ and applying the actual old projector; the displayed degree-zero pair coefficient is $-r(r-1)L^2K/((r+3)(r+4))$, and (4) supplies its other two pair coefficients.

The first derivatives of the other actual coefficients are

$$
\boxed{
\dot H=p\alpha h_r,\qquad
\dot B_0=-\frac p{p+1}\alpha Q_{\rm core},\qquad
Q_{\rm core}=\pi_{r-1}^{\rm core}f(W^r).}
\tag{18}
$$

The dot means $\partial_\delta|_{\delta=0}$. In particular the critical multiplier enters the mixed $\epsilon\delta$ coefficient through $\dot H$. On an odd source $\alpha u$, its raw contribution is

$$
\dot H(\alpha u)=-pX^2h_ru.
\tag{19}
$$

This is a literal occurrence of the smaller critical multiplication, before eliminating the other rows.

The inverse in the Schur formula also varies, with

$$
\boxed{\dot I^{-1}=-I^{-1}\dot I I^{-1},\qquad
\dot I=M_{\Lambda\dot G}.}
\tag{20}
$$

Its odd-to-even part is emphatically nonzero:

$$
\boxed{\dot I(\alpha v)=-rX^2LJv,\qquad
v\in T_{r-1}(T_n).}
\tag{21}
$$

The core map $LJ:T_{r-1}\to T_{2r-1}$ is generically injective by the same forced-kernel theorem: its residual raising exponent is $r+1$, above source degree $r-1$. At $r=1$ this is ordinary multiplication by $L$ on scalars. Thus (21) is injective on its entire odd source, of dimension $d_r$.

Consequently freezing $I^{-1}$ while extracting (19) omits a nonzero full-column correction. This does not claim that each term survives every final cokernel projection; it shows why its cancellation must be established rather than assumed.

## The full mixed Schur coefficient

For completeness, all forced source and target terms at the mixed order can be recorded without expanding an inverse into arbitrary choices. Use the old notation of the accepted Schur formula:

$$
R=I^{-1}M_G,\quad R_0=I^{-1}M_{B_0},\quad
Z=I^{-1}(M_H-2M_{\Lambda B_0}/p),
$$

$$
K_1=M_{\Lambda^2G},\qquad K_0=M_{\Lambda^2B_0},
$$

and let $\Pi,C$ be the fixed old Lefschetz maps. Then

$$
\begin{aligned}
\dot R&=I^{-1}M_{\dot G}-I^{-1}\dot I R,\\
\dot R_0&=I^{-1}M_{\dot B_0}-I^{-1}\dot I R_0,\\
\dot Z&=I^{-1}(M_{\dot H}-2M_{\Lambda\dot B_0}/p)-I^{-1}\dot I Z.
\end{aligned}
\tag{22}
$$

For

$$
V_0=\frac p2\Pi R,\qquad
V_1=\frac p2\Pi R_0+\frac{p^2}{4}\Pi Z\Pi R,
$$

their forced derivatives are

$$
\dot V_0=\frac p2\Pi\dot R,\qquad
\dot V_1=\frac p2\Pi\dot R_0+
\frac{p^2}{4}\Pi(\dot Z\Pi R+Z\Pi\dot R).
\tag{23}
$$

The full coefficient $\partial_\delta\partial_\epsilon\mathcal S|_{0,0}$ is therefore

$$
\boxed{
u\longmapsto
\left(
C[\dot R_0u+\dot ZV_0u+Z\dot V_0u],\
\dot Hu-\frac1{p^2}
[\dot K_1V_1u+K_1\dot V_1u+\dot K_0V_0u+K_0\dot V_0u]
\right).}
\tag{24}
$$

Equation (24) retains (19), (20), and every forced source correction. The critical core multiplication is one term in this actual coefficient, not its proved diagonal factor.

## Exact two-parameter determinant boundary

Take distinct nonzero core weights in the open where (9)--(10) hold. Pair symmetry makes the diagonal parity blocks even in $\delta$ and the cross blocks odd. The inherited determinant and the unit Schur operations give

$$
\boxed{\det\mathcal S(\epsilon,\delta)
=c_p\,\epsilon^\nu\delta^{\kappa_p}\,
U(\epsilon,\delta),\qquad U(0,0)\ne0.}
\tag{25}
$$

The unit includes $\Delta(a_{\rm core})^{\kappa_p}$, the factors
$\prod_{\rm core}(a_i^2-\delta^2)^{\kappa_p}$,
$(1-\rho^2\delta^2\epsilon^2)^{\kappa_p}$,
and $\prod_{\rm core}(1-\rho a_i\epsilon)^{\kappa_p}$, with $\rho=p^2/(p+1)$, as well as the proved inverse-block units.

At $\delta=0$ the determinant is identically zero for every $\epsilon$, independently of the unknown $c_p$. If $c_p\ne0$, then at generic $\epsilon$ the odd diagonal block must be surjective, the even block must be injective, and the corrected first pair normal must identify their $\kappa_p$-dimensional kernel and cokernel. Any excess diagonal defect would force a $\delta$ order larger than $\kappa_p$.

Neither those ranks nor that corrected normal is proved here. The exact identities (3), (15), (16), and (24) show why a direct $c_p$ versus $c_{p-1}$ factorization cannot be obtained by substituting $h_r$ for $g$ or retaining only (19). A complete recurrence would need the full pair normal with the inverse variation and all correlated lower primitive terms.
