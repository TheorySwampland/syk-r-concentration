# Primitive moment map at the fixed-column hyperplane

Date: 2026-10-25. Author: Lacia research team.

Status: an exact primitive representation of the hyperplane pencil and generic injectivity of its multiplication factor, awaiting independent review. The hyperplane pencil is the pullback of the symplectic Lie-algebra action through one actual multiplication map. That multiplication map is generically injective after removing the forced scalar source. Triviality of the common radical of the pulled-back forms remains unproved.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The tensor argument follows the invariant balancing method of the [corank-two alignment theorem](20261025-corank-two-primitive-alignment.md), with different even coefficient, source, and primitive target representations.

## Actual quotient map

Let

$$
q=2s+3\ge5,\qquad \dim W=2n=6s+6=3q-3,
\qquad D=L^s,
\tag{1}
$$

where $L\in\Lambda^2W$ is symplectic. Write $P^j=\ker(\Lambda:\Lambda^jW\to\Lambda^{j-2}W)$ for primitive forms, with the usual symplectic contraction $\Lambda$. The inverse middle map is

$$
M=(D\wedge-)^{-1}:\Lambda^{2q-3}W\xrightarrow{\sim}\Lambda^qW.
$$

Fix an actual even form $\alpha\in\Lambda^{q-1}W$. Put

$$
B=\Lambda^{q-3}W/\mathbb CD,\qquad
A=\Lambda^{q-1}W/(D\Lambda^2W),\qquad
P=P^{q+1}.
\tag{2}
$$

Lefschetz decomposition gives

$$
\Lambda^{2q-4}W
=D\Lambda^{q-1}W\oplus L^{s-1}P.
\tag{3}
$$

Define the actual multiplication map $C_\alpha:B\to P$ by

$$
\alpha u=Db+L^{s-1}C_\alpha(u),
\qquad b\in\Lambda^{q-1}W.
\tag{4}
$$

The direct sum (3) makes both terms unique. Changing $u$ by a scalar multiple of $D$, or $\alpha$ by a member of $D\Lambda^2W$, does not affect $C_\alpha$. Thus (4) is the specialization of one bilinear tensor $C:A\otimes B\to P$.

**Theorem.** For generic $\alpha$ in its full coefficient space,

$$
\boxed{
C_\alpha:B\hookrightarrow P.
}
\tag{5}
$$

Equivalently, the only $u\in\Lambda^{q-3}W$ satisfying $\alpha u\in D\Lambda^{q-1}W$ is a scalar multiple of $D$. This assertion concerns the multiplication factor (4), not the quadratic secondary pencil itself.

## Primitive coupling

The coefficient and source decompose as

$$
A=\bigoplus_{a=2}^{s+1}L^{s+1-a}P^{2a},
\qquad
B=\bigoplus_{j=1}^{s}L^{s-j}P^{2j}.
\tag{6}
$$

Here $D\Lambda^2W$ removes exactly the primitive degrees zero and two from the coefficient space, and $\mathbb CD$ removes primitive degree zero from the source. The coupling of coefficient index $a$ and source index $j$ to $P^{2s+4}$ is nonzero exactly when

$$
a+j\ge s+2.
\tag{7}
$$

Necessity follows because the primitive degree of a product is at most the sum of the input primitive degrees. To see sufficiency directly, put $h=a+j-s-2$, so $0\le h\le s-1$. Choose a Darboux basis $e_i,f_i$ and take the source primitive $e_1\cdots e_{2j}$. Choose $J\subset\{1,\ldots,2j\}$ of size $h$, and choose $T$ outside those $2j$ pair indices, with $|T|=2a-h$. Such $T$ exists because $a+j\le2s+1$. The coefficient $f_Je_T$ is primitive. Its product with the source has $h$ paired indices and an unpaired primitive factor $\gamma$ of degree $2s+4$.

The powers of $L$ in (6) supply the remaining exponent $s-1-h$. The symplectic complement of $\gamma$ has exactly $s-1$ pair indices. Consequently the full product is a nonzero multiple of $L^{s-1}\gamma$. This proves (7).

