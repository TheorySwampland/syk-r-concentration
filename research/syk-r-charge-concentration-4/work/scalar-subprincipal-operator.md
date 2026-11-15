# The actual scalar subprincipal operator changes body chain

Date: 2026-11-15. Status: the exact recoupling coefficients, stable operator expansion, and first-correction selection rule below have complete analytic derivations. The remainder is uniformly bounded at fixed scalar depth on every compact interior Casimir interval. The [eventual scalar injection theorem](scalar-eventual-injection.md) combines this input with endpoint control and the full normal argument; this operator note does not by itself claim RC or resolve bounded auxiliary spins.

The [entry](../ENTRY.md) was reread in full. The exact finite operator is [the scalar magnetic compression](scalar-magnetic-compression.md). The actual CI branching and repeated-cluster selection are retained in [the body-chain note](scalar-cluster-selection.md). This calculation addresses only the new recoupling and metric placements needed for their connection. No finite physical parameter enumeration or numerical rank certificate is used.

## Stable compact coordinate

Fix $s\ge1$, put $d=s-1$, and let $h,T$ be nonnegative integer spins in a stable range where every coupling used below is present. A sufficient condition is $T>s+1$ and $2h-T>s+1$. The asymptotic statement will hold automatically in this range once $h$ is sufficiently large at fixed $s$ and interior Casimir ratio.

Use the complete magnetic-zero carrier of the two auxiliary spins $h$ and the third spin $T$. Couple the auxiliary pair first to $J$, then to total spin $L$, and write

$$
J=T+k,\qquad -L\le k\le L.
$$

Identify the orthonormal coupled vector $|(J,T)L,0\rangle$ with an ordinary sphere harmonic $|L,k\rangle$. In the stable range, every such label is allowed for the bounded $L$ used here. Define

$$
S_z=J_{A,z}+J_{B,z},\qquad
D_z=J_{A,z}-J_{B,z}.
\tag{1}
$$

Then the exact scalar multiplier is

$$
4J_{A,z}J_{B,z}=S_z^2-D_z^2.
\tag{2}
$$

The north-pole identification of the original source with this carrier has the phase $(-1)^{J+T}=(-1)^k$. Its conjugation fixes $S_z$ and flips $D_z$ globally. The two equivalent phase conventions are absorbed by a rotation of the ordinary body coordinates through $\pi$ about the $Z$ axis. Fix the convention in which the leading term of $D_z$ below is $RX$, with the associated $L_x$ transformed in the same way.

Let $X,Y,Z$ denote ordinary sphere coordinate multiplication and $L_x,L_y,L_z$ its Hermitian angular momentum, so $L_z|L,k\rangle=k|L,k\rangle$. The complete scalar source keeps $L\le d$, $L\equiv d\pmod2$, and auxiliary antisymmetry keeps $J$ odd. Thus the weight parity is $k\equiv1-T\pmod2$. On homogeneous degree $d$, reflection $Z\mapsto-Z$ has the fixed eigenvalue

$$
\boxed{(-1)^{d+k}=(-1)^{s-T}.}
\tag{3}
$$

This is the same reflection used in the path-cluster selection; the parity is not discarded during the coordinate identification.

## Exact finite recoupling coefficient

The operator $S_z$ preserves $J$ and changes $L$ by one. The standard magnetic-zero vector coefficient gives

$$
\boxed{
|\langle J;L+1,0|S_z|J;L,0\rangle|^2
=\frac{[(J+T+1)^2-(L+1)^2][(L+1)^2-(J-T)^2]}
{4(2L+1)(2L+3)}.}
\tag{4}
$$

Choose these adjacent coefficients positive. This agrees with the usual positive coefficients of $Z$ on sphere harmonics.

The operator $D_z$ changes $J$ by one and, at total magnetic zero, changes $L$ by one. For its $J'=J+1$ transitions the complete nonzero coefficient squares are

$$
\boxed{
\begin{aligned}
|D_{++}|^2={}&
\frac{[4h(h+1)+1-(J+1)^2]
(J+T+L+3)(J+T+L+2)}
{4(2J+3)(2J+1)(2L+3)(2L+1)}\\
&\qquad\times(J-T+L+2)(J-T+L+1),\\[2mm]
|D_{+-}|^2={}&
\frac{[4h(h+1)+1-(J+1)^2]
(J+T-L+2)(J+T-L+1)}
{4(2J+3)(2J+1)(2L+1)(2L-1)}\\
&\qquad\times(T-J+L)(T-J+L-1).
\end{aligned}}
\tag{5}
$$

Here $++$ means $(J,L)\to(J+1,L+1)$ and $+-$ means $(J,L)\to(J+1,L-1)$. A target with a negative spin is absent. The $J-1$ coefficients are fixed by self-adjointness.

