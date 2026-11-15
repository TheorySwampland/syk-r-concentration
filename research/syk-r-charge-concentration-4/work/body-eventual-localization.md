# Actual body Casimir localization and eventual compound injection

Date: 2026-11-15. Status: the complete positive-label recoupling placement, bounded Casimir localization, and eventual full-channel injection below have uniform derivations, pending independent review. The subsequent [polynomial threshold theorem](body-polynomial-threshold.md) makes the sufficient range explicit as $h\ge2^{48}(s+c+1)^{17}$. This note retains the complete fixed-body assembly; neither statement settles full RC.

The [entry](../ENTRY.md) was reread in full. The new input is the [universal vector recoupling](body-vector-subprincipal.md), including the generator-dependent diagonal transition that vanishes for a scalar body. The [complete classical body spectrum](body-classical-balanced-spectrum.md) retains every unbalanced branch, and the [coherent body window](body-coherent-spin-floor.md) supplies endpoint control. The independently completed [eventual one-site sign theorem](higher-label-eventual-sign.md) supplies the full reduced-normal sign at every positive label. No finite physical parameter enumeration or numerical rank certificate is used.

## Statement

Fix integers $s\ge0$, $c\ge1$, and put $m=s+c$. There are constants $C_{s,c}$ and $h_0(s,c)$ such that every total spin $T$ in the actual matched ordinary-compound kernel on $M_{s,2c}$ satisfies

$$
\boxed{
\left|T(T+1)-\lambda h(h+1)\right|\le C_{s,c}
\quad\text{for some }\lambda\in\Lambda_{s,c},
\qquad h\ge h_0(s,c),
}
\tag{1}
$$

where the complete root set is

$$
\Lambda_{s,c}=
\left\{2+2\cos\frac{k\pi}{\mu+1}:
c\le\mu\le s+c,\quad1\le k\le\mu\right\}.
\tag{2}
$$

Repeated values in (2) are retained as full eigenspaces in the proof. In particular, at each fixed $(s,c)$, distinct matched kernel spins differ by more than two for every sufficiently large $h$.

For every same fixed pair $(s,c)$, there is consequently an integer

$$
h_1(s,c)\ge\max\{2,s+2c,18m(m+1)-1\}
$$

such that a generic actual ternary net induces the full isomorphism

$$
\boxed{
\Lambda^2\Omega:
\Lambda^2R_h\otimes(M_{s,2c})_{m-1}
\xrightarrow{\ \sim\ }
\Lambda^2R_h^*\otimes(M_{s,2c})_{m+1},
\qquad h\ge h_1(s,c).
}
\tag{3}
$$

A relative coefficient recombination of the irreducible spin-$h$ net already supplies the witness in (3). The entire physical multiplicity $V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s-2c},1^{2c})$ is retained. Depth zero is already covered by the separate all-label theorem; the new conclusion includes every arbitrary fixed positive depth and label.

## Exact placement of the full graded body

Let $B_r=(M_{s,2c})_r$ be the actual graded module. Its multiplication operators $X,Y,Z:B_r\to B_{r+1}$ commute, and its total body angular momenta $L_i$ satisfy

$$
[L_i,x_j]=i\epsilon_{ijk}x_k,
\qquad (x_1,x_2,x_3)=(X,Y,Z).
\tag{4}
$$

These are the operators on the complete Cartan quotient. The total $L_i$ include the spin-$c$ generator action as well as the polynomial action. Choose any fixed positive compact-invariant inner product on each finite $B_r$ for norm estimates and decompose

$$
B_r=\bigoplus_L R_L\otimes E_{r,L}.
\tag{5}
$$

Every multiplicity space $E_{r,L}$ remains present. No positivity of the physical Frobenius form is assumed.

Work first on the full two-auxiliary tensor product $R_h\otimes R_h$. Couple it to auxiliary spin $J$, and then couple $R_J\otimes R_L$ to total spin $T$. Put $J=T+k$. In a stable range containing every body spin in $B_{m-1},B_m,B_{m+1}$, the inequalities $|J-L|\le T\le J+L$ are exactly $-L\le k\le L$. Thus the complete spin-$T$ multiplicity space in $R_h\otimes R_h\otimes B_r$ has a unitary identification

$$
U_{r,h,T}:B_r\xrightarrow{\ \sim\ }
\operatorname{Hom}_{\mathrm{SO}_3}
\left(R_T,R_h\otimes R_h\otimes B_r\right),
\tag{6}
$$

with the body weight vector $|L,k,\alpha\rangle$ sent to the coupled vector with $J=T+k$ and the phase specified in the vector-recoupling note. The same phase rule is used in every degree. Consequently the transformations in (6) telescope exactly when two graded maps are composed.

