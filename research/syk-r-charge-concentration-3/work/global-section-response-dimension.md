# A uniform response-dimension bound for derivation families

Date: 2026-10-28. Status: the multirow active-carrier theorem and its response-dimension consequence below are proved. The same actual coefficient open works for every row count $0\le r\le2p$ and every allowed derivation family. The argument is new and has not received a separate independent review. No global-section or RC conclusion is inferred without identifying an application with these exact spaces and hypotheses.

The unit [entry](../ENTRY.md) was reread in full. The accepted active-carrier theorem is used without re-review. No finite physical parameter enumeration or numerical rank certificate is used, and all earlier notes remain unchanged.

## One actual open and one paired response

Put

$$
p=2s\ge4,\qquad N=3p+2,\qquad E=\Lambda W,
\qquad D=L_W^{p/2},
$$

$$
V=E_p/\mathbb CD,\qquad T=E_{2p}/DE_p,
\qquad\bar T=T/CZ.
$$

Keep the actual four-channel base $C$ and the two independent actual critical first-layer coefficients $\alpha,\beta\in V$. For a conformal symplectic derivation define the paired linear response

$$
\mathcal M_\delta:E_p\longrightarrow\bar T^2,
\qquad
\mathcal M_\delta(\theta)
=\bigl([\delta(\alpha\theta)],[\delta(\beta\theta)]\bigr).
\tag{1}
$$

It factors through $V$, because $\delta$ preserves the ideal $(D)$. We use the raw $E_p$ in the theorem so that no extra annihilation hypothesis is imposed on the coefficient functionals.

The active-carrier theorem in [global-section-rank-one-derivation.md](global-section-rank-one-derivation.md) supplies a single nonempty actual coefficient open with the following property. If $0\ne\delta\in\mathfrak{csp}(W)$ preserves a $p$-plane $L$ and acts nontrivially on the carrier

$$
V_L=(\det L)E_p\subset T,
$$

then

$$
\boxed{\mathcal M_\delta(\theta_L)\ne0
\quad(0\ne\theta_L\in\det L).}
\tag{2}
$$

This holds simultaneously for every derivation and every active invariant carrier. The same base is used in both components of (1).

We also use the exact inactive-carrier description proved there:

$$
\boxed{
\delta|_{V_L}=0
\quad\Longleftrightarrow\quad
\delta\in\mathfrak{sp}(W)\text{ and }\operatorname{im}\delta\subseteq L,
}
\tag{3}
$$

when $\delta L\subseteq L$ and $\delta\ne0$.

## The multirow theorem

**Theorem.** Fix the actual coefficients on the open (2), and work over an algebraically closed characteristic-zero field extending their coefficient field. Let $0\le r\le2p$, let $\Delta\subseteq\mathfrak{csp}(W)$ be a linear space, and let

$$
\ell_j:\Delta\longrightarrow E_p^*,\qquad 1\le j\le r,
$$

be linear maps. If, for every $\delta\in\Delta$,

$$
\boxed{
\bigcap_{j=1}^r\ker\ell_j(\delta)
\subseteq\ker\mathcal M_\delta,
}
\tag{4}
$$

then

$$
\boxed{\dim\Delta\le r.}
\tag{5}
$$

For $r=0$, the intersection in (4) is $E_p$, and the conclusion is the absence of a nonzero zero-response derivation family. The nontrivial extension concerns $1\le r\le2p$.

The functionals need not be decomposable, independent, or nonzero. Only their linear dependence on $\delta$ is required. The theorem is uniform over all of them; it does not choose another actual coefficient open after they have been specified.

## A simultaneous active-zero lemma

The proof of the theorem reduces to the following geometric statement, which does not involve the actual coefficient pair.

**Lemma.** If $0\le r\le2p$, $\dim\Delta\ge r+1$, and the $\ell_j$ are as above, then there are $0\ne\delta\in\Delta$ and a $\delta$-invariant $p$-plane $L$ such that

$$
\boxed{
\ell_j(\delta)(\theta_L)=0\quad(1\le j\le r),
\qquad\delta|_{V_L}\ne0.
}
\tag{6}
$$

**Proof when an inactive carrier occurs.** Suppose some nonzero $\delta\in\Delta$ has an inactive invariant carrier. Equation (3) makes $\delta$ symplectic and gives

$$
1\le m:=\operatorname{rank}\delta\le p.
$$

Every plane in the projective Grassmannian

$$
Y=\operatorname{Gr}(p,\ker\delta)
$$

is invariant. Its dimension is

$$
d_Y=p(N-m-p)=p(2p+2-m)\ge p(p+2)>2p\ge r.
\tag{7}
$$

If $\operatorname{im}\delta\not\subseteq\ker\delta$, no member of $Y$ is inactive. Otherwise, by (3), the inactive locus consists exactly of planes containing the fixed $m$-dimensional image. Its codimension in $Y$ is

$$
\begin{aligned}
c_{\mathrm{inact}}
&=m(N-m-p)=m(2p+2-m)\\
&\ge2p+1>r,
\end{aligned}
\tag{8}
$$

