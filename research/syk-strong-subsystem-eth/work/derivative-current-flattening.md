# Commutator bounds for quartic derivative tensors

Status: every fixed commutator order of the full Hessian block has the expected additional factor $L^{-1/2}$ per commutator. In particular the full second Hessian current, including its degree-two component, is $O(L^{-3/2})$ as an auxiliary block matrix. Together with scalar four-form flattenings, this gives uniform native tensor bounds for all exterior derivative orders one through four. The proof extracts a physical operator from the supplied Liouville-space Jacobian estimate by a normalized partial trace. No Gaussian-chaos concentration is inferred from a scalar mean. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Write $G$ for variance-one quartic SYK on $L$ Majoranas and $\delta=\operatorname{ad}_G$.

## Full Hessian current

Use antisymmetric real coefficients $J_{ijkl}$ with $G=\sum_{i<j<k<l}J_{ijkl}\gamma_i\gamma_j\gamma_k\gamma_l$, absorbing the original Hamiltonian sign into the coefficients. Put

$$
H_{ij}=\partial_j\partial_iG
=\frac12\sum_{k,l}J_{ijkl}\gamma_k\gamma_l.
$$

Let

$$
J_L=\sqrt{\frac{L^3}{6\binom L4}},
\qquad \kappa_L=133J_L=O(L^{-1/2}).
$$

On the same event of failure at most $2e^{-L}$ as the supplied all-order Jacobian theorem, simultaneously for every integer $m\ge0$,

$$
\boxed{\quad
\|\delta^mH\|_{\mathbb C^L\otimes\mathcal H\to\mathbb C^L\otimes\mathcal H}
\le\frac32(m+1)!\,\kappa_L^{m+1}.
\quad}
\tag{1}
$$

Thus, for each fixed $m,p$,

$$
\|\delta^mH\|_{L^p(\mathrm{op})}=O_{m,p}(L^{-(m+1)/2}).
\tag{2}
$$

In particular $C=\delta H$, $E=\delta^2H$, and $\delta^3H$ have full block norms $O_{L^p}(L^{-1})$, $O_{L^p}(L^{-3/2})$, and $O_{L^p}(L^{-2})$. No Clifford projection is required for these bounds.

## Partial trace of the Liouville Jacobian

The supplied [Cai–Zhan–Zlokapa source](../input/arxiv-2610.05953v1/source/main.tex), equation labeled eq:mdef and Corollary cor:jacobian_high_probability, defines

$$
\mathsf M(A,B)_{ij}(X)
=\frac13\sum_{k,l}J_{ijkl}
\bigl(A_kA_lX-A_kXB_l+XB_kB_l\bigr).
$$

With $\gamma_j(s)=e^{-sG}\gamma_je^{sG}$ and

$$
M_m=[s^m]\mathsf M(\gamma(s),\gamma(-s)),
$$

its proof gives $\|M_m\|\le(m+1)\kappa_L^{m+1}$ simultaneously for all $m\ge0$. This norm is on $\mathbb C^L\otimes\mathcal B(\mathcal H)$ with the Hilbert–Schmidt inner product.

Vectorize $\mathcal B(\mathcal H)$ as $\mathcal H\otimes\overline{\mathcal H}$. A left-right multiplier $X\mapsto AXB$ becomes $A\otimes B^{\mathsf T}$. The normalized partial trace over the right factor is a unital completely positive contraction, including the auxiliary matrix level. Denote it by $\mathcal E_{\rm right}$.

For every real $s$,

$$
\tau(\gamma_l(-s))=0,\qquad
\tau(\gamma_k(-s)\gamma_l(-s))=\delta_{kl}.
$$

The middle term in $\mathsf M$ therefore disappears under $\mathcal E_{\rm right}$. The right-only term also disappears because $J_{ijkk}=0$. The remaining term is exactly

$$
\boxed{\quad
\mathcal E_{\rm right}\bigl[\mathsf M(\gamma(s),\gamma(-s))\bigr]
=\frac23e^{-sG}He^{sG}.
\quad}
\tag{3}
$$

Comparing Taylor coefficients gives

$$
\mathcal E_{\rm right}(M_m)
=\frac23\frac{(-1)^m}{m!}\delta^mH.
$$

