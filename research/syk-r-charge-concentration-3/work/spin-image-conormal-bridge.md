# The conormal correction to the matrix image

Date: 2026-10-28. Status: the exact conormal identification, kernel resolution, and derived correction formulas below are proved. They do not establish the rank of the remaining second-compound intersection.

The unit [entry](../ENTRY.md) was reread in full. The input is the actual [matrix inverse system](spin-compound-inverse-system.md), including $M_1\simeq\operatorname{im}\Omega$ inside the scalar algebra. This note makes the kernel and cokernel of that image explicit. Every body and eta correction remains present.

## Two actual short exact sequences

Let $h\ge2$, $q=2h+1$, $S=\mathbb C[x_1,x_2,x_3]$, $I=(P_1,\ldots,P_q)$ the actual spin Pfaffian ideal, and $A=S/I$. Use standard S degree one, with physical exterior degree two. Let $\Omega=\Omega_g(x)$ be any invertible relative spin-plane change, and let P be its degree-h Pfaffian vector. Define

$$
K=\ker[\Omega:A\otimes U\to A(1)\otimes U],\qquad
C=\operatorname{coker}[\Omega:A(-1)\otimes U\to A\otimes U].
$$

The proved image realization gives the exact sequences

$$
\boxed{
0\to K\to A\otimes U\to M_1\to0,
\qquad
0\to M_1(-1)\to A\otimes U\to C\to0.}
\tag{1}
$$

The scalar Pfaffian resolution identifies $\operatorname{coker}\Omega$ over S with $I(h)$. Tensoring this presentation with A is right exact, so

$$
\boxed{C\cong(I/I^2)(h).}
\tag{2}
$$

This is the actual conormal module, rather than a freely chosen image correction.

## Hilbert function and the square of the harmonic ideal

The scalar algebra has socle degree $t_A=2h-2$ and Hilbert function, for $0\le d\le2h-2$,

$$
\dim A_d=\min\left\{\binom{d+2}{2},\binom{2h-d}{2}\right\}.
$$

The matrix inverse-system theorem gives
$\dim(M_1)_d=q\min\{\binom{d+2}{2},\binom{2h-d-1}{2}\}$ for $0\le d\le2h-3$. Both modules vanish outside their displayed ranges.
Taking dimensions in (1) yields

$$
\boxed{
\operatorname{Hilb}_C(t)=q\sum_{d=0}^{h-1}(d+1)t^d,
\qquad
\operatorname{Hilb}_K(t)=q\sum_{d=h-1}^{2h-2}(2h-d-1)t^d.}
\tag{3}
$$

The Frobenius pairing of A and skew transpose of Omega pair $K_d$ perfectly with $C_{t_A-d}$. Thus K is the actual graded dual of the conormal quotient across the scalar socle degree, with the invariant U pairing retained.

Since I is generated in degree h, $I^2$ is zero below degree $2h$. Equation (2) and the vanishing $C_d=0$ for $d\ge h$ show that $I^2_s=I_s$ for $s\ge2h$. But $A_s=0$ in that range, so

$$
\boxed{I^2=(x_1,x_2,x_3)^{2h}.}
\tag{4}
$$

In particular C is precisely the graded truncation of the scalar first-matrix cokernel $I(h)$ through degree $h-1$. Equations (2)--(4) hold after every invertible relative coordinate change; no new body flatness follows.

## An explicit resolution of the image kernel

There is a useful actual resolution of K whose first map is linear. In an invariant orthogonal basis, write a general matrix X for an element of $U\otimes U$, a symmetric matrix T for an element of $\operatorname{Sym}^2U$, and vectors v,w in U. Define

$$
\begin{aligned}
L(X)&=\Omega X+X^{\mathsf T}\Omega,\\
J(T,v)&=T\Omega+Pv^{\mathsf T},\\
E(w)&=(Pw^{\mathsf T}+wP^{\mathsf T},\ \Omega w).
\end{aligned}
\tag{5}
$$

The first expression is skew. The Pfaffian identity $\Omega P=0$ gives $LJ=0$ and $JE=0$. Let $DP:\Lambda^2U\to S_{h-1}\otimes U$ be the full Pfaffian derivative. Differentiating the congruence transformation of the Pfaffian vector gives

$$
\boxed{DP(L(X))=(\operatorname{tr}X)P-XP.}
\tag{6}
$$

Hence $DP(L(X))=0$ in $A\otimes U$. Its image is K by the exact presentation of $M_1$ and the image theorem. The resulting complex is

$$
\boxed{
\begin{aligned}
0\to&S(-2h-1)\otimes U
\xrightarrow{E}
\bigl(S(-h-1)\otimes\operatorname{Sym}^2U\bigr)
\oplus\bigl(S(-2h)\otimes U\bigr)\\
\xrightarrow{J}&S(-h)\otimes(U\otimes U)
\xrightarrow{L}S(-h+1)\otimes\Lambda^2U
\xrightarrow{DP}K\to0.
\end{aligned}}
\tag{7}
$$

Here the ranks from right to left are $qh$, $q^2$, $q(h+1)+q$, and q. All displayed shifts are standard S shifts.