The free presentation bounds every body spin in these three degrees by $s+2c+1$. Passage to the actual quotient can only reduce that bound. It is therefore enough to take $T>s+2c+1$ and $2h-T>s+2c+1$ for (6). The endpoint theorem below ensures these inequalities for every actual kernel constituent once $h$ is large at fixed body.

Auxiliary antisymmetry is retained exactly: exchange on $R_J\subset R_h\otimes R_h$ has eigenvalue $(-1)^J$, since $h$ is integral. Hence the ordinary antisymmetric source and target correspond in (6) to

$$
\boxed{k\equiv1-T\pmod2.}
\tag{7}
$$

The full tensor carrier is used only to compose intermediate factors. In particular the auxiliary-difference factor changes the exchange parity once; its intermediate symmetric auxiliary states must be retained. Formula (7) is imposed on the actual source and target, not between those factors.

## The generator-dependent first correction

Write

$$
\mathbf S=\mathbf J_A+\mathbf J_B,
\qquad \mathbf D=\mathbf J_A-\mathbf J_B,
\qquad H=h(h+1),\quad t=T(T+1),
$$

$$
\tau=T+\tfrac12,\qquad
R^2=4H+1-\tau^2,\qquad u=t/H.
\tag{8}
$$

Let $\mathsf S_r$ and $\mathsf D_r$ be the actual contractions $\mathbf S\cdot\mathbf x$ and $\mathbf D\cdot\mathbf x$, transported by (6) from $B_r$ to $B_{r+1}$. Define the full degree-one scalar operator

$$
\boxed{C=\mathbf L\cdot\mathbf x
=XL_x+YL_y+ZL_z.}
\tag{9}
$$

Each same-index coordinate commutes with its angular momentum, so the order in (9) is immaterial. Also $[C,x_i]=0$ by (4) and the commutativity of the coordinates. The generator spin is essential here: $C$ vanishes on a scalar orbital module, but it need not vanish on $M_{s,2c}$.

The universal vector calculation gives, on every retained degree and multiplicity,

$$
\boxed{
\begin{aligned}
\mathsf S&=-\tau Z-\tfrac12L_zZ-\tfrac12C
+O_{s,c,\delta}(\tau^{-1}),\\
\mathsf D&=RX-\frac R{4\tau}\{Z,L_x\}
-\frac\tau{2R}\{X,L_z\}
+O_{s,c,\delta}(\tau^{-1}),
\end{aligned}}
\tag{10}
$$

uniformly for $\delta\le u\le4-\delta$. The derivation treats all three rank-one body transitions $L'=L-1,L,L+1$. The middle transition is absent in the scalar orbital calculation. It contributes the $C/2$ term in $\mathsf S$ and confirms the same $\mathsf D$ expression on the previously missing transition. Reduced body matrix elements multiply these universal coefficients, so (10) is valid separately for every matrix entry between the full multiplicity spaces in (5).

Because the auxiliary operators commute with body multiplication, the literal compound identity is

$$
4(\mathbf J_A\cdot\mathbf x)(\mathbf J_B\cdot\mathbf x)
=(\mathbf S\cdot\mathbf x)^2-(\mathbf D\cdot\mathbf x)^2.
\tag{11}
$$

The two factors in each square pass through the complete $B_m$, and their transports in (6) cancel at that middle degree. This proves that squaring (10) computes the actual quadratic map, including its target normalization; it is not an operation on a free polynomial surrogate.

On $B_{m-1}\to B_{m+1}$, (10)–(11) yield

$$
\boxed{
\mathsf K_{h,T}
=H m_{q_u}+K_1(h,T)+O_{s,c,\delta}(1),
\qquad q_u=uZ^2-(4-u)X^2,
}
\tag{12}
$$

where

$$
\boxed{
K_1(h,T)=
\frac\tau2\{Z^2+2X^2,L_z\}
+\frac{R^2}{2\tau}\{XZ,L_x\}
+\frac\tau2\{Z,C\}.
}
\tag{13}
$$

All anticommutators in (10) and (13) have their graded source and target meanings. The added final term is the complete first correction due to the positive generator label. It cannot be dropped before squaring.

The uniform remainder follows from exact finite recoupling coefficients. At fixed body, only finitely many bounded $L,L',k$ enter, while $R$ and $\tau$ are both comparable to $\sqrt H$ on the stated interval. The vector errors are $O(\tau^{-1})$ and the leading vector norms are $O(\tau)$, so the product error is $O(1)$. The fixed reduced multiplication matrices and every Cartan quotient map are already part of the constants; there is no parameter-dependent quotient solve.

## Why the full correction has one complement factor

Use the actual long-root coordinates $a=X+iZ$, $b=X-iZ$. The two raising operators $a,b$ and the flavor rotation $L_y$ lie in the commuting long-root subalgebra. The third multiplier $Y$ and transverse rotations $L_x,L_z$ lie in its four-dimensional $\operatorname{Sym}^1\mathbb C^2\otimes\operatorname{Sym}^1\mathbb C^2$ complement.

