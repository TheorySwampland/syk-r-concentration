# A lower parameter Wronskian form of the full remainder map

Date: 2026-10-28. Status: the branch formula, cubic gauge, lower-parameter identification, and resonance calculation below are proved. The unrestricted remainder map is not proved injective. No additional factor family or finite parameter probe is used.

The unit entry was reread in full. The new input is the matched Koszul-module theorem in [descent-intersection.md](descent-intersection.md): on the actual bounded parabolic source, the first collision jet vanishes exactly when the polynomial descends to the full symmetric source. Consequently the original fixed kernel is exactly the kernel of $\mathcal N_nP=\operatorname{rem}_{F(x)}\mathscr VP$ on the complete bounded moment-row module. This note rewrites that entire remainder, retaining both the linear and Koszul generators.

## The branch is a polynomial coordinate chart

Work on the monic chart and put $N=n+1$, $n\ge2$. Write

$$
F(t)=t^n+a_1t^{n-1}+\cdots+a_n,
\qquad
\mathscr V=\partial_x+\sum_{j=1}^{n}
\left(\sum_{r=0}^{j-1}a_rx^{j-1-r}\right)\partial_{a_j},
\qquad a_0=1.
$$

On the divisor $F(x)=0$, use

$$
F(t)=(t-x)H(t),\qquad
H(t)=t^{n-1}+c_1t^{n-2}+\cdots+c_{n-1}.
$$

Set $c_0=1$, $c_n=0$, and write

$$
a_j=c_j-xc_{j-1},\qquad
A(z)=\sum_{j=0}^{n}a_jz^j=(1-xz)B(z),\qquad
B(z)=\sum_{j=0}^{n-1}c_jz^j.
\tag{1}
$$

These substitutions identify $\mathbb C[a_1,\ldots,a_n,x]/(F(x))$ with the polynomial ring $\mathbb C[c_1,\ldots,c_{n-1},x]$. Denote restriction by $\rho$. Thus

$$
\boxed{\mathcal N_nP=0\quad\Longleftrightarrow\quad\rho(\mathscr VP)=0.}
\tag{2}
$$

This is a polynomial identity on the entire branch, rather than a test at a chosen root configuration.

On this chart, $q_j(a,x)=\sum_{r<j}a_rx^{j-1-r}=c_{j-1}$. If $U$ depends only on $a$, let $u(c,x)=U(c_j-xc_{j-1})$ and use a prime for $\partial_x$ holding $c$ fixed. Then

