# The exact odd-dimensional normal base

Date: 2026-10-28. Status: the mapping-cone calculation, residual column formula, and uniform truncation obstruction below have complete algebraic derivations; independent review is pending. They do not prove injection of the full normal family or RC.

The unit [entry](../ENTRY.md) was reread in full. This note uses the completed [central even injection](central-even-injection.md) and preserves all U degrees and the exact quadratic transfer from [the normalized slice](universal-normal-slice.md). No finite parameter enumeration or numerical rank calculation is used.

## Base coefficient

Put

$$
q=2s+1\ge5,\qquad
U=\mathbb Ce\oplus E,\qquad
\dim E=2s=q-1,\qquad
\dim W=2q+3.
$$

Choose a symplectic bivector on E and a nonzero invariant
$\gamma\in\Lambda^{q-3}E$, proportional to its $(s-1)$st power. Choose the volume $\varepsilon\in\Lambda^{q-1}E$ and put

$$
\omega_U=e\varepsilon,\qquad
A=e\gamma\in\Lambda^{q-2}U.
$$

Under $\Lambda^{q-2}U\cong\det U\otimes\Lambda^2U^*$, A corresponds to an alternating form of rank $q-1$ with radical $\mathbb Ce$.

Fix a maximal-rank two-form $\beta\in\Lambda^2W$. Choose $\eta\in\Lambda^qW$ in the intersection of the inherited generic closed-window open and the open supplied by central even injection. Then

$$
\beta:H_\eta^b(W)\longrightarrow H_\eta^{b+2}(W)
\quad\text{is injective for every }b\le q.
\tag{1}
$$

Our exact base coefficient is

$$
\boxed{
C_0=\omega_U+A\beta+\eta
=\eta+eF,\qquad F=\varepsilon+\gamma\beta.}
\tag{2}
$$

Here F is even of degree $q-1$. Formula (2) makes the base a single mapping cone over the $\eta$ complex on $E\oplus W$; it is not necessary to replace that complex by its first induced normal map.

## Mapping-cone cohomology

Write

$$
H^b=H_\eta^b(W),\qquad
R^d=\bigoplus_j\Lambda^jE\otimes H^{d-j}.
$$

The exact mapping-cone sequence in degree $q+1$ is

$$
0\longrightarrow
\operatorname{coker}(F:R^1\to R^q)
\xrightarrow{\ e\ }
H_{C_0}^{q+1}
\longrightarrow
\ker(F:R^{q+1}\to R^{2q})
\longrightarrow0.
\tag{3}
$$

It follows directly by writing a cochain as $a+eb$:

$$
C_0(a+eb)=\eta a+e(Fa-\eta b).
$$

Since $H^0=H^1=0$ on the chosen open, $R^1=0$. Thus the entire summand

$$
\boxed{eR^q
=\bigoplus_{k=0}^{q-1}e\Lambda^kE\otimes H^{q-k}}
\tag{4}
$$

injects into the actual cohomology. Keeping only its $k=0$ term would discard many surviving source directions.

To calculate the kernel in (3), decompose a source into E degrees j. Multiplication by F acts only for $j=0,1,2$. Its three equations, in target E degrees $q-3,q-2,q-1$, are

$$
\gamma\beta a_0=0,\qquad
(\gamma\wedge a_1)\beta=0,\qquad
\varepsilon a_0+(\gamma\wedge a_2)\beta=0.
\tag{5}
$$

The map $\gamma\wedge-:E\to\Lambda^{q-2}E$ is an isomorphism. Equation (1) in degree q therefore gives $a_1=0$.

Define

$$
f:\Lambda^2E\to\mathbb C,
\qquad \gamma a=f(a)\varepsilon,
\qquad P^2E=\ker f.
$$

Choose the symplectic invariant $\theta\in\Lambda^2E$ normalized by $f(\theta)=1$. Write $a_2=a_2^0+\theta y$. The remaining equations become

$$
a_0=-\beta y,\qquad \beta^2y=0
\quad\text{in }H^{q+3}.
$$

Consequently

$$
\boxed{
\begin{aligned}
\ker(F:R^{q+1}\to R^{2q})
\cong{}&P^2E\otimes H^{q-1}\\
&\oplus K_{\beta^2}\\
&\oplus\bigoplus_{j=3}^{q-1}
\Lambda^jE\otimes H^{q+1-j},
\end{aligned}}
\tag{6}
$$

where

$$
K_{\beta^2}
=\ker(\beta^2:H^{q-1}\to H^{q+3}).
\tag{7}
$$

No assertion that (7) vanishes is made. Its factorization passes through $H^{q+1}$, where injection of the second $\beta$ is not included in (1). By duality, that second map $\beta:H^{q+1}\to H^{q+3}$ is surjective, but this does not establish injection of the composite.

The sequence (3) splits as a vector-space sequence, and equivariantly for the symplectic group of E by reductivity. Thus (4) and (6) are the complete symplectic representation description of the base cohomology. On the inherited closed-window open, (4) has only $0\le k\le s-1$, and the last sum in (6) has only $3\le j\le s$. Endpoint groups in these ranges are retained.

