# Minimum dual-rank locus

Date: 2026-10-25. Author: Lacia research team. Status: an actual minimum-rank stratum theorem, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The [dual Gram highest-weight rank](dual-gram-highest-weight-rank.md) gives the sharp lower bound $\binom{q+5}{4}$ for the actual dual Gram rank. This note determines the entire stratum where equality holds. The proof computes the tangent space at an isotropic decomposable source, using actual exterior products and the Lefschetz projection, and then uses equivariance to obtain a global conclusion.

## Statement

Let $q=2p+5\ge11$ be odd, put $k=2p=q-5$, and let $U$ be symplectic with

$$
\dim U=3k+10=3q-5,
\qquad L\in\Lambda^2U.
\tag{1}
$$

Use the actual source, coefficient, and primitive spaces

$$
\mathcal A=\Lambda^kU/\mathbb CL^p,
\qquad
\mathcal C=\Lambda^{k+4}U,
\qquad
\mathcal P=P_U^{k+6}.
\tag{2}
$$

For $a\in\mathcal A$, define

$$
L^{p-1}T_a(\delta)=\Pi_{L^{p-1}\mathcal P}(a\delta),
\qquad
Q(z,z')=\int_U L^{p-1}zz',
\qquad
D_a=T_a^*QT_a.
\tag{3}
$$

Let

$$
r_0=\binom{k+10}{4}=\binom{q+5}{4},
\qquad
\mathcal Z=\{[a]\in\mathbb P\mathcal A:\operatorname{rank}D_a\le r_0\}.
\tag{4}
$$

**Theorem.** The projective minimum-rank locus is exactly the isotropic Grassmannian in its Plücker embedding:

$$
\boxed{\mathcal Z=\operatorname{IG}(k,U).}
\tag{5}
$$

In particular, a nonzero source attains rank $r_0$ if and only if its class is represented by a decomposable $k$-vector spanning an isotropic subspace. The rank-minor scheme in (4) is smooth and reduced along this projective locus, and

$$
\boxed{
\dim\mathcal Z
=\frac32 k(k+7)
=\frac32(q-5)(q+2).
}
\tag{6}
$$

The dimension in (6) is the dimension of the whole actual minimum-rank source stratum. No statement for higher dual-rank strata follows solely from this theorem.

## Tangent equation

Choose an isotropic $k$-plane $E$, its paired isotropic complement $F$, and a symplectic complement $V$:

$$
U=E\oplus F\oplus V,
\qquad
E=\langle e_1,\ldots,e_k\rangle,
\qquad
F=\langle f_1,\ldots,f_k\rangle,
\qquad
\dim V=k+10.
\tag{7}
$$

Write $L=\sum_i e_if_i+L_V$ and put $a_0=e_1\cdots e_k$. The exact highest-weight calculation gives a nondegenerate restriction of $D_{a_0}$ to

$$
\mathcal C_0=f_1\cdots f_k\,\Lambda^4V.
\tag{8}
$$

All other torus weight spaces lie in its radical. Thus its kernel $K$ is exactly the sum of the coefficient weight spaces complementary to (8).

For a source variation $b\in\Lambda^kU$, the first variation of the matrix is

$$
B_b(\delta,\delta')
=Q(T_{a_0}\delta,T_b\delta')
+Q(T_b\delta,T_{a_0}\delta').
\tag{9}
$$

The full-source tangent space to the rank-minor locus at $a_0$ is therefore

$$
\mathcal T
=\{b:B_b|_{K\times K}=0\}.
\tag{10}
$$

Indeed, after making the rank-$r_0$ block of $D_{a_0}$ the identity, the first derivatives of the $(r_0+1)$-minors are exactly the entries of the $K\times K$ block in (9). This also proves (10) for the scheme tangent space. The line $\mathbb CL^p$ belongs to $\mathcal T$, because its projected coefficient multiplication is identically zero.

The stabilizer of the line $\mathbb Ca_0$ preserves $\mathcal T$. In particular, $\mathcal T$ is stable under the pairwise diagonal torus, the Levi group $\operatorname{GL}(E)\times\operatorname{Sp}(V)$, and the unipotent radical of that stabilizer.

## A coefficient slice

For a nonempty subset $I\subseteq\{1,\ldots,k\}$, let $\ell=|I|$ and consider the actual coefficient slice

$$
\mathcal C_I=f_{I^c}\,\Lambda^{\ell+4}V.
\tag{11}
$$

Every vector in (11) lies in $K$, since at least one $f_i$ is missing. Its product with $a_0$ has the form

$$
a_0f_{I^c}\theta
=\pm e_I L_H^{k-\ell}\theta,
\tag{12}
$$

where $H=\langle e_i,f_i:i\notin I\rangle$ and the omitted scalar is nonzero. Weight considerations identify the projected output with $e_I$ times the corresponding Lefschetz component on $H\oplus V$.

Write $\theta=L_V^j\theta_0$, with $\theta_0\in P_V^{\ell+4-2j}$. The two Lefschetz string lengths and the required coupling level are

$$
A=k-\ell,
\qquad
B=p+1-\ell+2j,
\qquad
m=p+1-\ell+j.
\tag{13}
$$

The allowed source decomposition has $j\ge\max(0,\ell-p-1)$, so $m\ge0$. The target string occurs precisely when $m\le\min(A,B)$, which here is equivalent to

$$
j\le p-1.
\tag{14}
$$

The component is nonzero whenever (14) holds. To see this directly, represent the tensor product by $x^iy^h\theta_0$, with $x=L_H$ and $y=L_V$. The primitive generator at level $m$ has a nonzero $x^m\theta_0$ coefficient by the contraction recurrence used in the highest-weight rank note. Hence $x^A\theta_0$ has nonzero projection to its $L^{A-m}$ component. Multiplication by $L^j$ gives $x^Ay^j\theta_0$, and the selected component reaches exponent

$$
A-m+j=p-1,
$$

the top of its string. The map is injective on each surviving irreducible $\operatorname{Sp}(V)$ summand. Distinct summands have independent images.

Two consequences will be used:

$$
\begin{aligned}
&T_{a_0}:f_{I^c}\Lambda^5V\longrightarrow\mathcal P
&&\text{is injective if }|I|=1;\\
&T_{a_0}:f_{I^c}\Lambda^sV\longrightarrow\mathcal P
&&\text{is injective if }|I|=s-4,\quad5\le s\le k-1;\\
&\ker\bigl(T_{a_0}:f_{I^c}\Lambda^kV\to\mathcal P\bigr)
&&=f_{I^c}\mathbb CL_V^p
\quad\text{if }|I|=k-4.
\end{aligned}
\tag{15}
$$

These statements use $p\ge3$ and only the inequality (14).

## Removing the coefficient (F)-part

Let $\pi_F:\Lambda^kU\to\Lambda^k(E\oplus V)$ discard every term containing an $f_i$. We claim

$$
\boxed{
\pi_F(\mathcal T)
\subseteq
\Lambda^kE
\oplus(\Lambda^{k-1}E\otimes V)
\oplus\mathbb CL_V^p.
}
\tag{16}
$$

Because $\mathcal T$ is stable under the pairwise torus, it is enough to consider a single torus weight. Suppose its $F$-free source part is

$$
e_{S^c}\beta,
\qquad
|S|=s,
\qquad
\beta\in\Lambda^sV.
\tag{17}
$$

For $2\le s\le4$, choose $I\subset S$ of size one and let $u\in\Lambda^{5-s}V$. For $5\le s\le k$, choose $I\subset S$ of size $s-4$ and put $u=1$. In either case $I$ and $S\setminus I$ are nonempty. Define two actual coefficient directions by

$$
\delta=f_{I^c}J(\beta u),
\qquad
\delta'=f_1\cdots f_k\,e_{S\setminus I}u,
\tag{18}
$$

where $J$ is the compact symplectic antilinear structure, and the degrees in (18) are $k+4$.

Both directions lie in $K$. Moreover $T_{a_0}\delta'=0$, since $\delta'$ contains an $e_i$. The product $b\delta'$ kills every $F$-containing term of $b$, because $\delta'$ contains all $f_i$. The chosen torus weight leaves precisely (17) in its $F$-free part. Up to a fixed nonzero real sign,

$$
b\delta'=J(a_0\delta).
\tag{19}
$$

The projection commutes with $J$. Since $Q(z,Jz)$ is definite on the primitive space after one common sign normalization, (9), (10), and (19) imply

$$
T_{a_0}\delta=0.
\tag{20}
$$

For $2\le s\le4$, (15) makes (20) equivalent to $\beta u=0$ for every $u\in\Lambda^{5-s}V$. Exterior multiplication by all such $u$ has zero joint kernel, so $\beta=0$. For $5\le s\le k-1$, (15) immediately gives $\beta=0$. For $s=k$, it gives $\beta\in\mathbb CL_V^p$. This proves (16).

The use of $J$ in choosing the test coefficient is only a nonvanishing argument. Equation (10) holds for every complex coefficient direction, so directions chosen in this way are permitted. No reality restriction is imposed on the source or the actual coefficient family.

## Parabolic substitution

We next upgrade (16) to

$$
\boxed{
\mathcal T\subseteq
T_{a_0}\widehat{\operatorname{Gr}}(k,U)
+\mathbb CL^p.
}
\tag{21}
$$

Here the hat denotes the affine Plücker cone. For arbitrary vectors $w_i\in V$, the symplectic stabilizer of $E$ contains a unipotent transformation $g_w$ satisfying

$$
g_w(e_i)=e_i,
\qquad
g_w(f_i)=f_i+w_i\pmod E,
\qquad
g_w(v)=v\pmod E.
\tag{22}
$$

The necessary $E$-valued corrections are obtained by preserving the symplectic pairing; they do not affect any smallest-$E$-degree calculation below. After taking the $F$-free projection, the action on that smallest degree is exactly the graph substitution

$$
\phi_w:f_i\longmapsto w_i,
\qquad v\longmapsto v.
\tag{23}
$$

Write the $E$-degree-zero part of $b\in\mathcal T$ as

$$
b_0=\sum_I f_I\beta_I,
\qquad
\beta_I\in\Lambda^{k-|I|}V.
\tag{24}
$$

Equations (16), (22), and invariance of $\mathcal T$ imply $\phi_w(b_0)\in\mathbb CL_V^p$ for every $w$. Taking the coefficient multilinear in the independently scaled variables $w_i$, $i\in I$, gives

$$
w_I\beta_I\in\mathbb CL_V^p
\qquad\text{for every choice of the }w_i.
\tag{25}
$$

If $I\ne\varnothing$, the left side has a linear factor $w_i$. The form $L_V^p$ has no nonzero linear factor: for $w\ne0$, extend $w$ to a Darboux pair, and then $wL_V^p=wL_{V'}^p\ne0$, because the remaining symplectic rank is $p+4$. Thus the multiple in (25) must vanish. Arbitrary exterior multiplication detects every nonzero $\beta_I$, since its degree plus $|I|$ is $k<\dim V$. Hence $\beta_I=0$ for every nonempty $I$, and

$$
b_0=cL_V^p.
\tag{26}
$$

Subtract $cL^p$, which belongs to $\mathcal T$ and has exactly (26) as its $E$-degree-zero part. If the remaining source has smallest $E$-degree $j\le k-2$, (16) and (23) say that all graph substitutions of its $E$-degree-$j$ part vanish. Their joint kernel is zero: expand that part by its $F$-index as in (24), extract each independent multilinear coefficient in the $w_i$, and use arbitrary wedge multiplication on $V$. This contradicts the choice of its smallest nonzero degree.

The remaining source therefore has $E$-degree at least $k-1$. Equivalently,

$$
b-cL^p\in
\Lambda^kE\oplus\bigl(\Lambda^{k-1}E\otimes(F\oplus V)\bigr)
=T_{a_0}\widehat{\operatorname{Gr}}(k,U).
\tag{27}
$$

This proves (21). In particular, variations into lower primitive summands have not been left as possible tangent directions.

## The remaining normal direction

The tangent to the ordinary Grassmannian decomposes under the Levi group into the scalar direction, the $E$-to-$V$ variation, and the $E$-to-$F$ variation. Identifying $F=E^*$, the latter is

$$
\det E\otimes(E^*\otimes E^*)
=\det E\otimes\bigl(\operatorname{Sym}^2E^*\oplus\Lambda^2E^*\bigr).
\tag{28}
$$

The symmetric summand is tangent to the isotropic Grassmannian. The alternating summand is its single irreducible normal module inside the ordinary Grassmannian tangent. The isotropic tangent and $\mathbb CL^p$ already lie in $\mathcal T$. Consequently it suffices to exclude one vector with nonzero alternating component.

Put $e_R=e_3\cdots e_k$, $f_R=f_3\cdots f_k$, and

$$
b_1=e_1f_1e_R,
\qquad
b_2=e_2f_2e_R.
\tag{29}
$$

The combination $b_1-b_2$ is an actual infinitesimal symplectic orbit direction. Choose any nonzero $\theta\in\Lambda^5V$ and take

$$
\delta=f_1f_R\theta,
\qquad
\delta'=f_2f_RJ\theta.
\tag{30}
$$

These two directions lie in $K$, and $b_1\delta=0$. Directly ordering the even blocks gives

$$
b_1\delta'=-J(a_0\delta).
\tag{31}
$$

The first line of (15) shows $z=T_{a_0}\delta\ne0$. Therefore

$$
B_{b_1}(\delta,\delta')
=-Q(z,Jz)\ne0.
\tag{32}
$$

Thus $b_1\notin\mathcal T$. Since $b_1-b_2\in\mathcal T$, the alternating representative $b_1+b_2$ is also excluded. Irreducibility in (28), together with (21), proves the exact full-source tangent identity

$$
\boxed{
\mathcal T
=T_{a_0}\widehat{\operatorname{IG}}(k,U)
\oplus\mathbb CL^p.
}
\tag{33}
$$

After passing to the source quotient and projectivizing, the tangent dimension is precisely (6).

## Global minimum stratum

The minimum-rank theorem gives $\operatorname{rank}D_a\ge r_0$ for every nonzero source. Its exact highest-weight formula shows strict inequality at every highest-weight source $L^{p-t}e_1\cdots e_{2t}$ with $t<p$; only the isotropic decomposable highest-weight line $[a_0]$ attains $r_0$.

The projective rank locus $\mathcal Z$ is closed and symplectic-group invariant. The connected group preserves every irreducible component. The projective orbit-closure argument from the highest-weight note supplies a highest-weight point in every nonempty component. By the preceding strict inequality, every component therefore contains $[a_0]$.

On the other hand, $\operatorname{IG}(k,U)\subseteq\mathcal Z$, and (33) says that their tangent dimensions at $[a_0]$ agree. The local rank-minor scheme has dimension at least that of this Grassmannian and tangent dimension equal to it, so its local ring is regular. It has a unique component through $[a_0]$, namely the isotropic Grassmannian. Every component of $\mathcal Z$ contains that point, so there can be no other component.

Transitivity on the isotropic Grassmannian gives the same regularity at every point. This proves the set-theoretic classification (5) and the smooth, reduced projective scheme statement. The usual isotropic Grassmannian dimension formula, or the explicit tangent count

$$
k\dim V+\frac{k(k+1)}2
=\frac32k(k+7),
\tag{34}
$$

gives (6).

## Consequence and limit

For a fixed nonzero source, the actual critical equation is

$$
D_a\delta=0
\quad\Longleftrightarrow\quad
aT_a\delta=0.
\tag{35}
$$

On the entire minimum-rank source stratum, it imposes exactly $r_0$ independent linear conditions on the actual even coefficient. The coefficient image of its incidence therefore has codimension at least

$$
\binom{q+5}{4}-\frac32(q-5)(q+2)>0.
\tag{36}
$$

Thus generic actual even coefficients have no critical source of minimum dual rank. This is an incidence conclusion for the actual exterior tensor, not a consequence of a model matrix family.

The presently relevant high-corank argument can involve source dual ranks far above $r_0$, up to a threshold comparable to $\dim\mathcal A$. The classification (5) does not cover that range. A quantitative theorem for those higher source-rank strata remains the central missing step for the full source-factor exclusion.
