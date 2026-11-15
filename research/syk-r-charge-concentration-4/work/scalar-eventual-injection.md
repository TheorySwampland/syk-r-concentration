# Generic scalar injection at every fixed depth and sufficiently large auxiliary spin

Date: 2026-11-15. Status: the actual Casimir localization, eventual kernel-spin gap, and fixed-depth generic injection theorem below have complete uniform derivations, pending independent review. The later [all-body polynomial threshold](body-polynomial-threshold.md) gives the explicit sufficient scalar range $h\ge2^{48}(s+1)^{17}$ and its positive-label extension. The complementary growing-depth region and full RC remain unresolved.

The [entry](../ENTRY.md) was reread in full. The new finite-spin ingredient is the [actual subprincipal operator](scalar-subprincipal-operator.md), obtained by exact recoupling before taking an asymptotic expansion. The [magnetic compression](scalar-magnetic-compression.md) retains the complete scalar source and every representation boundary. The [coherent spin window](body-coherent-spin-floor.md) excludes endpoint branches at fixed body, and the [scalar self-normal theorem](scalar-normal-positive-range.md) retains the actual source-image restriction. No physical parameter enumeration or numerical rank certificate is used.

## Statement

Fix an integer $s\ge1$. There is an integer $h_0(s)\ge\max(s,2)$ such that, for every integer $h\ge h_0(s)$, a generic relative coefficient recombination of the irreducible spin-$h$ net induces an isomorphism

$$
\boxed{\Lambda^2\Omega_g:
\Lambda^2R_h\otimes(M_{s,0})_{s-1}
\longrightarrow\Lambda^2R_h^*\otimes(M_{s,0})_{s+1}.}
\tag{1}
$$

Thus the same isomorphism holds on a nonempty open of the full actual ternary-net coefficient space. In the physical decomposition it tensors with the entire factor $V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s})$.

There is also a precise statement about the matched point. Put $H=h(h+1)$ and

$$
\Lambda_s=
\left\{2+2\cos\frac{k\pi}{m+1}:
1\le m\le s,\ 1\le k\le m\right\},
\tag{2}
$$

where repeated values are retained as eigenspaces when needed but are identified when taking distances between distinct clusters. There are constants $C_s$ and $h_1(s)$ such that every matched scalar kernel spin satisfies

$$
\boxed{\left|T(T+1)-\lambda H\right|\le C_s
\quad\text{for some }\lambda\in\Lambda_s,
\qquad h\ge h_1(s).}
\tag{3}
$$

The constants depend on the complete fixed body $M_{s,0}$, not on $h$ or $T$. In particular, for every sufficiently large $h$ at that depth, distinct matched kernel spins differ by more than two. Repeated values in (2) are included in the proof of (3); they are not assumed simple.

## Stable multiplicity space and actual finite-spin expansion

Write $d=s-1$. The accepted scalar body is $A_s=\operatorname{apolar}(Q^s)$, $Q=X^2+Y^2+Z^2$, with complete critical source $S_d$. Its middle and target quotients are unchanged. The exact magnetic carrier is

$$
\left(\Lambda^2R_h\otimes R_T\right)_{M=0},
$$

cut off to total body spins $L\le d$ with $L\equiv d\pmod2$. Couple the auxiliary pair first to $J=T+k$. In the stable range where every $|k|\le L\le d+2$ is physically present, recoupling identifies this finite grid with ordinary body harmonics $|L,k\rangle$. Auxiliary antisymmetry is exactly $J$ odd, or $k\equiv1-T\pmod2$. On homogeneous degree $d$, this is the $Z$-reflection sector of parity $s+T$.

Let $P$ denote projection to that critical parity sector in $S_d$. Put

$$
t=T(T+1),\qquad
\tau=T+\tfrac12,\qquad
R^2=4H+1-\tau^2,\qquad u=t/H.
$$

The stable range and $R>0$ hold for all sufficiently large actual kernel spins by the compact interior window stated below. The source identification is unitary for the sphere metric; no parameter-dependent change to an arbitrary matrix is made.

