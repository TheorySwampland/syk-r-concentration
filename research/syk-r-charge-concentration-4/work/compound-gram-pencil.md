# An actual Gram pencil for the correlated compound family

Date: 2026-11-01. Status: the Gram factorization, exact linearization, and obstruction to a common-kernel criterion below have complete algebraic derivations. They do not prove generic injectivity of the complete exterior-body compound.

The [entry](../ENTRY.md) was reread in full. The actual [cycle pairing reduction](cycle-pairing-reduction.md), [body cross kernel](body-cross-kernel.md), and [complete CI lattice](ci-cross-lattice.md) are accepted inputs. The construction retains the same alternating parameter in every block. No finite physical-parameter instance or numerical rank is computed.

## The ordinary compound has a fixed Gram factor

Let $U$ be the full auxiliary space. Choose a fixed symmetric coordinate identification with its dual, and let

$$
\iota:\Lambda^2U\longrightarrow U\otimes U,
\qquad \iota(u\wedge v)=\frac{u\otimes v-v\otimes u}{\sqrt2}
$$

be the normalized alternating inclusion. Let $\tau$ exchange the two auxiliary factors. For any alternating matrix $\Omega$, put

$$
\Gamma_\Omega=(\Omega\otimes I)\iota.
$$

Then the actual ordinary compound has the exact factorization

$$
\boxed{\Lambda^2\Omega=\Gamma_\Omega^{\mathsf T}\tau\Gamma_\Omega.}
\tag{1}
$$

Indeed, $\Omega^{\mathsf T}=-\Omega$, $\tau(\Omega\otimes I)=(I\otimes\Omega)\tau$, and $\tau\iota=-\iota$. These identities give

$$
\iota^{\mathsf T}(-\Omega\otimes I)\tau(\Omega\otimes I)\iota
=\iota^{\mathsf T}(\Omega\otimes\Omega)\iota.
$$

The same proof holds after actual body multiplication. If the critical source is $\mathcal B=M_d$ and the critical target is $M_{d+2}$, the intermediate body degree is $M_{d+1}$. Its actual middle Frobenius form $\Phi_{\rm mid}$ is perfect. Set

$$
\mathcal J=\tau\otimes\Phi_{\rm mid}.
\tag{2}
$$

Now $\Gamma_\Omega$ includes the actual first-factor multiplication $M_d\to M_{d+1}$. Frobenius adjointness and commutativity of the body multipliers give

$$
\boxed{\Lambda^2\Omega=\Gamma_\Omega^*\mathcal J\Gamma_\Omega.}
\tag{3}
$$

The middle form is fixed and nondegenerate. It is not a positive form: the auxiliary exchange alone has both signs. No normalized body multipliers are commuted in this derivation.

## Linearization of the exact reduced family

For the actual family

$$
\Omega_\Xi=\begin{pmatrix}y\Xi&L(x,z)\\-L(x,z)^{\mathsf T}&0\end{pmatrix},
\qquad \Xi\in\Lambda^2X^*,
$$

retain the fixed residual source $\mathcal V=\mathcal K\oplus\mathcal E$ from the cycle reduction, with $\mathcal K=\ker D$. That reduction has zero Schur correction, so its pairing is literally the restriction of the full compound to $\mathcal V$.

Let $F(\Xi)=\Gamma_{\Omega_\Xi}|_{\mathcal V}$. It is affine linear in the same actual $\Xi$. Equations (2)–(3) therefore give

$$
\boxed{
\mathcal R(\Xi)=
\begin{pmatrix}P_0(\Xi)&H_0(\Xi)\\H_0(\Xi)^*&B\end{pmatrix}
=F(\Xi)^*\mathcal JF(\Xi).}
\tag{4}
$$

In particular, the quadratic and linear coefficients in (4) are correlated through the actual first-factor map; they are not chosen independently.

The symmetric affine pencil

$$
\boxed{
\mathscr L(\Xi)=
\begin{pmatrix}
0&F(\Xi)^*\\
F(\Xi)&-\mathcal J^{-1}
\end{pmatrix}}
\tag{5}
$$