The primitive and higher-j terms in (6) have literal representatives $a_jx$: their product with F vanishes already in the exterior algebra. A trace class $y\in K_{\beta^2}$ has the representative

$$
\alpha_y=(\theta-\beta)y-e\gamma\xi,
\qquad \eta\xi=\beta^2y.
\tag{8}
$$

Here y has physical W degree $q-1$ and $\xi$ has degree three. The latter is unique on the chosen generic open because $\eta$ is injective in degree three. Substitution into (2) verifies $C_0\alpha_y=0$. The correction in (8) must be retained when an additional coefficient acts on this residual.

## Exact quadratic transfer at the base

The same conclusion is visible in the volume-pivot transfer. Multiplication by $A\beta$ has only two nonzero reduced source actions:

$$
\begin{array}{c|c|c}
\text{source U degree}&\text{U operator}&\text{W operator}\\
\hline
1&A\wedge-:U\to\Lambda^{q-1}U&\beta:H^q\to H^{q+2}\\
2&-A\,\omega_U^{-1}(A\wedge-):\Lambda^2U\to\Lambda^{q-2}U&\beta^2:H^{q-1}\to H^{q+3}.
\end{array}
\tag{9}
$$

The first U map has kernel $\mathbb Ce$. The second is rank one on the U factor and cannot be omitted. Every source U degree at least three is untouched by these two base operators. Formula (6) identifies precisely how this quadratic residual appears in actual mapping-cone cohomology, rather than merely on its initial page.

## Target quotient for additional columns

The target of an additional odd q-form acting on the injected e-branch (4) lies in the injected e-branch of $H_{C_0}^{2q+1}$. Its exact quotient is

$$
\mathsf Q=R^{2q}/F R^{q+1}.
\tag{10}
$$

Split $\Lambda^{q-3}E=\mathbb C\gamma\oplus G_0$ symplectically. Eliminating the target E-top term with the $a_0$ column in (5) gives

$$
\varepsilon z\equiv-\gamma\beta z
\quad\text{in }\mathsf Q.
\tag{11}
$$

The $a_1$ column then removes $\Lambda^{q-2}E\otimes\beta H^q$, and the trace $a_2$ column removes $\gamma\otimes\beta^2H^{q-1}$. Thus

$$
\boxed{
\begin{aligned}
\mathsf Q\cong{}&
\Lambda^{q-2}E\otimes(H^{q+2}/\beta H^q)\\
&\oplus G_0\otimes H^{q+3}\\
&\oplus\mathbb C\gamma\otimes(H^{q+3}/\beta^2H^{q-1})\\
&\oplus\bigoplus_{\ell=0}^{q-4}
\Lambda^\ell E\otimes H^{2q-\ell}.
\end{aligned}}
\tag{12}
$$

An additional normalized coefficient of type j decomposes uniquely as

$$
Z'_j=eS_j+T_j,
\qquad
S_j\in\Lambda^{q-j-1}E\otimes\Lambda^jW,
\quad
T_j\in\Lambda^{q-j}E\otimes\Lambda^jW.
\tag{13}
$$

On a class $[eb]$ from (4), its actual induced column is, up to the uniform sign from moving the odd coefficient past e,

$$
[eb]\longmapsto[eT_jb]\in e\mathsf Q.
\tag{14}
$$

The component $eS_j$ vanishes on this branch. Equations (11)--(14) give a concrete quotient in which to test the column; replacing it by its raw W multiplication would lose the base images.

For the lowest source $eH^q$, a new $Z'_2$ maps into

$$
\Lambda^{q-2}E\otimes(H^{q+2}/\beta H^q).
\tag{15}
$$

In particular, another coefficient proportional to the same W form $\beta$ gives zero in this quotient, even though multiplication by $\beta$ itself is injective. A new $Z'_3$ with E coefficient in $G_0$ instead acts by the unquotiented alternating three-form map

$$
H^q\longrightarrow H^{q+3}\cong(H^q)^*.
\tag{16}
$$

Its $\gamma$ component must be projected modulo $\beta^2H^{q-1}$. This is the exact location where a three-form matrix construction could repair the one-dimensional U radical; the other source pieces in (4) and (6) still remain.

For the higher e-branches, (14) gives the following complete $Z'_2/Z'_3$ pattern. Let x denote the W class; all scalar E wedge pairings are understood.

| Source branch | $Z'_2$ column | $Z'_3$ column |
| --- | --- | --- |
| $eE\otimes H^{q-1}$ | The E-top product is returned by (11) to $-\gamma\beta\beta' x$ modulo $\gamma\beta^2H^{q-1}$ | E degree $q-2$, with $\beta_3x$ taken modulo $\beta H^q$ |
| $e\Lambda^2E\otimes H^{q-2}$ | Zero | The E-top product is returned to $-\gamma\beta\beta_3x$ modulo $\gamma\beta^2H^{q-1}$ |
| $e\Lambda^kE\otimes H^{q-k}$, $k\ge3$ | Zero | Zero |

