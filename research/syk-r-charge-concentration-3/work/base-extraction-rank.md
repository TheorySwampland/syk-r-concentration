# Exact minimum rank of the actual base tensor

Date: 2026-10-28. Status: the extraction image, all-level rank formula, and whole-source minimum are proved below. The stronger minimum gives an exponential rank floor after any two decomposable carrier images. It does not alone prove one generic projected base is injective.

For the full actual base tensor, every nonzero source has coefficient-evaluation rank at least

$$
\binom{4s+3}{2s+1}-(4s+3).
$$

The minimum occurs at the first-slot isotropic source of degree $2s-1$. The proof retains every source Lefschetz level. In particular, it does not identify an intermediate target string with the full kernel of a contraction power.

## Setup and source type

Let $\dim W=N=6s+2=2n$, $n=3s+1$, $s\ge2$, and $D=L^s$. The target is

$$
T=(\Lambda W/(D))_{4s}\simeq L^{s-1}P^{2s+2}W.
$$

The actual base is

$$
C_\gamma:Z\longrightarrow T,
\qquad
Z=E_{2s-1}\oplus E_{2s-2}^{\oplus2}\oplus E_{2s-3},
$$

with independent coefficient degrees $d_g=(2s+1,2s+2,2s+2,2s+3)$. In slot $g$, put $b_g=4s-d_g$.

A highest vector in its $j$th Lefschetz component is

$$
z_{g,j}=L^j e_1\cdots e_d,
\qquad d=b_g-2j,\qquad 0\le j\le\lfloor b_g/2\rfloor.
$$

Set

$$
a=s-1-j,\qquad m=n-d,
\qquad p_m(e)=\binom{2m}{e}-\binom{2m}{e-2}
\quad(0\le e\le m),
$$

and set $p_m(e)=0$ outside this primitive range.

## General extraction image

The adjoint of coefficient evaluation at $z_{g,j}$ is, up to a nonzero scalar, extraction of the $e_1\cdots e_d$ coefficient from

$$
L^aP^{2s+2}W\subseteq E_{4s-2j}.
$$

Indeed the adjoint of multiplication by $L^j$ is $\Lambda^j$, which sends $L^{s-1}P^{2s+2}$ isomorphically, up to scalar, onto this precise lower string level.

Split $W=(E_d\oplus F_d)\oplus X$, where $E_d=\langle e_1,\ldots,e_d\rangle$, $F_d=\langle f_1,\ldots,f_d\rangle$, and $\dim X=2m$. The extraction image is the direct sum of exactly the components

$$
\boxed{
f_I L_X^\ell P^{d_g-h-2\ell}X,
\qquad h=|I|,\qquad
0\le\ell\le a,\qquad h+\ell\ge a,}
\tag{1}
$$

with nonzero primitive degrees understood literally.

To prove (1), fix a primitive $\xi\in P^{d_g-h-2\ell}X$ and the first-factor vector $v=e_{I^c}$. Their Lefschetz string lengths are respectively

$$
h,\qquad M=m-(d_g-h-2\ell).
$$

The coupling level needed to form a primitive $2s+2$-vector is

$$
t=h+\ell-a.
$$

The conditions $0\le t\le h$ are exactly those in (1), while $M-t=\ell+j\ge0$. Conversely, any primitive coupling that contributes to the extracted active top coefficient must have these indices; the active monomial $e_1\cdots e_df_I$ belongs to the single string starting at $e_{I^c}$.

The endpoint coefficient is always nonzero. In the elementary polynomial model of the two strings, their coupled primitive vector is

$$
(x_Ay_B-y_Ax_B)^t y_A^{h-t}y_B^{M-t}.
$$

The total raising operator annihilates the determinant factor. After raising by $a$, obtaining the active top monomial $x_A^h$ requires its unique term with $x_A^t$ from that factor and all $h-t$ remaining active raises. Its coefficient is

$$
\boxed{\binom{M-t}{\ell}=\binom{\ell+j}{\ell}>0.}
\tag{2}
$$

Thus every component in (1) is attained, with no omitted zero Clebsch–Gordan scalar.

It follows that the exact coefficient-evaluation rank is

$$
\boxed{
R_{g,j}=
\sum_{h=0}^d\binom dh
\sum_{\ell=\max(0,a-h)}^a
p_m(d_g-h-2\ell).}
\tag{3}
$$

For $j>0$, the extra condition $h+\ell\ge a$ is essential. The image is generally smaller than the full kernel of $\Lambda_X^{s-j}$ on the extracted degree; a difference of two unrestricted binomial dimensions is not a valid replacement for (3).

## Primitive source level

When $j=0$, every nonzero body string with $\ell<s$ automatically satisfies $h+\ell\ge s-1$. In this case (1) is exactly

$$
\ker\left[\Lambda_X^s:
\Lambda^{d_g}(F_d\oplus X)
\longrightarrow\Lambda^{d_g-2s}(F_d\oplus X)\right].
$$

This contraction power is surjective: on each $f_I$ component its target degree is at most $m-s$. Therefore

$$
R_{g,0}=\binom{N-b_g}{d_g}
-\binom{N-b_g}{d_g-2s}.
$$

In the first slot this is

$$
\boxed{B_s^{\rm exact}:=R_{a,0}
=\binom{4s+3}{2s+1}-(4s+3).}
\tag{4}
$$

## Strict increase in the first slot

For the first slot abbreviate $R_j=R_{a,j}$, let $0\le j\le s-1$, and write

