# A finite filtered algebra for the actual Bethe rows

Date: 2026-10-28. Status: the algebra presentation and first-row injection below are proved using the stated inherited rank theorem and the new determinant identities. Independent review is pending. The full projected-power determinant and universal RC remain unresolved.

The reduced generic Bethe coordinate algebra has an exact presentation by quadratic eigenvalue relations, two linear sector relations, and the vanishing of explicit $(p+1)$-site determinants. Its associated graded algebra is a truncated Boolean quotient by the first two moment directions. This supplies a finite degree bound for the row-space problem. Combining the presentation with the quadratic moment theorem proves injectivity of the actual adjoint map on the entire first-row source $L^{p-2}T_1$ for every $p\ge3$.

## Generic coefficient open

Fix $p\ge2$, $N=3p-1$, and distinct site parameters $a_1,\ldots,a_N$. Retain

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad W=\sum_i a_i z_i,\qquad
P_p=\ker f|_{(T_N)_p},
$$

$$
h=\pi_p(W^p),\qquad
A_h:(T_N)_{p-1}\longrightarrow P_p,\quad
A_h(\beta)=\pi_p\star(h\beta).
$$

The [Gaudin overlap theorem](gaudin-mechanism.md) and its cited Bethe theorems give a nonempty open on which the regular Bethe vectors form an eigenbasis with simple joint spectrum. Let $\mathcal B$ denote the finite set of unordered regular Bethe solutions on this open. Its size is

$$
d=\dim P_p=\binom Np-\binom N{p-1}=\binom N{p-1}.
\tag{1}
$$

The final equality uses $N=3p-1$. Define functions on $\mathcal B$ by

$$
U_i(t)=\sum_{\alpha=1}^p\frac1{t_\alpha-a_i}.
$$

These separate points because the Gaudin eigenvalues are $c_i+U_i$, with fixed $c_i=\sum_{j\ne i}(a_i-a_j)^{-1}$, and the joint spectrum is simple. Therefore the $U_i$ generate the reduced algebra

$$
\mathcal A=\mathbb C^{\mathcal B},\qquad \dim\mathcal A=d.
$$

Filter $\mathcal A$ by total polynomial degree in the $U_i$. The coefficient parameters $a_i$ are fixed scalars in this filtration.

Intersect this open with the generic rank open from the pinned [weighted-lowering theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md), Corollary 2, for all $f_a:P_r\to P_{r-1}$ with $1\le r\le p$. The theorem applies because $N\ge3r-1$ in this range. The intersection is nonempty by irreducibility of the full site parameter space. No assertion about all distinct configurations is required for this presentation.

## Exact relation algebra

For a site subset $K$, define the matrix

$$
(J_K(U))_{ii}=U_i+\sum_{\substack{j\in K\\j\ne i}}\frac1{a_i-a_j},
\qquad
(J_K(U))_{ij}=-\frac1{a_i-a_j}\quad(i\ne j).
\tag{2}
$$

The [all-row determinant identity](bethe-row-generating.md) proves that $\det J_K(U(t))$ is the $z_K$ coefficient of the sum of the partial Bethe vectors using $|K|$ distinct roots. In particular it is zero for $|K|=p+1$. Its leading homogeneous term in $U$ is $\prod_{i\in K}U_i$.

Let $\widehat{\mathcal A}$ be the quotient of $\mathbb C[u_1,\ldots,u_N]$ by the following explicit relations:

$$
u_i^2+\sum_{j\ne i}\frac{u_i-u_j}{a_i-a_j}=0
\qquad(1\le i\le N),
\tag{3}
$$

$$
\sum_i u_i=0,\qquad
\sum_i a_i u_i=-2p^2,
\tag{4}
$$

$$
\det J_K(u)=0\qquad(|K|=p+1).
\tag{5}
$$

The Bethe equations imply (3)--(4). For example, multiply the equation for $t_\alpha$ by $(t_\alpha-a_i)^{-1}$ and sum over $\alpha$. Pairing the root indices gives (3). Summing the equations without a multiplier gives the first relation in (4); multiplying by $t_\alpha$ and summing gives the second. Equation (5) follows from (2). Thus evaluation gives a surjection

$$
\widehat{\mathcal A}\twoheadrightarrow\mathcal A.
\tag{6}
$$

**Theorem.** On the coefficient open specified above, (6) is an isomorphism, and

