# The projected power as a cyclic Gaudin vector

Date: 2026-10-28. Status: the overlap and obstruction identities below have complete derivations; independent review is pending. The generic cyclicity consequence uses the cited Bethe-basis and simple-spectrum theorems. The critical determinant scalar and RC remain unresolved.

The actual projected-power coefficient has a constant nonzero overlap with every regular Bethe vector. At the critical ambient size, that overlap is exactly $(-1)^p(2p)!$. Thus the specific coefficient used in this research, rather than an unspecified vector, is cyclic for the generic Gaudin algebra. Every regular Bethe eigenline is detected by the actual multiplier. A proof that its kernel is Gaudin invariant would therefore prove the critical determinant nonzero; that invariance is not established here.

## Setup and source

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\quad
L=\sum_i z_i,\quad f=\sum_i f_i,\quad
P_p=\ker(f:(T_N)_p\to(T_N)_{p-1}),
$$

where $f_i$ deletes $z_i$ from a squarefree monomial. The coefficient bilinear form makes squarefree monomials orthonormal; multiplication by $z_i$ and $f_i$ are transpose. Write

$$
W_a=\sum_i a_i z_i,\qquad f_a=\sum_i a_i f_i,\qquad
h(a)=\pi_p(W_a^p),
$$

with $\pi_p$ the coefficient-orthogonal primitive projector. The critical multiplier is

$$
M_h:P_p\longrightarrow(T_N)_{2p},\qquad k\longmapsto hk,
\qquad N=3p-1,\quad p\ge2.
$$

The inherited [rational-Vandermonde theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-interpolation.md) proves $\star(hR_p)=-p!pR_{p-1}/(2p-1)$ at every distinct weight configuration. The older [Gaudin quotient-power calculation](../../syk-r-charge-concentration-2/work/gaudin-quotient-power-rank.md) supplies an exact connection for powers modulo $L$. Its application to $h$ is recorded below.

