# Lower diagonal linear intersection

Date: 2026-10-27. Author: Lacia research team.

Status: generic elimination of excess linear infinity solutions is proved in the parameter range (2) below. In that range the actual infinity space is exactly the forced vector-Koszul family. An exact two-image criterion is also obtained outside the proved range. No conclusion about full degree-one kernels or the remaining low odd singleton types is asserted.

The [unit entry](../ENTRY.md) was read in full. No finite $(q,N)$ instance, enumeration, or numerical rank calculation is used. This continues the actual-image reduction in [diagonal linear infinity intersection](20261027-diagonal-linear-infinity-intersection.md), using the same invariant tensor estimate as [diagonal paired stabilization](20261027-diagonal-paired-stabilization.md).

## Statement

Retain $s\ge1$, $n=3s+3$, $D=L^s$, and a diagonal coefficient $\alpha\in(T_n)_{s+1}$. For an odd singleton set $J$, put

$$
|J|=2a+1\ge3,\qquad
U=[n]\setminus J,\qquad
j=s-a,\qquad m=|U|=s+2j+2.
\tag{1}
$$

Assume $j\ge1$ and

$$
\boxed{s(s+1)\ge2(j+2)^2.}
\tag{2}
$$

There is a nonempty diagonal Zariski open on which the $V_J=\bigotimes_{i\in J}V_i$ multiplicity of the actual linear infinity space is exactly

$$
\boxed{
\mathcal I_{\alpha,J}=\kappa(T_U)_{j-1},
\qquad \kappa(w)(v)=v e_Jw.
}
\tag{3}
$$

Here the equation defining $\mathcal I_\alpha$ remains

$$
(v\alpha)M(v\alpha)u_1(v)=0,
\qquad M=(L^s:E^{2s+3}\to E^{4s+3})^{-1}.
$$

No stronger primitive condition is inserted. The opens for all sets $J$ satisfying (1)–(2) intersect. Thus (3) holds simultaneously in the stated range. The highest type $j=0$ is already zero by the preceding note.

## Two-image criterion

For the moment let $U$ have $m=s+2j+2$ indices, let $L=L_U$, and introduce one extra Boolean variable $z$. Choose

$$
\alpha_0\in(T_U)_{s+1},\qquad
\alpha_1,\alpha_2\in(T_U)_s.
$$

For $\nu=1,2$, let $C_\nu$ be primitive multiplication by $\alpha_0+z\alpha_\nu$ on $(T_{U\cup\{z\}})_j$, modulo $(L+z)^s$. Its primitive target is identified with the common space from the preceding note. Explicitly, primitive forms have the shape $a+zb$ with $b=-\Lambda_Ua$ and $\Lambda_U^2a=0$. Let $S_\nu=\operatorname{im}C_\nu$.

Put

$$
Q_0=\frac{(T_U)_{s+j}}{L^s(T_U)_j},
\qquad
M_U=(L^s:(T_U)_{j+1}\to(T_U)_{s+j+1})^{-1}.
\tag{4}
$$

The inverse exists because these two degrees sum to $m$. Define

$$
\boxed{
\begin{aligned}
\mathcal D_{\alpha_0,\alpha_1,\alpha_2}(x_1,x_2,y)
={}&\bigl[\alpha_1x_1-\alpha_2x_2+\alpha_0y\\
&\quad-sL^{s-1}M_U\bigl(\alpha_0(x_1-x_2)\bigr)\bigr]\in Q_0,
\end{aligned}
}
\tag{5}
$$

with source $(T_U)_j\oplus(T_U)_j\oplus(T_U)_{j-1}$. This is an explicit linear map whose entries are polynomial in the three coefficients; its only inverse is the fixed central Lefschetz inverse.

There is an exact equivalence:

$$
\boxed{
\begin{array}{c}
\mathcal D_{\alpha_0,\alpha_1,\alpha_2}\text{ is injective}
\\[2pt]\Longleftrightarrow\\[2pt]
C_1,C_2\text{ are injective and }
S_1\cap S_2=
\{C_1(zw):w\in(T_U)_{j-1}\}.
\end{array}
}
\tag{6}
$$

The displayed common image is also $\{C_2(zw):w\in(T_U)_{j-1}\}$, since $(\alpha_0+z\alpha_\nu)zw=z\alpha_0w$.

To prove (6), write $F_\nu=x_\nu+zy_\nu$. Equality of the two primitive images is equivalent to

$$
(\alpha_0+z\alpha_1)F_1-(\alpha_0+z\alpha_2)F_2
\in(L+z)^s(T_{U\cup\{z\}})_{j+1}.
$$

