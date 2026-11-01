# The explicit matched primitive next-kernel embedding

Date: 2026-11-01. Status: the complete parameterization, body inverse, and crossed pairing below have full symbolic derivations; independent review is pending. They specify the actual embedding of the whole primitive next kernel, not only its character. The crossed-pairing radical and the remaining antisymmetry condition are not evaluated here.

The [entry](../ENTRY.md) was reread in full. This continues the actual graph in [compound-resolution.md](compound-resolution.md), using the accepted [middle body pairing](../../syk-r-charge-concentration-3/work/spin-compound-trace.md). Every polynomial degree and representation parameter remains symbolic; no physical-instance matrix rank is computed.

## Actual matched notation

Let $h\ge2$, $q=2h+1$, and use orthogonal coefficient coordinates $x=(x_1,x_2,x_3)$ with

$$
Q(x)=x_1^2+x_2^2+x_3^2.
$$

Let $U$ be spin $h$, equipped with its invariant symmetric form, and let $\Omega(x)$ be the matched skew spin matrix. Normalize its Pfaffian vector $P(x)$ so that its coordinates are a basis of the harmonic space $\mathcal H_h$. The identities used below are

$$
\Omega(x)P(x)=0,\qquad \Delta P(x)=0.
\tag{1}
$$

All auxiliary dual identifications use the fixed invariant form. The relevant body multiplicity module is $M=M_{h-1,2}$, with

$$
M_h=(S_h\otimes\mathbb C^3)/\nabla\mathcal H_{h+1},
\qquad S=\mathbb C[x_1,x_2,x_3].
$$

Its complete next first-factor kernel is

$$
K_+=\ker[\Omega:U\otimes M_h\longrightarrow U\otimes M_{h+1}],
\qquad \dim K_+=hq.
\tag{2}
$$

The actual body Frobenius matrix potential, up to one common nonzero normalization, is

$$
\mathcal F(x)=Q(x)^{h-1}\bigl(2xx^{\mathsf T}-Q(x)I_3\bigr).
\tag{3}
$$

Fix the normalization displayed in (3). Its middle catalecticant is denoted $\Phi_B$. Thus, for a vector polynomial $Y$ of degree $h$, $\Phi_B(Y)$ is the vector polynomial of degree $h$ representing the functional $Z\mapsto\mathscr F(Y,Z)$ under the ordinary Fischer pairing. It descends to a perfect pairing on $M_h$.

## A polynomial model for the dual next kernel

The image of $\Phi_B$ is precisely

$$
\mathcal W_h=
\{G\in S_h\otimes\mathbb C^3:
\operatorname{harm}_{h+1}(x\cdot G)=0\}.
\tag{4}
$$

Indeed, the Fischer adjoint of the actual relation $\nabla:\mathcal H_{h+1}\to S_h\otimes\mathbb C^3$ is harmonic projection of multiplication by $x\cdot-$. The perfect body pairing identifies its image with the annihilator of that complete relation space.

Under this dual identification, condition (2) is the literal constant-coefficient equation

$$
\Omega(\partial)G=0.
\tag{5}
$$

This follows by transposing the first-factor multiplication map against the Fischer pairing; the auxiliary skew sign is irrelevant to its kernel.

The polynomial Buchsbaum–Eisenbud sequence in degree $2h$ is

$$
U\otimes S_{h-1}\xrightarrow{\Omega}
U\otimes S_h\xrightarrow{P^{\mathsf T}}S_{2h}\longrightarrow0.
$$

The last map is onto because the scalar apolar quotient has socle degree $2h-2$. Dualizing with the Fischer pairing gives the exact parameterization

$$
\boxed{
S_{2h}\xrightarrow{\sim}
\ker[\Omega(\partial):U\otimes S_h\to U\otimes S_{h-1}],
\qquad F\longmapsto P(\partial)F.}
\tag{6}
$$

In particular this map is injective. Apply it independently to the three body-vector components.

