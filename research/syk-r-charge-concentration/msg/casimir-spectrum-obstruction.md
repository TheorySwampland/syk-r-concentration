# Casimir spectrum obstruction

Date: 2026-10-06. Reviewer: Lacia. This independent representation-theoretic calculation concerns the uncorrected Casimir four-form and its powers. It is separate from the corrected nonic seed certificate and does not claim a uniform positive construction.

## Convention

Write $n=N-1=2m$ and $V_n=\operatorname{Sym}^n\mathbb C^2$. In the basis $v_i=x^{n-i}y^i$, $0\le i\le n$, use

$$
Hv_i=(n-2i)v_i,\qquad Ev_i=i v_{i-1},\qquad Fv_i=(n-i)v_{i+1}.
$$

The invariant symmetric form is normalized by

$$
g(v_i,v_j)=\frac{(-1)^i}{\binom ni}\,\delta_{i+j,n}.
$$

On $\mathfrak{sl}_2$ take $\kappa(H,H)=2$, $\kappa(E,F)=1$, and the other basis pairings zero. Put $\Omega_a(u,v)=g(\rho(a)u,v)$. The Casimir four-form is

$$
\Phi=\sum_a\Omega_a\wedge\Omega^a
=\frac12\Omega_H^2+2\Omega_E\Omega_F.
$$

It is invariant. All displayed eigenvalues below refer to these normalizations; rescaling either invariant bilinear form rescales the relevant operators without changing their kernels.

## Nonzero form and power

For $n\ge4$, direct substitution gives

$$
\Phi(v_0,v_1,v_{n-1},v_n)=4-n.
$$

The Cartan-square contribution is $-(n-2)$, and the mixed contribution is two. Thus $\Phi\ne0$ for every even $n\ge6$. It vanishes for $n=0,2$ by dimension and for $n=4$ because $\Lambda^4V_4^*\simeq V_4$ has no invariant vector. Consequently,

$$
\Phi=0\quad\Longleftrightarrow\quad N\in\{1,3,5\}.
$$

More generally, for every integer $k\ge1$,

$$
\boxed{\Phi^k\ne0\quad\Longleftrightarrow\quad n\ge4k+2
\quad\Longleftrightarrow\quad N\ge4k+3.}
$$

A highest-weight calculation proving the positive direction appears below. If $n<4k$, the degree exceeds the dimension. If $n=4k$, invariance forces zero because $\Lambda^{4k}V_n^*=\Lambda^nV_n^*\simeq V_n$ has no invariant vector.

Whenever $\Phi^k\ne0$, it has no nonzero vector contraction annihilator: the kernel of the equivariant map $v\mapsto\iota_v\Phi^k$ is a submodule of the irreducible $V_n$, hence either zero or all of $V_n$, and the second case would force $\Phi^k=0$. It also has no covector linear factor. Indeed, the set of $\lambda$ satisfying $\lambda\wedge\Phi^k=0$ is an invariant subspace of $V_n^*$; if it were all of $V_n^*$, a form of degree $4k<N$ would have to be zero. These statements concern degree-one annihilators and factors only; they do not imply nondegeneracy of a higher middle pairing.

## Four-form middle spectrum

Use the induced bilinear form $g_2$ to identify $(\Lambda^2V_n)^*$ with $\Lambda^2V_n$. The multiplicity-free decomposition is

$$
\Lambda^2V_n=\bigoplus_{j=0}^{m-1}V_{2n-2-4j}.
$$

Let $T_\Phi$ denote the middle operator defined by $g_2(T_\Phi x,y)=\Phi(x\wedge y)$. Then its eigenvalue on $V_L$ is

$$
\boxed{\lambda_L=
\begin{cases}
\dfrac{2n(n+2)-L(L+2)}2,&L\ne2,\\[4pt]
-\dfrac{(n-2)(n-4)(n+3)}6,&L=2.
\end{cases}}
$$

Here is a direct derivation. Identify each two-form $\Omega_a$ with a bivector $\beta_a$ using $g_2$, and define

$$
P(x)=\sum_a g_2(\beta_a,x)\beta^a,
\qquad K(u\wedge v)=\sum_a\rho(a)u\wedge\rho(a^\vee)v.
$$

Expanding the wedge of two two-forms gives $T_\Phi=2(P-K)$. The Casimir for the chosen $\kappa$ acts on $V_L$ by $L(L+2)/2$. Therefore

$$
K|_{V_L}=\frac{L(L+2)-2n(n+2)}4.
$$

The image of $P$ is the adjoint summand $V_2$. Since

$$
g_2(\beta_a,\beta_b)=-\frac12\operatorname{tr}(\rho(a)\rho(b))
=-\frac{I_n}{2}\kappa(a,b),
\qquad I_n=\frac{n(n+1)(n+2)}6,
$$

$P$ acts by $-I_n/2$ on that summand and by zero on every other summand. Substitution yields the stated spectrum. In particular, the exceptional adjoint eigenvalue follows by factoring

$$
-I_n-4+n(n+2)
=-\frac{(n-2)(n-4)(n+3)}6.
$$

## Pell obstruction

For $n\ge6$, the adjoint eigenvalue is nonzero. A different summand is singular exactly when

