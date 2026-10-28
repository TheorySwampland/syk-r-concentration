# Common-fiber pairing for the descended source

Date: 2026-10-28. Status: the common-radical conductor criterion, coherent-resultant detection, and exact special-source gradient formula below are proved. They do not establish full descended faithfulness. The unit entry was reread in full; no finite parameter enumeration or numerical rank computation was used.

The all-multiplier lift is the original polynomial lift from [the conormal formulation](rectangle-conormal-closure.md). The [normalization jet complex](normalization-jet-complex.md) retains its ordinary and primitive-placement obstructions. This note works directly with the lift, so neither obstruction is discarded by a quotient or by a choice of ordinary primitive.

## The actual pairing and its upper-coordinate fiber

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j,
\qquad n\ge2.
$$

The established square-power theorem gives the actual isomorphism $\alpha_n:S_n\to R_{2n}$. For an ambient square-coordinate parameter $B$, define

$$
\Lambda_B=\operatorname{ev}_B\circ\alpha_n^{-1},\qquad
\mathcal C_B(h,d)=\Lambda_B(hd),\qquad h,d\in R_n.
\tag{1}
$$

Fix $\beta=(\beta_0,\ldots,\beta_n)$ with $\beta_0\ne0$, and vary all remaining coordinates $B_{n+1},\ldots,B_{2n}$ freely. Define the common radical on this entire fiber by

$$
\boxed{
C_\beta=\{d\in R_n:\mathcal C_{(\beta,\gamma)}(h,d)=0
\text{ for every }h\in R_n\text{ and every }\gamma\in\mathbb C^n\}.}
\tag{2}
$$

This is not the radical at one generic ambient parameter. Individual middle catalecticants may be degenerate; (2) imposes their complete common condition along the upper-coordinate fiber.

Put

$$
J=(b_0,\ldots,b_{2n}),\qquad
J_\beta=\left(b_r-\frac{\beta_r}{\beta_0}b_0:1\le r\le n\right).
$$

**Theorem.** The common radical is exactly the critical conductor

$$
\boxed{
C_\beta
=\{d\in R_n:dR_n\subseteq(J_\beta J^{n-1})_{2n}\}
=\bigl(J_\beta J^{n-1}:\mathfrak m^n\bigr)_n.}
\tag{3}
$$

**Proof.** Let

$$
L_\beta=\left(B_r-\frac{\beta_r}{\beta_0}B_0:1\le r\le n\right)\subset S.
$$

A homogeneous $H\in S_n$ vanishes on the affine fiber with first coordinates $\beta$ if and only if $H\in(L_\beta)_n$. Indeed, modulo $L_\beta$ it is a homogeneous degree-$n$ polynomial in $B_0$ and the $n$ upper coordinates. Substituting the nonzero value $B_0=\beta_0$ makes it zero identically only when every coefficient is zero.

Apply this to $H=\alpha_n^{-1}(hd)$. Since $\alpha_n$ is injective,

$$
\alpha_n((L_\beta)_n)
=\sum_{r=1}^{n}
\left(b_r-\frac{\beta_r}{\beta_0}b_0\right)
\alpha_{n-1}(S_{n-1})
=(J_\beta J^{n-1})_{2n}.
$$

Testing every $h\in R_n$ proves (3). The last equality uses that degree-$n$ monomials generate $\mathfrak m^n$ and that the relevant ideal starts in degree $2n$. $\square$

The factor $J^{n-1}$ is part of the theorem. Replacing it by arbitrary degree-$(2n-2)$ polynomials would change the common-radical condition and lose the normalization image.

## Exact reduction of the full all-multiplier condition

Let $c_0,\ldots,c_n\in R_n$ be the actual coefficient vector of a descended source, and put

$$
\Theta_h(B)=\sum_{r=0}^{n}B_r\alpha_n^{-1}(hc_r),\qquad
d_\beta=\sum_{r=0}^{n}\beta_rc_r.
$$

Then

$$
\boxed{
\Theta_h=0\text{ for every }h\in R_n
\quad\Longleftrightarrow\quad
d_\beta\in C_\beta\text{ for every }\beta\text{ with }\beta_0\ne0.}
\tag{4}
$$

On the fiber with lower coordinates $\beta$, the left side evaluates to $\alpha_n^{-1}(h d_\beta)(\beta,\gamma)$, giving the forward implication and its converse on that fiber. If the right side holds for every such $\beta$, the polynomial $\Theta_h$ vanishes on the dense open $B_0\ne0$, and is therefore zero identically.

Thus proving $C_\beta=0$ for a generic lower-coordinate fiber would imply faithfulness even for arbitrary coefficient vectors supported on the first $n+1$ square coordinates. Such a theorem has not been proved here. If $C_\beta$ is nonzero, the particular linear section $d_\beta$ and its descended integrability still have to be retained.

## Geometry of the fiber does not give a complete intersection

The set-theoretic projective zero locus of $J_\beta$ has an exact description. On $a_0\ne0$, put $u_r=a_r/a_0$. Its equations recursively determine one point:

$$
u_0=1,\qquad
u_r=\frac12\left(\frac{\beta_r}{\beta_0}
-\sum_{i=1}^{r-1}u_i u_{r-i}\right),\quad1\le r\le n.
\tag{5}
$$

On $a_0=0$, the same equations have reduced locus