In the exact carrier, write $S_z=J_{A,z}+J_{B,z}$ and $D_z=J_{A,z}-J_{B,z}$. Their product relation is literal:

$$
4J_{A,z}J_{B,z}=S_z^2-D_z^2.
$$

The recoupling calculation gives, on the complete finite angular grid needed to form the product,

$$
\begin{aligned}
S_z&=\tau Z+\tfrac12L_zZ+O_{s,\delta}(\tau^{-1}),\\
D_z&=RX-\frac R{4\tau}\{Z,L_x\}
-\frac\tau{2R}\{X,L_z\}+O_{s,\delta}(\tau^{-1}),
\end{aligned}
\tag{4}
$$

uniformly for $\delta\le u\le4-\delta$. Here $X,Z$ are literal body-coordinate multiplication on the sphere, $L_x,L_z$ are ordinary body angular momenta, and braces denote the ordered anticommutator. A harmless simultaneous sign change of $X,L_x,D_z$ leaves the product unchanged. The companion note derives every coefficient from exact one-term Racah formulas, including the relative signs; (4) is not a semiclassical ansatz.

Squaring (4) on the critical space gives the actual Hermitian matrix

$$
\boxed{\mathsf K_{h,T}
=P\left[Hq_u+K_1(h,T)\right]P+O_{s,\delta}(1),}
\tag{5}
$$

where

$$
q_u=uZ^2-(4-u)X^2,
$$

$$
\boxed{K_1(h,T)=
\frac\tau2\{Z^2+2X^2,L_z\}
+\frac{R^2}{2\tau}\{XZ,L_x\}.}
\tag{6}
$$

The two leading coefficients differ from $t$ and $4H-t$ only by constants, absorbed in the bounded remainder. Every displayed term of order $\sqrt H$ has exactly one transverse flavor generator. All maps are still the original body multiplication or angular action before the source-target identification.

For fixed $s$ and $\delta>0$, the remainder claim is an ordinary finite-dimensional uniform Taylor estimate. Only the finite indices $L\le s+1$, $|k|\le L$ enter the exact coefficients. Their denominators stay away from zero in the stable/interior range, and $R/\tau$ stays in a compact positive interval. The square-root expansions therefore have uniformly bounded second derivatives there. The first-factor errors are $O(\tau^{-1})$ while their leading norms are $O(\tau)$, giving the $O(1)$ error in (5). This does not require forming a growing physical matrix.

## The fixed positive normalization and complete body branch

The source-to-target map

$$
A=m_{X^2+Z^2}:S_d\longrightarrow(A_s)_{d+2}
\tag{7}
$$

is an isomorphism. Its complete Hermitian pairing is positive:

$$
\langle f,g\rangle_A
\propto\int_{S^2}(X^2+Z^2)\overline{f(n)}g(n)\,d\sigma(n).
\tag{8}
$$

The zero set of the weight has measure zero, so (8) is positive definite on the full finite source. It is independent of $h,T$. In sphere-source coordinates, $A$ means its positive Riesz matrix; using $A^{-1/2}\mathsf K_{h,T}A^{-1/2}$ is a fixed Hermitian congruence.

Put $a=X+iZ$, $b=X-iZ$, so $ab=X^2+Z^2$. The complete actual scalar body restriction to the two commuting long-root $\mathfrak{sl}_2$ factors is

$$
M_{s,0}=\bigoplus_{m=0}^{s}\operatorname{CI}(m,m),
\qquad \operatorname{CI}(m,m)=\mathbb C[a,b]/(a^{m+1},b^{m+1}),
\tag{9}
$$

with the retained grading shifts. The full critical component of branch $m$ is CI degree $m-1$, of dimension $m$; branch zero has no critical source.

These branches are genuinely orthogonal for (8). The two long-root Casimirs are self-transpose for the physical Frobenius pairing: their raising and lowering operators are self-transpose and their Cartan operators are skew-transpose. Distinct $m$ have different Casimir eigenvalues, so complementary-degree Frobenius pairings between distinct branches vanish. Multiplication by $A=ab$ preserves each branch. Complex conjugation exchanges the two long-root factors and hence preserves every balanced branch $(m,m)$. This proves Hermitian orthogonality in (8), rather than assuming that an arbitrary algebraic branching is orthogonal for the sphere metric.

