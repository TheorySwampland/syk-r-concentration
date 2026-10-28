# Actual origin restrictions on moving-radical spaces

Date: 2026-10-28. Status: the zero-common-radical theorem, isotropic shrunk-flag exclusion, and unequal-degree cycle-product exclusion below are proved; independent review is pending. For odd q at least five they exclude the entire active product class with minimal joint support. Products with larger joint support remain open, so first-wall vanishing is not established.

The unit [entry](../ENTRY.md) was read in full after checkpoint 75853a6. The [actual product geometry](active-cycle-product-geometry.md) is an input. The arguments below use no finite parameter instances, numerical ranks, or classification of abstract bounded-rank spaces.

## Actual setting

Let $q\ge3$ be odd, let $N=3q+3$, and put

$$
r=q-1,\qquad u=2q+4,\qquad V=\mathbb C^N,\qquad \mathcal A=\Lambda^qV.
\tag{1}
$$

For a subspace $T\subset V^*$ of dimension r, write $U=\operatorname{Ann}(T)$, so $\dim U=u$. The first transverse coefficient of $C\in\mathcal A$ is

$$
s_C(T)=\iota_{\det T}C\in U\otimes(\det T)^*.
\tag{2}
$$

The notation means the linear map $\det T\to U$ obtained by contraction. The condition $s_C(T)=0$ is exactly the condition denoted $C_1=0$ in the input note.

At such a zero, further contraction defines the intrinsic actual map

$$
\Phi_{C,T}:\Lambda^{r-1}T\longrightarrow\Lambda^2U,
\qquad \lambda\longmapsto\iota_\lambda C.
\tag{3}
$$

A nonzero active product with actual cycle factors

$$
\alpha\in\Lambda^{q+1}U,\qquad
\gamma\in\Lambda^{q+3}U,\qquad
C\alpha=C\gamma=0,\qquad
\alpha\gamma\ne0
\tag{4}
$$

forces (2) to vanish and makes every member of (3) annihilate both factors. For full generic C and odd $q\ge5$, the saved support theorem further gives

$$
\dim\operatorname{im}\Phi_{C,T}=q-1,\qquad
\operatorname{rank}\Omega\le2q
\quad(\Omega\in\operatorname{im}\Phi_{C,T}).
\tag{5}
$$

The rank restriction is conditional on the actual pair (4). The completed exclusion below does not need this rank bound or the prior support-exclusion theorem: it uses the two cycle equations, the nonzero complementary product, and the full coefficient origin. Its broader conclusion also applies to complementary cycle degrees other than those in (4).

## The zero scheme on the Grassmannian

Let

$$
X=\operatorname{Gr}(r,V^*),
$$

with tautological bundle $\mathcal T$ and annihilator bundle $\mathcal U$. Consider the rank-u bundle

$$
\mathcal F=\mathcal U\otimes(\det\mathcal T)^*.
\tag{6}
$$

Every C gives the algebraic section (2). At each point T, the coefficient evaluation

$$
\mathcal A\longrightarrow\mathcal F_T
\tag{7}
$$

is surjective: choose vectors dual to a basis of T, wedge their r-volume with any chosen vector of U, and contract. Thus the full C coefficient space generates this bundle.

Consequently the universal incidence

$$
\mathcal Z=\{(T,C)\in X\times\mathcal A:s_C(T)=0\}
\tag{8}
$$

is the total space of a vector-bundle kernel over X. It is smooth and irreducible, with

$$
\dim\mathcal Z=\dim\mathcal A+ru-u.
\tag{9}
$$

The projection $\mathcal Z\to\mathcal A$ is surjective. To see this directly, fix $q-2$ independent covectors with wedge L and common kernel W, of dimension $2q+5$. The bivector $\iota_LC\in\Lambda^2W$ has a nonzero radical covector f because W has odd dimension. Then $T=\operatorname{span}(L,f)$ has dimension $q-1$ and satisfies $\iota_{\det T}C=0$. This works for every C, not only a chosen coefficient family.

