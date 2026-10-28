# An actual first normal rank gap for a rank-four direction

Date: 2026-10-28. Status: the first-normal bound and conditional normal-cone criterion below are proved. The complete projected next-rank theorem is not claimed. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was read in full. This branch separates a raw exterior rank theorem from the loss caused by the fixed symplectic quotient. It does not infer low secant rank from a small flattening rank, and uses no finite exterior matrix or numerical rank certificate.

## Setup

Let $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, and let $D=\omega^s$ for a nondegenerate symplectic two-form on $W$. Put

$$
J=DE_p\subset E_{2p},\qquad T=E_{2p}/J,
$$

$$
A_z:E_{p+1}\longrightarrow T,
\qquad a\longmapsto[za],
\qquad z\in E_{p-1}.
\tag{1}
$$

Write

$$
H_p=\binom{2p+2}{p},\qquad
R_0=\binom{2p+3}{p+1}-(2p+3).
\tag{2}
$$

The accepted [base extraction theorem](base-extraction-rank.md) gives the whole-source lower bound $\operatorname{rank}A_z\ge R_0$ for $z\ne0$. The remaining two-critical-carrier profile requires $\operatorname{rank}A_z<66H_p/25$ by [the full channel reduction](low-overlap-carrier.md).

For every decomposable $z_0\ne0$, the rank in (1) is exactly $R_0$, regardless of its symplectic type. Indeed the raw image has dimension $\binom{2p+3}{p+1}$. If $z_0a=Dh$, every vector annihilating $z_0$ annihilates $h$, because

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
\tag{3}
$$

is the central Lefschetz isomorphism. Thus $h=z_0v$ for some $v\in W$. Conversely every $Dz_0v$ is in the raw image of $z_0$. Since $D:E_p\to E_{2p}$ is injective, the exact intersection dimension is $N-(p-1)=2p+3$, proving the assertion. In particular, the constant-rank locus used below is the whole decomposable Grassmannian, not just its closed isotropic orbit.

## The complete raw second minimum

The separate [raw wedge theorem](raw-exterior-rank-gap.md) proves that every nondecomposable $d$-form has in its $\mathrm{GL}(W)$ orbit closure the form

$$
\eta_{d-2}\wedge(ab+cd),
$$

with the displayed factors independent. Consequently, in every input degree $t$,

$$
\operatorname{rank}(z\wedge-:E_t\to E_{t+d})
\ge\binom{N-d}{t}+2\binom{N-d-2}{t-1}.
\tag{4}
$$

Its proof is self-contained and retains all components in a decomposable chart before taking the quotient and rank-four degeneration. This is a raw $\mathrm{GL}$ statement; the degeneration does not preserve the fixed $D$ and is not itself a projected-rank proof.

Combining (4) with the accepted annihilator-controlled loss gives, for every nondecomposable $z\in E_{p-1}$ with $a=\dim\operatorname{Ann}_1(z)$,

$$
\boxed{
\operatorname{rank}A_z
\ge\left(3+\frac2{p+1}\right)H_p
-\binom{3p+2-a}{p-a}.}
\tag{5}
$$

The same note proves the uniform consequence

$$
\boxed{
p\ge6,\quad a\ge p/2
\quad\Longrightarrow\quad
\operatorname{rank}A_z>\frac{66}{25}H_p.}
\tag{6}
$$

This removes a linearly growing range of common-factor dimensions. It does not classify sources with smaller vector annihilator.

## Actual first normal

Choose a nonzero decomposable $\eta\in E_{p-3}$ and vectors $a,b,c,d$ independent modulo its support. Set

$$
z_0=\eta ab,\qquad z_1=\eta cd.
$$

The actual first normal of the linear family $A_{z_0+t z_1}$ is

$$
\mathcal N_{z_0}(z_1):
\ker A_{z_0}\longrightarrow T/\operatorname{im}A_{z_0},
\qquad x\longmapsto[A_{z_1}x].
\tag{7}
$$

