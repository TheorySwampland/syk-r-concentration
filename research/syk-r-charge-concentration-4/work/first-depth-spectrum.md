# The complete matched spectrum at first body depth

Date: 2026-11-01. Status: complete symbolic determinant formulas for every matched total-spin block of $M_{1,2}$, with all representation boundaries retained, and nonzero actual axial reduced normal coefficients on both stable resonance families. The matched kernels have the two resonance families stated below. Generic deformation and full compound conclusions are integrated separately. No finite physical parameter instance or numerical exterior rank certificate is used.

The [entry](../ENTRY.md) was reread in full. This note concerns the entire nine-dimensional critical body space of $M_{1,2}$, not only coefficient-rank-three sources and not the separate depth-zero module $M_{0,2}$.

## Actual source and pairing

Let $n=2h\ge4$, let $U=\operatorname{Sym}^n\mathbb C^2$ with its invariant symmetric form, and retain the actual spin net

$$
\Omega=xF-yH-zE.
$$

Write $R_J=\operatorname{Sym}^{2J}\mathbb C^2$ for spin $J$. The full critical body source is

$$
B=(M_{1,2})_1=S_1\otimes V_2=R_2\oplus R_1\oplus R_0.
$$

Its three highest vectors are

$$
\gamma_2=xe^2,\qquad
\gamma_1=xef-ye^2,\qquad
\gamma_0=xf^2-2yef+ze^2.
\tag{1}
$$

The target is the full quotient $(M_{1,2})_3$ by the actual Cartan relations. It also has dimension nine. The multiplication pairing is computed by the matrix potential

$$
(Y^2-4XZ)
\begin{pmatrix}
4Z^2&-2YZ&Y^2\\
-2YZ&(Y^2+4XZ)/2&-2XY\\
Y^2&-2XY&4X^2
\end{pmatrix}
\tag{2}
$$

in the generator basis $(e^2,ef,f^2)$. Its first row has $X$-degree at most one, so the highest Cartan relation $x^2e^2$ annihilates it. Equivariance gives the complete relation orbit; all polynomial multiples also annihilate it. Thus (2) is the actual quotient pairing, rather than a pairing on an unreduced target. Its common normalization below is chosen so that $\langle W(xe^2),y^2xe^2\rangle=1$; the unnormalized value in (2) is $-8$.

The auxiliary exterior square is multiplicity-free:

$$
\Lambda^2U=\bigoplus_{J=1,3,\ldots,n-1}R_J.
\tag{3}
$$

For $k=n-J$, its highest vector is

$$
w_J=(u_1v_2-v_1u_2)^k(u_1u_2)^{n-k}.
$$

In the affine coordinates $\tau=t_1+t_2$, $\delta=t_2-t_1$, it is $\delta^{n-J}$. Its contravariant norm, in the exterior normalization $w_{n-1}=f_0\wedge f_1$, is

$$
N_J=
\frac{(n-J)!(J!)^2(n+J+1)!}{2(n!)^2(2J+1)!}>0.
\tag{4}
$$

Indeed its direct norm is half the binomial sum over $0\le i\le n-J$; Vandermonde convolution evaluates that sum to (4). A lowered vector has norm $i!(2J)_{\underline i}N_J$.

## Uniform highest block

For a source pair $(J,L)$ and total spin $T$, put $c=J+L-T$. Its highest vector is

$$
v_{J,L,c}=\sum_{i=0}^{c}
(-1)^i\binom ci
\frac{(2L-c+1)_i}{(2J)_{\underline i}}
F_A^iw_J\otimes F_B^{c-i}\gamma_L,
\tag{5}
$$

provided $0\le c\le2\min(J,L)$. Here $F_B=2y\partial_x+z\partial_y+f\partial_e$. The coefficient recursion follows directly by applying raising to (5).

For odd $T$ in the stable range $3\le T\le n-3$, the five rows are ordered by

$$
(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),(T,0,0).
\tag{6}
$$

For even $T$ in $2\le T\le n-2$, the four rows are

$$
(J,L,c)=(T-1,2,1),(T+1,2,3),(T-1,1,0),(T+1,1,2).
\tag{7}
$$

The actual operator is

$$
K=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2,
\tag{8}
$$

with mixed symbols denoting the symmetric sum over the two auxiliary factors. Let $G_T$ be its highest Frobenius matrix, using (2), (5), and Weyl translation in the first slot. The displayed matrices and determinants use the row normalization