Write the companion on the right as $t+zv$. Its constant component gives

$$
t=M_U\bigl(\alpha_0(x_1-x_2)\bigr).
$$

The $z$ component is then precisely

$$
\mathcal D_{\alpha_0,\alpha_1,\alpha_2}
(x_1,x_2,y_1-y_2)=0.
\tag{7}
$$

If (5) is injective, (7) forces $x_1=x_2=0$ and $y_1=y_2$, giving exactly the common image in (6). Taking $F_2=0$ or $F_1=0$ also proves injection of both $C_\nu$. Conversely, every kernel vector of (5) can be represented by $F_1=x_1+zy$ and $F_2=x_2$. The right side of (6), followed by injection of both $C_\nu$, makes both constant components and their $z$-coefficient difference zero. Thus (5) is injective.

## Three-coefficient multiplication

The correction in (5) can be handled by a deformation once the following simpler map is injective:

$$
\boxed{
(x_1,x_2,y)\longmapsto
[\eta_1x_1-\eta_2x_2+\eta_0y]\in Q_0,
}
\tag{8}
$$

where $\eta_1,\eta_2\in(T_U)_s$ and $\eta_0\in(T_U)_{s+1}$. We now prove generic injection of (8) under (2).

Let $P=\mathcal P_{j+2}\subset(T_U)_{j+2}$ be the irreducible Boolean harmonic space, and set

$$
b=\binom mj,\qquad
k=\binom m{j-1},\qquad
c=\dim P=\binom m{j+2}-\binom m{j+1}.
\tag{9}
$$

Condition (2) implies $s\ge j+3$. Restrict the coefficients to the actual Lefschetz subspaces

$$
\eta_1=L^{s-j-2}h_1,\qquad
\eta_2=L^{s-j-2}h_2,\qquad
\eta_0=L^{s-j-1}h_0,
\qquad h_0,h_1,h_2\in P.
\tag{10}
$$

These are injective Lefschetz images: the primitive string of $P$ has length $m-2(j+2)=s-2$, and all displayed powers lie between zero and $s-2$ because $j\ge1$.

Pair (8) only with $p\in P$. This is a legitimate target test since $L^sp=0$. The actual trilinear tensor is

$$
\operatorname{top}_{T_U}
\left(
L^{s-j-2}(h_1x_1-h_2x_2)p
+L^{s-j-1}h_0yp
\right).
\tag{11}
$$

Its coefficient space is $P\oplus P\oplus P$, its source is $(T_U)_j\oplus(T_U)_j\oplus(T_U)_{j-1}$, and its tested target is $P^*$.

Every harmonic summand of each source copy couples nontrivially in (11). For a summand $L^{d-e}\mathcal P_e$, where $d=j$ or $j-1$, the test reduces to

$$
\operatorname{top}_{T_U}(L^{s-2-e}hgp),
\qquad h,p\in\mathcal P_{j+2},\quad g\in\mathcal P_e.
$$