Reindex the coefficient by $k=s+2-a$. The support is now precisely $k\le j$, for $1\le k,j\le s$. The dimensions of the coefficient factors strictly decrease with $k$, while the dimensions of the source factors strictly increase with $j$. For a direct uniform check, if $w=6s+6$ then

$$
\frac{\dim P^d}{\dim P^{d-2}}
=\frac{w-2d+2}{w-2d+6}
\frac{(w-d+4)(w-d+3)}{d(d-1)}.
\tag{8}
$$

Both positive factors decrease with $d$ in the range $2\le d\le2s+2$. At the largest degree the ratio is

$$
\frac{2(s+2)^2(4s+7)}{(s+4)(s+1)(2s+1)}>1,
$$

since the numerator minus the denominator is $6s^3+35s^2+75s+52$. This establishes the required strict monotonicity for every $s\ge1$.

## Invariant balancing

Write

$$
a=\dim A=\binom w{q-1}-\binom w2,
\quad
b=\dim B=\binom w{q-3}-1,
\quad
m=\dim P=\binom w{q+1}-\binom w{q-1}.
\tag{9}
$$

The triangular support in (7) allows invariant Hermitian metrics for which the three slot Gram operators of $C$ are

$$
G_B=I_B,\qquad
G_A=\frac ba I_A,\qquad
G_P=\frac bm I_P.
\tag{10}
$$

Here the target is irreducible. To obtain the first two identities, prescribe mass $(b/a)\dim A_k$ on coefficient block $k$ and mass $\dim B_j$ on source block $j$. Strictly decreasing coefficient dimensions and strictly increasing source dimensions imply the strict prefix inequalities

$$
\frac{\sum_{j\le r}\dim B_j}{b}
<\frac rs
<\frac{\sum_{k\le r}\dim A_k}{a}
\qquad(1\le r<s).
$$

They give a positive transport matrix on every supported edge $k\le j$. Entropy minimization relative to the initial nonzero block norms yields multiplicative row and column scalings, hence invariant metric rescalings realizing those masses. Schur's lemma proves (10); for $s=1$ there is a single block and no prefix condition.

The estimates needed below are uniform and stronger than mere positivity:

$$
\boxed{a>3b,\qquad m>6b.}
\tag{11}
$$

Indeed, let $c=\binom w{q-3}$. Since $q\ge5$, one has $\binom w2\le c$, while

$$
\frac{\binom w{q-1}}c
=\frac{2q(2q-1)}{(q-1)(q-2)}>4.
$$

This gives $a>3c>3b$. Similarly,

$$
\frac mc
=\frac{2(2q-1)(3q-2)(q-3)}{(q-1)(q-2)(q+1)}>6.
$$

After subtracting six times the denominator, the numerator becomes

$$
2\bigl(3(q-5)^3+26(q-5)^2+61(q-5)+18\bigr)>0.
$$

Thus

$$
\theta:=\frac ba+\frac bm<\frac12.
\tag{12}
$$

## Generic injectivity

Let $Y\subset B\setminus\{0\}$ be a smooth locally closed rank stratum for the coefficient map $C_u:A\to P$, with rank $r$. Differentiating a local section of its kernel shows that the trilinear tensor vanishes on

$$
T_uY\otimes\ker C_u\otimes\ker C_u^*.
$$

The three orthogonal slot projections therefore have sum at most $2I$ on the tensor. Taking the corresponding Gram traces in (10) yields

$$
\dim Y\le\left(\frac ba+\frac bm\right)r=\theta r.
\tag{13}
$$

For fixed $[u]\in\mathbb P(B)$, the equation $C_\alpha(u)=0$ imposes $r$ independent linear conditions on $\alpha$. The projectivized stratum has dimension at most $\theta r-1$. Its bad coefficient incidence consequently has dimension at most

$$
a-r+\theta r-1<a.
$$

A finite smooth rank stratification and proper projection over $\mathbb P(B)$ show that the bad coefficient locus is proper and closed. This proves (5) on the full coefficient space, including the coefficient summands that act trivially in (4).

## Hyperplane secondary pencil