Contractivity of $\mathcal E_{\rm right}$ proves (1). The argument is an operator conditional expectation, not evaluation of the superoperator on the identity; the latter would have a different norm cost.

For fixed $m,p$, the moment assertion (2) follows from the common high-probability event and a crude polynomial coefficient-norm bound on its exponentially small complement. All polynomial degrees remain fixed.

## Scalar four-form flattening

Let

$$
T_{ijk}=\partial_k\partial_j\partial_iG,\qquad
F_{ijka}=\partial_a\partial_k\partial_j\partial_iG.
$$

The entries of $F$ are real scalars, equal to signed $J_{\{i,j,k,a\}}$ for distinct indices and zero otherwise. Also

$$
T_{ijk}=\sum_aF_{ijka}\gamma_a.
$$

The scalar flattenings satisfy, for fixed $p$,

$$
\|F_{(i,j),(k,a)}\|_{L^p}=O(L^{-1}),
\qquad
\|F_{(i,j,k),a}\|_{L^p}=O(L^{-1/2}),
\qquad
\|F_{\rm col}\|_{L^p}=O(1).
\tag{4}
$$

These are the four-form flattening estimates already used in [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md). For completeness, each coefficient occurs at most $24$ times in any vectorized flattening, so its covariance norm is $O(L^{-4})$. Scalar Gaussian bilinear-form tails and nets on the two unit spheres give $O(L^{-1})$ for the $2\mid2$ split and $O(L^{-1/2})$ for the $3\mid1$ split. The full squared column is exactly $24\tau(G^2)$.

## Third derivative current

Write $Y^{(m)}_a=\delta^m\gamma_a$. The established [integral Euler bound](channel-exponential-tail.md) gives

$$
\|Y^{(m)}_{\rm col}\|
=\|Y^{(m)}_{\rm row}\|
\le\sqrt L\,m!\kappa_L^m.
\tag{5}
$$

Since the coefficients of $F$ are scalars,

$$
(\delta^mT)_{ijk}=\sum_aF_{ijka}Y^{(m)}_a.
$$

For the full entry column, factor this through the scalar $3\mid1$ flattening of $F$ and (5). For the $1\mid2$ operator block, first map an input indexed by $k$ to the pair $(k,a)$ using $I\otimes Y^{(m)}_{\rm col}$, then apply the scalar $2\mid2$ flattening of $F$. Hölder's inequality gives

$$
\boxed{\quad
\|(\delta^mT)_{\rm col}\|_{L^p}
+\|(\delta^mT)_{\rm row}\|_{L^p}
=O_{m,p}(L^{-m/2}),
\quad
\|\delta^mT\|_{1\mid2,L^p}
=O_{m,p}(L^{-(m+1)/2}).
\quad}
\tag{6}
$$

Antisymmetry permits any choice of the one versus two auxiliary indices. Adjoints give the reversed split: every entry of $\delta^mT$ has the same adjoint sign $(-1)^m$.

## Uniform native tensor consequence

For $1\le r\le4$, regard the tensor $\delta^m\partial^rG$ with any $p$ of its exterior derivative indices as input and the remaining $r-p$ as output. For every fixed $m,p,q$,

$$
\boxed{\quad
\|\delta^m\partial^rG\|_{p\mid r-p,L^q(\mathrm{op})}
=O_{m,q}(L^{-m/2}).
\quad}
\tag{7}
$$

The bound is intentionally nonsharp in the balanced auxiliary splits.

For $r=1$, use $\delta^m d_i=-\tfrac12\delta^{m+1}\gamma_i$ and (5). For $r=2$, use (1) for the $1\mid1$ split; its full entry column and row are at most $\sqrt L$ times that block norm. For $r=3$, use (6). For $r=4$, $\delta^mF=0$ when $m\ge1$, because every entry is scalar; when $m=0$, all flattenings are bounded by the full scalar Frobenius norm.

These bounds preserve the physical factor order in tensor-network compositions. A vertex with an additional commutator contributes at least one factor $L^{-1/2}$, regardless of which of its auxiliary indices are incoming or outgoing. They therefore apply to the nonmatching contraction graphs arising in repeated Clifford-degree product rules, once undifferentiated $(G-E)$ factors have been moved to an exact-eigenspace boundary.