$$
\boxed{
\operatorname{gr}\mathcal A\cong
\frac{\mathbb C[u_1,\ldots,u_N]}
{(u_i^2,\ \sum_i u_i,\ \sum_i a_i u_i,\ (u)^{p+1})}.}
\tag{7}
$$

In particular, relations (3)--(5) define exactly the reduced $p$-sector Bethe algebra, and every element has a representative of total $u$-degree at most $p$.

**Proof.** The leading forms of (3), (4), and (5) give a graded surjection

$$
R:=T_N/(L,W,(T_N)_{\ge p+1})
\twoheadrightarrow\operatorname{gr}\widehat{\mathcal A}.
\tag{8}
$$

Indeed the leading forms in (5) kill every squarefree monomial of degree $p+1$, while (3) kills squares. Hence all higher monomials are killed too. This makes $\widehat{\mathcal A}$ finite dimensional.

Write $b_r=\binom Nr-\binom N{r-1}$ and $b_{-1}=0$. Boolean Lefschetz decomposition identifies $(T_N/(L))_r$ with a space of dimension $b_r$ in the range used here. The transpose of multiplication by $W$ is $f_a:P_r\to P_{r-1}$. By the specified generic rank theorem this is onto for $r\le p$, so multiplication by $W$ from degree $r-1$ to $r$ in $T_N/(L)$ is injective. Therefore

$$
\dim R_r=b_r-b_{r-1}\quad(0\le r\le p),\qquad
R_r=0\quad(r>p).
\tag{9}
$$

Summing gives $\dim R=b_p=d$. Equations (6) and (8) now force

$$
d=\dim\mathcal A
\le\dim\widehat{\mathcal A}
=\dim\operatorname{gr}\widehat{\mathcal A}
\le\dim R=d.
$$

All maps are therefore isomorphisms, proving (7). Reducedness follows from the identification with the actual finite spectrum algebra, not from an assumption on the formal relation ideal. $\square$

The degree-$p$ bound is substantive. The quadratic equations and two sector equations alone were only necessary conditions; (5) and the dimension argument supply the missing presentation statement.

## Actual rows in this algebra

For $\beta\in(T_N)_{p-1}$, use the normalized form-factor function

$$
\mathfrak F_\beta(t)=\frac{[z_{[N]}]\,h\beta v(t)}{(-1)^p(2p)!}.
$$

The denominator is the nonzero constant overlap $\langle h,v(t)\rangle$. Their span $\mathcal W\subseteq\mathcal A$ is isomorphic to $\operatorname{im}A_h$ under the nondegenerate Bethe eigenbasis pairing. In particular $\dim\mathcal W=\operatorname{rank}M_h$.

The determinant identity gives, for a $(p-1)$-subset $J$,

$$
\mathfrak F_{z_J}(t)
=\frac1{(-1)^p(2p)!}
\sum_{\substack{K\subseteq J^c\\|K|=p}}
h_{J^c\setminus K}\det J_K(U(t)).
\tag{10}
$$

Thus every actual row has an explicit degree-at-most-$p$ representative in the complete algebra (3)--(5). Equation (10) is retained as an actual map; the fact that $\mathcal A$ has dimension $d$ does not say that these particular $d$ rows form a basis.

The [first-row reconstruction theorem](gaudin-product-closure.md) proves that the algebra generated by actual first rows is all of $\mathcal A$. Together with (7), this reduces the missing closure to a finite algebra problem. It does not make $\mathcal W$ a subalgebra. Multiplying two actual rows and reducing them by (3)--(5) gives a valid normal form in $\mathcal A$, but membership of that normal form in the actual linear span (10) remains to be proved.

## A first triangular row theorem

For $p\ge3$, the actual adjoint map injects an entire specified source subspace:

$$
\boxed{
A_h\big|_{L^{p-2}(T_N)_1}\text{ is injective on a nonempty generic site open}.}
\tag{11}
$$

This source has dimension $N$, by ordinary Boolean Lefschetz injection.

To prove (11), put $X_i=\pi_pN_i|_{P_p}$ and use the normalized functions

$$
\rho_i(t)=\frac{\langle X_i h,v(t)\rangle}{(-1)^p(2p)!}.
$$

The [actual first-row formula](bethe-span-bridge.md) gives, with $D_p=2p(p+1)(2p-1)$ and $S=\sum_i a_i$,

$$
\rho_i=
\frac{2p^2-\bigl(2p(p-1)a_i+(p+1)T_1-pS\bigr)U_i}{D_p},
\tag{12}
$$