## One scalar polynomial parameterizes the entire kernel

For an arbitrary $R\in S_{2h-1}$, define

$$
F_R=Q\nabla R-2h\,xR\in S_{2h}\otimes\mathbb C^3,
\qquad
G_R=P(\partial)F_R\in U\otimes S_h\otimes\mathbb C^3.
\tag{7}
$$

The auxiliary differential kills $G_R$ by (1). The second required condition is the exact polynomial identity

$$
\boxed{x\cdot G_R=-(h+1)Q\,P(\partial)R.}
\tag{8}
$$

Here $P(\partial)$ acts componentwise and commutes with the ordinary derivatives. One direct verification uses the Fischer reproducing formula. For fixed $x$, put $\ell(y)=x\cdot y$. Evaluation of a degree-$h$ polynomial after applying $P(\partial)$ is pairing with $P(y)\ell(y)^h/h!$. The adjoint of $Q\partial_i$ is $y_i\Delta_y$, whereas the adjoint of multiplication by $y_i$ is $\partial_{y_i}$. Consequently the pairing for $x\cdot G_R$ reduces to

$$
\ell\,\Delta_y(P\ell^h)-2h\,(x\cdot\nabla_y)(P\ell^h).
$$

Since $P$ is harmonic, this polynomial is exactly

$$
-h(h+1)Q(x)P(y)\ell(y)^{h-1}.
$$

The factorial ratio gives (8). It follows in particular that the highest harmonic component of $x\cdot G_R$ vanishes, so $G_R\in U\otimes\mathcal W_h$.

The map $R\mapsto G_R$ is injective. If $G_R=0$, (6) makes all three components of $F_R$ zero. Euler's identity then gives

$$
x\cdot F_R=Q(2h-1)R-2hQR=-QR,
$$

so $R=0$. Finally,

$$
\dim S_{2h-1}=\binom{2h+1}{2}=hq=\dim K_+.
$$

Thus (7), followed by the actual body Frobenius inverse, exhausts the next kernel:

$$
\boxed{
\Psi:S_{2h-1}\xrightarrow{\sim}K_+,
\qquad R\longmapsto Y_R=\Phi_B^{-1}G_R.}
\tag{9}
$$

This is an actual embedding into $U\otimes M_h$, with all lower harmonic corrections determined. It is not an abstract choice of the representation isomorphism $K_+\cong\Lambda^2U$.

For the odd-spin summand $J=1,3,\ldots,2h-1$, take

$$
R=Q^{(2h-1-J)/2}R_J,
\qquad R_J\in\mathcal H_J.
$$

Then (7) reads

$$
F_R=Q^{(2h-1-J)/2}
\bigl(Q\nabla R_J-(J+1)xR_J\bigr).
\tag{10}
$$

Equations (7)–(10) specify every odd-spin embedding, including its relative coefficient between the two harmonic source copies. The spin-one parameter subspace maps to the unique canonical $P\otimes V_2$ submodule by equivariance and injectivity. No higher odd spin is discarded.

Its normalization is explicit. For a constant vector $v$, take $R=Q^{h-1}(v\cdot x)$. Direct differentiation gives $F_R=-\mathcal Fv$, with $\mathcal F$ as in (3). Hence

$$
\boxed{\Psi\bigl(Q^{h-1}(v\cdot x)\bigr)=-P\otimes v.}
\tag{10a}
$$

## The full body inverse is explicit

The inverse in (9) can be written without solving a new linear system. Let the normalized spherical pairing on homogeneous scalar polynomials be the restriction to $Q=1$. For the Fischer decomposition

$$
G=\sum_{k=0}^{\lfloor h/2\rfloor}Q^kG_{h-2k},
\qquad G_{h-2k}\in\mathcal H_{h-2k},
$$

define the componentwise degree-conversion operator

