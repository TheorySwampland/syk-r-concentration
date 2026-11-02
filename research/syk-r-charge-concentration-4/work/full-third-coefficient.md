# The full third coefficient and its first normal pairing

Date: 2026-11-01. Status: the complete third-coefficient block expansion and first-normal forms below are exact. They retain both the added offdiagonal coefficient and the second skew block, with every old source correction. They do not prove a nonzero or injective first-normal map on the surviving unequal-string classes.

The [entry](../ENTRY.md) was reread in full. Use the complete [cycle pairing reduction](cycle-pairing-reduction.md), preserving its full source lift. The actual [body cross kernel](body-cross-kernel.md) is an input. No finite physical-parameter rank is computed.

## Adding the second skew block

Let $U=X\oplus Y$, keep the actual Kronecker pencil $L(x,z):Y\to X$, and consider

$$
\Omega_{\Xi,\epsilon\Psi}
=\begin{pmatrix}
y\Xi&L\\
-L^{\mathsf T}&\epsilon y\Psi
\end{pmatrix},
\qquad
\Xi^{\mathsf T}=-\Xi,\quad\Psi^{\mathsf T}=-\Psi.
\tag{1}
$$

The parameter $\Xi$ is held fixed when taking the $\epsilon$ normal. The same actual body form $y$ occurs in both skew blocks.

Use the complete compound source decomposition

$$
\mathcal A=\Lambda^2X\otimes\mathcal B,
\quad
\mathcal E=X\otimes Y\otimes\mathcal B,
\quad
\mathcal F=\Lambda^2Y\otimes\mathcal B.
$$

Expansion of the ordinary exterior square gives exactly

$$
\boxed{
K_{\Xi,\epsilon\Psi}
=\begin{pmatrix}
P_\Xi&H_\Xi&D^*\\
H_\Xi^*&B+\epsilon C_{\Xi,\Psi}&\epsilon J_\Psi\\
D&\epsilon J_\Psi^*&\epsilon^2Q_\Psi
\end{pmatrix}.}
\tag{2}
$$

The new blocks are the actual products

$$
C_{\Xi,\Psi}=y^2(\Xi\otimes\Psi)
\quad\text{on }X\otimes Y,
\qquad
Q_\Psi=y^2\Lambda^2\Psi,
\tag{3}
$$

and the mixed map $J_\Psi:\Lambda^2Y\otimes\mathcal B\to(X\otimes Y)^*\otimes\mathcal B_+$ is specified by

$$
\boxed{
J_\Psi(u\wedge v)
=(Lu)\otimes(y\Psi v)-(Lv)\otimes(y\Psi u).}
\tag{4}
$$

All products in (3)–(4) mean actual body multiplication before any normalization. The remaining blocks are exactly those in the accepted cycle reduction. In particular $D,D^*,H_\Xi,P_\Xi$ acquire no $\Psi$ correction. The new $\mathcal E\mathcal E$ term is bilinear in the two skew parameters, while the $\mathcal F\mathcal F$ term is quadratic in $\Psi$.

For the signs, a cross source $x\wedge u$ maps to

$$
(y\Xi x-L^{\mathsf T}x)\wedge(Lu+\epsilon y\Psi u).
$$

Its new cross component is exactly $\epsilon y^2\Xi x\otimes\Psi u$, giving (3). Expanding a source $u\wedge v\in\Lambda^2Y$ gives (4). Self-adjointness of the ordinary compound supplies the transposed blocks in (2).

## The full first normal retains the old lift

Let $g=(a,e,f)$ and $g'=(a',e',f')$ be actual vectors in $\ker K_{\Xi,0}$. Under the fixed source-target body pairing, the first normal is

