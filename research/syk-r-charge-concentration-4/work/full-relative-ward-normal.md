# The full relative normal and its tensor Ward constraint

Date: 2026-11-15. Status: the tensor Ward cancellation and the complete angular block relation below have exact derivations on the actual matched kernel and cokernel. They determine every adjacent-spin normal block from the actual one-site vector compression. The distance-two block is the exact null band of this Ward relation and remains an independent obligation.

The [entry](../ENTRY.md) was reread in full. The inputs are the [projected positive-depth Ward operator](positive-depth-ward-normal.md) and the [actual crossed normal](depth-zero-crossed-normal.md). No finite physical parameter enumeration, numerical rank, or positivity inference is used.

## Actual kernel and full relative derivative

Keep the complete critical, middle, and quadratic target grades of the body. Write

$$
\Omega_A=2\mathbf J_A\cdot\mathbf S,\qquad
\Omega_B=2\mathbf J_B\cdot\mathbf S,\qquad
K=\Omega_A\Omega_B,
$$

$$
\mathbf J=\mathbf J_A+\mathbf J_B+\mathbf J_{\rm b},
\qquad B=2\mathbf J_{\rm b}\cdot\mathbf S.
$$

Let $\mathcal K$ be the complete kernel of $K$ on the antisymmetric auxiliary source. For $X\in\mathcal K$, put $y_X=\Omega_BX$. The actual identities are

$$
\Omega_Ay_X=0,\qquad \Omega_AX=-\tau y_X,\qquad \tau X=-X.
\tag{1}
$$

All pairings below are the fixed graded Frobenius pairings. In particular no positive metric is substituted for the actual middle form. The actual cokernel row is $\ell_X=\langle\tau X,-\rangle$.

For any coefficient matrix $G$, set

$$
\delta\Omega_A(G)=2J_{A,i}G_{ij}S_j,
\qquad
\delta\Omega_B(G)=2J_{B,i}G_{ij}S_j.
$$

The full first normal is

$$
\begin{aligned}
N_G(X,Z)
&=\langle\tau X,
[\delta\Omega_A(G)\Omega_B+\Omega_A\delta\Omega_B(G)]Z\rangle\\
&=\langle\delta\Omega_A(G)X,y_Z\rangle_0
+\langle y_X,\delta\Omega_A(G)Z\rangle_0.
\end{aligned}
\tag{2}
$$

Define the indexed bilinear form

$$
e_{ij}(X,Z)=\langle y_X,2J_{A,i}S_jZ\rangle_0.
\tag{3}
$$

It is symmetric in $X,Z$. Indeed $\Omega_B$ and $2J_{A,i}S_j$ commute and are each skew-transpose, so their product is self-transpose after moving $\Omega_B$ across the pairing. Equation (2) consequently becomes

$$
\boxed{N_G(X,Z)=2G_{ij}e_{ij}(X,Z).}
\tag{4}
$$

The trace of $e$ vanishes by $\Omega_Ay_X=0$. Its antisymmetric part also vanishes: an antisymmetric $G$ is an infinitesimal auxiliary rotation, whose compound derivative is a commutator with $K$ and has zero kernel-to-cokernel normal. Thus $e_{ij}$ is a symmetric traceless rank-two tensor on the complete kernel. This conclusion is not restricted to a single total spin.

## Tensor Ward cancellation

For positive body label, use the actual projected complement vector $\widehat K_i$ from the Ward note. Its defining identities are

$$
[\widehat K_i,S_j]=-\tfrac12\delta_{ij}B,
\qquad \widehat K_i^t=\widehat K_i.
$$

For every symmetric $G$, define

$$
U_A(G)=J_{A,i}G_{ij}J_j,
\qquad
O_G=\widehat K_iG_{ij}J_j.
\tag{5}
$$

The exact tensor-valued adjacent-grade identity is

$$
\boxed{[O_G,\Omega_A]=-U_A(G)B.}
\tag{6}
$$

It follows directly because every $J_j$ commutes with the total-spin scalar $\Omega_A$. Symmetry of $G$ and vector covariance give