$$
\boxed{
\mathcal J_hG
=\sum_{k=0}^{\lfloor h/2\rfloor}
2^h k!\left(\frac32\right)_{h-k}Q^kG_{h-2k}.}
\tag{11}
$$

It satisfies $\langle G,Y\rangle_{\rm Fischer}=\langle\mathcal J_hG,Y\rangle_{\mathbb S^2}$. The scalar follows from the harmonic identity $\langle f_\ell,g_\ell\rangle_{\rm Fischer}=2^\ell(3/2)_\ell\langle f_\ell,g_\ell\rangle_{\mathbb S^2}$ and repeated use of $\Delta(Q^kf_\ell)=4k(\ell+k+1/2)Q^{k-1}f_\ell$.

Put $u_R=\mathcal J_hG_R$. Since $G_R$ annihilates the Cartan relation in the Fischer pairing, $u_R$ is spherically orthogonal to $\nabla\mathcal H_{h+1}$. Therefore $x\cdot u_R$ has no degree-$(h+1)$ harmonic part and is divisible by $Q$. Define the actual polynomial

$$
\rho_R=(x\cdot u_R)/Q\in U\otimes S_{h-1}.
$$

The accepted middle Frobenius formula is

$$
\mathscr F(Y,Z)=\kappa_h\left[(2h+3)
\langle x\cdot Y,x\cdot Z\rangle_{\mathbb S^2}
-(h+1)\langle Y,Z\rangle_{\mathbb S^2}\right],
\qquad
\kappa_h=2^h(h-1)!(2h+1)!!.
\tag{12}
$$

On the spherical orthogonal complement of the Cartan relation, split a vector field into its radial part $x\rho$ and its tangential part. The radial scalar has degree at most $h-1$, so multiplying it by $x$ stays in this same polynomial space. Formula (12) acts by $\kappa_h(h+2)$ on the radial part and by $-\kappa_h(h+1)$ on the tangential part. Hence

$$
\boxed{
Y_R=\frac1{\kappa_h}
\left[
\frac{2h+3}{(h+1)(h+2)}x\rho_R
-\frac{u_R}{h+1}
\right].}
\tag{13}
$$

This is a homogeneous degree-$h$ representative of the actual class in (9). Every operation in (7), (11), and (13) is specified explicitly by the body quadratic and the same matched Pfaffian vector. No unknown Clebsch–Gordan coefficient or inverse compound matrix remains in this embedding.

## The crossed pairing retains the remaining image condition

Use auxiliary indices $a,b$ for the components of $Y_R$. A vector in $K_+\otimes U$ is now parameterized by $U\otimes S_{2h-1}$. Its membership in the other first-factor image is tested by the crossed Gram form

$$
\mathcal C((b,R),(a,S))
=\mathscr F(Y_R^a,Y_S^b).
\tag{14}
$$

This is the actual crossing of the two auxiliary positions. Orthogonality of the next kernel and the preceding first-factor image shows that its radical is precisely their actual intersection, before imposing the source antisymmetry condition.

Equations (11)–(13) give the complete expression

$$
\boxed{
\mathcal C((b,R),(a,S))
=\frac1{\kappa_h}
\left[
\frac{2h+3}{(h+1)(h+2)}
\langle\rho_R^a,\rho_S^b\rangle_{\mathbb S^2}
-\frac1{h+1}\langle u_R^a,u_S^b\rangle_{\mathbb S^2}
\right].}
\tag{15}
$$

The auxiliary indices are deliberately crossed; replacing them by the ordinary Gram contraction changes the operator. The pairing is an exact finite coefficient formula, not a numerical integral or a positivity claim. Spherical moments can equivalently be replaced by their factorial contractions.

The completed raw second-compound kernel injects into the radical of (15), with the original antisymmetry obstruction still imposed after the unique first-factor lift. Neither the dimension of this radical nor its antisymmetric subspace is determined by (15) alone. The full symplectic multiplicity $W_{11}$ remains a tensor factor throughout.