$$
\boxed{
\mathcal N^{(1)}_\Psi(g,g')
=\langle e,C_{\Xi,\Psi}e'\rangle
+\langle e,J_\Psi f'\rangle
+\langle f,J_\Psi^*e'\rangle.}
\tag{5}
$$

There is no $a$ term at first order and no $Q_\Psi$ term until second order. Formula (5) is the actual restriction of $\partial_\epsilon K|_{\epsilon=0}$ to its kernel, hence the self-adjoint first-normal obstruction.

For an old cross-kernel class represented in the reduced source by $(0,e)$, one must first have

$$
Be=0,\qquad H_0e=0.
$$

Choose the same complement $\mathcal A=\mathcal K\oplus\mathcal A_1$ as in the exact reduction. Its unique full lift is

$$
g_e=(0,e,-Te),
\qquad
T=(D|_{\mathcal A_1})^{*-1}H_\Xi|_{\mathcal A_1\times\mathcal E}.
\tag{6}
$$

The notation in (6) means solving the invertible $\mathcal F\to\mathcal A_1^*$ block for the remaining top equation. The sign is fixed by $H_\Xi e+D^*f=0$.

On two such lifted cross classes, (5) becomes the exact form

$$
\boxed{
\mathcal N^{(1)}_\Psi(g_e,g_{e'})
=\left\langle e,
\bigl(C_{\Xi,\Psi}-J_\Psi T-T^*J_\Psi^*\bigr)e'
\right\rangle.}
\tag{7}
$$

Thus testing only $y^2\Xi\otimes\Psi$ would omit both actual source corrections. Conversely, testing only the old mixed map $H_0$ would omit the new direct cross pairing entirely.

## What changes in the unequal-string obstruction

The old family tests a cross class through $B$ and $H_0$. Any dimension obstruction caused by the image of $H_0$ lying in a smaller body sector concerns those two maps. The new term $C_{\Xi,\Psi}$ acts directly on $\mathcal E\times\mathcal E$, and $J_\Psi$ pairs $\mathcal E$ with the retained $\mathcal F$ lift. Neither of these blocks is required by (2) to factor through the old balanced target of $H_0$.

Consequently the old codomain count by itself no longer supplies a kernel theorem for (1) with nonzero $\Psi$. The exact first-order test on the old surviving cross space is (7), paired also against all other old kernel vectors through (5).

This is a structural opportunity, not a rank conclusion. The three terms in (7) can cancel, and a form that vanishes on the cross space paired with itself can still have a nonzero pairing with other old kernel components. Proving survival or removal therefore requires the actual full normal pairing. No nonvanishing, positivity, or generic independence of its correlated blocks is assumed here.

## The offdiagonal coefficient and the complete block formula

Now allow an arbitrary actual offdiagonal third coefficient $\Gamma:Y\to X$ as well. Set

$$
M_\epsilon=L+\epsilon y\Gamma,
\qquad
\Omega_\epsilon=
\begin{pmatrix}
y\Xi&M_\epsilon\\
-M_\epsilon^{\mathsf T}&\epsilon y\Psi
\end{pmatrix}.
\tag{8}
$$

Here $\Xi$ remains the chosen base point, while $(\Gamma,\Psi)$ is one actual direction in the missing part of the third alternating coefficient. For a rectangular matrix $M$, write $D(M)^*=\Lambda^2M$, and use $H_\Xi(M)$ and $B(M)$ for its actual mixed and cross blocks. The entire ordinary compound is

$$
\boxed{
K_\epsilon=
\begin{pmatrix}
P_\Xi&H_\Xi(M_\epsilon)&D(M_\epsilon)^*\\
H_\Xi(M_\epsilon)^*&B(M_\epsilon)+\epsilon C_{\Xi,\Psi}
&\epsilon J_\Psi(M_\epsilon)\\
D(M_\epsilon)&\epsilon J_\Psi(M_\epsilon)^*&\epsilon^2Q_\Psi
\end{pmatrix}.}
\tag{9}
$$

This retains every quadratic term: $D(M_\epsilon)$ and $B(M_\epsilon)$ contain their actual $\Gamma^2$ terms, while $\epsilon J_\Psi(M_\epsilon)$ contains its actual $\epsilon^2\Gamma\Psi$ term. All blocks use the same $\Gamma$, $\Psi$, $\Xi$, and $L$.

For explicit first derivatives, put

$$
\dot H_\Gamma=H_\Xi(y\Gamma),
\qquad
\dot D_\Gamma^*(u\wedge v)
=(y\Gamma u)\wedge(Lv)+(Lu)\wedge(y\Gamma v).
\tag{10}
$$

The cross block is determined on a simple source by

$$
B(M)(x\otimes u)=(Mu)\otimes(M^{\mathsf T}x).
$$

Thus its actual derivative is

$$
\boxed{
\dot B_\Gamma(x\otimes u)
=(y\Gamma u)\otimes(L^{\mathsf T}x)
+(Lu)\otimes(y\Gamma^{\mathsf T}x).}
\tag{11}
$$

Every body product in (10)--(11) is taken in the complete target quotient. No independent perturbation is assigned to the two appearances of $\Gamma$.

The full first derivative of (9) is therefore

$$
\boxed{
\dot K_{\Gamma,\Psi}=
\begin{pmatrix}
0&\dot H_\Gamma&\dot D_\Gamma^*\\
\dot H_\Gamma^*&\dot B_\Gamma+C_{\Xi,\Psi}&J_\Psi\\
\dot D_\Gamma&J_\Psi^*&0
\end{pmatrix}.}
\tag{12}
$$

Its pairing on the **entire** old kernel is the actual full first normal. In particular, old kernel vectors with a nonzero $\mathcal A$ component must retain the $\dot H_\Gamma$ and $\dot D_\Gamma$ terms.

## The offdiagonal normal on the actual no-go lift

The [mixed-interface obstruction](cycle-mixed-interface.md) proves that every top-only $\Xi$ has a nonzero space

$$
\mathcal N_\Xi=\ker B\cap\ker H_0(\Xi)
$$

of genuine reduced cross classes, including the uniformly bounded unequal-string contribution. Its actual full source is $g_e=(0,e,-Te)$ from (6); this lift generally moves with $\Xi$.

If only $\Gamma$ varies, restriction of (12) to two such **full lifted** vectors gives

$$
\boxed{
\mathcal N^{(1)}_\Gamma(g_e,g_{e'})
=\langle e,\dot B_\Gamma e'\rangle.}
\tag{13}
$$

This cancellation follows from the block positions, not from discarding the old lift. Every derivative involving $\dot H_\Gamma$ or $\dot D_\Gamma$ pairs with a leading $\mathcal A$ component, and both such components are zero. There is no first-order $\mathcal E\mathcal F$ or $\mathcal F\mathcal F$ term for an offdiagonal variation alone. Thus the $T$ corrections genuinely drop out of this restricted form.

For a simultaneous direction $(\Gamma,\Psi)$, the complete restricted normal is

$$
\boxed{
\mathcal N^{(1)}_{\Gamma,\Psi}(g_e,g_{e'})
=\left\langle e,
\bigl(\dot B_\Gamma+C_{\Xi,\Psi}
-J_\Psi T-T^*J_\Psi^*\bigr)e'\right\rangle.}
\tag{14}
$$

Equation (13) supplies a simpler concrete operator than the bottom-only expression (7): the two appearances of the rectangular coefficient remain correlated, but no inverse $D^*$ or $\Xi$-dependent source repair occurs inside the restricted operator. Its domain $\mathcal N_\Xi$ still depends on the chosen $\Xi$. The next section shows that this simpler operator has an exact first-order obstruction on the entire unequal-string space.

Neither (13) nor (14) is the full old-kernel normal unless that old kernel has already been proved to consist of these cross lifts. A nondegenerate restriction would obstruct these particular leading classes, but possible cancellation against other old kernel components must be controlled before drawing a complete generic-rank conclusion. No such decoupling or rank theorem is asserted here.

## The offdiagonal self-normal vanishes on every unequal string

Let $\mathcal U\subset\mathcal E$ be the complete sum of the unequal-CI cross kernels from the [cross-kernel classification](body-cross-kernel.md). Introduce the actual first directional map

$$
\mathsf T_L=(L^{\mathsf T}\otimes I_Y):
X\otimes Y\otimes\mathcal B
\longrightarrow Y\otimes Y\otimes\mathcal B_{\rm mid}.
\tag{15}
$$

In the auxiliary polynomial convention this is precisely $x\partial_{a_0}+z\partial_{a_1}$, with the untouched $Y$ polynomial retained. The unequal-string classification proves

$$
\boxed{\mathcal U\subseteq\ker\mathsf T_L.}
\tag{16}
$$

Indeed, on every unequal CI the larger-variable multiplication is an isomorphism between the critical and middle degree. The classified transport family solves the normalized directional derivative itself. Undoing that actual graded isomorphism gives (16) before the second multiplication. Thus (16) is stronger than $B\mathcal U=0$.

Let $\tau_Y$ exchange the two $Y$ factors, and include the actual middle-body Frobenius form in its pairing. The cross block has the exact Gram factorization

$$
\boxed{B(L)=\mathsf T_L^*\tau_Y\mathsf T_L,}
\tag{17}
$$

up to the fixed harmless orientation sign already permitted in the cycle reduction. On a simple tensor, the right side sends $x\otimes u$ to $(Lu)\otimes(L^{\mathsf T}x)$, proving the formula with the convention of (11).

For $L_\epsilon=L+\epsilon y\Gamma$, differentiating (17) gives

$$
\dot B_\Gamma
=\dot{\mathsf T}_\Gamma^*\tau_Y\mathsf T_L
+\mathsf T_L^*\tau_Y\dot{\mathsf T}_\Gamma.
$$

Both terms vanish when paired between two vectors of $\mathcal U$, by (16). Therefore

$$
\boxed{
\langle e,\dot B_\Gamma e'\rangle=0
\quad(e,e'\in\mathcal U),
\qquad
\mathcal N^{(1)}_\Gamma(g_e,g_{e'})=0
\quad(e,e'\in\mathcal N_\Xi\cap\mathcal U).}
\tag{18}
$$

This holds for every actual offdiagonal direction $\Gamma$. It is a structural first-order vanishing statement, not a failed choice of one direction.

Equation (18) does not prove that these classes survive the full first normal: pairing with other old kernel components can still be nonzero. Nor does it imply survival at higher order. The bottom-block direction has a different behavior, made explicit next.

## The bottom normal on unequal strings has no lift correction

The same first-factor vanishing (16) simplifies the bottom direction for a different reason. Its $\mathcal E\to\mathcal F^*$ block is the alternating product of $L^{\mathsf T}$ on the $X$ factor with $y\Psi$ on the $Y$ factor. On a simple source its ordinary exterior-square expression is

$$
J_\Psi^*(x\otimes u)
=-(L^{\mathsf T}x)\wedge(y\Psi u),
\tag{19}
$$

with the fixed auxiliary-dual identifications of (2). Thus it factors through $\mathsf T_L$ in (15), and

$$
\boxed{J_\Psi^*\mathcal U=0\quad\text{for every }\Psi.}
\tag{20}
$$

Consequently both correction terms in (7) vanish when paired between two unequal-string classes: one vanishes by (20), and the other by its Frobenius transpose. For the genuine lifted no-go sources this proves

$$
\boxed{
\mathcal N^{(1)}_\Psi(g_e,g_{e'})
=\langle e,y^2(\Xi\otimes\Psi)e'\rangle,
\qquad e,e'\in\mathcal N_\Xi\cap\mathcal U.}
\tag{21}
$$

The sign of the direct term is exactly the convention in (3). A fixed global orientation change would not alter its rank. Equation (21) is obtained after retaining the full lift (6) and proving that both corrections vanish. It is not the invalid replacement of (7) by its direct term on an arbitrary old kernel.

The first normal in an offdiagonal direction is zero on this space by (18), whereas the bottom direction is the concrete pairing (21). Its remaining coefficients are still correlated: the same chosen $\Xi$ determines the actual domain $\mathcal N_\Xi$ and the $\Xi$ factor in (21); $\Psi$ is one actual alternating matrix acting on the whole $Y$ factor. The body $y^2$ action must retain every intermediate CI component and quotient.

The rank of (21), its possible common radical over $\Psi$, and its coupling to the rest of the old kernel are not determined here. These are the next actual first-order conditions. Neither the direct tensor expression nor the freedom to vary $\Psi$ makes its entries independent.
