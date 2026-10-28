# Closure of the rank-p first obstruction at p+2 line generators

Date: 2026-10-28. Status: the complete response classification and global-section exclusion for the stated branch are proved below. The final compressed-size-one step uses the completed sharp annihilating-fiber transport theorem in [cartan-sharp-transport.md](cartan-sharp-transport.md), together with the saved individual derivation exclusion. The arguments are new and have not received a separate independent review. No higher first-rank or unrestricted RC conclusion is claimed.

The unit [entry](../ENTRY.md) was reread in full. The actual base, coefficient slots, constant first term, and full Cartan equation are retained. There is no finite physical parameter enumeration or numerical rank certificate.

## Hypothesis and fixed-kernel input

Put $p=2s\ge4$ and let $K=K_1$ be the actual line-kernel space for fixed generic base and first layers. Assume

$$
\dim K=p+2,\qquad
\Phi_\tau=c+E_\tau:K\to V,
\qquad\operatorname{rank}_{\mathrm{gen}}\Phi_\tau=p.
\tag{1}
$$

Thus the first-compatible space has dimension two generically. The free map is the exact joint-column response

$$
E_k(\tau)(v)=\Gamma_k(v\tau),
\qquad
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)]\in\bar T^2/JP.
$$

The established positive-rank floor says $\operatorname{rank}E_k\in\{0\}\cup[p,\infty)$. The [Cartan codimension theorem](global-section-cartan-codimension.md) says that the quadratic second map is generically injective on every fixed invisible source subspace of dimension at most $p$. Its highest minors also make the complete second map injective there. In particular, a fixed two-dimensional first-compatible kernel has no generic global survivor.

**Theorem.** Under (1), generic actual omitted coefficients have no global kernel section.

## The first incidence fills the source projective space

Let $\mathcal U\subset\mathcal E$ be the maximal-rank omitted open and consider

$$
\mathfrak F=\{(\tau,[k]):\tau\in\mathcal U,\ 0\ne k\in\ker\Phi_\tau\}.
$$

It is a projective-line bundle over the irreducible $\mathcal U$, hence is irreducible of dimension $\dim\mathcal E+1$.

If its generic source lies in $Z_{\mathrm{inv}}=\bigcap_\sigma\ker E_\sigma$, closedness makes every generic first kernel a subspace of $Z_{\mathrm{inv}}$. First compatibility then places it in the fixed subspace

$$
Z_c=\ker c\cap Z_{\mathrm{inv}}.
$$

The reverse containment holds for every omitted tuple, so the generic first kernel equals a fixed two-dimensional $Z_c$ and is excluded by the fixed-kernel input.

Assume the other case. For every $k\in\ker\Phi_\tau$ at maximal rank, differentiation of a local kernel section gives

$$
\operatorname{im}E_k\subseteq\operatorname{im}\Phi_\tau.
$$

At a general point of $\mathfrak F$, the free response is nonzero, so its rank is exactly $p$. Let $Y$ be the closure of the image of $\mathfrak F$ in $\mathbb P(K)$. For general $[k]\in Y$, the compatible omitted tuples form a nonempty affine solution space of dimension $\dim\mathcal E-p$, intersected with $\mathcal U$. Therefore

$$
\dim Y=(\dim\mathcal E+1)-(\dim\mathcal E-p)=p+1
=\dim\mathbb P(K).
$$

Thus this projection is dominant. Since rank at most $p$ is closed,

$$
\boxed{\operatorname{rank}E_k\in\{0,p\}\quad(k\in K),}
\tag{2}
$$

and $-c(k)\in\operatorname{im}E_k$ for generic $k$.

## Equality in the actual response

The equality lemma in [global-section-boundary-response.md](global-section-boundary-response.md) applies verbatim to (2): the contraction shadow has its minimum positive dimension $p$, so every nonzero response has rank one,

$$
\Gamma_k=q_k\otimes\lambda_k,
$$

where $\lambda_k$ is a decomposable critical degree-$p$ form and all other coefficient-dual slots vanish. Linearity in $k$ gives a linear space of rank-at-most-one tensors. Such a space has either one common dual factor or one common output factor: two tensors with independent factors on both sides would have a rank-two sum.

If the common dual factor is $\lambda$ and the output map $Q:K\to\mathcal R$ has rank at least two, dominance forces

$$
c(k)=Q(k)\otimes t_0
$$

for one fixed $t_0\in\operatorname{supp}\lambda$. To see the fixed factor, compare two independent values of $Q$ and their sum; on $\ker Q$, compare its addition to those same independent values. The first equation is then

