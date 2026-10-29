# A matrix connection defect is detected by one omitted tuple

Date: 2026-10-28. Status: the matrix-valued defect, its generic detection, and the rank bounds below are proved. The argument applies to the full actual pencil and retains the difference between its common annihilator and its complete first-compatible kernel. The new proof awaits separate independent review. It does not establish unrestricted global-section vanishing or universal RC.

The unit [entry](../ENTRY.md) was reread in full. The saved [endpoint connection](global-section-connection-criterion.md), [coefficient-plane theorem](global-section-pencil-bundle.md), and [fixed-subspace Cartan theorem](cartan-fixed-subspace-incidence.md) are inputs. No finite physical instance, numerical exterior rank, or new proof audit is used. Earlier notes remain unchanged.

## The full response space and its annihilator

Put $p=2s\ge4$. Work over the coefficient field $\mathbb K$ of the actual generic base and two independent generic first layers. Use the full pencil kernel

$$
K=K_1,\qquad h=\dim K,
\qquad J:P\hookrightarrow\bar T^2,\quad Jw=(Aw,Bw),
$$

and retain the actual response quotient and coefficient space

$$
\mathcal R=\bar T^2/JP,\qquad
\Gamma:K\longrightarrow\mathcal A^*\otimes\mathcal R,
\qquad
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)]
$$

for $k=xu_0+yu_1$. Set

$$
Z=\ker\Gamma,\qquad
M=\operatorname{im}\Gamma,\qquad
t=\dim M=\operatorname{codim}_K Z.
\tag{1}
$$

The space $Z$ is the intrinsic common annihilator of all actual coefficient responses. It is covariant under changes of the ordered basis of the same coefficient pencil. We do not replace $M$ by a scalar response factor or by a freely chosen matrix space.

Let the full compatible first obstruction be

$$
\Phi_\tau=c+E_\tau:K\longrightarrow V,
\qquad R=\operatorname{rank}_{\mathrm{gen}}\Phi_\tau.
\tag{2}
$$

When $R<p$, the [constant-first-kernel lemma](global-section-two-generator.md) gives the fixed complete first kernel

$$
Z_c=\ker c\cap Z,\qquad
\dim Z_c=h-R,\qquad t\le R<p.
\tag{3}
$$

In general $Z_c$ may be a proper subspace of $Z$. The constant term $c$ is retained throughout.

## Restriction of a small actual response space

For an omitted tuple $\tau\in\mathcal E$, write

$$
\sigma_\tau:W\longrightarrow\mathcal A,
\qquad \sigma_\tau(v)=(v\tau_g)_g,
\qquad A_\tau=\operatorname{im}\sigma_\tau.
$$

The actual [joint-column identity](joint-column-separation.md), equations (4)--(7), identifies the free response with restriction to this coefficient subspace:

$$
E_\tau(k)(v)=\Gamma_k(\sigma_\tau(v)).
\tag{4}
$$

**Lemma.** If $t\le p$, then for generic actual $\tau$ the restriction

$$
\operatorname{res}_\tau:M\longrightarrow
\operatorname{Hom}(A_\tau,\mathcal R)
\tag{5}
$$

is injective.

**Proof.** For every $0\ne m\in M$, choose $k$ with $\Gamma_k=m$. Joint-column separation proves that the linear map

$$
\mathcal E\longrightarrow\operatorname{Hom}(W,\mathcal R),
\qquad \tau\longmapsto m\circ\sigma_\tau
$$

has rank at least $p$. This assertion is uniform and remains valid at geometric points of $\mathbb P(M)$. Thus the incidence of $([m],\tau)$ with $m|_{A_\tau}=0$ has dimension at most

$$
(t-1)+\dim\mathcal E-p<\dim\mathcal E.
$$

Its projection is closed, because $\mathbb P(M)$ is projective. Its complement is the required nonempty open. The case $M=0$ is immediate. $\square$

The boundary $t=p$ is included: the projective parameter space has dimension $p-1$, whereas each nonzero response imposes at least $p$ linear conditions on the actual omitted tuple.

## A symmetric prolongation lemma

For a vector space $A$ and a subspace $M\subseteq A^*\otimes Q$, define its first symmetric prolongation by

$$
M^{(1)}=
\{C\in\operatorname{Sym}^2A^*\otimes Q:
C(a,-)\in M\text{ for every }a\in A\}.
\tag{6}
$$

**Lemma.** If restriction $M\to U^*\otimes Q$ is injective for a subspace $U\subseteq A$, then restriction

$$
M^{(1)}\longrightarrow\operatorname{Sym}^2U^*\otimes Q
\tag{7}
$$

is injective.

