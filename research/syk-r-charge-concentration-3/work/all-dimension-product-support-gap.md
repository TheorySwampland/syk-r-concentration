# A joint-support gap for actual cycle products

Date: 2026-10-28. Status: the uniform flag bound and product exclusion below are proved; independent review is pending. They eliminate a whole class of actual products in every possible first-failure dimension, but do not eliminate products with larger joint support or decide RC.

The unit [entry](../ENTRY.md) was read in full. This note extends the actual-origin argument of [moving-radical-cycle-origin.md](moving-radical-cycle-origin.md) by keeping the ambient dimension variable. No finite parameter enumeration or numerical rank calculation is used.

## Uniform statement

Let $q\ge5$ be odd, let N be even with $N\ge3q+3$, and put

$$
r=q-1,\qquad u=N-q+1.
\tag{1}
$$

There is a nonempty open subset of the full coefficient space $\Lambda^qV$, $\dim V=N$, on which the following holds simultaneously for every u-plane $U\subset V$:

> If $\alpha\in\Lambda^aU$ and $\gamma\in\Lambda^{u-a}U$ are actual C-cycles with $\alpha\gamma\ne0$, then $a=u/2$.

In particular, at a hypothetical first failure

$$
N=2p+q+1,\qquad p\ge q+1,
$$

every nonzero actual bottom-to-late product satisfies

$$
\boxed{
C\alpha=C\gamma=0,\quad
\deg\alpha=p,\quad\deg\gamma=p+2,\quad\alpha\gamma\ne0
\ \Longrightarrow\quad
\dim(\operatorname{supp}\alpha+\operatorname{supp}\gamma)
\ge N-q+2.
}
\tag{2}
$$

The product degree is $N-q+1$. Thus the factors cannot both lie in a support of that minimal dimension. This conclusion concerns actual cycle representatives, including their common coefficient C; an arbitrary factorization of the product is insufficient.

## The actual transverse family has zero common radical

On $X=\operatorname{Gr}(r,V^*)$, let $\mathcal T$ be the tautological rank-r bundle and let $\mathcal U=\operatorname{Ann}(\mathcal T)$, of rank u. The coefficient C gives a section

$$
s_C\in\Gamma\bigl(X,\mathcal U\otimes(\det\mathcal T)^*\bigr),
\qquad
s_C(T)=\iota_{\det T}C.
\tag{3}
$$

