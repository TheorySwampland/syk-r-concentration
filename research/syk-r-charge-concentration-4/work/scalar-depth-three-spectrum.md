# The full matched scalar depth three spectrum

Date: 2026-11-01. Status: complete symbolic stable and boundary determinant formulas, with nonzero actual self-normal coefficients, pending independent review. The proof treats the entire six-dimensional scalar source and its actual quotient target. It does not enumerate physical parameter pairs or use numerical exterior-rank certificates.

The [entry](../ENTRY.md) was reread in full. This channel is $M_{3,0}$, distinct from the previously completed $M_{1,2}$ channel. The bounded-offset auxiliary machinery of [the first-depth spectrum](first-depth-spectrum.md) is reused, while its body pairing is replaced completely.

## Actual body quotient and highest basis

Put $n=2h\ge8$ and $U=\operatorname{Sym}^n\mathbb C^2$. Use the actual alternating spin net

$$
\Omega_0=xF-yH-zE.
$$

The critical body source and target are

$$
B=(M_{3,0})_2=S_2=R_2\oplus R_0,
\qquad (M_{3,0})_4=S_4/\mathcal H_4,
\qquad \dim B=6.
\tag{1}
$$

Here $R_L$ denotes spin $L$, and $\mathcal H_4$ is the complete harmonic Cartan summand. The two highest source vectors are

$$
\gamma_2=x^2,\qquad \gamma_0=xz-y^2.
\tag{2}
$$

The actual scalar inverse-system potential is

$$
\Phi(X,Y,Z)=(Y^2-4XZ)^3.
\tag{3}
$$

The highest relation $x^4$ annihilates (3), and equivariance supplies its complete orbit $\mathcal H_4$. The remaining spin-two and spin-zero parts of degree four differentiate (3) nontrivially, so its degree-four annihilator is exactly $\mathcal H_4$. It therefore gives the perfect actual source-target pairing. We divide its Weyl-translated moments by $384$, the value of $\langle W(x^2),y^2x^2\rangle$, to fix one common normalization.

The auxiliary exterior square is $\bigoplus_{J=1,3,\ldots,n-1}R_J$. Its highest vector $w_J$ and nonzero contravariant norm $N_J$ are those in the cited auxiliary calculation. For total spin $T$ and $c=J+L-T$, use the complete highest vector

$$
v_{J,L,c}=\sum_{i=0}^{c}
(-1)^i\binom ci
\frac{(2L-c+1)_i}{(2J)_{\underline i}}
F_A^iw_J\otimes F_B^{c-i}\gamma_L.
\tag{4}
$$

Only $0\le c\le2\min(J,L)$ is retained. The body lowering operator here is $F_B=2y\partial_x+z\partial_y$; there is no positive body-label generator.

For odd $3\le T\le n-3$, the four highest summands are

$$
(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,0,0).
\tag{5}
$$

For even $2\le T\le n-2$, the two summands are

$$
(J,L,c)=(T-1,2,1),(T+1,2,3).
\tag{6}
$$

Let $M_T$ be the Frobenius matrix of

$$
K_0=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2
\tag{7}
$$

in these highest vectors, with row $J$ divided by $N_J$. The full [odd matrix](scalar-depth-three-odd.json) and [even matrix](scalar-depth-three-even.json) are derived by [scalar_depth_three.py](scalar_depth_three.py). All entries lie in $\mathbb Q(n,T)$; no growing auxiliary polynomial is expanded, and both parameters remain symbolic.

## Stable determinant

Put

$$
A=n(n+2),\qquad B=T(T+1).
$$

For odd total spin, define the exact quartic

$$
\begin{aligned}
P(A,B)={}&64B^4-(144A+512)B^3
+(112A^2+256A+768)B^2\\
&+(-34A^3+80A^2-192A)B
+3A^4-12A^3-96A^2.
\end{aligned}
\tag{8}
$$

The stable odd determinant is

$$
\boxed{
\det M_T=
\frac{108864(T+1)(2T+3)(2T+5)}{T(2T-1)(2T+1)}
P\bigl(n(n+2),T(T+1)\bigr).}
\tag{9}
$$

The stable even determinant is

$$
\boxed{
\det M_T=
\frac{1728(n-2T)(T+1)(T+2)(2T+3)(n+2T+2)}
{T(T-1)(2T+1)}
\bigl(n(n+2)+4-2T(T+1)\bigr).}
\tag{10}
$$

Every displayed prefactor is nonzero in its physical stable range. Thus the even candidates are precisely

$$
T=h\quad(h\text{ even}),\qquad
T(T+1)=2h(h+1)+2\quad(T\text{ even}).
\tag{11}
$$

The odd candidates are the positive odd roots of (8) in the actual range. An integer classification of those quartic roots is not required below.

## Complete representation boundary

The [boundary calculation](scalar-depth-three-boundary.md) deletes absent auxiliary summands before evaluating the remaining matrix. Its exact determinants are