$$
\Phi_\tau(k)=Q(k)\otimes(t_0+f_\lambda(\tau)).
$$

Its generic kernel is the fixed space $\ker Q$, of dimension two by (1), and is excluded. A one-dimensional output image can instead be included in the common-output case.

Hence retain

$$
\boxed{\Gamma_k=q\otimes\lambda(k),\qquad
c(k)=q\otimes b(k),}
\tag{3}
$$

with fixed $q\ne0$, linear $\lambda$, and $b(k)\in\operatorname{supp}\lambda(k)$ for generic nonzero $\lambda(k)$. This identifies only the constant term which dominance forces into the actual free target; no other component of the original compatible quotient has been discarded.

## The alpha case is fixed

A linear space of decomposable $p$-forms is of alpha or beta type, by the adjacent-support argument given in the boundary-response note. In the alpha case of dimension at least two, write

$$
\lambda(k)=\rho\wedge t(k)
$$

with one fixed $(p-1)$-dimensional support $R=\operatorname{supp}\rho$. The support condition in (3) and linearity give

$$
b(k)\bmod R=a\,t(k)
$$

for one scalar $a$. The free response modulo $q\otimes R$ is $q\otimes\ell(\tau)t(k)$ for a nonzero linear functional $\ell$ on the actual critical omitted slot. For generic $\tau$, first compatibility therefore forces $t(k)=0$. On that subspace the free response is zero, and compatibility is the fixed condition $c(k)=0$.

The generic first kernel is again fixed and two-dimensional, so no global section survives. A one-dimensional dual image can always be included in the beta case.

## Every beta case has a fixed kernel or one odd block

Choose an $n=p+1$ dimensional $H\subset W^*$ and volume with

$$
\lambda(k)=\iota_{x(k)}\operatorname{vol}_H,
\qquad x:K\to H^*,\qquad L=x(K),\quad r=\dim L\ge1.
$$

Put $Z=\ker x$ and $T_0=\operatorname{Ann}(L)\subset H$. The support condition gives $x(k)b(k)=0$, and polarization gives

$$
x(k)b(l)+x(l)b(k)=0.
\tag{4}
$$

In particular $b(Z)\subseteq T_0$. Their dimensions are

$$
\dim Z=n+1-r,\qquad\dim T_0=n-r.
$$

If $b|_Z$ is not onto, its kernel has dimension at least two. This kernel is a fixed first-compatible subspace, contained in every first kernel. By (1), it either has dimension greater than two, which is impossible, or equals the generic two-dimensional first kernel. The latter is excluded by the fixed-kernel input. No extra genericity assertion about rectangular skew submatrices is needed for this case.

Suppose $b|_Z$ is onto. Its kernel is one fixed line $\mathbf k z_0$. Choose $j:T_0\to Z$ with $b\circ j=\operatorname{id}$ and a complement $e:L\to K$. Adjust $e$ by $j(T_0)$ to remove its constant $T_0$ component. Equation (4) makes its remaining constant map to $L^*$ skew. Translate the actual omitted coefficient to absorb that skew map.

The exact first equation is now

$$
\Phi_\tau(e(x)+j(t)+c z_0)
=q\otimes\bigl(S_\tau x,R_\tau x+t\bigr),
\tag{5}
$$

where $S_\tau$ is the unrestricted skew $r\times r$ block of the actual full skew map on $H^*$, and $R_\tau:L\to T_0$ contains its independent cross entries. The generic first-kernel dimension equals one plus the generic corank of $S_\tau$. Equation (1) forces

$$
\boxed{r\text{ is odd}.}
\tag{6}
$$

This exhausts the first-response classification in the present rank branch.

## Full and proper odd blocks of size at least three

If $r=n$, equation (5) is the full beta skew block together with one fixed invisible line. The complete cancellation argument in [global-section-two-dimensional-first.md](global-section-two-dimensional-first.md) excludes it. It allows a moving second-compatible combination with $z_0$, proves that its cancellation coefficient is polynomial, and uses the actual Cartan codimension bound and the codimension-three Pfaffian locus to place the global candidate in an already excluded fixed full-beta source subspace.

If $3\le r<n$, the complete argument in [global-section-proper-beta-first.md](global-section-proper-beta-first.md) excludes it. The polynomial Pfaffian lift has one higher degree in the invisible cross component. Its possible Cartan cancellation forces the fixed potential $\mathcal P_{z_0}$ to vanish on infinitely many distinct codimension-$p$ linear fibers. The actual codimension bound makes each such fiber an irreducible component, a contradiction. That proof retains the constant first term, every lower-degree second term, and the unique actual source corrections.

It remains to handle exactly $r=1$.