Every term of the first two anticommutators in (13) therefore has exactly one complement factor. The same is true for the new term: $XL_x$, $YL_y$, and $ZL_z$ each have exactly one complement factor, and the extra $Z$ preserves branch labels. This is an operator statement in the actual body representation, including the generator action in $L_i$.

The complete branching is

$$
B=\bigoplus_{\mu=c}^{s+c}\ \bigoplus_{j=-c}^{c}
\operatorname{CI}_{\mu,j},
\qquad
\operatorname{CI}_{\mu,j}
=\mathbb C[a,b]/(a^{\mu+j+1},b^{\mu-j+1}),
\tag{14}
$$

with the retained grading shift $m-\mu$. The critical and target degrees in each branch are $\mu-1$ and $\mu+1$. A complement factor changes $(\mu,j)$ only to $(\mu\pm1,j)$ or $(\mu,j\pm1)$. In particular it has no same-branch balanced block and connects two balanced branches only when their path lengths differ by one.

Let $A:B_{m-1}\to B_{m+1}$ be the fixed actual branchwise isomorphism that is multiplication by $a^2$ when $j>0$, by $ab$ when $j=0$, and by $b^2$ when $j<0$. Its inverse preserves branch indices. It is used to identify the entire target with the source, including all unbalanced summands; no positive Frobenius metric is assumed or required.

The exact leading normalized operator $F(u)=A^{-1}m_{q_u}$ has the complete blocks

$$
\boxed{
\begin{cases}
-I+(u-2)N-N^2,&j\ne0,\\
(u-2)I_\mu-J_\mu,&j=0,
\end{cases}}
\tag{15}
$$

where $N$ is nilpotent and $J_\mu$ is the length-$\mu$ path adjacency matrix. The first line has an explicit terminating polynomial inverse for every $u$. The second line has precisely the roots (2).

After the fixed normalization $A^{-1}$ and division by $H$, (12) becomes

$$
\boxed{
A^{-1}\mathsf K_{h,T}/H
=F(u)+H^{-1/2}B_1(u)+H^{-1}E_{h,T},
\qquad \|E_{h,T}\|\le E_{s,c,\delta}.
}
\tag{16}
$$

Here $B_1(u)$ is the $A^{-1}$-normalized operator obtained from

$$
\frac{\sqrt u}{2}\{Z^2+2X^2,L_z\}
+\frac{4-u}{2\sqrt u}\{XZ,L_x\}
+\frac{\sqrt u}{2}\{Z,C\}.
\tag{17}
$$

It is uniformly bounded on the compact interval, and every term has one complement factor. The discrepancy between the coefficients in (13) and their $\sqrt H$ limits in (17) is bounded and is included in the remainder.

For a root $\lambda$ in (2), let $P_\lambda$ project to its entire balanced eigenspace in the ordinary orthonormal path bases, extended by zero on all unbalanced branches. Equal roots in distinct paths have lengths differing by a positive multiple of a denominator at least two. Since each path eigenvalue is simple, the exact one-complement selection gives

$$
\boxed{P_\lambda B_1(u)P_\lambda=0}
\tag{18}
$$

for every $u$ in the interval, including all repeated copies. No reflection parity is needed for this cancellation. The auxiliary antisymmetric sector (7) is retained as an invariant subspace of the actual full operator; proving localization on the full carrier proves it on that sector as well.

## Complete Schur localization

The coherent body theorem gives a constant $\delta_{s,c}>0$ such that every actual matched kernel spin eventually lies in

$$
\delta_{s,c}\le u\le4-\delta_{s,c}.
\tag{19}
$$

It also ensures the stable coupling range in (6). Fix this interval. All spaces in (16) now have fixed dimension, independent of $h,T$.

Away from the finite set (2), every block in (15) has a uniformly bounded inverse. The unbalanced inverses are polynomial matrices in $u$. A Neumann estimate in (16) therefore confines any kernel to a small neighborhood of a classical root. More quantitatively, the balanced blocks are Hermitian path matrices, so their inverse norms are the reciprocal of their distance to their spectra. Together with the bounded unbalanced inverses, this first gives $\operatorname{dist}(u,\Lambda_{s,c})=O(H^{-1/2})$.

Choose its unique nearby distinct root $\lambda$ once $h$ is large, and put $P=P_\lambda$, $Q=1-P$. The complete leading $Q$ block has a uniformly bounded inverse. It includes every unbalanced branch and every other path eigenvector, while $PF(u)P=(u-\lambda)P$ and both leading off-diagonal blocks vanish. The full perturbed $Q$ block remains invertible with a uniform bound $K_{s,c}$.

