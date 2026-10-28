# Restriction between adjacent square maps

Date: 2026-10-28. Status: frozen. The restriction sequence, its polynomial connecting map, the head comparison, and the fixed tail detector below are proved. The rectangle-pairing implication to the origin defect remains separate. Independent review is pending. No finite parameter enumeration, numerical rank computation, or dimension-only identification is used.

The unit [entry](../ENTRY.md) was reread in full. The actual origin defect is from [source-origin-defect.md](source-origin-defect.md), and the collision-boundary injectivity used at the end is the accepted theorem in [highest-vector-pairing.md](highest-vector-pairing.md). This note does not reproduce the recurrence for that origin defect.

## The two square maps

Fix $n\ge2$ and put $N=n+1$. Use

$$
R_G=\mathbb C[g_0,\ldots,g_N],\qquad
S_C=\mathbb C[C_0,\ldots,C_{2N}],
\qquad
\alpha^G(C_r)=\sum_{i+j=r}g_i g_j,
$$

$$
R_F=\mathbb C[a_0,\ldots,a_n],\qquad
S_B=\mathbb C[B_0,\ldots,B_{2n}],
\qquad
\alpha^F(B_r)=b_r=\sum_{i+j=r}a_i a_j.
\tag{1}
$$

Set $u=g_N$ and $v=g_{N-1}$. Coefficient restriction $\rho_R$ sends $u$ to zero and $g_i$ to $a_i$ for $i<N$. Square-coordinate restriction $\rho_S$ sends $C_{2N-1},C_{2N}$ to zero and $C_r$ to $B_r$ for $r\le2N-2$. Let $\iota:S_B\hookrightarrow S_C$ be the specified lift using only those retained C coordinates.

The accepted critical maps are

$$
\alpha_N^G:(S_C)_N\xrightarrow{\sim}(R_G)_{2N},
\qquad
\alpha_{N-1}^F:(S_B)_{N-1}\xrightarrow{\sim}(R_F)_{2N-2}.
\tag{2}
$$

Write

$$
A_j^G=\alpha_j^G((S_C)_j),
\qquad
I_N^F=\ker\bigl(\alpha_N^F:(S_B)_N\to(R_F)_{2N}\bigr).
\tag{3}
$$

Ordinary degree in a square-coordinate ring is half the coefficient degree of its image. Jet weights are $\mathrm{wt}(g_i)=\mathrm{wt}(a_i)=i$ and $\mathrm{wt}(C_r)=\mathrm{wt}(B_r)=r$.

The two discarded coordinates have distinct actual vanishing orders:

$$
\boxed{\alpha^G(C_{2N-1})=2uv,\qquad
\alpha^G(C_{2N})=u^2.}
\tag{4}
$$

They are not replaced by two independent linear multiples of u.

## The exact restriction diagram

Let

$$
T_N=(C_{2N-1},C_{2N})(S_C)_{N-1}.
$$

Restriction gives the commuting diagram with exact rows

$$
\begin{array}{ccccccccc}
0&\longrightarrow&T_N&\longrightarrow&(S_C)_N&\xrightarrow{\rho_S}&(S_B)_N&\longrightarrow&0\\
&&\downarrow\alpha_T&&\downarrow\alpha_N^G&&\downarrow\alpha_N^F\\
0&\longrightarrow&u(R_G)_{2N-1}&\longrightarrow&(R_G)_{2N}&\xrightarrow{\rho_R}&(R_F)_{2N}&\longrightarrow&0.
\end{array}
\tag{5}
$$

The middle arrow is an isomorphism. The left arrow is injective, and its image is exactly

$$
\boxed{\alpha_T(T_N)=2uvA_{N-1}^G+u^2A_{N-1}^G.}
\tag{6}
$$

The right arrow is surjective: lift a lower coefficient polynomial to $R_G$, apply the inverse in (2), and restrict its C polynomial. Thus the snake lemma gives an actual isomorphism

$$
\boxed{
I_N^F\xrightarrow{\sim}
\frac{u(R_G)_{2N-1}}
{2uvA_{N-1}^G+u^2A_{N-1}^G}.}
\tag{7}
$$

Canceling u, which is injective on the polynomial ring, gives the useful form

$$
\boxed{
\partial_T:I_N^F\xrightarrow{\sim}\mathcal Q_N,
\qquad
\mathcal Q_N=
\frac{(R_G)_{2N-1}}
{vA_{N-1}^G+uA_{N-1}^G}.}
\tag{8}
$$