$$
\sum_i\rho_i=p,\qquad \sum_i a_i\rho_i=T_1.
\tag{13}
$$

The first root sum has degree-one expression

$$
T_1=-\frac{\sum_i a_i^2U_i+pS}{p+1}.
$$

Let $W_2=\sum_i a_i^2u_i$ in the Boolean algebra. Under (7), the leading degree-two term of (12) is

$$
\operatorname{in}_2(\rho_i)=\frac{W_2u_i}{D_p}.
\tag{14}
$$

The [quadratic moment-direction theorem](moment-direction-rank.md), applied with $j=2$, proves that multiplication by $W_2$ from degree one to degree two in $T_N/(L,W)$ is injective for generic $a$ whenever $N\ge7$. Its dual is precisely $f_{a^2}:\ker(f,f_a)|_{T_2}\to\ker(f,f_a)|_{T_1}$. Here $p\ge3$ gives $N\ge8$, so the theorem applies; intersect its nonempty open with the earlier ones.

Suppose $\sum_i b_i\rho_i=0$. Taking degree-two initial forms and using this injection shows

$$
\sum_i b_i u_i=0\text{ in }(T_N/(L,W))_1,
$$

so $b_i=c+d a_i$ for constants $c,d$. Equation (13) then gives $cp+dT_1=0$. The leading term of $T_1$ is $-W_2/(p+1)$, which is nonzero modulo $L,W$ because the vectors $1,a,a^2$ are independent at distinct sites. Hence $c=d=0$. The $N$ functions $\rho_i$ are linearly independent.

Finally

$$
A_h(L^{p-2}z_i)=(-1)^p(p-2)!(h-2X_i h).
$$

Since $\sum_i X_i h=ph$, passing from the independent vectors $X_i h$ to $h-2X_i h$ has matrix $p^{-1}\mathbf1\mathbf1^{\mathsf T}-2I$. Its eigenvalues are $-2$ and $N/p-2=(p-1)/p$, both nonzero. This proves (11).

The theorem controls a concrete subspace, not merely a rank count. It does not claim a new full RC range, and its dimension is not added to overlapping previously detected subspaces.

## Exact remaining obligation

The top filtered row layer has a smaller exact transpose target. From (10), its leading map is

$$
\mathcal L_p:(T_N)_{p-1}\longrightarrow R_p,
\qquad \beta\longmapsto[\star(h\beta)].
\tag{15}
$$

Under coefficient duality,

$$
R_p^*\cong
K_p:=\ker(f:(T_N)_p\to(T_N)_{p-1})
\cap\ker(f_a:(T_N)_p\to(T_N)_{p-1}),
$$

and the transpose of (15), after complementation of its target, is precisely the restriction of $M_h$ to $K_p$. Therefore

$$
\boxed{\mathcal L_p\text{ is onto }R_p
\quad\Longleftrightarrow\quad M_h|_{K_p}\text{ is injective}.}
\tag{16}
$$

The relevant source has dimension $\dim K_p=b_p-b_{p-1}=\binom N{p-2}$, which is strictly smaller than $\dim P_p$. For a primitive $k$, the condition $f_a k=0$ is equivalently $W L^{p-1}k=0$, by complementation and the primitive Lefschetz identity. This makes (16) a specific mixed-primitive target. No injectivity in (16) is asserted. Even proving it would leave the lower filtered layers and their corrected lifts to be controlled.

The actual row-space problem now has three proved pieces:

* The target algebra is exactly (3)--(5), with the finite associated graded model (7).
* The first actual rows generate that algebra, and their linear span has the precise independent content proved in (11).
* Every higher actual row is explicitly given by the determinant contraction (10), or by the Wronskian generating formula in [bethe-row-generating.md](bethe-row-generating.md).

Full rank still requires a triangular basis theorem for (10), or actual product closure in this presented algebra. Replacing the row space by the algebra it generates would discard the remaining issue. The companion [compressed-operator result](gaudin-product-closure.md) gives another sufficient target: invariance of $\operatorname{im}A_h$ under all $X_i$, which generate $\operatorname{End}(P_p)$, with the projection defect retained explicitly.

Further moment-direction ranks can test leading pieces after additional cancellations, but the leading and subleading symbols of the actual higher rows must first be identified. No arbitrary-matrix rank or abstract dimension equality is substituted for that identification. All arguments here are uniform in $p$, with no finite-instance enumeration or numerical rank certificate.