On branch $m$, the normalized leading map is exactly

$$
A^{-1}m_{q_u}=(u-2)I-S_m-S_m^t,
\tag{10}
$$

where $S_m$ is the length-$m$ nilpotent shift. In the basis $a^ib^{m-1-i}$ times the actual branch generator, multiplication by $a^2$ followed by $A^{-1}$ raises $i$ by one and multiplication by $b^2$ lowers it by one, with both true zero boundaries. Those basis vectors have equal positive Hermitian norm for (8): conjugation exchanges $a,b$, and all off-diagonal products exceed one of the two CI truncation bounds. Thus (10) is an actual Hermitian path block after one common normalization.

Its simple eigenvalues are (2). Reflection $Z\mapsto-Z$ exchanges $a,b$ and preserves every branch; it restricts these same blocks to the required parity sectors. This recovers the exact [Chebyshev factorization](scalar-classical-cluster.md) without losing the positive source metric.

## Why the complete first cluster correction vanishes

The flavor rotations $L_x,L_z$ are in the four-dimensional $\operatorname{Sym}^1\mathbb C^2\otimes\operatorname{Sym}^1\mathbb C^2$ complement of the two long-root $\mathfrak{sl}_2$ factors. On the balanced scalar restriction (9), tensor selection gives only $m\mapsto m+1$ or $m\mapsto m-1$. There is no diagonal branch component. This is the exact [branch-selection theorem](scalar-cluster-selection.md), not a statement about independent matrix entries.

Every coordinate $X,Z$ is a linear combination of the two long-root raising operators $a,b$ and preserves the branch label. Therefore the complete operator (6), including both anticommutator orders, changes $m$ only by one. Multiplication by $A^{-1}$ also preserves the label. After the fixed positive normalization, the same selection rule holds.

If two path eigenvalues in different branches are equal, then their angles reduce to one fraction $k/(m+1)=r/n$ with $n\ge2$. Their distinct lengths differ by a nonzero multiple of $n$, hence by at least two. Each individual path eigenvalue is simple. Consequently, for the full spectral projector $P_\lambda$ of a repeated leading eigenvalue, the entire first correction satisfies

$$
\boxed{P_\lambda B_1(u)P_\lambda=0.}
\tag{11}
$$

This includes all repeated copies, before or after reflection-parity restriction. The same-parity separation of at least three from the earlier comparison note is stronger than required for the now proved one-step band.

More explicitly, (5)–(8) have the fixed Hermitian form

$$
\boxed{\widetilde{\mathsf K}_{h,T}
=H(uI-J_s)+\sqrt H\,B_1(u)+E_{h,T},
\qquad \|E_{h,T}\|\le E_{s,\delta},}
\tag{12}
$$

on the appropriate parity sector. Here $J_s$ is the direct sum of the Hermitian path matrices $2I+S_m+S_m^t$, and $B_1(u)$ is the fixed normalized form of

$$
\frac{\sqrt u}{2}\{Z^2+2X^2,L_z\}
+\frac{4-u}{2\sqrt u}\{XZ,L_x\}.
$$

It is uniformly bounded on the compact interval. Equation (11) holds for every $u$ in that interval. Terms introduced by replacing $\tau$ and $R^2/\tau$ with their displayed $\sqrt H$ limits are bounded and are included in $E_{h,T}$.

## Hermitian Schur localization

The [coherent kernel-spin window](body-coherent-spin-floor.md) supplies, at each fixed scalar body, a number $\delta_s>0$ such that all actual matched kernel spins obey

$$
\delta_s\le t/H\le4-\delta_s
\tag{13}
$$

for every sufficiently large $h$. It also makes the full finite grid in (4) stable: $T$ and $2h-T$ eventually exceed $s+2$. Thus (12) applies to every kernel constituent, including any branch that would otherwise approach a representation endpoint.

Fix that interval and let $M_s$ bound $\|B_1(u)\|$, while $E_s$ bounds the remainder in (12). Let $g_s>0$ be the minimum of one and the separation between distinct elements of (2), with $g_s=1$ if there is only one element. Both parity sectors are included in these constants.