## The compressed size-one block gives an annihilating sharp fiber

Choose the generator $x\in L$ and put $\lambda=\iota_x\operatorname{vol}_H$. Then $T_0=\operatorname{supp}\lambda$ has dimension $p$. Equation (5) becomes

$$
\ker\Phi_\tau
=\operatorname{span}\{z_0,k_*-j(f_\lambda(\tau))\},
\qquad
f_\lambda(\tau)(v)=\lambda(v\tau_a),
\tag{7}
$$

where $k_*=e(x)$ is fixed and $f_\lambda:\mathcal E\to T_0$ is surjective. The actual identities $\Gamma(a)=\Gamma(b)=\Gamma(D)=0$ give

$$
\boxed{\lambda(D)=\lambda(\alpha)=\lambda(\beta)=0,}
\tag{8}
$$

where $\alpha=a_a$ and $\beta=b_a$ are the critical first-layer forms.

If a generic global line survived (7), primitivity of the full column $\Theta_\tau(z_0)$ would give

$$
\Theta_\tau(k_*-j(f_\lambda(\tau)))
=F(\tau)\Theta_\tau(z_0),
\qquad \deg F\le1.
\tag{9}
$$

Primitivity follows from the actual quadratic zero-locus codimension at least $p$, as in the two cancellation notes. Write the linear homogeneous part of $F$ as $\ell$. The degree-three part of (9) is

$$
\mathcal P_{j(f_\lambda(\tau))}(\tau)
+\ell(\tau)\mathcal P_{z_0}(\tau)=0.
\tag{10}
$$

Suppose $\mathcal P_{z_0}$ does not vanish on $F_\lambda=\ker f_\lambda$. Restrict (10) to any affine fiber $f_\lambda(\tau)=t\ne0$. The cubic part in its translation variables forces $\ell|_{F_\lambda}=0$, so $\ell$ is constant on that fiber. A fixed nonzero invisible source $j(t)+c z_0$ would then have its potential zero on the entire nonzero-offset fiber.

The actual affine-fiber lemma from [global-section-boundary-response.md](global-section-boundary-response.md) excludes this: after the wedge projection $\tau\mapsto v\tau$, the fiber is a nonzero-offset affine hyperplane for generic $v$, and homogeneity forces the entire fixed-source cycle to vanish. The completed fixed-cycle theorem then makes that source zero, whereas its constant first image is $q\otimes t\ne0$.

Consequently a generic global survivor would force

$$
\boxed{\mathcal P_{z_0}|_{F_\lambda}=0.}
\tag{11}
$$

This is one sharp codimension-$p$ linear component, with the additional actual annihilation conditions (8).

## The annihilating fiber is excluded

The companion sharp transport theorem in [cartan-sharp-transport.md](cartan-sharp-transport.md) applies to (11). Its content in the present notation is

$$
T_{z_0}=\delta_{\mathrm{crit}}+\lambda\otimes w,
\tag{12}
$$

where the fixed-source transport is the same actual paired lift, and $\delta$ is an exterior derivation. The hypothesis $\lambda(D)=0$ makes the derivation conformally symplectic after descent through the critical $D$ relation.

The actual paired equations, endpoint normalization, and the other two annihilations in (8) now give

$$
[\delta(\alpha\theta)]=-\lambda(\theta)F_a w,
\qquad
[\delta(\beta\theta)]=-\lambda(\theta)F_b w
\quad\text{in }\bar T.
\tag{13}
$$

The saved individual theorem [cartan-rankone-derivation.md](cartan-rankone-derivation.md) excludes every nonzero conformal symplectic derivation with such a decomposable rank-one response, uniformly on the same actual coefficient open. Hence $\delta=0$. Equations (8), (12), and endpoint normalization then give

$$
u_0=-T_{z_0}(a)=0,\qquad u_1=-T_{z_0}(b)=0,
$$

contradicting $z_0\ne0$. This removes the last compressed size-one case and proves the theorem.

## Conclusion and boundary

Every first-response type under (1) has been included: a fixed first kernel, a varying output factor, an alpha family, a beta family with deficient constant image, and every odd compressed beta size. Generic global sections therefore vanish whenever

$$
\boxed{\dim K_1=p+2,\qquad
\operatorname{rank}_{\mathrm{gen}}\Phi=p.}
\tag{14}
$$

The proof does not assert that an arbitrary proper subspace killed by the coefficient actions is stable under their raw endpoint derivatives. No such descent shortcut is used. A higher first rank, a different fixed-second-kernel branch, or larger $\dim K_1$ requires its own argument; universal RC is not concluded here.