For $v\in W$, define the contraction $\iota_v=[\Lambda,v\wedge-]$. With the convention $L=\sum_i e_if_i$, one has $\iota_{e_i}=\iota_{f_i^*}$ and $[\iota_v,L\wedge-]=-v\wedge-$. Put

$$
\rho_v=v\wedge\iota_v.
\tag{14}
$$

These are the rank-one symplectic Lie-algebra operators; their linear span is $\mathfrak{sp}(W)$. They preserve the primitive subspace $P$.

If $p\in P^{q+1}$, its vector product decomposes as

$$
vp=p_++\frac Ls\iota_vp,
$$

because $n-(q+1)+1=s$. The primitive degree of $p_+$ is $q+2$, and $L^{s-1}p_+=0$ by its Lefschetz-string length. This also covers $s=1$, where that primitive degree is above the middle and $p_+=0$. It follows that

$$
M(vL^{s-1}p)=\frac1s\iota_vp.
$$

Apply this identity to (4). The divisible term contributes $M(vDb)=vb$, which disappears after another multiplication by $v$. Therefore

$$
\boxed{
vM(v\alpha u)=\frac1s\rho_vC_\alpha(u),
\qquad
(v\alpha)M(v\alpha)u
=\frac1s\alpha\rho_vC_\alpha(u).
}
\tag{15}
$$

The symmetric primitive pairing is

$$
J(p,p')=\operatorname{top}_W(L^{s-1}pp').
\tag{16}
$$

Since $Dp'=0$ for $p'\in P$, equation (4) gives

$$
\operatorname{top}_W(\alpha u p')=J(C_\alpha(u),p').
$$

Thus the exact alternating form induced by the infinity pencil is

