# Exact mixed incidence for the two-variable bottom stack

Date: 2026-10-06. Author: Lacia, `/root/generic_obstruction`. Status: analytic criterion and remaining target, awaiting fresh complete-source review. No numerical rank trial, coefficient search, or certificate replay was performed. The Markdown style skill is applied.

The earlier archive gives the single-coefficient evaluation-rank and relative-product tangent criterion. This note retains both primary coefficient choices and the actual secondary operation in the reviewed weighted two-variable criterion. It identifies the exact dimension of each bad coefficient fiber. The required inequalities on actual strata are not proved here.

## Fixed old block

Use the notation of `two-variable-auxiliary-induction-criterion.md`. Thus

$$
A=\mathbb C[t]/(t^r)\otimes\Lambda X,\qquad d=\mu_\delta,
\qquad \operatorname{supp}H(A,d)\subseteq[\ell,\ell+q-1],
$$

and the Frobenius top degree is $\nu=2\ell+q-1$. Put

$$
U=H^\ell,\quad W=H^{\ell+1},\quad G=H^{\ell+q-2}\simeq W^*,
\qquad P=A^{q-1},\quad Q=A^{q-2}.
$$

These are the actual allowed weighted coefficient spaces: $q=2h+3$, $r\le h+1$ ensure that every monomial in $P$ has exterior degree at least two and every monomial in $Q$ has exterior degree at least one. Let $u=\dim U$, $p=\dim P$, $e=\dim Q$. If $U=0$, the bottom condition is vacuous; otherwise take $[a]\in\mathbb P(U)$ and define

$$
f_a:P\longrightarrow U^*,\quad B\longmapsto[Ba],
\qquad g_a:Q\longrightarrow G,\quad E\longmapsto[Ea],
$$

$$
\rho(a)=\operatorname{rank}f_a,\quad
\epsilon(a)=\operatorname{rank}g_a,\quad
P_a=\ker f_a,\quad L_a=\operatorname{im}g_a.
\tag{1}
$$

Let $Z^j=\ker(d:A^j\to A^{j+q})$ and $D^j=dA^{j-q}$. Products of cycles are literal chain products independent of their representatives: for a cycle $b$, $(dc)b=\delta cb=0$. Frobenius duality identifies the transposes of the two maps in (1) with these actual product maps, so

$$
\rho(a)=\dim(aZ^\ell),\qquad
\epsilon(a)=\dim(aZ^{\ell+1}).
\tag{2}
$$

No target in (2) is replaced by a cohomology quotient. In particular, boundaries in the chosen cycle representative do not change these products.

## Secondary solvability locus

For $B,C\in P_a$, choose primitives $db=Ba$, $dc=Ca$ of degree $\ell-1$. Define

$$
\kappa_a(B,C)=[Bc-Cb]\in G.
\tag{3}
$$

Old vanishing below $\ell$ makes (3) independent of the primitive choices. Changing the representative of $a$ also leaves its class unchanged, since the two resulting $BC$ terms cancel. A homogeneous contraction gives the equivalent formula $\pi(BHC-CHB)ia$. Therefore (3) is an intrinsic alternating bilinear map on $P_a\times P_a$.

Project (3) to $G/L_a$ and put

$$
Y_a=\{(B,C)\in P_a\times P_a:
\kappa_a(B,C)\in L_a\},
\qquad
\eta(a)=2(p-\rho(a))-\dim Y_a.
\tag{4}
$$

The algebraic set $Y_a$ is nonempty, since it contains $(0,0)$. Its codimension $\eta(a)$ is taken inside the actual product $P_a^2$. It is not the rank of an independently chosen secondary matrix and is not presumed equal to a target dimension.

The triple $(B,C,E)$ kills the bottom class $a$ in the complete transferred stack exactly when

$$
B,C\in P_a,\qquad g_a(E)+\kappa_a(B,C)=0.
\tag{5}
$$

Equation (5) has an $E$ solution precisely over $Y_a$. Over each point of $Y_a$, the solutions are an affine space of dimension $e-\epsilon(a)$. A fixed linear splitting of $g_a$ identifies the entire solution set over $Y_a$ with $Y_a\times\ker g_a$ as an affine variety. Hence the bad coefficient fiber $I_a\subset P\times P\times Q$ has exactly

$$
\dim I_a=2p+e-2\rho(a)-\epsilon(a)-\eta(a),
$$

or equivalently

$$
\boxed{\ \operatorname{codim}I_a
=2\rho(a)+\epsilon(a)+\eta(a).\ }
\tag{6}
$$

This is an exact fiber calculation. The contribution $\eta$ records secondary solvability after both primary equations have already been imposed; no unrelated codimensions have been added.

## Sufficient actual-stratum inequality

Stratify $\mathbb P(U)$ into finitely many locally closed pieces $S$ on which $\rho,\epsilon,\eta$ are constant. Such a stratification exists: after imposing constant evaluation ranks, the kernels and images in (1) are vector bundles, and (4) is an algebraic family whose fiber dimension is constructible.

If every nonempty piece satisfies

$$
\boxed{\ \dim S<2\rho+\epsilon+\eta,\ }
\tag{7}
$$

