# The actual depth-zero label-six normal

Date: 2026-11-01. Status: the complete saved odd and even axial matrices, their exact determinant derivatives, and the polynomial reductions below prove nonzero actual reduced spin-two self-normal on every physical stable resonance of $M_{0,6}$. The sole boundary resonance was already treated with its actual boundary matrix. These calculations and derivations await independent review; this note does not assert full RC exactness.

The [entry](../ENTRY.md) was reread in full. The [complete matched spectrum](depth-zero-six-spectrum.md) retains all fifteen source and target body coordinates. Here $n=2h\ge10$, $N=n(n+2)=4H$, $H=h(h+1)\ge30$, and $t=T(T+1)$. Stable odd spin has $3\le T\le n-3$ and highest multiplicity seven; stable even spin has $4\le T\le n-4$ and highest multiplicity eight. The accepted spectrum is used directly, without rebuilding its matrices or enumerating physical parameters.

## Actual full-cokernel derivative

For the same three actual alternating coefficient matrices, use

$$
\Omega_\varepsilon=xF-(1+\varepsilon)yH-zE.
$$

The literal compound derivative is

$$
K'_{\mathrm{ax}}=-xyFH+2y^2HH+yzHE.
\tag{1}
$$

It is paired with the same complete old/new body flip and source contravariant metric as the matched matrix. The common body normalization is division by three, and the auxiliary highest norm is removed from each row. All source and target body spins remain present.

For each parity let $M$ be the saved matched highest multiplicity matrix and let $A$ be the matrix of (1) against its highest test vectors. This is a complete pairing followed by selection of the self-block; the derivative need not preserve a matched highest or total-spin space. The quantity

$$
\mathcal D(n,T)=\operatorname{tr}\bigl(\operatorname{adj}(M)A\bigr)
\tag{2}
$$

is the exact determinant derivative. At a corank-one matched zero, a nonzero value is precisely nonvanishing of the actual kernel-to-cokernel self-normal on the highest multiplicity lines. The left kernel is selected through the complete pairing, rather than an incomplete body projection.

The script [depth_zero_six_axial.py](depth_zero_six_axial.py) saves every entry of $A$ before fraction-free dual-number Bareiss elimination. It clears common row denominators of $M$ and $A$, checks exact division at every dual pivot, and checks that the recovered constant determinant equals the saved matched determinant. The exact artifacts are [depth-zero-six-odd-axial.json](depth-zero-six-odd-axial.json) and [depth-zero-six-even-axial.json](depth-zero-six-even-axial.json).

## Fixed normal core

Put

$$
B_n=n^2(n-4)(n-2)^2(n+2)^2(n+4)^2(n+6).
$$

The actual determinant derivatives factor as

$$
\mathcal D_{\mathrm{o}}=c_{\mathrm{o}}(n,T)P_{\mathrm{o}}(N,T),
\qquad
\mathcal D_{\mathrm{e}}=c_{\mathrm{e}}(n,T)P_{\mathrm{e}}(N,T),
\tag{3}
$$

where

$$
c_{\mathrm{o}}=
-\frac{302330880000\,B_n(T+1)^3(T+2)(T+3)(2T+3)(2T+5)^2}
{T^4(T-2)(T-1)(2T-1)^2(2T+1)^2},
\tag{4}
$$

$$
c_{\mathrm{e}}=
\frac{107495424000000\,B_n(T+1)(T+2)^2(2T+3)^3(2T+5)(2T+7)}
{T^2(T-1)^2(2T-3)(2T-1)(2T+1)^4}.
\tag{5}
$$

Both prefactors are nonzero in the respective physical stable ranges. They are fixed by the actual matrices; they do not rescale individual root representations.

The odd core is

$$
\begin{aligned}
P_{\mathrm{o}}={}&(7T+47)N^2
+(10T^4+6T^3-38T^2+50T+564)N\\
&-24T^6-72T^5+72T^4+264T^3+144T^2.
\end{aligned}
\tag{6}
$$

The even core is

$$
\begin{aligned}
P_{\mathrm{e}}={}&(T+6)N^3
+(-8T^3-26T^2+70T+528)N^2\\
&+(-10T^6-22T^5+114T^4+142T^3-416T^2-240T+1152)N\\
&+12T^8+48T^7-96T^6-456T^5-204T^4+408T^3+288T^2.
\end{aligned}
\tag{7}
$$

The small certificate script [depth_zero_six_normal_certificate.py](depth_zero_six_normal_certificate.py) reads the saved determinant derivatives, divides only by (4)–(5), and checks the exact Casimir rewrite (6)–(7). Its [certificate artifact](depth-zero-six-normal-certificate.json) records both division quotients, reduced cores, and the elimination identities below. It computes no new matrix determinant.

