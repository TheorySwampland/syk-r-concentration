# Ordinary carrier secondary exclusion

Date: 2026-10-25. Author: Lacia research team. Status: actual coefficient-incidence theorem, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [Lagrangian filtration theorem](lagrangian-filtration-secondary-exclusion.md) controls a special carrier geometry. This note extends the common-coefficient mechanism to ordinary carriers of every symplectic rank. The extension uses a proper coefficient incidence: under carrier degeneration, its bad coefficient fibre can only become larger. A coisotropic carrier is therefore sufficient to bound the bad coefficient codimension for every carrier of the same dimension.

## Statement

Let

$$
q=2p+5,
\qquad n=3p+6,
\qquad N=2n=3q-3,
\qquad k=2p+1=q-4.
\tag{1}
$$

Fix a symplectic form $X$ on $W$, put $H_0=X^p$, and write

$$
\mathcal K_{H,\eta}
=\ker(\eta H^{-1}\eta:\Lambda^kW\longrightarrow\Lambda^{2q+1}W)
\tag{2}
$$

on the middle-isomorphism open for $H\in\Lambda^{2p}W$. For $0\le r\le p-1$, set

$$
m=n+r,
\qquad b_{p,r}=\binom{n-r}{2p+5},
\qquad a_{p,r}=\binom{n+r}{2p+1},
\qquad t_{p,r}=n^2-r^2,
\tag{3}
$$

$$
R_{p,r}
=\binom{2p+5+r}{p-1}
\binom{2p+1-r}{p-1-r}.
\tag{4}
$$

**Ordinary support theorem.** If

$$
\boxed{
b_{p,r}>t_{p,r},
\qquad
R_{p,r}>a_{p,r}-1+t_{p,r},
}
\tag{5}
$$

then generic actual $\eta$ at $H_0=X^p$ satisfies

$$
\boxed{
\mathcal K_{H_0,\eta}\cap\Lambda^kU=0
\quad\text{for every }U\in\operatorname{Gr}(n+r,W).
}
\tag{6}
$$

The bad coefficient locus has codimension at least

$$
\boxed{
\min\{b_{p,r},\ R_{p,r}-a_{p,r}+1\}-t_{p,r}.
}
\tag{7}
$$

Conclusion (6) holds on a nonempty open of full actual pairs $(H,\eta)$. The source family in this conclusion is the ordinary Grassmannian and has no dependence on an auxiliary symplectic form. The proof uses one fixed $X$ to construct a witness; it does not take a union of fixed-$X$ good opens over moving symplectic forms.

At $r=0$, the conditions hold for every $p\ge5$, so every nonzero secondary source has ordinary support dimension greater than $N/2$ for every odd $q\ge15$. A proportional extension and the bound $\dim\operatorname{supp}(c)\ge\lfloor7N/12\rfloor$ for all sufficiently large odd $q$ are proved in [proportional carrier exclusion](proportional-carrier-secondary-exclusion.md).

## Fixed coisotropic carrier

Choose a Lagrangian splitting $W=V\oplus Y$, and split $Y=Y_r\oplus Y_{\rm out}$ with dimensions $r$ and $n-r$. Take

$$
U_0=V\oplus Y_r.
\tag{8}
$$

This is a coisotropic $(n+r)$-plane. Decompose the actual coefficient by its $V$-degree,

$$
\eta=\sum_i\eta_i,
\qquad
\eta_i\in\Lambda^iV\otimes\Lambda^{2p+5-i}Y.
\tag{9}
$$

Let $\beta$ be the component of $\eta_0$ in $\Lambda^{2p+5}Y_{\rm out}$. Its vanishing has codimension exactly $b_{p,r}$ in the full coefficient space.

If $\beta\ne0$, multiplication by $\eta_0$ is injective on every $\Lambda^hY_r$. Indeed its component of $Y_r$-degree $h$ is multiplication by $\beta$ in a disjoint exterior factor. Thus this fixed carrier needs only the nonvanishing of one coefficient block. It does not require incidence over every degree-$r$ form of $Y$.

For a nonzero $c\in\Lambda^kU_0$, write

$$
c=\sum_{a=0}^h c_a,
\qquad c_a\in\Lambda^{k-a}V\otimes\Lambda^aY_r,
\qquad c_h\ne0,
\qquad h\le r.
\tag{10}
$$