Both the source kernel and target quotient in (7) are those of the $D$-projected map. No arbitrary extension of a raw functional is used.

**Theorem.** In every relative position of the displayed factors and $D$,

$$
\boxed{
R_0+\operatorname{rank}\mathcal N_{z_0}(z_1)
\ge
\binom{2p+3}{p+1}
+2\binom{2p+1}{p}
-\binom{2p+5}{3}.}
\tag{8}
$$

In particular, for every even $p\ge6$,

$$
\boxed{
R_0+\operatorname{rank}\mathcal N_{z_0}(z_1)
>\frac{66}{25}H_p.}
\tag{9}
$$

**Proof.** Let $m_z:E_{p+1}\to E_{2p}$ be raw multiplication and put

$$
V_0=\operatorname{im}m_{z_0},\qquad
K_0=\ker m_{z_0},\qquad
V_1=m_{z_1}(K_0).
$$

The inclusion $K_0\subseteq\ker A_{z_0}$ means that restricting (7) to $K_0$ gives a valid lower bound for its rank.

After factoring out $\eta$, work on the $(2p+5)$-dimensional quotient by its support. Split off the four displayed vectors $a,b,c,d$, leaving a space $X$ of dimension $2p+1$. The raw kernel of wedge multiplication by $ab$ consists of input forms containing at least one of $a,b$. Multiplying such a form by $cd$ and dividing by the old $ab$ image leaves exactly the components with one of $a,b$, both $c,d$, and a degree-$p$ form on $X$. The components with both $a,b$ lie in the old image. Therefore

$$
\dim V_0=\binom{2p+3}{p+1},\qquad
\dim((V_0+V_1)/V_0)=2\binom{2p+1}{p}.
\tag{10}
$$

Every element of $V_0+V_1$ is divisible by $\eta$. If such an element equals $Dh$, each vector in the support of $\eta$ annihilates $Dh$, and (3) forces it to annihilate $h$. Hence $h$ is divisible by $\eta$, and

$$
\dim((V_0+V_1)\cap J)
\le\dim(\eta E_3)=\binom{2p+5}{3}.
\tag{11}
$$

The exact quotient dimension identity is

$$
\begin{aligned}
\operatorname{rank}A_{z_0}
&+\dim\operatorname{im}
\left[K_0\xrightarrow{A_{z_1}}T/\operatorname{im}A_{z_0}\right]\\
&=\dim\bigl((V_0+V_1+J)/J\bigr)\\
&=\dim(V_0+V_1)-\dim((V_0+V_1)\cap J).
\end{aligned}
\tag{12}
$$

Thus the old-image loss cancels exactly when the base rank and normal rank are combined. Substituting (10)--(11) into (12) proves (8).

