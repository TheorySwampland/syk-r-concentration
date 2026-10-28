# Coupled Grassmann blocks force actual multirow multipliers

Date: 2026-10-28. Status: the coupled-block first-kernel theorem, polynomial multirow factorization, actual multiplier gauge, and resulting exclusion below are proved. The final step applies the completed [multirow derivation-family theorem](global-section-response-dimension.md) in its stated row range. This is an actual higher-response stratum, not a general classification of all pencil responses. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The same actual base, joint-column map, source section, and omitted tuple are retained in every row. No finite $(q,N)$ enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## The actual coupled response stratum

Put $p=2s\ge4$, $\dim W=3p+2$, and retain the actual coefficient and omitted spaces

$$
\mathcal A=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
\qquad
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1}.
$$

The target is the same $\bar T=(E_{2p}/DE_p)/CZ$, and $J:P\hookrightarrow\bar T^2$ is the actual injective joint-column map. Work over the field of the fixed generic base and first layers.

Let $r\ge2$. Choose $(p+1)$-dimensional subspaces $H_j\subset W^*$ satisfying the exterior directness condition

$$
\boxed{
\bigoplus_{j=1}^r\Lambda^{p-2}H_j
\longrightarrow\Lambda^{p-2}W^*
\text{ is injective}.
}
\tag{1}
$$

The same holds in every higher exterior degree: contract a proposed relation by arbitrary vectors and induct from (1). Choose volume forms $\omega_j\in\Lambda^{p+1}H_j$ and nonzero linear forms $\ell_j\in H_j$ on $H_j^*$.

Assume a fixed actual source subspace $K\subseteq K_1$ is identified with

$$
\boxed{
K=\{(x_1,\ldots,x_r)\in\bigoplus_jH_j^*:
\ell_1(x_1)=\cdots=\ell_r(x_r)\}.
}
\tag{2}
$$

Thus $\dim K=r(p+1)-(r-1)=rp+1$. Suppose its actual coefficient response has the form

$$
\boxed{
\Gamma_k(\theta)=\sum_{j=1}^r q_j\lambda_{j,k}(\theta_a),
\qquad
\lambda_{j,k}=\iota_{x_j}\omega_j,
}
\tag{3}
$$

where $q_1,\ldots,q_r\in\bar T^2/JP$ are linearly independent. All noncritical coefficient-dual rows are zero. The subspace $K$ is fixed in the omitted variables; no raw coefficient-derivative closure or binary-pencil covariance is assumed.

For generic $k$, every $x_j$ is nonzero and the coefficient rows in (3) are independent by (1). Hence

$$
\operatorname{rank}\Gamma_k=r.
\tag{4}
$$

The response is genuinely of higher rank at the sources used below. It is not a rank-one common-output case in different notation.

## One homogeneous kernel line with a dense source image

The actual free map is

$$
E_\tau(k)=\sum_jq_j\otimes S_{j,\tau}x_j,
$$

where $S_{j,\tau}:H_j^*\to H_j$ is the alternating matrix associated by volume duality with the restriction of the single critical omitted coefficient $\tau_a$ to $\Lambda^{p-1}H_j^*$. By the degree-$(p-1)$ consequence of (1), these alternating matrices vary independently over their full spaces. They are not substituted independent parameters: independence follows from the actual restriction map of $\tau_a$.

Each matrix has odd size $p+1$ and generically has a one-dimensional kernel. Let $v_j(\tau)$ be its maximal-Pfaffian kernel vector. For generic tuples, $\ell_j(v_j)\ne0$ for every $j$. The coupled kernel in (2) is then one-dimensional, generated polynomially by

$$
k_{\mathrm{Pf}}(\tau)_j
=\left(\prod_{i\ne j}\ell_i(v_i(\tau))\right)v_j(\tau).
\tag{5}
$$

Its common scalar coordinate is $\prod_i\ell_i(v_i)$. Therefore the homogeneous free rank on $K$ is $rp$.

Conversely, take a generic point $(x_j)\in K$ whose shared scalar in (2) is nonzero. Choose independent alternating matrices with respective kernels $\mathbf kx_j$; the actual restriction map realizes them simultaneously. The coupled kernel is exactly the line of this point. Thus the homogeneous kernel-line map is dominant onto $\mathbb P(K)$.

The generic fixed-source free rank is also $rp$: its contraction shadow is the direct sum of the $r$ degree-$(p-1)$ shadows of the decomposable forms $\lambda_{j,k}$, each of dimension $p$.

