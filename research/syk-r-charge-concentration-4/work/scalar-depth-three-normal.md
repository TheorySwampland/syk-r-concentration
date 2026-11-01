# The complete normal at the forced scalar depth-three overlap

Date: 2026-11-01. Status: a complete exact representation calculation, pending independent review. The entire matched scalar depth-three kernel at the arithmetically forced overlap $h=4$ admits a nonsingular actual relative spin-two first normal. All six kernel representations and their cross terms are retained. This note supplies the exceptional normal required by the all-$h$ scalar-channel argument; it does not independently prove full second-compound or RC exactness.

The unit [entry](../ENTRY.md) was read in full. The calculation uses the actual scalar quotient paired by $(Y^2-4XZ)^3$, the complete matched matrices from [scalar_depth_three.py](scalar_depth_three.py), and the same actual relative coefficient variation as in [the first-depth normal](first-depth-axial.md). The representation parameters are specialized only after the uniform resonance and gap equations force this one overlap. No exterior matrix, numerical rank certificate, or list of physical parameter instances is constructed.

## Actual full kernel and its invariant metric

Write $R_T=\operatorname{Sym}^{2T}\mathbb C^2$. The complete matched kernel at $n=2h=8$ is

$$
G=R_3\oplus R_4\oplus R_5\oplus R_6\oplus R_7\oplus R_9.
\tag{1}
$$

Every summand has highest multiplicity one. The total dimension is 74. The odd stable blocks retain body spins two and zero; the even blocks retain body spin two. At total spin seven the absent auxiliary spin-nine row is removed, and at total spin nine only the highest auxiliary spin-seven row remains. Thus (1) includes the actual representation boundaries rather than roots of a larger formal matrix.

In the highest Clebsch–Gordan order used by the spectrum script, take the following kernel vectors:

| $T$ | Highest multiplicity coordinates |
| --- | --- |
| $3$ | $(0,-35/192,49/2080,1)$ |
| $4$ | $(7/2,1)$ |
| $5$ | $(91/132,11/52,9/128,1)$ |
| $6$ | $(-288/13,1)$ |
| $7$ | $(18/13,23/136,1)$ |
| $9$ | $(1)$ |

For odd stable $T$, the row order is $(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,0,0)$; the spin-seven row deletes the third entry of this list, and spin nine retains its first. For even $T$, the rows are $(T-1,2,1),(T+1,2,3)$.

The auxiliary highest norm is restored as

$$
N_J=\frac{(8-J)!(J!)^2(9+J)!}{2(8!)^2(2J+1)!}.
$$

The body contravariant metric is the actual source-target Frobenius pairing after multiplication by $\Delta=xz-y^2$. The kernel highest norms in this normalization are

$$
\begin{array}{c|rrrrrr}
T&3&4&5&6&7&9\\\hline
g_T&-\frac{16555671}{4659200}&-\frac{2871}{16}&-\frac{54639}{10240}
&-\frac{6552}{5}&-\frac{3609}{1088}&-\frac78.
\end{array}
\tag{2}
$$

In particular the restriction of this metric to $G$ is nondegenerate. For its monomial weight basis, normalize

$$
v_{T,m}=\frac{F^{T-m}v_{T,T}}{(2T)_{\underline{T-m}}},
\qquad
Ev_{T,m}=(T-m)v_{T,m+1},\quad
Fv_{T,m}=(T+m)v_{T,m-1}.
\tag{3}
$$

Its norm is $g_T/\binom{2T}{T-m}$. This identifies the full cokernel with the full kernel; it does not replace it by a selected highest target.

## Every actual axial normal coefficient

For $\Omega_\lambda=xF-\lambda yH-zE$, the actual compound derivative is

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{4}
$$

Let $A_0$ denote its full first normal on (1), after the metric identification above. Relative scalar recombination and relative rotations are zero from the matched kernel to cokernel, so $A_0$ is the weight-zero member of the actual relative spin-two normal family.

Equivariance determines the complete weight-$m$ matrix from finitely many reduced constants. With rows and columns ordered by $3,4,5,6,7,9$, its diagonal entry is $a_T(3m^2-T(T+1))$. For a pair $T<T'$ with difference one, the entries are

$$
(A_0(m))_{T',T}=u_{T,T'}m,
\qquad
(A_0(m))_{T,T'}=d_{T,T'}m((T+1)^2-m^2).
\tag{5}
$$

For difference two they are

$$
(A_0(m))_{T+2,T}=u_{T,T+2},
\qquad
(A_0(m))_{T,T+2}=d_{T,T+2}((T+1)^2-m^2)((T+2)^2-m^2).
\tag{6}
$$

All larger-gap entries are zero. Formulae (5)–(6) are the first and third, or zeroth and fourth, binary transvectants with a spin-two coefficient. They retain every allowed cross term.