The polynomial overlap calculation uses only the displayed Bethe equations. To deduce a generic cyclicity theorem, use Mukhin–Varchenko, [Theorem 6.1](https://arxiv.org/html/math/0402349v1#S6.Thmtheorem6.1), which supplies a regular Bethe eigenbasis with nonzero Shapovalov norms for generic sites in tensor products of fundamental modules, together with Rybnikov's [Main Corollary](https://arxiv.org/html/1608.04625v1#S1.SS4), which gives generic simple joint spectrum. In this setting $T_N=(\mathbb C^2)^{\otimes N}$ and $P_p$ is its singular space of highest weight $N-2p$. The coefficient bilinear form is the tensor Shapovalov form with each highest vector of norm one. No Bethe theorem is asserted to prove the multiplication rank by itself.

## An exact overlap

For pairwise distinct sites $a_i$, define

$$
B(t)=\sum_{i=1}^N\frac{z_i}{t-a_i}.
$$

Let $t_1,\ldots,t_p$ be distinct, avoid the sites, and satisfy

$$
\mathcal E_\alpha:=\sum_i\frac1{t_\alpha-a_i}
-2\sum_{\beta\ne\alpha}\frac1{t_\alpha-t_\beta}=0
\qquad(1\le\alpha\le p).
\tag{1}
$$

For a subset $I\subseteq\{1,\ldots,p\}$ put $v_I=\prod_{\alpha\in I}B(t_\alpha)$, and set

$$
S_r=\sum_{|I|=r}v_I,\qquad S_0=1.
$$

The full vector $v=S_p$ is primitive. This follows from the usual off-shell identity $fv=\sum_\alpha\mathcal E_\alpha v_{\{1,\ldots,p\}\setminus\{\alpha\}}$, which also follows directly from $[f_i,z_i]=1-2z_if_i$.

For an arbitrary subset $I$ of size $r$, commuting $f_a$ through its factors gives

$$
\boxed{
f_a v_I=\sum_{\alpha\in I}
\left[
t_\alpha\left(\sum_i\frac1{t_\alpha-a_i}
-2\sum_{\substack{\beta\in I\\\beta\ne\alpha}}
\frac1{t_\alpha-t_\beta}\right)
-(N-2r+2)
\right]v_{I\setminus\{\alpha\}}.}
\tag{2}
$$

For completeness, put $H(t)=\sum_i(1-2z_if_i)/(t-a_i)$ and $h_0=N-2\deg$. Then

$$
[f_a,B(t)]=tH(t)-h_0,\qquad
[H(t),B(u)]=2\frac{B(t)-B(u)}{t-u},\qquad
[h_0,B(u)]=-2B(u).
$$

These identities give (2) by moving every $H(t)$ and $h_0$ to the right. The deletion operators are used as spin operators, not as derivations of the Boolean product.

Use (1) in (2) and sum over $I$. For a fixed $J$ of size $r-1$, let $C=\{1,\ldots,p\}\setminus J$ and $m=|C|=p-r+1$. The coefficient of $v_J$ in $f_aS_r$ is

$$
2\sum_{\substack{\alpha,\beta\in C\\\alpha\ne\beta}}
\frac{t_\alpha}{t_\alpha-t_\beta}
-m(N-2r+2)
=m(m-1)-m(N-2r+2).
$$

The equality uses $t_\alpha/(t_\alpha-t_\beta)+t_\beta/(t_\beta-t_\alpha)=1$ for each unordered pair. Therefore

$$
\boxed{f_aS_r=-(p-r+1)(N-p-r+2)S_{r-1}.}
\tag{3}
$$

Iteration proves, for $N\ge2p$,

$$
f_a^p v=(-1)^p p!(N-2p+2)_p,
$$

where $(x)_p=x(x+1)\cdots(x+p-1)$. Since $v\in P_p$,

$$
\boxed{
\langle h(a),v(t)\rangle
=\langle W_a^p,v(t)\rangle
=\langle1,f_a^pv(t)\rangle
=(-1)^p p!(N-2p+2)_p\ne0.}
\tag{4}
$$

In particular,

$$
\boxed{\langle h(a),v(t)\rangle=(-1)^p(2p)!\qquad(N=3p-1).}
\tag{5}
$$

This also proves the nonzero-vector assertion for any regular solution of (1), without assuming that its critical point is nondegenerate. No finite parameter enumeration enters the proof.

## Generic cyclicity and actual detection

Use the permutation normalization of the Gaudin operators

$$
G_i(a)=\sum_{j\ne i}\frac{\sigma_{ij}}{a_i-a_j},
$$

which differs from the standard $\mathfrak{sl}_2$ Casimir normalization only by a nonzero common scale and scalar terms. The $G_i$ commute, are symmetric for the coefficient bilinear form, and preserve $P_p$.

On the nonempty open where the cited theorems give a regular Bethe eigenbasis $v_1,\ldots,v_d$ and simple joint spectrum, distinct eigenvectors are orthogonal and their norms are nonzero. Formula (4) shows that the coefficient of every $v_\alpha$ in $h$ is nonzero. Polynomial interpolation in the joint eigenvalues then gives

$$
\boxed{\mathbb C[G_1(a),\ldots,G_N(a)]\,h(a)=P_p.}
\tag{6}
$$

This is a theorem for the specified projected-power vector. It is stronger than the existence of some cyclic vector, but it is still a statement about the Gaudin action.

The Boolean Lefschetz identity on $P_p$, at $N=3p-1$, is

$$
\star(L^{p-1}k)=(-1)^p(p-1)!k.
$$

Pairing $hvk$ at the top degree, or simply using this identity with $k=v$, yields

$$
\boxed{
[z_{[N]}]\,h(a)v(t)L^{p-1}=(p-1)!(2p)!\ne0.}
\tag{7}
$$

Thus no regular Bethe eigenvector is killed by the actual critical multiplier. At generic sites, any nonzero kernel would necessarily mix at least two Bethe eigenlines. Equation (7) alone does not exclude cancellation between their images.

## A precise remaining invariant-space criterion

Set $B_h=\star M_h:P_p\to(T_N)_{p-1}$ and define its transpose

$$
A_h:(T_N)_{p-1}\longrightarrow P_p,\qquad
A_h(\beta)=\pi_p\star(h\beta).
\tag{8}
$$

The same Lefschetz identity gives $A_h(L^{p-1})=(-1)^p(p-1)!h$, so its image contains $h$. On the generic Bethe open, each of the following would prove $M_h$ invertible:

* $\operatorname{im}A_h$ is invariant under all $G_i$; cyclicity (6) would make it all of $P_p$.
* $\ker M_h$ is invariant under all $G_i$; a nonzero invariant kernel would contain a Bethe eigenline, contradicting (7).

These two conditions are equivalent by the nondegenerate coefficient pairing. Neither is established. They concern invariant source subspaces and do not require an intertwining action on the target.

Equivalently, the functions on the finite regular Bethe spectrum

$$
\mathcal F_\beta(t)=[z_{[N]}]h(a)\beta v(t),
\qquad\beta\in(T_N)_{p-1},
\tag{9}
$$

must form the whole function algebra. Their number and the number of Bethe eigenlines both equal $\binom{3p-1}{p-1}$. Formula (7) supplies the constant function, up to its fixed scalar. It does not establish closure of their span under the Gaudin eigenvalue functions.

## Exact connection and the missing closure term

Put $c_i=\sum_{j\ne i}(a_i-a_j)^{-1}$ and $Q_i=G_i-c_i$. The inherited quotient-power commutator applied to $W_a^p:T_0/(L)\to T_p/(L)$ gives

$$
\boxed{\partial_{a_i}h=-\frac1{N-p+1}Q_i h
=-\frac1{2p}Q_i h\qquad(N=3p-1).}
\tag{10}
$$

The primitive projection commutes with every permutation, so this is an identity for the actual $h$. Equivariance in the site variables also says that every scalar coefficient of $h(a)$ is annihilated by the type-A Dunkl operators

$$
\partial_{a_i}-\frac1{2p}\sum_{j\ne i}\frac{1-s_{ij}}{a_i-a_j}.
$$

This identifies a concrete singular-polynomial connection. The proof uses the inherited commutator rather than a classification theorem.

The $Q_i$ are not derivations of Boolean multiplication. Their exact product defect is

$$
Q_i(uv)=(Q_iu)v+u(Q_iv)+\mathcal C_i(u,v),
$$

$$
\mathcal C_i(u,v)=\sum_{j\ne i}
\frac{(\sigma_{ij}u-u)(\sigma_{ij}v-v)}{a_i-a_j}.
\tag{11}
$$

Consequently the adjoint image satisfies

$$
\boxed{
Q_iA_h(\beta)-A_h(Q_i\beta)
=-2p\,\pi_p\star((\partial_{a_i}h)\beta)
+\pi_p\star\mathcal C_i(h,\beta).}
\tag{12}
$$

Any invariant-image argument must absorb the right side in $\operatorname{im}A_h$ with the actual same coefficient $h$. Neither term may be discarded merely because $h$ is horizontal or cyclic. The [companion bridge investigation](bethe-span-bridge.md) analyzes this remaining closure problem.

## Ordinary spectral intertwining is impossible

There is a uniform obstruction to trying to replace (12) by an ordinary intertwiner. Let $Z=\sum_{i<j}\sigma_{ij}=\sum_i a_iG_i$. On the two-row primitive type $P_j$, its eigenvalue is

$$
z_j=\frac{N(N-1)}2-j(N-j+1).
\tag{13}
$$

The source $P_p$ has eigenvalue $z_p$. The target decomposition is

$$
(T_N)_{p-1}=\bigoplus_{j=0}^{p-1}L^{p-1-j}P_j,
$$

and every $z_j$ there differs from $z_p$. Thus $B_h$ cannot intertwine the same $G_i$ on source and target, since $ZB_h=B_hZ$ would force $B_h=0$.

Even scalar shifts are impossible. Suppose

$$
G_i^{\rm target}B_h-B_hG_i^{\rm source}=\lambda_i(a)B_h
\quad\text{for all }i.
\tag{14}
$$

Multiplying by $a_i$ and summing would confine $\operatorname{im}B_h$ to a single $Z$ eigenspace. But its projection to $L^{p-1}P_0$ is nonzero: for $k\in P_p$,

$$
\langle B_hk,L^{p-1}\rangle
=(-1)^p(p-1)!\langle h,k\rangle,
$$

and $h\ne0$ at distinct sites. The inherited exact image $B_hR_p=-p!pR_{p-1}/(2p-1)$ is a nonzero vector in the different type $P_{p-1}$. Therefore its image cannot lie in one eigenspace, contradicting (14).

This obstruction does not exclude a different target model, a twisted connection, or the invariant-source criterion in (8). It does exclude applying same-site Bethe diagonalization as though $M_h$ were a scalar spectral intertwiner.

The [primitive-block Dunkl obstruction](dunkl-module-bridge.md) strengthens this limitation. For every $p\ge3$, the actual first primitive block $B_1:P_p\to P_1$ is nonzero but cannot satisfy an ordinary horizontal equation even after assigning it its own constant coupling. Euler forces $\kappa_1=-p/((p-1)(2p-1))$, whose reduced denominator exceeds $N$; the applicable Cherednik category is semisimple, excluding the required positive-degree homomorphism between distinct standard modules. Thus splitting into independently horizontal primitive blocks does not repair the full-map obstruction. The coupled or invariant-image routes remain open.

## A second root moment in the actual row space

The [actual-row calculation](bethe-span-bridge.md) supplies more than the constant function in (9). It defines $X_i=\pi_pN_i|_{P_p}$ and proves that $X_i h\in\mathcal W_h:=\operatorname{im}A_h$, while

$$
\Theta=\sum_i a_iX_i
=\frac{(2p-2)S\,I-\sum_i a_i^2G_i}{p+1},\qquad
S=\sum_i a_i,
$$

has Bethe eigenvalue $T_1=\sum_\alpha t_\alpha$. Thus $h,\Theta h$ lie in the actual row space. Its second-row formula also implies the following additional statement for every $p\ge3$:

$$
\boxed{2T_1^2+(p-1)T_2\ \text{belongs to the actual form-factor span (9)},
\qquad T_2=\sum_\alpha t_\alpha^2.}
\tag{15}
$$

The normalization of the span uses division by the nonzero constant (5); this does not change the vector space.

Here is a derivation that retains the operator correction. Put

$$
\Theta_2=\sum_i a_i^2X_i,\qquad
J_3=\sum_i a_i^3G_i,\qquad S_2=\sum_i a_i^2,\qquad
e_2(a)=\sum_{i<j}a_ia_j.
$$

One has $X_i^2=pX_i/(p+1)$. Indeed $\pi_pN_iv=N_iv-Lf_iv/(p+1)$ for primitive $v$, and $N_iL=LN_i+z_i$ shows that the projected correction in $X_i^2$ is $X_i/(p+1)$.

Let $\mathcal D_{ij}$ be the second-row operator in the companion note. Its formula gives

$$
\begin{aligned}
\sum_{i<j}a_ia_j\mathcal D_{ij}
={}&\frac{1}{p+2}\left[
(2p+1)e_2(a)I-3(p+1)S\Theta
+3(p+1)\Theta^2-(p-1)J_3
+(p-1)(2p-2)S_2I\right]\\
&-(p-2)\Theta_2.
\end{aligned}
\tag{16}
$$

To obtain (16), use

$$
\sum_{i<j}a_ia_j(X_iX_j+X_jX_i)
=\Theta^2-\frac{p}{p+1}\Theta_2,
$$

and

$$
\sum_{i<j}a_ia_j\sigma_{ij}
=J_3-(2p-2)S_2I+(p+1)\Theta_2.
$$

The last identity follows by applying the compressed-number formula to $\sum_i a_i^2\sum_{j\ne i}\sigma_{ij}$. Since $\mathcal D_{ij}h$ and $\Theta_2h$ are already actual rows, equation (16) proves

$$
\left[3(p+1)\Theta^2-(p-1)J_3\right]h\in\mathcal W_h.
\tag{17}
$$

This does not claim that $\Theta^2h$ and $J_3h$ belong separately.

The eigenvalue of $J_3$ on a regular Bethe vector is

$$
j_3=(2p-2)S_2+e_2(a)+T_1^2-ST_1-(p+2)T_2.
\tag{18}
$$

For a direct check, sum $a_i^3/(t_\alpha-a_i)$ over sites and use (1). The root-pair sum is
$2\sum_{\alpha<\beta}(t_\alpha^2+t_\alpha t_\beta+t_\beta^2)=(2p-3)T_2+T_1^2$, while $\sum_i a_i^3c_i=(N-1)S_2+e_2(a)$. These identities give (18).

Substituting (18) into (17), and removing the constant and $T_1$ terms already known to lie in the span, proves (15). This is a statement about actual rows of $M_h$, not about an arbitrary generating set of the Bethe algebra.

## Continuation boundary

The completed result is the exact nonzero Bethe overlap, generic cyclicity of the actual projected-power vector, detection of every regular Bethe eigenline by the actual multiplier, and the explicit actual-row content in (15)--(18) and the companion note. The unresolved step is the joint independence of those images. A useful next theorem would prove the invariant-image criterion in (8), or identify the form-factor span (9) with the full Bethe function algebra while retaining the correction (12).

The same-site scalar intertwiner route is excluded. No complete projected-power determinant, no new full RC range, and no counterexample to RC is claimed. The general polynomial and operator identities were derived symbolically; no finite exterior matrix or numerical rank certificate was assembled.