After dividing (12) by $H$, a nonzero kernel forces

$$
\operatorname{dist}(u,\operatorname{spec}J_s)
\le M_sH^{-1/2}+E_sH^{-1}.
$$

For large $H$, choose the unique nearest cluster $\lambda$, with distance at most $g_s/4$, and write $P=P_\lambda$, $Q=1-P$. The complete $Q$ block is invertible with inverse norm at most $2/g_s$. No branch inside the repeated $P$ eigenspace is removed at this step.

The exact Schur complement on $P$ is

$$
(u-\lambda)P+H^{-1}PE_{h,T}P
-P\mathcal R Q\,[Q(uI-J_s+\mathcal R)Q]^{-1}Q\mathcal R P,
$$

where $\mathcal R=H^{-1/2}B_1(u)+H^{-1}E_{h,T}$. Its potential order-$H^{-1/2}$ diagonal term is zero by (11). The remaining correction has norm at most

$$
\frac1H\left[E_s+\frac2{g_s}(M_s+E_s)^2\right]
\qquad(H\ge1).
$$

A nonzero kernel vector has nonzero $P$ component because the $Q$ block is invertible. It follows that

$$
|u-\lambda|\le C_s/H,
\qquad C_s=\max\left\{1,E_s+\frac2{g_s}(M_s+E_s)^2\right\},
$$

which is exactly (3). This proof uses a fixed positive metric and the full repeated-cluster compression; it does not infer localization from a nonsymmetric nilpotent-leading matrix or from convergence of determinant coefficients alone.

## Integral spin gap and actual generic injection

The set (2) is finite, lies strictly between zero and four, and has positive separation between distinct values. Two different integer spins near the same cluster have Casimir difference at least $2\min(T,T')+2$, which tends to infinity uniformly by (13). They cannot both satisfy (3) for large $h$. For different clusters, their Casimir difference is at least $g_sH-2C_s$. A spin difference at most two gives a Casimir difference only of order $\sqrt H$, again impossible for large $h$. Thus

$$
\boxed{|T-T'|>2\quad\text{for all distinct matched kernel spins at fixed }s
\text{ and sufficiently large }h.}
\tag{14}
$$

The quantitative cluster inequalities in the comparison note give explicit sufficient choices once the finite operator constants above are bounded. Existence of such a choice for each fixed $s$ follows directly from these powers of $H$.

The same interior window makes $T>3$ and

$$
T(T+1)>s(2h-s+1)
$$

for every matched kernel spin when $h$ is sufficiently large. The exact scalar self-normal theorem therefore makes each full spin-$T$ multiplicity form nondegenerate. A spin-two deformation has no block between the distinct spins in (14). On each spin, its full normal is the standard quadrupole tensor multiplied by that nondegenerate multiplicity form.

The [quadrupole repair theorem](quadrupole-repair.md) supplies an invertible tensor for each $T\ne3$. Finitely many nonempty opens in the common five-dimensional relative direction space intersect. One actual relative direction therefore repairs the entire matched kernel, with every multiplicity retained. Cancelling the matched invertible complement gives a Schur determinant whose first nonzero coefficient is that full normal determinant. Hence the determinant of the actual square channel map is not identically zero along the corresponding relative line. This proves (1) and transfers its witness to a nonempty open of the full actual-net space.

## Scope

The theorem gives one genuinely uniform statement for arbitrary fixed scalar depth, with a threshold depending only on that body. It does not assert a threshold independent of $s$ and does not cover the regime where $s$ grows comparably to $h$ without further estimates. The invariant scalar channel $s=h+1$ stays outside the first-factor and body hypotheses. Positive body labels require their own actual recoupling and normalization argument; the scalar expansion cannot be transferred to them merely from a matching character.

The remaining physical raw kernel, eta incidence, later corrected compounds, and all-dimension propagation are not removed by this fixed-depth scalar theorem. Its completed gain is the actual repeated-cluster localization and resulting whole-channel scalar injection, rather than another assumed gap criterion.