**Proof.** Let $C\in M^{(1)}$ vanish on $U\times U$. For $u\in U$, the slice $C(u,-)$ belongs to $M$ and vanishes on $U$, so it is zero. By symmetry, for every $a\in A$ the slice $C(a,-)$ therefore vanishes on $U$. Applying the same injectivity a second time gives $C(a,-)=0$ for every $a$. Hence $C=0$. Vanishing of the diagonal $C(u,u)$ suffices, by polarization in characteristic zero. $\square$

Combining (5)--(7), a generic actual omitted tuple detects every element of the full matrix prolongation $M^{(1)}$ whenever $t\le p$. No common-output or rank-one classification is needed.

## The actual connection defect

For $z=xu_0+yu_1\in Z$, let $T_z:\mathcal A\to P$ be the unique actual transport

$$
JT_z(\theta)=(F_\theta u_0,F_\theta u_1).
$$

Define

$$
S_z(\theta,\eta)
=F_\theta T_z(\eta)+F_\eta T_z(\theta)
\in\bar T.
\tag{8}
$$

The full cross-image map is injective:

$$
\Omega:K\hookrightarrow\bar T,
\qquad \Omega(xu_0+yu_1)=Bu_0=-Au_1.
$$

As proved in the endpoint connection note, both $(w,0)$ and $(0,w)$ belong to $JP$ exactly when $w\in\Omega(K)$. Consequently

$$
\iota:\bar T/\Omega(K)\hookrightarrow\mathcal R\oplus\mathcal R,
\qquad [w]\longmapsto([(w,0)],[(0,w)])
\tag{9}
$$

is injective. Write $\pi:\bar T\to\bar T/\Omega(K)$, and define the fixed $\mathbb K$-linear defect

$$
\boxed{
\delta:Z\longrightarrow
\operatorname{Sym}^2\mathcal A^*\otimes(\bar T/\Omega(K)),
\qquad \delta(z)(\theta,\eta)=\pi S_z(\theta,\eta).
}
\tag{10}
$$

For a coefficient basis direction indexed by $i$, the exact endpoint derivatives are

$$
\nabla_{a_i}z=\partial_{a_i}z+xT_z(i),\qquad
\nabla_{b_i}z=\partial_{b_i}z+yT_z(i)\in K.
$$

Their responses satisfy

$$
\Gamma_j(\nabla_{a_i}z)=[(S_z(i,j),0)],\qquad
\Gamma_j(\nabla_{b_i}z)=[(0,S_z(i,j))].
\tag{11}
$$

Thus each of the two components of $\iota\delta(z)$ lies in $M^{(1)}$. Equivalently,

$$
\boxed{\iota\delta(Z)\subseteq M^{(1)}\oplus M^{(1)}.}
\tag{12}
$$

The derivatives in (11) are those of rational sections of the full actual pencil. Their scalar-derivative terms are retained. Formula (10), being defined by the actual transport, is nevertheless linear over the fixed coefficient field.

## Nonvanishing on the whole intrinsic annihilator

**Theorem.** If $Z\ne0$, then $\delta\ne0$. In particular

$$
\boxed{d:=\operatorname{rank}\delta\ge1.}
\tag{13}
$$

This conclusion does not require $t\le p$.

**Proof.** If $\delta=0$ on all of $Z$, (9)--(11) give

$$
\nabla_{a_i}Z\subseteq Z,\qquad
\nabla_{b_i}Z\subseteq Z.
$$

The raw coefficient action is exactly

$$
\mathscr D_i z
=y\nabla_{a_i}z-x\nabla_{b_i}z
=(y\partial_{a_i}-x\partial_{b_i})z.
$$

The two transport correction terms cancel. Hence $\mathscr D_iZ\subseteq xZ+yZ$. The intrinsic common annihilator has the pencil-basis covariance required by the proper-subspace coefficient-plane theorem. A nonzero such $Z$ would therefore give a nonzero full coefficient-linear universal syzygy after the same actual base quotient, contrary to the completed universal-linear vanishing. $\square$

An immediate algebraic criterion is

$$
\boxed{M^{(1)}=0\quad\Longrightarrow\quad Z=0.}
\tag{14}
$$

It applies in any response dimension. It is a criterion on the actual matrix response space, not a claim that its prolongation always vanishes.

Only the hypothetical vanishing of $\delta$ on the entire intrinsic $Z$ implies the closure used above. No preservation of $\ker\delta$, or of a proper subspace on which $\delta$ vanishes, has been inferred.

## Exact generic detection by the Cartan cycle

The actual quadratic Cartan potential on $Z$ is

$$
\mathcal P_z(\tau)
=\left[\sum_g\tau_gT_{z,g}(v\tau)\right]\in\mathcal C.
$$

Multiplication by the universal exterior vector is well defined on this Cartan quotient, since it kills the vector-Koszul denominator. Its actual value is

