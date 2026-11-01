# The complete spin-one block is removable at fourth axial order

Date: 2026-11-01. Status: the structural boundary coefficient, complete cubic repair, and invertibility of the spin-one compression below have complete derivations; independent review is pending. Every residual Lefschetz-spin-one coordinate after the quadratic and cubic axial steps belongs to an invertible fourth-order block. The higher Lefschetz source and target remain coupled to that block and must be retained in the next Schur complement. No whole-compound injection or RC conclusion is asserted.

The [entry](../ENTRY.md) was read in full. This continues [the cubic normal](axial-cubic-normal.md) and [the repaired bulk quartic coefficient](axial-quartic-bulk.md). The universal body transition identities are proved in [the quartic cancellation note](body-quartic-cancellation.md). All physical symplectic multiplicities are retained. The [boundary path script](axial_quartic_boundary.py) keeps $h$ symbolic and evaluates the structural indices only; it performs no finite physical-parameter enumeration or rank computation.

## The full raw structural boundary

Retain $k=h(h+1)$, $p_m=e_0\wedge e_m$, and the noncommuting body operators from the preceding notes. Write

$$
\begin{aligned}
D_{xx}&=X-A^2,&D_{xz}&=C-AB,\\
D_{zx}&=C-BA,&D_{zz}&=Z_0-B^2,\\
F_-&=D_{xx}D_{xz}-D_{zx}D_{xx},&
F_+&=D_{xz}D_{zz}-D_{zz}D_{zx}.
\end{aligned}
\tag{1}
$$

Let $Q_m$ denote the diagonal body coefficient in equation (4) of the bulk note, and put

$$
\gamma=\frac{k(k-2)}8,\quad
\delta_2=\frac{k(k-2)}4,\quad
b_2=\frac{k(k-6)}{12},\quad
\delta_3=\frac{k(h+2)(h+3)}8,
\quad
\varepsilon_j=\frac{k(h-j)(h-j-1)}{4(j+1)}.
\tag{2}
$$

Thus $\varepsilon_1=k(h-1)(h-2)/8$, $\varepsilon_2=k(h-2)(h-3)/12$, and $\varepsilon_3=k(h-3)(h-4)/16$. The exact raw fourth Schur coefficient is

$$
\begin{aligned}
\mathscr S_4p_1={}&
\gamma p_1(D_{zx}^2+B^2A^2-XZ_0)
+\gamma p_{-1}(A^2D_{zx}+D_{xz}A^2)\\
&+\varepsilon_1p_3(F_++D_{xz}B^2)
-\varepsilon_1p_{-3}D_{xx}A^2,\\[2mm]
\mathscr S_4p_2={}&
p_2\left[\delta_2\bigl([B^2,A^2]-AD_{xz}B+D_{zz}D_{xx}\bigr)
+b_2(D_{zx}^2-D_{xx}D_{zz})\right]\\
&+\delta_2p_{-2}(AD_{xx}A-D_{xx}^2)
+\varepsilon_2p_4F_+,\\[2mm]
\mathscr S_4p_3={}&
p_3Q_3+\delta_3p_1(F_-+A^2D_{xz})
-\delta_3p_{-1}A^2D_{xx}
+\varepsilon_3p_5F_+.
\end{aligned}
\tag{3}
$$

The complete negative-index formulas follow by the simultaneous involution

$$
p_m\leftrightarrow p_{-m},\qquad A\leftrightarrow B,
\quad X\leftrightarrow Z_0,\quad
D_{xx}\leftrightarrow D_{zz},\quad D_{xz}\leftrightarrow D_{zx}.
\tag{4}
$$

The auxiliary endpoint factors make every term with a nonexistent physical index vanish. In particular (3) retains $h=2$ and $h=3$; it is not a stable-range-only table.

The exceptional pair-to-pair block in (3) and (4) is $\gamma\mathcal M$, where

$$
\boxed{
\mathcal M=
\begin{pmatrix}
D_{zx}^2+B^2A^2-XZ_0&B^2D_{xz}+D_{zx}B^2\\
A^2D_{zx}+D_{xz}A^2&D_{xz}^2+A^2B^2-Z_0X
\end{pmatrix}.}
\tag{5}
$$

