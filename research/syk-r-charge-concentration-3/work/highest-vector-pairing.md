# Highest-source reconstruction and the full multiplier pairing

Date: 2026-10-28. Status: the exact highest-source characterization, collision-boundary injectivity, full multiplier reduction, and truncated-unit product rule below are proved. The finite pairing is not proved faithful on every nonzero highest source. The unit entry was reread in full. No finite parameter instance or numerical rank was used.

The actual Borel covariance is the frozen result in [descended-transgression-residue.md](descended-transgression-residue.md). The bounded first-collision sufficiency theorem is the accepted result in [descent-intersection.md](descent-intersection.md). The latter uses its stated Wronskian Koszul-module theorem with the exact collision differential already matched there.

## The actual highest source

Fix $n\ge2$ and put $N=n+1$. Retain

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

The actual degree-n square map is an isomorphism $\alpha_n:S_n\to R_{2n}$. Define

$$
\mathsf L_a=\sum_{j=1}^{n}(n-j+1)a_{j-1}\partial_{a_j},
\qquad
\mathsf U_a=\sum_{j=1}^{n}a_{j-1}\partial_{a_j},
$$

$$
\mathsf M_a=\mathsf L_a+\mathsf U_a
=\sum_{j=1}^{n}(n-j+2)a_{j-1}\partial_{a_j},
$$

$$
\mathsf L_g=\sum_{j=1}^{n+1}(n-j+2)g_{j-1}\partial_{g_j}.
\tag{1}
$$

For a source $Q(g_0,\ldots,g_N)$ homogeneous of coefficient degree n, use the complete incidence

$$
G_j(a,x)=a_j-xa_{j-1},\qquad
P_Q(a,x)=Q(G(a,x))=\sum_{r=0}^{n}f_r(a)x^r,
\tag{2}
$$

with missing a-indices zero. Suppose $\mathsf L_gQ=0$, and put $f=f_0=Q(a_0,\ldots,a_n,0)$. The exact incidence identity is

$$
\mathsf L_aP_Q=(\mathsf L_gQ)(G)+\partial_xP_Q.
$$

Consequently

$$
\boxed{P_Q(a,x)=e^{x\mathsf L_a}f,
\qquad f_r=\frac{\mathsf L_a^rf}{r!},
\qquad \mathsf L_a^{n+1}f=0.}
\tag{3}
$$

The sign in the exponential is positive. The alternating sign enters only in the normalized moment-row coefficient

$$
\boxed{c_r=\frac{(-1)^r\mathsf L_a^rf}{(2n)_{\underline r}},
\qquad0\le r\le n.}
\tag{4}
$$

In particular, $f=0$ would give $P_Q=0$ and then $Q=0$. Restriction to $g_N=0$ is therefore injective on this highest-source space.

## An exact source criterion

**Theorem.** A homogeneous $f\in R_n$ is the restriction of a unique source Q in (2) satisfying $\mathsf L_gQ=0$ if and only if

$$
\boxed{\mathsf L_a^{n+1}f=0,
\qquad a_n\mid\mathsf M_af.}
\tag{5}
$$

Both conditions refer to the complete coefficient polynomial f.

**Proof.** Given a highest Q, equation (3) proves the first condition. For the second, consider a retained root y and the distinguished root x. On their collision at $x=y=0$, variation of y gives

$$
\partial_y f=-\mathsf U_af\pmod{a_n}.
$$

Indeed, differentiating the coefficients of a degree-n form after inserting the root y gives $\partial_y a_j=-a_{j-1}$ at $y=0$, where $a_n=0$. The distinguished derivative at $x=0$ is $\mathsf L_af$. Thus the collision jet $\partial_x-\partial_y$ is exactly $\mathsf M_af$ modulo $a_n$. Full source symmetry makes it zero, giving the divisibility in (5).

Conversely, form $P=e^{x\mathsf L_a}f$. A coefficient polynomial of degree n is a symmetric polynomial in the retained roots, separately of degree at most n. Translation preserves those individual bounds. The nilpotence condition in (5) gives the same degree bound in x, so P belongs to the complete bounded parabolic source of the first-collision theorem.

In root coordinates, $\mathsf L_a$ is minus simultaneous translation differentiation in the retained roots. Hence $P(Y,x)=f(Y_1-x,\ldots,Y_n-x)$ on the monic chart, with the homogeneous leading-coefficient factor retained. This is translation invariant in all its root variables. The second condition in (5) kills its first collision jet at $x=y=0$. Translation moves that vanishing to every collision $x=y=t$, and retained-root symmetry supplies every distinguished collision.

The accepted bounded first-collision sufficiency theorem now makes P fully symmetric in its $n+1$ roots. Its individual width n gives a homogeneous coefficient source Q of degree n, and translation invariance gives $\mathsf L_gQ=0$. Uniqueness follows from root-incidence injectivity and (3). $\square$

