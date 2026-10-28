# Kernel closure after the partial Vandermonde gauge

Date: 2026-10-28. Status: the gauge, determinant, and closure identities below are proved; independent review pending. They apply to the full actual multiplier. They do not prove Dunkl closure or determine the critical determinant constant.

The partial Vandermonde gauge changes the unsigned subset action into the exterior action, but its exact Dunkl operator contains occupation-dependent terms. An invertible target gauge cannot change preservation of the actual source kernel. The ordinary exterior Dunkl operator has the same kernel-closure obstruction, and a zeroth-order change of Dunkl parameter is impossible for this equivariant map.

## The full target gauge

Put $N=3p-1$, $r=p-1$, $V=P_p(T_N)$, $W=(T_N)_r$, and $\widehat W=\Lambda^r\mathbb C^N$. Identify their subset bases using increasing order. Let $T_\sigma$ be the unsigned action on $W$, $\rho_\sigma$ the exterior action on $\widehat W$, and $S_\sigma$ the action on $V$.

For an increasing subset $J$, put

$$
\Delta_J(a)=\prod_{i<j,\ i,j\in J}(a_j-a_i),\qquad
U(a)e_J=\Delta_J(a)e_J.
\tag{1}
$$

On the distinct-site configuration space $U$ is invertible. If $\varepsilon(\sigma,J)$ is the sign of the induced reordering of $\sigma J$, then
$\Delta_{\sigma J}(\sigma a)=\varepsilon(\sigma,J)\Delta_J(a)$. Consequently

$$
\boxed{U(\sigma a)T_\sigma=\rho_\sigma U(a).}
\tag{2}
$$

For the actual $B=\star M_h$, define $\widehat B=UB$. Its exact covariance is

$$
\widehat B(\sigma a)=\rho_\sigma\widehat B(a)S_\sigma,
\qquad \ker\widehat B(a)=\ker B(a).
\tag{3}
$$

Every pair occurs in exactly $\binom{N-2}{r-2}$ subsets $J$. With binomial coefficients outside range interpreted as zero, this also proves

$$
\boxed{
\det U=\Delta(a)^{\binom{N-2}{p-3}},\qquad
\det\widehat B
=c_p\Delta(a)^{\kappa_p+\binom{N-2}{p-3}},}
\tag{4}
$$

up to the fixed basis sign. The unknown scalar is the original $c_p$.

## Exact conjugation and its kernel consequence

Use $c=1/(2p)$ and the standard-module Dunkl convention from [gaudin-dunkl-intersection.md](gaudin-dunkl-intersection.md). The detailed occupation coefficients are recorded in [gaudin-vandermonde-gauge.md](gaudin-vandermonde-gauge.md). In compact form, define

$$
A_i=(\partial_{a_i}U)U^{-1}
=\sum_{j\ne i}\frac{N_iN_j}{a_i-a_j},
\qquad R_s=UT_sU^{-1},
$$

where $N_i e_J=\mathbf1_{i\in J}e_J$. Direct conjugation gives

$$
\boxed{
\widehat{\mathsf D}_i
:=U\mathsf D_i^W U^{-1}
=\partial_{a_i}-A_i
-c\sum_{j\ne i}\frac{R_{s_{ij}}-\rho_{s_{ij}}s_{ij}^{\rm pol}}{a_i-a_j}.}
\tag{5}
$$

Here $s^{\rm pol}$ changes only the parameter variables. The factor $\rho_s$ in the finite-permutation term follows from (2); replacing the first $R_s$ by $\rho_s$ would omit a genuine coefficient term. Conjugation preserves commutativity of the Dunkl family, but does not make $\widehat B$ an intertwiner.

The complete actual defect is exactly

$$
\boxed{
\widehat{\mathsf D}_i\widehat B
-\widehat B\mathsf D_i^V
=U\mathcal E_i.}
\tag{6}
$$

Indeed, insert $\widehat B=UB$ and use the saved identity
$\mathsf D_i^WB-B\mathsf D_i^V=\mathcal E_i$.

Let $\mathsf D_i^{\wedge,c}$ be the ordinary exterior standard-module operator. Its difference from (5) is the zeroth-order target operator

$$
\Omega_i=A_i+c\sum_{j\ne i}\frac{R_{s_{ij}}-\rho_{s_{ij}}}{a_i-a_j}.
$$

Thus

$$
\mathsf D_i^{\wedge,c}\widehat B-\widehat B\mathsf D_i^V
=U\mathcal E_i+\Omega_i\widehat B.
\tag{7}
$$