All these formulas come from the same five-path expression

$$
-PVGVP+PVGTGTP+PTGVGTP+PTGTGVP-PTGTGTGTP,
$$

where $G=(D|_{\mathcal Q})^{-1}$ includes complementary projection. Thus the terms in (3) are actual raw Schur coefficients, before any source repair or cokernel quotient.

## The complete preceding spin-one kernel

Fix one positive even body channel $M_{s,2c}$, $c\ge1$, and put $p=s+1$. Write $P_0$ for the middle primitive space and

$$
I=\operatorname{im}(R_x,R_z),\qquad
K=\ker(L_x,L_z)\cap\mathcal B_{J=1},\qquad
J=[A,B].
\tag{6}
$$

The preceding body theorems give $\dim P_0=\dim K=p$, $\dim I=2p$, and $\mathcal B_{J=1}=I\oplus K$. Both $W:P_0\to K$ and $N=-W^*:K\to P_0$ are isomorphisms. The star denotes the bilinear Frobenius adjoint here; a Hermitian adjoint will be denoted by $\dagger$ below.

The quadratic kernel on each $|m|>1$ has spin-one part $p_mK$. The cubic normal removes exactly the copies at $m=\pm2$, together with two primitive copies in the exceptional pair. The full residual spin-one source is therefore

$$
\bigoplus_{3\le|m|\le h}p_mK
\quad\oplus\quad
\left\{(u,v)=(Ua+k_+,Va+k_-):
a\in P_0,\ k_\pm\in K\right\},
\tag{7}
$$

where

$$
U=J^{-1}R_z,\qquad V=-J^{-1}R_x,
\qquad
L_xU=1,\quad L_zV=1,\quad L_zU=L_xV=0.
\tag{8}
$$

The inverse $J^{-1}$ is taken only on $I$. This residual source has dimension $(2h-1)p$ for $h\ge2$. Its matching residual spin-one target quotient consists of the copies $p_mK$ for $|m|\ge3$, two exceptional copies of $K$, and one primitive exceptional quotient. The latter is represented by the row

$$
(\ell_x,\ell_z)
=(L_xJ^{-1},-L_zJ^{-1})=(V^*,U^*)
\tag{9}
$$

on the $I\oplus I$ part. It kills both the quadratic image $(R_za,-R_xa)$ and the cubic images $(R_xa,0),(0,R_za)$.

The following actual body identities, proved in the quartic cancellation note, are used without dropping the complementary body parts:

$$
\boxed{
\operatorname{pr}_KAR_x=\operatorname{pr}_KBR_z=0,
\quad
\operatorname{pr}_KAR_z=\frac12W,
\quad
\operatorname{pr}_KBR_x=-\frac12W,
\quad
\operatorname{pr}_K[B^2,A^2]|_K=0.}
\tag{10}
$$

Because $AR_x$ and $BR_z$ have the same flavor-weight parity as $K$, their entire spin-one projection is zero. Taking adjoints also gives $L_xA|_K=L_zB|_K=0$.

## The index-three repair and the exceptional kernel copies

For $b\in K$, every off-diagonal raw term in the third row of (3) has a rightmost defect and kills $b$. Thus the raw formula at $m=3$ is still $d_3p_3[B^2,A^2]b$, where $d_m=k(k-2)m/8$. The complete cubic repair, obtained by inverting the quadratic blocks at $m=2,4$ on $I$, gives

$$
\boxed{
\begin{aligned}
(\mathscr S_4-\mathscr S_3G_2\mathscr S_3)(p_3b)
={}&p_3\left(d_3[B^2,A^2]-\frac{k^2}{16}WN\right)b\\
&-\delta_3p_1AR_xNb.
\end{aligned}}
\tag{11}
$$

The reflected formula at $m=-3$ has exceptional term $+\delta_3p_{-1}BR_zNb$. These exceptional terms need not be zero in the full body. Their spin-one projections are zero by (10). The spin-one compression at $m=\pm3$ is therefore the same invertible diagonal block as in the bulk:

