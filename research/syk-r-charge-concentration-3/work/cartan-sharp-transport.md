# Actual transport on one sharp Cartan zero fiber

Date: 2026-10-28. Status: the single-functional Cartan identity is classified exactly as a general derivation plus one coefficient-functional multiplier, with its full $D$ defect retained. The actual paired identities are derived, and the branch annihilating $D$ and both pencil coefficients is excluded by the separate single-defect theorem. The other coupled derivation branches remain open. The new argument has not received a separate independent review.

The [unit entry](../ENTRY.md) was reread in full. This is a new single-source application of the carrier multiplier and product-order machinery. No frozen proof is re-reviewed, and no finite exterior matrix or physical-parameter instance is used.

## One actual invisible source and one conormal form

Put

$$
p=2s\ge4,\qquad \dim W=3p+2,\qquad E=\Lambda W,
\qquad D=\omega^s.
$$

Retain

$$
T_0=E_{2p}/DE_p,\qquad \bar T=T_0/CZ,
$$

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
$$

and the raw coefficient space

$$
\mathcal A_{\rm raw}=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2}.
$$

The effective coefficient quotient removes $D E_{a_g-p}$ in every slot, where $a_g=(p,p+1,p+1,p+2)$. The omitted space is $\mathcal E=\bigoplus_gE_{a_g-1}$.

Fix a nonzero actual invisible line kernel

$$
k=xu_0+yu_1\in Z_{\rm inv}.
$$

Its unique actual transport $T_k:\mathcal A\to P$, written $T$ below, satisfies

$$
JT(\theta)=(F_\theta u_0,F_\theta u_1),
\qquad Jz=(F_a z,F_b z),
\tag{1}
$$

where $J$ is injective and $a,b$ are the full actual first-layer tuples. It kills every ineffective raw input and obeys

$$
T(a)=-u_0,\qquad T(b)=-u_1.
\tag{2}
$$

Let $0\ne\lambda\in\Lambda^pW^*$ be decomposable. Define

$$
L_\lambda=
\{\tau\in\mathcal E:\lambda(v\tau_a)=0\text{ for every }v\in W\}.
\tag{3}
$$

Its codimension is $p$. Assume the full actual Cartan potential vanishes on this fiber:

$$
\boxed{
\left[\sum_g\tau_gT_g(v\tau)\right]=0
\quad\text{in }
\frac{W^*\otimes(R_0)_{2p-1}}{v(R_0)_{2p-2}}
\quad(\tau\in L_\lambda),}
\tag{4}
$$

where $R_0=E/(D,a_0,b_0,c_0,d_0)$ is the same actual base quotient.

The form $\lambda$ is a new conormal functional. It is not an actual first-response functional. In particular none of

$$
\lambda(D),\qquad\lambda(a_a),\qquad\lambda(b_a)
\tag{5}
$$

is assumed zero.

## A single functional already gives a global response multiplier

Multiplying (4) by $v$ gives the cycle identity

$$
F_{v\tau}T(v\tau)=0
\qquad(\tau\in L_\lambda).
\tag{6}
$$

Work first on the raw common-vector slice

$$
\mathcal A_v=\bigoplus_g vE_{a_g-1}\subset\mathcal A_{\rm raw}.
$$

For generic $v$, the image of (3) under $\tau\mapsto v\tau$ is exactly

$$
\boxed{\rho_v(L_\lambda)=\ker(\lambda|_{\mathcal A_v}).}
\tag{7}
$$

Indeed, if $U\subset W^*$ is the $p$-dimensional support of $\lambda$, the conormal to (3) is $\Lambda^{p-1}U$ in the critical omitted slot. Its intersection with the annihilator of $\ker\rho_v$ is the line $\mathbf k\iota_v\lambda$ when $v|_U\ne0$. Duality gives (7). Using the raw slice avoids imposing a nonexistent global descent of $\lambda$ through $\mathbb CD$.

The quadratic polynomial $F_\theta T(\theta)$ on $\mathcal A_v$ vanishes on the hyperplane in (7). Therefore there is a unique linear map $R_v:\mathcal A_v\to\bar T$ with

$$
F_\theta T(\theta)=\lambda(\theta_a)R_v(\theta)
\qquad(\theta\in\mathcal A_v).
\tag{8}
$$

These maps glue for one fixed $T$ and one fixed $\lambda$. Choose a basis $v_1,\ldots,v_N$ whose projections to $U^*$ are nonzero and pairwise independent. On the raw intersection