The two-variable and three-variable harmonic block construction from the [singleton theorem](20261027-diagonal-singleton-primitive-injection.md#nonzero-coupling) makes this nonzero. It uses $2(j+2)+e$ variables, at most $m$ because $e\le j\le s-2$; the remaining variables are supplied by $L^{s-2-e}$. This proves activity of every source summand uniformly, including odd $e$.

## Gram estimate

The Boolean source decomposition into symmetric-group harmonics is multiplicity-free within each of its three copies. Use invariant Hermitian metrics and rescale each positive source Gram block to the identity. Different source copies have no cross Gram entries, because they couple to different coefficient copies. Irreducibility of $P$ and the total trace then give

$$
\boxed{
G_{\rm source}=I,
\quad
G_{\rm coefficient}
=\operatorname{diag}\left(\frac bc I_P,\frac bc I_P,\frac kc I_P\right),
\quad
G_{\rm target}=\frac{2b+k}{c}I_P.
}
\tag{12}
$$

Let $Y$ be a smooth conic source stratum on which its coefficient-to-target map has rank $r$. Differentiating a local coefficient-kernel section makes the tensor vanish on the product of the tangent space, coefficient kernel, and target left kernel. The three commuting slot projections, exactly as in the cited incidence arguments, give

$$
\dim Y
\le\frac bc r+\frac{2b+k}{c}r
=\frac{3b+k}{c}r.
\tag{13}
$$

Here $k\le b$, so $b/c$ is the largest coefficient Gram eigenvalue. In more detail, the source projection has squared tensor norm $\dim Y$ by (12). The complementary coefficient projection has rank $r$ and contributes at most $rb/c$; the complementary target projection contributes $r(2b+k)/c$. Their sum bounds the source projection because the triple kernel projection is zero.

The required threshold has a simple exact form. Adjacent binomial ratios give

$$
\frac cb=\frac{(s-1)(s+j+2)}{(j+1)(j+2)},
\qquad
\frac kb=\frac{j}{s+j+3},
$$

and hence

$$
\boxed{
\frac cb-3-\frac kb
=\frac{(s+2j+3)\bigl(s(s+1)-2(j+2)^2\bigr)}
{(j+1)(j+2)(s+j+3)}.
}
\tag{14}
$$

Therefore (2) is exactly $c\ge3b+k$. Under this condition, the projectivization of a rank-$r$ source stratum has dimension at most $r-1$ by (13). Vanishing at a fixed nonzero source imposes $r$ independent linear coefficient conditions. Its incidence therefore has dimension at most $3c-1$, strictly less than the coefficient-space dimension $3c$. A finite smooth rank stratification and proper projection over the projective source prove generic injection of the tested map (11), and consequently of (8). Equality in (2) is sufficient because projectivization supplies the strict dimension drop.

## Deformation to the actual intersection

Choose one real triple $(\eta_0,\eta_1,\eta_2)$ for which (8) is injective, and set

$$
\alpha_0=t\eta_0,\qquad \alpha_1=\eta_1,\qquad\alpha_2=\eta_2.
$$

For $t\ne0$, rescale the third source variable by $y'=ty$. The map (5) becomes

$$
(x_1,x_2,y')\longmapsto
\left[
\eta_1x_1-\eta_2x_2+\eta_0y'
-tsL^{s-1}M_U\bigl(\eta_0(x_1-x_2)\bigr)
\right].
\tag{15}
$$

At $t=0$, this is the injective map (8). A nonzero maximal minor stays nonzero for some real $t\ne0$, and in fact on a nonempty open set of such $t$. The source rescaling is invertible there. Thus the actual map (5) is injective for one real coefficient triple, proving a nonempty rank open. Equivalence (6) gives

$$
S_1\cap S_2=K_{\alpha,U}
\tag{16}
$$

for this same coefficient data. The deformation does not replace the two actual images by independently chosen subspaces.

## Return to the full diagonal coefficient

Fix $J$ as in (1)–(2), and choose two distinct indices $i_1,i_2\in J$. The actual diagonal coefficient has independent blocks

$$
\alpha|_{U\cup\{i_\nu\}}
=\alpha_0+z_{i_\nu}\alpha_\nu,
\qquad \nu=1,2.
$$

Restriction from the full diagonal coefficient space to these three blocks is surjective. Terms involving other indices of $J$, or both $i_1$ and $i_2$, vanish on the corresponding source singleton sectors. Thus (15) supplies a nonempty rank-open condition on the original $\alpha$ space under which the two actual images have exactly their forced intersection.

Intersect this open with the nonzero-singleton injection open. All other images $S_i$, $i\in J$, contain $K_{\alpha,U}$. Equation (16) therefore gives

$$
\bigcap_{i\in J}S_i=K_{\alpha,U}.
$$

The actual raw-infinity quotient injection proved in the [preceding note](20261027-diagonal-linear-infinity-intersection.md#intersection-bound) now makes its quotient by the vector-Koszul family zero. Since that forced family always satisfies the actual infinity equation, this proves (3).

The finitely many resulting rank opens intersect in the irreducible diagonal coefficient space and have real points. The raw-symbol rank conclusion is polynomial in the actual coefficient, so it also holds on a nonempty complex Zariski open.

## Remaining range

Together with the previous highest-type elimination, every odd singleton type with $j=0$ or with $j\ge1$ satisfying (2) has no excess actual linear infinity solution. For $j=0$ the entire type vanishes; for the range proved here its multiplicity is exactly $\binom{s+2j+2}{j-1}$, supplied by $u_1(v)=vw$.

The same exact criterion (5)–(6) applies when (2) fails. In that range this Gram estimate has coefficient larger than one and does not prove its injectivity. The criterion retains both primitive target levels through $Q_0$, whereas the successful proof used only the degree-$(j+2)$ primitive test. This leaves a concrete additional target component available for further work, without asserting that it closes the remaining gap.

The exceptional type $|J|=1$ and the lower types outside (2) remain open. Full linear-kernel elimination must also use the mixed and $\tau^2$ coefficients of the actual pencil on the surviving vector-Koszul family.