For every actual kernel section $k$, the last term vanishes. Equations (6)--(7) therefore give the same exact criterion:

$$
\boxed{
\mathsf D_i^V\mathcal K\subseteq\mathcal K
\quad\Longleftrightarrow\quad
\mathcal E_i\mathcal K=0.}
\tag{8}
$$

This remains true after adding any zeroth-order target connection term. Such a term acts on $\widehat Bk=0$ and cannot change (8). The statement is about the actual kernel, not only about a formal matrix resemblance.

## No zeroth-order parameter shift

Suppose an equivariant nonzero multiplication matrix $F(a):V\to\widehat W$ obeyed

$$
\mathsf D_i^{\wedge,c'}F=F\mathsf D_i^{V,c}
\quad\text{for all }i.
$$

It commutes with multiplication by every coordinate $a_j$. For $i\ne j$, taking the commutator with $a_j$ gives

$$
c'\rho_{s_{ij}}s_{ij}^{\rm pol}F
=cF S_{s_{ij}}s_{ij}^{\rm pol}.
$$

Equivariance says $\rho_sF(sa)=F(a)S_s$, so the equality reduces to
$(c'-c)F S_s s^{\rm pol}=0$. Hence

$$
\boxed{c'=c.}
\tag{9}
$$

A genuine parameter-shift operator would therefore have to use more than this zeroth-order equivariant target gauge, for example differential order or an additional restriction. Equation (9) does not exclude those possibilities.

There is also a uniform obstruction at the level of the transformed polynomial lattice. For $p\ge3$, put

$$
\mathscr L=U(R\otimes W)=\bigoplus_{|J|=p-1}\Delta_JR\,e_J.
$$

Although the conjugated family (5) preserves $\mathscr L$, no ordinary exterior Dunkl family at any scalar parameter $\kappa$ preserves it. To prove this, take its generator $\Delta_Je_J$, choose $i\in J$ and $k\notin J$, and inspect the $J'=J-\{i\}+\{k\}$ component of $\mathsf D_k^{\wedge,\kappa}(\Delta_Je_J)$. It is, up to the nonzero exterior sign,

$$
-\kappa\frac{\Delta_J(a)-\Delta_J(s_{ik}a)}{a_k-a_i}.
$$

For $|J|\ge2$ this is nonzero when $\kappa\ne0$, and its degree is $\binom{|J|}{2}-1$. It cannot be divisible by $\Delta_{J'}$, whose degree is $\binom{|J|}{2}$. Distinct transpositions contribute to distinct output subsets, so there is no cancellation of this component. Thus preservation would force $\kappa=0$. At that parameter the nonzero derivative $\partial_{a_i}\Delta_J$ gives the same degree obstruction in the original $J$ component. This proves the claim. In particular the gauge is not a scalar-parameter shift to the canonical exterior polynomial lattice.

## The ordinary exterior operator also fails at the unchanged parameter

For $p\ge3$, the gauged matrix is homogeneous of degree

$$
d_g=p+\binom{p-1}{2}=\frac{p^2-p+2}{2}.
$$

Let $H=\binom N2$ denote the number of transpositions. The central transposition scalar on the source is $H-2p^2$. The two irreducible exterior constituents have hook labels $(N-j,1^j)$ with $j=p-2,p-1$, and scalar $H-jN$.

If a homogeneous equivariant map of degree $d_g$ intertwined the ordinary Dunkl operators at $c$, apply $\sum_i a_i\mathsf D_i$ to a constant source vector. On every nonzero hook component it would require

$$
d_g=c\bigl(2p^2-j(3p-1)\bigr).
\tag{10}
$$

The larger right-hand side occurs at $j=p-2$, whereas

$$
d_g-\frac{2p^2-(p-2)(3p-1)}{2p}
=\frac{p^3-5p+2}{2p}>0\qquad(p\ge3).
$$

Thus no nonzero map of this degree satisfies the ordinary exterior intertwining identity. The actual $\widehat B$ is nonzero, so the missing terms in (7) cannot all be erased as operator identities. At $p=2$ the gauge is trivial and the prior ordinary-intertwiner limitation remains the relevant statement; no separate endpoint rank is used here.

## Remaining full-degree obligation

The gauge is an exact exterior reformulation with explicit additional residues. Its determinant acquires only the known factor (4), and its source-kernel preservation is still exactly the coupled defect condition (8). The all-degree Cherednik argument remains decisive if that condition is proved, but neither target conjugation nor an ordinary zeroth-order shift proves it.

No finite parameter instance, numerical rank, RESULT edit, or commit is used.
