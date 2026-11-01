# Complete matched spectrum of the depth-zero label-four body

Date: 2026-11-01. Status: complete symbolic highest-block matrices and determinant formulas, including every representation boundary, for the full body module $M_{0,4}$. Its matched kernel has exactly the single even-spin Pell family described below. Generic deformation and injection are treated separately in [depth-zero-four-injection.md](depth-zero-four-injection.md). No finite physical instance or numerical exterior-rank certificate is used.

The [entry](../ENTRY.md) was reread in full. This is the complete eight-dimensional critical body space, not a restriction on the coefficient rank of a source.

## Full polynomial body

Use the actual realization

$$
M_{0,4}=\operatorname{Sym}^4
\bigl(\langle e,f\rangle\oplus\langle u,v\rangle\bigr),
$$

with relative degree equal to the degree in $u,v$. The commuting body multipliers are

$$
x=u\partial_f,\qquad
y=\frac{v\partial_f-u\partial_e}{2},\qquad
z=-v\partial_e.
\tag{1}
$$

The source and quadratic target are exactly

$$
B=\operatorname{Sym}^3\langle e,f\rangle\otimes\langle u,v\rangle,
\qquad
B'=\langle e,f\rangle\otimes\operatorname{Sym}^3\langle u,v\rangle.
\tag{2}
$$

Both have dimension eight. The highest Cartan relation $xe^4=0$ and its complete orbit are built into (1); this is a realization of the full quotient, not a free-source replacement. The body raising and lowering operators are

$$
E_B=e\partial_f+u\partial_v,
\qquad F_B=f\partial_e+v\partial_u.
$$

Writing $R_L=\operatorname{Sym}^{2L}\mathbb C^2$, the full source is

$$
\boxed{B=R_2\oplus R_1,}
\qquad
\gamma_2=e^3u,
\quad\gamma_1=e^2fu-e^3v.
\tag{3}
$$

The factor exchange $J:B'\to B$, swapping $(e,f)$ with $(u,v)$, commutes with the actual body $\mathrm{SL}_2$. It therefore identifies the complete target with the complete source for the matched calculation.

Use the contravariant pairing in which source monomials $e^{3-i}f^iu^{1-j}v^j$ are orthogonal and have squared norm $\binom3i^{-1}$. In this pairing $E_B$ and $F_B$ are adjoint, and the highest norms in (3) are $1$ and $4/3$. The common normalization below multiplies the pairing by $2/3$, so that

$$
\frac23\langle\gamma_2,Jy^2\gamma_2\rangle=1.
\tag{4}
$$

This target identification and nondegenerate pairing retain every body output. No unproved positivity of the actual compound is assumed.

## Actual auxiliary block

Let $n=2h\ge6$, $U=\operatorname{Sym}^n\mathbb C^2$, and use the same actual alternating net

$$
\Omega=xF-yH-zE.
$$

The physical label-four channel first occurs at $h\ge3$. The auxiliary decomposition is

$$
\Lambda^2U=\bigoplus_{J=1,3,\ldots,n-1}R_J.
\tag{5}
$$

Its highest vector is $w_J=(u_1v_2-v_1u_2)^{n-J}(u_1u_2)^J$, of norm

$$
N_J=\frac{(n-J)!(J!)^2(n+J+1)!}
{2(n!)^2(2J+1)!}>0.
\tag{6}
$$

For a source pair $(J,L)$ and total spin $T$, put $c=J+L-T$. The full highest vector is

$$
v_{J,L,c}=
\sum_{i=0}^{c}(-1)^i\binom ci
\frac{(2L-c+1)_i}{(2J)_{\underline i}}
F_A^iw_J\otimes F_B^{c-i}\gamma_L,
\qquad0\le c\le2\min(J,L).
\tag{7}
$$

The actual compound operator is

$$
K=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2,
\tag{8}
$$

where mixed auxiliary symbols are the sums over the two factors. Define its highest Gram matrix by

$$
(G_T)_{ij}=\frac23
\langle v_i,(1\otimes J)K v_j\rangle,
\qquad
M_T=\operatorname{diag}(N_{J_i}^{-1})G_T.
\tag{9}
$$

All row normalization factors and highest-source pairing norms are nonzero on actual summands. Thus $M_T$ has exactly the kernel of the full matched total-spin block.

For odd total spin $3\le T\le n-3$, use the four ordered rows

$$
(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1).
\tag{10}
$$

For even total spin $2\le T\le n-2$, use

$$
(J,L,c)=(T-1,2,1),(T+1,2,3),(T-1,1,0),(T+1,1,2).
\tag{11}
$$

These are the entire stable multiplicity spaces. No $R_0$ body summand occurs in this module.

## Exact symbolic calculation

The implementation [depth_zero_four_spectrum.py](depth_zero_four_spectrum.py) applies the literal differential operators (1) to all eight body coordinates, followed by the complete factor exchange $J$. It reuses, without editing, the bounded auxiliary calculation of [first_depth_spectrum.py](first_depth_spectrum.py).

In that calculation the high auxiliary power is never expanded. With $\tau=t_1+t_2$, $\delta=t_2-t_1$, total lowering acts on a bounded-offset monomial by