The applicable vector-bundle Bertini theorem states that a finite-dimensional space of sections generating a bundle on a smooth variety has a generic smooth zero scheme of the expected codimension, or an empty zero scheme. Its universal-incidence proof appears in [Friedland–Ottaviani, Section 2.5, Theorem 4](https://arxiv.org/pdf/1210.8316#page=10), verified in the primary paper. Here surjectivity of the projection excludes the empty alternative. Therefore, for C in a nonempty full-coefficient open,

$$
Z_C=Z(s_C)\subset X
$$

is a smooth zero scheme of dimension

$$
ru-u=u(q-2).
\tag{10}
$$

Smoothness of the zero scheme together with its expected codimension is essential. Smoothness of its reduced support alone would not provide the derivative conclusion below.

## The tangent derivative is the collective contraction map

Fix $T\in Z_C$, choose a basis $t_1,\ldots,t_r$ of T, and define

$$
\Omega_i=(-1)^{i-1}
\iota_{t_1\wedge\cdots\wedge\widehat{t_i}\wedge\cdots\wedge t_r}C
\in\Lambda^2U.
\tag{11}
$$

The $\Omega_i$ span the actual space in (3). A tangent vector to X is a graph variation $t_i\mapsto t_i+\varepsilon\xi_i$, where $\xi_i$ is a covector on U. Differentiating (2) at its zero gives, up to the fixed common contraction convention,

$$
(ds_C)_T((\xi_i)_i)=\sum_i\iota_{\xi_i}\Omega_i\in U.
\tag{12}
$$

At a zero, differentiation of the moving target bundle adds no term involving the value of the section. The output lies in U: differentiate $t_j(s_C(T))=0$ and use $s_C(T)=0$.

Thus

$$
\operatorname{im}(ds_C)_T
=\sum_i\operatorname{im}(\Omega_i:U^*\to U).
\tag{13}
$$

The smooth expected-codimension statement (10) makes this derivative surjective at every zero. Taking annihilators in $U^*$ proves the following theorem.

**Theorem.** For every odd $q\ge3$, there is a nonempty Zariski-open subset of the full coefficient space such that, for every $T\in Z_C$,

$$
\boxed{
\sum_{\Omega\in\operatorname{im}\Phi_{C,T}}\operatorname{im}\Omega=U,
\qquad
\bigcap_{\Omega\in\operatorname{im}\Phi_{C,T}}\ker\Omega=0.
}
\tag{14}
$$

This improves the saved common-radical bound from dimension at most one to zero. It retains the common coefficient C and is simultaneous over the moving Grassmannian.

The proof is not a dimension estimate for an arbitrary bounded-rank space. It identifies that space as the derivative of the actual globally generated section. The earlier raw flag count for a possible one-dimensional common radical had insufficient margin; the smooth-incidence projection gives the missing exclusion.

## A nonzero complementary product defines a trace obstruction

Let U have even dimension u. Suppose

$$
\alpha\in\Lambda^aU,\qquad
\gamma\in\Lambda^{u-a}U,\qquad
\eta=\alpha\gamma\ne0.
\tag{15}
$$

For a covector $\xi\in U^*$, define an endomorphism $T:U^*\to U^*$ by

$$
(\iota_\xi\alpha)\gamma=\iota_{T\xi}\eta.
\tag{16}
$$

This is well defined because contraction with the nonzero volume $\eta$ identifies $U^*$ with $\Lambda^{u-1}U$. The exterior Euler identity gives

$$
\boxed{\operatorname{tr}T=a.}
\tag{17}
$$

Indeed, for a dual basis $e_i,e^i$, summing $e_i\wedge(\iota_{e^i}\alpha)\gamma$ gives $a\eta$, while summing $e_i\wedge\iota_{Te^i}\eta$ gives $(\operatorname{tr}T)\eta$.

Now let $\Omega\in\Lambda^2U$ annihilate both factors:

$$
\Omega\alpha=\Omega\gamma=0.
\tag{18}
$$

Apply two contractions to the first equation and multiply by $\gamma$. The term containing $\Omega$ and both contractions of $\alpha$ vanishes by the second equation. The remaining terms give

$$
0=\Omega(\xi,\zeta)\eta
-(\iota_\xi\Omega)(\iota_\zeta\alpha)\gamma
+(\iota_\zeta\Omega)(\iota_\xi\alpha)\gamma.
$$

Using (16) and $v\wedge\iota_f\eta=f(v)\eta$ yields

$$
\boxed{
\Omega(T\xi,\zeta)+\Omega(\xi,T\zeta)=\Omega(\xi,\zeta).
}
\tag{19}
$$

Consequently

$$
B=T-\tfrac12I
$$

is infinitesimally skew for every such bivector:

$$
\Omega(B\xi,\zeta)+\Omega(\xi,B\zeta)=0,
\qquad
\operatorname{tr}B=a-\frac u2.
\tag{20}
$$

The construction uses the actual simultaneous annihilator equations and their nonzero product. It is not a consequence of the bivectors' upper rank alone.

## Unequal degrees force an isotropic shrunk flag

Let $\mathcal L\subseteq\Lambda^2U$ be a space annihilating both factors in (15), and suppose its common radical is zero. Decompose $U^*$ into the generalized eigenspaces $E_\lambda$ of B.

Equation (20) implies

$$
\Omega(E_\lambda,E_\mu)=0
\qquad\text{if }\lambda+\mu\ne0,
\quad \Omega\in\mathcal L.
\tag{21}
$$

This statement does not require B to be semisimple. On the relevant bilinear block, (20) is a nonzero scalar $\lambda+\mu$ plus the sum of two commuting nilpotent operators, hence is invertible when $\lambda+\mu\ne0$.

If $E_\lambda\ne0$ and $E_{-\lambda}=0$, equation (21) would put $E_\lambda$ in the common radical. Thus nonzero eigenvalues occur with both opposite eigenspaces present. If $a\ne u/2$, the trace in (20) is nonzero. The nonzero eigenvalue pairs cannot all have equal multiplicities, because each equal pair contributes zero trace.

Choose a pair with unequal dimensions, label its larger side $X=E_\lambda$, and let

$$
Y=(E_{-\lambda})^*\subseteq U.
$$

Then, for some integers $k>\ell\ge1$ with $k+\ell\le u$,

$$
\boxed{
\dim X=k,\quad\dim Y=\ell,\quad
Y\subseteq\operatorname{Ann}(X),\quad
\Omega^\#(X)\subseteq Y\quad(\Omega\in\mathcal L).
}
\tag{22}
$$

Here $\Omega^\#:U^*\to U$ is contraction. The isotropy condition follows because $\lambda\ne-\lambda$ for a nonzero eigenvalue in characteristic zero. This specific flag is forced by the complementary product and its degree imbalance.

## Actual coefficient incidence excludes all such flags

Return to $r=q-1$, $u=2q+4$, and the actual map (3). Fix U and a flag $(X,Y)$ as in (22). Write

$$
m=u-k-\ell.
$$

Choose dual coordinates adapted to X, a complementary m-dimensional block, and Y. The condition $\Omega^\#X\subseteq Y$ imposes

$$
c(k,\ell)=\binom k2+km
\tag{23}
$$

independent linear constraints on a skew bivector: its X–X block and its X–middle block vanish. There is no extra condition on its X–Y block. The flag parameter space inside U has dimension

$$
F(k,\ell)=k(u-k)+\ell m.
\tag{24}
$$

The actual $C_1$ block imposes u independent conditions. Once it is zero, the r columns of $C_2$, equivalently (3), are independent full skew coefficient blocks. Thus the fixed-flag coefficient codimension is $u+r c(k,\ell)$. Including the moving U gives the incidence margin

$$
\delta(k,\ell)=u+r c(k,\ell)-ur-F(k,\ell).
\tag{25}
$$

We now prove that every admissible flag has positive margin for $q\ge5$, without enumerating parameter instances. Put $r=q-1\ge4$, so $u=2r+6$. At fixed k, the margin decreases as $\ell$ increases; its minimum occurs at

$$
\ell=\min(k-1,u-k).
$$

For example, the successive difference in $\ell$ is
$-rk-(u-k)+2\ell+1<0$ throughout the allowed range.

If $2\le k\le u/2=r+3$, take $\ell=k-1$. The resulting expression is a concave quadratic in k, with quadratic coefficient $-3(r-2)/2$. Its endpoint values are

$$
\delta(2,1)=(r+1)(2r-5),
$$

$$
\delta(r+3,r+2)=\frac{(r+1)(r^2-10)}2.
\tag{26}
$$

The second exceeds the first by $r(r+1)(r-4)/2\ge0$.

If $k\ge r+4$, take $\ell=u-k$, so $m=0$. The successive difference in k is

$$
(r+2)k+1-u>0.
$$

The minimum is therefore at $k=r+4$, where the margin is

$$
\frac{r^3+r^2-8r-4}{2}.
$$

This exceeds the second value in (26) by $r+3$. Both regimes consequently give the uniform bound

$$
\boxed{
\delta(k,\ell)\ge(r+1)(2r-5)=q(2q-7)>0.
}
\tag{27}
$$

Each incidence is closed over its projective flag variety. Its projection to the full C coefficient space is therefore closed and has at least the codimension in (27). There are finitely many possible dimensions $(k,\ell)$ for fixed q, and the same symbolic bound treats all of them.

**Theorem.** For every odd $q\ge5$, a nonempty full-coefficient open exists on which, simultaneously for every $T\in Z_C$, the actual transverse space (3) admits no flag (22).

This is an actual-origin theorem. The independent blocks used in the count are parts of the same C, and the full dimensions of all moving flags are subtracted. No claim that an arbitrary matrix space has the required coefficient incidence is used.

## Complete exclusion of unequal complementary cycle products

Intersect the open from the preceding theorem with the zero-common-radical open (14). Suppose U has dimension $u=2q+4$ and actual cycles satisfy

$$
C\alpha=C\gamma=0,\qquad
\alpha\in\Lambda^aU,\quad
\gamma\in\Lambda^{u-a}U,\quad
\alpha\gamma\ne0.
\tag{28}
$$

Their common linear annihilator is zero: if a nonzero vector v annihilated both factors, both would be divisible by v and their product would vanish. Decomposing C relative to U therefore forces $C_1=0$, exactly as in the actual product note. The transverse space (3) is consequently defined and annihilates both factors.

The common radical is zero by (14). If $a\ne u/2$, equations (16)--(22) produce a forbidden flag. Hence:

**Theorem.** For odd $q\ge5$ and full generic C, every nonzero product of complementary actual cycles contained in a $(2q+4)$-dimensional U has equal factor degrees:

$$
\boxed{
\alpha\gamma\ne0,\quad
C\alpha=C\gamma=0,\quad
\alpha\in\Lambda^aU,\quad\gamma\in\Lambda^{2q+4-a}U
\quad\Longrightarrow\quad a=q+2.
}
\tag{29}
$$

The proof uses neither the prior support bound for individual cycles nor the upper-rank estimate in (5). Those estimates remain valid, but are not dependencies of this stronger exclusion.

In particular, the active degrees $q+1$ and $q+3$ are unequal. A nonzero active product cannot have minimal joint support. Every actual pair representing such a product must satisfy

$$
\boxed{
\dim\bigl(\operatorname{supp}\alpha+\operatorname{supp}\gamma\bigr)
\ge2q+5.
}
\tag{30}
$$

This is simultaneous over all U and all cycle pairs for one nonempty open of the full coefficient space. It excludes the entire previously unresolved adapted-product class, including moving-radical spaces outside the fixed compression families.

The balanced degree $q+2$ is not excluded. It corresponds to the permitted middle–middle block of the central Tate product matrix and has zero trace imbalance in (20).

## An additional flag-compression exclusion

For completeness, a separate incidence calculation also excludes a broad explicit compression family, even without a product pair. For $0\le a\le q$, take a flag $A\subset S\subset U$ with

$$
\dim A=a,\qquad\dim S=2q-a+1,\qquad\dim U=u,
$$

and require

$$
\operatorname{im}\Phi_{C,T}\subseteq A\wedge U+\Lambda^2S.
\tag{31}
$$

With split block sizes $a$, $b=2q-2a+1$, and $c=a+3$, the forbidden skew blocks are B–C and C–C. Their dimension is

$$
f=bc+\binom c2=\frac{(a+3)(4q-3a+4)}2.
$$

Every allowed skew form has rank at most $2a+(b-1)=2q$. The coefficient codimension is $u+rf$, while the full flag dimension is $ur+a(u-a)+bc$. Their difference is

$$
\Delta(q,a)=4q^2-6q-1+
\frac{4q^2-17q+7}{2}a-\frac{3(q-3)}2a^2.
\tag{32}
$$

For $q\ge3$ this is concave in a; its endpoint values are $4q^2-6q-1$ and $(q^3-5q-2)/2$, both positive. The same projective incidence argument excludes (31) uniformly for generic actual C. This includes moving-radical unbalanced common-isotropic compressions. It is not used to prove (29), and no classification of all bounded-rank spaces is asserted.

## Scope and remaining obligation

The completed theorem is an actual cycle-product exclusion, not merely a restriction on abstract bivector spaces. Its essential chain is: the simultaneous cycles make a zero of the globally generated contraction section; generic smoothness removes a common radical; their nonzero complementary product defines a nonzero-trace endomorphism; and the resulting isotropic shrunk flag is excluded by full coefficient incidence.

It does not prove that every active product admits factors inside its product support. A decomposable product can still have cycle factors with larger joint support, because some terms of a factor disappear after multiplication by the other. Changing representatives by C-boundaries preserves the literal product but can change their joint support.

Thus (30) leaves actual pairs of joint support $2q+5$ or larger. First-wall concentration would follow from eliminating those remaining active products as well, but no such elimination is established here. No generic defect or full RC theorem is claimed.
