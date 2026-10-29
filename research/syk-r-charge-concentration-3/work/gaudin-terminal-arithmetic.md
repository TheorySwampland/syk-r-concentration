# The terminal differential operator and its arithmetic boundary

Date: 2026-10-28. Status: the full differential realization, positive Sturm weight, boundary correction, and prime reduction below are proved; independent review pending. No nonzero boundary Green coefficient or terminal determinant formula is inferred from them.

This uses the complete operator in [gaudin-two-row-operator.md](gaudin-two-row-operator.md), including every channel $0\le r\le4$, and retains the actual Schur correction of [gaudin-two-row-green.md](gaudin-two-row-green.md). Throughout, $p\ge5$. The parameter $p$ and the polynomial degree remain symbolic; no finite physical matrix is evaluated.

## The positive diagonal change of metric

Write $V=xy$, $t=(x+y)/\sqrt V$, and define

\[
\sum_{m\ge0}q_m(t)z^m=(1-tz+z^2)^{-2}.
\]

For $a+b=p$, $a\ge b$, the monic parameter-$1/2$ Jack polynomial is

\[
P_{a,b}(x,y)=V^{p/2}\frac{q_{a-b}(t)}{a-b+1}.
\]

This is an algebraic parity notation: the resulting expression is a polynomial in $x,y$. No square-root choice is involved. Put

\[
R_s(t)=\frac{q_{p-2s}(t)}{p-2s+1},\qquad
0\le s\le\lfloor p/2\rfloor,
\qquad
\mathcal H_p=\operatorname{span}\{R_s\}.
\]

Thus \(\mathcal H_p\) is the space of polynomials of parity $p$ and degree at most $p$. The Gegenbauer scalar product with density

\[
w_0(t)=(4-t^2)^{3/2},\qquad -2<t<2,
\]

and normalization $1/(2\pi)$ gives

\[
\lVert R_s\rVert_G^2=\frac{p-2s+3}{p-2s+1}.
\]

The accepted stable Fock norm is this norm divided by

\[
z_s=(p-s+3)(s+1).
\]

Let \(\mathsf Z_pR_s=z_sR_s\). Then \(\mathsf Z_p\) is positive and invertible. On a homogeneous Laurent sector of degree $k$, it has the differential realization

\[
\mathsf Z_k=\frac{(k+4)^2-4-\mathcal C}{4},\qquad
\mathcal C=(t^2-4)\partial_t^2+5t\partial_t,
\qquad \mathcal Cq_m=m(m+4)q_m.
\tag{1}
\]

The Gegenbauer adjoints of multiplication by $x+y$ and $xy$ on the Laurent extension are multiplication by $(x+y)/(xy)$ and $1/(xy)$. Their polynomial adjoints are followed by projection to nonnegative lower-row index. Consequently, for $d_r=M_{q_r}^*$ in the stable Fock metric,

\[
d_r\mathsf Z_p
=\mathsf Z_{p-r}\Pi_{\mathrm{pol}}M_{q_r(x^{-1},y^{-1})}.
\tag{2}
\]

This identity also follows directly by taking adjoints in the two metric formulas. It keeps the polynomial projection in (2).

## The complete second-order operator

Put

\[
c_r=\binom{2p-2}{r}^{-1},\qquad
(e_0,e_1,e_2,e_3,e_4)=(1,2t,t^2+2,2t,1),
\]

\[
(q_0,q_1,q_2,q_3,q_4)
=(1,2t,3t^2-2,4t^3-6t,5t^4-12t^2+3).
\]

Here $E_r(x,y)=V^{r/2}e_r(t)$, while

\[
q_r(x^{-1},y^{-1})=V^{-r/2}q_r(t).
\]

Define the three actual coefficient polynomials

\[
K_p=\sum_{r=0}^4c_re_rq_r,\qquad
J_p=\sum_{r=0}^4c_re_rq_r',\qquad
U_p=\sum_{r=0}^4r c_re_rq_r.
\tag{3}
\]

Before polynomial projection, (1)--(2) give the exact operator

\[
\boxed{
\begin{aligned}
\mathcal L_pf={}&\frac14(4-t^2)K_pf''
+\frac14\bigl[-5tK_p+2(4-t^2)J_p\bigr]f'\\
&+\frac{p+6}{4}\bigl[(p+2)K_p-2U_p\bigr]f.
\end{aligned}}
\tag{4}
\]

Indeed, its $r$-th term before expanding derivatives is

\[
\frac{c_re_r}{4}
\bigl((p-r+4)^2-4-\mathcal C\bigr)(q_rf).
\]

Using \(\mathcal Cq_r=r(r+4)q_r\), the constant factor simplifies to $(p+6)(p+2-2r)$. Thus (4) is a sum of every actual channel, not a differential approximation.

Let

\[
\delta_p=(p-2)(p-1)(2p-5)(2p-3).
\]

The quartic in (3) is explicitly

\[
\boxed{
K_p(t)=\frac{2p-1}{\delta_p}
\left[
3pt^4+(4p^2-18p+2)t^2+2p^3-13p^2+25p-8
\right].}
\tag{5}
\]