## The cycle consequence of a hypothetical global section

Choose common representatives $t_j\in\bar T^2$ of the independent outputs $q_j$. They define unique generalized transports

$$
\boxed{
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\sum_j\lambda_{j,k}(\theta_a)t_j.
}
\tag{6}
$$

These are linear in $k$ and $\theta$. Independence of the $q_j$, the actual pencil identities, and ineffectiveness of every $D$-multiple give

$$
\lambda_{j,k}(a)=\lambda_{j,k}(b)=0,
\qquad
\lambda_{j,k}(D)=0,
$$

$$
T_k(a)=-u_0(k),\qquad T_k(b)=-u_1(k),
\qquad T_k(D\zeta\text{ in any slot})=0.
\tag{7}
$$

Suppose a generic actual omitted tuple has a nonzero global section whose line value belongs to $K$. The homogeneous rank $rp$ makes the affine first rank at least $rp$. Since $\dim K=rp+1$, survival makes its first kernel a line. A polynomial generator of that actual first-compatible global line has highest term in the homogeneous kernel (5), hence is a nonzero rational multiple of (5) at that degree.

Taking the highest homogeneous component of the exact second equation, with its uniquely determined paired first correction, gives the necessary cycle identity

$$
F_{v\tau}T_{k_{\mathrm{Pf}}(\tau)}(v\tau)=0.
\tag{8}
$$

The affine constant and lower second-jet terms are retained before this degree extraction. On the homogeneous kernel all $\lambda_{j,k}(v\tau_a)$ vanish, so (6) gives exactly the unique leading paired correction, up to its fixed sign.

For a generic fixed source $k=(x_j)$, put

$$
L_k=\{\tau:S_{j,\tau}x_j=0\text{ for every }j\}.
\tag{9}
$$

This is a linear subspace of codimension $rp$. The unrestricted independent skew blocks show that the tuples in it with coupled kernel exactly $\mathbf kk$ form a dense open. Therefore (8), followed by polynomial continuation, gives

$$
\boxed{F_{v\tau}T_k(v\tau)=0\quad(\tau\in L_k,\ v\in W).}
\tag{10}
$$

The identity extends over the constant-rank source open where all $x_j\ne0$. The same actual source $k$ and its same full transport are used for every vector $v$.

## Projection of the simultaneous first fiber

Let $N_{j,k}$ be the contraction shadow of $\lambda_{j,k}$ in the critical omitted-dual slot. For $x_j\ne0$, it has dimension $p$. The annihilator of $L_k$ is $\bigoplus_jN_{j,k}$ by (1).

For generic $v$, contraction on each $N_{j,k}$ has a one-dimensional kernel spanned by $\iota_v\lambda_{j,k}$. The images of those contractions lie in the direct spaces $\Lambda^{p-2}H_j$. Consequently

$$
\boxed{
\operatorname{ann}(L_k)\cap\operatorname{ann}(\ker\rho_v)
=\operatorname{span}\{\iota_v\lambda_{j,k}:1\le j\le r\},
\quad \rho_v(\tau)=v\tau.
}
\tag{11}
$$

Linear duality gives the exact actual projection

$$
\rho_v(L_k)=
\{\theta\in\mathcal A_v:
\lambda_{j,k}(\theta_a)=0\text{ for all }j\},
\quad \mathcal A_v=v\mathcal E.
\tag{12}
$$

Thus (10) says that the quadratic expression $Q_k(\theta)=F_\theta T_k(\theta)$ vanishes on the simultaneous row kernel (12).

## Polynomial multirow factorization on a vector slice

Fix a generic vector $v$ such that $\ell_j(v|_{H_j})\ne0$ for every $j$. For $\theta\in\mathcal A_v$, define $y_j(\theta)\in H_j$ by

$$
\lambda_{j,k}(\theta_a)=x_j(y_j(\theta)).
$$

The map from the actual slice to these vectors is surjective onto

$$
\bigoplus_jY_{j,v},\qquad
Y_{j,v}=\ker(v|_{H_j}),\qquad \dim Y_{j,v}=p.
\tag{13}
$$

Indeed the dual map is the direct sum of the degree-$(p-1)$ contraction images, and is injective by (1).

The annihilator of the coupled source (2) in $\bigoplus_jH_j$ consists of tuples $(c_j\ell_j)$ with $\sum_jc_j=0$. Since $\ell_j\notin Y_{j,v}$, the restricted row functionals

$$
k\longmapsto x_j(y_j(\theta))
$$