Thus nilpotence by itself is insufficient. The divisibility in (5) imposes the missing full symmetric reconstruction; it is not an optional boundary condition.

There is a complete coefficient reconstruction in the last source coefficient. Write

$$
Q(g)=\sum_{k=0}^{n}g_N^kq_k(g_0,\ldots,g_n),\qquad q_0=f.
$$

The highest equation gives, without omitting any derivative of a denominator,

$$
\boxed{q_{k+1}=-\frac{\mathsf M_aq_k}{(k+1)a_n},
\qquad
q_k=\frac{(-1)^k}{k!}
\left(a_n^{-1}\mathsf M_a\right)^k f.}
\tag{6}
$$

For an f satisfying (5), all expressions in (6) are polynomial, have coefficient degree $n-k$, and terminate. This follows from the proved existence of Q, not from treating $a_n^{-1}$ as commuting with $\mathsf M_a$. For example,

$$
q_1=-\frac{\mathsf M_af}{a_n},\qquad
q_2=\frac{a_n\mathsf M_a^2f-2a_{n-1}\mathsf M_af}{2a_n^3}.
\tag{7}
$$

The second term in the numerator of $q_2$ is essential.

## Collision-boundary restriction is injective

**Theorem.** Every nonzero f satisfying (5) obeys

$$
\boxed{a_n\nmid f.}
\tag{8}
$$

Equivalently, the restriction $f\mapsto f|_{a_n=0}$ is injective on the full highest-source space.

**Proof.** Suppose $a_n\mid f$. Then $P_Q(Y,0)=f(Y)$ vanishes whenever one retained root is zero. Translation invariance makes $P_Q$ vanish whenever that root equals the distinguished root. Full symmetry then gives vanishing on every root diagonal $X_i=X_j$.

For a symmetric polynomial, vanishing on one diagonal forces divisibility by its square: use the difference coordinate $X_i-X_j$, in which the polynomial is even. The distinct diagonal factors are relatively prime, so

$$
\prod_{i<j}(X_i-X_j)^2\mid P_Q.
$$

The divisor has degree $2n$ in each of the $n+1$ variables, while $P_Q$ has individual degree at most n. Thus $P_Q=0$, and then $Q=f=0$. $\square$

Already the first jet in (5) shows that $a_n\mid f$ would force $a_n^2\mid f$: write $f=a_nv$ and reduce $\mathsf M_af=2a_{n-1}v+a_n\mathsf M_av$ modulo $a_n$. The full collision argument is what upgrades this double vanishing to zero uniformly in the complete box.

Equation (8) gives a precise sufficient detection target: an all-lift kernel theorem forcing $a_n\mid f$ on the source (5) would prove that kernel zero. No such implication is asserted here. In particular, ordinary exactness of $z_Q$ alone has not been shown to force this divisibility.

## The actual all-multiplier pairing

For f satisfying (5), the complete normalized lift is exactly

$$
\boxed{
\Phi_f(h)=\Theta_h(Q)=
\sum_{r=0}^{n}
\frac{(-1)^rB_r}{(2n)_{\underline r}}
\alpha_n^{-1}\bigl(h\mathsf L_a^rf\bigr),
\qquad h\in R_n.}
\tag{9}
$$

Every multiplication in (9) precedes the actual inverse $\alpha_n^{-1}$. Moving a coefficient function outside that inverse would change the operator.

The full multiplier condition can equivalently be recorded by the single polynomial with auxiliary variables $\lambda_0,\ldots,\lambda_n$,

$$
\mathcal P_f(B,\lambda)=
\sum_{r=0}^{n}\frac{(-1)^rB_r}{(2n)_{\underline r}}
\alpha_n^{-1}\left(
\left(\sum_{j=0}^{n}\lambda_j a_j\right)^n\mathsf L_a^rf\right).
\tag{10}
$$

Pure n-th powers span $R_n$ in characteristic zero. Thus $\mathcal P_f=0$ is equivalent to $\Phi_f(h)=0$ for every h, with all multiplier correlations retained.

## A complete opposite-weight multiplier test

Define

$$
\mathsf D_a=\sum_{j=0}^{n-1}(j+1)a_{j+1}\partial_{a_j},\qquad
\mathsf L_B=\sum_{r=1}^{2n}(2n-r+1)B_{r-1}\partial_{B_r}.
$$

The proved opposite Borel identity specializes, because $\mathsf L_gQ=0$, to

$$
\boxed{\mathsf L_B\Phi_f(h)=\Phi_f(\mathsf L_ah).}
\tag{11}
$$

**Proposition.** For a highest source satisfying (5),

$$
\boxed{\Phi_f(h)=0\text{ for all }h\in R_n
\quad\Longleftrightarrow\quad
\Phi_f(h_-)=0\text{ for all }h_-\in R_n\cap\ker\mathsf D_a.}
\tag{12}
$$

