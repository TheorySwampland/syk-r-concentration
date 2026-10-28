# Removal of the common Cartan response by an actual multiplier

Date: 2026-10-28. Status: the carrier multiplier theorem, its nested-carrier extension, and the resulting exact gauge reduction of the full beta boundary are proved. The remaining rank-one derivation defect is not excluded. The new argument has not received a separate independent review.

The unit [entry](../ENTRY.md) was read in full. This note retains the actual base, the same common response, and the same joint-column representative in every source direction. No finite parameter instance or numerical exterior rank is used.

## Actual carrier bundle

Put $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, $D=\omega^s$, and

$$
T=E_{2p}/DE_p,\qquad \bar T=T/CZ.
$$

Work on the accepted nonempty actual base open where projection $\pi:T\to\bar T$ is injective on every individual decomposable coefficient carrier in all four slots. This is the simultaneous theorem (16) in [carrier-source-incidence.md](carrier-source-incidence.md). In particular the carrier may vary with the proposed map; no fixed-carrier quantifier is substituted.

For a decomposable coefficient $\theta\in E_a$, with $a=p+t$ and $t\in\{0,1,2\}$, write

$$
V_\theta=\theta E_{p-t}\subset T.
$$

The critical case $t=0$ uses the prescribed scalar $D$ quotient in the source. The exact colon calculation is

$$
\theta E_p\cap DE_p=\mathbb C D\theta\quad(t=0),
\qquad
\theta E_{p-t}\cap DE_p=0\quad(t>0).
\tag{1}
$$

Indeed, if $Dh$ belongs to the raw carrier, every vector in the support of $\theta$ annihilates $Dh$. The central Lefschetz isomorphism $D:E_{p+1}\to E_{2p+1}$ then makes those vectors annihilate $h$. In the critical case $h$ is a scalar multiple of $\theta$, while for $a>p=\deg h$ it is zero. The critical multiple is nonzero because $D:E_p\to E_{2p}$ is injective.

On $G_a=\operatorname{Gr}(a,W)$, let $\mathcal S_a$ and $\mathcal Q_a$ be the universal subbundle and quotient, and let $\mathcal O(-1)=\det\mathcal S_a$. Formula (1) gives a constant-rank carrier subbundle $\mathcal U_a\subset T\otimes\mathcal O$ with

$$
\begin{aligned}
\mathcal U_p(1)&\simeq\Lambda^p\mathcal Q_p/\mathcal O D_{\mathcal Q_p},\\
\mathcal U_{p+t}(1)&\simeq\Lambda^{p-t}\mathcal Q_{p+t}
\quad(t=1,2).
\end{aligned}
\tag{2}
$$

The section $D_{\mathcal Q_p}$ is nowhere zero by (1). The simultaneous base theorem makes $\pi$ an isomorphism from $\mathcal U_a$ onto its image subbundle $\overline{\mathcal U}_a\subset\bar T\otimes\mathcal O$.

## Cohomology used here

For a Grassmannian of subspaces with universal quotient $\mathcal Q$, the natural map gives

$$
H^0(\operatorname{Gr}(a,W),\Lambda^j\mathcal Q)=\Lambda^jW,
\qquad H^1(\mathcal O)=0.
\tag{3}
$$

Also $\mathcal O(-1)$ is acyclic on the nontrivial Grassmannians used below. These are the standard Grassmannian Borel--Weil--Bott formulas; a checked primary reference is Gautam, Lin, and Sinha, [Theorem 3.1 and Remark 3.2](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10). For $\mathcal O(-1)=\det\mathcal S$, its weight is $(-1,\ldots,-1;0,\ldots,0)$; adding the descending Weyl vector repeats the entry at the block boundary, giving the stated vanishing. The zero weight gives $H^1(\mathcal O)=0$.

From (2)--(3), the sequence $0\to\mathcal O D_{\mathcal Q_p}\to\Lambda^p\mathcal Q_p\to\mathcal U_p(1)\to0$ yields

$$
\boxed{
H^0(G_p,\mathcal U_p(1))=E_p/\mathbb CD,
\qquad
H^0(G_{p+t},\mathcal U_{p+t}(1))=E_{p-t}\quad(t=1,2).
}
\tag{4}
$$

The identifications are induced by multiplication by one constant source form.

## A linear map preserving every carrier is a multiplier

