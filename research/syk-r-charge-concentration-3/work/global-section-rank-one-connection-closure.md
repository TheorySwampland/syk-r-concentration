# A nonzero connection defect closes the rank-one first branch

Date: 2026-10-28. Status: the connection-defect factorization, its nonvanishing, and the uniform rank-one first-branch bound below are proved. In particular the branch $h=p+3$, $R=1$ is excluded. The proof concerns the full actual pencil kernel, not an arbitrary source slice. It does not close the remaining first ranks or universal RC. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The exact endpoint connection, common actual quotient, and full second obstruction are retained. No finite parameter instance or numerical rank certificate is used. Earlier notes remain unchanged.

## The full rank-one first family

Put $p=2s\ge4$. Fix the actual generic base and independent first layers

$$
A=\sum_i a_iF_i,\qquad B=\sum_i b_iF_i,
\qquad \mathbb K=\mathbf k(a_i,b_i),
$$

with the actual injective joint-column map $J:P\to\bar T^2$. Let $K=K_1$ be the full linear pencil kernel and write

$$
h=\dim K\ge2,\qquad
\Phi_\tau=c+E_\tau:K\longrightarrow V,
\qquad \operatorname{rank}_{\mathrm{gen}}\Phi_\tau=1.
\tag{1}
$$

Since $1<p$, the constant-first-kernel lemma makes the complete first-compatible kernel the fixed space

$$
Z_c=\ker c\cap\bigcap_\sigma\ker E_\sigma,
\qquad \dim Z_c=h-1.
$$

The common invisible space $Z=\ker\Gamma$ contains it. The whole-pencil coefficient-plane theorem excludes $Z=K$, so $Z=Z_c$ has codimension one. The completed [codimension-one annihilator theorem](global-section-codimension-one-annihilator.md) then gives nonzero factors, with the harmless response-action sign absorbed into $q$,

$$
\boxed{
\Gamma_k(\theta)=\alpha(k)\lambda(\theta)q,
\qquad
Z=\ker\alpha,
\quad 0\ne q\in\mathcal R:=\bar T^2/JP.
}
\tag{2}
$$

The coefficient functional $\lambda$ is allowed to have arbitrary actual graded components. No decomposability or support condition is imposed on it. It annihilates both pencil directions and every ineffective coefficient direction, as follows from the corresponding actual response identities. Its factors may depend rationally on all fixed first-layer coefficients.

## The exact symmetric transport response

For a rational section $z=xu_0+yu_1$ of $Z$, let $T_z:\mathcal A\to P$ be its unique actual invisible transport,

$$
JT_z(\theta)=(F_\theta u_0,F_\theta u_1).
$$

Define the symmetric response

$$
\mathcal S_z(\theta,\eta)
=F_\theta T_z(\eta)+F_\eta T_z(\theta)\in\bar T.
\tag{3}
$$

It is bilinear in the coefficient directions and linear over $\mathbb K$ in $z$.

The [actual endpoint connection](global-section-connection-criterion.md) is

$$
\nabla_{a_i}z=\partial_{a_i}z+xT_z(F_i),
\qquad
\nabla_{b_i}z=\partial_{b_i}z+yT_z(F_i).
\tag{4}
$$

Here $T_z(F_i)$ denotes its value on the coefficient basis direction corresponding to $F_i$. Both derivatives lie in the full $K$, even though their membership in $Z$ is not yet known. The exact identities are

$$
\Gamma_j(\nabla_{a_i}z)=[(\mathcal S_z(i,j),0)],
\qquad
\Gamma_j(\nabla_{b_i}z)=[(0,\mathcal S_z(i,j))].
\tag{5}
$$

The source correction terms in (4) are essential to (5). No derivative of a rational section is replaced by a coefficient-constant vector.

Let $\lambda_i=\lambda(F_i)$. From (2)--(5),