$$
v\mathcal P_z(\tau)
=F_{v\tau}T_z(v\tau)
=\tfrac12S_z(v\tau,v\tau).
$$

After the same cross-image quotient, this gives

$$
\boxed{
\pi\bigl(v\mathcal P_z(\tau)\bigr)
=\tfrac12\delta(z)(\sigma_\tau(v),\sigma_\tau(v)).
}
\tag{15}
$$

Assume $t\le p$ and choose $\tau$ in the open from (5). Equations (7) and (12) show that the right side vanishes identically in $v$ if and only if $\delta(z)=0$. Indeed, polarization detects both restricted prolongation components, after which (7) and then (9) detect the whole defect. Therefore

$$
\boxed{
\ker\bigl[\pi(v\mathcal P_\tau):Z\to
\operatorname{Sym}^2W^*\otimes(\bar T/\Omega(K))\bigr]
=\ker\delta.
}
\tag{16}
$$

The equality holds after extension to the omitted coefficient field, so it permits a kernel vector depending rationally on $\tau$. In particular

$$
\boxed{\ker(\mathcal P_\tau|_Z)\subseteq\ker\delta.}
\tag{17}
$$

This is a fixed-subspace restriction on every moving leading Cartan kernel. It does not use density of a leading or full global source image.

## Uniform rank gain on the common annihilator

Let $Z\ne0$, $t\le p$, and $d=\operatorname{rank}\delta\ge1$. The space $Z^\flat=\ker\delta$ is fixed and invisible, of dimension $h-t-d$. The fixed-subspace Cartan theorem gives

$$
\operatorname{rank}_{\mathrm{gen}}(\mathcal P_\tau|_{Z^\flat})
\ge\min\{h-t-d,p+1\}.
$$

By (17), the whole Cartan kernel on $Z$ equals its kernel on $Z^\flat$. Consequently

$$
\boxed{
\operatorname{rank}_{\mathrm{gen}}(\mathcal P_\tau|_Z)
\ge\min\{h-t,p+1+d\}.
}
\tag{18}
$$

Thus at least one additional rank is forced on every nonzero intrinsic common annihilator of codimension at most $p$. This is a statement about the evaluated Cartan map on $Z$; it does not identify $Z$ with the complete first-compatible kernel.

## The complete first kernel and its constant term

Now suppose $R<p$ and $Z_c\ne0$, with (3). Put

$$
d_c=\operatorname{rank}(\delta|_{Z_c}),\qquad
Z_c^\flat=Z_c\cap\ker\delta.
$$

The same argument on this fixed invisible space gives

$$
\boxed{
\operatorname{rank}_{\mathrm{gen}}(\mathcal P_\tau|_{Z_c})
\ge\min\{h-R,p+1+d_c\}.
}
\tag{19}
$$

The full exact second obstruction on $Z_c$ has quadratic leading part $\mathcal P_\tau$. Every nonzero minor in (19) is the leading homogeneous part of the corresponding full minor. Lower terms cannot cancel it. The exact second-jet theorem therefore yields

$$
\boxed{
g\le\max\{0,h-R-p-1-d_c\}.
}
\tag{20}
$$

Since $\operatorname{codim}_Z Z_c=R-t$, linear algebra gives

$$
d_c\ge\max\{0,d-(R-t)\}.
$$

Hence a bound not requiring the exact intersection with $\ker c$ is

$$
\boxed{
g\le\max\{0,h-p-1-\max(R,t+d)\}.
}
\tag{21}
$$

If $R=t$, then $Z_c=Z$ and $d_c=d\ge1$, so

$$
\boxed{
R=t<p\quad\Longrightarrow\quad
g\le\max\{0,h-R-p-2\}.
}
\tag{22}
$$

This includes the rank-one branch: the entire-zero-action exclusion forces $t\ge1$, while $t\le R=1$, so $t=R=1$. It recovers the uniform bound $g\le\max\{0,h-p-3\}$ without first classifying the one-dimensional response space. The earlier [rank-one connection note](global-section-rank-one-connection-closure.md) additionally bounds its defect rank by two using the specific three-factor form.

If $R>t$, the established identities do not force $d_c>0$. A nonzero defect on $Z$ may, at the level of the current deductions, be removed entirely by the fixed term $c$. In that case (20) reduces to the previous fixed-subspace bound. Proving a positive defect on $Z_c$ would require an additional actual relation between $c$ and the endpoint connection. Neither derivative preservation of $Z_c$ nor preservation of $\ker\delta$ follows from the formulas proved here.

All results use the full actual pencil in the endpoint-derivative and coefficient-plane steps. An arbitrary fixed source slice is not automatically stable under those derivatives. The incidence, prolongation, Cartan, and minor arguments preserve every actual coefficient slot and the common base quotient, and their generic assertions spread to a nonempty actual coefficient open.