The other two polynomials remain exactly specified by (3); no coefficient is suppressed.

## The exact projection defect

Let $A_p$ be the actual principal block of $T_{p-1}$ on at most two rows, including the row endpoint, in the basis $R_s$. Let \(\Pi_p\) be the Gegenbauer projection onto \(\mathcal H_p\). Then

\[
\boxed{
A_p\mathsf Z_p=\Pi_p\mathcal L_p-R_0\ell_p.
}
\tag{6}
\]

The functional \(\ell_p\) is supported only at $R_0,R_1,R_2$, with

\[
\boxed{
\begin{aligned}
\ell_p(R_0)&=
-\frac{3(p+5)(2p^3+5p^2-11p-8)}{(p+3)\delta_p},\\
\ell_p(R_1)&=
-\frac{12(p+1)(p+4)(2p^2-3p-3)}{(p-1)(p+3)\delta_p},\\
\ell_p(R_2)&=-\frac{30(p+1)}{\delta_p},\\
\ell_p(R_s)&=0\quad(s\ge3).
\end{aligned}}
\tag{7}
\]

Here is why the defect has exactly this support. In the Laurent expansion of (2), a term with lower-row index $-1$ is killed by \(\mathsf Z_{p-r}\), whose eigenvalue is $(a+3)(b+1)$. Multiplication by $E_r$ can raise the lower row by at most two. Therefore a discarded Laurent term can return to the polynomial sector only from lower-row index $-2$, and then only to $R_0$. Since $r\le4$, its input lower-row index is at most two. Terms with lower-row index below $-2$ do not return.

For completeness, put $u(m)=m(m+3)/((m+1)(m+2))$. The coefficients that return the lower-row index $-2$ to zero are $u(p+2)u(p+1)$, $2u(p+1)$, and $1$ for channels $r=2,3,4$. The diagonal factor on that discarded term is $-(p-r+5)$. Multiplying these by the corresponding Laurent coefficients of $q_r(x^{-1},y^{-1})R_s$ and by $c_r$ gives (7). This proves (6) without deleting any boundary contribution.

## The actual Schur boundary

Write the original, unaltered matrix as

\[
A_p=\begin{pmatrix}a_0&v^{\mathsf t}\\u&C_p\end{pmatrix}.
\]

Both $u,v$ are supported at the first two lower-row indices. Directly from the same full ladder, their nonzero coefficients are

\[
\boxed{
\begin{aligned}
a_0&=\frac{p(2p^2+p-5)}{(p-1)(p+1)(2p-3)},\\
v_1&=\frac{2p^2-3p-1}{(p-1)^2(2p-3)},
&v_2&=\frac1{(p-1)(2p-3)},\\
u_1&=\frac{2p(2p^2+5p-1)}{(p-1)(p+1)^2(2p-3)},\\
u_2&=\frac{3p(p-3)(2p^2+p-9)}{(p-2)(p-1)^2(p+1)(2p-5)(2p-3)}.
\end{aligned}}
\tag{8}
\]

Thus the canonical terminal pivot and its endpoint observation remain

\[
D_p=C_p-u a_0^{-1}v^{\mathsf t},\qquad
(e_0^{\mathsf t}A_p^{-1})_{s\ge1}
=-a_0^{-1}v^{\mathsf t}D_p^{-1}.
\tag{9}
\]

The diagonal gauge in (6) does not remove this Schur term: eliminating its endpoint gives precisely $D_p\mathsf Z_{p,\mathrm{tail}}$. Equations (6)--(9) distinguish the Laurent projection defect from the canonical endpoint Schur correction; both are retained.

## A positive Sturm form with a finite projection obstruction

The complete coefficients satisfy the additional exact identity

\[
2J_p-K_p'=\alpha_pK_p',\qquad
\alpha_p=\frac4{2p-1}.
\tag{10}
\]

Viewing $K_p$ as a quadratic polynomial in $z=t^2$, its discriminant is

\[
-\frac{4(p+1)(2p-1)^2(2p+1)(p^2-3p-1)}{\delta_p^2}<0.
\]

Its leading coefficient is positive. Hence $K_p(t)>0$ for every real $t$ and every integer $p\ge5$. Define the positive weight

\[
w_p(t)=(4-t^2)^{3/2}K_p(t)^{\alpha_p}\qquad(-2<t<2).
\]

Equations (4) and (10) give