**Proof.** The coefficient actions form the ordinary finite-dimensional $\mathfrak{sl}_2$ representation on $R_n$. Decompose it into irreducible summands. Each summand is spanned by the powers of $\mathsf L_a$ applied to its opposite-weight vector in $\ker\mathsf D_a$. Consequently

$$
R_n=\operatorname{span}\{\mathsf L_a^kh_-:
h_-\in R_n\cap\ker\mathsf D_a,\ k\ge0\}.
$$

Iterating (11) transfers each such power to $\mathsf L_B^k$ on the output. Vanishing on the complete opposite-weight space therefore gives vanishing on all multipliers. The converse is immediate. $\square$

This is a reduction of the entire multiplier space. It does not replace it by one selected covariant or assume stability of the source kernel under $\mathsf D_g$. If the full pairing has any nonzero detector, (12) shows that some detector can be chosen in $\ker\mathsf D_a$.

## Why the single semi-transvectant still needs descent

Taking the particular multiplier $h=a_0^n$, which is killed by $\mathsf L_a$, gives

$$
F_f(B)=\alpha_n^{-1}(a_0^nf),\qquad
\Phi_f(a_0^n)=
\sum_{r=0}^{n}\frac{(-1)^rB_r\mathsf L_B^rF_f}{(2n)_{\underline r}},
\qquad \mathsf L_B^{n+1}F_f=0.
\tag{13}
$$

The right side is killed by $\mathsf L_B$, by direct telescoping or (11). The ambient operator in (13) does have a uniform nonzero kernel. For

$$
f=a_0^{n-1}a_1,\qquad
F_f=\tfrac12B_0^{n-1}B_1,
$$

its two nonzero terms cancel exactly. But this f fails the actual source criterion:

$$
\mathsf M_af=(n+1)a_0^n\notin(a_n).
$$

Thus the ambient semi-transvectant kernel does not supply a descended counterclass. Conversely, rejecting this ambient vector does not prove injectivity on the complete source (5). The full test (12) remains the stated target.

## The exact boundary product rule

The first boundary derivative from (6) interacts with the normalization inverse through an explicit upper-coordinate correction. Define

$$
\mathsf M_B=\sum_{r=1}^{2n}(2n-r+3)B_{r-1}\partial_{B_r}.
$$

For every $K\in S_n$,

$$
\boxed{
\mathsf M_a\alpha_n(K)=\alpha_n(\mathsf M_BK)
-2a_n\sum_{r=n+1}^{2n}a_{r-n-1}
\alpha_{n-1}(\partial_{B_r}K).}
\tag{14}
$$

**Proof.** The $\mathsf L$ action intertwines the square map. For the unweighted coefficient shift,

$$
\mathsf U_ab_r=
2b_{r-1}-2a_na_{r-n-1},
$$

where missing indices are zero. The last term is exactly the truncated endpoint in the sum defining $b_r$. The ordinary product rule gives (14), since $\mathsf M_B=\mathsf L_B+2\sum_{r\ge1}B_{r-1}\partial_{B_r}$. $\square$

This formula retains every upper-coordinate derivative. For a highest Q and an arbitrary source multiplier H, let $f=Q|_{g_N=0}$, $h=H|_{g_N=0}$, and $W=QH$. The source highest equation and its product rule give

$$
\boxed{a_n\left.\partial_{g_N}W\right|_{g_N=0}
=-\mathsf M_a(fh)+f\left.(\mathsf L_gH)\right|_{g_N=0}.}
\tag{15}
$$

Equations (14)--(15) are the exact derivative cancellation used by the source-square incidence extension. After applying the lower square map in degree $n+1$, its remaining equality is only modulo the actual first equation space $I_{n+1}$. One cannot replace that equality by literal divisibility by $B_{2n}$ unless the required source-square divisibility has separately been imposed. This is where the normalization repair survives the cancellation.

## Remaining separation

The full highest-vector question is now the following concrete statement:

$$
\begin{gathered}
0\ne f\in R_n,\qquad
\mathsf L_a^{n+1}f=0,\qquad a_n\mid\mathsf M_af,\\
\text{find }h_-\in R_n\cap\ker\mathsf D_a
\text{ with }\Phi_f(h_-)\ne0.
\end{gathered}
\tag{16}
$$

The source conditions in (16) give the exact symmetric reconstruction, and every nonzero such f has a nonzero collision-boundary restriction by (8). The opposite-weight multiplier space is complete by (12). The moment normalizations and the actual inverse square map remain those of (9).

Neither (16) nor the sufficient implication from all zero pairings to $a_n\mid f$ is proved here. The frozen ordinary torsion theorem only supplies an ordinary primitive; its multiplier-dependent normalization repairs remain. No nonzero full descended vector annihilated by all the pairings has been constructed. Highest-source faithfulness, the product-convolution bridge, rectangle injection, and RC remain unresolved.