The full coefficient space generates this bundle: at each T, the component with r normal factors and one U factor realizes any prescribed value in U. The universal zero incidence is consequently a smooth kernel vector bundle over X. The generic-section theorem therefore makes the zero scheme of $s_C$ smooth of its expected codimension for generic C. A primary statement with the universal-incidence proof is [Friedland–Ottaviani, Theorem 4](https://arxiv.org/pdf/1210.8316#page=10).

The generic zero locus is not needed merely as a nonempty assumption. In the present parity it is nonempty for every C: fix q−2 covectors, contract C to a bivector on their common kernel of odd dimension $N-q+2=u+1$, and add a nonzero covector from its radical to obtain a decomposable r-fold contraction killing C.

At a zero, write $V=U\oplus T^*$ locally. Its coefficient component

$$
C_1\in U\otimes\Lambda^rT^*
$$

vanishes. The next component gives the actual map

$$
\Phi_{C,U}:\Lambda^{q-2}T\longrightarrow\Lambda^2U,
\qquad\lambda\longmapsto\Omega_\lambda.
\tag{4}
$$

The domain has dimension r. In Grassmannian graph coordinates, differentiation of (3) sends a tuple of covectors $\xi_i\in U^*$ to a signed sum of $\iota_{\xi_i}\Omega_i$, for a basis of (4). Hence the image of the derivative is exactly $\sum_i\operatorname{im}\Omega_i$. Smoothness of the zero scheme in the expected codimension makes this derivative surjective. Thus, uniformly at every such U,

$$
\boxed{
\sum_\lambda\operatorname{im}\Omega_\lambda=U,
\qquad
\bigcap_\lambda\ker(\Omega_\lambda:U^*\to U)=0.
}
\tag{5}
$$

This conclusion uses the actual coefficient section, rather than a genericity assumption on an independently selected matrix space.

## A uniform exclusion of isotropic shrunk flags

Consider subspaces

$$
X_0\subset U^*,\qquad Y_0\subset U,
\qquad
\dim X_0=k>\ell=\dim Y_0\ge1,
\qquad Y_0\subseteq\operatorname{Ann}(X_0).
\tag{6}
$$

Suppose every member of the actual family satisfies $\Omega(X_0)\subseteq Y_0$. Write $m=u-k-\ell\ge0$. For fixed flag (6), this condition on one bivector forbids its $X_0^*\wedge X_0^*$ and $X_0^*\wedge M$ blocks. Its exact codimension is

$$
c(k,\ell)=\binom k2+km.
\tag{7}
$$

The flag dimension inside U is

$$
f(k,\ell)=k(u-k)+\ell(u-k-\ell).
\tag{8}
$$

The coefficient conditions $C_1=0$ cost u independent linear equations. The r columns of $C_2$, and hence of (4), are independent full coefficient blocks; imposing (7) on all of them costs another $rc(k,\ell)$. Allowing U and the flag to move therefore leaves the codimension margin

$$
\delta=u+rc(k,\ell)-ur-f(k,\ell).
\tag{9}
$$

**Lemma.** For every $r\ge4$, every even $u\ge2r+6$, and every flag (6),

$$
\boxed{\delta\ge(r-2)u-5r+7>0.}
\tag{10}
$$

**Proof.** For fixed k, increasing $\ell$ decreases $\delta$: its successive difference is

$$
2\ell+1-(r-1)k-u<0.
$$

Thus the minimum occurs at $\ell=\min(k-1,u-k)$. Put $u=2h$.

For $2\le k\le h$, use $\ell=k-1$. The margin is a concave quadratic in k, so its minimum is at k=2 or k=h. The first endpoint is

$$
\delta_2=(r-2)u-5r+7,
$$

and the second is

$$
\delta_h=\frac{(r-2)h^2+(2-3r)h+2}{2}.
$$

At $h=r+3$, their difference is $r(r+1)(r-4)/2\ge0$. The difference increases with h throughout $h\ge r+3$, since its successive difference is $(r-2)h+4-3r>0$. Therefore $\delta_h\ge\delta_2$ on the stated range.

For $k\ge h+1$, use $\ell=u-k$. The margin increases with k, its successive difference being $(r+2)k+1-u>0$. Its first value is $\delta_h+h$, again at least $\delta_2$. This proves the lower bound. Finally

$$
\delta_2\ge(r-2)(2r+6)-5r+7
=(r+1)(2r-5)>0.
$$

This proves the lemma. $\square$

The incidence is closed over the projective flag parameter space. Equations (9)--(10) therefore exclude every flag (6), simultaneously over every U, on one nonempty full-coefficient open. There are only the bounded integer flag dimensions to combine; the displayed inequalities prove the claim uniformly rather than testing particular q or N. In the research notation the margin is

$$
(q-3)(N-q+1)-5q+12\ge q(2q-7)>0.
\tag{11}
$$

## Actual complementary cycles force such a flag

Suppose now that $C\alpha=C\gamma=0$ and $\eta=\alpha\gamma$ is a nonzero volume on U. The component $C_1=v\wedge\operatorname{vol}_{T^*}$ would force $v\alpha=v\gamma=0$. A nonzero v would then divide both factors, making their product zero. Therefore $C_1=0$.

Contracting both cycle equations by q−2 covectors normal to U gives

$$
\Omega_\lambda\alpha=\Omega_\lambda\gamma=0
\qquad\text{for every }\lambda.
\tag{12}
$$

Define $P:U^*\to U^*$ intrinsically by

$$
(\iota_\xi\alpha)\gamma=\iota_{P\xi}\eta.
\tag{13}
$$

The exterior Euler identity gives $\operatorname{tr}P=a$. Double contraction of the first equation in (12), multiplication by $\gamma$, and the second equation in (12) give

$$
\Omega(P\xi,\zeta)+\Omega(\xi,P\zeta)=\Omega(\xi,\zeta)
\quad\text{for every actual }\Omega.
\tag{14}
$$

Thus $A=P-\tfrac12I$ preserves every alternating form in the family, and

$$
\operatorname{tr}A=a-u/2.
\tag{15}
$$

Generalized eigenspaces of A can pair under any $\Omega$ only when their eigenvalues sum to zero. This follows by applying (14) to two generalized eigenspaces: if the eigenvalue sum is nonzero, the resulting scalar-plus-nilpotent operator on their bilinear pairing is invertible. Equation (5) ensures that a nonzero eigenvalue cannot occur without its opposite.

If (15) is nonzero, some nonzero eigenvalue pair has unequal multiplicities. Orient it so that its generalized eigenspaces have dimensions $k>\ell\ge1$. Let $X_0$ be the larger covector eigenspace and let $Y_0\subset U$ be the dual of the opposite eigenspace, annihilating all the other eigenspaces. Then $Y_0\subseteq\operatorname{Ann}(X_0)$, because the two nonzero eigenvalues are distinct, and every actual $\Omega$ maps $X_0$ into $Y_0$. This is exactly the forbidden flag (6).

Consequently (15) is zero and $a=u/2$, proving the uniform statement and (2).

The proof uses the simultaneous cycle equations to construct (13)--(15). The existence of abstract bounded-rank matrix spaces with moving radicals does not evade that constraint. Conversely, the argument does not classify all such spaces or infer that they cannot occur without complementary actual cycles.

## Remaining boundary

For a hypothetical first failure the active product has degrees p and p+2, while $u=2p+2$. Its factors have unequal complementary degrees, so the theorem excludes every realization with joint support of dimension u. It also excludes any attempt to obtain such a realization by changing both factors through actual C-boundaries.

A nonzero product may nevertheless have factors whose joint support is larger than its own degree. A decomposable product does not imply that its factors lie in its support: components can disappear upon multiplication. No reduction of all active products to the excluded class has been proved. The remaining active obstruction can therefore occupy joint supports of dimension at least $N-q+2$, and the full RC assertion remains open.