$$
\boxed{a_0=a_1=\cdots=a_{\lfloor n/2\rfloor}=0.}
\tag{6}
$$

The proof is the lowest-nonzero-coefficient argument for a square: if $a_j$ is the first nonzero coefficient, its square begins at index $2j$. Thus the fiber retains the projective subspace of dimension $\lceil n/2\rceil-1$ in (6), in addition to the point (5). In particular, no generic complete-intersection pairing for the $n$ generators of $J_\beta$ is being assumed. The nonreduced structure in (3) is also retained.

## Coherent-resultant detection on every fiber

Let $q$ be any nonzero binary form of degree $n$ and define

$$
d_q(F)=\operatorname{Res}_{n,n}(F,q)\in R_n.
$$

For the generic degree-$2n$ form $G_B$, multiplicativity of the resultant and injectivity of $\alpha_n$ give the exact identity

$$
\boxed{\alpha_n^{-1}(d_q^2)(B)=\operatorname{Res}_{2n,n}(G_B,q).}
\tag{7}
$$

Indeed, substituting $G_B=F^2$ into the right side gives $\operatorname{Res}(F,q)^2$.

**Theorem.** For every $\beta_0\ne0$ and every nonzero $q$,

$$
\boxed{d_q\notin C_\beta.}
\tag{8}
$$

**Proof.** Use the actual multiplier $h=d_q$ in (2). The polynomial on the right of (7) cannot vanish on the whole upper-coordinate fiber. Each finite root of $q$ imposes a nontrivial linear condition on the free upper coefficients of $G_B$, because its constant coefficient $B_{2n}$ is free. The finite union of these proper hyperplanes does not fill the fiber. A root at infinity causes no obstruction because $G_B$ has fixed nonzero leading coefficient $\beta_0$. Thus some parameter on the fiber has nonzero resultant, proving (8). $\square$

There is a uniform dimension consequence. Put $m=\dim R_n=\binom{2n}{n}$. The genuine resultant/Hermite identification sends the pure powers $q^n$ to $d_q$; it is an isomorphism because symmetric root polynomials of width $n$ are exactly homogeneous coefficient polynomials of degree $n$. Therefore the projective coherent-resultant locus is a linear image of the degree-$n$ Veronese embedding of $\mathbb P^n$, and has dimension $n$. It spans $\mathbb P(R_n)$.

Since the projective linear space $\mathbb P(C_\beta)$ is disjoint from that locus by (8), the projective dimension theorem gives

$$
\boxed{\operatorname{codim}_{R_n}C_\beta\ge n+1.}
\tag{9}
$$

This detects the complete coherent cone and gives a bound on the common radical. It does not imply that the common radical is zero: a proper linear subspace can avoid a Veronese variety while still containing other vectors.

## The special descended vector is an actual transformed gradient

Let $W=\mathbb C[x]_{\le n}$, with basis $1,x,\ldots,x^n$. Represent a full symmetric source $P$ by a homogeneous tensor polynomial

$$
\mathcal R(z_0,\ldots,z_n)\in\operatorname{Sym}^{n+1}W.
$$

Let

$$
\rho:\operatorname{Sym}^{n}W\xrightarrow{\sim}R_n
$$

be the actual root-to-coefficient Hermite map. It is normalized on pure powers by

$$
\rho(q^n)(F)=\operatorname{Res}_{n,n}(F,q).
$$

Distinguished-slot comultiplication gives exactly

$$
[x^r]P(Y,x)=\frac1{n+1}\rho(\partial_{z_r}\mathcal R)(F).
$$

Thus the normalized row coefficients are

$$
\boxed{
c_r=\frac{(-1)^r}{(n+1)\binom{2n}{r}}
\rho(\partial_{z_r}\mathcal R),}
\tag{10}
$$

with the same sign convention as the incidence coefficient source. In particular, if

$$
v_r(\beta)=\frac{(-1)^r\beta_r}{\binom{2n}{r}},
$$

then

$$
\boxed{d_\beta=\frac1{n+1}\rho(\partial_{v(\beta)}\mathcal R).}
\tag{11}
$$

Equations (4) and (11) preserve the full special-source constraint. Equivalently, the vectors $\rho^{-1}((n+1)(-1)^r\binom{2n}{r}c_r)$ are the partial derivatives of one homogeneous polynomial and have all corresponding mixed-partial compatibilities. The map $\rho$ cannot be replaced by the identity on raw coefficient vectors.

## Remaining faithful pairing

The unresolved statement is now exact: a nonzero $\mathcal R$ must have some lower-coordinate parameter $\beta$ and some multiplier $h\in R_n$ for which the vector in (11) is detected by the full fiber pairing (2). A proof that every $C_\beta$ is zero would be sufficient but stronger than necessary. Otherwise one must exclude the transformed-gradient linear section (11) from this correlated family of common radicals.

The resultant detection theorem does not accomplish that exclusion for arbitrary gradients. The conductor criterion (3) retains the actual $J^{n-1}$ image and all multipliers, so ordinary cone exactness, a single catalecticant, or an unrelated choice of primitives cannot replace it. No ordinary-homology torsion vanishing is assumed.

No nonzero descended source satisfying all $\Theta_h=0$ has been constructed, and full special-source faithfulness, rectangle injectivity, and RC remain unresolved.
