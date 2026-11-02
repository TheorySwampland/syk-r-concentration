# Deeper normalized commutators and the exact depth-two rank

Date: 2026-11-01. Status: the all-depth adjoint identities, exact two-depth radical recursion, and depth-two rank below have complete derivations, pending independent review. They concern the actual normalized body operators, with all primitive multiplicities retained. Their identification with successive repaired axial Schur complements remains a separate task.

The unit [entry](../ENTRY.md) was reread in full. The actual defect factorization is [body-depth-defect.md](body-depth-defect.md), and the complete binary primitive module is [body-middle-quotient.md](body-middle-quotient.md). The proof does not assume that a hidden binary group action preserves the actual body pairing. No finite physical-parameter enumeration or numerical rank calculation is used.

## Full primitive space at every depth

Fix $M=M_{s,2c}$, with $s\ge0,c\ge1$, and put $m=s+c$, $p=s+1$. Let $e=y$, $[e,f]=H_y$, with the actual Hermitian normalization $f=4y^\dagger$. For $0\le a\le m$, let

$$
V_a\subset M_{m-a}
$$

be the lowest-weight space of the Lefschetz spin-$a$ strings. Raising identifies it with the actual top annihilator degree:

$$
e^{2a}:V_a\xrightarrow{\sim}N_{m+a},
\qquad N=\operatorname{Ann}_M(y).
\tag{1}
$$

In particular $V_0=P$ is the middle primitive space. On $\mathcal B_j=M_{m-j}$, put

$$
T_i^{(j)}=(e^{2j})^{-1}e^{2j-1}i,
\qquad C_j=[T_x^{(j)},T_z^{(j)}].
$$

Let $\Pi_{j-1}:M_{m-j+1}\to V_{j-1}$ be the projection along $e\mathcal B_j$, and define

$$
\boxed{
L_i^{(j)}=\Pi_{j-1}i,
\qquad
R_i^{(j)}=(e^{2j})^{-1}i e^{2j-2}|_{V_{j-1}}.}
\tag{2}
$$

The image of $R_i^{(j)}$ lies in $V_j$. With $R^{(j)}=(R_x^{(j)},R_z^{(j)})$, $L^{(j)}=(L_x^{(j)},L_z^{(j)})^{\mathsf T}$ and $\mathsf J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, the actual defect identity is

$$
\boxed{C_j=R^{(j)}\mathsf J L^{(j)}.}
\tag{3}
$$

It is zero on every Lefschetz spin $J\ge j+1$, and its image is in $V_j$. All ranks below are therefore ranks of this lowest-spin part.

## Exact Hermitian and Frobenius adjoint

Write $G_x=E$, $G_z=F$, $U_i=[f,G_i]$. The actual $\mathfrak{sp}_4$ brackets are

$$
[e,U_i]=2G_i,\qquad [e,[e,U_i]]=-2i,\qquad
[e,[e,[e,U_i]]]=0.
$$

For $v\in V_{j-1}$, only the second commutator contributes to $e^{2j}U_iv$, because $e^{2j-1}v=0$. Thus

$$
e^{2j}U_iv=-2j(2j-1)i e^{2j-2}v,
$$

and consequently

$$
\boxed{R_i^{(j)}=-\frac{U_i}{2j(2j-1)}\bigg|_{V_{j-1}}.}
\tag{4}
$$

The actual exterior metric gives $E^\dagger=F$, $U_x^\dagger=4z$, and $U_z^\dagger=4x$. The projection $\Pi_{j-1}$ is Hermitian-orthogonal, since its range is the kernel of $f$ and its complementary summand is the image of $e$. Hence

$$
\boxed{
(R_x^{(j)})^\dagger=-\frac{2}{j(2j-1)}L_z^{(j)},
\qquad
(R_z^{(j)})^\dagger=-\frac{2}{j(2j-1)}L_x^{(j)}.}
\tag{5}
$$

These are the actual all-depth constants; they are not obtained by assigning a new invariant metric to the binary presentation.

For the distinct Frobenius pairing, use

$$
g_a(u,v)=\langle u,e^{2a}v\rangle
\quad\text{on }V_a.
\tag{6}
$$

It is nondegenerate. Literal multiplication and primitive orthogonality give, without an extra normalization factor,

$$
\boxed{(R_i^{(j)})^*=L_i^{(j)},}
\tag{7}
$$

where $*$ is the adjoint between $g_{j-1}$ and $g_j$. Indeed, $g_j(u,R_i^{(j)}v)=\langle iu,e^{2j-2}v\rangle$, and the projection of $iu$ along $e\mathcal B_j$ does not change this pairing.

Combining (3) and (5), the deeper commutator is Hermitian for the actual positive metric:

$$
\boxed{
C_j=\frac{j(2j-1)}2
\left(R_x^{(j)}(R_x^{(j)})^\dagger
-R_z^{(j)}(R_z^{(j)})^\dagger\right).}
\tag{8}
$$