The actual pairing (4), evaluated at the common weight $m=\min(T,T')$, gives

$$
\begin{array}{c|rrrrrr}
T&3&4&5&6&7&9\\\hline
a_T&-\frac{10040}{18581}&-\frac{648}{2233}&-\frac{1024}{6071}
&-\frac{2400}{7007}&-\frac{438912}{4342429}&-\frac{32}{357}.
\end{array}
\tag{7}
$$

| $(T,T')$ | $u_{T,T'}$ | $d_{T,T'}$ |
| --- | --- | --- |
| $(3,4)$ | $126/145$ | $14560/18581$ |
| $(3,5)$ | $29376/6071$ | $52/36069$ |
| $(4,5)$ | $-11520/467$ | $-13/1595$ |
| $(4,6)$ | $360/91$ | $128/52635$ |
| $(5,6)$ | $9/637$ | $12288/467467$ |
| $(5,7)$ | $-19584/2807$ | $-7680/42539497$ |
| $(6,7)$ | $78336/2807$ | $45/115934$ |
| $(7,9)$ | $-864/119$ | $-8/306765$ |

For reproducibility, [scalar_depth_three_joint_normal.py](scalar_depth_three_joint_normal.py) performs the exact contractions with the complete body potential and bounded-offset auxiliary operators. A total descendant is expanded by the binomial rule between auxiliary and body lowering. The script restores $N_J$ before pairing, divides by the actual norms (2), and verifies symmetry of the paired cross coefficients. The [complete data](scalar-depth-three-joint-normal.json) retain the kernel coordinates, norms, all constants, and the polynomial matrix (5)–(7).

## The entire axial radical

At weight $m$, retain only representations with $T\ge|m|$. Put $z=m^2$. Up to nonzero rational factors, the exact determinants of these support blocks are

| Weight range | Determinant |
| --- | --- |
| $0\le|m|\le3$ | $(z-16)P_0(z)$ |
| $|m|=4$ | $(z-16)P_4(z)$ |
| $|m|=5$ | $P_5(z)$ |
| $|m|=6$ | $P_6(z)$ |
| $|m|=7$ | $P_7(z)$ |
| $8\le|m|\le9$ | $z-30$ |

Here

$$
\begin{aligned}
P_0(z)={}&73631z^5-5245969z^4+129295169z^3-1308081291z^2\\
&+4891463100z-3408531840,\\
P_4(z)={}&8254z^4-544025z^3+11643841z^2-87867270z+145877760,\\
P_5(z)={}&23541z^4-1709001z^3+43211284z^2-448858624z+1620864000,\\
P_6(z)={}&5z^3-315z^2+6178z-37152,\\
P_7(z)={}&947z^2-45875z+520128.
\end{aligned}
\tag{8}
$$

Exact polynomial division gives

$$
\gcd(P_0,z(z-1)(z-4)(z-9))=1,
\quad P_4(16)P_5(25)P_6(36)P_7(49)\ne0.
\tag{9}
$$

The last linear factor is nonzero at $z=64,81$. The weight-polynomial gcd checks, including the simple multiplicity of $m^2-16$ in the spin-four support block, are saved in the exact data. Thus the only axial radical is one line in each of weights $+4$ and $-4$.

In the positive weight-four support order $T=4,5,6,7,9$, a radical vector is

$$
v=\left(-\frac8{1485},\frac{56}{351},\frac1{144},\frac{14}{27},1\right)^{\mathsf T}.
\tag{10}
$$

The weight-four determinant has a simple zero as a polynomial in $m$, so its corank is exactly one. The metric on this weight space is negative definite in the real rational coordinates of (2), hence $\langle v,v\rangle\ne0$.

## One actual biaxial direction repairs both lines

Define the weight-two perturbation of the normal by

$$
B=\frac1{12}\left([E,[E,A_0]]+[F,[F,A_0]]\right).
\tag{11}
$$

Since $A_0$ belongs to the actual relative spin-two normal family, equivariance makes $A_0+\epsilon B$ the normal of one actual relative coefficient direction. The factor $1/12$ agrees with the convention in which the standard quadrupole $3J_z^2-T(T+1)I$ acquires $(J_+^2+J_-^2)/2$. This does not assign independent parameters to different representations.

Let $A_m$ be the support block of $A_0$ at weight $m$. Write $B_{m',m}$ for the corresponding component of (11). The two-neighbor Schur sum on the positive radical is exactly

$$
\boxed{
\frac{\left\langle v,
\left(B_{4,2}A_2^{-1}B_{2,4}
+B_{4,6}A_6^{-1}B_{6,4}\right)v\right\rangle}
{\langle v,v\rangle}
=\frac{500}{289}\ne0.}
\tag{12}
$$

This is an exact rational identity in the matrices (5)–(7), the raising and lowering coefficients (3), and the vector (10). The implementation obtains every $B$ block from the commutator formula (11); it does not construct an unrelated perturbation matrix. In particular the two inverses in (12) are those of the full weight-two and weight-six blocks, with every permitted cross term retained.

Reflection gives the same value on the negative radical. Each $B$ step changes weight by two, while the two radical weights differ by eight. Thus there is no direct first-order term on either radical and no off-diagonal connection between them at order two. Their exact Schur complement consequently begins as

$$
-\frac{500}{289}\epsilon^2 I_2+O(\epsilon^3).
\tag{13}
$$

Its determinant has nonzero leading coefficient $(500/289)^2\epsilon^4$. The complementary axial block is already invertible by (8)–(9). Therefore

$$
\boxed{A_0+\epsilon B\text{ is invertible on all of }G
\text{ for generic }\epsilon.}
\tag{14}
$$

This repairs the spin-three summand through the full coupled normal. Applying a separate diagonal quadrupole theorem to $R_3$ would have been invalid, because every quadrupole on that summand alone is singular.

## Consequence for the actual scalar channel

Choose an actual relative-net direction whose first normal is the nonsingular operator (14). The exact Schur complement of the full compound along the corresponding one-parameter net deformation begins with that invertible first normal on its complete matched kernel. It therefore supplies a nonzero determinant polynomial for the full scalar depth-three channel at this forced overlap. All physical symplectic multiplicities are restored by tensoring, so the normal remains injective on the complete channel.

Combined with the uniform separated-spin argument at $h>4$, this removes the exceptional overlap from a generic scalar $M_{3,0}$ injection theorem. The present calculation makes no statement about the kernels of other body channels, higher compounds, eta cohomology, or the all-dimension RC proposition.