$$
F_A\bigl(\tau^a\delta^{n-J+b}\bigr)
=\left(J-b-\frac a2\right)
\tau^{a+1}\delta^{n-J+b}
-\frac a2\tau^{a-1}\delta^{n-J+b+2}.
\tag{12}
$$

The quadratic auxiliary operators in (8) have tensor spin zero or two, so only $J-2,J,J+2$ responses occur. Their coefficients are recovered triangularly in (12), with exact zero remainder. At most four source lowerings are needed for (3). Every coefficient remains in $\mathbb Q(n,T)$.

The complete matrices are saved as [depth-zero-four-odd.json](depth-zero-four-odd.json), [depth-zero-four-even.json](depth-zero-four-even.json), and [depth-zero-four-boundary.json](depth-zero-four-boundary.json). These include the row order, pairing normalization and every matrix entry, not only the determinants.

## Stable determinant

For the odd-spin matrix in (10), the exact determinant is

$$
\boxed{
\det M_T=
\frac{4096\,n^2(T+1)^2(2T+3)(2T+5)(n-2)(n+2)^2(n+4)}
{T^2(2T-1)(2T+1)}
\bigl(n(n+2)+24-4T(T+1)\bigr).
}
\tag{13}
$$

For the even-spin matrix in (11), it is

$$
\boxed{
\det M_T=
-\frac{4096\,n^2(T+1)(T+2)(2T+3)^2(n-2)(n+2)^2(n+4)}
{9T(T-1)(2T+1)^2}
\bigl(3n(n+2)+8-4T(T+1)\bigr).
}
\tag{14}
$$

Every prefactor is nonzero in its indicated physical stable range.

## Representation boundary

The absent auxiliary summands are removed before the boundary is substituted. This gives the complete list:

| Total spin | Retained dimension | Determinant |
| --- | ---: | --- |
| $T=1$ | $3$ | $\displaystyle-\frac{573440}{3}n(n-2)(n+2)(n+4)(n^2+2n+16)$ |
| $T=n-1$ | $3$ | $\displaystyle-\frac{64n^4(n-4)(n-2)(n+2)(n+4)(2n+1)}{3(n-1)^2(2n-3)}$ |
| $T=n+1$ | $1$ | $n(n-2)$ |
| $T=0$ | $1$ | $\displaystyle-\frac{16}{3}(3n^2+6n+8)$ |
| $T=n$ | $2$ | $\displaystyle-\frac{16n^2(n-4)(n-2)(n+1)}{9(n-1)}$ |

In the odd order (10), the index sets are $(1,2,3)$, $(0,1,3)$ and $(0)$, respectively. In the even order (11), they are $(3)$ and $(0,2)$. Every displayed boundary determinant is nonzero for $n\ge6$. These are rational-function formulas on representation boundaries, not selected finite-dimensional checks.

## Complete matched kernel

The odd determinant could vanish only if

$$
T(T+1)=h(h+1)+6,
\quad\text{equivalently}\quad
(T-h)(T+h+1)=6.
$$

For $h\ge3$, the left side is nonpositive when $T\le h$, and at least $2h+2\ge8$ when $T\ge h+1$. Thus no physical odd-spin kernel occurs.

The even determinant vanishes precisely on the possible resonance

$$
\boxed{
T\text{ even},\qquad 2\le T\le n-2,
\qquad T(T+1)=3h(h+1)+2.
}
\tag{15}
$$

For each fixed $h$ there is at most one such $T$. Each admissible zero has highest multiplicity exactly one: the determinant in (14) has a simple zero and all its other factors are nonzero, so a corresponding square matrix has corank exactly one. The full matched kernel is therefore either zero or exactly one copy of $R_T$, with the complete fixed symplectic multiplicity factor restored.

The resonance range itself forces $h\ge9$: comparing (15) with $T\le2h-2$ gives $h(h-9)\ge0$. In particular every physical resonant total spin is even and at least sixteen.

For an exact arithmetic parametrization, put $X=2T+1$ and $Y=2h+1$. Equation (15) becomes

$$
X^2-3Y^2=6,
\qquad X\equiv1\pmod4.
\tag{16}
$$

All positive odd solutions are generated by

$$
X_m+Y_m\sqrt3=(3+\sqrt3)(2+\sqrt3)^m.
\tag{17}
$$

Indeed multiplication by $2-\sqrt3$ decreases a positive solution with $Y\ge3$ to another positive solution, and descent ends at $(3,1)$. Modulo four, the resulting pair has period four, and $X_m\equiv1\pmod4$ exactly for $m\equiv1,2\pmod4$. The full physical matched resonance family is therefore

$$
\boxed{
m\ge2,\quad m\equiv1,2\pmod4,
\qquad h=\frac{Y_m-1}{2},\quad T=\frac{X_m-1}{2}.
}
\tag{18}
$$

No other matched kernel or representation-boundary exception remains in the physical range. A proof of full generic injection must remove precisely this one even-spin irreducible by an actual coefficient deformation. Such a deformation must retain the full cokernel; the determinant classification alone does not provide it.