The first two terms in (8) sum to $(3+2/(p+1))H_p$. The saved [uniform scalar bound](first-source-rank-gap.md#exclusion-from-the-actual-remaining-profile) is $\binom{2p+5}{3}<9H_p/25$ for every even $p\ge6$. Equation (9) follows. This is a parameter-uniform inequality, not a physical rank instance. $\square$

The assertion concerns the genuine first normal itself. It is stronger than merely bounding the generic rank of the pencil $z_0+t z_1$, since higher source repairs cannot change the rank of (7).

The displayed estimate does not settle $p=4$. A separate exact endpoint normal calculation would be needed there.

## A sufficient normal-cone criterion for the full gap

For clarity, the following general geometric criterion states precisely what a normal-direction classification would have to establish. It does not assume that classification.

Let $\mathcal Z=E_{p-1}$ and let

$$
Y=\operatorname{Gr}(p-1,W)\subset\mathbb P(\mathcal Z),\qquad
X_R=\{[z]:\operatorname{rank}A_z\le R\},
$$

where $R\ge R_0$ is an integer. The rank along $Y$ is constantly $R_0$, so (7) descends to a linear normal map on $N_{Y/\mathbb P(\mathcal Z)}$ at each point of $Y$.

**Criterion.** Let $B\subset\operatorname{Sp}(W)$ be a Borel subgroup. Suppose:

* Every $B$-fixed point of $X_R$ lies in $Y$.
* At every $B$-fixed point of the projectivized normal bundle $\mathbb P(N_{Y/\mathbb P(\mathcal Z)})$, represented by a nonzero normal direction $v$ at $y$, one has

    $$
    R_0+\operatorname{rank}\mathcal N_y(v)>R.
    \tag{13}
    $$

Then $X_R=Y$ set-theoretically.

**Proof.** If $X_R$ has an irreducible component not contained in $Y$, connectedness of the symplectic group makes that component invariant. Its projectivity and [the Borel fixed point theorem](https://www.cambridge.org/core/books/abs/linear-algebraic-groups-and-finite-groups-of-lie-type/borel-subgroups/AE2B10D3F4CC8ABD316952E0FEB57A9B), Theorem 6.1, give a fixed point; by the first hypothesis it meets $Y$. The nonzero normal cone of this component along its intersection with $Y$ is a closed invariant subcone of $C_YX_R\subseteq N_{Y/\mathbb P(\mathcal Z)}$. Its projectivization is nonempty and projective, so it also contains a $B$-fixed point.

At any $y\in Y$, choose an invertible $R_0$-minor of the matrix $A_y$. Local row and column elimination writes the nearby rank as $R_0$ plus the rank of the remaining Schur block. This block vanishes along $Y$, and its first normal term is exactly $\mathcal N_y$. The rank-$R$ determinantal equations imply that every direction in $C_YX_R$ satisfies

$$
\operatorname{rank}\mathcal N_y(v)\le R-R_0.
$$

Indeed the leading normal term of each required Schur minor is the corresponding minor of $\mathcal N_y$ and vanishes on the normal cone. This contradicts (13) at its $B$-fixed point. Hence no component outside $Y$ exists. $\square$

For the present Grassmannian, the only $B$-fixed base point is the highest isotropic $(p-1)$-plane. To see this directly, a $B$-stable subspace of dimension below the symplectic half-dimension cannot contain a negative-weight basis vector: the positive root operators would force all positive-weight vectors into it. Within the positive half, upper triangular stability forces the initial coordinate subspace. Nevertheless the fixed lines in its normal fiber still require a complete classification, including the quotient by the tangent space to the full Grassmannian.

Theorem (9) verifies the needed normal inequality for the two-vector replacement direction in every symplectic relative position when $p\ge6$. The other normal highest classes, their possible mixtures in equal weights, and the endpoint $p=4$ are not eliminated by this note. A pure Lefschetz source having large rank does not automatically give the needed normal rank; only the general bound $\operatorname{rank}\mathcal N_y(v)\ge\operatorname{rank}A_v-2R_0$ is immediate.

## Research boundary

The complete raw second minimum is proved, and its actual projected consequence excludes all nondecomposable sources with $\dim\operatorname{Ann}_1(z)\ge p/2$ for even $p\ge6$. The rank-four transverse direction also has the genuine all-relative first-normal gap (9).

The remaining full projected gap is a precise normal-cone or low-annihilator classification problem. No assertion that all low projected ranks are decomposable, no full two-carrier injection, and no RC conclusion is made here. All new proof text remains in the current unit; inherited notes and accepted proofs are unchanged.

## Subsequent result

The full projected gap left open here, in the research range $p=2s\ge4$, $N=3p+2$, and $D=\omega^s$, is subsequently established in [grassmannian-normal-gap.md](grassmannian-normal-gap.md). Together with the actual carrier incidence, that theorem injects the full source after each fixed two-carrier quotient. A common base open for finitely many carrier tests then gives vanishing of the coefficient-linear universal response. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the universal-response conclusion without using the new rank-gap theorem. Both new derivations await separate independent review. The argument above is unchanged; general pencil/global-section descent and universal RC remain open.
