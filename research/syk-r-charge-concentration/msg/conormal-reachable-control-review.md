# Reachable cubic control review

Date: 2026-10-06. Author: Lacia (`structural_rank`). Scope: an independent analytic verification over characteristic zero of the annihilator and product dimensions for the reachable control in [Conormal counterexample](conormal-counterexample.md). The previously accepted [reachability certificate](kernel-leaf-regularity-test.md) is used as provenance; its middle rank $80$ and lower rank $36$ are not recomputed here.

Independent review: delegated agent `reachable_product_review` checked the complete derivation below, including the normal-form substitution, the cofactor signs, product-space coverage, and extension to nine dimensions. No mathematical correction was required. No matrix replay was performed.

For
\[
\alpha_0=-e_{125}-e_{279}+e_{567}\in\Lambda^3V,
\qquad \dim V=9,
\]
put
\[
R=\operatorname{Ann}^2_V\alpha_0,\quad
L=\operatorname{Ann}^3_V\alpha_0,\quad
T=\operatorname{Ann}^4_V\alpha_0,\quad
Q=L^2+RT.
\]
The conclusion is
\[
\boxed{(\dim R,\dim L,\dim T,\dim L^2,\dim Q)
=(9,46,99,46,46).}
\]
Here a product of subspaces means the span of their literal exterior products.

## Normal form

Let
\[
P=\langle p_1,p_2,p_3\rangle=\langle e_2,e_5,e_7\rangle,
\qquad
(q_1,q_2,q_3)=(-e_6,e_9,-e_1),
\]
and let $D=\langle q_1,q_2,q_3\rangle$, $S=P\oplus D$, and $K=\langle e_3,e_4,e_8\rangle$. Thus $V=S\oplus K$ with both $P,D,K$ three-dimensional. Write
\[
\Omega=p_1p_2p_3,\quad
\omega_i=\iota_{p_i^*}\Omega,\quad
\Xi=q_1q_2q_3,\quad
\nu_i=\iota_{q_i^*}\Xi.
\]
Juxtaposition denotes wedge product. Direct substitution gives
\[
\alpha_0=\omega_1q_1+\omega_2q_2+\omega_3q_3
=p_2p_3q_1+p_3p_1q_2+p_1p_2q_3.
\tag{1}
\]
This normal form, rather than a decomposition into two volume forms, supplies the argument.

## Active annihilator

Set $E=\operatorname{Ann}^2_S\alpha_0$ and $F=\operatorname{Ann}^3_S\alpha_0$.

First, multiplication by $\alpha_0$ is injective on $S$. Its restriction to $P$ sends $p_i$ to $-\Omega q_i$, so is injective. For $v=\sum_jv_jq_j\in D$, its image is $\sum_i\omega_iq_iv$; independence of the $\omega_i$ implies $q_iv=0$ for every $i$, hence $v=0$. The two images have different $P$-degrees and therefore cannot cancel.

Decompose $\Lambda^2S$ by $P$-degree. The entire $\Lambda^2P$ summand annihilates $\alpha_0$. On the mixed summand,
\[
\alpha_0(p_jq_k)=-\Omega q_jq_k,
\]
so the kernel is the six-dimensional space
\[
G=\left\{\theta_M=\sum_{j,k=1}^3M_{jk}p_jq_k:\ M=M^{\mathsf T}\right\}.
\]
The map on $\Lambda^2D$ sends its three basis vectors to nonzero multiples of the three independent vectors $\omega_i\Xi$, so is injective. Consequently
\[
E=\Lambda^2P\oplus G,\qquad \dim E=3+6=9.
\tag{2}
\]

The map $\alpha_0:\Lambda^3S\to\Lambda^6S$ is a nonzero functional by perfect exterior duality. Hence
\[
\dim F=20-1=19.
\tag{3}
\]
In particular $F$ contains $\Lambda^3P$, $\Lambda^2P\,D$, and $\Lambda^3D$: their products with the bidegree-$(2,1)$ form (1) exceed one of the two three-dimensional factors.

## Active product

The products $\Lambda^3P\,\Lambda^3D$ show
\[
F^2=\Lambda^6S.
\tag{4}
\]
The products $\Lambda^2P\,\Lambda^3D\subset EF$ span $\Lambda^2P\,\Lambda^3D$. For $i\ne j$, the product of $\omega_iq_j\in F$ with $p_iq_i\in E$ is a nonzero multiple of $\Omega q_iq_j$. These span the other bidegree summand of $\Lambda^5S$. Thus
\[
EF=\Lambda^5S,\qquad \dim EF=6.
\tag{5}
\]

It remains to calculate $E^2$. The products $(\Lambda^2P)^2$ vanish, whereas $\omega_i(p_iq_i)=\Omega q_i$ shows
\[
(\Lambda^2P)G=\Lambda^3P\,D.
\tag{6}
\]
This summand has dimension $3$. The remaining summand is $G^2\subset\Lambda^2P\,\Lambda^2D$.

In the bases $(\omega_i)$ and $(\nu_i)$, the coefficient matrix of $\theta_M^2$ is $-2$ times the cofactor matrix of $M$. If $M$ is symmetric, its cofactor matrix is symmetric. Polarization therefore proves that $G^2$ lies in
\[
H=\operatorname{span}\{\omega_i\nu_i,\ \omega_i\nu_j+\omega_j\nu_i:1\le i<j\le3\},
\qquad \dim H=6.
\]
The reverse inclusion can be seen without assuming any rank condition on $M$. Put $d_i=p_iq_i$ and $s_{ij}=p_iq_j+p_jq_i$, all in $G$. For pairwise distinct $i,j,k$, $d_id_j$ is a nonzero multiple of $\omega_k\nu_k$, while $d_is_{jk}$ is a nonzero multiple of $\omega_j\nu_k+\omega_k\nu_j$. These six products span $H$. Thus
\[
E^2=(\Lambda^3P\,D)\oplus H,
\qquad \dim E^2=3+6=9.
\tag{7}
\]

## Nine-dimensional result

Exterior multiplication by $\alpha_0\in\Lambda^3S$ preserves the $K$-degree. Its kernel in active degree $0$ or $1$ is zero; its kernel in active degree $2$ is $E$, in active degree $3$ is $F$, and in active degree $4$ is all $\Lambda^4S$. Therefore
\[
R=E,\qquad
L=F\oplus(EK),\qquad
T=\Lambda^4S\oplus(FK)\oplus(E\Lambda^2K).
\tag{8}
\]
It follows that
\[
\dim R=9,\qquad
\dim L=19+9\cdot3=46,\qquad
\dim T=15+19\cdot3+9\cdot3=99.
\]
Products of (8), separated by $K$-degree and using (4)–(7), give
\[
L^2=\Lambda^6S\oplus(\Lambda^5S\,K)\oplus(E^2\Lambda^2K).
\tag{9}
\]
Each summand is attained: for the last one, arbitrary pure tensors $e\wedge k$ and $e'\wedge k'$ realize $(ee')(kk')$, up to sign. Consequently
\[
\dim L^2=1+6\cdot3+9\cdot3=46.
\]
Finally,
\[
RT\subseteq\Lambda^6S\oplus(EF\,K)\oplus(E^2\Lambda^2K)=L^2,
\]
so $Q=L^2$ and $\dim Q=46$.

This proves equality in the proposed conormal inequality for the stated control. It adds no new reachability claim and does not resolve the general reachable-stratum inequality.