$$
O_G^t=-O_G,\qquad [O_G,\tau]=0,
\qquad U_A(G)^t=U_A(G).
\tag{7}
$$

Also $\Omega_B,U_A(G),B$ commute pairwise. The repair form

$$
R_G(X,Z)=\langle y_X,U_A(G)BZ\rangle_0
$$

is therefore symmetric: moving $\Omega_B$ across the pairing gives the self-transpose product of $\Omega_B$, $U_A(G)$, and $B$. On the other hand, (6), (1), and (7) give

$$
R_G(X,Z)=\langle y_X,O_G\tau y_Z\rangle_0,
$$

which is skew-symmetric. Hence

$$
\boxed{\langle y_X,U_A(G)BZ\rangle_0=0
\quad\text{for all symmetric }G\text{ and all }X,Z\in\mathcal K.}
\tag{8}
$$

This is the full spin-zero plus spin-two repair cancellation, including different total-spin constituents. The original scalar contraction is only the case $G=I$. For a scalar body, $B=0$, so (8) holds without introducing a projected complement.

## The exact remaining angular operator

From here through the angular block relation (17), $G$ is symmetric traceless and $D$ denotes only its spin-two parameter component. The scalar trace $D_I=\langle y_X,\mathbf J_A\cdot\mathbf J\,y_Z\rangle_0$ need not vanish, whereas $N_I=0$; that trace is excluded from (12)–(17). The tensor Ward cancellation (8) continues to hold for every symmetric $G$.

Define the full vector-compression tensor

$$
D_G(X,Z)=\langle y_X,U_A(G)y_Z\rangle_0.
\tag{9}
$$

Put $V=2\mathbf S\cdot\mathbf J=\Omega_A+\Omega_B+B$. Since (8) removes the $B$ term and $\Omega_Ay_X=0$,

$$
D_G(X,Z)
=\langle y_X,[U_A(G)V-[U_A(G),\Omega_A]]Z\rangle_0.
\tag{10}
$$

Expand this identity before projecting any spin. If $E_{ik}=2J_{A,i}S_k$, the first term is

$$
U_A(G)V
=G_{ij}E_{ik}J_jJ_k
+iG_{ij}\epsilon_{jk\ell}E_{i\ell}J_k,
$$

while

$$
[U_A(G),\Omega_A]
=iG_{ij}\epsilon_{ik\ell}E_{\ell k}J_j.
$$

The latter has zero pairing in (10), because $e_{\ell k}$ is symmetric and $J_jZ$ is still in $\mathcal K$. Reordering the two angular momenta in the first expression absorbs its epsilon term. The exact result is

$$
\boxed{D_G(X,Z)=G_{ij}e_{ik}(X,J_kJ_jZ).}
\tag{11}
$$

Thus the entire remaining Ward relation is the universal angular map

$$
\mathscr L(e)_{ij}
=\operatorname{STF}_{ij}\sum_k e_{ik}J_kJ_j,
\qquad D=\mathscr L(e),\qquad N=2e.
\tag{12}
$$

Here STF means the symmetric traceless part in the displayed Cartesian indices. The right-hand angular momenta act on the actual source kernel. This formula retains its full multiplicity spaces and uses no first-factor inverse.

## Evaluation on every pair of total spins

On a rank-two block from spin $T$ to spin $T'$, the map (12) is multiplication by