where the difference from $2p+1$ is $(m-1)(2p+1-m)\ge0$.

The $r$ equations $\ell_j(\delta)(\theta_L)=0$ are Plücker hyperplane sections of $Y$. Projective dimension gives a nonempty common zero locus of dimension at least $d_Y-r$; equations which vanish identically only increase that dimension. By (8), this common zero locus cannot be contained in the inactive subset, whose dimension is strictly smaller than $d_Y-r$. An active common zero proves (6). For $r=0$, choose any point outside the same proper inactive subset.

**Proof when no inactive carrier occurs.** Consider the closed projective incidence

$$
\mathfrak I_\Delta=
\{([\delta],L)\in\mathbb P\Delta\times\operatorname{Gr}(p,W):
\delta L\subseteq L\}.
$$

Every endomorphism over an algebraically closed field has an invariant full flag, so this incidence surjects onto $\mathbb P\Delta$. It has an irreducible component of dimension at least

$$
\dim\mathbb P\Delta\ge r.
$$

Every point is active by the case assumption. Each equation $\ell_j(\delta)(\theta_L)=0$ is a section of

$$
\mathcal O_{\mathbb P\Delta}(1)\boxtimes
\mathcal O_{\operatorname{Gr}(p,W)}(1).
$$

Under the Segre-Plücker embedding these are ordinary linear hyperplanes. Their common intersection with a projective component of dimension at least $r$ is nonempty by projective dimension. A point in that intersection is the active common zero in (6). This argument also includes $r=0$. $\square$

The proof uses a complete incidence variety rather than choosing invariant planes rationally in the derivation. The inactive case is dealt with separately, so none of the hyperplane zeros is presumed active without justification.

## Proof of the actual theorem

Suppose (4) held with $\dim\Delta\ge r+1$. The geometric lemma provides an active invariant carrier on which all its coefficient functionals vanish. Equation (4) then gives $\mathcal M_\delta(\theta_L)=0$, contradicting the uniform actual property (2). This proves (5).

The incidence exclusion supplying (2) is geometric: its exceptional image was replaced by its Zariski closure before selecting the coefficient open. Thus the result persists after extending the coefficient field. In particular the subspace and its functionals may have arbitrary algebraic or rational dependence on the fixed generic actual coefficients. When working initially over a field which is not algebraically closed, condition (4) is interpreted after algebraic closure. The fixed-target factorizations below are polynomial identities and automatically retain that condition after base change. A condition asserted only for rational points, without this geometric interpretation, is not substituted for (4).

## Factored responses and the exact strength of the hypothesis

The theorem applies in particular to simultaneous factorizations

$$
\begin{aligned}
[\delta(\alpha\theta)]
&=\sum_{j=1}^r\ell_j(\delta)(\theta)t_{0j},\\
[\delta(\beta\theta)]
&=\sum_{j=1}^r\ell_j(\delta)(\theta)t_{1j},
\end{aligned}
\tag{9}
$$

with fixed target vectors in the same actual quotient. Both rows must vanish on the same common kernel of the $\ell_j(\delta)$.

In fact the targets in (9) may vary with $\delta$, even without any regularity assumption: their vanishing on the common kernel still gives (4). Conversely, (4) says that the paired map factors through

$$
\theta\longmapsto
\bigl(\ell_1(\delta)(\theta),\ldots,\ell_r(\delta)(\theta)\bigr)
$$

for each fixed $\delta$. A linear map from its image to $\bar T^2$ can be extended to the full $\mathbf k^r$, giving target vectors as in (9). Thus kernel inclusion is the exact condition used, and a common fixed target basis is sufficient but not necessary.

No claim is made if only one of the two actual coefficient rows vanishes on that kernel, or if the coefficient functionals are allowed an arbitrary nonlinear dependence on $\delta$.

## A common response-space corollary

For a linear derivation space $\Delta$, define its actual paired value span

$$
\mathcal R_\Delta
=\operatorname{span}\{\mathcal M_\delta(\theta):
\delta\in\Delta,\ \theta\in E_p\}
\subseteq\bar T^2.
$$

**Corollary.** On the same actual coefficient open,

$$
\boxed{
\dim\mathcal R_\Delta
\ge\min\{\dim\Delta,2p+1\}
\quad\text{for every linear }\Delta\subseteq\mathfrak{csp}(W).
}
\tag{10}
$$

To prove it, let $c=\dim\mathcal R_\Delta$. If $c\le2p$, choose a basis of this fixed target span. The coordinates of (1) in that basis are $c$ scalar bilinear forms in $(\delta,\theta)$, hence define linear maps $\ell_j:\Delta\to E_p^*$. Equation (4) holds with $r=c$, so the theorem gives $\dim\Delta\le c$. If $c>2p$, the displayed lower bound is immediate. The zero space is included.

The numerical cutoff $2p$ comes from the strict inactive-locus codimension in (8). The proof does not extend the same conclusion to $r\ge2p+1$ by dropping that strictness. This is an actual response-dimension theorem with the shared base retained; an application to further moving Cartan kernels still requires its own identification of the relevant linear derivation space and response rows.