**Theorem.** Let $R:E_{p+t}\to\bar T$ be linear. Suppose

$$
R(\theta)\in\pi(V_\theta)
\quad\text{for every decomposable }\theta\in E_{p+t}.
\tag{5}
$$

Then there is one fixed $w\in E_{p-t}$, taken modulo $\mathbb CD$ when $t=0$, such that

$$
\boxed{R(\eta)=[\eta w]\in\bar T\quad(\eta\in E_{p+t}).}
\tag{6}
$$

**Proof.** The linear map $R$ defines a section of $\bar T\otimes\mathcal O(1)$ on $G_{p+t}$. Condition (5) makes it a section of the subbundle $\overline{\mathcal U}_{p+t}(1)$. The actual projection is a bundle isomorphism on this subbundle, so the section lifts uniquely to $\mathcal U_{p+t}(1)$. Equation (4) identifies that lifted section with multiplication by a single fixed $w$. Thus (6) holds on decomposable forms. They span the full exterior power, so it holds everywhere by linearity. $\square$

It suffices that (5) hold on a dense open of the coefficient Grassmannian: membership in a subbundle is closed and hence extends. This proof lifts the entire carrier section through the same base quotient, rather than choosing unrelated preimages at different carrier points.

## The nested-carrier intersection

The following version detects the noncritical response from its critical subcarriers.

Let $L\subset W$ have dimension $p+t$, with $t=1$ or $2$, and let $0\ne\eta\in\Lambda^{p+t}L$. Suppose $y\in\bar T$ belongs to $\pi(V_\xi)$ for every decomposable $\xi\in\Lambda^pL$. Then

$$
\boxed{y\in\pi(\eta E_{p-t}).}
\tag{7}
$$

**Proof.** Restrict the critical carrier bundle to $G=\operatorname{Gr}(p,L)$. The constant section $y$ of $\bar T\otimes\mathcal O_G$ lies in its carrier subbundle and lifts uniquely to a section of $\mathcal U_p|_G$. Its inclusion into $T\otimes\mathcal O_G$ is constant, since $G$ is connected and projective. It remains to compute those sections.

Choose a complement $W=L\oplus C_0$. The restricted quotient is $\mathcal Q_W=\mathcal Q_L\oplus(C_0\otimes\mathcal O)$, where $\mathcal Q_L$ has rank $t$. Also

$$
\det\mathcal S=\det L\otimes(\det\mathcal Q_L)^{-1}.
$$

Expanding the exterior power gives summands

$$
\det L\otimes
\left(\Lambda^j\mathcal Q_L\otimes(\det\mathcal Q_L)^{-1}\right)
\otimes\Lambda^{p-j}C_0,
\qquad 0\le j\le t.
$$

For $j<t$, the parenthesized bundle is $\Lambda^{t-j}\mathcal Q_L^*$ and has no sections. One can see this directly: it is a subbundle of a constant exterior power of $L^*$, and a constant form lying in every quotient-dual fiber is zero. For $j=t$, it is $\mathcal O$. Hence

$$
H^0(G,\det\mathcal S\otimes\Lambda^p\mathcal Q_W)
=\det L\otimes\Lambda^{p-t}C_0.
$$

Passing to the critical carrier quotient removes the line bundle $\det\mathcal S=\mathcal O_G(-1)$. Its $H^0$ and $H^1$ vanish by the weight calculation above, so

$$
H^0(G,\mathcal U_p|_G)
=\det L\otimes\Lambda^{p-t}C_0
=\eta E_{p-t}\subset T.
$$

This proves (7). The result is independent of the chosen complement. $\square$

## Application to the full beta response

Use the exact necessary response $\mathcal R:\bigoplus_gE_{a_g}\to\bar T$ constructed in [global-section-boundary-cartan.md](global-section-boundary-cartan.md). Retain its generalized transports $T_k$, the full beta isomorphism $\lambda:K\to\Lambda^pH$, and the same nonzero quadratic-generator class $q$.

For a decomposable critical coefficient $\theta$ on the dense open where some $\lambda_k(\theta)\ne0$, the vector-slice identity in that note gives

$$
\mathcal R_a(\theta)
=\frac{\theta T_{k,aa}(\theta)}{\lambda_k(\theta)}
\in\pi(\theta E_p).
$$

The carrier theorem therefore supplies a fixed critical source $w_a\in E_p/\mathbb CD$ with