$$
\mathcal A_{v_i}\cap\mathcal A_{v_j}
=\bigoplus_gv_iv_jE_{a_g-2},
$$

the critical linear form $\lambda$ is nonzero. Equation (8) therefore makes $R_{v_i}$ and $R_{v_j}$ agree on the whole intersection. Exterior monomials define one linear map $R$ on the full raw coefficient space. For a generic further $v$, the intersections with these basis slices span $\mathcal A_v$, so $R_v=R|_{\mathcal A_v}$. Polynomial dependence extends the identity to every vector slice.

Thus

$$
\boxed{
F_\theta T(\theta)=\lambda(\theta_a)R(\theta)
\quad(\theta\in\mathcal A_v,\ v\in W),}
\tag{9}
$$

for one raw coefficient-linear $R$. The proof does not require a full beta family of source functionals: the single nonzero linear polynomial on each generic slice already divides the quadratic polynomial there.

## The same actual carrier quotient makes the multiplier constant

For a decomposable critical coefficient $\theta$ with $\lambda(\theta)\ne0$, equation (9) gives

$$
R_a(\theta)=\frac{\theta T_{aa}(\theta)}{\lambda(\theta)}
\in\pi(\theta E_p).
$$

The actual carrier-multiplier theorem in [global-section-carrier-gauge.md](global-section-carrier-gauge.md#a-linear-map-preserving-every-carrier-is-a-multiplier) therefore gives one fixed $w_a\in E_p/\mathbb CD$ such that $R_a(\theta)=\theta w_a$.

For a noncritical decomposable coefficient $\eta\in E_{p+t}$, $t=1$ or $2$, choose a critical decomposable subcarrier $\xi\in\Lambda^p\operatorname{supp}\eta$ with $\lambda(\xi)\ne0$. Such subcarriers form a dense open for generic $\eta$. They share a vector factor, so polarization of (9) itself gives

$$
\xi T_{ah}(\eta)+\eta T_{ha}(\xi)
=\lambda(\xi)R_h(\eta).
\tag{10}
$$

No extension to an arbitrary disjoint input pair is needed here. Both terms on the left lie in the critical carrier $\xi E_p$. Closedness and the nested-carrier theorem then place $R_h(\eta)$ in the full carrier $\eta E_{p-t}$. Applying the carrier-multiplier theorem in this slot supplies a fixed $w_h\in E_{p-t}$.

Consequently,

$$
\boxed{R(\theta)=F_\theta w
\quad\text{for one fixed }w=(w_a,w_b,w_c,w_d)\in P.}
\tag{11}
$$

This retains the actual quotient throughout. The simultaneous one-carrier base theorem permits the carriers to depend on $\lambda$ and on the proposed transport. No assumption about any value in (5) entered the construction.

Set

$$
T'(\theta)=T(\theta)-\lambda(\theta_a)w.
\tag{12}
$$

Then $F_{v\tau}T'(v\tau)=0$ for every $v,\tau$. The exact input defect is

$$
T'(D\text{ in the critical slot})=-\lambda(D)w.
\tag{13}
$$

Every noncritical ineffective input still has zero image. In particular, the conformally symplectic product theorem cannot yet be applied to $T'$ as an endomorphism of $E_p/\mathbb CD$.

## Removal of every noncritical block despite the defect

The common-factor spanning and two-carrier lifting steps of [cartan-product-factorization.md](cartan-product-factorization.md) apply before its input-descent step. They give raw product factorizations, with target $T_0$, for every symmetric response of $T'$. Odd diagonal responses are zero.

For two noncritical input slots, substituting an ineffective input $D\zeta$ makes their product factor descend through $(D)$. Its exterior degree is greater than $2p$, so it is zero.

For a critical/noncritical pair, use the ineffective input in the **noncritical** slot. If its degree is $a_h>p$, the product factor $\Delta_{ah}$ satisfies

$$
\Delta_{ah}(\xi D\zeta)=0
\qquad(\xi\in E_p,\ \zeta\in E_{a_h-p}).
$$

The products $\xi\zeta$ span $E_{a_h}$, hence $\Delta_{ah}$ kills $DE_{a_h}$. Its quotient degree $p+a_h$ exceeds the top degree $2p$ of $E/(D)$, so this factor is zero as well. This argument never substitutes the defective critical input (13).

Thus all responses other than the critical diagonal vanish in $T_0$. Their values at the critical input $D$ further imply

$$
\eta T'_{ha}(D)=0\quad\text{in }T_0
\quad(\eta\in E_{a_h},\ h\ne a).
$$

The full coefficient multiplication has zero common kernel in every noncritical source slot, so $T'_{ha}(D)=0$. The map obtained by deleting the critical diagonal of $T'$ now descends through every prescribed ineffective input. Its universal symmetric response is zero, and the actual universal-linear theorem removes that entire map.

Therefore $T'$ is pure critical. Its remaining block is a map

$$
R_{\rm crit}:E_p\longrightarrow E_p/\mathbb CD,
$$

not yet required to kill $D$, and its response factors through raw exterior multiplication $E_pE_p\to E_{2p}$ with target $T_0$.

## The raw product theorem gives a general derivation

The decomposable diagonal condition supplies the unique raw normal representative $O\in F_{p-1}$ of $R_{\rm crit}$, by the same scalar-$D$ removal used in the shared-response classification. That normalization does not require $O(D)\in\mathbb CD$.

The order-descent proof in [critical-product-derivation.md](critical-product-derivation.md#descent-through-every-order-above-one) uses only zero-product pairs until it reaches $F_1$. Its carrier intersection and raw pair test therefore apply unchanged to the present raw product factorization. They force $O\in F_1$.

It follows that $O$ is induced by one degree-zero exterior derivation $\delta\in\mathfrak{gl}(W)$. The preservation of $\mathbb CD$ was used only in the final conformal-symplectic step of that theorem, and is not available here.

We have proved the exact full-slot form

$$
\boxed{
T(\theta)=\delta_{\rm crit}(\theta_a)
+\lambda(\theta_a)w,\qquad \delta\in\mathfrak{gl}(W),}
\tag{14}
$$

where $\delta_{\rm crit}$ has only its critical source component nonzero. The actual ineffective-input condition is precisely

$$
\boxed{
\delta(D)+\lambda(D)w_a\in\mathbb CD,
\qquad \lambda(D)w_h=0\quad(h\ne a).}
\tag{15}
$$

For a fixed normalization of $\lambda$, the multiplier and derivation are unique. The slice response fixes $R$, the full coefficient action and $J$-injection fix $w$, and the raw normal representative fixes $\delta$.

## The full Cartan boundary adds no hidden preservation condition

Conversely, any map of the form (14) satisfying (15) has the full boundary property (4). On $L_\lambda$, its multiplier term vanishes for every $v$. Hence the potential is represented by

$$
\tau_a\delta(v\tau_a)
=\tau_a\delta(v)\tau_a+\tau_av\delta(\tau_a)
=-v\tau_a\delta(\tau_a).
\tag{16}
$$

The first term is zero because $\deg\tau_a=p-1$ is odd and $\tau_a^2=0$. Equation (16) is a literal universal-vector boundary before quotienting by the actual base. No preservation of $(D)$ by $\delta$ is needed for this calculation.

Thus (14)--(15) classify the full linear-transport boundary on the one fiber, not merely its weaker cycle consequence.

In particular, the boundary does not force $\lambda(D)=0$. If $\lambda(D)\ne0$, choose a general exterior derivation and put

$$
w_h=0\ (h\ne a),\qquad
w_a=-\frac{\delta(D)}{\lambda(D)}\pmod{\mathbb CD}.
$$

Then

$$
\boxed{T(\theta)
=\delta\left(\theta_a-
\frac{\lambda(\theta_a)}{\lambda(D)}D\right)
\pmod{\mathbb CD}}
\tag{17}
$$

is an effective-input map with property (4). This is a formal projected-derivation model; it is not asserted to satisfy the actual paired transport (1).

## The exact remaining paired identities

Write $\alpha=a_a$, $\beta=b_a$, and

$$
\lambda_a=\lambda(\alpha),\qquad
\lambda_b=\lambda(\beta),\qquad
\lambda_D=\lambda(D).
$$

The endpoint normalizations (2) give

$$
u_0=-\delta\alpha-\lambda_a w,
\qquad u_1=-\delta\beta-\lambda_b w,
\tag{18}
$$

where the derivation terms are placed in the critical source only. Substitution into the actual paired equation (1) gives, for every raw full coefficient tuple $\theta$,

$$
\boxed{
\begin{aligned}
[\delta(\alpha\theta_a)]
+\lambda(\theta_a)F_a w+\lambda_aF_\theta w&=0,\\
[\delta(\beta\theta_a)]
+\lambda(\theta_a)F_b w+\lambda_bF_\theta w&=0
\end{aligned}
\quad\text{in }\bar T.}
\tag{19}
$$

When $\delta$ is not conformally symplectic, each bracket in (19) means applying $\delta$ to the indicated raw exterior product and then projecting. It is not an action of $\delta$ on $T_0$.

Taking only one noncritical input in (19) and using common-column injection gives

$$
\boxed{\lambda_a w_h=\lambda_b w_h=0\quad(h\ne a).}
\tag{20}
$$

Together with (15), this says that a noncritical component of $w$ can survive only when all three values in (5) vanish.

The equations are independent of the raw representatives of the effective critical coefficients: the changes are compensated by (15). A projection removing those changes from only one term of (19) would lose the actual coupling.

## The annihilating-functional branch is excluded

Suppose

$$
\lambda_D=\lambda_a=\lambda_b=0.
\tag{21}
$$

Then (15) makes $\delta$ conformally symplectic. The endpoints in (18) are pure critical, and (19) reduces to

$$
[\delta(\alpha\eta)]=-\lambda(\eta)F_a w,
\qquad
[\delta(\beta\eta)]=-\lambda(\eta)F_b w.
$$

The complete actual-pair theorem in [cartan-rankone-derivation.md](cartan-rankone-derivation.md) excludes a nonzero conformally symplectic derivation with one decomposable $\lambda$ and these rank-one responses. It permits arbitrary target vectors and arbitrary actual coefficient dependence, so the same $F_a w,F_b w$ are legitimate inputs. Hence $\delta=0$, and (18) gives $u_0=u_1=0$, contradicting $k\ne0$.

Thus a nonzero fixed invisible source with a zero fiber (3) cannot satisfy (21) on the common actual open.

## The two coupled branches still left

If $\lambda_D\ne0$, equations (15) and (20) make $w$ pure critical and determine it by (17). A nonzero survivor must have a non-conformally-symplectic $\delta$: otherwise $w=0$ in the source and the established zero-defect derivation theorem removes it. Its actual obligation is exactly the two paired equations (19) for that one projected derivation.

If $\lambda_D=0$ but $(\lambda_a,\lambda_b)\ne(0,0)$, then $\delta$ is conformally symplectic and $w$ is pure critical. The residual equation is

$$
\begin{aligned}
[\delta(\alpha\eta)]+
\lambda(\eta)[\alpha w]+\lambda_a[\eta w]&=0,\\
[\delta(\beta\eta)]+
\lambda(\eta)[\beta w]+\lambda_b[\eta w]&=0.
\end{aligned}
\tag{22}
$$

It is not the rank-one equation of the preceding section. Eliminating the shared multiplier term gives the exact additional consequence

$$
\gamma=\lambda_b\alpha-\lambda_a\beta\in\ker\lambda,
\qquad
[\delta(\gamma\eta)]=-\lambda(\eta)[\gamma w].
\tag{23}
$$

Only one coefficient direction has been obtained in (23), so the two-independent-coefficient theorem is not silently applied to it.

A nonzero actual transport in either branch requires $\delta\ne0$ and $w\ne0$. If $w=0$, (15) gives a pure conformal-symplectic transport, already excluded. If $\delta=0$, equation (18) makes the line kernel a scalar linear polynomial times one constant source vector; $K_0=0$ then forces it to vanish.

For possible later incidence work, dualizing (22), or its general-$\mathfrak{gl}$ version, against $\varphi\in\bar T^*$ gives a symmetric coefficient form

$$
B_{\delta^*\varphi}
+\lambda\otimes(\varphi w)+(\varphi w)\otimes\lambda.
\tag{24}
$$

The multiplier changes its rank by at most two. In the $\lambda_D\ne0$ branch, $w$ is already determined by $\delta,\lambda$. Formula (24) identifies a precise possible incidence route, but no uniform actual exclusion of these remaining branches is claimed in this note.

## Consequence for the sharp codimension question

The separate [sharp conormal theorem](cartan-sharp-conormal.md) makes every codimension-$p$ component of a fixed nonzero invisible source's Cartan zero locus a fiber (3). The present result converts such a component into the exact actual transport (14)--(15) and paired identities (19). It excludes the entire branch (21).

The formal projected-derivation examples (17) show why neither full boundary vanishing nor effective-input descent alone can remove the other branches. Their exclusion must use the same actual paired factorization, as in (19), rather than impose $\lambda(D)=\lambda(a)=\lambda(b)=0$ by analogy with a first-response functional.

No strict improvement of the general Cartan codimension bound, moving-kernel exclusion, or universal RC conclusion is asserted here.