The denominator in (8) is the sum of the displayed two actual coefficient spaces. It has not been replaced by $(u,v)(R_G)_{2N-2}$. The harmless scalar two from (6) does not change that sum over $\mathbb C$.

The relations between the two image summands are controlled as well. Critical injectivity in (2) implies injectivity of every $\alpha_j^G$ for $j\le N$: multiply a putative kernel element by $C_0^{N-j}$ and use the integral domain $S_C$. The ordinary two-variable Koszul sequence for the tail coordinates therefore transports to

$$
0\longrightarrow A_{N-2}^G
\xrightarrow{h\mapsto(-u^2h,\,2uvh)}
(A_{N-1}^G)^2
\xrightarrow{(f,g)\mapsto2uvf+u^2g}
2uvA_{N-1}^G+u^2A_{N-1}^G
\longrightarrow0.
\tag{9}
$$

Thus (6) is an exact image description, including its correlated tail relation.

## The connecting map and its inverse

For $F\in I_N^F$, the polynomial $\alpha_N^G(\iota F)$ vanishes at $u=0$, so division by u is polynomial. With the sign convention of (7), the map is

$$
\boxed{
\partial_T(F)=
\left[\frac{\alpha_N^G(\iota F)}u\right]
\in\mathcal Q_N.}
\tag{10}
$$

Any other lift of F differs by $T_N$, and (6) changes (10) by its exact denominator. Conversely, for $h\in(R_G)_{2N-1}$,

$$
\boxed{
\partial_T^{-1}[h]
=\rho_S(\alpha_N^G)^{-1}(uh).}
\tag{11}
$$

The expression belongs to $I_N^F$ because its square substitution restricts to zero. If h changes by $2vf+ug$ with $f,g\in A_{N-1}^G$, the unique upper inverse changes by a tail-coordinate polynomial, so (11) is well defined. These maps are mutual inverses by (5).

All gradings are fixed. Before cancellation, (7) preserves jet weight. After cancellation, a weight-w relation F maps in (10) to a coefficient polynomial of degree $2N-1$ and jet weight $w-N$. The multiplication maps in (9) carry their literal coefficient-degree and jet-weight shifts from (4).

There is also a finite formula for the numerator in (10). Identify $R_G=R_F[u]$, with $v=a_n$, and set $a_i=0$ outside $0\le i\le n$. On the retained coordinates,

$$
\alpha^G(C_r)=b_r+2u a_{r-N}\qquad(0\le r\le2N-2).
$$

Since $\alpha_N^F(F)=0$, Taylor expansion in u gives

$$
\boxed{
\frac{\alpha_N^G(\iota F)}u
=\sum_{k=1}^{N}\frac{2^k u^{k-1}}{k!}
\sum_{r_1,\ldots,r_k=N}^{2N-2}
\left(\prod_{j=1}^k a_{r_j-N}\right)
\alpha_{N-k}^F
\left(\partial_{B_{r_1}}\cdots\partial_{B_{r_k}}F\right).}
\tag{12}
$$

Each term has coefficient degree $2N-1$ and jet weight $w-N$. Every derivative is taken from the same F. Formula (12) is an actual polynomial lift, not an arbitrary normal vector attached to an equation.

For a concrete uniform normalization, the first square equation $\mathcal R_N$ of [square-image-first-weight.md](square-image-first-weight.md) satisfies

$$
\alpha_N^G(\iota\mathcal R_N)=u g_0^{2N-1},
\qquad
\partial_T(\mathcal R_N)=[g_0^{2N-1}].
\tag{13}
$$

The displayed quotient class is nonzero because its denominator lies in $(u,v)R_G$. In particular the tail image in (6) is not the whole numerator of (7).

## The actual first normal quotient

Evaluation at $u=v=0$ kills the denominator of (8). It therefore gives a surjective map

$$
\boxed{
\mathcal B_N:I_N^F\twoheadrightarrow
\mathbb C[g_0,\ldots,g_{N-2}]_{2N-1},
\qquad
\mathcal B_N(F)=
\left.\frac{\alpha_N^G(\iota F)}u\right|_{u=v=0}.}
\tag{14}
$$

Surjectivity is constructive: for a polynomial h in the displayed target, equation (11) supplies an F with $\mathcal B_N(F)=h$. Its explicit first-normal formula is