are independent whenever every $y_j\ne0$. More precisely, their rank is the number of nonzero $y_j$. Their rank-drop locus is therefore the union of the loci $y_j=0$, each of codimension $p$ in the actual vector slice.

For generic $\theta$, the common kernel of these rows contains a dense set of sources with all $x_j\ne0$ and $\iota_v\lambda_{j,k}\ne0$. Equation (12) and linearity in $k$ consequently make $Q_k(\theta)$ factor through the row map on $K$. At first this gives unique rational coefficient functions $\mathcal R_{j,v}(\theta)$ with

$$
Q_k(\theta)=\sum_j\lambda_{j,k}(\theta_a)\mathcal R_{j,v}(\theta).
\tag{14}
$$

They are polynomial. To prove this, work in the polynomial ring of the slice and clear a minimal common denominator of one scalar target coordinate in (14). If an irreducible polynomial divided that denominator, reduction modulo it would give a nontrivial relation among the rows over its fraction field. This would make every maximal row minor vanish on that divisor, contrary to the rank-drop codimension $p\ge4$. Thus no denominator factor occurs. Homogeneity of the quadratic left side and the linear rows makes every $\mathcal R_{j,v}$ homogeneous linear.

This argument proves the actual polynomial factorization; it does not assume a polynomial right inverse for an arbitrary row matrix.

## The same row maps glue globally

For a generic pair $v,w$, the actual coefficient intersection is

$$
\mathcal A_v\cap\mathcal A_w
=\bigoplus_g vwE_{a_g-2}.
$$

Its row vectors range independently over $Y_{j,v,w}=\ker(v|_{H_j})\cap\ker(w|_{H_j})$, of dimension $p-1$. This follows from the degree-$(p-2)$ directness in (1). Choose the pair so that the restrictions of $v,w$ to each $H_j$ are independent and $\ell_j(v|_{H_j})\ne0$. The row rank is again $r$ off the union $y_j=0$, now of codimension $p-1\ge3$.

Uniqueness of the rational row factorization on this intersection gives

$$
\mathcal R_{j,v}=\mathcal R_{j,w}
\quad\text{on }\mathcal A_v\cap\mathcal A_w
$$

for each fixed row label $j$. Choose a basis of $W$ with these finitely many generic pair properties. Exterior monomials and the pairwise agreement define one coefficient-linear map $\mathcal R_j:\mathcal A\to\bar T$ for each row. For a further generic vector, its intersections with those basis slices span its entire slice, because every coefficient degree is at least two. Hence these global maps agree with all slice maps, and polynomiality extends the identity to every vector slice:

$$
\boxed{
F_\theta T_k(\theta)
=\sum_{j=1}^r\lambda_{j,k}(\theta_a)\mathcal R_j(\theta)
\quad(k\in K,\ \theta\in\mathcal A_v,\ v\in W).
}
\tag{15}
$$

All rows come from the same omitted tuple and the same source. Their independent polynomial lifts result from the rank calculation, not from separately chosen corrections.

## Each common response is an actual multiplier

For a generic decomposable critical coefficient $\theta$, the row map $k\mapsto(\lambda_{j,k}(\theta))_j$ has rank $r$. Indeed its vectors $y_j\in H_j$ are generically nonzero and not proportional to $\ell_j$. Each individual failure is a proper closed condition on the irreducible coefficient Grassmannian, so they can be avoided simultaneously.

Varying $k$ to isolate a single row in (15) places every $\mathcal R_{j,a}(\theta)$ in the same actual projected carrier $\theta E_p$. The simultaneous [carrier multiplier theorem](global-section-carrier-gauge.md) gives a fixed critical multiplier $w_{j,a}$ for every row.

For a noncritical input slot $g$, polarize (15) between a critical input $\xi$ and an input $\eta$ in slot $g$. The common-factor lemma gives a factorization through exterior multiplication of

$$
\xi T_{k,ag}(\eta)+\eta T_{k,ga}(\xi)
-\sum_j\lambda_{j,k}(\xi)\mathcal R_{j,g}(\eta).
$$

Substituting $\xi=D$ makes it zero by (7). Its product degree is above $2p$, so the Lefschetz quotient makes that factor identically zero. Therefore

$$
\xi T_{k,ag}(\eta)+\eta T_{k,ga}(\xi)
=\sum_j\lambda_{j,k}(\xi)\mathcal R_{j,g}(\eta)
\tag{16}
$$

for arbitrary inputs.