$$
\mathcal R_a(\theta)=\theta w_a\quad\text{in }\bar T.
\tag{8}
$$

Now take a noncritical slot $h$, of degree $a_h=p+t$, and a generic decomposable $\eta\in E_{p+t}$ with support $L$. Equation (16) of the boundary Cartan note is

$$
\xi T_{k,ah}(\eta)+\eta T_{k,ha}(\xi)
=\lambda_k(\xi)\mathcal R_h(\eta).
\tag{9}
$$

For $\xi\in\Lambda^pL$, both products on the left belong to the critical carrier $\xi E_p$. For generic $L$, its projection to $H^*$ has rank at least $p$; hence the $p$-planes in $L$ on which some $\lambda_k$ is nonzero form a dense open. Equation (9) puts $\mathcal R_h(\eta)$ in every corresponding projected carrier. Closedness extends this to all $p$-planes in $L$. The nested-carrier lemma gives

$$
\mathcal R_h(\eta)\in\pi(\eta E_{p-t}).
$$

This holds on a dense open of the degree-$(p+t)$ coefficient Grassmannian. Applying the carrier multiplier theorem in that slot gives one fixed $w_h\in E_{p-t}$.

Together, the four slots yield

$$
\boxed{\mathcal R(\theta)=F_\theta w
\quad\text{for one fixed }w=(w_a,w_b,w_c,w_d)\in P.}
\tag{10}
$$

In particular the apparent critical $D$-descent defect vanishes: $\mathcal R_a(D)=0$. No independence between the fixed multiplier and the base or first layers is assumed; (10) permits arbitrary dependence on those fixed actual coefficients.

## The exact gauge reduction

Let $t=(t_0,t_1)$ be the representative of $q$ used in the boundary note. Change it and the generalized transports by

$$
t'=t+Jw,
\qquad
T'_k(\theta)=T_k(\theta)-\lambda_k(\theta_a)w.
\tag{11}
$$

This is the same quotient class $q$. The paired equation remains exact:

$$
JT'_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda_k(\theta_a)t'.
\tag{12}
$$

By (10), the common response in the vector-slice cycle identity is now zero. Consequently $T'_k$ satisfies

$$
F_{v\tau}T'_k(v\tau)=0\quad\text{for every }v,\tau.
\tag{13}
$$

On an actual first-compatible line value, the correction term in (11) vanishes because $\lambda_k(v\tau_a)=0$. Thus the change does not alter its unique leading paired source correction.

The algebraic reduction in [cartan-product-factorization.md](cartan-product-factorization.md) now applies to each $T'_k$: it kills all noncritical blocks and lifts the critical product factorization before base division. The [critical product classification](critical-product-derivation.md) then gives a conformal symplectic exterior derivation $\delta_k$ with

$$
\boxed{
T'_k(\theta)_a=\delta_k(\theta_a),
\qquad T'_k(\theta)_g=0\ (g\ne a).
}
\tag{14}
$$

The scalar critical endomorphism is included by the scalar endomorphism of $W$, whose action in degree $p$ is multiplication by $p$ times that scalar. The derivation is unique and linear in $k$.

Equations $T'_k(a)=-u_0(k)$ and $T'_k(b)=-u_1(k)$ imply that every endpoint is pure critical and

$$
u_{a,0}(k)=-\delta_k\alpha,
\qquad u_{a,1}(k)=-\delta_k\beta,
\qquad \alpha=a_a,\ \beta=b_a.
$$

In particular $k\mapsto\delta_k$ is injective. The actual remaining paired identities are

$$
\boxed{
\delta_k(\alpha\theta)=-\lambda_k(\theta)t'_0,
\qquad
\delta_k(\beta\theta)=-\lambda_k(\theta)t'_1
\quad(\theta\in E_p/\mathbb CD).
}
\tag{15}
$$

They hold in $\bar T$ with the same actual base and the same fixed nonzero quotient class $q=[t']$. The previous all-derivation exclusion concerns zero right sides and cannot be applied to (15) without an additional argument.

The surviving full beta boundary has therefore been reduced to an injective $(p+1)$-dimensional linear family of conformal symplectic derivations with the precise rank-one responses (15), paired with $\lambda(K)=\Lambda^pH$. The unresolved obligation is to exclude that actual rank-one defect, or to use the full Cartan boundary beyond its cycle. No global survivor or universal RC proof is inferred from this reduction.
