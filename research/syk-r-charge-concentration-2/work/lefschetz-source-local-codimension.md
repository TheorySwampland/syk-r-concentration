# Local codimension of a Lefschetz source defect

Date: 2026-10-25. Author: Lacia.

Status: a local coefficient-incidence theorem deduced from the residual source theorem, awaiting independent review. It gives arbitrarily high polynomial local codimension along the aligned Lefschetz locus. It does not bound components that avoid that locus and therefore does not establish a global exclusion for every moving symplectic form. No finite exterior instance, enumeration, or numerical rank computation is used.

## Setup

Use the notation of the [residual source theorem](lefschetz-residual-source-exclusion.md). Thus

$$
q=2s+3,\qquad N=3q-3,\qquad E=\Lambda W,\qquad
H_0=X^{s-1},\qquad
\mathcal L_j=X^{s-j-1}E^{2j+1},
$$

where $X$ is a fixed nondegenerate two-form. Let $\mathcal P$ be the open coefficient space of actual $(H,\eta)\in E^{q-5}\times E^q$ on which

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
$$

Write $K_{H,\eta}=\eta H^{-1}\eta$ and $\mathcal K_{H,\eta}=\ker K_{H,\eta}$. For $1\le k<\ell$, define the closed relative bad locus

$$
\mathcal B_k(X)=
\{(H,\eta)\in\mathcal P:
\mathcal K_{H,\eta}\cap\mathcal L_k\ne0\}.
\tag{1}
$$

Closedness follows by projecting the zero incidence over $\mathbb P(\mathcal L_k)$. The spaces satisfy

$$
H_0W\subseteq\mathcal L_k\subseteq\mathcal L_\ell.
$$

Assume $q\ge4\ell+5$ and choose $\eta_0$ for which

$$
\mathcal K_{H_0,\eta_0}\cap\mathcal L_\ell=H_0W.
\tag{2}
$$

The preceding theorem supplies a nonempty open of such $\eta_0$ whenever

$$
\binom{2q-2\ell-4}{q-2\ell}
>\binom N{2\ell+1}-N-1.
\tag{3}
$$

In particular, $\ell=2$ is available for every odd $q\ge17$. Put $p_0=(H_0,\eta_0)$. This point belongs to $\mathcal B_k(X)$ because the forced sources $H_0W$ lie in $\mathcal L_k$.

## Local theorem

**Theorem.** Under these hypotheses, every irreducible component of $\mathcal B_k(X)$ through $p_0$ has coefficient codimension at least

$$
\boxed{\qquad
c_{k,\ell}(N)
=\binom{N-2}{2\ell}-\binom{N-2}{2k}-N+1.
\qquad}
\tag{4}
$$

For the cubic source space $\mathcal L_1=X^{s-2}E^3$, every odd $q\ge17$ therefore gives

$$
\operatorname{codim}_{p_0}\mathcal B_1(X)
\ge\binom{N-2}{4}-\binom{N-2}{2}-N+1.
\tag{5}
$$

Here local codimension means the minimum codimension of the components passing through the indicated point. No global codimension statement about other components is implicit.

## Tangent cone

Consider the linear coefficient-direction slice

$$
\mathcal D_\ell=
\{(\Phi,0):\Phi=X^{s-\ell-1}Z,\ Z\in E^{2\ell}\}
\subset T_{p_0}\mathcal P.
\tag{6}
$$

Multiplication by $X^{s-\ell-1}$ is injective on $E^{2\ell}$ by Hard Lefschetz, so this slice is identified with $E^{2\ell}$. The tangent cone satisfies

$$
\boxed{
C_{p_0}\mathcal B_k(X)\cap\mathcal D_\ell
\subseteq
\left\{Z:\exists\,0\ne v\in W,
\ Zv\in X^{\ell-k}E^{2k+1}\right\}.
}
\tag{7}
$$

To see this without assuming a smooth branch, represent a tangent-cone direction by a formal arc, after a finite ramification if necessary. Properness of the projective source incidence lifts that arc to a nonzero source

$$
c(t)=c_0+c_1t+\cdots\in\mathcal L_k[[t]],\qquad c_0\ne0,
\qquad K_{H(t),\eta(t)}c(t)=0.
$$

For a direction in (6), the first nonzero coefficient change has the form

$$
H(t)=H_0+t^m\Phi+O(t^{m+1}),\qquad
\eta(t)=\eta_0+O(t^{m+1})
\tag{8}
$$

for some $m\ge1$. Consequently $K_{H(t),\eta(t)}=K_{H_0,\eta_0}+O(t^m)$. For $j<m$, each $c_j$ lies in $\mathcal K_{H_0,\eta_0}\cap\mathcal L_k=H_0W$. Choose $v_j\in W$ with $c_j=H_0v_j$ and set