$$
\boxed{\rho(\mathscr VU)=-u'.}
\tag{3}
$$

More generally, $\rho(\mathscr VP)=2\rho(\partial_x^{\mathrm{explicit}}P)-(\rho P)'$. The sign in (3) is important: coefficient differentiation is not discarded when restricting to the collision.

## Complete branch formula on the BGK presentation

Retain the normalized linear generators

$$
K_j^{(n)}(a,x)=\sum_{r=0}^{j}(3r-2j)(-1)^r
\binom{2n}{r}a_{j-r}x^r,
\qquad1\le j\le n,
$$

and put $\kappa_j=\rho K_j^{(n)}$. Their generating polynomial, with coefficients through degree $n$ retained, is

$$
\kappa(z)=-2z(1-xz)^{2n}
\left((1-xz)B'(z)+(n-1)xB(z)\right).
\tag{4}
$$

Here $B'(z)$ denotes differentiation in $z$, unlike the $x$ prime used for branch coefficient functions. The generator formula from [descent-intersection.md](descent-intersection.md) gives

$$
\rho(\mathscr VK^{(n)})(z)
=-\frac{(2n-1)z}{1-xz}\kappa(z)
-2(n+1)zB(z)(1-xz)^{2n-1}.
\tag{5}
$$

Differentiating (4) with respect to $x$ and eliminating its last $B$ term from (5) yields the exact identity

$$
\boxed{
\rho(\mathscr VK_j^{(n)})
=\frac{n+1}{n-1}\kappa_j'
+\frac{6n}{n-1}
\sum_{h=0}^{j-2}x^h\kappa_{j-1-h}.}
\tag{6}
$$

The empty sum for $j=1$ is zero. Therefore a linear-generator term with branch coefficient $u_j=\rho U_j$ contributes

$$
\frac{n+1}{n-1}u_j\kappa_j'-u_j'\kappa_j
+\frac{6n}{n-1}u_j
\sum_{h=0}^{j-2}x^h\kappa_{j-1-h}.
\tag{7}
$$

For the Koszul part, put

$$
\alpha_r=(-1)^r\binom{2n}{r},\qquad
B(z)^2=\sum_r\gamma_rz^r,
\qquad
d_r=\rho b_r=\gamma_r-2x\gamma_{r-1}+x^2\gamma_{r-2}.
$$

The generator $Z_{ij}=\alpha_jb_ix^j-\alpha_ib_jx^i$ restricts to

$$
\zeta_{ij}=\alpha_jd_ix^j-\alpha_id_jx^i.
$$

Since $b_i$ is a coefficient polynomial, (3) gives $\rho(\mathscr Vb_i)=-d_i'$. If $v_{ij}=\rho V_{ij}$ and

$$
\operatorname{Wr}(f,h)=f'h-fh',
$$

then the exact Koszul contribution is

$$
\boxed{
\rho\bigl(\mathscr V(V_{ij}Z_{ij})\bigr)
=\alpha_j\operatorname{Wr}(x^j,v_{ij}d_i)
-\alpha_i\operatorname{Wr}(x^i,v_{ij}d_j).}
\tag{8}
$$

Consequently the full remainder equation on the bounded BGK presentation is the sum of (7) and (8), equal to zero. The functions $u_j,v_{ij}$ are the actual pullbacks of coefficient polynomials of degrees at most $n-1,n-2$ on the monic chart; they are not arbitrary independent functions of $c,x$. Presentations of the zero polynomial are still quotiented out.

## The cubic gauge is exact

The triangular correction in (6) can be removed without changing the represented row polynomial. Set

$$
\widetilde\kappa(z)=(1-xz)^{-3}\kappa(z)\pmod{z^{n+1}},
$$

$$
\widetilde u_j=u_j-3xu_{j+1}+3x^2u_{j+2}-x^3u_{j+3},
\tag{9}
$$

where indices above $n$ are zero. These changes are inverse transpose triangular transformations, so

$$
\sum_{j=1}^{n}u_j\kappa_j
=\sum_{j=1}^{n}\widetilde u_j\widetilde\kappa_j.
$$

The complete linear contribution (7) becomes

$$
\boxed{
\frac1{n-1}\sum_{j=1}^{n}
\left((n+1)\widetilde u_j\widetilde\kappa_j'
-(n-1)\widetilde u_j'\widetilde\kappa_j\right).}
\tag{10}
$$

For a direct verification, let $T$ denote multiplication of coefficient series by $z/(1-xz)$ and let $G$ be multiplication by $(1-xz)^{-3}$. Then $G'=3GT$. Under $\widetilde\kappa=G\kappa$, $\widetilde u=G^{-T}u$, the extra coefficient is

$$
\frac{6n}{n-1}GTG^{-1}
-\left(\frac{n+1}{n-1}+1\right)G'G^{-1}=0.
$$

Thus the exponent three is forced by the actual coefficients, rather than selected as an approximation.

There is also an exact parameter reduction. Substituting (4) into (9) gives

$$
\boxed{
\widetilde\kappa(z)
=-2z(1-xz)^{2n-3}
\left((1-xz)B'(z)+(n-1)xB(z)\right)
=K^{(n-1)}(B,x;z).}
\tag{11}
$$

The last expression is the same linear-row generator formula for moment parameter $n-1$. Its coefficient of $z^n$ is retained here, in addition to the usual indices $1,\ldots,n-1$. That extra generator must not be removed.

On the monic chart every polynomial row syzygy has a unique free-frame expression $P=\sum_{j=1}^n U_j^{\mathrm{fr}}(a)K_j^{(n)}$. This follows from the nonzero constant leading $x$ coefficients of the $K_j$ and successive polynomial elimination. Hence (9)–(11) can be applied to the entire row module after converting the Koszul terms into that frame. The resulting free-frame coefficients need not retain the original BGK degree bounds individually. The actual bound must still be imposed on $P$, or retained through the original bounded presentation (7)–(8).

Two features prevent replacing (10) by the smaller rectangle theorem: the coefficient $\widetilde u_j$ depends on the distinguished root, and the coefficient $\widetilde\kappa_n$ survives. Both are present in the exact formula.

## A genuine indicial resonance

At $B(z)=1$, equation (4) gives

$$
\kappa_j=2(n-1)(-1)^j\binom{2n}{j-1}x^j.
$$

The coefficient of $x^{j-1}$ in the normal derivative (6), relative to this leading scalar, is

$$
\rho_j=\frac{(n-2)j+3}{n-1}.
\tag{12}
$$

A branch coefficient proportional to $x^r$ therefore has normal indicial factor $\rho_j-r$. For $n\ge4$, among $1\le j\le n$ the only integer $\rho_j$ is $\rho_3=3$. The allowed bounded linear coefficient degree already includes this cubic resonance.

It is realized by the nonzero actual row syzygy

$$
P_n=a_1^3K_3^{(n)},\qquad n\ge4.
\tag{13}
$$

Before setting $a_0=1$, multiply by $a_0^{n-4}$ to obtain homogeneous coefficient degree $n$. Thus (13) belongs to the stated bounded parabolic source, and its moment row is zero by construction.

The pure branch $B=1$ kills its normal symbol, but not its full normal. Write $a_1=c_1-x$ and set $C=2n(n-1)(2n-1)$. Directly,

$$
\kappa_3=-6c_3+6(n+1)c_2x-6nc_1x^2-Cx^3,
$$

$$
\rho(\mathscr VK_3^{(n)})=6(n-1)c_2-3Cx^2.
$$

Using $\mathscr Va_1=1$ gives

$$
\boxed{
\rho(\mathscr VP_n)
=3(c_1-x)^2\left(
-6c_3+4(n+2)c_2x+2(n-1)c_1c_2
-2n(2n^2-3n+4)c_1x^2
\right).}
\tag{14}
$$

This is nonzero, while its specialization at all $c_j=0$ vanishes. The coefficient $-18(c_1-x)^2c_3$ makes the distinction explicit for every $n\ge4$. Thus testing only the pure-branch indicial factors would miss an actual bounded row vector. Equation (13) is not a structural kernel of the full remainder map.

The calculation isolates an obstruction to a diagonal indicial argument, not a classification of arbitrary linear combinations: distinct generator terms can also meet in the same transverse degree, and their actual coupling remains in (7)–(10).

## Remaining joint exactness

Let $\Gamma_n$ be the full bounded BGK generator map into the literal parabolic row module, and let $\mathcal W_n$ be the branch operator given by (7)–(8). Equations (2)–(8) prove

$$
\mathcal W_n=\rho\mathscr V\Gamma_n.
$$

The desired full theorem is the exact equality

$$
\boxed{\ker\mathcal W_n=\ker\Gamma_n.}
\tag{15}
$$

The matched Weyman Koszul vanishing identifies the kernel of the collision jet on the entire parabolic source with the symmetric subspace. It does not itself prove (15) after restriction to the moment-row module. The cubic gauge (10) and lower-parameter identity (11) retain that restricted problem as an explicit weighted Wronskian system; the transformed coefficient dependence and extra generator remain essential.

No exact complex or resonance theorem proving (15), and no nonzero class in its quotient, has been obtained here. The unrestricted fixed rectangle map and RC remain unresolved.