Write $\epsilon=H^{-1/2}$, $\mathcal R=\epsilon B_1(u)+\epsilon^2E_{h,T}$, and let $M_{s,c}$ and $E_{s,c}$ bound the two terms. The exact Schur complement is

$$
(u-\lambda)P+\epsilon^2PE_{h,T}P
-P\mathcal RQ\,[Q(F(u)+\mathcal R)Q]^{-1}Q\mathcal RP.
\tag{20}
$$

Its order-$\epsilon$ diagonal term vanishes by (18). The norm of the remaining correction is at most

$$
\epsilon^2\left[E_{s,c}
+K_{s,c}(M_{s,c}+E_{s,c})^2\right]
\qquad(\epsilon\le1).
\tag{21}
$$

A nonzero kernel vector has a nonzero $P$ component because its $Q$ block is invertible. Since the leading term in (20) is the scalar $(u-\lambda)I$ on the whole repeated cluster, (21) proves (1). This argument does not require normality or a definite metric on the unbalanced blocks. Their complete inverse, the actual target normalization, and the complete repeated-root compression are all present.

## Integer spin separation and full normal repair

The finite set (2) lies strictly between zero and four and has positive separation between distinct values. By (19), every kernel spin is bounded below by a positive multiple of $h$. Two distinct integer spins near the same root have Casimir difference at least $2\min(T,T')+2$, which eventually exceeds the fixed width $2C_{s,c}$ in (1). Near different roots their Casimir difference is of order $h^2$, whereas a spin difference at most two would give a difference only of order $h$. Therefore

$$
\boxed{|T-T'|>2}
\tag{22}
$$

for all distinct matched kernel spins at each fixed positive body label and every sufficiently large auxiliary spin.

Increase the fixed-body threshold so that $h>s+2c-1$, $h+1\ge18m(m+1)$, every kernel spin has $T>3$, and

$$
T(T+1)>s(2h-s+1).
\tag{23}
$$

These conditions follow from the same linear spin window at each fixed body. The [complete eventual sign theorem](higher-label-eventual-sign.md) gives

$$
(-1)^c\Gamma_a>0,\qquad (-1)^c\gamma_a>0,
\qquad j_a=h+s-2a,\quad0\le a\le s,
\tag{24}
$$

simultaneously on the actual full next kernel. This is a sign theorem for the retained Frobenius contractions in the real spherical parameter normalization, not for an unrelated positive form. Its explicit sufficient one-site threshold is exactly $h+1\ge18m(m+1)$.

The [actual Ward theorem](positive-depth-ward-normal.md) identifies the reduced self-normal by congruence with the restriction of

$$
G_T=\operatorname{diag}_a
\left\{\frac{\gamma_a}{2}
[T(T+1)+j_a(j_a+1)-H]\right\}
\tag{25}
$$

to the full actual parameter subspace $E_T$. The first-factor inclusion of the complete compound kernel defines $E_T$; it retains the crossed first-image condition and the unique antisymmetric critical lift. Since $j_a\ge h-s$, (23) makes every bracket in (25) strictly positive. Equations (24)–(25) therefore make the ambient reduced form definite of sign $(-1)^c$. The actual subspace has the compatible real polynomial structure, so restriction and complexification preserve nondegeneracy. No freely chosen ambient multiplicity space replaces $E_T$.

A relative traceless-symmetric coefficient deformation has spin two. Equation (22) removes all its blocks between distinct kernel spins by the exact tensor selection rule. Each remaining self block is the tensor product of the nondegenerate reduced multiplicity form with the standard spin-$T$ quadrupole. The [quadrupole theorem](quadrupole-repair.md) makes its determinant a nonzero polynomial in the same actual five-dimensional relative direction, since $T>3$. The finitely many nonempty determinant-open sets intersect, so one direction repairs the entire matched kernel.

Taking the Schur complement of the old invertible block, its first normal determinant is nonzero. Hence the full square-channel determinant is not identically zero along that relative deformation line. This proves (3) and transfers the witness to a nonempty open in the actual ternary-net coefficient space, with the whole physical symplectic multiplicity restored.

## Scope

The new localization, spin gap, and full-channel generic injection hold for every fixed positive body label, with thresholds depending on the complete body. Together with the [eventual scalar theorem](scalar-eventual-injection.md), they give eventual generic injection at every fixed nontrivial body channel. The all-label sign estimate is explicit in $m$, but the localization and endpoint constants have not been estimated uniformly for labels growing with $h$.

The primitive boundary $h=s+2c-1$, including the canonical label-two zero at $h=s+1$, low auxiliary spins, and regimes with labels growing with $h$ are not covered by this eventual argument. Scalar $s=h+1$ remains the distinct invariant channel. Spin zero and the exceptional spin three are excluded here only by the proved eventual body window, not by treating their quadrupoles as invertible. The raw kernel, later corrected compounds, and all-dimension RC problem retain their other obligations.