## The canonical part of the full crossed radical

The full crossed condition can already be solved when the next-kernel coordinate is canonical. Write such a tensor as

$$
Y_{ab}=P_a\beta_b,
\qquad \beta_b\in\mathbb C^3,
\qquad S(x)=\sum_bP_b(x)\beta_b\in\mathcal H_h\otimes\mathbb C^3.
\tag{16}
$$

This is the spin-one parameter summand in (10a), tensored with the external auxiliary copy. The coefficients $\beta_b$ and the vector polynomial $S$ determine one another because the $P_b$ form a harmonic basis.

Pairing (16) against every crossed test $\Psi(R)$, and using $\Phi_B\Psi(R)=G_R$, gives the exact condition

$$
\langle P_a S,F_R\rangle_{\rm Fischer}=0
\quad\text{for every }a\text{ and every }R\in S_{2h-1}.
\tag{17}
$$

Transpose the two terms of $F_R$ from (7). Since every component of $S$ and every $P_a$ is harmonic, (17) is equivalent to

$$
\nabla P_a\cdot\bigl[\nabla(x\cdot S)-(h+1)S\bigr]
-hP_a\operatorname{div}S=0
\quad\text{for every }a.
\tag{18}
$$

For completeness, the adjoint expression before division by its nonzero common factor two is

$$
x\cdot\Delta(P_aS)-2h\operatorname{div}(P_aS).
$$

Using $\Delta(P_aS_i)=2\nabla P_a\cdot\nabla S_i$ gives exactly (18).

Euler's identity $x\cdot\nabla P_a=hP_a$ rewrites (18) as

$$
\nabla P_a\cdot
\bigl[\nabla(x\cdot S)-(h+1)S-x\operatorname{div}S\bigr]=0.
$$

At a generic nonzero coefficient point the gradients of $\mathcal H_h$ span the whole three-dimensional coefficient space. An elementary way to see this is to use harmonic coherent powers $(v\cdot x)^h$ with $Q(v)=0$: the null vectors satisfying $v\cdot x\ne0$ span the whole space, and their gradients are nonzero multiples of those vectors. Therefore the bracket vanishes as a polynomial identity:

$$
\nabla(x\cdot S)-(h+1)S=x\operatorname{div}S.
\tag{19}
$$

Taking divergence, using componentwise harmonicity of $S$, gives

$$
2\operatorname{div}S-(h+1)\operatorname{div}S
=(h+2)\operatorname{div}S.
$$

Thus $(2h+1)\operatorname{div}S=0$, so $\operatorname{div}S=0$. Equation (19) then says

$$
S=\nabla F,\qquad F=\frac{x\cdot S}{h+1}\in\mathcal H_{h+1}.
$$

Conversely such a gradient satisfies (18), hence every crossed test. We have proved the complete canonical intersection:

$$
\boxed{
\operatorname{rad}\mathcal C\cap
\bigl(U\otimes Q^{h-1}S_1\bigr)
\cong\mathcal H_{h+1}.}
\tag{20}
$$

This is the intersection with the full crossed radical, not only with the radical of a restricted canonical Gram submatrix. Every surviving vector already has the actual antisymmetric Pfaffian-gradient lift from the accepted one-factor identity, because its scalar trace $P^{\mathsf T}\beta=\nabla F$ is the actual body Cartan relation and hence is zero in $M_h$.

Equation (20) therefore removes any additional canonical first-image class before the final antisymmetry condition. It does not exclude a full crossed-radical vector whose canonical coordinate cancels against higher odd-spin coordinates. Those mixed terms remain in (15).

The result replaces the previous unspecified odd-spin embedding by one concrete scalar-polynomial parameterization, an explicit crossed form, and its exact canonical intersection. Computing the remaining mixed radical and its actual antisymmetric subspace is the next requirement for a useful primitive-channel upper bound. It does not yet prove the full eta bound or generic RC.
