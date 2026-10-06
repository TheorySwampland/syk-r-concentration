# Kernel-fiber correction for mixed incidence

Date: 2026-10-06. Author: Lacia, `/root/upstream_map`. Status: complete analytic source, awaiting an uninvolved complete-source review. This note gives the precise componentwise correction requested after the accepted mixed-incidence test. No numerical rank trial, coefficient search, differential-matrix construction, or certificate replay was performed. The Markdown style skill is applied.

## Component theorem

Let \(T\) be an irreducible coefficient variety of dimension \(D\), let \(U,V\) be finite-dimensional vector spaces, and let \(M_t:U\to V\) be a regular matrix family. The same argument applies to a morphism of vector bundles. Write

$$
\mathcal B=\{t:\ker M_t\ne0\},\qquad
\mathcal I=\{([a],t)\in\mathbb P(U)\times T:M_ta=0\}.
$$

The projection \(\mathcal I\to T\) is proper and has image \(\mathcal B\). For every irreducible component \(Z\) of \(\mathcal B\), let \(h_Z\ge1\) be the generic nullity of \(M_t\) on \(Z\). Then there is a unique irreducible component \(\Gamma_Z\) of \(\mathcal I\) dominating \(Z\), and

$$
\boxed{\ \dim Z=\dim\Gamma_Z-h_Z+1.\ }
\tag{1}
$$

Indeed, remove the other components of \(\mathcal B\) and the proper nullity-jump locus from \(Z\). On the resulting nonempty open \(Z^\circ\), the kernels form a vector bundle of rank \(h_Z\). The incidence over \(Z^\circ\) is its projective bundle, hence is irreducible of dimension \(\dim Z+h_Z-1\). Its closure is \(\Gamma_Z\). Any incidence component dominating \(Z\) has the same dense projective bundle; no component with a strictly larger image can contain that closure because \(Z\) is already a component of the image. This proves uniqueness and (1).

Now fix a finite locally closed stratification of \(\mathbb P(U)\) on which the class-side coefficient fiber has constant dimension \(D-c_S\). For each \(Z\), choose a stratum \(S\) whose inverse image meets \(\Gamma_Z\) densely. Such a stratum exists by finiteness and irreducibility. Bounding that dense part by the full incidence over \(S\) gives

$$
\boxed{\ \dim Z\le D+\dim S-c_S-h_Z+1.\ }
\tag{2}
$$

Consequently the componentwise sufficient inequality is

$$
\dim S<c_S+h_Z-1.
\tag{3}
$$

If (3) holds for every possible component dominating \(T\), no such component exists and the bad projection is proper. Requiring it for every bad-image component is a stronger sufficient condition.

The subtraction in (1) belongs to the full incidence component. After arbitrarily restricting the class variable to a rank stratum, its intersection with \(\mathbb P(\ker M_t)\) need not have dimension \(h_Z-1\). Thus one may not subtract the complete projective-kernel dimension independently from every class-stratum incidence. The choice of a dense stratum in \(\Gamma_Z\), followed by (1), is what makes (2) valid.

## Application to the actual bottom stack

For a fixed good old block, use the accepted complete stack

$$
M_{B,C,E}:U\longrightarrow U^*\oplus U^*\oplus G,
\qquad
a\longmapsto(Ba,Ca,Ea+\kappa_{B,C}a).
$$

A fixed homogeneous contraction makes this a polynomial family on

$$
T=P\times P\times Q,\qquad D=2p+e.
$$

Here \(\kappa\) is the actual transferred secondary term. On the simultaneous primary kernel its value is intrinsic, so the bad locus and its nullity do not depend on the contraction. The exact class-side fiber calculation in the reviewed mixed-incidence source says

$$
c_S=2\rho+\epsilon+\eta.
$$

Therefore (2) becomes

$$
\dim Z\le 2p+e+\dim S-2\rho-\epsilon-\eta-h_Z+1.
\tag{4}
$$