Both formulas follow from a single-term Racah sum. The reduced auxiliary vector weight is

$$
|\langle J+1\Vert\mathbf D\Vert J\rangle|^2
=[(2h+1)^2-(J+1)^2](J+1).
$$

The needed $6j$ symbol is $\{J+1,L',T;L,J,1\}$. For $L'=L+1$, its square is

$$
\frac{(J+T+L+3)(J+T+L+2)(J-T+L+2)(J-T+L+1)}
{(2J+3)(2J+2)(2J+1)(2L+3)(2L+2)(2L+1)}.
$$

The magnetic-zero vector coefficient supplies $(L+1)$ after the reduced recoupling factor is included. Cancelling $2J+2=2(J+1)$ and $2L+2=2(L+1)$ gives the first denominator in (5). The $L'=L-1$ calculation gives the second formula in exactly the same way.

The relative signs are fixed, rather than inferred from the squares. The unique Racah summation index is $J+L+T+2$ for $++$ and $J+L+T$ for $+-$. In both cases its sign cancels the reduced Wigner–Eckart phase. The magnetic-zero Clebsch–Gordan factor is positive for $L\to L+1$ and negative for $L\to L-1$. Thus

$$
\boxed{D_{++}>0,\qquad D_{+-}<0}
\tag{6}
$$

in this convention. These are exactly the relative signs of one fixed Cartesian coordinate $X$; no label-dependent correction to the body metric is introduced.

## Uniform first correction

Put

$$
H=h(h+1),\qquad t=T(T+1),\qquad
\tau=T+\tfrac12,\qquad R^2=4H+1-\tau^2.
\tag{7}
$$

Fix $0<\eta<2$ and restrict $t/H$ to $[\eta,4-\eta]$. At fixed $s$, both $R$ and $\tau$ are comparable to $\sqrt H$ for large $h$. All the bounded-spin matrix coefficients below then admit uniform Taylor remainders.

Substituting $J=T+k$ in (4) gives directly

$$
\boxed{S_z=(\tau+\tfrac12L_z)Z+O_{s,\eta}(\tau^{-1}).}
\tag{8}
$$

For the first formula in (5), the ratio of its two large factors to its $J$ denominator has square root

$$
1+\frac{2L-2k+1}{4\tau}+O_{s,\eta}(\tau^{-2}),
$$

whereas the second has

$$
1-\frac{2L+2k+1}{4\tau}+O_{s,\eta}(\tau^{-2}).
$$

Their common auxiliary factor is

$$
\sqrt{R^2-2\tau(k+\tfrac12)-(k+\tfrac12)^2}
=R-\frac{\tau(2k+1)}{2R}+O_{s,\eta}(\tau^{-1}).
$$

The remaining factors and signs in (5)–(6) are exactly the coordinate coefficients of $X$. For example the correction multiplying its $++$ coefficient is $R(2L-2k+1)/(4\tau)-\tau(2k+1)/(2R)$, and for $+-$ it is $-R(2L+2k+1)/(4\tau)-\tau(2k+1)/(2R)$.

Writing $\mathcal L^2$ for the ordinary body Casimir, these two cases and self-adjointness give the full operator expression

$$
\begin{aligned}
D_z={}&RX+
\frac{R}{4\tau}\left([L_z,[\mathcal L^2,X]]-\{L_z,X\}\right)
-\frac{\tau}{2R}\{L_z,X\}
+O_{s,\eta}(\tau^{-1}).
\end{aligned}
\tag{9}
$$

The ordinary angular identity

$$
[L_z,[\mathcal L^2,X]]-\{L_z,X\}=-\{Z,L_x\}
$$

therefore yields

$$
\boxed{D_z=RX-
\frac{R}{4\tau}\{Z,L_x\}
-\frac{\tau}{2R}\{X,L_z\}
+O_{s,\eta}(\tau^{-1}).}
\tag{10}
$$

This identity includes both directions of every adjacent coupling. The angular identity itself follows from $[\mathcal L^2,X]=2X+2i(YL_z-ZL_y)$ and the vector commutators; the ordering in (9) is essential.

The remainders in (8)–(10) are operator-norm bounds on every fixed finite collection of $L\le s+1$. They follow directly from the displayed rational coefficient formulas: for large $\tau$, all their expansion arguments are $O_{s,\eta}(\tau^{-1})$, and the denominators are bounded away from zero after division by their leading powers of $\tau$. The elementary square-root remainder is $O(x^2)$ uniformly for $|x|\le1/2$. A finite row-degree bound then converts the entry bounds into the stated operator norm. No parameter sampling is involved.

## The actual scalar subprincipal operator

Let $P$ project onto the complete scalar source labels $L\le d$, $L\equiv d\pmod2$, with the parity (3). Products of the operators in (8) and (10) require only one intermediate level beyond the source; those levels are included in the uniform bounds above. Using (2), and retaining the full final projection, gives

$$
\boxed{
\mathsf K_{h,T}
=P\left[Hq_{t/H}+K_1(h,T)\right]P
+O_{s,\eta}(1),
\qquad q_u=uZ^2-(4-u)X^2,}
\tag{11}
$$

where

$$
\boxed{
K_1(h,T)=
\frac\tau2\{Z^2+2X^2,L_z\}
+\frac{R^2}{2\tau}\{XZ,L_x\}.}
\tag{12}
$$

For the simplification, $[X,L_x]=0$ gives $\{X,\{Z,L_x\}\}=2\{XZ,L_x\}$, while $[X,[X,L_z]]=0$ gives $\{X,\{X,L_z\}\}=2\{X^2,L_z\}$. Also $\tau^2=t+1/4$ and $R^2=4H-t+3/4$, so replacing the leading $\tau^2Z^2-R^2X^2$ by $Hq_{t/H}$ changes it only by the bounded multiplier $Z^2/4-3X^2/4$. The squares of the first corrections and products with the $O(\tau^{-1})$ errors are uniformly bounded. This proves the complete remainder in (11).

Equation (11) is the expansion of the actual magnetic compression, not an independent quadratic pencil substituted for it. The scalar Frobenius normalization common to the full block is omitted on both sides, as in the magnetic-compression note.

## Actual critical metric and chain selection

Return to the homogeneous scalar body and set $a=X+iZ$, $b=X-iZ$, so $A=ab=X^2+Z^2$. Its critical multiplication $A:(A_s)_{s-1}\to(A_s)_{s+1}$ is an isomorphism, and

$$
\boxed{B_A(f,g)=\operatorname{Frob}_{A_s}(A\bar f g)>0
\quad(f=g\ne0).}
\tag{13}
$$

Indeed this is the Gaussian integral with positive weight $X^2+Z^2$, whose zero set has measure zero. This is the actual critical pairing. It is not an independently chosen positive metric on the matched kernel.

The exact scalar long-root decomposition is $\bigoplus_{m=0}^s\operatorname{CI}(m,m)$, with critical CI degree $m-1$. Its distinct summands are orthogonal for $B_A$. To check this, the two long-root Casimirs are Frobenius self-transpose and commute with $a,b$, hence with $A$. Distinct $m$ have distinct Casimir eigenvalues. Complex conjugation interchanges the two null coordinates and their Casimirs, but both eigenvalues agree on each $(m,m)$ summand, so the same orthogonality holds for the Hermitian form (13).

Consequently the $A$-normalized principal term is the direct sum of the actual self-adjoint path blocks

$$
\boxed{A^{-1}q_u\big|_{\operatorname{CI}(m,m)_{m-1}}
=(u-2)I_m-J_m,}
\tag{14}
$$

where $J_m$ has unit adjacent entries. The inverse is the inverse of the complete graded map $A$, not localization at a polynomial.

The operators $X,Z$ are linear combinations of the two long-root raising operators and preserve $m$. The flavor generators $L_x,L_z$ are transverse to their common $Y$ axis and belong to the $(1,1)$ complement of the two long-root $\mathfrak{sl}_2$ factors. The exact tensor selection in [the chain-selection note](scalar-cluster-selection.md) therefore gives

$$
\boxed{P_{m'}A^{-1}K_1(h,T)P_m=0
\quad\text{unless }m'=m\pm1.}
\tag{15}
$$

In particular the diagonal chain block is zero. The normalization by $A^{-1}$ preserves this statement because $A$ is block diagonal in $m$. It also preserves self-adjointness in the actual metric $B_A$, since $K_1$ is self-adjoint before that normalization.

In either fixed reflection sector, equal path eigenvalues occur only in chain lengths differing by at least three. Thus, for the complete repeated classical cluster projection $P_u$,

$$
\boxed{P_uA^{-1}K_1(h,T)P_u=0.}
\tag{16}
$$

This vanishing holds for every coefficient value in the stable interior regime and on the whole repeated eigenspace. It does not require simple classical roots and does not omit a body-source correction.

## Scope of the operator result

Equations (11), (13)–(16) establish the actual bounded-remainder operator and the vanishing repeated-cluster first correction needed by a Hermitian Schur localization argument. The coefficients of the first correction depend on the actual $h,T$ through $\tau$ and $R$; their chain selection is uniform and does not require treating them as independent parameters.

A complete eventual scalar theorem must additionally exclude spectral-edge and unstable boundary ranges, apply the cluster estimate to every actual kernel spin, and combine the resulting gap with full self-normal nondegeneracy and the quadrupole theorem. Those implications are separate from the analytic placement calculation recorded here. The invariant body $s=h+1$ is not included by the fixed-depth stable statement, and no universal RC conclusion is asserted.