$$
a=s-j-1,\qquad d=2a+1,\qquad
m=s+2+2j,\qquad c=3+2j.
$$

Telescoping the primitive dimension sum in (3), then pairing $h$ with $d-h$, gives

$$
\boxed{
R_j=
\sum_{h=0}^{a}\binom{2a+1}{h}\binom{2m+1}{c+h}
-\binom{N-d}{1+2j}.}
\tag{5}
$$

For example the inner telescoping is

$$
\sum_{\ell=\max(0,a-h)}^a p_m(d_g-h-2\ell)
=\binom{2m}{d_g-h-2\max(0,a-h)}
-\binom{2m}{d_g-h-2a-2}.
$$

The paired first terms combine by Pascal, and the second terms combine by Vandermonde, proving (5).

We prove $R_{j+1}>R_j$ whenever $a\ge1$. Put $K=2s+2$ and $b=6s+1-4a$. Expanding the two moved active sites and the four added complement sites in (5) gives

$$
R_{j+1}-R_j
=[t^K](1+t)^b\bigl(P_a(t)-Q_a(t)\bigr),
\tag{6}
$$

where

$$
\begin{aligned}
P_a(t)={}&
\sum_{i=a+1}^{2a-1}\binom{2a-1}{i}t^i
\bigl((1+t)^4-(1+t)^2\bigr)\\
&+\binom{2a-1}{a}t^a(1+t+5t^2+4t^3+t^4),\\
Q_a(t)={}&t^{2a+1}(1+t)^{2a}(1+2t).
\end{aligned}
\tag{7}
$$

Both polynomials have nonnegative coefficients and total mass $3\cdot4^a$. The support of $P_a$ is contained in $[a,2a+3]$, and that of $Q_a$ in $[2a+1,4a+2]$. The only nonautomatic cumulative-distribution comparisons are at exponents $2a+1$ and $2a+2$:

* The mass of $P_a$ strictly above $2a+1$ is at most $2a+4$, while that of $Q_a$ is $3\cdot4^a-1$.
* The mass of $P_a$ strictly above $2a+2$ is one, while that of $Q_a$ is $3\cdot4^a-2a-3$.

Both inequalities are strict for $a\ge1$. Thus $P_a$ is stochastically smaller than $Q_a$.

The function of the exponent multiplying these coefficients in (6) is

$$
e\longmapsto\binom b{K-e}.
$$

It is nonincreasing for $e\ge a$, because $a\le s-1$ puts $K-a$ at or below the upper central binomial index. It is strictly decreasing between $a+1$ and $2a+1$, where the cumulative distributions differ. Stochastic comparison therefore makes (6) strictly positive. Hence

$$
\boxed{R_j\ge R_0=B_s^{\rm exact},}
\tag{8}
$$

with strict inequality for $j>0$.

## The other slots and the full source

At the same Lefschetz level $j$, a middle-slot highest source has one fewer singleton than the first-slot highest source. Multiply it by one fresh isotropic basis vector to obtain the latter. Restricting the middle coefficient to that same vector times an arbitrary first-slot coefficient reproduces the first-slot evaluation image, up to sign. Thus

$$
R_{b,j},R_{c,j}\ge R_j.
$$

The last slot is treated by two fresh isotropic vectors, giving $R_{d,j}\ge R_j$ throughout its allowed range.

Finally, every projective evaluation-rank drop locus in $\mathbb P(Z)$ is closed and invariant under the symplectic group and the independent tori scaling the four source slots. A nonempty such locus contains a Borel-fixed line. Lefschetz decomposition is multiplicity-free within each slot, and the slot tori separate repeated representations across slots, so these fixed lines are precisely the highest types used in (3). Therefore (8) and the slot comparisons control every nonzero source, including arbitrary mixtures.

**Theorem.** The exact minimum coefficient-evaluation rank of the complete actual base tensor is

$$
\boxed{
\min_{0\ne z\in Z}\operatorname{rank}
[\gamma\mapsto C_\gamma z]
=B_s^{\rm exact}.}
\tag{9}
$$

The equality is attained by the first-slot isotropic source $e_1\cdots e_{2s-1}$.

## Whole-source rank after two carriers

For any two decomposable coefficient carriers $\theta,\eta$, put $V=\theta P_i+\eta P_j$. Let

$$
H_s=\binom{4s+2}{2s}.
$$

The raw exterior carrier dimensions give $\dim V\le2H_s$. Hence (9) proves, simultaneously for every nonzero $z\in Z$,

$$
\boxed{
\operatorname{rank}[\gamma\mapsto C_\gamma z\bmod V]
\ge B_s^{\rm exact}-2H_s
=\frac{H_s}{2s+1}-(4s+3)>0.}
\tag{10}
$$

For the strict inequality, $H_s\ge\binom{4s+2}{4}$ and

$$
\frac{\binom{4s+2}{4}}{(2s+1)(4s+3)}
=\frac{(4s+1)(4s)(4s-1)}{12(4s+3)}>1
\qquad(s\ge2).
$$

This quantitative conclusion applies to arbitrary decomposable carriers, not only monomials in one fixed Darboux basis. It strengthens the collective faithfulness proved separately in [two-carrier-base.md](two-carrier-base.md).

The floor in (10) remains much smaller than the dimension of the full projective source. It does not by itself prove one generic $C_\gamma:Z\to T/V$ is injective. The sharpened actual source-stratum incidence argument can use (9)--(10); its remaining two-carrier estimate must retain the source rank and carrier intersection. No finite exterior instance or numerical rank certificate is used here.