has Schur complement exactly $\mathcal R(\Xi)$. Its kernel graph and determinant identity are

$$
\boxed{
\ker\mathcal R(\Xi)\xrightarrow{\sim}\ker\mathscr L(\Xi),
\qquad v\longmapsto\bigl(v,\mathcal JF(\Xi)v\bigr),}
\tag{6}
$$

$$
\det\mathscr L(\Xi)=\det(-\mathcal J^{-1})\det\mathcal R(\Xi).
\tag{7}
$$

This is an actual affine-pencil model with an invertible constant border. It neither deletes the origin body terms nor substitutes a generic rectangular factor.

## Fixed vectors and polynomial kernel sections differ

The correspondence (6) is pointwise. A fixed vector $v\in\bigcap_\Xi\ker\mathcal R(\Xi)$ generally lifts to a moving bordered vector because $F(\Xi)v$ can vary. Thus even the intersection of fixed kernels is not preserved by linearization unless this additional dependence is retained.

More fundamentally, excluding fixed common kernel vectors does not exclude nonconstant polynomial kernel sections. Over the rational function field in the entries of $\Xi$, generic singularity is equivalent to a nonzero rational kernel vector. Clearing denominators makes it a polynomial vector. If the pencil (5) has size $N$ and generic rank $r<N$, choose a nonzero maximal $r\times r$ minor and an additional column. Cramer's rule gives a nonzero polynomial kernel vector whose coordinates are $r\times r$ minors, hence have degree at most $r\le N-1$.

Consequently the exact finite algebraic criterion is

$$
\boxed{
\mathcal R\text{ is generically nonsingular}
\iff
\mathscr L\text{ has no nonzero polynomial kernel vector of degree at most }N-1.}
\tag{8}
$$

A common-radical calculation checks only constant sections. Neither the Gram identity nor the border supplies a reduction from (8) to that degree-zero test.

## A symbolic exterior-square obstruction

The failure already occurs in the same auxiliary family before any body substitution. This is a uniform algebraic test of a proposed exterior-square argument, not a physical-body rank example.

At a coefficient point where $L$ has rank $h$, choose auxiliary coordinates

$$
X=\mathbb Ce_0\oplus V,\qquad Y=W,\qquad
L=\begin{pmatrix}0\\I_h\end{pmatrix},\qquad y=1,
$$

and write the arbitrary skew parameter as

$$
\Xi=\begin{pmatrix}0&a^{\mathsf T}\\-a&C\end{pmatrix},
\qquad a\in W,\quad C^{\mathsf T}=-C.
$$

The full alternating matrix has kernel line

$$
\ker\Omega_\Xi=\mathbb Ck(a),\qquad k(a)=e_0+a,
$$

and therefore

$$
\ker\Lambda^2\Omega_\Xi=k(a)\wedge U.
\tag{9}
$$

These spaces all have dimension $2h$. For $h\ge2$ their common intersection is zero: the vectors $k(a)$ span $\mathbb Ce_0\oplus W$, which contains three independent vectors, and a nonzero bivector cannot be divisible by all three.

The exact reduced pairing also exhibits the obstruction after its fixed radical is removed. Its fixed source has

$$
\mathcal K=e_0\wedge V,\qquad
\mathcal E=(e_0\otimes W)\oplus(V\otimes W).
$$

Projecting (9) to this source gives exactly

$$
\boxed{
\ker\mathcal R(\Xi)
=\{(v,\beta,-v\otimes a):v\in V,\ \beta\in W\}.}
\tag{10}
$$

The omitted $\Lambda^2Y$ lift is $a\wedge\beta$, so the dependence is still the actual compound lift. The common radical in (10) is precisely the fixed $W$ component $\{(0,\beta,0)\}$. After quotienting by it, every member still has the moving $h$-dimensional kernel

$$
\{(v,-v\otimes a):v\in V\},
$$

whose common intersection is zero. Thus even the same correlated reduced exterior-square family can remain generically singular after all fixed radical vectors are removed.

This does not establish a kernel in the physical exterior body. It proves that exterior-square structure alone cannot justify the desired implication from absence of a common radical to generic injectivity. The actual body and its mixed maps must supply a further argument.
