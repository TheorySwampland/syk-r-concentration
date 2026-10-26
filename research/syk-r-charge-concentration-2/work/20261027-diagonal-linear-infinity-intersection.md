# Diagonal linear infinity intersection

Date: 2026-10-27. Author: Lacia research team.

Status: the local representation reduction, the actual-image intersection bound, and generic elimination of the highest odd singleton type are proved uniformly below. The remaining lower types are not classified. The argument concerns the actual infinity equation and does not replace it by the stronger primitive compatibility condition.

The [unit entry](../ENTRY.md) was read in full. No finite $(q,N)$ instance, enumeration, or numerical rank calculation is used. This continues the [diagonal singleton injection theorem](20261027-diagonal-singleton-primitive-injection.md), without reproving constant-kernel vanishing.

## Actual equation

Let $s\ge1$, $q=2s+3$, $n=3s+3$, and

$$
W=\bigoplus_{i=1}^n V_i,\qquad
V_i=\langle e_i,f_i\rangle,\qquad
z_i=e_if_i,\quad L=\sum_i z_i,\quad D=L^s.
$$

Write $E^r=\Lambda^rW$ and $B=E^{2s}/\mathbb CD$. Let $\alpha\in(T_n)_{s+1}$ be diagonal, and retain the actual primitive factor

$$
C_\alpha:B\longrightarrow P_L^{2s+4},\qquad
\alpha u=Db+L^{s-1}C_\alpha(u).
$$

For a linear leading term $u_1:W\to B$, put $p(v)=C_\alpha(u_1(v))$. The space studied here is

$$
\boxed{
\mathcal I_\alpha=
\{u_1:(v\alpha)M(v\alpha)u_1(v)=0\text{ for every }v\},
\qquad
M=(D:E^{2s+3}\to E^{4s+3})^{-1}.
}
\tag{1}
$$