For a varying old good tuple in an irreducible open \(\Omega\) of dimension \(d\), replace \(U\) by its cohomology bundle and \(S\) by a stratum \(\Sigma\subset\mathbb P_\Omega(U)\). On constant-rank charts the same proof gives

$$
\dim Z\le d+2p+e+
\bigl(\dim\Sigma-d-2\rho-\epsilon-\eta-h_Z+1\bigr).
\tag{5}
$$

Thus the corrected sufficient test is

$$
\dim\Sigma-d<2\rho+\epsilon+\eta+h_Z-1
\tag{6}
$$

on a dense class stratum of each relevant incidence component. One may also restrict first to a prescribed nonempty coefficient open, including primary independence modulo the global action kernel. Then use the actual fiber dimension after this restriction; the unpruned value of \(\eta\) need not describe that restricted fiber.

The correction can be large on vertical components. For example, the already reviewed strong-eleven spectator example restricted to \(B=C=0,E=\lambda z\) has its entire bad image at \(\lambda=0\). Its kernel has dimension \(243\), so subtracting the projective fiber dimension \(242\) recovers the zero-dimensional image exactly. This example and the usefulness of projection refinement were already recorded in the parameter-dimension source; they are not new existence claims here.

## What cyclicity does not supply

Actual exterior multiplication does not force every bad-image component to have a large bottom kernel. There is an elementary principal-complex example with generic kernel dimension one on a bad-image component.

Let \(A,B\) be three-dimensional spaces and set

$$
\delta=\operatorname{vol}_A+\operatorname{vol}_B
\quad\text{on }A\oplus B.
$$

The three-variable volume complex has cohomology \(A\) in degree one and \(\Lambda^2A\) in degree two, and similarly for \(B\). Tensoring gives a good six-variable cubic with bottom group

$$
U=H_\delta^2=A\otimes B.
$$

Choose nonzero vectors \(a\in A,b\in B\), take both primary coefficients zero, and take the odd coefficient \(E=a+b\). The degree-three target splits as

$$
(\Lambda^2A\otimes B)\oplus(A\otimes\Lambda^2B).
$$

The two components of \(\mu_E|_U\) have kernels \(\mathbb Ca\otimes B\) and \(A\otimes\mathbb Cb\), respectively. Their intersection is

$$
\ker M_{0,0,E}=\mathbb C(a\otimes b).
\tag{7}
$$

This tuple belongs to the full bad locus with nullity exactly one. On any irreducible bad-image component containing it, upper semicontinuity makes the generic nullity at most one, and badness makes it at least one. Thus such a component has \(h_Z=1\), and (4) gives no fiber correction on that component.

Equation (7) rules out a blanket large-nullity assertion for all actual bad components. It does not rule out a stronger bound on a component dominating the full old-and-new parameter space, or after a specifically justified coefficient restriction. Nor does growth of the cyclic module generated by a bottom class itself create additional classes in that same bottom degree: positive exterior multiplications raise degree.

The companion multivector restriction construction addresses a different, positive direction: make the joint primary kernel small enough that the actual odd coefficient removes every remaining class, even with a fixed secondary term. No dominance-specific lower bound for \(h_Z\) is proved in this note, and (6) alone does not establish unrestricted two-variable induction.

## Source binding

The following complete source and complete review were read and their hashes checked:

| Source or review | SHA-256 |
| --- | --- |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |

The complete parameter-dimension source `msg/two-variable-incidence-dimension-obstruction.md`, SHA-256 `5403817a3088f47fa58e5adb58718961500573bb349092dc370e2522824687e4`, was read for the already known ceiling and vertical-fiber comparison. This note imports no unreviewed existence premise from it. The complete exact two-variable criterion and its complete review were previously read at unchanged hashes `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` and `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`.

The component theorem and the six-variable example are proved here directly. No concentration range is added, no aggregate was changed, and no commit was made.