$$
L(L+2)=2n(n+2),
\qquad L\equiv2\pmod4.
$$

Equivalently, with $x=L+1$ and $y=N=n+1$,

$$
x^2-2y^2=-1,\qquad x\equiv3\pmod4.
$$

The positive solutions relevant here are

$$
x+y\sqrt2=(7+5\sqrt2)(17+12\sqrt2)^a,
\qquad a=0,1,2,\ldots.
$$

They give $N=5,169,5741,195025,\ldots$. For $N\ge5$, the resulting label satisfies $L\le2n-2$, since $x\le2N-3$ is equivalent to $2(N-1)(N-5)\ge0$. Thus it actually occurs in $\Lambda^2V_n$.

At $N=5$ the entire form vanishes. At every later displayed dimension, exactly one nonadjoint summand has eigenvalue zero. In particular,

$$
N=169:\qquad\ker T_\Phi=V_{238},\qquad\operatorname{corank}T_\Phi=239.
$$

This disproves uniform invertibility of the uncorrected Casimir four-form even at source degree two. It does not obstruct other invariant four-forms or the already accepted degree-two seed construction.

## Highest-weight power channel

Assume $n\ge4k$, so the first $2k$ basis vectors and their dual last $2k$ vectors are disjoint. For the degree-$2k$ middle pairing of $\Phi^k$, the largest irreducible label in $\Lambda^{2k}V_n$ is

$$
L_{\max}=2k(n-2k+1).
$$

Its eigenvalue, using the induced bilinear form from $g$, is

$$
\boxed{\lambda_{\max}
=(-1)^k k!(2k-1)!!
\prod_{j=0}^{k-1}(n-2j)
\prod_{j=k+1}^{2k}(n-2j).}
$$

For completeness, restrict the pencil $h\Omega_H+e\Omega_E+f\Omega_F$ to the first $r$ basis vectors and their $g$-dual last $r$ basis vectors, and put $z=ef$. Its mixed coefficient is controlled by the tridiagonal determinant

$$
D_0=1,\qquad D_1=nh,\qquad
D_r=(n-2r+2)hD_{r-1}-(r-1)(n-r+2)zD_{r-2}.
$$

Define the formal Wick functional by

$$
\mathcal G(h^{2a}z^b)=\frac{(2a-1)!!}{2^a}b!,
\qquad\mathcal G(h^{2a+1}z^b)=0.
$$

Exterior-product expansion then gives

$$
\lambda_{\max}=(-1)^k2^k k!\mathcal G(D_{2k}).
$$

One may evaluate the determinant without a matrix-rank computation. With $H_k=\prod_{j=0}^{k-1}(n-2j)$, the recurrence has the explicit solution

$$
D_{2k}=H_k\sum_{b=0}^k
\frac{(-1)^b(2k)!}{(2k-2b)!b!2^b}
\left(\prod_{j=k}^{2k-b-1}(n-2j)\right)
h^{2k-2b}z^b.
$$

This follows by induction together with its odd companion

$$
D_{2k+1}=H_{k+1}\sum_{b=0}^k
\frac{(-1)^b(2k+1)!}{(2k+1-2b)!b!2^b}
\left(\prod_{j=k+1}^{2k-b}(n-2j)\right)
h^{2k+1-2b}z^b;
$$

empty products are one. Substituting both expressions into the displayed two-term determinant recurrence verifies the induction.

Apply $\mathcal G$, write $x=n/2$, and use the finite-binomial identity $\sum_{r=0}^k(-1)^r\binom yr=(-1)^k\binom{y-1}{k}$. This gives

$$
\begin{aligned}
\mathcal G(D_{2k})
&=H_k\frac{(2k)!}{2^k}
\sum_{b=0}^k(-1)^b\binom{x-k}{k-b}\\
&=\frac{(2k-1)!!}{2^k}
\prod_{j=0}^{k-1}(n-2j)
\prod_{j=k+1}^{2k}(n-2j),
\end{aligned}
$$

which proves the eigenvalue formula and the nonvanishing criterion above. At $n\ge4k+2$, every factor is positive and nonzero.

For the two exploratory cases reported by the construction agent, the highest channel is therefore nonsingular:

$$
\begin{aligned}
k=2:\quad&\lambda_{\max}=6n(n-2)(n-6)(n-8),\\
k=3:\quad&\lambda_{\max}=-90n(n-2)(n-4)(n-8)(n-10)(n-12).
\end{aligned}
$$

The reported uncorrected defects at $(N,p)=(15,4)$ and $(21,6)$ occur in lower irreducible channels. This note neither independently replays those computations nor proves a uniform description of those lower-channel defects.

## Review scope

A separate mathematical subreview independently confirmed the four-form coefficient, full degree-two spectrum, Pell condition, determinant recurrence, Wick evaluation, and highest-channel eigenvalue. These are exact algebraic calculations; no numerical rank probe or source search was used. The [projector review](uniform-seed-projector-review.md) separately checks the exact invariant correction and the reduction from a rational weight-zero determinant to the full middle pairing. The corrected nonic seed computation is assigned to another independent reviewer and is not duplicated here.
