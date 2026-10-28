# Transport geometry of the full beta plane

Date: 2026-10-28. Status: raw closure forces the Gauss constraints and the order-one incidence theorem below. Every fixed containing space of dimension at most $p+3$ is excluded. An explicit rational Schubert family nevertheless satisfies all the resulting incidence and first Gauss constraints for every $p=2s\ge4$. It is not an actual pencil or global-section construction.

The unit [entry](../ENTRY.md) was reread in full. The completed [two-level raw closure](global-section-two-level-closure.md) and [full beta boundary](global-section-boundary-response.md) are inputs, without re-review. The calculation retains coefficient derivatives, the actual annihilation by $D,a_a,b_a$, and the absence of noncritical response. No finite exterior matrix is used.

## Actual support and raw torsion

Write $p=2s\ge4$, $n=p+1$, $W^*$ of dimension $3p+2$, and $D=\omega^s$. On the remaining full beta branch, the rational support

$$
H=H(a,b)\subset W^*,\qquad \dim H=n,
$$

satisfies

$$
\Lambda:=\Lambda^pH\subseteq\operatorname{Ann}(D,a_a,b_a),
\qquad
\Gamma(K)=\mathbb K\bar q\otimes\Lambda,
\qquad \dim K=n.
\tag{1}
$$

Here $\Lambda$ is in the critical coefficient-dual slot, and every noncritical component is zero. The support $H$ is rational in the coefficient pair: the actual kernel, the distinguished quadratic line, their response, and the support recovered from $\Lambda$ are rational Grassmannian data.

Choose a rational basis $k$ of $K$, a quadratic representative $q$, and write the accepted closure as

$$
\mathscr D_i k=k\alpha_i+q\lambda_i,\qquad
\mathscr D_iq=k\beta_i+q\gamma_i,
\qquad
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}.
\tag{2}
$$

The entries of $\alpha_i,\gamma_i$ have binary degree one, those of $\beta_i$ have degree two, and $\lambda_i\in K^*$ has degree zero. All entries may depend on $(a,b)$.

The coefficient of $q$, modulo $S_2K$, in the raw commutator on $k$ is

$$
\mathscr D_i\lambda_j-\mathscr D_j\lambda_i
+\lambda_i\alpha_j-\lambda_j\alpha_i
+\gamma_i\lambda_j-\gamma_j\lambda_i=0.
\tag{3}
$$

The exact degree-three quotient in the closure note makes this a literal identity in $S_1\otimes K^*$, rather than an assertion obtained by discarding a derivative. Splitting its $x,y$ coefficients gives rational matrices $M_i^a,M_i^b$ such that, separately for $c=a,b$,

$$
\boxed{
\partial_{c_i}\lambda_j-\partial_{c_j}\lambda_i
=\lambda_jM_i^c-\lambda_iM_j^c.}
\tag{4}
$$

For fixed $b$, regard the $\lambda_i$ as the coefficient row of a rank-$n$ codistribution on the $a$-space; do the analogous construction with $a$ fixed. Equation (4) is its Frobenius torsion equation. If $i$ is a noncritical coefficient index, then $\lambda_i=0$ identically, and (4) shows that differentiating the entire space $\Lambda$ in that direction stays inside $\Lambda$. The exterior-power embedding $H\mapsto\Lambda^pH$ has injective tangent map. Hence

$$
\boxed{H\text{ depends only on }(a_a,b_a).}
\tag{5}
$$

The same observation removes ineffective critical directions. In the remaining sections, let $V=E_p/\mathbb CD$ be the critical coefficient space and abbreviate the critical components to $a,b\in V$.

## A vanishing Gauss symbol

Put

$$
\mathcal D_H=\ker[V\longrightarrow\Lambda^pH^*]
=\operatorname{Ann}(\Lambda^pH).
$$

The torsion equation gives more than integrability:

$$
\boxed{
d_aH(\xi)=d_bH(\xi)=0
\qquad(\xi\in\mathcal D_H).}
\tag{6}
$$

Here is the pointwise algebraic proof. Lift coefficient directions to the full $E_p$; the direction $D$ already acts trivially, so this does not change the claim. Split $W^*=H\oplus U$ and fix a volume form on $H$. Under this volume identification, the one-$U$ coefficient component dual to

$$
\Lambda^{n-2}H\otimes U
$$

is $\Lambda^2H\otimes U^*$. All components with at least two $U$ factors are denoted by $V_{\ge2}$.