For completeness, exactness follows uniformly from the rank-open splitting. At every nonzero point of the spin plane, Omega has rank $q-1$. Split its kernel line from its nondegenerate even block, so $\Omega=0\oplus J_0$ and $P$ is a nonzero vector in the first line. Then L is onto the skew matrices: its lower-left block is $J_0c$ and its lower-right block is $J_0D+D^{\mathsf T}J_0$. Its kernel is exactly $T\Omega+Pv^{\mathsf T}$ with T symmetric. The ambiguity in that representation is exactly
$(T,v)=(Pw^{\mathsf T}+wP^{\mathsf T},\Omega w)$.
Thus the free complex has its expected ranks away from the origin. Every rank-drop locus is contained in the origin in the three-variable regular ring S. The grade conditions in the free-complex exactness criterion are consequently satisfied in homological degrees one, two, and three. This proves exactness of the free complex through its cokernel.

The induced map from that cokernel onto K is surjective by (6) and the presentation of $M_1$. Its Hilbert numerator is

$$
qh\,t^{h-1}-q^2t^h+q(h+1)t^{h+1}+qt^{2h}-qt^{2h+1},
$$

which is $(1-t)^3$ times the second polynomial in (3). The surjection is therefore an isomorphism. This proves (7), including its actual maps, without replacing the derived image by an image on homology.

## The precise error in commuting image with Tor

Let B be any graded S-module, retaining its actual S action. Put

$$
T_i=\operatorname{Tor}_i^S(A\otimes U,B),\qquad
N_i=\operatorname{Tor}_i^S(M_1,B).
$$

The two sequences in (1), with the second shifted by one, give natural maps

$$
T_i\xrightarrow{a_i}N_i\xrightarrow{b_i}T_i(1),
\qquad b_i a_i=\Omega_i.
\tag{8}
$$

The composition is the operator induced by the same scalar Omega. Let

$$
\partial_i:N_i\to\operatorname{Tor}_{i-1}^S(K,B),\qquad
\epsilon_i:\operatorname{Tor}_{i+1}^S(C(1),B)\to N_i
$$

be the connecting maps. Exactness gives

$$
\ker b_i=\operatorname{im}\epsilon_i,\qquad
\ker\partial_i=\operatorname{im}a_i.
\tag{9}
$$

Consequently the part of the M1 image not accounted for by the induced scalar operator is exactly

$$
\boxed{
\frac{\operatorname{im}b_i}{\operatorname{im}\Omega_i}
\cong
\frac{\operatorname{im}\partial_i}
{\partial_i(\operatorname{im}\epsilon_i)}.}
\tag{10}
$$

The other missing piece is $\ker b_i=\operatorname{im}\epsilon_i$ itself. Thus the two correction modules are the actual conormal quotient C and its scalar-Frobenius dual K. The exact matrix homotopy identifying scalar and body Omega actions on $T_i$ computes the middle map $\Omega_i$ in (8); it does not remove either correction in (9)--(10).

## The critical degree and eta complex

For the first higher factor, the critical degree used in the corrected-factor note is
$D=2h+4$ for $\mathcal F=M_1(h-1)$. It is physical degree

$$
D_1=D+2(h-1)=4h+2=4r-2
$$

for the unshifted $M_1$. On the relative open where the accepted scalar/body gap holds,
$\operatorname{Tor}_2^S(A,\Lambda W)_{D_1}=0$.
The first sequence of (1) therefore gives the concrete injection

$$
\boxed{
\operatorname{Tor}_2^S(M_1,\Lambda W)_{4r-2}
\hookrightarrow
\operatorname{Tor}_1^S(K,\Lambda W)_{4r-2}.}
\tag{11}
$$

Its image is the kernel of the next map to $\operatorname{Tor}_1^S(A\otimes U,\Lambda W)$. In particular the whole critical M1 second Tor is a genuine derived-image correction: it cannot be recovered from the zero source $T_2$ of (8) in that degree.

Resolution (7) makes the target of (11) explicit. At this total physical degree its adjacent body spaces are

$$
\begin{array}{c|c}
\text{Free term}&\text{Actual body degree}\\ \hline
\Lambda^2U&2h+4=q+3\\
U\otimes U&2h+2=q+1\\
\operatorname{Sym}^2U&2h=q-1\\
U\text{ in the higher summand}&2\\
U\text{ in the leftmost term}&0.
\end{array}
\tag{12}
$$

The maps are the literal symmetrization operator L, symmetric right multiplication by Omega, the Pfaffian term, and E from (5). In particular both low body terms in (12) are retained before passing to eta cohomology.

Finally the short exact sequences (1), their triangles, and the maps (8)--(10) can be applied to the **actual** complex $(\Lambda W,\eta\wedge-)$ with its S action. A degreewise free graph resolution, with graph-generator physical degree $2-q$, makes its differential have physical degree q exactly as in the accepted exterior-transfer setup. The conormal and kernel terms then retain their own eta differential and every connecting operation. Replacing that actual complex by its cohomology without its transfer data is not justified by (1) or (7).

On the initial eta-cohomology page the last two body slots in (12) vanish, since $H_\eta^0=H_\eta^2=0$. The remaining linear presentation is useful, but this page observation does not erase later corrections from those actual slots. The full noncanonical intersection still contains the pure-factor contraction and the separate inhomogeneous connecting contribution identified in [the next-Tor note](spin-compound-next-tor.md). No rank for either is inferred here.