$$
\boxed{-\frac{k^2}{2(m^2-1)}WN\quad\text{on }p_mK,
\qquad 3\le|m|\le h.}
\tag{12}
$$

For the exceptional residual pair, retain all of the cubic repair before projecting. Given $L_xu=L_zv$ and $L_zu=L_xv=0$, define

$$
\tau=L_zBu,\qquad \upsilon=Nu+L_zBv,
\qquad\rho=Nv-L_xAu,\qquad\sigma=L_xAv.
\tag{13}
$$

The exact pair component of $\mathscr S_3G_2\mathscr S_3(u,v)$ is

$$
\boxed{
\gamma\binom{-W\upsilon+AR_x\tau+BR_z\rho}
{-AR_x\upsilon-W\rho+BR_z\sigma}.}
\tag{14}
$$

Here the inverse quadratic blocks at $m=2$ and $m=-2$ carry opposite signs. Their auxiliary coefficient is exactly $\gamma=k(k-2)/8$; replacing either inverse by its unsigned version would change (14).

For $(u,v)=(k_+,k_-)$, equation (10) makes $\tau=\sigma=0$, $\upsilon=Nk_+$, and $\rho=Nk_-$. The raw spin-one kernel projection from (5) is zero. Subtracting (14) therefore gives the two exceptional blocks

$$
\boxed{\gamma WN\quad\text{on each of }k_+\text{ and }k_-.}
\tag{15}
$$

The possible outputs at $m=\pm3$ lie in the preceding quadratic image, and their repair contributes no spin-one kernel output. Thus (15) has no off-diagonal coupling to (12) in the spin-one compression.

For the primitive pair $(u,v)=(Ua,Va)$, every quantity in (13) is zero. Indeed $N$ kills $I$; the other operators on $P_0$ have flavor shifts $-6,-2,2,6$, whereas all weights of $P_0$ are congruent to $2s$ modulo four. The raw cubic coefficient of this source is therefore zero. It requires no cubic repair.

The primitive pair has total auxiliary-plus-body flavor weights congruent to $2s$, while the two exceptional kernel copies and the copies $p_mK$, $m$ odd, have the opposite congruence class. Weight preservation excludes their mixed spin-one blocks. The remaining primitive block is exactly

$$
\boxed{\gamma\mathcal T,
\qquad
\mathcal T=(\ell_x,\ell_z)\mathcal M\binom U V:P_0\longrightarrow P_0.}
\tag{16}
$$

## The remaining block is a mixed Gram operator

Put

$$
Y=AU-BV,
\qquad
T_0=U^*V+V^*U.
\tag{17}
$$

The factorization of (16) is

$$
\boxed{\mathcal T=Y^*W+W^*Y.}
\tag{18}
$$

Here is a derivation retaining the noncommuting products. Operators $A,B$ map $I$ into the flavor-parity complement of $I$, so $JA|_I=JB|_I=0$. With $M=(AB)_{II}$, the identity $[B^2,A^2]=-\{B,\{A,J\}\}$ gives

$$
([B^2,A^2])_{II}=J^2-MJ-JM.
\tag{19}
$$

Expanding (5) on $(Ua,Va)$, applying (9), and using $JU=R_z$, $JV=-R_x$ reduces (16) to

$$
\begin{aligned}
\mathcal T={}&2L_xR_z
+\ell_x(B^2R_x-ABR_z)+\ell_z(A^2R_z-ABR_x)\\
&+L_x(B^2V-ABU)+L_z(A^2U-ABV).
\end{aligned}
\tag{20}
$$

The four parentheses satisfy the exact identities

$$
\begin{aligned}
B^2R_x-ABR_z&=-JR_z-BW,&
A^2R_z-ABR_x&=AW,\\
B^2V-ABU&=-BY-R_z,&
A^2U-ABV&=AY.
\end{aligned}
\tag{21}
$$

The two constant terms from (21) cancel $2L_xR_z$. The remainder is $(\ell_zA-\ell_xB)W-NY$. Since $(\ell_zA-\ell_xB)=Y^*$ and $N=-W^*$, this is (18).