$$
\mathcal B_N(F)
=2\left.
\sum_{r=N}^{2N-2}a_{r-N}
\alpha_{N-1}^F(\partial_{B_r}F)
\right|_{a_n=0}.
\tag{15}
$$

The full kernel is retained by the exact sequence

$$
0\longrightarrow
\frac{(u,v)(R_G)_{2N-2}}
{vA_{N-1}^G+uA_{N-1}^G}
\longrightarrow I_N^F
\xrightarrow{\mathcal B_N}
\mathbb C[g_0,\ldots,g_{N-2}]_{2N-1}
\longrightarrow0,
\tag{16}
$$

where the first arrow uses the inverse (11). In jet weight, that arrow adds N and $\mathcal B_N$ subtracts N, as specified after (11). Equation (14) is a quotient of the complete connecting map, not a replacement for it.

## The head-square comparison

The lower critical inverse in (2) defines a specified section of coefficient restriction:

$$
\sigma(W)=
\alpha_{N-1}^G\iota
(\alpha_{N-1}^F)^{-1}(\rho_R W),
\qquad W\in(R_G)_{2N-2}.
\tag{17}
$$

It lies in $A_{N-1}^G$ and has $\rho_R\sigma(W)=\rho_RW$. Consequently $(W-\sigma(W))/u$ is polynomial of coefficient degree $2N-3$.

Define the universal head defect

$$
\mathfrak X(W)=
\rho_S(\alpha_N^G)^{-1}(g_0^2W)
-B_0(\alpha_{N-1}^F)^{-1}(\rho_R W).
\tag{18}
$$

Its lower square substitution is zero. Using an upper lift of the difference in (18), rather than changing the prescribed section, yields

$$
\boxed{
\partial_T\mathfrak X(W)
=\left[g_0^2\frac{W-\sigma(W)}u\right]
\in\mathcal Q_N.}
\tag{19}
$$

Indeed the first upper inverse maps to $g_0^2W$, whereas the lift of its head term is $C_0\iota(\alpha_{N-1}^F)^{-1}(\rho_RW)$ and maps to $g_0^2\sigma(W)$. Their difference is a lift of (18), so (10) gives (19).

For $W=uV$, the lower restriction and the section in (17) are zero. Thus

$$
\boxed{\partial_T\mathfrak X(uV)=[g_0^2V].}
\tag{20}
$$

For an actual source Q and multiplier H of coefficient degree $n=N-1$, the origin defect is precisely $\Xi_Q(H)=\mathfrak X(QH)$. In particular, for every $\widetilde H\in(R_G)_{n-1}$,

$$
\boxed{
\Xi_Q(u\widetilde H)=0
\quad\Longleftrightarrow\quad
g_0^2Q\widetilde H\in
vA_{N-1}^G+uA_{N-1}^G.}
\tag{21}
$$

This is the exact tail-factorization condition. Replacing the right side by $(u,v)(R_G)_{2N-2}$ would weaken it.

## A fixed tail detector for every highest source

Suppose Q is a nonzero homogeneous source of coefficient degree n satisfying the actual highest equation $L_GQ=0$. The accepted collision-boundary injectivity theorem says

$$
Q|_{u=v=0}\ne0.
\tag{22}
$$

Indeed its first restriction $f=Q|_{u=0}$ is nonzero, and the same theorem gives $a_n\nmid f$. Choose the fixed multiplier

$$
H_*=g_N g_0^{n-1}=u g_0^{n-1}\in(R_G)_n.
$$

Equations (14), (20), and (22) now give

$$
\boxed{
\mathcal B_N\bigl(\Xi_Q(H_*)\bigr)
=g_0^{n+1}Q|_{u=v=0}\ne0,
\qquad\Xi_Q(H_*)\ne0.}
\tag{23}
$$

The nonzero product is taken in the polynomial ring $\mathbb C[g_0,\ldots,g_{N-2}]$. This proves that one specified tail multiplier detects every nonzero highest source in the origin-defect map. It uses the actual restriction quotient and the accepted source reconstruction; it does not assume the rectangle all-multiplier condition implies vanishing of this origin defect.

The remaining task is therefore still an operator comparison from the actual rectangle pairing to $\Xi$, or to its concrete normal quotient (23). No such implication, primitive-placement theorem, full rectangle injection, or RC conclusion is asserted here.
