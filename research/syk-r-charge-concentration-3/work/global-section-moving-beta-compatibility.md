# Actual first compatibility for a pencil of beta supports

Date: 2026-10-28. Status: dense actual first compatibility excludes every moving-beta family below whose shared gamma map has rank at least three. The remaining first equations reduce to a fixed-response branch or one explicit four-parameter core, with arbitrary fixed first-kernel directions retained. This is a first-compatibility theorem, not a claim that the first-kernel image is also a global-kernel image.

The unit [entry](../ENTRY.md) was reread in full. The exterior family in [shadow-moving-beta-family.md](shadow-moving-beta-family.md) is used as input, without re-review. The same actual base, joint-column quotient, full coefficient family, and affine constant term are retained. No finite physical parameter enumeration or numerical rank certificate is used.

## Actual family and density hypothesis

Put $p=2s\ge4$. Fix a $p$-plane $R\subset W^*$, a volume $\nu\in\Lambda^pR$, and $h_1,h_2$ independent modulo $R$. Let $K\subseteq K_1$ be a fixed actual source subspace, and suppose its response is

$$
\Gamma_k=q_1\otimes\lambda_1(k)+q_2\otimes\lambda_2(k),
$$

$$
\boxed{\lambda_i(k)=h_i\wedge\gamma(k)+d_i(k)\nu,\qquad i=1,2,}
\tag{1}
$$

where $q_1,q_2$ are independent actual joint-column quotient classes, $\gamma:K\to\Lambda^{p-1}R$ is nonzero, and $d_i$ are linear. These $d_i$ are coefficient functionals, distinct from the complete affine constant first map $\mathsf c$ below.

Use volume duality to write $\gamma(k)=\iota_{x(k)}\nu$, with $x(k)\in R^*$. Define

$$
V_0=\operatorname{im}(x,d_1,d_2)\subseteq R^*\oplus\mathbf k^2,
\qquad G=\operatorname{im}x,\quad r=\dim G,
$$

$$
t=\dim\bigl(V_0\cap(0\oplus\mathbf k^2)\bigr),
\qquad\dim V_0=r+t,\quad0\le t\le2.
\tag{2}
$$

The kernel of this parameter map is exactly $\ker\Gamma$.

Keep the full corrected first equation

$$
\Phi_\tau=\mathsf c+E_\tau.
\tag{3}
$$

Assume its generic kernel is nonzero and that the projective first-kernel incidence projects densely onto $\mathbb P(K)$. Its generic corank is arbitrary. No density assertion about global sections is assumed.

## Exact free image

The actual critical omitted coefficient supplies independent linear coordinates

$$
z\in R,\qquad A_1,A_2:R^*\to R\text{ skew}.
$$

They arise respectively from the duals of $\Lambda^{p-1}R$, $h_1\Lambda^{p-2}R$, and $h_2\Lambda^{p-2}R$ inside the critical omitted-dual space. The three subspaces are independent, so all these coordinates are independently available in the actual coefficient family. All other omitted coordinates remain free.

With fixed signs absorbed into the skew maps, the response of $k$ is the pair

$$
\boxed{
E_\tau(k)=
\bigl(-A_1x+d_1z+h_1x(z),\
-A_2x+d_2z+h_2x(z)\bigr).
}
\tag{4}
$$

Identify the fixed target subspace containing every such pair with

$$
\mathcal S=R\oplus R\oplus\mathbf k,
\qquad(b_1,b_2,e)\longmapsto(b_1+e h_1,b_2+e h_2).
$$

For $x\ne0$, its image as the omitted coefficients vary is exactly

$$
\boxed{
I_{x,d}=\{(b_1,b_2,e)\in\mathcal S:
x(b_i)=d_i e\ (i=1,2)\},
\qquad\dim I_{x,d}=2p-1.
}
\tag{5}
$$

To see surjectivity, choose $z$ with $x(z)=e$. The skew evaluations $A_i x$ independently fill $\ker x\subset R$, so (4) gives every remaining pair satisfying the two displayed equations.

## The affine constant on the invisible source

First-image density and (5) imply $\mathsf c(K)\subseteq\mathcal S$. Write

$$
\mathsf c(k)=(b_1(k),b_2(k),e(k)).
$$

For generic $k$, compatibility requires $-\mathsf c(k)\in I_{x(k),d(k)}$. The subspaces in (5) are linear, so the sign is immaterial. The resulting polynomial identities are

$$
\boxed{x(k)b_i(k)=d_i(k)e(k)\qquad(i=1,2),}
\tag{6}
$$

for every $k$.

Let

$$
I=\bigcap_{(x,d)\in V_0} I_{x,d}.
$$