$$
v(t)=\sum_{j=0}^{m-1}v_jt^j.
$$

The section $H(t)v(t)$ is an exact kernel section for every $t$, since $\eta(t)^2=0$. Hence

$$
c(t)-H(t)v(t)
=t^m(c_m-\Phi v_0)+O(t^{m+1})
$$

is also a kernel section. Its leading coefficient lies in $\mathcal K_{H_0,\eta_0}$. Both $c_m$ and $\Phi v_0$ lie in $\mathcal L_\ell$, so (2) gives

$$
c_m-\Phi v_0\in H_0W\subseteq\mathcal L_k.
$$

Thus $\Phi v_0\in\mathcal L_k$, with $v_0\ne0$. Cancelling the injective multiplication by $X^{s-\ell-1}$ on $E^{2\ell+1}$ gives (7). This argument retains lower-order motion of the source and does not assume that a kernel vector is constant along the coefficient arc.

## Direction incidence

For a fixed $v\ne0$, consider

$$
E^{2\ell}\longrightarrow
E^{2\ell+1}/X^{\ell-k}E^{2k+1},
\qquad Z\longmapsto[Zv].
\tag{9}
$$

Its rank is at least

$$
R_{k,\ell}=\binom{N-2}{2\ell}-\binom{N-2}{2k}.
\tag{10}
$$

Indeed, symplectic transitivity permits $v=x$. Choose a Darboux partner $y$, write $W=U\oplus\mathbb Cx\oplus\mathbb Cy$, and write $X=L+xy$. Restrict $Z$ to $\Lambda^{2\ell}U$. If $Zx\in X^{\ell-k}E^{2k+1}$, set $y=0$ and compare the coefficient of $x$. This gives $Z\in L^{\ell-k}\Lambda^{2k}U$. Conversely every such $Z$ maps to zero, because $x$ kills the $xy$ summand of $X$. Hard Lefschetz makes multiplication by $L^{\ell-k}$ injective on $\Lambda^{2k}U$, giving the exact restricted rank (10).

Incidence over $[v]\in\mathbb P(W)$ therefore bounds the dimension of the right side of (7) by

$$
\binom N{2\ell}-R_{k,\ell}+N-1.
\tag{11}
$$

Every component of the tangent cone passes through the origin. Intersecting a cone in an ambient vector space with a linear subspace can only decrease its codimension relative to that subspace: the standard dimension inequality gives

$$
\operatorname{codim}C_{p_0}\mathcal B_k(X)
\ge
\operatorname{codim}_{\mathcal D_\ell}
\bigl(C_{p_0}\mathcal B_k(X)\cap\mathcal D_\ell\bigr).
$$

Combining this with (7)--(11), and using equality of local and tangent-cone dimensions, proves (4).

## Moving symplectic form

Let $\mathcal X\subset E^2$ be the nondegenerate two-form open, and let

$$
\mathcal I_k=
\{(X,H,\eta)\in\mathcal X\times\mathcal P:
\mathcal K_{H,\eta}\cap\mathcal L_k(X)\ne0\}.
$$

The $GL(W)$ action is transitive on $\mathcal X$ and transports this incidence. Local trivialization of that homogeneous family gives the same local codimension bound (4) at $(X,H_0,\eta_0)$. Therefore every irreducible component of $\mathcal I_k$ meeting this aligned open has coefficient-image codimension at least

$$
\boxed{\qquad c_{k,\ell}(N)-\binom N2.\qquad}
\tag{12}
$$

For $k=1,\ell=2$, this is positive throughout $q\ge17$. For example, writing $n=N-2\ge46$, it suffices that

$$
\binom n4>(n+1)(n+2)
\ge\binom n2+(n+1)+\binom{n+2}{2}.
$$

The ratio $\binom n4/[(n+1)(n+2)]$ is increasing for $n\ge4$ and already exceeds one at $n=12$, so no exterior-instance calculation enters this comparison.

For fixed $k$ and any fixed larger $\ell$, (3) eventually holds and the leading local codimension in (4) has order $N^{2\ell}/(2\ell)!$. This is a quantitative restriction on components through the aligned locus, not just one successful perturbation direction.

The limitation is essential. A component of $\mathcal B_k(X)$ may avoid $(H_0,\eta_0)$ for all $\eta_0$ in the open (2). Likewise, a component of the moving incidence may avoid the entire aligned open. The local dimension argument gives no bound on either kind of component. Thus (12) shows that a coefficient-dominating moving-source component would have to avoid that aligned open; it does not show that no such component exists. Generic secondary minimality and RC remain open.
