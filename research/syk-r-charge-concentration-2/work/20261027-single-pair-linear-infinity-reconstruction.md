# Single-pair linear infinity reconstruction

Date: 2026-10-27. Author: Lacia research team.

Status: an exact reconstruction and deletion bound for the exceptional standard product-group type of the actual linear infinity equation. This isolates the paired primitive kernel and the forced vector-Koszul subspace. It does not prove that every remaining candidate satisfies the full infinity equation or extends to a full linear kernel.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. The notation and actual-image orthogonality criterion are from the [linear infinity intersection note](20261027-diagonal-linear-infinity-intersection.md).

## Setup

Let $s\ge1$, $n=3s+3$, and

$$
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,
\qquad L=\sum_i z_i,
\qquad D=L^s.
$$

Take a real diagonal coefficient $\alpha\in(T_n)_{s+1}$ on the established open where its primitive multiplication map $C_\alpha$ is injective on every nonzero singleton sector. Put

$$
B_0=(T_n)_s/\mathbb CD,
\qquad K_\alpha=\ker(C_\alpha|_{B_0}),
\qquad S_\alpha=\operatorname{im}C_\alpha.
\tag{1}
$$

The relevant primitive pairing on $S_\alpha$ agrees, up to its fixed sign, with a definite Hermitian pairing. Thus the actual infinity equation for $p(v)=C_\alpha u_1(v)$ is

$$
\rho_vp(v)\perp S_\alpha\quad\hbox{for every }v,
\qquad \rho_v=v\wedge\iota_v.
\tag{2}
$$

Fix a pair $j$ and put $U=[n]\setminus\{j\}$. Let $\mathcal I_{\alpha,j}$ be the multiplicity space of the standard product-group representation $V_j$ in the actual infinity kernel. This is a multiplicity space, so a choice of its highest tensor $e_j$ is understood.

The one-pair tests already proved in the cited note give the unique form

$$
u_1(v_j)=\iota_{v_j}(e_j)F,
\qquad
u_1(v_i)=v_i e_j G_i\quad(i\in U),
\tag{3}
$$

where $F\in B_0$ and $G_i\in(T_{U\setminus\{i\}})_{s-1}$. Write the corresponding primitive coefficients as

$$
P=C_\alpha F\in\mathcal P_{s+2}(T_n),
\qquad
H_i=C_{ij}G_i\in\mathcal P_{s+1}(T_{[n]\setminus\{i,j\}}).
\tag{4}
$$

Here $C_{ij}$ is the actual primitive map on the two-singleton sector, after its factor $v_i e_j$ is removed. It is injective by assumption. Set $S_{ij}=\operatorname{im}C_{ij}$.

## Cross coefficient

For a paired primitive polynomial $P$, define

$$
d_{ij}P=
\left.(\partial_i-\partial_j)P\right|_{z_i=z_j=0}.
\tag{5}
$$

This is primitive on the remaining variables. Indeed, if

$$
P=A+z_iB+z_jC+z_iz_jE,
$$

then primitivity gives $\Lambda B+E=\Lambda C+E=0$, so $\Lambda(B-C)=0$.

The coefficient of $x^2y$ in $\rho_vp(v)$ at $v=xf_j+yf_i$ is, with the orientation in (3),

$$
f_jf_i\bigl(d_{ij}P+H_i\bigr).
\tag{6}
$$

For example, $\iota_{f_k}=-\partial_{e_k}$ gives

$$
p(xf_j+yf_i)=-xP+yf_ie_jH_i.
$$

Contracting and then multiplying by $xf_j+yf_i$ produces (6); terms containing $z_i$ or $z_j$ vanish after the displayed singleton factors are inserted. There is no second, independent $xy^2$ condition in this two-pair restriction.

Consequently the actual equation (2), without any stronger primitive-compatibility substitution, implies

$$
\boxed{
H_i=-\Pi_{S_{ij}}d_{ij}P\qquad(i\in U),
}
\tag{7}
$$

where $\Pi_{S_{ij}}$ is Hermitian orthogonal projection. Formula (7) is necessary because $H_i\in S_{ij}$ and (6) is orthogonal to that same actual image. The equation generally determines a projection, rather than forcing $d_{ij}P+H_i=0$.

## Reconstruction

Evaluation at the inside coefficient is injective:

