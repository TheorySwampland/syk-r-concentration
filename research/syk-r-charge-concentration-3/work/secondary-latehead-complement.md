# Generator preservation under the Jacobian image

Date: 2026-10-28. Status: the contraction presentation, augmented Cartan complex, and exact complement sequence below are proved; independent review is pending. They do not prove that the secondary image equals the radical or spans the late head.

The [entry](../ENTRY.md) was read in full. This note starts from the frozen [secondary cycle operation](active-cycle-integrability.md) and keeps its actual common-cycle equations. It gives a specific additional syzygy module for the proposed span theorem, rather than inferring a span from the permitted generator degrees.

The main proved result is pointwise generator preservation. For $Z=\operatorname{Ann}_E(C)$ and the actual $E$-linear map $\mathcal J_C(z)=\sum_i e_i\otimes(\iota_iC)z$, Euler contraction gives $\ker\mathcal J_C\subseteq\mathfrak mZ$. Consequently

$$
G(Z)^j\simeq G(\mathcal J_C(Z))^{j+q-1}.
$$

At the next candidate bottom, this replaces the derivative-defined secondary primitive by the literal contracted-bottom products $\sum_i e_i\otimes(\iota_i\alpha)\beta$ without losing a late-generator class. The proper complement is therefore governed by the actual tensor-span condition (16). This preservation theorem is proved; that span condition is not. The Cartan construction below realizes its precise remaining obstruction but does not supply an additional exactness mechanism.

## The next-candidate setting

Let $q\ge3$ be odd and use the hypothetical generic first-failure setting

$$
p=q+2,\qquad N=3q+5=2p+q+1,\qquad
k=p+2=q+4,\qquad d=k+q=2q+4.
\tag{1}
$$

Let $E=\Lambda V$, $I=(C)$, $Z=\operatorname{Ann}_E(C)$, and $H=Z/I$. Work on a full-coefficient generic open where the inherited ranks and module properties hold. Set

$$
A=H^p,\qquad T=G(H)^k,
\qquad Z_j=Z\cap E^j.
\tag{2}
$$

The late head is

$$
T=Z_k/B_k,\qquad B_k=VZ_{k-1}.
\tag{3}
$$

Indeed $I^k\subset VZ_{k-1}$ because $k>q$. The known generic identity $E^{\ge q}H=0$ makes products of actual cycles vanish whenever their degrees sum to at most $N-q$. In particular,

$$
Z_pZ_p=0,\qquad Z_{k-1}Z_p=0,
\qquad B_kZ_p=0.
\tag{4}
$$

Define the literal radical preimage and its head quotient by

$$
\widetilde R=Z_k\cap\operatorname{Ann}_E(Z_p),
\qquad R=\widetilde R/B_k\subseteq T.
\tag{5}
$$

Thus $R$ is the right radical of the actual product

$$
T\longrightarrow\operatorname{Hom}(A,E^{k+p}),
\qquad k+p=N-q+1.
\tag{6}
$$

All products in (6) are well defined on the indicated quotients by (4) and because boundaries multiply cycles to zero.

The saved secondary operation is symmetric in this parity:

$$
\mu:\operatorname{Sym}^2A\longrightarrow T.
\tag{7}
$$

For actual cycle representatives $\alpha,\beta\in Z_p$, its unique primitive satisfies

$$
\alpha_D\beta=D\zeta_{\alpha,\beta},\qquad
(\iota_\xi\alpha)\beta
=(\iota_\xi C)\zeta_{\alpha,\beta}
=C\iota_\xi\zeta_{\alpha,\beta}.
\tag{8}
$$