The Gauss derivative of $H$ is a map to $\operatorname{Hom}(H,U)$. Write its $u$-component as a covector $t_u(\xi)\in H^*$. For a basis functional $\lambda_x=\iota_x\mathrm{vol}_H$, its derivative modulo $\Lambda^pH$ is, up to one common sign,

$$
\sum_u u\wedge\iota_{t_u(\xi)}\iota_x\mathrm{vol}_H.
$$

Evaluate (4) on two directions $\xi,\eta\in\mathcal D_H$. Its connection terms vanish, and the one-$U$ component yields

$$
\sum_u\iota_{t_u(\xi)}\eta_u
=\sum_u\iota_{t_u(\eta)}\xi_u
\quad\text{in }H.
\tag{7}
$$

First take $\xi\in V_{\ge2}$. Every $\xi_u$ is zero. Varying arbitrary one-$U$ values of $\eta$ in (7) forces $t_u(\xi)=0$ for every $u$.

It remains to consider the one-$U$ coefficient directions. Write

$$
T_{uv}:\Lambda^2H\longrightarrow H^*
$$

for the $u$-component of the Gauss derivative on the $v$-coefficient component. Equation (7) becomes

$$
\boxed{
\iota_{T_{uv}(\xi)}\eta
=\iota_{T_{vu}(\eta)}\xi
\qquad(\xi,\eta\in\Lambda^2H).}
\tag{8}
$$

Fix a decomposable $\xi$ with two-dimensional support. If the decomposable $\eta$ has disjoint support, the two sides of (8) lie in disjoint two-planes and must both vanish. As $\eta$ ranges over the open set of two-planes disjoint from $\operatorname{supp}\xi$, the covector $T_{uv}(\xi)$ annihilates all those planes. Their union spans $H$, so $T_{uv}(\xi)=0$. Such disjoint planes exist because $n\ge5$. Decomposable bivectors span $\Lambda^2H$, so every $T_{uv}$ is zero. This proves (6) for either coefficient variable.

Thus the actual support is constant in every critical coefficient direction whose restriction to the present support vanishes. This does not say that it is constant in all critical directions.

## The full support family is an order-one congruence

The annihilation equations in (1) turn (6) into an exact description of the remaining family geometry.

For $c\in E_p$ with $c|_H=0$, write

$$
\mathcal L_c:T_H\operatorname{Gr}(n,W^*)
\longrightarrow\Lambda^pH^*
$$

for the derivative of $H\mapsto c|_H$. Let $R_H:V\to\Lambda^pH^*$ be restriction. It is surjective, because $D|_H=0$.

By (6) there are unique maps

$$
T_a,T_b:\Lambda^pH^*
\longrightarrow\operatorname{Hom}(H,W^*/H)
$$

with $d_aH=T_aR_H$ and $d_bH=T_bR_H$. Differentiating the two actual equations $a|_H=b|_H=0$ gives

$$
\boxed{
\begin{aligned}
\mathcal L_aT_a&=-I,&\mathcal L_bT_a&=0,\\
\mathcal L_aT_b&=0,&\mathcal L_bT_b&=-I.
\end{aligned}}
\tag{9}
$$

Differentiating $D|_H=0$ also gives $\mathcal L_DT_a=\mathcal L_DT_b=0$. In particular, $T_a,T_b$ are injective and their images are independent. Therefore the full Gauss map has exact generic rank

$$
\boxed{\operatorname{rank}dH=2n=2p+2.}
\tag{10}
$$

Let $\mathcal B$ be the closure of the support image in $\operatorname{Gr}(n,W^*)$. It is an irreducible $2n$-dimensional variety contained in the zero locus of the section $D|_H$. Consider

$$
\mathcal I_{\mathcal B}
=\{(H,a,b):H\in\mathcal B,\ a|_H=b|_H=0\}.
\tag{11}
$$

It is the total space of a vector bundle of rank $2(\dim V-n)$ over $\mathcal B$, hence is irreducible of dimension $2\dim V$. The closure of the actual graph $(a,b)\mapsto H(a,b)$ lies in (11), has that same dimension, and dominates $\mathcal B$. It therefore equals (11). Its projection to $V^2$ is birational.

**Theorem.** Raw closure and the full beta restrictions force an order-one congruence:

$$
\boxed{
\dim\mathcal B=2p+2,\qquad
\mathcal I_{\mathcal B}\longrightarrow V^2
\text{ is birational}.}
\tag{12}
$$

