# Gram bounds for the quadratic plane height

Date: 2026-10-27. Author: Lacia research team.

Status: a stronger lower height bound, exact generic multiplication ranks, and the exact codimension of the component dominating the primitive coefficient space. Height equal to \(\rho\) is impossible for \(2\le m\le7\); exact full height remains open.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or repeated review is used.

## Statement

Retain the [actual quadratic plane equation](symplectic-quadratic-plane-height-obstruction.md)

\[
\omega AP=0,\qquad
(P,A)\in V\oplus E,
\qquad V=P_{H'}^p,
\]

where

\[
p=2m+1,\quad m\ge2,\quad n=\dim H'=6m+2,
\qquad \omega=ef+\omega',\quad L=\omega'\wedge-.
\]

Write

\[
b=\binom np,\quad
g=\binom n{p-2},\quad
u=\binom n{p-1},\quad
h=\binom n{p-3},\quad
\rho=b-g=\dim V.
\]

Define the positive rational numbers

\[
\mathfrak a=\frac{g(u-1)}{g+u-1},
\qquad
\mathfrak b=\frac{(g-n)(h-1)}{g-n+h-1},
\qquad
\mathcal H_m=3\mathfrak a+\mathfrak b.
\tag{1}
\]

For the full coefficient zero set \(Z_a\), with \(a=ef\,\omega^{m-1}\), one has

\[
\boxed{
\left\lceil\mathcal H_m\right\rceil
\le\operatorname{codim}Z_a
\le\min\{\rho,\ 3g+h-1\}.
}
\tag{2}
\]

Moreover,

\[
\boxed{\frac{\rho}{2}<\mathcal H_m<\rho,
\qquad
\frac{\mathcal H_m}{\rho}\longrightarrow\frac79.}
\tag{3}
\]

In particular, the new lower bound has the same exponential scale as \(\rho\), strengthening the [previous minimum-slice-rank bound](symplectic-quadratic-plane-height-lower-bound.md).

There is a unique irreducible component of \(Z_a\) that dominates \(V\). Its codimension is exactly

\[
\boxed{k_m=3g+h-1.}
\tag{4}
\]

For \(2\le m\le7\), \(k_m<\rho\), so height \(\rho\) is impossible throughout that range. For \(m\ge8\), \(k_m>\rho\); the possible height defect then lies over a proper primitive multiplication rank locus.

## Two linked actual tensors

Put

\[
G=\Lambda^{p-2}H',\qquad
U=\Lambda^{p-1}H',\qquad
H_0^{\mathrm{ext}}=\Lambda^{p-3}H'.
\]

For \(P\in V\), define

\[
M_P:G\longrightarrow U^*,
\qquad
M_P(\gamma)(u)=\int_{H'}LP\gamma u,
\]

\[
N_P:G\longrightarrow(H_0^{\mathrm{ext}})^*,
\qquad
N_P(\gamma)(v)=\int_{H'}L^2P\gamma v.
\tag{5}
\]

Let \(r(P)=\operatorname{rank}M_P\) and \(t(P)=\operatorname{rank}N_P\). The four independent output blocks of \(\omega AP\) give

\[
\boxed{\operatorname{rank}T_P=3r(P)+t(P),}
\qquad T_P(A)=\omega AP.
\tag{6}
\]

Here the equality holds for every \(P\): the maps given by multiplication by \(LP\) on degrees \(p-2\) and \(p-1\) are transposes under perfect exterior pairing on \(H'\).

Primitivity gives \(L^{m+1}P=0\). Therefore the following fixed subspaces are annihilated in the indicated slots:

\[
\begin{array}{c|c|c}
\text{tensor}&\text{first exterior slot}&\text{second exterior slot}\\ \hline
M&0&\mathbb C L^m\\
N&L^{m-1}H'&\mathbb C L^{m-1}.
\end{array}
\tag{7}
\]

Take the invariant Lefschetz complements

\[
U^\circ=U/\mathbb C L^m,\qquad
G^\circ=G/L^{m-1}H',\qquad
H^\circ=H_0^{\mathrm{ext}}/\mathbb C L^{m-1}.
\]

Their dimensions are \(u-1\), \(g-n\), and \(h-1\), respectively. Thus (5) gives actual tensors on

\[
V\otimes G\otimes U^\circ,
\qquad
V\otimes G^\circ\otimes H^\circ.
\tag{8}
\]

No coefficient is replaced by an independent copy.

## Balanced Gram operator

Both tensors in (8) admit invariant Hermitian metrics with scalar Gram operators in all three slots.

Here is a uniform support proof. For \(s=1,2\), use the actual trilinear form

\[
\mathcal T_s(P,\gamma,\zeta)=\int_{H'}L^sP\gamma\zeta.
\]

The effective primitive summands in its last two slots are

\[
L^kP_{H'}^{p-2-2k},
\qquad
L^\ell P_{H'}^{p+1-2s-2\ell},
\qquad
0\le k,\ell\le m-s.
\tag{9}
\]

Every block with

\[
k+\ell\le m-s
\tag{10}
\]

is nonzero. To verify this, choose disjoint symplectic pair-index sets \(A,B,C\) with

\[
|A|=m-1+s-k+\ell,\quad
|B|=m+2-s+k-\ell,\quad
|C|=m-s-k-\ell.
\]

The primitive forms

\[
P=e_Ae_B,\qquad
\gamma_0=f_Ae_C,\qquad
\zeta_0=f_Bf_C
\]

have the three required primitive degrees. Their product fills \(3m+1-s-k-\ell\) planes. The remaining \(s+k+\ell\) pair factors are supplied by \(L^{s+k+\ell}\), giving a nonzero top product.

The leading primitive summand in each effective exterior slot accounts for more than three quarters of its dimension. Indeed, for every degree \(j\le2m\),

\[
\frac{\binom n{j-2}}{\binom nj}
\le\frac{(2m)(2m-1)}{(4m+3)(4m+4)}<\frac14,
\]

and removal of bottom summands only increases the leading fraction.

Assign the desired normalized block masses equal to each summand's dimension divided by the dimension of its slot. The support (10) has nested neighborhoods. Every proper row tail has mass less than \(1/4\), whereas its allowed column prefix contains the leading column of mass greater than \(3/4\). Thus all nontrivial transport inequalities are strict. The two margins have equal total mass one, so there is a strictly positive coupling on every edge of (10).

The invariant norm-minimization argument used in the [two-step tensor proof](symplectic-two-step-primitive-kernel-exclusion.md) now supplies positive rescalings of the primitive summands that balance the complete actual tensor. The \(V\)-slot remains scalar by irreducibility. This argument does not discard additional nonzero blocks outside (10).

## Rank-stratum estimate

For a balanced tensor on slots of dimensions \((a,b,c)\), a smooth affine rank-\(r\) stratum \(S\) in its first slot satisfies

\[
\frac{\dim S}{a}+\frac{b-r}{b}+\frac{c-r}{c}\le2.
\tag{11}
\]

Indeed, differentiating kernel sections makes the tensor vanish on the tangent space to \(S\), the right kernel, and the left kernel. The three corresponding commuting slot projections have sum at most two on the tensor. Taking scalar Gram traces proves (11).

Apply this to a joint rank stratum

\[
\Sigma_{r,t}=\{P\in V:r(P)=r,\ t(P)=t\},
\]

and write \(d=\dim\Sigma_{r,t}\). The two balanced tensors give

\[
\boxed{
d\le\frac{\rho}{\mathfrak a}r,
\qquad
d\le\frac{\rho}{\mathfrak b}t.
}
\tag{12}
\]

Consequently,

\[
3r+t\ge\frac{\mathcal H_m}{\rho}\,d.
\tag{13}
\]

The kernel bundle over this stratum has codimension

\[
\rho-d+3r+t
\]

in \(V\oplus E\). Since \(d\le\rho\), equations (13) and \(\mathcal H_m<\rho\), proved below, give codimension at least \(\mathcal H_m\). The \(P=0\) fiber has codimension \(\rho\). Taking the finite union of rank strata proves the lower bound in (2).

This directly controls the full bilinear zero set. The argument uses scalar equations and their actual linear fibers in \(A\).

## Exact generic rank

The first balanced tensor also proves that \(M_P\) is injective for generic \(P\in V\). Apply (11) with \(G\) as the parameter slot. Its rank-stratum dimension is at most

\[
\vartheta_1 r,\qquad
\vartheta_1=g\left(\frac1\rho+\frac1{u-1}\right)<\frac56<1.
\tag{14}
\]

To check the strict bound, use

\[
\frac g\rho=\frac{m}{3m+3}<\frac13,
\qquad
2g<u-1.
\]

The latter follows from

\[
u-2g=\frac{3b}{2(4m+3)}>1.
\]

Each nonzero projective \(G\)-parameter imposes \(r\) linear conditions on \(P\), while its projective rank stratum has dimension at most \(\vartheta_1r-1<r-1\). Its incidence cannot dominate \(V\). The balanced Gram operator also ensures that no nonzero parameter has rank zero. Hence generically

\[
r(P)=g.
\tag{15}
\]

Likewise, use \(H^\circ\) as the parameter slot of the second tensor. Its coefficient is

\[
\vartheta_2=(h-1)\left(\frac1\rho+\frac1{g-n}\right)<\frac{11}{12}<1.
\tag{16}
\]

Indeed, \(h/g=(2m-1)/(4m+4)<1/2\), \(g/\rho<1/3\), and \(g\ge3n\). Thus \(h/\rho<1/6\) and \(h/(g-n)<3/4\). The same incidence argument proves generic injectivity in this slot, or

\[
t(P)=h-1.
\tag{17}
\]

The two nonempty coefficient opens intersect in the irreducible space \(V\). Thus (15) and (17) hold for the same primitive \(P\), proving the exact generic rank \(3g+h-1\).

Over that common open, the kernel of \(T_P\) is a vector bundle. Its total space is irreducible, and its closure is the unique component of \(Z_a\) dominating \(V\). This proves (4) and the second upper bound in (2).

For an explicit fiber description, write \(A=L\gamma+eu+fv+z\delta\). The full equations over this open become

\[
\gamma\in\ker N_P,\qquad
u,v\in\ker M_P^{\mathsf t},\qquad
\delta=-\gamma.
\tag{18}
\]

Their fiber dimension is \(2u-g-h+1\).

## Dimension comparison

The exact adjacent-binomial ratios are

\[
g=\frac{m}{4m+3}b,\qquad
u=\frac b2,\qquad
h=\frac{m(2m-1)}{(4m+3)(4m+4)}b,
\qquad
\rho=\frac{3m+3}{4m+3}b.
\]

Therefore

\[
k_m-\rho
=
\frac{b(2m^2-13m-12)}
{4(m+1)(4m+3)}-1.
\tag{19}
\]

For \(2\le m\le7\), the polynomial numerator is negative, so \(k_m<\rho\). For \(m\ge8\), it is at least \(m\); using \(b\ge\binom n2>18m^2\) and \(4(m+1)(4m+3)\le40m^2\) shows that the positive fraction in (19) exceeds one. Hence \(k_m>\rho\) in that range. This is a uniform scalar dimension argument, not a finite exterior-rank calculation.

For the size of the lower bound, replace the truncated harmonic means in (1) by

\[
\mathcal H_m^{(0)}
=\frac{3gu}{g+u}+\frac{gh}{g+h}.
\]

Then

\[
\frac{\mathcal H_m^{(0)}}{\rho}
=\frac{2m(7m+4)}{9(m+1)(2m+1)}<1.
\tag{20}
\]

The function \(xy/(x+y)\) is increasing in each positive variable and has both partial derivatives less than one. Consequently

\[
0<\mathcal H_m^{(0)}-\mathcal H_m<n+4.
\tag{21}
\]

Also,

\[
\mathcal H_m^{(0)}-\frac\rho2
=
b\frac{10m^2-11m-9}{6(2m+1)(4m+3)}
\ge\frac{3b}{110}.
\tag{22}
\]

The last comparison follows after multiplication by positive denominators from

\[
110(10m^2-11m-9)-18(2m+1)(4m+3)
=(m-2)(956m+522)\ge0.
\]

Since \(n\ge14\), binomial unimodality gives

\[
b\ge\binom n5\ge143n,
\]

so \(3b/110>n+4\). Equations (20)–(22) prove the strict inequalities in (3). The truncation loss in (21) is negligible relative to \(b\); taking the limit in (20) proves the ratio \(7/9\).

## Remaining stratum

The Gram estimate confines any height defect to a narrower quantitative range but does not prove \(\dim\Sigma_{r,t}\le3r+t\) on every joint rank stratum. Its bound is

\[
\dim\Sigma_{r,t}
\le\min\left\{\rho,\frac{\rho r}{\mathfrak a},
\frac{\rho t}{\mathfrak b}\right\}.
\]

For \(m\ge8\), the dominant component over generic \(P\) is smaller than \(\{P=0\}\), so exact height \(\rho\) still requires control of the proper rank-drop loci. For \(2\le m\le7\), the component in (4) already rules out that proposed equality; exact height could be still smaller if a rank-drop stratum contributes a larger component.

These statements concern the actual fixed quadratic-plane symbol. They do not settle the global high-symbol commutator stratification or the endpoint corank.