The output $d=H_0^{-1}(\eta c)$ has components

$$
d_j\in\Lambda^{p+1+j}V\otimes\Lambda^{p+5-j}Y,
\qquad j\ge-h.
\tag{11}
$$

Its lowest component satisfies

$$
H_0d_{-h}=\eta_0c_h\ne0.
\tag{12}
$$

This uses the actual middle Lefschetz isomorphism, not a projected surrogate.

## Free actual coefficient

The coefficient block

$$
\gamma=\eta_{p+6+h}
\in\Lambda^{p+6+h}V\otimes\Lambda^{p-1-h}Y
\tag{13}
$$

annihilates the whole source $c$: every product has $V$-degree at least $3p+7>n$. Consequently the whole output $d$ is independent of $\gamma$.

The bidegree-$(2p+7,2p+4)$ part of the actual cycle equation is an affine equation in this block,

$$
\gamma d_{-h}
=-\sum_{\substack{i+j=p+6\\i\ne p+6+h}}\eta_i d_j.
\tag{14}
$$

The right side is retained and is independent of $\gamma$. Since $d_{-h}\ne0$ has bidegree $(p+1-h,p+5+h)$, the coefficient multiplication map on the left has rank at least

$$
R_{p,h}
=\binom{2p+5+h}{p-1}
\binom{2p+1-h}{p-1-h}.
\tag{15}
$$

For completeness, choose a nonzero coordinate of $d_{-h}$ and restrict coefficient monomials to its complement in each exterior factor. Projecting the products to coordinates containing the chosen coordinate gives an injective restricted map of the displayed dimension.

As shown in the filtration theorem,

$$
\frac{R_{p,h+1}}{R_{p,h}}
=\frac{2p+6+h}{p+7+h}\frac{p-1-h}{2p+1-h}<1.
\tag{16}
$$

Therefore every source layer imposes at least $R_{p,r}$ affine conditions. Its projective source dimension is at most $a_{p,r}-1$. At the fixed coisotropic carrier, the locus of coefficients admitting a nonzero secondary source has codimension at least

$$
\delta_{p,r}
=\min\{b_{p,r},\ R_{p,r}-a_{p,r}+1\}.
\tag{17}
$$

The first term covers $\beta=0$ and the second covers $\beta\ne0$. The proof has used the same actual coefficient in the two secondary multiplications.

## Proper degeneration principle

Let $C=\Lambda^qW$. In

$$
\mathbb P(C)\times\operatorname{Gr}(m,W)
\tag{18}
$$

let $\mathscr B$ consist of pairs $([\eta],U)$ for which there exists a nonzero $c\in\Lambda^kU$ with $\eta H_0^{-1}\eta c=0$. This is closed: it is the image of a closed incidence in the projective source bundle $\mathbb P(\Lambda^k\mathscr U)$. It is invariant under $\operatorname{Sp}(W,X)$.