It is simultaneously skew-adjoint for the Frobenius form, as required by the normalized multiplication definition. Formula (8) is a difference of two positive operators; it does not assert definiteness or full rank.

## The actual binary kernel in the free range

For $0\le a\le c$, the accepted binary resolution gives

$$
N_{m+a}=T_aP\oplus T_{a-1}Q,
\qquad T=\mathbb C[x,z],\qquad
\dim V_a=(2a+1)p.
\tag{9}
$$

Every displayed multiplication map is injective, and there are no binary relations in these degrees. Consequently, for $2\le j\le c$, the ordinary two-variable Koszul relation gives the exact sequence

$$
\boxed{
0\longrightarrow V_{j-2}
\xrightarrow{\ \iota_j\ }V_{j-1}\oplus V_{j-1}
\xrightarrow{\ R^{(j)}\ }V_j
\longrightarrow0,}
\tag{10}
$$

where

$$
\iota_j(v)=
\left(R_z^{(j-1)}v,-R_x^{(j-1)}v\right).
\tag{11}
$$

There is no missing Lefschetz scalar: applying $e^{2j}$ to the composite in (10) gives $xz e^{2j-4}v-zx e^{2j-4}v=0$, and the identifications (1) turn (10) into the literal binary sequence. Its dimensions are $(2j-3)p\to2(2j-1)p\to(2j+1)p$.

## Symplectic reduction determines the deeper radical

For $\ell\ge1$ define an operator on $V_{\ell-1}$ by

$$
S_\ell=L_x^{(\ell)}R_z^{(\ell)}
-L_z^{(\ell)}R_x^{(\ell)}.
\tag{12}
$$

It is skew-adjoint for $g_{\ell-1}$ and preserves flavor weight. Equip $V_{j-1}^2$ with the nondegenerate alternating form whose matrix relative to the direct-sum Frobenius pairing is $\mathsf J^{-1}$. Its pullback through (11) has matrix

$$
\iota_j^*\mathsf J^{-1}\iota_j
=L_x^{(j-1)}R_z^{(j-1)}-L_z^{(j-1)}R_x^{(j-1)}
=S_{j-1}.
\tag{13}
$$

Because $R^{(j)}$ is surjective, its adjoint is injective and has image equal to the Frobenius orthogonal complement of $\ker R^{(j)}$. The map

$$
v\longmapsto\mathsf J(R^{(j)})^*v
$$

therefore identifies $\ker C_j$ with the radical of the restricted alternating form on $\ker R^{(j)}$. Combining this with (10)–(13) proves the exact free-range reduction

$$
\boxed{
\ker(C_j|_{V_j})\cong\ker S_{j-1},
\qquad
\operatorname{rank}(C_j|_{V_j})
=(2j+1)p-\dim\ker S_{j-1}
\quad(2\le j\le c).}
\tag{14}
$$

In particular the rank is at least $4p$ in this range. The reduction uses the actual pairing and actual binary maps; equal Hilbert functions alone would not prove (13) or (14).

## Exact rank at depth two

At depth one, $V_0=P$. The already derived primitive identity is

$$
L_i^{(1)}R_k^{(1)}=-\Pi G_iG_k|_P.
$$

Since $[E,F]=H$ and $H$ preserves $P$, it gives the exact normalization

$$
\boxed{S_1=-H|_P.}
\tag{15}
$$

The flavor character of $P$ is $D_s(t)=\sum_{a=0}^s t^{2s-4a}$. Its zero-weight space has dimension one when $s$ is even and zero when $s$ is odd. Equations (14)–(15) give:

**Theorem.** For every $s\ge0,c\ge2$,

$$
\boxed{
\operatorname{rank}(C_2|_{V_2})
=5(s+1)-\varepsilon_s,
\qquad
\dim\ker(C_2|_{V_2})=\varepsilon_s,
\quad
\varepsilon_s=\begin{cases}1,&s\text{ even},\\0,&s\text{ odd}.
\end{cases}}
\tag{16}
$$

When present, the one-dimensional kernel has flavor weight zero. This follows directly by tracking the weights in (11) and the radical identification, so it is not merely a parity count. On the complete depth-two source $M_{m-2}$, every $J\ge3$ component is additionally killed by the established support theorem; the rank in (16) is unchanged.

The depth-one rank is $2(s+1)$, as previously proved. The deeper operator $S_{j-1}$ in (14) is not automatically the previous normalized commutator, and no such replacement is made.

## Exact pullback in terms of the preceding normalized commutator

For $1\le\ell<m$, the operator (12) has the more explicit universal form

$$
\boxed{
S_{\ell+1}=\frac{\ell^2 C_\ell-H}{(\ell+1)^2}
\quad\text{on }V_\ell.}
\tag{17}
$$

Here $C_\ell$ is the actual depth-$\ell$ normalized commutator restricted to its lowest spin. This is not a replacement by a hidden binary group operator.

To prove (17), put $Q_\ell=fe$ on $M_{m-\ell}$. Its spin-$J$ eigenvalue is

$$
q_J=(J+\ell)(J-\ell+1).
$$