Equivalently, two generic critical coefficients have exactly one common annihilating $H$ in this support family, and that $H$ is rational in them. The generic fiber of the reverse map to $\mathcal B$ is the linear space $\mathcal D_H^2$.

This is a global condition, stronger than positivity of an incidence dimension. In particular, the necessary family cannot be replaced by the full degenerate-symplectic Grassmannian and excluded by an incorrect dimension count.

## Exclusion of a fixed small containing space

**Theorem.** No actual rational support family as in (1) can be contained in a fixed subspace $J\subset W^*$ of dimension at most $p+3$. The subspace may depend on the fixed actual base, but must be independent of the varying first-layer pair.

If $\dim J\le p+2=n+1$, the parameter space $\operatorname{Gr}(n,J)$ has dimension at most $n$. For each eligible $H$, the independent equations $a|_H=b|_H=0$ have total coefficient codimension $2n$. Thus a generic coefficient pair has no such $H$.

Suppose $\dim J=p+3=n+2$. If $D|_J\ne0$, its zero locus on $\operatorname{Gr}(n,J)$ is proper: a nonzero $p$-form restricts nontrivially to some $n$-plane. That zero locus has dimension at most $2n-1$, so the same coefficient incidence gives no generic $H$.

It remains to treat $D|_J=0$. Let $\mathcal S$ be the rank-$n$ tautological bundle on

$$
G=\operatorname{Gr}(n,n+2),\qquad
\mathcal E=\Lambda^{n-1}\mathcal S^*.
$$

The restrictions of $a,b$ give two independent generic sections of this globally generated rank-$n$ bundle. The universal two-section incidence is a vector bundle over $G$ and is irreducible. Its generic degree over the coefficient-pair space is

$$
\delta_n=\int_G c_n(\mathcal E)^2.
\tag{13}
$$