The projection $\mathscr B\to\operatorname{Gr}(m,W)$ is proper because the coefficient space has been projectivized. Its fibre dimension is upper semicontinuous; see [Stacks Project, Lemma 37.30.5](https://stacks.math.columbia.edu/tag/0D4I). This properness is essential: no assertion about upper semicontinuity of fibres of an arbitrary affine coefficient incidence is needed.

Every symplectic-group orbit in $\operatorname{Gr}(n+r,W)$ has a coisotropic carrier in its closure. Here is an explicit verification. Taking symplectic perpendiculars reduces to $(n-r)$-planes. A plane of dimension $t\le n$ and restricted symplectic rank $2b$ has a symplectic normal form

$$
P_b=\langle x_1,\ldots,x_{t-b},y_1,\ldots,y_b\rangle.
\tag{19}
$$

The family

$$
P_b(\tau)=
\langle x_1,\ldots,x_{t-b},
x_{t-b+1}+\tau y_1,\ldots,x_t+\tau y_b\rangle
\tag{20}
$$

has the same rank $2b$ for $\tau\ne0$ and is isotropic at $\tau=0$. Symplectic basis extension identifies planes of the same dimension and restricted rank, so all nonzero members lie in the original orbit. Taking perpendiculars gives the required coisotropic limit. All coisotropic carriers of the fixed dimension are in one orbit.

By invariance and upper semicontinuity, the bad coefficient fibre at any carrier has dimension at most the fibre at $U_0$. Thus (17) is a uniform fixed-carrier bound over the whole ordinary Grassmannian. Its dimension is

$$
\dim\operatorname{Gr}(n+r,2n)=(n+r)(n-r)=t_{p,r}.
\tag{21}
$$

Taking the union over carriers costs at most this dimension. This proves (7), and (5) proves (6).

## Ordinary half-plane thickening

The same proper degeneration argument also enlarges the family of thickened carriers. For an arbitrary $n$-plane $U$, define

$$
\mathscr F_r(U)=(U)^{k-r}\cap\Lambda^kW,
\qquad
F_{p,r}=\sum_{h=0}^r\binom n{k-h}\binom nh.
\tag{22}
$$

These spaces form a vector bundle over the ordinary Grassmannian. At a Lagrangian carrier, the fixed-carrier proof in the filtration note gives bad coefficient codimension at least

$$
\min\left\{
b_{p,r}-\binom nr+1,
\ R_{p,r}-F_{p,r}+1
\right\}.
\tag{23}
$$

The closed symplectic orbit is the Lagrangian Grassmannian. Projectivized coefficient incidence and the preceding degeneration argument transfer (23) to every ordinary half-plane. Consequently

$$
\boxed{
b_{p,r}>\binom nr-1+n^2,
\quad
R_{p,r}>F_{p,r}-1+n^2
}
\tag{24}
$$

imply that generic actual coefficients have no nonzero secondary source in $\mathscr F_r(U)$ for any ordinary $n$-plane $U$. The coefficient codimension is at least the minimum in (23) minus $n^2$.

These thickened spaces can contain forms of full ordinary support. Thus (24) is a different structural exclusion from the support bound (6).

## Full coefficient promotion

Both ordinary carrier families are projective and independent of $X$. Over the open of $H$ for which the middle map is invertible, the corresponding incidence

$$
\eta H^{-1}(\eta c)=0
\tag{25}
$$

is closed in the projective source family, since $H^{-1}$ is regular on that open. Its projection to full pairs $(H,\eta)$ is closed. The witness at $H_0=X^p$ supplied above shows that this projection is proper whenever the respective criteria hold. Its complement is the asserted nonempty full-coefficient open.

This is promotion of an ordinary source family, not a simultaneous genericity assertion obtained by moving the auxiliary symplectic form after promotion.

## Half-dimensional endpoint

For $r=0$, the first inequality in (5) follows for $p\ge5$ from

$$
b_{p,0}=\binom n{p+1}\ge\binom n3>n^2.
$$

For the second, at the scalar endpoint $p=5$,

$$
R_{5,0}=450450>352716+441
=a_{5,0}+n^2.
\tag{26}
$$

The rank bound grows with successive ratio greater than $49/4$, whereas both $a_{p,0}$ and $n^2$ have successive ratio less than $12$. Thus the strict inequality propagates to every $p\ge5$. These are scalar binomial inequalities only.

## Scope

The new ingredient is geometric coverage. Coisotropic specializations control all ordinary carriers of the same dimension, including carriers of nonzero and maximal symplectic rank. The common coefficient supplies the quantitative codimension before the carrier family is allowed to move.

The theorem does not force every secondary source into one of these source families. It gives lower bounds on the support and on the distance from every ordinary half-plane. General secondary-kernel minimality and R-charge concentration remain open.

In particular, the [thick Lagrangian dual-rank cone](thick-lagrangian-dual-rank-cone.md) shows that severe dual-Gram rank alone does not imply coverage by these source families. Its depth is $r=p-O(\sqrt p)$. At that scale the analogous odd-source filtration used here has

$$
\frac1p\log F_{p,r}\longrightarrow\log\frac{729}{16},
\qquad
\frac1p\log R_{p,r}\longrightarrow\log\frac{27}{4}.
\tag{27}
$$

These limits follow from the binomial entropy formula and $r/p\to1$. Thus the present free-cycle rank estimate cannot absorb that entire source filtration. A further argument must use additional actual common-coefficient constraints, such as the Gram-radical and repair equations; small dual rank or source support alone does not supply the missing implication.