| Total spin | Highest multiplicity | Determinant |
| --- | ---: | --- |
| $T=1$ | $3$ | $-2540160(n-2)(n+4)(3A^2-56A+64)$ |
| $T=n-1$ | $3$ | $\displaystyle\frac{189n^3(n-8)(n-2)(2n+1)(n^2-28n+12)}{(n-1)(2n-3)}$ |
| $T=n+1$ | $1$ | $n(n-8)$ |
| $T=n$ | $1$ | $\displaystyle\frac{12n(n-2)(n+1)}{n-1}$ |

There is no total-spin-zero summand. For even $n\ge10$, every boundary determinant is nonzero. In particular $3A^2-56A+64>0$ for $A\ge80$, and the roots $14\pm2\sqrt{46}$ of the other quadratic are not integers.

At $h=4$, the stable and boundary calculations together give the multiplicity-one joint kernel

$$
\boxed{R_3\oplus R_4\oplus R_5\oplus R_6\oplus R_7\oplus R_9.}
\tag{12}
$$

It has dimension 74 before restoring the physical symplectic factor. This is an algebraically forced representation exception. The boundary note retains its exact matrices and axial cofactors; it is not inferred from a stable determinant with nonexistent summands.

## Actual axial normal

Take $\Omega_\lambda=xF-\lambda yH-zE$. Its literal compound derivative is

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{13}
$$

Use the same complete quotient pairing and row normalization to obtain $M'_{\rm ax}$. Define

$$
\mathcal D(n,T)=\operatorname{tr}\bigl(\operatorname{adj}(M_T)M'_{\rm ax}\bigr).
\tag{14}
$$

At a determinant zero, a nonzero (14) proves both corank exactly one and a nonzero first normal from that kernel line to its full cokernel. This is an actual cofactor pairing; it is not the unprojected response.

In the even case, substitution along the first resonance family gives

$$
\boxed{
\mathcal D(2T,T)=
-\frac{41472(T-2)(T+1)(T+2)^2(T+3)}{2T+1}.}
\tag{15}
$$

For the second family, write the denominator as $T(T-1)(2T+1)$. The numerator modulo $n^2+2n+4-2T(T+1)$ is

$$
\boxed{13824(T-2)(T-1)(T+2)^2(T+3)(T^2+T+8).}
\tag{16}
$$

Both are nonzero on the physical resonances in the current range.

For odd total spin, write

$$
\mathcal D(n,T)=
\frac{435456(2T+5)}{T(2T-1)(2T+1)}
R\bigl(n(n+2),T\bigr).
\tag{17}
$$

The exact polynomial $R$ is saved in [the normal output](scalar-depth-three-normal-resultant.json). Its resultant with the actual determinant polynomial is

$$
\boxed{
\begin{aligned}
\operatorname{Res}_A(P(A,T(T+1)),R(A,T))
={}&393216\,T^7(T-2)^4(T-1)^2(T+1)^7\\
&\times(T+2)^2(T+3)^4G(T),
\end{aligned}}
\tag{18}
$$

where

$$
\begin{aligned}
G(T)={}&T^{14}+7T^{13}+1383T^{12}+8207T^{11}
+251225T^{10}+1181061T^9\\
&+14086645T^8+49350205T^7-20074614T^6
-228079080T^5\\
&+59452704T^4+554295312T^3+43475616T^2
-279562752T-201553920.
\end{aligned}
\tag{19}
$$

Every coefficient of $G(u+3)$ is strictly positive. In descending degree order they are

$$
\begin{gathered}
1,49,2475,72737,1478693,21887187,244113361,2085864739,\\
13417021086,62732810952,205629433056,454810213872,\\
643221054432,525551846400,189712627200.
\end{gathered}
\tag{20}
$$

Thus (18) never vanishes for real $T\ge3$. Every stable odd determinant root has a nonzero normal (14) and highest multiplicity one. Equations (15)--(20) are reproduced over the symbolic field by [scalar_depth_three_normal.py](scalar_depth_three_normal.py); all source and test rows remain those of (4)--(7).

## Separation needed for the full normal

The [exact gap theorem](scalar-depth-three-gap.md) proves that for every $h\ge5$, all distinct stable candidate kernel spins from (8) and (11) are separated by more than two. It uses exact resultants for two odd spins and substitutions along the even families. Every neighboring-spin possibility reduces to $n(n+2)=80$, hence $h=4$. The actual boundary calculation supplies no additional kernel for $h\ge5$.

The same argument excludes spin three in that range. Indeed

$$
P(A,12)=3(A-80)(A^3-60A^2+864A-2304),
$$

and the cubic is positive for $A\ge80$ after shifting $A$ by 80. Thus every matched kernel spin is greater than three for $h\ge5$.

These facts permit separate quadrupole repair on the full matched kernel for $h\ge5$, because an actual spin-two normal cannot connect representations whose spins differ by more than two. At $h=4$, the complete joint kernel (12) is retained and repaired by [the exact joint-normal theorem](scalar-depth-three-normal.md). The full generic-injection argument for every $h\ge4$ is recorded in [scalar-depth-three-injection.md](scalar-depth-three-injection.md).