The [moment-map identity](20261025-fixed-column-primitive-moment-map.md#hyperplane-secondary-pencil) makes (1) equivalent to

$$
\alpha\rho_vp(v)=0,
\qquad
\rho_v=v\wedge\iota_v.
\tag{2}
$$

It is also equivalent to $\rho_vp(v)\in S_\alpha^{\perp_J}$, where $S_\alpha=C_\alpha(B)$ and $J$ is the primitive pairing. The stronger equation $\rho_vp(v)=0$, classified in the [linear primitive symbol note](20261025-fixed-column-linear-primitive-symbol.md), is not assumed. In particular, its socle sequence cannot be applied to (1) without an additional argument.

In the structural reductions below, take $\alpha$ real and in the nonempty diagonal open on which $C_\alpha$ is injective on every nonzero singleton sector. The compact real structure fixes $S_\alpha$, and the primitive pairing gives a definite Hermitian form on it, up to a fixed common sign. Orthogonality to $S_\alpha$ for $J$ is therefore equivalent to Hermitian orthogonality to that subspace. These are the same reality and nondegeneracy facts used in the diagonal singleton theorem.

## One-pair test

Let $G=\prod_i\operatorname{SL}(V_i)$. All maps above are $G$-equivariant. For $v\in V_i$, the operator $\rho_v$ belongs to $\mathfrak{sl}(V_i)$ and preserves $S_\alpha$. Thus (2), restricted to this pair, implies the stronger local conclusion

$$
\rho_vC_\alpha(u_1(v))=0\qquad(v\in V_i).
\tag{3}
$$

On a source singleton sector containing $i$, the $V_i$ factor is its standard representation. The kernel of $\rho_v$ on that factor is the line $\mathbb Cv$. A linear map $F:V_i\to V_i\otimes H$ satisfies $\rho_vF(v)=0$ for all $v$ exactly when $F(v)=v\otimes h$ for one $h\in H$. For instance, the quadratic polynomial $\omega(v,F(v))$ kills the traceless part of the endomorphism in each coefficient of $H$.

Injection of $C_\alpha$ on that nonzero singleton sector transfers the conclusion to $u_1$. In the decomposition

$$
V_i^*\otimes V_i\simeq\mathbb C\oplus\operatorname{Sym}^2V_i,
$$

the second summand is therefore absent from $\mathcal I_\alpha$. When the source has no singleton at $i$, it is trivial under $\operatorname{SL}(V_i)$ and the local test is zero.

Consequently every surviving irreducible $G$-type is

$$
\boxed{
V_J:=\bigotimes_{i\in J}V_i,
\qquad |J|\text{ odd}.
}
\tag{4}
$$

There is no factor $\operatorname{Sym}^2V_i$ in such a type. This is a consequence of the actual equation (1), not of global primitive compatibility.

## Multiplicity space

Fix an odd set $J$, write

$$
|J|=2a+1,\qquad U=[n]\setminus J,\qquad
j=s-a,\qquad m=|U|=s+2j+2.
\tag{5}
$$

For $0\le a\le s$, the source left after all one-pair tests has $V_J$-multiplicity space

$$
\boxed{
\mathcal H_J=
\left(\bigoplus_{i\in J}(T_{U\cup\{i\}})_j\right)
\oplus
\left(\bigoplus_{i\in U}(T_{U\setminus\{i\}})_{j-1}\right).
}
\tag{6}
$$

A negative degree means zero. For $|J|=1$, remove additionally the one-dimensional contribution from the reduced scalar source $\mathbb CD$. Thus the multiplicity dimension is

$$
|J|\binom{m+1}{j}+m\binom{m-1}{j-1}
-\mathbf1_{|J|=1}.
\tag{7}
$$

One way to see (6) is to choose the highest tensor $h=e_J$. For an inside variable $v_i$, $i\in J$, the corresponding linear family is

$$
u_i(v_i)=\iota_{v_i}h\,F_i,
\qquad F_i\in(T_{U\cup\{i\}})_j.
\tag{8}
$$

Its source singleton set is $J\setminus\{i\}$. For an outside variable $v_i$, $i\in U$, the scalar summand surviving the one-pair test has the form

$$
u_i(v_i)=v_i h\,G_i,
\qquad G_i\in(T_{U\setminus\{i\}})_{j-1}.
\tag{9}
$$

Its source singleton set is $J\cup\{i\}$. The full $G$-type is obtained by translating the highest tensor. Formula (6) only describes the local-test space; the mixed cubic coefficients of (1) remain to be imposed.

The forced vector-Koszul family $u_1(v)=vw$, $w\in E^{2s-1}$, has multiplicity $(T_U)_{j-1}$ in this type. If $w=h\,w_0$, its inside components are $F_i=z_iw_0$, while its outside components are the restrictions $G_i=w_0|_{z_i=0}$. This family satisfies even the stronger primitive compatibility equation.

## Common primitive space

Assume from now on that $|J|\ge3$. All source singleton sectors in (8)–(9) are then nonzero, so the established diagonal injection applies to every one of them.

For $i\in J$, the primitive image of (8) is

$$
C_\alpha(u_i(v_i))
=\iota_{v_i}h\,P_i^{(i)},
\qquad
P_i^{(i)}\in\ker\Lambda_{U\cup\{i\}}\cap(T_{U\cup\{i\}})_{j+2}.
\tag{10}
$$

Write $P_i^{(i)}=a_i+z_i b_i$. Primitivity says

$$
b_i=-\Lambda_Ua_i,\qquad \Lambda_U^2a_i=0.
$$

Hence every inside primitive space is canonically identified, by renaming its extra pair, with

$$
\boxed{
\mathcal P_U=\ker\bigl[\Lambda_U^2:(T_U)_{j+2}\to(T_U)_j\bigr].
}
\tag{11}
$$

The Hermitian metric is the one induced by $a\mapsto a+z_*b$, $b=-\Lambda_Ua$, in the primitive space with one extra pair. These identifications are isometries, since pair permutations preserve the compact metric.

Let

$$
C_i:(T_{U\cup\{i\}})_j\longrightarrow\mathcal P_U,
\qquad S_i=\operatorname{im}C_i
\tag{12}
$$

denote the actual multiplication map in (10), followed by this identification. Each $C_i$ is injective on the stated diagonal open. The subspaces $S_i$ depend on the same $\alpha$.

## Equality from the mixed cube

The actual infinity equation forces equality of all inside primitive coefficients:

$$
\boxed{C_i(F_i)=C_j(F_j)\qquad(i,j\in J).}
\tag{13}
$$

Here is the sign and positivity argument. Choose $i,j\in J$ and orient the highest tensor as $h=e_ie_jH$, where $\deg H=|J|-2$ is odd. With $\iota_{f_i}=-\partial_{e_i}$, the inside primitive terms at $v=xf_i+yf_j$ are

$$
-x e_jH(a_i+z_i b_i)
+y e_iH(a_j+z_j b_j).
$$

In $\rho_vp(v)$, the coefficient of $x^2y$ is

$$
f_iH\bigl((a_i-a_j)+z_j(b_i-b_j)\bigr),
\tag{14}
$$

and the coefficient of $xy^2$ is the corresponding expression with $f_jH$ and the extra pair $i$. The actual condition only says that these coefficients are orthogonal to $S_\alpha$. In the relevant singleton sectors, that gives precisely

$$
C_i(F_i)-C_j(F_j)\perp S_j,
\qquad
C_i(F_i)-C_j(F_j)\perp S_i.
$$

The difference also lies in $S_i+S_j$. The definite Hermitian metric on (11) therefore makes the difference zero. This proves (13) without discarding the projection to the actual image.

## Intersection bound

Let $\mathcal I_{\alpha,J}$ denote the multiplicity of $V_J$ in the actual linear infinity space (1). Evaluation at the common value in (13) is injective:

$$
\boxed{
\mathcal I_{\alpha,J}\hookrightarrow\bigcap_{i\in J}S_i,
\qquad |J|\ge3.
}
\tag{15}
$$

To prove injectivity, suppose the common value is zero. Injection of every $C_i$ makes all inside coefficients $F_i$ zero. Fix $j\in J$ and $i\in U$. In the remaining family, the coefficient of $x^2y$ for $v=xf_j+yv_i$ is $\rho_{f_j}C_\alpha(u_i(v_i))$. This lies in $S_\alpha$, because $\rho_{f_j}$ belongs to the product-group Lie algebra. The actual equation makes it orthogonal to $S_\alpha$, hence zero. But $u_i(v_i)$ has the nontrivial singleton $e_j$ at pair $j$, and $\rho_{f_j}$ sends that highest singleton to a nonzero multiple of $f_j$. Thus the primitive coefficient is zero. Injection of $C_\alpha$ on the source singleton set $J\cup\{i\}$ makes $G_i=0$. All outside coefficients vanish as well.

The common forced subspace in (15) is

$$
K_{\alpha,U}
=\{C_i(z_iw):w\in(T_U)_{j-1}\}\subseteq\bigcap_{i\in J}S_i.
\tag{16}
$$

It is independent of $i$. Indeed, if $\alpha|_{U\cup\{i\}}=\alpha_0+z_i\alpha_i$, then $\alpha z_iw=z_i\alpha_0w$, and the primitive projection is unchanged by renaming the extra pair. Its parametrization by $w$ is injective, because $C_i$ is injective.

Subtracting the corresponding vector-Koszul family and repeating the zero-value argument proves the sharper quotient bound

$$
\boxed{
\mathcal I_{\alpha,J}/\kappa(T_U)_{j-1}
\hookrightarrow
\left(\bigcap_{i\in J}S_i\right)/K_{\alpha,U},
\qquad \kappa(w)(v)=vhw.
}
\tag{17}
$$

Surjectivity is not asserted. Remaining cubic coefficients may impose further conditions on the intersection. In particular, (17) is not the socle sequence for the stronger primitive symbol.

## Highest odd type

The intersection bound yields a uniform new elimination. There is a nonempty diagonal rank-open condition on which

$$
\boxed{
\mathcal I_{\alpha,J}=0
\qquad\text{for every }|J|=2s+1.
}
\tag{18}
$$

For this type, $j=0$, $|U|=s+2$, and there are no outside coefficients or vector-Koszul terms. Each $C_i$ has one-dimensional source. The common primitive space has dimension

$$
\dim\mathcal P_U
=\binom{s+3}{2}-\binom{s+3}{1}
=\frac{s(s+3)}2\ge2.
\tag{19}
$$

For a fixed $J$, specialize the diagonal coefficient to

$$
\alpha=\sum_{i\in J}z_i\alpha_i,
\qquad \alpha_i\in(T_U)_s,
\tag{20}
$$

with real coefficients. The different $\alpha_i$ are independent actual coefficient blocks. The map $\alpha_i\mapsto C_i(1)$ surjects onto (11). To check this, its kernel consists exactly of $\mathbb CL_U^s$. Indeed, vanishing means

$$
z_i\alpha_i\in(L_U+z_i)^s(T_{U\cup\{i\}})_1.
$$

Write the degree-one companion as $t+c z_i$. The component without $z_i$ gives $L_U^st=0$. The map $L_U^s:(T_U)_1\to(T_U)_{s+1}$ is a central Lefschetz isomorphism because $|U|=s+2$, so $t=0$. The remaining equation is $\alpha_i=cL_U^s$. Its rank is therefore

$$
\binom{s+2}{s}-1=\frac{s(s+3)}2,
$$

which equals (19), proving surjectivity.

Choose all $C_i(1)$ nonzero and choose two of them linearly independent. Then the lines $S_i$ have zero intersection. The proof of (13) uses only real diagonal compact positivity, and injection of the inside maps here only requires that those lines be nonzero. There are no outside coefficients. Thus this particular coefficient already kills the entire $V_J$ multiplicity of the actual infinity equation.

Injection on this fixed finite-dimensional type is an open rank condition in $\alpha$. It is nonempty by (20). Intersect these opens over all sets $J$ of size $2s+1$, and intersect with the established singleton-injection open. The diagonal coefficient space is irreducible and all conditions are defined over the reals, so the intersection is nonempty and has real points. This proves (18) simultaneously. The conclusion extends to the corresponding nonempty complex rank open.

## Remaining type

For generic diagonal $\alpha$, the actual linear infinity space therefore has only the standard tensor types with

$$
|J|=1,3,\ldots,2s-1.
$$

For $|J|\ge3$, its quotient by the forced vector-Koszul family is bounded by the explicit actual-image intersection (17). The type $|J|=1$ remains exceptional because its inside source is paired and $C_\alpha$ is not known to be injective there. Linear multiples of a constant infinity-radical vector also lie in that type and must not be silently discarded.

The mixed and $\tau^2$ coefficients of the full pencil remain separate. Nothing here proves that all infinity solutions satisfy strong primitive compatibility, that a nonzero infinity solution extends to a full linear kernel, or that full generic linear kernels vanish.