We now prove uniformly that $\delta_n\ge s^2>1$. The Schubert pairing and Pieri rule used here are the standard Grassmannian intersection formulas; for a primary exposition in the dual two-plane convention, see [Zinger, section 2 and Lemma 2.6](https://www.math.stonybrook.edu/~azinger/mat620/EGnotes.pdf#page=10). The needed coefficient calculation is given explicitly below.

If $x_1,\ldots,x_n$ are the Chern roots of $\mathcal S^*$ and $e_i$ their elementary symmetric functions, then

$$
c_n(\mathcal E)
=\prod_{j=1}^n(e_1-x_j)
=\sum_{i=0}^n(-1)^i e_i e_1^{n-i}.
\tag{14}
$$

Expand (14) in Schur classes $s_\lambda(x)$ for partitions of size $n$ inside the $n$-by-two rectangle. Every such partition has the form

$$
\lambda=(2^r,1^{n-2r},0^r)
$$

and is its own complementary partition. Thus if its coefficient is $c_\lambda$, Schubert duality gives

$$
\delta_n=\sum_\lambda c_\lambda^2.
\tag{15}
$$

Consider the hook $\lambda_0=(2,1^{n-2})$. By the repeated one-box Pieri rule, the coefficient of this hook in $e_i e_1^{n-i}$ is the number of standard tableaux of $\lambda_0/(1^i)$. For $i=0,1$ both numbers are $n-1$, so their signed contributions cancel. For $2\le i\le n-1$, the skew diagram is a vertical chain of $n-1-i$ boxes and one incomparable box; its number of tableaux is $n-i$. For $i=n$ the coefficient is zero. Since $n=2s+1$,

$$
c_{\lambda_0}
=\sum_{i=2}^{n-1}(-1)^i(n-i)=s.
$$

Equations (13)--(15) give

$$
\boxed{\delta_n\ge s^2>1.}
\tag{16}
$$

Global generation makes a generic two-section zero locus regular; the positive top Chern number shows it is nonempty and finite. Hence the irreducible incidence is generically finite of degree greater than one. It has no rational section: a section would give an embedding of its function field into the coefficient function field over that same field, forcing degree one. Extra independent noncritical coefficient variables do not change this obstruction.

This proves the fixed-containing-space theorem. It is conditional on a genuine fixed $J$; no such bound on the support span has been deduced from raw closure.

## A rational moving family satisfying the Gauss constraint

The following construction, supplied by the geometry branch and strengthened here to every $p\ge4$, shows that (6), (12), and the actual annihilation conditions do not force a constant support.

Fix an isotropic subspace

$$
R\subset W^*,\qquad \dim R=p-1.
$$

Choose a fixed subspace $Q'\subset W^*/R$ of dimension $2p+2$, and a fixed three-plane

$$
S\subset Q'\cap(R^\perp/R).
$$

There is room for this choice: $W^*/R$ has dimension $2p+3$, and $R^\perp/R$ has dimension $p+4$. Fix splittings to regard the indicated quotient directions as actual complement directions when writing forms.

Let $\mathcal Y$ be the Schubert family of supports

$$
H=R\oplus T,\qquad
T\in\operatorname{Gr}(2,Q'),\qquad T\cap S\ne0.
\tag{17}
$$

It is irreducible of dimension $2p+2$: generically choose its unique line $u=T\cap S$ in a projective plane, then choose a two-plane containing $u$, giving dimensions $2$ and $2p$. Every $H$ contains the isotropic $p$-plane $R\oplus u$. Its restricted symplectic form therefore has rank at most two. Consequently

$$
\boxed{D|_H=0\qquad(H\in\mathcal Y,\ s\ge2).}
\tag{18}
$$

Fix a basis $r_1,\ldots,r_{p-1}$ of $R$. For a critical $p$-form $a$, write

$$
a_R(v)=a(r_1,\ldots,r_{p-1},v),
$$

and let $a_i$ be its two-form after inserting all the $r_j$ except $r_i$; define $b_R,b_i$ similarly. For a generic pair $(a,b)$, the two one-forms $a_R,b_R$ restrict independently to $S$. Hence

$$
u=S\cap\ker a_R\cap\ker b_R
\tag{19}
$$

is one rationally determined line.

After choosing a nonzero rational representative of $u$, consider the following $2p$ linear equations on $v\in Q'$:

$$
a_R(v)=b_R(v)=0,\qquad
a_i(u,v)=b_i(u,v)=0
\quad(1\le i\le p-1).
\tag{20}
$$

Every one of these covectors kills $u$. For generic coefficients they are independent in the $(2p+1)$-dimensional annihilator of $u$ in $(Q')^*$. To see this without an exterior rank instance, the components $a_R,b_R,a_i,b_i$ have different $R$-degree or different omitted $R$ factor and can be prescribed independently. The first two can have independent restrictions to $S/u$; contraction with a fixed nonzero $u$ sends an arbitrary two-form on $Q'$ onto an arbitrary covector annihilating $u$. The remaining $2p-2$ evaluations can therefore extend the first two to an independent $2p$-tuple.

Their common kernel is exactly a two-plane $T$ containing $u$. Generically $T\cap S=u$. Equations (19)--(20) determine it rationally, and the complete restriction equations are precisely

$$
a|_{R\oplus T}=b|_{R\oplus T}=0.
$$

Thus

$$
\boxed{
\text{two generic critical coefficients have one unique rational }
H\in\mathcal Y
\text{ satisfying }a|_H=b|_H=0.}
\tag{21}
$$

The quotient by $D$ does not obstruct these prescribed evaluations. One has $D_R=0$, and $D_i(u,-)=0$ because $R\oplus u$ is isotropic; equivalently, all the restrictions in (18) already vanish. Hence the construction applies to the actual critical coefficient classes modulo $\mathbb CD$.

Finally, if $\eta|_H=0$, the same support $H$ remains a solution for $(a+t\eta,b)$ and for $(a,b+t\eta)$. Generic uniqueness makes it the same rational branch. Therefore this nonconstant family satisfies

$$
d_aH(\eta)=d_bH(\eta)=0
\qquad(\eta\in\mathcal D_H),
$$

exactly as required by (6). It depends only on the critical coefficients, annihilates $D,a,b$, and yields a full beta space $\Lambda^pH$ with no noncritical dual component.

## The actual remaining gap

Raw closure forces the support to be an order-one congruence of the precise form (12), and a fixed containing space of dimension at most $p+3$ is impossible. The rational Schubert family (17)--(21) shows that this whole set of incidence and first Gauss constraints still permits moving $H$, for every interaction parameter in the present range.

This construction does not supply actual source polynomials $k$, a nonzero actual quadratic class $q$, a flat raw connection realizing every term of (2), or a solution of the Cartan boundary. It is therefore not a surviving pencil or a counterexample to RC. It identifies the missing input: an additional consequence of the full raw connection, its endpoint embedding into the actual source, or the coupled Cartan equation must exclude these larger order-one congruences.

In particular, no coefficient-universal syzygy follows from the support geometry alone. Such a conclusion would require an exact bridge from the actual closed module, beyond the Frobenius and Gauss conditions established here.
