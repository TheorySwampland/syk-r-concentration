# Fixed-column syzygy and Pfaffian divisor

Date: 2026-10-25. Author: Lacia research team.

Status: exact bundle reduction and a conditional vanishing theorem, awaiting independent review. In generic corank one, a nonzero linear syzygy forces a large effective divisor in the maximal Pfaffians of the actual alternating form. Neither minimal generic corank nor absence of that divisor is established for the actual multiplier pencil. No vanishing of the final generator layer or new RC range is claimed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

For a symplectic-power multiplier, the subsequent [infinity comparison](20261025-pfaffian-infinity-comparison.md) accounts for a large forced divisor on the support hyperplane and identifies $G_D^*$ exactly with radical-line sections. The affine degree gap therefore gives no contradiction. Under generic corank one, the remaining question is an actual homogeneous secondary-kernel generator of degree at most two; the [compatible quadratic-kernel description](20261025-quadratic-infinity-kernel.md) also applies without that corank hypothesis.

## Actual quotient bundle

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and assume that $\gamma\in\Lambda^qR$ is balanced. Write

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1},\qquad a=\dim A.
$$

Fix an actual even multiplier $D\in\Lambda^{q-3}R$ whose column $D:B\to A^*$ is surjective. Its row $D:A\to B^*$ is then injective. The [fixed-column generator theorem](20261025-fixed-column-generator-layer.md#alternating-pencil) identifies

$$
G_D^*\cong
\ker\left[S_1\otimes A\xrightarrow{\mathcal L_D}S_2\otimes A^*\right],
\qquad
\mathcal L_D(x)a=Dxa,
\tag{1}
$$

where $S=\operatorname{Sym}(R^*)$ and $G_D=H^{q+2}/R\ker(D:B\to A^*)$.

On $\mathbb P(R)$, let

$$
\mathcal K=\ker\left(A\otimes\mathcal O\xrightarrow{x}B\otimes\mathcal O(1)\right),
\qquad
\mathcal E=(A\otimes\mathcal O)/\mathcal K.
$$

The [orthogonal kernel construction](balanced-kernel-orthogonal-line-geometry.md#orthogonal-description) makes $\mathcal K$ a vector bundle with

$$
\mathcal K\cong\mathcal K^*(-2),\qquad
k:=\operatorname{rank}\mathcal K
=\binom{3q-3}{q-1}-\binom{3q-3}{q-2},
\qquad c_1(\mathcal K)=-k.
\tag{2}
$$

Although that note states its setup for $q\ge7$, the construction in (2) uses only balancedness and applies unchanged at $q=5$: with $g(u,v)=\operatorname{top}(\gamma uv)$ on $\Lambda^{q-1}R$ and $\mathcal U=\mathcal O(-1)\otimes\Lambda^{q-2}\mathcal Q_R$, one has $\mathcal K=(\mathcal U^\perp/\mathcal U)(-1)$. The [quadratic kernel theorem](20261025-balanced-quadratic-kernel.md#exact-presentation) also gives

$$
H^0(\mathcal K(1))=0.
\tag{3}
$$

Put $e=a-k$. Then $\mathcal E$ has rank $e$ and determinant $\mathcal O(k)$. Since $\mathcal K$ is contained in the radical of the alternating pencil (1), that pencil descends to the actual alternating morphism

$$
\omega_D:\mathcal E\longrightarrow\mathcal E^*(1).
\tag{4}
$$

All bundles and maps retain the same coefficient $\gamma$ and multiplier $D$.

## Generic nondegeneracy

If $e$ is even and (4) is generically nondegenerate, then

$$
\boxed{G_D=0.}
\tag{5}
$$

Indeed, the kernel sheaf of $\mathcal L_D$ then equals $\mathcal K$: its image in $\mathcal E$ is a torsion-free sheaf of rank zero. Equation (3) and the global-section version of (1) prove (5). No pointwise nondegeneracy along the degeneracy locus is needed.

## Generic corank one

Assume now that $e=2m+1$ and that (4) has generic corank one. Its radical sheaf

$$
\mathcal J=\ker\omega_D
$$

is a line bundle, say $\mathcal J=\mathcal O(\ell)$. To justify this without a constant-rank assumption, a kernel of a map of vector bundles is reflexive: its image is torsion-free, and the depth lemma gives the required depth at least two. A rank-one reflexive sheaf on projective space is a line bundle.

The maximal Pfaffian section is

$$
\pi_D=\omega_D^{\wedge m}
\in H^0\left(\Lambda^{e-1}\mathcal E^*\otimes\mathcal O(m)\right)
\cong H^0\left(\mathcal E\otimes\mathcal O(m-k)\right).
$$

The Pfaffian identity places its image in $\mathcal J$. Thus it is a nonzero map $\mathcal O(k-m)\to\mathcal J$, with an effective zero divisor $\Delta_D$. Since $\mathcal E/\mathcal J$ is torsion-free, the inclusion of $\mathcal J$ has no divisorial zero. Consequently $\Delta_D$ is exactly the divisorial common factor of the maximal Pfaffians of (4). If $\delta_D=\deg\Delta_D$, then

$$
\boxed{
\ell=k-m+\delta_D.
}
\tag{6}
$$

Let $\mathcal F_D=\ker\mathcal L_D$. Taking the inverse image of $\mathcal J$ under $A\otimes\mathcal O\twoheadrightarrow\mathcal E$ gives

$$
0\longrightarrow\mathcal K\longrightarrow\mathcal F_D
\longrightarrow\mathcal J\longrightarrow0.
$$

By (1) and (3), $G_D^*=H^0(\mathcal F_D(1))$ injects into $H^0(\mathcal J(1))$. Therefore

$$
\boxed{
G_D\ne0\quad\Longrightarrow\quad
\delta_D\ge m-k-1
=\frac{e-2k-3}{2}
=\frac{a-3k-3}{2}.
}
\tag{7}
$$

More quantitatively, when $\ell+1\ge0$,

$$
\dim G_D\le\binom{n+\ell}{n-1},
\qquad \ell=k-m+\delta_D.
\tag{8}
$$

If $\delta_D<m-k-1$, the layer vanishes. At the threshold $\delta_D=m-k-1$, it has dimension at most one. These are upper bounds from the radical line; the extension by $\mathcal K$ can further restrict its sections.

## Uniform size

The lower bound in (7) is positive throughout the stated range and is large in the cohomology dimension. Set $w=3q-3$ and $C_q=\binom wq$. The balanced dimensions give

$$
e=\binom wq-\binom w{q-3}-1,
\qquad
k=\binom w{q-1}-\binom w{q-2}.
$$

Using consecutive binomial ratios,

$$
e-2k-3
=C_q\frac{3q^2-9q+2}{4(q-1)(2q-1)}-4.
\tag{9}
$$

The rational coefficient is at least $2/9$ for $q\ge5$, because the numerator of its difference from $2/9$, after multiplication by $36(q-1)(2q-1)$, is

$$
(q-5)(11q-2)\ge0.
$$

It follows that a nonzero layer in the generic-corank-one case requires

$$
\boxed{
\delta_D\ge\frac{e-2k-3}{2}
\ge\frac19\binom{3q-3}{q}-2>0.
}
\tag{10}
$$

The final positivity follows uniformly from $w\ge12$ and $\binom wq\ge\binom w2$. In particular, generic corank one together with absence of a divisorial rank jump implies $G_D=0$ for every odd $q\ge5$.

## Actual symplectic fiber

For the maximal symplectic power, the fiber hypotheses above reduce to a concrete secondary form. Write $q=2s+3$ and $D=\Omega^s$ on the even support $W$ of $\Omega$, with $\dim W=3q-3$. Choose a direction $x$ transverse to $W$ and write

$$
\gamma=\beta_x+x\alpha_x.
$$

Balancedness implies that $\beta_x$ injects through degree $q-2$. Its cohomology consequently vanishes from degree $2q-1$ upward. The line-cone sequence and the exact linear-annihilator description then give

$$
\mathcal E_x\cong H_{\beta_x}^q.
$$

Under this identification, (4) is the alternating middle pairing

$$
(u,v)\longmapsto\operatorname{top}_W(Duv).
\tag{11}
$$

Hard Lefschetz makes $D:\Lambda^qW\to\Lambda^{2q-3}W$ an isomorphism. Let $M$ denote its inverse and define the actual alternating square map

$$
T_{\beta_x}=\beta_x M\beta_x:
\Lambda^{q-3}W\longrightarrow\Lambda^{2q}W
\cong(\Lambda^{q-3}W)^*.
\tag{12}
$$

Then

$$
\boxed{
\operatorname{rad}(\omega_D)_x
\cong\ker T_{\beta_x}/\mathbb C D.
}
\tag{13}
$$

Indeed, the symplectic orthogonal of $\operatorname{Ann}(\beta_x)^q$ inside $\Lambda^qW$ is $M(\beta_x\Lambda^{q-3}W)$. Its intersection with that cycle space is $M\beta_x(\ker T_{\beta_x})$, and the boundary line $\mathbb C\beta_x$ corresponds precisely to $\mathbb C D$. The map $M\beta_x$ is injective by the quotient lower gap. Moving it between the two factors of the alternating middle pairing also proves that (12) is alternating. In particular, $T_{\beta_x}(D)=0$.

For a fixed splitting $R=W\oplus\mathbb Cz$ with $\gamma=\beta+z\alpha$, the transverse direction $x=z+v$ gives

$$
\beta_x=\beta-v\alpha,
\qquad
T_{\beta_x}=(\beta-v\alpha)M(\beta-v\alpha).
$$

Thus the fiber form is an actual quadratic matrix family in $v$, with the shared coefficient and symplectic inverse retained. In particular, when $\binom{3q-3}{q-3}$ is even, alternating parity forces $\dim\ker T_{\beta_x}\ge2$, so generic nondegeneracy of (4) is impossible. Generic corank one is then the minimal possible fiber condition. No arbitrary pencil assumption enters this reduction.

## Remaining requirement

A nonzero linear syzygy must arise through one of two mechanisms: the induced alternating form has generic corank larger than the parity minimum, or, in generic corank one, its maximal Pfaffians have a divisor satisfying the explicit bound (10). This statement uses the actual root kernel bundle and the precise scalar boundary quotient.

No minimal-kernel theorem for (12), or exclusion of the divisor in (10), is proved here. Surjectivity of the chosen actual column does not imply either property. These fiber and divisor questions remain separate from the full quadratic secondary conditions and from the quantitative conormal bound needed for the remaining columns.