$$
M_T=\operatorname{diag}(N_J^{-1})G_T.
$$

Every $N_J$ is nonzero for the actual summands. Thus this row normalization does not change any kernel or determinant zero.

## The symbolic auxiliary calculation

The calculation does not expand a high-degree $\delta^{n-J}$. It retains only monomials $\tau^a\delta^{n-J+b}$ with bounded offsets. Total lowering is exactly

$$
F_A(\tau^a\delta^{n-J+b})
=\left(J-b-\frac a2\right)\tau^{a+1}\delta^{n-J+b}
-\frac a2\tau^{a-1}\delta^{n-J+b+2}.
\tag{9}
$$

Individual raising, Cartan, and lowering operators are obtained from

$$
E_i=\partial_{t_i},\qquad H_i=n-2t_i\partial_{t_i},\qquad
F_i=nt_i-t_i^2\partial_{t_i},
$$

with $t_1=(\tau-\delta)/2$, $t_2=(\tau+\delta)/2$. Every quadratic operator in (8) has auxiliary tensor spin zero or two. Its image of a descendant of $w_J$ therefore lies only in the $J-2,J,J+2$ auxiliary summands. The coefficients are recovered triangularly by the highest power of $\tau$ in (9). This uses at most four source lowerings for the body space (1).

The exact implementation [first_depth_spectrum.py](first_depth_spectrum.py) performs these identities over $\mathbb Q(n,T)$, verifies that the three auxiliary projections exhaust each response, and retains all coefficients of (2). Its output is the complete [odd matrix](first-depth-odd.json), [even matrix](first-depth-even.json), and [boundary matrix](first-depth-boundary.json). Both $n$ and $T$ remain indeterminates throughout.

## Complete stable determinant

For odd $T$ in (6), the result is

$$
\boxed{
\begin{aligned}
\det M_T={}&
-\frac{2985984\,n^2(T+1)^2(2T+3)(2T+5)(n-2)(n+2)^2(n+4)}
{T^2(2T-1)(2T+1)}\\
&\quad\cdot\bigl(n(n+2)-2T(T+1)\bigr)
\bigl(3n(n+2)+24-4T(T+1)\bigr).
\end{aligned}}
\tag{10}
$$

For even $T$ in (7),

$$
\boxed{
\det M_T=
-\frac{62208\,n^2(T+1)(T+2)(2T+3)^2(n-2)(n+2)^2(n+4)}
{T(T-1)(2T+1)^2}
\bigl(n(n+2)+8-4T(T+1)\bigr).}
\tag{11}
$$

Every prefactor in these physical stable ranges is nonzero. The possible even-spin factor cannot vanish for integer $h=n/2\ge2$, since it would give

$$
(T-h)(T+h+1)=2,
$$

which is impossible: $T\le h$ gives a nonpositive left side, while $T\ge h+1$ gives at least $2h+2>2$.

## Representation boundary

The omitted auxiliary summands are removed before the boundary is taken. The resulting determinants are the following exact rational functions of $n$:

| Total spin | Retained dimension | Determinant |
| --- | ---: | --- |
| $T=1$ | $4$ | $139345920\,n(n-2)(n+2)(n+4)(n^2+2n-4)(3n^2+6n+16)$ |
| $T=n-1$ | $4$ | $\displaystyle-\frac{5184\,n^5(n-12)(n-4)(n-2)(n+2)(n+4)(2n+1)}{(n-1)^2(2n-3)}$ |
| $T=n+1$ | $1$ | $n(n-2)$ |
| $T=0$ | $1$ | $-36(n-2)(n+4)$ |
| $T=n$ | $2$ | $\displaystyle-\frac{36n^2(n-2)(n+1)(n+4)}{n-1}$ |

In the odd order (6), the retained index sets are respectively $(1,2,3,4)$, $(0,1,3,4)$, and $(0)$. In the even order (7), they are $(3)$ and $(0,2)$. The range $n\ge4$ avoids all displayed denominators. These are uniform representation-boundary formulas, not evaluations of individual physical matrices.

## Exact matched kernel

Combining (10)--(11) with the boundary gives a complete classification of the matched kernel on this body channel. Only odd total spin can occur, and it must satisfy one of

$$
\boxed{
T(T+1)=2h(h+1),
\qquad\text{or}\qquad
T(T+1)=3h(h+1)+6.}
\tag{12}
$$