The actual normalized multiplier satisfies $T_i^{(\ell)}(eu)=iu$. Combining this with $eT_i^{(\ell)}=(1-\Pi_{\ell-1})i$ and $[f,i]=-2G_i$ gives

$$
\boxed{[Q_\ell,T_i^{(\ell)}]+2\ell T_i^{(\ell)}=-2G_i.}
\tag{18}
$$

The flavor operators $E,F$ are the weight-zero components of actual Lefschetz spin-one tensors, so from the lowest available spin $\ell$ only spins $\ell$ and $\ell+1$ occur. On these two blocks, equation (18) says

$$
T_i^{(\ell)}\big|_{\ell\to\ell}=-\frac{G_i^{00}}\ell,
\qquad
T_i^{(\ell)}\big|_{\ell\to\ell+1}=-\frac{G_i^{+}}{2\ell+1},
\qquad
T_i^{(\ell)}\big|_{\ell+1\to\ell}=G_i^{-}.
\tag{19}
$$

The superscripts denote the literal projections at weight $-2\ell$; no reduced coefficients are chosen independently.

Their relation to the primitive creation maps is exact. For $v\in V_\ell$, one has $fG_iv=U_iv$, while $f$ on the next spin's first raised line is $2(\ell+1)$. Hence

$$
G_i^+v=\frac{eU_iv}{2\ell+2}.
$$

For $w\in V_{\ell+1}$, the relation $G_ie=eG_i+i$ gives $G_i^-(ew)=L_i^{(\ell+1)}w$. Using (4) therefore yields

$$
\boxed{
E^-F^+-F^-E^+=-(2\ell+1)S_{\ell+1}.}
\tag{20}
$$

Put $D_\ell=[E^{00},F^{00}]$. Projecting the actual commutator of the normalized multipliers using (19), and separately projecting $[E,F]=H$, gives

$$
C_\ell=\frac{D_\ell}{\ell^2}+S_{\ell+1},
\qquad H=D_\ell-(2\ell+1)S_{\ell+1}.
$$

Eliminating $D_\ell$ proves (17). At $\ell=0$, the separate primitive calculation (15) gives $S_1=-H$, consistent with interpreting the term $\ell^2C_\ell$ as zero.

Substitution into the symplectic reduction (14) proves the complete recursive radical formula

$$
\boxed{
\ker(C_j|_{V_j})\cong
\ker\left((j-2)^2C_{j-2}-H\right)\big|_{V_{j-2}}
\qquad(2\le j\le c).}
\tag{21}
$$

For $j=2$, the first term on the right is zero and (21) is exactly the proved depth-two theorem. For higher $j$, it retains the full shifted spectrum of the preceding actual commutator on each flavor multiplicity space. No scalarization of that operator is implied.

## Equivalent actual-metric formula

The primitive creation formula (4) gives

$$
\boxed{
S_\ell=-\frac1{2\ell(2\ell-1)}
\Pi_{\ell-1}(xU_z-zU_x)|_{V_{\ell-1}}.}
\tag{22}
$$

For the actual neutral quadratic operator $\mathsf Q=zE-xF$,

$$
[f,\mathsf Q]=2H-(xU_z-zU_x).
$$

Thus an equivalent expression is

$$
\boxed{
S_\ell=
\frac{\Pi_{\ell-1}[f,\mathsf Q]|_{V_{\ell-1}}-2H}
{2\ell(2\ell-1)}.}
\tag{23}
$$

At $\ell=1$, the first numerator term vanishes and (23) recovers (15). At larger depth it records the diagonal Lefschetz-spin compression of the neutral quadratic operator. Equation (17) determines that compression in terms of the actual preceding normalized commutator; the top binary module by itself would not justify replacing it by a scalar.

There is also an exact actual-metric form:

$$
S_\ell=\frac{\ell(2\ell-1)}2
\left((R_x^{(\ell)})^\dagger R_x^{(\ell)}
-(R_z^{(\ell)})^\dagger R_z^{(\ell)}\right).
\tag{24}
$$

Neither (23) nor (24) identifies the Gram matrices with a separately normalized hidden binary group metric. The shifted spectra in (21), and the independent bridge to the repaired axial Schur complements, remain actual algebraic obligations.

## A compatible free-range detector

The accepted [two-plane theorem](body-middle-two-plane.md) gives no nonzero element killed by two independent linear forms in degree below $m+c$. If $T_x^{(j)}a=\alpha a$ and $T_z^{(j)}a=\beta a$, then $e^{2j-1}a\ne0$ is killed by $x-\alpha y,z-\beta y$ and has degree $m+j-1$. Therefore the two normalized operators have no common eigenvector for every $1\le j\le c$. In particular no nonzero common invariant subspace is contained in $\ker C_j$ in that range.

This detector is compatible with the small radical in (16), but does not identify all detector words with actual repaired Schur coefficients. The entire note concerns full body operators, with every symplectic multiplicity retained. No all-depth axial injection or RC conclusion is inferred from these ranks alone.