$$
[(\mathcal S_z(i,j),0)]
=\alpha(\nabla_{a_i}z)\lambda_jq,
\qquad
[(0,\mathcal S_z(i,j))]
=\alpha(\nabla_{b_i}z)\lambda_jq.
$$

Symmetry in $i,j$ forces scalars $a(z),b(z)$ such that

$$
\boxed{
\alpha(\nabla_{a_i}z)=a(z)\lambda_i,
\qquad
\alpha(\nabla_{b_i}z)=b(z)\lambda_i.
}
\tag{6}
$$

For example, choose one index with $\lambda_i\ne0$ and compare all others to it. These are $\mathbb K$-linear functionals on $Z$: the Leibniz term in $\nabla(fz)$ is a scalar multiple of $z$, and $\alpha(z)=0$ removes it after applying $\alpha$.

## Quotient by the full cross-image

The actual pencil has an injective cross-image map

$$
\Omega:K\hookrightarrow\bar T,
\qquad \Omega(xu_0+yu_1)=Bu_0=-Au_1.
$$

Its image is exactly the set of targets $t$ for which both $(t,0)$ and $(0,t)$ belong to $JP$. Indeed, joint-column preimages $Jr=(t,0)$ and $Js=(0,t)$ give the pencil kernel $xs-yr$ with cross-image $t$; the converse uses the two endpoints of a pencil kernel.

Consequently the map

$$
\iota:\bar T/\Omega(K)\longrightarrow\mathcal R\oplus\mathcal R,
\qquad [t]\longmapsto([(t,0)],[(0,t)])
\tag{7}
$$

is injective. Let $\pi:\bar T\to\bar T/\Omega(K)$ be the quotient.

Choose a coefficient direction $\eta_0$ with $\lambda(\eta_0)=1$, and define the linear connection defect

$$
\mathfrak r:Z\longrightarrow\bar T/\Omega(K),
\qquad
\mathfrak r(z)=\pi\mathcal S_z(\eta_0,\eta_0).
\tag{8}
$$

Equations (5)--(7) give

$$
\boxed{
\pi\mathcal S_z(\theta,\eta)
=\lambda(\theta)\lambda(\eta)\,\mathfrak r(z),
\qquad
\iota\mathfrak r(z)=(a(z)q,b(z)q).
}
\tag{9}
$$

In particular (8) is independent of the chosen normalized direction. Its kernel and rank do not depend on rescaling the factor $\lambda$. The injectivity in (7) shows that

$$
\operatorname{rank}\mathfrak r\le2.
\tag{10}
$$

This is a factorization of the actual response modulo the cross-image of the entire pencil kernel. It is not a claim that the symmetric response itself vanishes.

## The defect is nonzero

**Theorem.** The map (8) is nonzero. Thus

$$
\boxed{d:=\operatorname{rank}\mathfrak r\in\{1,2\}.}
\tag{11}
$$

**Proof.** Suppose $\mathfrak r=0$. By (9), every $\mathcal S_z(i,j)$ belongs to $\Omega(K)$, and (5) makes both endpoint derivatives invisible. Equivalently, the fixed nonzero factors $\lambda$ and $q$ in (6)--(9) give $a(z)=b(z)=0$ and

$$
\nabla_{a_i}z,\ \nabla_{b_i}z\in Z
\quad\text{for all }i,z.
$$

The raw raising operator is exactly

$$
\mathscr D_i z
=y\nabla_{a_i}z-x\nabla_{b_i}z
=(y\partial_{a_i}-x\partial_{b_i})z.
$$

The two $xyT_z(F_i)$ correction terms cancel, so this proves the actual raw closure

$$
\mathscr D_i Z\subseteq xZ+yZ.
$$

The common invisible space $Z$ is intrinsic under changing the ordered basis of the same coefficient pencil: its defining condition is that every two-endpoint coefficient evaluation lies in the corresponding joint-column image. Hence it has precisely the pencil-basis covariance required by the proper-subspace [coefficient-plane theorem](global-section-pencil-bundle.md).