\[
\boxed{
\mathcal L_pf
=\frac1{4w_p}\frac d{dt}
\left[(4-t^2)K_pw_p f'\right]
+\frac{p+6}{4}\bigl[(p+2)K_p-2U_p\bigr]f.
}
\tag{11}
\]

The integration boundary term vanishes for polynomials. Thus \(\mathcal L_p\) is symmetric on polynomials for this positive scalar product. This is an exact organization of the actual coefficients, not the original stable Fock adjointness.

The actual finite operator in (6) nevertheless uses \(\Pi_p\), the projection for $w_0$, and the nonzero functional \(\ell_p\). It uses neither the projection for $w_p$ nor an uncorrected compression. Positivity of $w_p$ alone therefore does not give a sign for (9).

One precise finite consequence is available. Let \(\Pi_p^{w}\) be the orthogonal projection for $w_p$, and put

\[
\mathsf J_p=\Pi_p^{w}\mathcal L_p|_{\mathcal H_p}.
\]

This is selfadjoint for a positive Gram matrix and is pentadiagonal in the orthogonal parity-polynomial basis for $w_p$. Since \(\mathcal L_p\) raises degree by at most four, only two degrees lie above \(\mathcal H_p\). Therefore

\[
\boxed{\operatorname{rank}(A_p\mathsf Z_p-\mathsf J_p)\le3.}
\tag{12}
\]

The two projection channels and the one actual row correction account for this bound. No positivity or invertibility of \(\mathsf J_p\) is asserted, and dropping the rank-three difference would change the operator.

## The nonapparent singularity and the polynomial obstruction

At each of the four simple complex zeros of $K_p$, the local exponents of \(\mathcal L_pf=0\) are

\[
0,\qquad -\alpha_p=-\frac4{2p-1}.
\]

The exponent difference is nonintegral. These are genuine regular singularities; a rational scalar gauge in the same coordinate cannot discard them to produce an ordinary Gegenbauer equation.

There is also an elementary obstruction to using a polynomial homogeneous zero mode. For any integer $m\ge0$,

\[
\boxed{
[t^{m+4}]\mathcal L_p(t^m)
=\frac{3p(m+p+6)}{4\delta_p}
\left[(2p-1)(p-2-m)-16\right].
}
\tag{13}
\]

The two possible power exponents at infinity are $-p-6$ and $p-2-16/(2p-1)$. Neither is a nonnegative integer for $p\ge5$: the odd integer $2p-1\ge9$ does not divide $16$. Hence \(\mathcal L_pf=0\) has no nonzero polynomial solution. This does not prove a projected boundary coefficient nonzero, because (6) allows the two overflow degrees and its separate row correction.

## The exact prime degeneration

Let \(\ell\ge5\) be a prime dividing $2p-1$. All coefficients in (3)--(4) are \(\ell\)-integral: \(\delta_p\equiv6\pmod\ell\). Moreover

\[
c_r\equiv(-1)^r\pmod\ell\qquad(0\le r\le4).
\]

Reducing the complete operator, not its individual Sturm factors, gives

\[
\overline K_p=0,\qquad
\overline J_p=2t(t^2-2),\qquad
\overline U_p=2(t^4-4t^2+2).
\]

Consequently the full order-two equation degenerates exactly to

\[
\boxed{
\overline{\mathcal L}_p
=-t(t^2-4)(t^2-2)\partial_t
-\frac{13}{2}(t^4-4t^2+2).
}
\tag{14}
\]

This congruence is a symbolic parameter reduction; it does not evaluate a finite physical matrix. The fractional exponent in (11) cannot itself be reduced at this prime, so (14) must be obtained from the complete rational coefficients (4).

When \(\ell=2p-1\) is prime and $p\ge7$, the entire bridge (6) is \(\ell\)-integral and \(\mathsf Z_p\) is a unit diagonal. Indeed, all factors in $z_s$ are positive and less than \(\ell\); the monic Gegenbauer polynomials through degree $p+4$ have denominators dividing integers at most $p+5<\ell$. The coefficients (7) also have unit denominators. Thus (14) transports to the actual full terminal matrix with its projection and boundary row intact.

In this range the explicit reductions of the boundary data are

\[
\overline a_0=-\frac43,\qquad
\overline v=(4,1),\qquad
\overline u=\left(\frac89,-\frac{20}{3}\right),
\]

\[
\overline\ell_p(R_0)=\frac{66}{7},\qquad
\overline\ell_p(R_1)=-\frac{216}{7},\qquad
\overline\ell_p(R_2)=-\frac{15}{2}.
\tag{15}
\]

In particular the original Schur pivot becomes

\[
\boxed{
\overline D_p
=\overline C_p+
\begin{pmatrix}2/3\\-5\end{pmatrix}
(4,1),
}
\tag{16}
\]

with the displayed vectors embedded in the first two boundary coordinates. The rank-one term is not discarded in the first-order degeneration.

## Remaining connection coefficient

The full terminal problem now has two exact additional descriptions: a positive-weight differential operator with at most three finite projection/boundary corrections, and, in the stated prime family, the first-order reduction (14) with the explicit correction (15)--(16). These descriptions retain all interior coefficients and both boundary effects.

Neither proves that a requested component of $v^{\mathsf t}D_p^{-1}$, or its contraction with the incoming full-length source, is nonzero. A proof would still have to control the connection coefficient after the two overflow modes and the boundary row are imposed. The homogeneous polynomial obstruction (13) and the positive Sturm weight do not provide that control.

The main branch's independent [gamma prime congruence](gaudin-gamma-prime-congruence.md) obtains its arithmetic conclusion from the complete stable zero mode and its retained rank-one boundary. No such conclusion is imported into this terminal reduction. No finite-$p$ instance, numerical rank, symbolic finite-$p$ matrix, output-record edit, or repository commit is used.