Adding a vector of $\ker\Gamma$ to a generic source leaves its free image unchanged. Linearity of $\mathsf c$ and density therefore give

$$
\boxed{\mathsf c(\ker\Gamma)\subseteq I.}
\tag{7}
$$

This is the exact common-image constraint on the actual constant term; its dimension is small enough to be decisive.

If $t>0$, a nonzero vertical parameter $(0,d_1,d_2)$ forces $e=0$ in $I$, and the remaining conditions give $b_i\in G^\perp$. Hence

$$
I=(G^\perp)^2\oplus0,\qquad\dim I=2(p-r).
$$

If $t=0$, the two $d_i$ are linear functions of $x\in G$. Choose $w_i\in R$ representing them. Then

$$
I=\{(e w_1+u_1,e w_2+u_2,e):u_i\in G^\perp\},
\qquad\dim I=2(p-r)+1.
$$

Together,

$$
\boxed{\dim I=2(p-r)+\varepsilon,
\qquad\varepsilon=1\text{ if }t=0,\quad\varepsilon=0\text{ if }t>0.}
\tag{8}
$$

## Dense compatibility excludes gamma rank at least three

Let $Z_c=\ker\Gamma\cap\ker\mathsf c$ be the fixed first-compatible space. The effective source after removing it has dimension

$$
\begin{aligned}
h_{\mathrm{eff}}=\dim(K/Z_c)
&=\dim V_0+\operatorname{rank}(\mathsf c|_{\ker\Gamma})\\
&\le2p-r+t+\varepsilon.
\end{aligned}
\tag{9}
$$

At a generic compatible source, $x\ne0$ by first-image density. The constant-rank tangent identity puts its free-response image inside the image of the full first matrix. Equation (5) therefore makes the generic first rank at least $2p-1$.

Moreover the effective first kernel is nonzero: dense first image cannot be contained in the proper fixed space $Z_c$. Thus $h_{\mathrm{eff}}$ is strictly larger than that generic rank, giving $h_{\mathrm{eff}}\ge2p$. Equation (9) yields

$$
\boxed{r\le t+\varepsilon.}
\tag{10}
$$

Since $t\le2$, every case with $r\ge3$ is impossible. In particular, the full moving family of [shadow-moving-beta-family.md](shadow-moving-beta-family.md), whose gamma image has dimension $p\ge4$, cannot satisfy dense actual first compatibility, even after adding arbitrary invisible source directions.

The only possibilities left by (10) are $r=1$ and the case $r=t=2$.

## Rank-one gamma with a vertical parameter is fixed

Suppose $r=1$ and $t>0$. Write $x=\xi x_0$ and choose a section of $V_0\to\mathbf k x_0$. Its graph parts in $d_i$ can be absorbed by fixed shifts of $h_i$ within $R$. Thus $d$ depends only on the independent vertical parameters.

Modulo $I=(\ker x_0)^2$, the free map (4) is

$$
(\xi,d_1,d_2)\longmapsto\zeta(d_1,d_2,\xi),
\qquad\zeta=x_0(z).
$$

The constant map factors through $V_0$ in this quotient. Equation (6) makes its last component $\zeta_0\xi$: set $\xi=0$ and vary the nonzero vertical parameters first. The other two components are then $\zeta_0d_i$. Therefore the full projected map is

$$
(\zeta+\zeta_0)(d_1,d_2,\xi).
\tag{11}
$$

The displayed parameter map is injective on $V_0$. For generic omitted coefficients, (11) forces every first-compatible source into $\ker\Gamma$, and then into $Z_c$. The entire first kernel is fixed, contradicting dense first image in $\mathbb P(K)$. Thus $r=1,t>0$ is excluded.

If $r=1,t=0$, every parameter is proportional to one scalar and $\Gamma(K)$ is one-dimensional, generated by a fixed rank-two Grassmann-line response. Equations (9)--(10) force

$$
h_{\mathrm{eff}}=2p,\qquad
\operatorname{rank}_{\mathrm{gen}}\Phi=2p-1,
$$

and $\mathsf c(\ker\Gamma)$ is the whole fixed free image. The generic first kernel is $Z_c$ plus one affine moving line, exactly the fixed-response normal form in [global-section-rank-two-cartan.md](global-section-rank-two-cartan.md). Its proven global exclusion applies when $Z_c=0$; it is not transferred automatically to a moving cancellation with nonzero $Z_c$.

## The only other residual parameter space

It remains that $r=t=2$. Now

$$
V_0=G\oplus\mathbf k^2,\qquad\dim V_0=4,
\qquad I=(G^\perp)^2.
$$

Equality must hold throughout (9), so