The [next-candidate theorem](active-cycle-integrability.md#the-symmetric-primitive-at-the-next-candidate) proves $\zeta_{\alpha,\beta}\gamma=0$ for every bottom cycle $\gamma$. Hence

$$
\operatorname{im}\mu\subseteq R.
\tag{9}
$$

The target of this note is the proper possible complement $R/\operatorname{im}\mu$.

## Contraction detects every minimal generator

Choose dual bases $e_i\in V$ and $\iota_i\in V^*$. The canonical contraction image map is

$$
\mathcal J_C:Z\longrightarrow V\otimes E,
\qquad
\mathcal J_C(z)=\sum_i e_i\otimes(\iota_iC)z.
\tag{10}
$$

The first factor is $V$, since the components depend linearly on a contraction covector. The map is $E$-linear of degree $q-1$: each $\iota_iC$ has even degree. Since $Cz=0$,

$$
(\iota_iC)z=C\iota_i z,
\tag{11}
$$

so its image lies in $V\otimes I$.

**Lemma.** At every positive degree $j$,

$$
\ker(\mathcal J_C:Z_j\to V\otimes E^{j+q-1})
\subseteq VZ_{j-1}.
\tag{12}
$$

Indeed (11) makes every $\iota_i z$ a cycle when $\mathcal J_C(z)=0$. Exterior Euler contraction gives

$$
z=\frac1j\sum_i e_i\iota_i z\in VZ_{j-1}.
$$

Because (10) is $E$-linear, it follows that it induces an isomorphism on minimal-generator spaces of $Z$ and its image, with physical degree shifted by $q-1$:

$$
\boxed{
Z_j/(VZ_{j-1})
\xrightarrow{\ \sim\ }
\mathcal J_C(Z_j)/(V\mathcal J_C(Z_{j-1})).
}
\tag{13}
$$

In particular no extra kernel term is lost when the late head is represented by its contraction image. This statement is pointwise for the actual $C$; it uses no coefficient-flat connection.

Let

$$
\mathcal P_C=
\operatorname{span}\left\{
P(\alpha,\beta):=
\sum_i e_i\otimes(\iota_i\alpha)\beta:
\alpha,\beta\in Z_p
\right\}.
\tag{14}
$$

Equation (8) identifies $P(\alpha,\beta)=\mathcal J_C(\zeta_{\alpha,\beta})$. Thus this is the contraction image of the secondary primitives, computed using only actual bottom cycle values. No parameter derivatives or unknown primitive need be chosen to form (14).

Equations (9), (12), and (13) give the exact contraction quotient

$$
\boxed{
\frac{R}{\operatorname{im}\mu}
\simeq
\frac{\mathcal J_C(\widetilde R)}
{V\mathcal J_C(Z_{k-1})+\mathcal P_C}.
}
\tag{15}
$$

The denominator is contained in the numerator by (4), (8), and (9). Equality of the secondary image and the radical is therefore the specific actual tensor-span condition

$$
\mathcal J_C(\widetilde R)
\subseteq V\mathcal J_C(Z_{k-1})+\mathcal P_C.
\tag{16}
$$

The remainder of the note places this condition in a standard resolution complex and retains every boundary.

## The Cartan representative of the late head

For an exterior module $M$, use the Cartan differential

$$
\partial:\operatorname{Sym}^aV\otimes M^b
\longrightarrow\operatorname{Sym}^{a-1}V\otimes M^{b+1}.
\tag{17}
$$

It differentiates the symmetric variable and multiplies the corresponding exterior generator on $M$. Thus

$$
\partial(v\odot w\otimes m)
=v\otimes wm+w\otimes vm,
\qquad
\partial(v\otimes m)=vm.
\tag{18}
$$

The exterior anticommutation relations give $\partial^2=0$. On $\operatorname{Sym}^aV\otimes E^b$, the operator

$$
h=\sum_i e_i^{\mathrm{sym}}\otimes\iota_i
$$

satisfies $\partial h+h\partial=(a+b)I$. This proves exactness of the free-module Cartan complex in positive total degree directly.

At total degree $d=k+q$, write

$$
\mathcal C_1=V\otimes I^{d-1},\qquad
\mathcal Z_1=\ker(\partial:\mathcal C_1\to I^d),
\qquad
\mathcal B_1=\partial(\operatorname{Sym}^2V\otimes I^{d-2}).
\tag{19}
$$

Use the actual $E$-linear presentation $E(-q)\to I$ given by right multiplication by $C$. For $t=\sum_i e_i\otimes a_i\in\mathcal Z_1$, choose $a_i=b_iC$ and put

$$
z_t=\sum_i e_i b_i\in Z_k.
\tag{20}
$$

Different lifts change $z_t$ by $B_k$. A Cartan boundary gives a class in $B_k$. Conversely every class of $T$ arises this way, and the precise normalization is

$$
\boxed{
T\xrightarrow{\ \sim\ }\mathcal Z_1/\mathcal B_1,
\qquad
[z]\longmapsto\frac1k[\mathcal J_C(z)].
}
\tag{21}
$$

Here $k=q+4$ is odd, so $(\iota_i z)C=C\iota_i z=(\iota_iC)z$ and (20) sends $\mathcal J_C(z)$ to $kz$.

For an explicit verification of surjectivity, lift $t$ to $\widetilde t\in V\otimes E^{k-1}$, so $\partial\widetilde t=z_t$. The free Cartan homotopy gives

$$
\widetilde t-\frac1k h z_t
=\frac1k\partial h\widetilde t.
\tag{22}
$$

After right multiplication by $C$, this says that $t-\mathcal J_C(z_t)/k$ is an actual Cartan boundary. If $z_t\in B_k$, one can first change its lift by an element of $V\otimes Z_{k-1}$ to make its differential zero; free Cartan exactness then proves that $t$ was a boundary. This proves (21) without a rank assumption or a hidden quotient.

The elementary boundary identity

$$
\mathcal J_C(v\eta)
=\partial\bigl(v^{\mathrm{sym}}\mathcal J_C(\eta)\bigr)
\qquad(\eta\in Z_{k-1})
\tag{23}
$$

is also useful. It follows from $E$-linearity of $\mathcal J_C$ and $\partial\mathcal J_C(\eta)=0$.

## An actual augmented complex for the complement

Define a linear map on the entire space $\mathcal C_1$, not only on its cycles. If

$$
t=\sum_i v_i\otimes(b_iC),
\qquad b_i\in E^{k-1},
$$

put

$$
\mathcal E_C(t)(\alpha)=\sum_i v_i b_i\alpha
\qquad(\alpha\in Z_p).
\tag{24}
$$

This is independent of all choices of $b_i$: the difference is in $Z_{k-1}$, whose product with $Z_p$ is literally zero by (4). Thus it is a canonical map

$$
\mathcal E_C:\mathcal C_1
\longrightarrow\operatorname{Hom}(Z_p,E^{k+p}).
\tag{25}
$$

For a bottom boundary $Cu$, it satisfies the exact compatibility

$$
\mathcal E_C(t)(Cu)=(\partial t)u.
\tag{26}
$$

In particular it descends to $A=H^p$ on $\mathcal Z_1$. It vanishes on $\mathcal B_1$: lift a Cartan boundary to the free complex and use $\partial^2=0$, then use the lift independence already proved.

The contracted product (14) lies in $\mathcal C_1$ by (8). It is symmetric because $p$ is odd and $\alpha\beta=0$:

$$
(\iota_i\alpha)\beta=\alpha\iota_i\beta
=(\iota_i\beta)\alpha.
$$

It is a Cartan cycle, since $\partial P(\alpha,\beta)=p\alpha\beta=0$. Finally, using $P=\mathcal J_C(\zeta)$ in (24) gives

$$
\mathcal E_C(P(\alpha,\beta))(\gamma)
=k\zeta_{\alpha,\beta}\gamma=0.
\tag{27}
$$

This last zero uses the actual next-candidate theorem (9), not just the generator range.

Consequently the following is a genuine finite complex of actual coefficient-dependent spaces:

$$
\boxed{
\begin{aligned}
&\bigl(\operatorname{Sym}^2V\otimes I^{d-2}\bigr)
\oplus\operatorname{Sym}^2Z_p\\
&\hspace{12mm}\xrightarrow{\ (\partial,P)\ }
V\otimes I^{d-1}
\xrightarrow{\ (\partial,\mathcal E_C)\ }
I^d\oplus\operatorname{Hom}(Z_p,E^{k+p}).
\end{aligned}}
\tag{28}
$$

Its middle homology is exactly the missing complement:

$$
\boxed{
H_{\mathrm{mid}}(28)
\simeq R/\operatorname{im}\mu.
}
\tag{29}
$$

To prove this, (21) identifies the kernel of $\mathcal E_C$ on $\mathcal Z_1/\mathcal B_1$ with the late classes whose literal product with every bottom cycle is zero, namely $R$. The new first-map summand $P$ identifies precisely with the secondary image under (21). The factor $k$ is an invertible scalar and does not change that image.

Using actual $Z_p$ in (28) retains all boundary representatives. They introduce no unwanted secondary classes: replacing $\alpha$ by $\alpha+Cu$, with $\deg u=2$, changes $P$ by $\mathcal J_C(u\beta)$, and this is a Cartan boundary by (23). For simultaneous changes $\alpha'=\alpha+Cu$, $\beta'=\beta+Cv$, the full correction is $\mathcal J_C(u\beta+\alpha v+uCv)$. Every term inside the parentheses lies in $B_k$, including the last actual principal boundary. Thus passage from $\operatorname{Sym}^2Z_p$ to the secondary image of $\operatorname{Sym}^2A$ is justified inside the complex.

## Complement sequence and dual description

There is an exact sequence

$$
0\longrightarrow R/\operatorname{im}\mu
\longrightarrow
\frac{\mathcal Z_1}{\mathcal B_1+\mathcal P_C}
\xrightarrow{\ \mathcal E_C\ }
\operatorname{im}(\mathcal E_C|_{\mathcal Z_1})
\longrightarrow0.
\tag{30}
$$

The middle quotient is the actual late head modulo the secondary image. The final term is its detected bottom-product image. The first term is therefore a specific additional Cartan syzygy class, with all the usual Cartan boundaries and the actual secondary contracted products removed.

For comparison with the dual formulation, let

$$
S_{\mathrm{act}}=E^{q-1}A
\subseteq\operatorname{Soc}(H)^{N-k}=\operatorname{Soc}(H)^{2q+1}.
$$

Perfect top-wedge pairing identifies $R=S_{\mathrm{act}}^\perp\subseteq T$. Since the secondary image is contained in $R$, finite-dimensional duality yields

$$
\boxed{
(R/\operatorname{im}\mu)^*
\simeq
\operatorname{Ann}_{T^*}(\operatorname{im}\mu)/S_{\mathrm{act}}.
}
\tag{31}
$$

Thus equality of the annihilator of the secondary image with the active socle is equivalent to exactness at the middle of (28). It is not an automatic consequence of duality or of the known generator bound.

## Coefficient variation and remaining requirement

All constructions above vary over a common constant-rank open in the full coefficient space. The spaces $I^j$ and $Z_j$ are the actual image and kernel bundles of multiplication by $C$. The map (24) is regular there: multiplication descends through $E^{k-1}/Z_{k-1}\simeq I^{d-1}$ because of the literal product zero (4). The map $P$ is a contraction of actual simultaneous cycle values. No coefficient-flat connection preserving the exterior action is assumed.

The result does not establish $\mathcal J_C(\widetilde R)\subseteq V\mathcal J_C(Z_{k-1})+\mathcal P_C$, or equivalently middle exactness of (28). It identifies the precise additional syzygy theorem a span argument must supply. A nonzero middle class would classify a genuine radical late generator not generated by the secondary primitive; no such generic class is constructed here.

There is no assertion that the secondary image spans the entire late head. In a defective configuration its image lies in a proper radical detected by the active bottom product. The completed contribution is the actual contraction presentation and the exact complement complex, with every principal and decomposable boundary retained.