The transition identities (10) give

$$
\operatorname{pr}_KY=\frac12WT_0.
$$

Consequently

$$
\mathcal T=\frac12\{T_0,W^*W\}.
\tag{22}
$$

Both operators in this anticommutator preserve flavor weight. The primitive flavor character is $\sum_{i=0}^s t^{2s-4i}$, with every weight occurring once, so they commute. Therefore

$$
\boxed{\mathcal T=T_0W^*W=-T_0NW.}
\tag{23}
$$

The operator $NW$ is already known to be invertible. It remains to show that $T_0$ is invertible; this requires a genuine metric statement rather than the bilinear-adjoint notation alone.

## Actual Hermitian positivity closes the primitive block

Use the standard Hermitian inner product on the exterior body, with the physical normalizations of $x,y,z$. The actual Lefschetz lowering operator is $f=4y^\dagger$, and the flavor generators obey $E^\dagger=F$. The middle primitive projection is orthogonal for this metric. Set

$$
U_x=[f,E],\qquad U_z=[f,F].
$$

The actual commutator relations give

$$
U_x^\dagger=4z,\qquad U_z^\dagger=4x,
\qquad
R_x=-\frac12U_x|_{P_0},\quad
R_z=-\frac12U_z|_{P_0}.
\tag{24}
$$

For example, $[f,x]=-2E$ and $fp=0$ imply $f^2xp=-2[f,E]p$, while $f^2x p=4R_xp$ on a spin-one string. This proves the first formula for $R_x$, and the others follow by conjugation and the corresponding $z$ relation. Taking Hermitian adjoints yields

$$
\boxed{R_x^\dagger=-2L_z,\qquad R_z^\dagger=-2L_x.}
\tag{25}
$$

Let $R=(R_x,R_z)$, $L=(L_x,L_z)$, and $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. The joint map $R:P_0^2\to I$ is injective, so $G_H=R^\dagger R$ is positive definite. Equation (25) gives

$$
M_0:=LR=-\frac12S G_H,
\qquad
M_0^{-1}=-2G_H^{-1}S.
\tag{26}
$$

The identities in (8) imply $(U,V)=R M_0^{-1}$. Using the bilinear identity $R^*=L$ gives

$$
T_0=(M_0^{-1})_{xz}+(M_0^{-1})_{zx}.
\tag{27}
$$

Combining (26) and (27) proves

$$
\boxed{
T_0=-2\left[(G_H^{-1})_{xx}+(G_H^{-1})_{zz}\right]<0.}
\tag{28}
$$

Both diagonal blocks of a positive definite Hermitian matrix are positive definite. Thus the right side is negative definite on the whole primitive space and is invertible. This Hermitian argument is distinct from the bilinear Frobenius stars in (17)--(23). It uses the actual correlated multiplier and contraction operators on the complete body representation.

Equations (23) and (28) prove that the primitive block (16) is invertible.

## Exact scope of the resulting elimination

For every $h\ge2$, $s\ge0$, and $c\ge1$ in the physical channel range, the spin-one compression of the fourth obstruction on the complete preceding spin-one kernel is the direct sum of

$$
\boxed{
-\frac{k^2}{2(m^2-1)}WN\quad(3\le|m|\le h),
\qquad
\gamma WN,\quad\gamma WN,\quad\gamma\mathcal T.}
\tag{29}
$$

Every displayed block is invertible. Its total dimension is $(2h-1)(s+1)$. This includes the small auxiliary boundaries: for $h=2$ only the final three blocks occur; for $h=3$ the two index-three blocks are also present. All auxiliary and body multiplicities are retained.

The theorem is an exact Schur-elimination statement. The full fourth obstruction can still have nonzero entries between this spin-one block and the $J\ge2$ source or target. Inverting (29) removes the spin-one coordinates and produces a corrected operator on the remaining higher Lefschetz coordinates. It does not make the spin-one projection of every mixed raw kernel vanish, and it does not allow those mixed entries to be discarded. An all-depth recurrence or a separate estimate on that remaining corrected operator is still required before full compound injection or RC can follow.