$$
\boxed{
\lambda(T',T)
=\frac{[(T+T'+1)^2-4][4-(T'-T)^2]}{24}.}
\tag{13}
$$

Equivalently, with $c_T=T(T+1)$,

$$
\lambda(T',T)
=\frac{c_T+c_{T'}}3-\frac12
-\frac{(c_{T'}-c_T)^2}{24}.
\tag{14}
$$

These are universal angular coefficients, independent of the body and of multiplicities. A short derivation covers all allowed integer-spin cases:

* For $T'=T$, write $e_{ij}$ as a scalar multiple of $\tfrac12\{J_i,J_j\}-\delta_{ij}c_T/3$. The identity $\sum_kJ_kJ_iJ_k=(c_T-1)J_i$ gives $\sum_ke_{ik}J_k=[(2T-1)(2T+3)/6]J_i$ times that same scalar. Thus $\lambda(T,T)=(2T-1)(2T+3)/6$.
* For $T'=T+1$, use Cartesian $e_{++}=e_{xx}-e_{yy}+2ie_{xy}$ and $e_{+z}=e_{xz}+ie_{yz}$. Let $A$ be the matrix element of $e_{++}$ from $|T,T-1\rangle$ to $|T+1,T+1\rangle$. Since $[J_-,e_{++}]=-4e_{+z}$, the corresponding highest-source matrix element of $e_{+z}$ is $\sqrt{2T}A/4$. Therefore $v_+=\sum_ke_{+k}J_k$ has highest-source matrix element $\sqrt{2T}(T+2)A/4$. Multiplying by the final $J_+$ gives $\mathscr L(e)_{++}=T(T+2)e_{++}/2$ on this block.
* For $T'=T+2$, $\mathscr L(e)_{++}=v_+J_+$ annihilates the highest source vector, while the highest component of a nonzero rank-two map to $T+2$ does not. Thus $\lambda(T+2,T)=0$.

The map (12) commutes with formal transpose. To see this, expand $J_jJ_ke_{ik}$ using tensor covariance. The contracted commutator $\sum_k[J_k,e_{ik}]$ vanishes, the term antisymmetric in $i,j$ disappears under STF, and the remaining commutator changes $J_jJ_k$ back to $J_kJ_j$. Consequently the reverse-spin factors agree. The three cases above and their transposes exhaust the rank-two Clebsch range and give (13). The forbidden low-spin triangles carry no rank-two block.

The full block relation is therefore

$$
\boxed{D_{T',T}=\tfrac12\lambda(T',T)N_{T',T}.}
\tag{15}
$$

In particular,

$$
\boxed{
\begin{aligned}
N_{T,T}&=\frac{12}{(2T-1)(2T+3)}D_{T,T}
&& (T\ge1),\\
N_{T+1,T}&=\frac4{T(T+2)}D_{T+1,T}
&& (T\ge1),\\
D_{T+2,T}&=0.
\end{aligned}}
\tag{16}
$$

The last line places no restriction on $N_{T+2,T}$. This is an exact zero multiplier, not a missing estimate. In operator form, if $\mathsf C_L,\mathsf C_R$ are the total Casimirs acting on the two ends of a normal block, the same identity is

$$
\boxed{
\bigl[8(\mathsf C_L+\mathsf C_R)-12
-(\mathsf C_L-\mathsf C_R)^2\bigr]N=48D.}
\tag{17}
$$

## Actual one-site data and the remaining band

Whenever the complete next first-factor kernel is expressed by its actual inclusion $Y:N\hookrightarrow R_h\otimes M_m$, let $\iota:\mathcal K\to R_h\otimes N$ be defined by $Y\iota(X)=y_X$. In the physical range where the retained multiplicity-free decomposition is $N=\bigoplus_aR_{j_a}$, its vector compression is

$$
Y^tJ_{A,i}Y\big|_{R_{j_a}}=\gamma_aJ_i^{(j_a)}.
$$

The complete tensor (9) is exactly the restriction by $\iota$ of

$$
\boxed{
\bigoplus_a\gamma_a\,
J_i^{(j_a)}G_{ij}J_j^{\rm total}
\quad\text{on}\quad\bigoplus_a R_h\otimes R_{j_a}.}
\tag{18}
$$

No actual parameter-image condition is removed. Equations (16) and (18) evaluate every same-spin and adjacent-spin normal block from the same one-site coefficients and the actual antisymmetric image. The underlying compressed vector has angular rank one, so its inability to connect spins at distance two agrees with the zero factor in (13).

The residual distance-two normal can also be kept in an exact formula without introducing arbitrary equivariant coefficients. For any symmetric $G$, the auxiliary commutator identity gives

$$
\delta K(G)=2\operatorname{tr}(G)K
-G_{ij}\bigl(\operatorname{ad}J_{A,i}\operatorname{ad}J_{A,j}
+\operatorname{ad}J_{B,i}\operatorname{ad}J_{B,j}\bigr)K.
$$

Taking the actual normal and using the source antisymmetry yields

$$
\boxed{
N_G(X,Z)=2G_{ij}
\left[\langle J_{A,i}X,KJ_{A,j}Z\rangle
+\langle J_{B,i}X,KJ_{B,j}Z\rangle\right].}
\tag{19}
$$

The operators inside the brackets act on the complete ordered auxiliary square; their sum preserves the antisymmetric sector. Thus the formula includes the opposite-exchange intermediate component. Since total $J_i$ preserves $\mathcal K$, an equivalent form is

$$
N_G(X,Z)=G_{ij}
\left[\langle J_{{\rm b},i}X,KJ_{{\rm b},j}Z\rangle
+\langle(J_A-J_B)_iX,K(J_A-J_B)_jZ\rangle\right].
\tag{20}
$$

These pairings involve the old compound off its kernel and need not have a sign. They retain the distance-two band but do not by themselves establish its invertibility or cancellation.

## The one-site quadrupole retains two genuine remainder terms

The actual one-site quadrupole

$$
Q_A(G)=J_{A,i}G_{ij}J_{A,j},\qquad
H_G(X,Z)=\langle y_X,Q_A(G)y_Z\rangle_0
\tag{21}
$$

can have distance-two total-spin blocks. Its next-kernel compression can also connect parameter spins $j_a$ differing by two, so it contains data beyond the vector coefficients $\gamma_a$.

The projected complement supplies an exact identity for this candidate, but its two extra terms must be kept. Define

$$
O_A(G)=\widehat K_iG_{ij}J_{A,j},\qquad
O_B(G)=\widehat K_iG_{ij}J_{B,j},
$$

$$
E_A(G)=2i\widehat K_iG_{ij}\epsilon_{jk\ell}J_{A,\ell}S_k.
$$

Directly commuting with the complete first factor gives

$$
\boxed{[O_A(G),\Omega_A]=-Q_A(G)B+E_A(G).}
\tag{22}
$$

The second term comes from $[J_{A,j},\Omega_A]$ and is absent for the total-angular-momentum Ward operator (5). Moreover $O_A(G)^t=-O_A(G)$ but $\tau O_A(G)=O_B(G)\tau$; the auxiliary-exchange step is different as well.

The quadratic repair $R^Q_G(X,Z)=\langle y_X,Q_A(G)BZ\rangle_0$ is symmetric because $\Omega_B,Q_A(G),B$ commute pairwise and have the retained transpose signs. Using (22), then taking the symmetric part in $X,Z$, therefore gives the exact identity

$$
\boxed{
R^Q_G(X,Z)
=\frac12\langle y_X,[O_A(G)-O_B(G)]\tau y_Z\rangle_0
+\operatorname{Sym}_{X,Z}\langle y_X,E_A(G)Z\rangle_0.}
\tag{23}
$$

Here $\operatorname{Sym}_{X,Z}F=[F(X,Z)+F(Z,X)]/2$. Both terms retain the full actual source, middle body, and crossed-image condition. Neither is killed by the established tensor Ward identity.

The corresponding exact formula for (21) is

$$
\boxed{
H_G(X,Z)
=\langle y_X,[Q_A(G)V-[Q_A(G),\Omega_A]]Z\rangle_0
-R^Q_G(X,Z).}
\tag{24}
$$

It follows by substituting $\Omega_B=V-\Omega_A-B$ and moving the final $\Omega_A$ against $y_X$. Equations (23)–(24) remain valid after selecting a distance-two block. They exhibit the actual extra complement and exchange terms that a proposed quadrupole reduction must evaluate; replacing $R^Q_G$ by zero would not follow from the scalar or tensor repair cancellation.

The tensor Ward theorem therefore sharpens the unresolved joint-normal problem: the full distance-one coupling is no longer arbitrary, while distance two is precisely invisible to the angular contraction (17). The abstract positive-self-block counterfamily is not ruled out by this result, since a single parity of spins can couple through distance two alone. The exceptional spin-three quadrupole, spin-zero triangles, invariant scalar channel, and all actual image restrictions remain subject to their separate results. No generic joint-repair theorem is inferred here.