Only summands actually present in (6) and the boundary table are included. The two equations cannot hold simultaneously at one $(h,T)$. Every admissible root has highest multiplicity exactly one: its determinant factor has a simple zero with nonzero remaining factors, so the corresponding square block has corank exactly one. At $T=n-1$, the two possibilities are precisely $n=4$ and $n=12$, again with a simple zero in the boundary formula.

Thus the full matched kernel is a direct sum of one copy of $R_T$ for each admissible odd solution of (12), with the full fixed symplectic multiplicity factor restored. The second branch includes the previously constructed top-chain resonance at body depth one. The first is the Casimir/Pell branch; neither is a generic RC counterexample.

The low auxiliary range $h=2$ cannot support a full generic injection of this channel: its scalar primitive Cartan test has dimension seven in the source and three in the target, as retained in the accepted primitive jet theorem. For $h\ge3$, any remaining generic-injection proof must remove precisely the matched irreducibles (12), while retaining the full cokernel and the actual coefficient deformation.

## Actual axial reduced coefficient

Vary the actual net by $\Omega_a=xF-a yH-zE$. Its compound derivative at $a=1$ is

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{13}
$$

Compute its Frobenius matrix $M'_{\rm ax}$ against the same Weyl-translated highest test vectors as above, with the same nonzero auxiliary row normalizations. This is a pairing with the full derivative (13), not a coordinate projection that assumes its image stays in the highest space. Axial deformation can mix total-spin summands; the matching test vectors select the actual self-projection by invariant pairing.

Let

$$
\mathcal D(n,T)=\operatorname{tr}\bigl(\operatorname{adj}(M_T)M'_{\rm ax}\bigr).
\tag{14}
$$

At a multiplicity-one matched resonance, a nonzero value of (14) means that the highest kernel line has a nonzero first normal in the **full cokernel**. Indeed the adjugate of a corank-one square matrix is a nonzero product of a right and a left kernel vector. The full Frobenius pairing identifies that left kernel vector with the corresponding matched kernel test vector.

Write

$$
R_1=n^2+2n-2T(T+1),\qquad
R_2=3n^2+6n+24-4T(T+1),
\qquad D_T=T^2(2T-1)(2T+1).
$$

The exact determinant derivative has denominator $D_T$. Reducing its numerator modulo the two quadratic relations in $n$ gives

$$
\boxed{
\begin{aligned}
D_T\mathcal D\pmod{R_1}
={}&191102976\,T^4(T-3)(T+1)^5(T+4)(2T+5)(T^2+T+4),\\
D_T\mathcal D\pmod{R_2}
={}&-18874368\,(T-3)^2(T-2)^2(T+1)(T+3)^2(T+4)^2(2T+5)\\
&\qquad\cdot(T^4+2T^3+25T^2+24T-72).
\end{aligned}}
\tag{15}
$$

The [complete axial matrix and residues](first-depth-axial.json) are generated by [first_depth_axial.py](first_depth_axial.py). That script computes the determinant over dual numbers with coefficient field $\mathbb Q(n,T)$, so its first-order coefficient is exactly (14); it then takes polynomial remainders in $n$. This avoids expanding a generic rational inverse. The calculation uses the same fixed body pairing and CG basis as (10), without sampling parameter values.

Both residues in (15) are nonzero for stable physical resonances with $T>3$. For the second, its quartic factor is positive at every integer $T\ge3$: the terms $T^4+2T^3+24T$ are positive and $25T^2-72>0$. The first residue retains the zero at $T=3$, which is the excluded $h=2$ scalar primitive exception.

The stable five-dimensional formula must not be used to supply a nonexistent auxiliary summand at a boundary. The only current resonance boundary is $n=12,T=11$ in the second family; its actual four-dimensional coefficient is the $s=1$ case of the [top-resonance axial pairing](top-resonance-pairing.md), and is nonzero there. The other boundary resonance is $n=4,T=3$, outside the $h\ge3$ generic-injection range.

Thus each matched kernel representation in the stated range has a nonzero actual reduced spin-two normal coupling. The scalar part of axial recombination only rescales the old operator and is zero from its kernel to cokernel. The nonzero part is therefore the spin-two component. A nonzero reduced coupling by itself does not imply that every axial magnetic-weight eigenvalue is nonzero; the [quadrupole repair theorem](quadrupole-repair.md) and the actual separation of simultaneous kernel spins are needed for the complete generic-injection integration.