Here $\beta'$ and $\beta_3$ denote the W coefficient of the indicated perturbation term. The returned products are the actual mixed quadratic corrections, not optional replacements.

For a literal representative $a_jx$ from (6), the two pieces in (13) act as $eS_ja_jx$ and $T_ja_jx$, with the source E index distinguished from the perturbation index. The former is projected using (12); the latter is detected in the kernel branch of the target mapping cone. For example, on $P^2E\otimes H^{q-1}$, the without-e part of $Z'_3$ pairs $\Lambda^{q-3}E$ with $P^2E$ into $\Lambda^{q-1}E$ and gives an unquotiented $\Lambda^{q-1}E\otimes H^{q+2}$ target component. The trace residual is acted on by the full representative (8), including its correction.

These formulas are polynomial in every additional normal coefficient. They specify the actual first deformation columns after the base has been canceled. Showing that a chosen family of them is injective on all of (3) would give a rank improvement. Joint separation of fixed vectors or injection on (15) alone would not control coefficient-dependent kernel sections or the omitted source summands.

## Uniform obstruction to bounded normal degree

There is a stronger obstruction to attempting the full first wall with only $Z_2$ and $Z_3$. It applies uniformly to every truncation degree.

**Theorem.** Let $2\le J<q$, let q be odd, and assume

$$
q>2J+3.
$$

For every coefficient in the truncated normalized family

$$
C=\omega_U+\eta+\sum_{j=2}^{J}Z_j,
\qquad
Z_j\in\Lambda^{q-j}U\otimes\Lambda^jW,
\tag{17}
$$

one has

$$
\boxed{
\dim H_C^{q+1}\ge
\binom q{J+1}
\left[
\binom{2q+3}{q-J}
-\binom{2q+3}{J+3}
\right]>0.}
\tag{18}
$$

No genericity condition on $\eta$ or on the retained normal coefficients is needed.

**Proof.** The subspace

$$
\Lambda^{J+1}U\otimes
\ker\left(\eta:\Lambda^{q-J}W\to\Lambda^{2q-J}W\right)
\tag{19}
$$

consists of cycles. Its product with $\eta$ is zero by definition, while its product with $\omega_U$ or any $Z_j$ has U degree greater than q.

Its intersection with the incoming space $CV$ is zero by U degree alone. The $\eta$ contribution to $CV$ has U degree zero or one. Every other contribution has U degree at least $q-J$, and

$$
q-J>J+1
$$

under the stated hypothesis. Thus no incoming vector has a component of U degree $J+1$.

The W kernel in (19) has dimension at least

$$
\binom{2q+3}{q-J}
-\binom{2q+3}{2q-J}
=\binom{2q+3}{q-J}
-\binom{2q+3}{J+3}.
$$

This is positive: $q-J>J+3$, and both degrees lie below the midpoint of $2q+3$. Multiplying by $\dim\Lambda^{J+1}U$ proves (18). $\square$

In particular, arbitrary $Z_2$ and $Z_3$ retain permanent off-window classes for every odd $q\ge11$. They cannot repair all the higher-U source summands of the odd base, regardless of their success on the single U radical at the lowest source.

More generally, a truncated normal witness for the all-q first-wall problem must reach at least

$$
\boxed{J\ge(q-3)/2.}
\tag{20}
$$

This necessary condition does not assert that the threshold truncation is sufficient. It shows why a construction restricted to a fixed number of normal degrees cannot resolve the full universal range, while retaining a precise target for a growing-degree construction.

## Obstruction from a shared vector factor

Allowing every normal degree still does not help if all mixed terms retain the factor e. More generally, let

$$
C=\eta+eF,
\qquad F\in\Lambda^{q-1}(E\oplus W)
$$

be arbitrary, with the same $\eta$ and dimensions as above. The mapping-cone sequence (3) applies to this F without any Lefschetz hypothesis. Since $R^1=0$, it gives

$$
\boxed{
\dim H_C^{q+1}\ge\dim R^q
=\sum_k\binom{q-1}{k}\dim H_\eta^{q-k}(W)
\ge\dim H_\eta^q(W)>0.}
\tag{21}
$$

The final positivity follows, for every odd $q\ge5$, from

$$
\dim H_\eta^q(W)
\ge\binom{2q+3}{q}-\binom{2q+3}{3}-1>0.
$$

In particular, the complete symplectic binomial family

$$
C=\eta+e(\omega_E+\beta_W)^s,
\qquad q=2s+1,
\tag{22}
$$

retains (21), even though its expansion includes normal degrees growing all the way to $q-1$. Any homological Lefschetz property of the even multiplier can affect the kernel term of the cone, but cannot remove this cokernel term. This is the same cone dependency isolated in the inherited [symplectic-cone note](../../syk-r-charge-concentration/msg/symplectic-cone-progress.md), here with a smaller pure-W coefficient whose degree-q cohomology is forced to be nonzero.

Thus a successful higher-normal construction must both reach growing normal degree and include terms that break the shared e factor. The low source radical and the higher source families cannot be removed solely by completing the symplectic power within (22).