$$
\boxed{h_{\mathrm{eff}}=2p,\quad
\mathsf c(\ker\Gamma)=I,\quad\dim I=2p-4,
\quad\operatorname{rank}_{\mathrm{gen}}\Phi=2p-1.}
\tag{12}
$$

In particular, if the generic first corank is $f$, then $\dim Z_c=f-1$. These fixed directions have not been removed from the actual problem; (12) only describes the quotient by them.

Choose $R=R_0\oplus S$ with $R_0$ dual to $G$ and $S=G^\perp$, and choose $j:I=S^2\to\ker\Gamma$ with $\mathsf c\circ j=\operatorname{id}_I$. Choose a lift $e:V_0\to K$, adjusted by $j(I)$ to remove its constant $I$ component.

In the remaining quotient target $R_0^2\oplus\mathbf k$, equation (6) determines the constant map completely. Its last component is $x(\zeta_0)$ for one fixed $\zeta_0\in R_0$, and its first two components are

$$
B_i x+d_i\zeta_0,
$$

where each $B_i:G\to R_0$ is skew. This follows by first setting $x=0$ and then comparing the independent coefficients of $d_1,d_2$ in (6). Every such constant map is supplied by one actual omitted coefficient, so translate that coefficient to absorb it. Any resulting constant $I$ component is removed again by changing $e$ through $j(I)$; this does not change its free response because $j(I)\subseteq\ker\Gamma$.

## Exact five-by-four core and invisible lift

Fix an alternating isomorphism $J:G\to R_0$ with $J^2=-I$ in dual coordinates. Write the actual skew coefficient blocks and vector as

$$
A_i|_G=(a_iJ,C_i):G\longrightarrow R_0\oplus S,
\qquad z=z_0+z_S,
$$

where $a_1,a_2,z_0,z_S,C_1,C_2$ are independently supplied by the corresponding actual linear coefficient projections. The effective quotient first map is

$$
\boxed{(x,d_1,d_2)\longmapsto
(-a_1Jx+d_1z_0,\ -a_2Jx+d_2z_0,\ z_0\cdot x).}
\tag{13}
$$

For $z_0\ne0$, its kernel is exactly the line generated by

$$
v_\tau=(Jz_0,-a_1,-a_2).
\tag{14}
$$

Indeed, the last equation makes $x$ proportional to $Jz_0$, and the first two equations then determine both $d_i$. This is a symbolic core valid for every $p$, not a numerical rank calculation.

The remaining $I$ component of the free response of (14) is

$$
(-C_1Jz_0-a_1z_S,\ -C_2Jz_0-a_2z_S).
$$

Hence one complete polynomial first generator modulo $Z_c$ is

$$
\boxed{
k_\tau=e(Jz_0,-a_1,-a_2)
+j(C_1Jz_0+a_1z_S,\ C_2Jz_0+a_2z_S).
}
\tag{15}
$$

Its highest homogeneous source is the quadratic invisible vector

$$
\boxed{k_2(\tau)
=j(C_1Jz_0+a_1z_S,\ C_2Jz_0+a_2z_S).}
\tag{16}
$$

It is not identically zero, since $S$ is nonzero and the cross blocks $C_i$ are independent. Every actual generic first kernel has the form

$$
\boxed{\ker\Phi_\tau=Z_c\oplus\mathbf k k_\tau.}
\tag{17}
$$

The rows now have a fixed common $(p-2)$-factor. Indeed a two-dimensional subspace of $\Lambda^{p-1}R$ has a common $(p-2)$-factor, so after a fixed basis choice $\gamma$ ranges in $\rho_{p-2}\wedge\langle u,v\rangle$ and $\nu=\rho_{p-2}\wedge u\wedge v$.

## Actual constraints and continuation boundary

The actual directions still satisfy

$$
\lambda_i(k)(D)=\lambda_i(k)(a_a)=\lambda_i(k)(b_a)=0
\quad(i=1,2;\ k\in K),
$$

and every endpoint and correction must still solve its original joint-column and Cartan equations. The derivation above did not replace those coefficient forms by freely chosen target matrices.

The concrete gain is exclusion of gamma rank at least three and the exact first normal forms of the remaining cases. In particular the full moving-beta equality model cannot itself meet dense actual first compatibility. A rank-two gamma restriction with two independent vertical coefficients remains a precise possible first-equation type.

If $Z_c=0$ and the line (15) were globally compatible, its leading Cartan equation would force the potential of (16), evaluated at the same omitted tuple, to vanish. For arbitrary first corank, a proposed global section may also contain a moving $Z_c$ component and cancel that equation. Neither dense first image nor fixed-source Cartan faithfulness removes that possibility by itself. Thus (16) is handed off as an actual correlated source formula, not as an already isolated zero Cartan class.