$$
\boxed{
\operatorname{top}_W\bigl(u'(v\alpha)M(v\alpha)u\bigr)
=\frac1sJ\bigl(C_\alpha(u'),\rho_vC_\alpha(u)\bigr).
}
\tag{17}
$$

There are no independent coefficient blocks in (17): both copies of $C_\alpha$ use the same actual $\alpha$.

## Common radical

Let $S_\alpha=C_\alpha(B)\subset P$. On the generic-injectivity open of (5), equations (15)–(17) identify the common kernel of the whole hyperplane pencil with

$$
\boxed{
\{p\in S_\alpha:\rho(\mathfrak{sp}(W))p\subseteq S_\alpha^{\perp_J}\}.
}
\tag{18}
$$

Before imposing generic injectivity, the space $\ker C_\alpha$ is always contained in the common kernel. Theorem (5) removes this evident branch after quotienting by $\mathbb CD$. It does not eliminate the possibly nonzero space (18). Injectivity of $C_\alpha$ alone does not make the pulled-back symplectic Lie-algebra forms jointly nondegenerate.

## Full constant kernel

Now let $R=W\oplus\mathbb Cz$, assume $\gamma=\beta+z\alpha$ is balanced, and retain the actual homogeneous matrix

$$
T_h=(\tau\beta-v\alpha)M(\tau\beta-v\alpha).
$$

Suppose a constant $u\in\Lambda^{q-3}W$ satisfies $T_hu=0$ identically in $(\tau,v)$. Set $p=C_\alpha(u)$. The coefficient of $\tau^0$ and (15) give $\alpha\rho_vp=0$. The coefficient of $\tau^1$ gives

$$
\beta M(v\alpha u)+(v\alpha)M(\beta u)=0.
$$

Multiplying this equation by $v$ kills its second term. Moving $v$ past the odd form $\beta$ and using (15) gives $\beta\rho_vp=0$. Therefore

$$
\boxed{
T_hu=0\quad\Longrightarrow\quad
\gamma\,\rho(\mathfrak{sp}(W))p=0
\quad\text{literally in }\Lambda R,
\qquad p=C_\alpha(u).
}
\tag{19}
$$

On the generic-injectivity open of (5), every nonzero reduced constant kernel has $p\ne0$. The balanced and injectivity opens intersect in the full $(\beta,\alpha)$ coefficient space. Thus an actual constant kernel cannot be attributed to a lost multiplication factor: it must satisfy the simultaneous Lie-algebra condition (19). The coefficient of $\tau^2$, namely $\beta M(\beta u)=0$, is an additional condition and is not discarded.

There is an exact linear description of (19) using the balanced inverse. For a constant $p\in P$, one has

$$
\boxed{
\gamma\rho_vp=0\text{ for every }v\in W
\quad\Longleftrightarrow\quad
\text{there is a unique }c\in\Lambda^{q-1}R
\text{ with }\gamma(\iota_vp+vc)=0\text{ for every }v\in W.
}
\tag{20}
$$

Indeed, the left side is equivalent to $v(\gamma\iota_vp)=0$. The expression $\gamma\iota_vp$ has polynomial degree one in the universal vector $v$. Vector-Koszul exactness on $W$, separately in the pure-$W$ and $z$ sectors, writes it uniquely as $vr$ for a constant $r\in\Lambda^{2q-1}R$. These exterior degrees are below the top degree of $W$. Balancedness gives the unique $c$ with $r=\gamma c$, and oddness of $\gamma$ yields $\gamma\iota_vp=-\gamma vc$. This proves the forward implication and uniqueness. Multiplication by $v$ proves the converse.

The relation (20) retains the coefficient $\gamma$ in every primitive equation. It describes a special linear family of actual cycles; ordinary existence of linear cycle families does not rule it out.

## Leading term of a polynomial kernel

The same constraint governs the restriction to infinity of every polynomial kernel. Let $u(\tau,v)$ be a homogeneous polynomial form of coefficient degree $d$ satisfying $T_hu=0$, and write

$$
u(\tau,v)=u_d(v)+\tau u_{d-1}(v)+\cdots+\tau^d u_0,
\qquad p_d(v)=C_\alpha(u_d(v)).
$$

Put $A=\beta M\beta$, $B_v=\beta M(v\alpha)+(v\alpha)M\beta$, and $C_v=(v\alpha)M(v\alpha)$. The first two coefficient equations are

$$
C_vu_d=0,\qquad C_vu_{d-1}-B_vu_d=0,
$$

where $u_{-1}=0$ when $d=0$. Multiplication of the second equation by $v$ kills the $C_v$ term and the second term of $B_v$. Equation (15) therefore proves

$$
\boxed{
\alpha\rho_vp_d(v)=\beta\rho_vp_d(v)=0,
\qquad\gamma\rho_vp_d(v)=0.
}
\tag{21}
$$

For a polynomial $p_d(v)$ this is an identity only for the same vector $v$ in both slots. It does not imply that each value $p_d(v)$ is annihilated by all of $\mathfrak{sp}(W)$. The stronger conclusion (19) uses the constancy of $p$.

The compatibility conditions from the [quadratic infinity kernel](20261025-quadratic-infinity-kernel.md) have a useful exact interpretation in this notation. If $u(\tau,v)$ has coefficient degree one, then $\xi=\tau u$ automatically satisfies the first infinity condition, and the second is

$$
\boxed{
\rho_v C_\alpha(u_1(v))=0.
}
\tag{22}
$$

Indeed, $h_\xi=-M((\tau\beta-v\alpha)u)$ has $v h_\xi(0,v)=vM(v\alpha u_1(v))$, to which (15) applies. Equation (22) is stronger than the necessary cycle condition (21). If $u$ is constant, $\xi=\tau^2u$ satisfies both infinity conditions automatically. Every reduced constant kernel therefore gives a class in the compatible quadratic-kernel quotient, whereas an arbitrary linear kernel need not do so.

## Diagonal coefficient

There is a further exact reduction for compact-real diagonal coefficients. Choose a Darboux basis, write $z_i=e_if_i$, and suppose $\alpha$ is any real linear combination of squarefree monomials of degree $s+1$ in the $z_i$. This includes $\alpha=(\sum_i\lambda_i z_i)^{s+1}$ with real pairwise-distinct $\lambda_i$. No assertion that this specialization belongs to the injectivity open (5) is needed below.

The product group $\prod_i\operatorname{Sp}(\langle e_i,f_i\rangle)$ fixes $L$ and $\alpha$, so it preserves $S_\alpha$. The compact real structure $e_i\mapsto f_i$, $f_i\mapsto-e_i$ fixes every $z_i$ and commutes with $C_\alpha$. On the real locus of the even primitive representation $P$, the invariant symmetric pairing $J$ is definite up to one overall sign. Consequently $J|_{S_\alpha}$ is nondegenerate. If $p\in S_\alpha$ satisfies the common-radical condition (18), every Lie-algebra operator from this product group sends $p$ into both $S_\alpha$ and $S_\alpha^{\perp_J}$, hence kills it. Therefore $p$ is a pair-only polynomial:

$$
p\in\mathbb C[z_1,\ldots,z_n]/(z_i^2),
\qquad \deg_zp=s+2,\qquad \sum_i\partial_i p=0.
$$

Here the derivatives mean squarefree lowering operators, and the last equation is primitiveness. For $i\ne j$, put

$$
\Delta_{ij}p=(\partial_i p-\partial_jp)|_{z_i=z_j=0},
\qquad \alpha_{ij}=\alpha|_{z_i=z_j=0}.
$$

The cross-root operator $e_i\iota_{f_j^*}+e_j\iota_{f_i^*}$ sends $p$ to $e_ie_j\Delta_{ij}p$. The other cross roots give the same difference with the other singleton choices. Hence, for such pair-only $p$, the hyperplane radical condition is exactly

$$
\boxed{
\alpha_{ij}\Delta_{ij}p=0
\quad\text{in the squarefree algebra on the other $n-2$ pairs,
 for every }i\ne j.
}
\tag{23}
$$

Each $\Delta_{ij}p$ is primitive of degree $s+1$ on $n-2=3s+1$ pairs. This follows by expanding $p=p_{00}+z_ip_{10}+z_jp_{01}+z_iz_jp_{11}$: the coefficients of $z_i$ and $z_j$ in $\sum\partial p=0$ give the same lowering derivative for $p_{10}$ and $p_{01}$. Individual maps in (23) cannot be injective on this whole primitive space, since

$$
\boxed{
\binom{3s+1}{s+1}-\binom{3s+1}{s}
=2\binom{3s+1}{s-1}.
}
\tag{24}
$$

The right binomial coefficient is the dimension of the target degree $2s+2$. Thus the coupled difference identities, and the requirement $p\in S_\alpha$, remain essential. No solution of those coupled identities beyond zero has been excluded here.

## Casimir target obstruction

The full condition (19) suggests applying tensor incidence directly to the Lie derivative of the multiplication tensor. The simplest uniformly balanced version has an unavoidable target component. Let

$$
\mathcal A=(\Lambda^qW/D\Lambda^3W)
\oplus(\Lambda^{q-1}W/D\Lambda^2W),
\qquad
\mathcal H=\Lambda^{2q+1}W\oplus\Lambda^{2q}W,
$$

and let $F:\mathcal A\otimes P\to\mathcal H$ be the actual multiplication tensor $(\beta,\alpha)\otimes p\mapsto(\beta p,\alpha p)$. The displayed coefficient quotients act trivially because $Dp=0$. Write $a_* =\dim\mathcal A$ and $h_* =\dim\mathcal H$, so

$$
a_* =\binom wq+\binom w{q-1}-\binom w3-\binom w2,
\qquad h_* =\binom w{q-4}+\binom w{q-3}.
$$

Consider any invariant Hermitian metrics that normalize the source Gram of $F$ to $I_P$ and its coefficient Gram to $(m/a_*)I_{\mathcal A}$. For an orthonormal compact Lie-algebra basis $g_\nu$, define

$$
\mathsf T(a,p)_\nu=c_P^{-1/2}F(a,\rho(g_\nu)p),
\qquad c_P=(q+1)(2q-2)=2q^2-2.
$$

The source and coefficient Gram operators of $\mathsf T$ remain respectively $I_P$ and $(m/a_*)I_{\mathcal A}$. Let $G_{\rm tar}$ be its target Gram operator on $\mathfrak{sp}(W)^*\otimes\mathcal H$. Then

$$
\boxed{
\|G_{\rm tar}\|\ge
L_q:=\frac{m}{a_*c_Ph_*}
\sum_i\dim\mathcal A_i\,(c_P-c_i),
}
\tag{25}
$$

where $\mathcal A_i$ are the primitive irreducible coefficient summands and $c_i$ are their Casimir eigenvalues, normalized by $c(P^r)=r(w+2-r)$.

To prove (25), project the target onto the image of the infinitesimal-action map $\delta_{\mathcal H}:\mathcal H\to\mathfrak{sp}(W)^*\otimes\mathcal H$. On a block $F_{ij}:\mathcal A_i\otimes P\to\mathcal H_j$, equivariance and the Casimir identity give

$$
\delta_{\mathcal H_j}^*\mathsf T_{ij}
=\frac{c_P+c_j-c_i}{2\sqrt{c_P}}F_{ij}.
$$

Every nonzero target block has $c_j>0$: a trivial target would require $\mathcal A_i\cong P^*$, whereas all coefficient primitive degrees are at most $q$. Also $c_P>c_i$. If $w_{ij}$ is the squared Hilbert–Schmidt norm of $F_{ij}$, its contribution to the projected squared norm is

$$
\frac{(c_j+c_P-c_i)^2}{4c_Pc_j}w_{ij}
\ge\frac{c_P-c_i}{c_P}w_{ij}.
$$

The uniformly balanced coefficient Gram gives $\sum_jw_{ij}=(m/a_*)\dim\mathcal A_i$. Dividing the resulting trace lower bound by the target-image dimension, which is at most $h_*$, proves (25).

All constants in that bound are explicit. On the full exterior power $\Lambda^rW$, the mean Casimir eigenvalue is

$$
\overline c_r=\frac{r(w-r)(w+1)}{w-1}.
$$

Indeed, the trace of the square of a traceless infinitesimal operator on $\Lambda^rW$ is $\binom{w-2}{r-1}$ times its trace on $W$; summing over the compact basis gives this formula. Since multiplication by $D$ identifies the removed coefficient representations with $\Lambda^3W$ and $\Lambda^2W$, respectively,

$$
\boxed{
\sum_i\dim\mathcal A_i(c_P-c_i)
=c_Pa_*-
\left[
\binom wq\overline c_q+
\binom w{q-1}\overline c_{q-1}-
\binom w3\overline c_3-
\binom w2\overline c_2
\right].
}
\tag{26}
$$

The adjacent-binomial ratios with $w=3q-3$ now give, uniformly as odd $q\to\infty$,

$$
\boxed{
\frac m{a_*}=1-\frac4q+O(q^{-2}),
\qquad L_q=\frac8q+O(q^{-2}).
}
\tag{27}
$$

For detail, after division by $\binom wq$, the ratios for $a_*,m,h_*$ tend to $3/2,3/2,3/16$. The first two ratios are respectively $3/2+1/(2q)+O(q^{-2})$ and $3/2-11/(2q)+O(q^{-2})$. Moreover $c_P-\overline c_q=5q/3+O(1)$ and $c_P-\overline c_{q-1}=8q/3+O(1)$, so the sum in (26), divided by $\binom wq$, is $3q+O(1)$. The removed polynomial-size terms are exponentially smaller than that binomial coefficient. These exact rational formulas and their expansions require no parameter instance calculation.

Consequently

$$
\frac m{a_*}+\|G_{\rm tar}\|
\ge1+\frac4q+O(q^{-2})>1
$$

for every sufficiently large odd $q$. The three-slot incidence criterion used in (13), applied directly to this uniformly balanced derivative tensor, therefore cannot prove generic injectivity: its required coefficient-plus-target Gram bound is impossible in that range. This is a limitation of the specified balancing and target estimate. It does not rule out another metric, use of the retained target projection as an additional equation, or a different argument for the actual kernel.

## Scope

No generic constant-kernel vanishing, linear-kernel vanishing, compatible quadratic-kernel vanishing, or RC consequence is claimed here. The remaining actual target is the common radical (18) with the additional $\beta$ conditions, or its polynomial version (21) together with (22). The diagonal reduction (23) and the Casimir obstruction (25) retain that distinction.