$$
\boxed{\mathcal I_{\alpha,j}\hookrightarrow B_0,\qquad u_1\longmapsto F.}
\tag{8}
$$

Indeed, $F=0$ gives $P=0$, then (7) gives every $H_i=0$, and injection of $C_{ij}$ gives every $G_i=0$. More explicitly, for any proposed $F$ the only possible outside coefficients are

$$
G_i=-C_{ij}^{-1}\Pi_{S_{ij}}d_{ij}(C_\alpha F).
\tag{9}
$$

The inverse here is only on the actual image $S_{ij}$. Remaining cubic coefficients of (2) still have to be checked. Thus (9) is an exact reconstruction of candidates, not a sufficiency assertion for arbitrary $F$.

The kernel of primitive evaluation is precisely the paired primitive kernel:

$$
\boxed{
\ker\bigl[\mathcal I_{\alpha,j}\longrightarrow
\mathcal P_{s+2}(T_n),\ u_1\longmapsto C_\alpha F\bigr]
\simeq K_\alpha.
}
\tag{10}
$$

For $F\in K_\alpha$, formula (9) gives all $G_i=0$, and the resulting family $u_1(v)=\iota_{v_j}(e_j)F$ has identically zero primitive image. Conversely (7) shows that there are no additional outside coefficients when $C_\alpha F=0$. Thus this contribution consists exactly of linear multiples of paired constant infinity-kernel vectors.

## Deletion quotient

The forced vector-Koszul family in this type is

$$
\kappa_j(w)(v)=v e_jw,
\qquad w\in(T_U)_{s-1}.
\tag{11}
$$

It has inside coefficient $F=z_jw$ and outside coefficients $G_i=w|_{z_i=0}$. It satisfies the stronger equation $\rho_vC_\alpha\kappa_j(w)(v)=0$, hence belongs to the actual infinity kernel. Its parametrization is injective, since $z_jw$ cannot be a nonzero scalar multiple of $D$.

Restriction to the variables in $U$ induces the sharper injection

$$
\boxed{
\mathcal I_{\alpha,j}/\kappa_j((T_U)_{s-1})
\hookrightarrow (T_U)_s/\mathbb CL_U^s,
\qquad [u_1]\longmapsto[F|_{z_j=0}].
}
\tag{12}
$$

If the restriction equals $cL_U^s$, subtract $cD$ from the representative $F$. The remainder is $z_jw$ for some $w\in(T_U)_{s-1}$. The forced family (11) has precisely this inside coefficient. By (8), the original infinity solution equals that forced family. This proves (12).

In particular,

$$
\dim\bigl(\mathcal I_{\alpha,j}/\kappa_j((T_U)_{s-1})\bigr)
\le\binom{3s+2}{s}-1.
\tag{13}
$$

The deletion map is also injective on $K_\alpha$ itself. To verify that no forced contribution was lost, suppose $F=z_jw$ lies in $K_\alpha$. Equation (10) gives zero outside coefficients, while the forced family with the same $F$ has outside coefficients $w|_{z_i=0}$. Uniqueness (8) makes all these restrictions zero. As $\deg w=s-1<|U|$, every squarefree monomial of $w$ omits some $i\in U$, so $w=0$.

Thus every paired primitive-kernel vector is detected after deletion of any chosen pair:

$$
\boxed{
K_\alpha\hookrightarrow(T_{[n]\setminus\{j\}})_s/
\mathbb CL_{[n]\setminus\{j\}}^s
\quad\text{for every }j.
}
\tag{14}
$$

## Scope

The single-pair type has two distinct parts: the kernel (10), consisting of linear multiples of paired primitive-kernel vectors, and candidates with nonzero paired primitive image reconstructed by (9). The latter candidates still face the unused cubic infinity equations and the mixed and $\tau^2$ equations of the full pencil.

The [deleted-index mixed detector](20261027-paired-linear-mixed-exclusion.md#one-singleton-infinity-type) acts on the quotient (12) when the leading term is confined to this one standard type. Using it for a general leading term requires controlling collisions with other product-group types of the same actual odd coefficient. No decomposition of the full mixed equation by the infinity types is assumed here.

The statements were proved for the real diagonal open where the compact pairing is definite on the actual images. The injectivity assertions, the dimension bound, and the corresponding intersection statement are algebraic rank conditions; their generic versions extend to the nonempty complex diagonal open. Formula (7) itself retains the stated real Hermitian interpretation.