Since $Z\ne0$, that theorem produces a nonzero full coefficient-linear universal syzygy after the same actual base quotient. The completed universal-linear vanishing excludes it. Therefore $\mathfrak r\ne0$. $\square$

Raw closure has been deduced here only in the hypothetical zero-defect case and then contradicted. It has not been assumed for the rank-one response exception.

## The projected Cartan cycle detects the defect

For $z\in Z$, use its actual quadratic potential

$$
\mathcal P_z(\tau)
=\left[\sum_g\tau_gT_{z,g}(v\tau)\right]
\in\mathcal C,
\qquad
\mathcal C=
\frac{W^*\otimes(R_0)_{2p-1}}{v(R_0)_{2p-2}}.
$$

Multiplication by the universal exterior vector is a well-defined map out of this Cartan quotient. Its value is $F_{v\tau}T_z(v\tau)=\tfrac12\mathcal S_z(v\tau,v\tau)$. Equation (9) therefore gives the exact projected identity

$$
\boxed{
\pi\bigl(v\mathcal P_z(\tau)\bigr)
=\frac12\lambda(v\tau)^2\,\mathfrak r(z).
}
\tag{12}
$$

The scalar polynomial $\lambda(v\tau)$ is not identically zero: the actual coefficient directions $v\tau$ span the full coefficient space and $\lambda\ne0$. Thus for a generic fixed omitted tuple it is nonzero as a linear polynomial in $v$. Over that omitted coefficient field, (12) implies

$$
\boxed{
\ker(\mathcal P_\tau|_Z)
\subseteq Z^{\flat}:=\ker\mathfrak r.
}
\tag{13}
$$

This conclusion permits the kernel vector to depend rationally on the omitted tuple. The map $\mathfrak r$ and its kernel are fixed over the base/first-layer coefficient field.

## A strengthened rank bound on the first-compatible space

The space $Z^{\flat}$ is fixed and invisible, with dimension $h-1-d$. The strengthened [fixed-subspace Cartan theorem](cartan-fixed-subspace-incidence.md) gives

$$
\operatorname{rank}_{\mathrm{gen}}
(\mathcal P_\tau|_{Z^{\flat}})
\ge\min\{h-1-d,p+1\}.
$$

By (13), the whole kernel on $Z$ equals the kernel of this restriction. Hence

$$
\boxed{
\operatorname{rank}_{\mathrm{gen}}(\mathcal P_\tau|_Z)
\ge\min\{h-1,p+1+d\}.
}
\tag{14}
$$

The homogeneous quadratic minors in (14) remain nonzero as leading parts of the corresponding minors of the full second obstruction on $Z$. Since $Z$ is exactly the complete first-compatible kernel in (1), the exact jet theorem now yields

$$
\boxed{
g\le\max\{0,h-p-2-d\}
\le\max\{0,h-p-3\}
\qquad(R=1).
}
\tag{15}
$$

No density statement for a leading or full second-kernel image is needed for (13)--(15). At the specific size below, the projected cycle places every possible moving leading kernel in a fixed space already covered by the Cartan injection theorem.

## The first remaining rank-one branch is closed

For $h=p+3$, one has $\dim Z=p+2$ and $d\ge1$, so $\dim Z^{\flat}\le p+1$. Equations (13)--(15) give

$$
\boxed{
\dim K_1=p+3,\quad R=1
\quad\Longrightarrow\quad
H^0(\mathbb P(U),\mathcal K(1))=0
\text{ generically}.
}
\tag{16}
$$

If the defect has rank two, the sharper first inequality in (15) is available as well. All statements are over the generic actual coefficient field and spread to a nonempty actual coefficient open by retaining the relevant nonzero minors. The theorem is about the full pencil kernel; no raw derivative preservation of an arbitrary source slice is inferred.

Together with the separately completed rank-$p$ closure, this removes the lower first-rank branches identified at $h=p+3$. The rank-$(p+1)$ and higher first-rank cases remain distinct obligations. No full new concentration threshold or universal RC theorem is asserted here.