then the bad incidence has dimension strictly less than $2p+e$. Its projection to $P^2\times Q$ is closed, because the class factor $\mathbb P(U)$ is projective and (5) is equivalent to the vanishing of the complete polynomial bottom stack for a fixed contraction. Thus this projection is proper, and some actual coefficient triple has injective bottom stack.

Condition (7) is sufficient, not necessary: an incidence can have large fibers over a proper subset of coefficient space. Even in the single-coefficient problem, full evaluation rank can mean that no nonzero coefficient kills the class, so a blanket affine dimension test can impose an unnecessary condition. The present note does not infer failure of induction from failure of (7).

Setting $\eta=0$ gives the weaker sufficient test $\dim S<2\rho+\epsilon$. Zero common kernel for all $E$ establishes only $\epsilon\ge1$ and does not imply either test.

## Relative product tangent bound

Here is an actual-cohomology formulation of a possible bound for the first two ranks. Define

$$
Q_a=\ker g_a,
\quad F_a=\ker(f_a^*:U\to P^*),
\quad J_a=\ker(g_a^*:W\to Q^*).
$$

By (2), $F_a$ and $J_a$ consist respectively of classes represented by cycles $b,c$ with $ab=0$, $ac=0$ as literal products. Inside $H^{\ell+q-1}=U^*$ put

$$
\mathcal C_a=
\operatorname{span}\{[Bb]:B\in P_a,\ b\in F_a\}
+\operatorname{span}\{[Ec]:E\in Q_a,\ c\in J_a\}.
\tag{8}
$$

The classes in (8) are well-defined: coefficients preserve cycles and boundaries, and the products have degree $\ell+q-1$. If a first-order displacement $v\in U$ preserves the two rank bounds, the kernel-to-cokernel derivatives of $f$ and $g$ give

$$
\langle v,[Bb]\rangle=0,\qquad
\langle v,[Ec]\rangle=0.
$$

Thus the projective tangent space to the joint rank locus lies in $\mathcal C_a^\perp/\mathbb Ca$. The radial direction does lie in this annihilator, because $a$ is in the kernel of the tested primary or odd coefficient action. Consequently

$$
\dim_a S\le u-1-\dim\mathcal C_a
\tag{9}
$$

for every locally closed subvariety $S$ on which the two ranks are fixed. Passing to a finer $\eta$ stratum does not weaken this bound. In particular, a sufficient pointwise relative-product inequality is

$$
2\rho(a)+\epsilon(a)+\eta(a)+\dim\mathcal C_a\ge u
\tag{10}
$$

for all projective bottom classes. Neither (7) nor (10) is established for general actual old tuples. The products in (8) are already taken modulo actual boundaries; replacing them by ambient products and subtracting the entire boundary space can lose the useful information, as the archived single-coefficient analysis demonstrates.

## Varying the old tuple

Let $\Omega$ be a nonempty open of old actual tuples satisfying the required old block support, with $d=\dim\Omega$. The cohomology dimensions are constant there because the support interval contains one representative of each residue modulo $q$, so its Euler indices determine them. The spaces $U,W,G$ form algebraic bundles after restricting to constant-rank charts. On such charts a contraction can be chosen rationally, and regularly after the relevant minors are inverted.

Stratify the projective bundle $\mathbb P_\Omega(U)$ by the same three quantities. For a stratum $\Sigma$, formula (6) gives bad-incidence dimension

$$
\dim\Sigma+2p+e-2\rho-\epsilon-\eta.
$$

Therefore the sufficient varying-base test is

$$
\dim\Sigma-d<2\rho+\epsilon+\eta
\tag{11}
$$

for every stratum. This only asks for one successful old tuple and extension in the irreducible total parameter space; it does not require success over every fixed old tuple. The final support open can also be expressed with the original polynomial complexes, so no global polynomial contraction is assumed.

For different required lengths $r$, separate nonempty support opens may be intersected in the full common coefficient space, as proved in the accepted induction criterion. Formula (11) must be applied to the actual bundle over an allowed old open, not to arbitrary cohomology modules or strata that fail the old support condition.

## Remaining target and provenance

The actual weighted common-kernel problem is more elementary than (7): it asks only whether $\epsilon(a)$ can be zero. The new weighted-socle argument separately addresses that question above its stated threshold. Nonemptiness of the unrestricted bottom-stack open still requires a bound such as (7), a useful refined projection argument, or a direct actual witness. The secondary locus (4) is the specific additional geometric object retained here.

The complete reviewed source `msg/two-variable-auxiliary-induction-criterion.md`, SHA-256 `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb`, and its full review `msg/even-auxiliary-induction-review.md`, SHA-256 `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`, were read. They supply the exact primary-and-secondary bottom criterion used in (5).

The complete archived `input/upstream/work/fixed-endpoint-coefficient-rank-strata.md`, the complete `msg/constant-rank-quotient-test.md`, and the complete `msg/relative-product-progress.md` were read for scope comparison. The first already contains the single-coefficient rank-stratum and relative-product tangent method; the second explains the finite-projection improvement and the unnecessary full-rank affine test; the third records actual scope failures and the need to restrict to reachable generic strata. No unproved claim from these comparison sources is imported as an existence premise. The exact two-primary secondary-solvability fiber calculation (3)--(6) is the new extension made here.

The new source requires an uninvolved full review. It establishes no new concentration parameter and does not settle universal RC.