## Odd resonance

The matched odd resonance is $t=2H+6$, equivalently $N=2t-12$. Direct substitution into (6) gives

$$
\boxed{
P_{\mathrm{o}}(2T(T+1)-12,T)
=-4T(T-5)(T-2)(T+1)(T+3)(T+6).}
\tag{8}
$$

Every physical odd resonance has $t=2H+6\ge66$, hence $T>7$. Every factor in (8) is therefore nonzero. Together with (4), this proves

$$
\boxed{\mathcal D_{\mathrm{o}}(n,T)\ne0
\quad\text{on every physical stable odd resonance}.}
\tag{9}
$$

In the saved normalization the sign is positive, though only nonvanishing is needed.

## Even resonance

The matched even resonance is

$$
Q(H,t)=t^2-(4H+14)t+2H^2+44H+24=0.
$$

Equivalently, use the monic quadratic in $N$

$$
R(N,t)=8Q(N/4,t)=N^2+8(11-t)N+8(t^2-14t+24).
\tag{10}
$$

Polynomial division of (7) by (10) gives

$$
\boxed{
P_{\mathrm{e}}\bmod R
=-2T(T-4)(T-3)(T+1)(T+4)(T+5)
\bigl(5N-6t+12\bigr).}
\tag{11}
$$

The matched spectrum proves that both quadratic-root spins exceed four for $H\ge30$. Thus every explicit $T$ factor in (11) is nonzero on a physical resonance. It remains to exclude the last linear factor; this can be done throughout the physical real range.

Write

$$
D=2H^2-16H+25>0,
\qquad t_\pm=2H+7\pm\sqrt D.
$$

On the two roots, the remaining normal factor is

$$
S_\pm=5N-6t_\pm+12=8H-30\mp6\sqrt D.
$$

Its exact product is

$$
\boxed{S_+S_-=(8H-30)^2-36D=-8H(H-12)<0.}
\tag{12}
$$

Consequently neither root has a zero normal factor for $H\ge30$. Combining (5), (11), and (12) proves

$$
\boxed{\mathcal D_{\mathrm{e}}(n,T)\ne0
\quad\text{on every physical stable even resonance}.}
\tag{13}
$$

For an additional exact elimination form of the same small-polynomial obstruction, the certificate records

$$
\operatorname{Res}_N\bigl(R(N,T(T+1)),5N-6T(T+1)+12\bigr)
=-4(T-6)(T-1)(T+2)(T+7).
\tag{14}
$$

The only even positive candidate compatible with $T>4$ is $T=6$, where the common $N$ factor is $N-48$; this lies below the physical lower bound $N\ge120$. Identity (12) already excludes it without a separate physical-parameter calculation. Formula (14) is not needed as an independent review of (12); it is the recorded elimination expression from which the direct inequality was obtained.

## Boundary and full normal consequence

The complete matched spectrum has only one representation-boundary resonance, $n=32,T=30$. Its actual seven-dimensional boundary matrix and derivative were evaluated with $n$ formal and the absent $J=n+1$ summand removed before calculation. Equations (16)–(18) of [the spectrum note](depth-zero-six-spectrum.md) prove a simple boundary zero and nonzero actual axial self-normal. The stable formulas above are not substituted into that boundary.

Every physical matched kernel constituent therefore has highest multiplicity one and a nonzero actual axial self-normal. Relative coefficient recombination decomposes into a scalar, an infinitesimal rotation, and a symmetric traceless spin-two direction. The scalar only rescales the matched compound, and the infinitesimal rotation is a conjugation tangent; both vanish from its kernel to its cokernel. Thus the nonzero self-normal just established is a nonzero component of the actual relative spin-two normal.

All possible root spins are greater than four and are pairwise separated by more than two, as proved in equation (21) of the [spectrum note](depth-zero-six-spectrum.md). Spin-two equivariance therefore excludes every inter-root coupling. On each remaining $R_T$, the self-normal is a nonzero multiple of the ordinary quadrupole tensor-operator family. The [quadrupole theorem](quadrupole-repair.md) supplies an invertible member whenever $T\ne3$, which holds here. For the finitely many root constituents at each fixed $h$, the corresponding nonempty open subsets of the same coefficient-direction space have nonempty intersection. One actual relative direction therefore gives an invertible normal on the entire matched kernel.

This supplies the complete normal ingredient for generic injection of the full $M_{0,6}$ channel, with its full body source, target, and cokernel retained. Restoring the physical symplectic multiplicity and using the full-map Schur complement are the separate whole-channel integration. No full eta or unrestricted RC conclusion is asserted here.
