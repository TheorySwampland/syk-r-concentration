# Compact sign on the actual common annihilator

Date: 2026-10-27. Author: Lacia research team. Status: a uniform obstruction to obtaining compact definiteness by restricting to the actual common annihilator, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation was used.

At the symplectic power, the compact central pairing remains indefinite on the full mixed-division test space for every odd coefficient. This is stronger than observing alternating signs on its ambient space. Each primitive component is larger than the entire target of the odd-cycle equation, so that equation cannot remove either sign. Adding the compact conjugate coefficient still leaves both signs. No mixed divisor or positive enlargement is constructed here.

## Actual test space

Let

$$
q=2p+5\ge29,\qquad N=6p+12=3q-3,\qquad n=N/2,
\qquad E=\Lambda W.
$$

Fix a symplectic form $L\in E^2$, and set

$$
H_0=L^p,\qquad k=q+5=2p+10,
\qquad Z_\eta=\operatorname{Ann}(H_0,\eta)^k,
\quad \eta\in E^q.
\tag{1}
$$

The coefficient $\eta$ is arbitrary. In particular, all assertions below hold on every generic coefficient open at this fixed power.

Choose a Darboux basis $e_i,f_i$ and the compact antilinear multiplicative map

$$
Ce_i=f_i,\qquad Cf_i=-e_i.
$$

Thus $CL=L$ and $C^2=(-1)^a$ on $E^a$. The central Hermitian form relevant to degree $k$ is

$$
\mathcal Q(x,y)=\operatorname{top}_W\bigl(xL^{p-4}Cy\bigr).
\tag{2}
$$

The exponent is nonnegative, and $2k+2(p-4)=N$. The form is Hermitian because $k$ is even and $C^2=1$ in this degree.

By the symplectic Lefschetz decomposition,

$$
U:=\operatorname{Ann}(H_0)^k
=\bigoplus_{j=0}^3 U_j,
\qquad U_j=L^jP^{k-2j}.
\tag{3}
$$

Indeed, the string starting in primitive degree $k-2j$ has last height

$$
n-(k-2j)=p-4+2j.
$$

Its height-$j$ vector is killed by $L^p$ exactly when $p+j>p-4+2j$, or $j<4$.

The four spaces in (3) are mutually orthogonal for (2). The [compact primitive pairing](compact-orbit-forced-image-positivity-20261027.md#compact-conjugation) gives, for $\alpha\in P^{k-2j}$,

$$
\mathcal Q(L^j\alpha,L^j\alpha)
=(-1)^{p+5-j}(p-4+2j)!\,\|\alpha\|^2.
\tag{4}
$$

Only its sign and definiteness on each $U_j$ are needed. In particular, there are two positive and two negative blocks. Let $U_+$ and $U_-$ be the sums of the blocks with their respective signs, and let $D_\pm=\dim U_\pm$.

## Uniform dimension comparison

Put

$$
B=\dim E^{2q+5}=\binom{N}{q-8},
\qquad d_j=\dim U_j
=\binom{N}{k-2j}-\binom{N}{k-2j-2}.
\tag{5}
$$

Then, uniformly for $j=0,1,2,3$,

$$
\boxed{d_j>64B.}
\tag{6}
$$

Here is a direct binomial proof. For $r=k-2j$, one has $q-1\le r\le q+5\le N/2$, and

$$
\frac{\binom{N}{r-2}}{\binom{N}{r}}
=\frac{r(r-1)}{(N-r+1)(N-r+2)}
\le\frac{(q+5)(q+4)}{(2q-7)(2q-6)}<\frac12.
\tag{7}
$$

The last inequality is equivalent to $q^2-22q+1>0$, which holds for every $q\ge29$. Binomial coefficients increase through these degrees, so

$$
d_j>\frac12\binom{N}{r}
\ge\frac12\binom{N}{q-1}.
$$

Finally,

$$
\frac{\binom{N}{q-1}}{\binom{N}{q-8}}
=\prod_{a=q-7}^{q-1}\frac{N-a+1}{a}>2^7,
\tag{8}
$$

because every factor is at least $(2q-1)/(q-1)>2$. Equations (7)--(8) prove (6).

## Both signs survive the actual cycle equation

**Theorem.** For every $\eta\in E^q$, each actual primitive-height intersection satisfies

$$
\dim(Z_\eta\cap U_j)\ge d_j-B>63B.
\tag{9}
$$

Moreover, the positive and negative indices of the restriction of (2) to $Z_\eta$ obey

$$
\boxed{
\operatorname{ind}_\pm(\mathcal Q|_{Z_\eta})
\ge D_\pm-B>127B.
}
\tag{10}
$$

Indeed, multiplication by $\eta$ maps each $U_j$, and each of $U_\pm$, into the single space $E^{2q+5}$ of dimension $B$. Its kernel therefore has codimension at most $B$ on each such source. The form is definite on $U_\pm$, so these kernels are positive and negative subspaces of the dimensions asserted in (10). This uses the actual equation $\eta z=0$, without a reality assumption on $\eta$.

In particular, the actual $Z_\eta$ contains nonzero isotropic vectors for (2): take nonzero vectors from its positive and negative subspaces and rescale one so that their squared values cancel. These vectors need not lie in any prescribed source-product image.

There is a further version that allows a compact-stable test space. Set

$$
Z_\eta^C=\operatorname{Ann}(H_0,\eta,C\eta)^k.
\tag{11}
$$

This space is preserved by $C$, since $C^2\eta=-\eta$. The two odd-cycle equations have joint target dimension at most $2B$. The same proof gives

$$
\dim(Z_\eta^C\cap U_j)\ge d_j-2B>62B,
$$

$$
\boxed{
\operatorname{ind}_\pm(\mathcal Q|_{Z_\eta^C})
\ge D_\pm-2B>126B.
}
\tag{12}
$$

Thus even imposing both the coefficient and its compact conjugate does not make the compact central pairing definite.

## Scope of the obstruction

The [weighted source-product construction](weighted-source-product-cycle.md#mixed-division-and-its-pure-cycle-remainder) tests a quadratic source product in degree $2q-8$ against the entire space $Z_\eta$ in degree $q+5$. Equations (9)--(12) show that the primitive sign issue persists on that actual test space. Restricting from $\operatorname{Ann}(H_0)^k$ to the odd cycles, or to cycles for both compact-conjugate coefficients, cannot by itself supply the definite pairing used in the [single-height even-ideal separation](20261027-actual-invisible-potential-elimination.md#compact-separation-for-the-even-ideal).

This does not contradict an independent algebraic separation between the coefficient ideal and its common annihilator. Such separation does not require the restriction of (2) to be definite. Nor does the theorem rule out a suitable correction on a quotient, an additional condition satisfied specifically by actual source-product images, or a different test-space generation theorem.

The result concerns the fixed symplectic power and the explicitly defined compact form (2). No specialization from a general full-$H$ conormal identity, and no promotion of this Hermitian-sign assertion to arbitrary $H$, is made. A mixed divisor in $Q_0$, a positive enlargement, and secondary minimality remain unproved here.