Fix a generic decomposable $\eta$ of degree $p+1$ or $p+2$. A dense open of its critical $p$-subcarriers has row rank $r$: this follows by applying the preceding nonempty Grassmannian open to the corresponding flag variety. Isolating each row in (16) puts $\mathcal R_{j,g}(\eta)$ in every such projected critical carrier. Closedness and the nested-carrier theorem then put it in the carrier of $\eta$ itself. The multiplier theorem in that slot supplies a fixed $w_{j,g}$.

Thus the whole common response in each row is multiplication by one source:

$$
\boxed{\mathcal R_j(\theta)=F_\theta w_j
\quad\text{for fixed }w_j\in P,\quad1\le j\le r.}
\tag{17}
$$

The same actual base is used in every application, and the multipliers may depend on the fixed actual coefficients.

## The actual multirow derivation family

Change the representatives and generalized transports by

$$
t'_j=t_j+Jw_j,\qquad
T'_k(\theta)=T_k(\theta)-\sum_j\lambda_{j,k}(\theta_a)w_j.
\tag{18}
$$

The output classes $q_j$ are unchanged. Equations (15)--(17) make the common-vector cycle of $T'_k$ zero for every omitted tuple. It still kills all ineffective coefficients by (7).

The full [Cartan product reduction](cartan-product-factorization.md) and [critical product classification](critical-product-derivation.md) therefore give a conformal symplectic derivation $\delta_k$, linear in $k$, such that $T'_k$ has only its critical block and that block is $\delta_k$. The endpoint normalization yields

$$
u_0(k)=-\delta_k\alpha,\qquad
u_1(k)=-\delta_k\beta,
$$

with all noncritical endpoint components zero. In particular $k\mapsto\delta_k$ is injective. The exact paired equation becomes

$$
\boxed{
\delta_k(\alpha\theta)
=-\sum_{j=1}^r\lambda_{j,k}(\theta)t'_{j,0},
\qquad
\delta_k(\beta\theta)
=-\sum_{j=1}^r\lambda_{j,k}(\theta)t'_{j,1}.
}
\tag{19}
$$

This is an actual linear derivation family of dimension $rp+1$, with $r$ common coefficient rows and the original shared base. Neither the cycle factorization nor the multiplier gauge in this conclusion was an extra hypothesis: both were derived from the coupled response stratum and the hypothetical global cycle.

The [multirow active-carrier theorem](global-section-response-dimension.md) excludes (19) whenever $r\le2p$ and the derivation-family dimension is at least $r+1$. Since $rp+1\ge r+1$ here, its application removes the coupled stratum in that row range. The theorem uses precisely the same actual base, critical coefficient pair, and paired response as (19), and its uniform open permits the coefficient dependence of the family constructed here.

## Uniform support geometry for two and three rows

Condition (1) has simple uniform support realizations for $r=2$ and $r=3$.

For two rows take disjoint $(p+1)$-planes $H_1,H_2$. For three rows write

$$
W^*=H_1\oplus H_2\oplus Z_0,
\qquad \dim H_1=\dim H_2=p+1,\quad \dim Z_0=p,
$$

choose nonzero $h_j\in H_j$, and put

$$
H_3=\mathbf k(h_1+h_2)\oplus Z_0.
$$

Every exterior form of degree at least two from $H_3$ has a positive $Z_0$ degree, whereas the corresponding exterior powers of $H_1,H_2$ have zero $Z_0$ degree. Hence their sum is direct in every degree at least two, including $p-2$.

The supports may also be chosen compatibly with the necessary $D$-annihilation. With $p=2s$, take $H_1,H_2,Z_0$ isotropic and define a nondegenerate off-block symplectic pairing using $s+1$ pairs between $H_1,H_2$, $s$ pairs between $H_1,Z_0$, and $s$ pairs between $H_2,Z_0$. These counts use every dimension exactly once. The restriction to $H_3$ has rank at most two, so its $s$th power vanishes for $s\ge2$, as it also does on $H_1,H_2$.

These are support configurations satisfying the stated exterior directness and redundancy conditions. They are not witnesses of an actual pencil response or a surviving global section; the response equations with the actual first layers remain hypotheses of the excluded stratum.

## Scope

The result provides a derived application of a multirow derivation theorem to actual response rank $r\ge2$, with source dimension $rp+1$. In particular it treats coupled two-row and three-row Grassmann blocks uniformly in $p\ge4$. It does not assert that every higher-rank response admits these separated supports or this source coupling, and it supplies no unrestricted bound on $\dim K_1$.
