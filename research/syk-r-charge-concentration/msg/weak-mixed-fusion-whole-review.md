# Whole review of weak and mixed fusion

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_repair_whole_review`. **PASS for both complete sources.** The actual weak-window family, the seventy-dimensional repair, and the all-coefficient endpoint multiplicity obstruction are valid. The final fifty-five-dimensional obstruction, strongness of the displayed mixed coefficient, and a recursively preserved exchange remain unproved.

## Source binding

| Complete source | Frozen SHA-256 |
| --- | --- |
| [Weak window fusion and retained endpoint](weak-window-induction.md) | `88612cf62bc43a9660c813e3efaaab24b3ac6bdb8380d5c85a34259f7a394147` |
| [Mixed compatibility and exchange](mixed-compatibility-exchange.md) | `fe5680114e4162f9254dcaf561801d0c0a33f8a872e4d73bf4adf4b59a8fc082` |

The reviewer read both complete sources and independently reconstructed the exterior actions, quotients, transfer arguments, and scope against the exploration entry, input guide, and fixed [conjecture](../input/conjectures.baseline.tex). The reviewer's earlier [mixed-repair review](mixed-repair-whole-review.md) concerns a different source package. It is disclosed background, not a component review or contribution to these new proofs. No additional reviewer was delegated.

The mixed source was first supplied at hash `683c55a058b967a4d504dc9397b9c15d07479536c13406d99d36bf3e644d72fa`; the author subsequently corrected three displayed `quad` strings to `\quad`, without changing the mathematics. The table above binds the final text. No mathematical correction was required in this review.

Verification was analytic, with direct exterior identities, integer dimension arithmetic, and source-hash checks. No numerical rank trial, coefficient scan, old certificate replay, input edit, aggregate edit, or commit was performed. Only this report was written by the reviewer. The Markdown style skill was used. Historical priority and the underlying accepted finite witnesses were not independently re-investigated.

## Exact weak criterion

For $F=C+zB$, multiplication on representatives gives the actual cone sequence

$$
0\to\operatorname{coker}(B:H_C^{p-q}\to H_C^{p-1})
\to H_F^p\to\ker(B:H_C^p\to H_C^{p+q-1})\to0.
$$

If $C$ has odd-dimensional GCW support $[m,m+q]$, all possible lower violations after adjoining one variable vanish automatically except

$$
H_F^m=\ker(B:H_C^m\to H_C^{m+q-1}).
$$

The only possible upper violation is the dual cokernel of $B:H_C^{m+1}\to H_C^{m+q}$. Thus the displayed bottom injection is necessary and sufficient for the next even-dimensional window $[m+1,m+q]$. A free spectator fails when the old lower endpoint is nonzero. This calculation includes the old incoming boundaries and does not assert existence of an appropriate $B$.

For the three-auxiliary quintic construction, let $M=m_1+m_2$ and use $(B_i,J_i,D_i,T_i)$ for the four actual strong-input groups. The hypotheses are exactly invertible $\Gamma=(\Omega L_1L_2)_*$ and injectivity of $P=(\Omega L_2)_*$ on $K_1\otimes B_2$ and $R=(\Omega L_1)_*$ on $B_1\otimes K_2$. They do not require invertibility of the full square maps $P,R$.

Contracting the old tensor complex gives

$$
\mathcal D=p\Delta(1+h\Delta)^{-1}i,
\qquad d_0h+hd_0=1-ip.
$$

All insertions have positive auxiliary degree. The degree-one component is precisely multiplication by $x_1A_1+x_2A_2+x_3A_3$ on actual old cohomology; all remaining components raise auxiliary degree by at least two.

In total degree $M$, the only source is $B_1\otimes B_2$. Each $A_j$ is injective because composing with $L_1,\Omega,L_2$, respectively, gives $\Gamma$. In degree $M+1$, first consider the auxiliary-degree-zero part $X\oplus Y=(J_1\otimes B_2)\oplus(B_1\otimes J_2)$. Vanishing of the $x_2$ coefficient forces the two separate bidegree components $Gu=0$ and $H_2v=0$. The bottom injections of the $L_i$, which follow from $\Gamma$, identify these kernels as $K_1\otimes B_2$ and $B_1\otimes K_2$. The restricted $P,R$ hypotheses then kill $u,v$. For the auxiliary-degree-one part $\sum x_jz_j$, the equations $A_i z_j=\pm A_j z_i$ have sides in distinct old bidegrees, so injectivity of each $A_i$ kills every $z_j$.

The lowest auxiliary component of a nonzero full cycle therefore cannot occur in either degree. Higher terms cannot cancel its primary image. Lower degrees have no old cohomology, and the incoming transferred degrees are also below $M$. Duality gives the full window $[M+2,M+7]$. Consequently every choice of the higher coefficients $E_{ij},Q$ works once these fixed actual primaries satisfy the stated hypotheses.

## Same-coefficient symplectic calculation

For $C_i=v_i\omega_i^2/2$ on five variables, the relevant cohomology is the literal exterior power in degrees one through four. The kernel of $L_i:\Lambda^2V_i\to\Lambda^4V_i$ is $K_i=P^2W_i$, of dimension five, and

$$
\Lambda^3V_i=L_iB_i\oplus v_iK_i.
$$

With $\omega=ab+cd$, the alternating form defined by $u\omega x=g(u,x)\nu$ has $g(a,b)=g(c,d)=1$. Hence $g(J)=4$ for the matched tensor $J=a_1b_2-b_1a_2+c_1d_2-d_1c_2$. Directly moving the second-factor vectors past the first-factor forms reproduces the source's $\Gamma$ blocks for $\Omega=J+\lambda v_1v_2$: on $W\otimes W$ they are $-\lambda I$ and $-g$, the $v_1v_2$ input maps to $-J$, and the two mixed four-dimensional inputs map by opposite signed identities. Thus the fifteen-dimensional $\ker g$ block is $-\lambda I$, the remaining two-dimensional matrix is

$$
\begin{pmatrix}-\lambda&-1\\-4&0\end{pmatrix},
$$

and the other eight dimensions are invertible. This proves actual invertibility for every $\lambda\ne0$ and rank ten at $\lambda=0$.

The complete $P$ calculation also checks the weaker restrictions. Its source pieces have dimensions $24,6,16,4$ and its map is

$$
(A,B,C,D)\longmapsto(f(A),g_2(B),h(C),\lambda A+k(D)),
$$

where

$$
f(\alpha\otimes y)=-y\wedge\alpha,\quad
g_2(\alpha)=-\sum u\wedge\alpha\otimes z,\quad
h(x\otimes y)=y\wedge x,\quad
k(x)=\sum u\wedge x\otimes z,
$$

with $J=\sum u\otimes z$. The source's signs follow directly from exterior multiplication. The equation $g_2(\alpha)=0$ forces every $u\wedge\alpha=0$ and hence $\alpha=0$. Also $\ker h=\operatorname{Sym}^2W$ and $fk(x)=2\omega\wedge x$ is an isomorphism. Therefore the $(A,D)$ block has rank 28 for $\lambda\ne0$, while $g_2,h$ have ranks six each. This proves rank forty and precisely the ten-dimensional symmetric kernel. At $\lambda=0$, the first block has rank eight, giving total rank twenty. Exchanging the factors proves all corresponding statements for $R$.

The uniform rank bound for arbitrary mixed $\Omega$ is valid. For $P$, keep $L_2$ fixed and use $GL(V_1)$ to carry any full-rank mixed tensor to the displayed invertible tensor. The map $P$ does not involve $L_1$. A change of basis scales the volume form by a nonzero scalar, leaving its actual cohomology unchanged, and transports the exterior multiplication map by isomorphisms. Thus every full-rank mixed tensor gives rank forty. Vanishing of all size-41 minors on this dense open gives rank at most forty for every tensor. The exchanged argument keeps $L_1$ fixed for $R$. No simultaneous conjugation preserving all the mixed construction's coefficients is assumed or needed for these individual rank statements.

On $K_1\otimes W_2$, the $\lambda A$ component is injective; on $K_1\otimes v_2$, $g_2$ is injective into a different target component. Thus the restricted $P$ is injective, as is the exchanged restriction. This independently validates the explicit weak-window seed. It yields GCW13 for arbitrary $E_{ij},Q$, inside an already accepted RC dimension. When all three cubics vanish, the two literal endpoint sectors $x_1(K_1\otimes V_2)$ and $x_3(V_1\otimes K_2)$ have dimension 25 each, are killed by all remaining coefficients, and have no incoming quintic boundary in degree four. Hence $h^4=h^9\ge50$.

## Whole auxiliary-degree-one kernel

The six primary equations at the strong endpoint are exactly the source's equation (13). In the second target component of $P$, identifying each $\Lambda^3W$ through $\omega$ makes $\operatorname{im}g_2$ the antisymmetric six-dimensional subspace of $W\otimes W$. The map $H_2=L_1L_2$ sends $\ker R$ isomorphically onto the symmetric complement. Thus $H_2(\ker R)\cap\operatorname{im}P=0$, and the exchanged intersection is also zero. The equations consequently leave exactly

$$
\mathcal K_1=x_1(K_1\otimes B_2)\oplus x_3(B_1\otimes K_2)
\oplus x_2\bigl(v_1\operatorname{Sym}^2W\oplus v_2\operatorname{Sym}^2W\bigr),
$$

of dimension seventy.

These are literal quartic-only cycles. On the first two parts this uses $\omega_iK_i=0$. On $v_1\operatorname{Sym}^2W$, the $P$ action vanishes by symmetry, while the potentially old-exact $A_3$ action is already literally zero: it is a multiple of $C_1\otimes\sum x\wedge y$ for the symmetric tensor. The exchanged sector has the same property. Therefore the quartic secondary term truly vanishes here; it is not discarded merely because the primary cohomology action vanishes.

The auxiliary-degree-two primary map $T$ has three independent injective columns of dimension 25. Its target $H^6$ has dimension 200, so its actual cokernel has dimension 125 and the stated decomposition into two outer pieces and one middle quotient. The vector cubics give the two independent middle images of dimensions 25 each, disjoint from the middle primary image $L_1B_1\otimes L_2B_2$.

## Explicit repair of the remaining twenty dimensions

For $Z=\beta_1(W)\otimes\Lambda^2W_2$, applying $1\otimes L_2$ and then the actual inverse of $\Gamma$ proves

$$
Z\cap\operatorname{im}A_3=A_3(v_1\otimes W_2)=\mathcal H(W).
$$

In particular the quotient is by this four-dimensional image, not by $W\otimes\mathbf C\omega$. Its formula is

$$
\mathcal H(z)=a\otimes(b\wedge z)-b\otimes(a\wedge z)
+c\otimes(d\wedge z)-d\otimes(c\wedge z).
$$

The actual $\theta_{21}=\omega_1a_2+(b_1c_1)b_2$ gives, up to one global sign, $f_\theta=(I\otimes(\_\wedge a)+A\otimes(\_\wedge b))$ on $\operatorname{Sym}^2W$, where $A(a)=c$, $A(d)=b$, and $A(b)=A(c)=0$. This follows from $x\wedge bc=\omega\wedge A(x)$.

All six column equations in the source were independently reconstructed. In the order $ab,ac,ad,bc,bd,cd$, the columns of $f_\theta(X)$ are

$$
(-X_b+AX_a,\ -X_c,\ -X_d,\ -AX_c,\ -AX_d,\ 0),
$$

and those of $\mathcal H(pa+qb+rc+sd)$ are

$$
(-pa-qb,\ -rb+pd,\ -sb-pc,\ ra+qd,\ sa-qc,\ -rc-sd).
$$

Equality first forces $r=s=0$. It then gives $X_c=-pd$, $X_d=pc$, so symmetry in characteristic zero forces $p=0$. The fourth column forces $q=0$. Finally $X=x\,aa+y(ab+ba)+t\,bb$ and the first column becomes $xc-ya-tb=0$, forcing $X=0$. This proves injection of the ten-dimensional source into the actual quotient $Z/\mathcal H(W)$. The exchanged coefficient $\theta_{12}$ proves the other injection.

The two cross actions lie in the middle spaces $L_1B_1\otimes v_2\Lambda^2W_2$ and $v_1\Lambda^2W_1\otimes L_2B_2$. Decomposing $\Lambda^2W_i=\mathbf C\omega_i\oplus K_i$ shows that these are already removed by the primary image and the fifty vector-repair images. The two new ten-dimensional images instead occupy different outer summands. Therefore the same actual coefficients give an injection $\mathcal K_1\to\operatorname{coker}T$ on all seventy dimensions.

A higher lift of a degree-four class leading in auxiliary degree one can change this residual only by the primary image from auxiliary degree two. An auxiliary-degree-three source would require old cohomology in degree one, which is zero. Since the original representatives are literal quartic-only cycles, the secondary obstruction just computed includes the whole operation on this sector. Thus no nonzero class with such a leading component survives. This says nothing yet about a source leading in auxiliary degree zero.

## Invariant restriction and the final dimension

The six invariant cubics listed in the mixed source exhaust the diagonal $Sp(W)$ invariants: they consist of one scalar vector $v_i$ times the three invariant quadratics $\omega_1,J,\omega_2$. The central element $-I$ excludes the other odd-$W$ components.

On the twenty-dimensional $x_2$ sector, every $E_{12},E_{23},Q$ term vanishes by repeated auxiliary variables. The invariant $\omega_i$ residuals belong to $\operatorname{im}T$: on the corresponding symmetric bottom tensor, the $J$ contractions of $A_1,A_3$ vanish, leaving exactly their $\lambda v_1v_2$ contributions. The two remaining $J$ terms factor through one linear combination of the two copies of $\operatorname{Sym}^2W$, so their rank is at most ten. Residuals in $\operatorname{im}T$ can be cancelled by an auxiliary-degree-two correction; all cubic and top coefficients vanish on that correction. There are no incoming degree-four boundaries. Thus the invariant restriction leaves at least ten actual endpoint classes even with the other coefficients unrestricted. The explicit noninvariant coefficient escapes precisely this restriction.

The remaining fifty-five-dimensional source is also correctly counted from actual transfer. In total degree four, the primary blocks on auxiliary degrees zero, one, and two have ranks $75,230,75$. The auxiliary-degree-zero primary kernel $\mathcal K_0$ has dimension 125 and pairs perfectly with $\operatorname{coker}T$. The middle primary cokernel is dual to the seventy-dimensional $\mathcal K_1$.

The secondary map from $\mathcal K_0$ to that middle cokernel is the transpose of the established injection $\mathcal K_1\to\operatorname{coker}T$. This follows from the filtered exterior Poincare pairing. More concretely, for a representative $u_0$ of $\mathcal K_0$, choose an auxiliary-degree-one primitive $v$ that cancels $\delta_1u_0$. Its contribution to the secondary residual is $\delta_1v$. Pairing this with a literal $k_1$ gives zero after moving $\delta_1$ onto $k_1$, since $\delta_1k_1=0$. The remaining actual cubic term is the transposed repair already computed. Hence this secondary restriction is surjective of rank seventy, leaving $125-70=55$. The last induced operation contains the physical top quadratic and the cubic-dependent homotopy terms. Its nondegeneracy is not supplied by the dimension count, and no arbitrary matrix was introduced to replace it.

## Top-auxiliary multiplicity and fixed RC

Let $C_0$ be any actual odd $q$-form with first occupied cohomology degree $M$ and $E=H_{C_0}^M$. For any $0\le s<q$ and any perturbation with strictly positive auxiliary degree, multiplication by the top auxiliary volume gives a well-defined map

$$
E\otimes\Lambda^sX\longrightarrow H_{C_0+\Delta}^{M+s}.
$$

Its representatives are literal cycles, and old boundaries remain boundaries. In the transferred complex, every perturbation insertion vanishes on this top sector, while the complete incoming source has degree $M+s-q<M$ and is zero. The perturbed inclusion equals the original inclusion there because its first perturbation insertion already vanishes. Thus the map is injective, with its full multiplicity and every higher operation accounted for. This argument includes $s=0$ and makes no restriction on the positive-auxiliary coefficients, including the auxiliary-linear ones.

For two odd-dimensional GCW inputs with nonzero lower endpoints, write $n_i=2m_i+q$ and endpoint dimensions $\varepsilon_i>0$. Actual Künneth gives $M=m_1+m_2$ and bottom dimension $\varepsilon_1\varepsilon_2$. The protected class has

$$
p=M+s,\qquad N=2M+2q+s,\qquad
h_F^p\ge\varepsilon_1\varepsilon_2,\qquad N-2p=2q-s>q.
$$

It is in a nonzero-index residue. For even $s$, $N$ is even. For odd $s$, its distance below the lower endpoint of the unique zero-index residue is $(q-s)/2$, an integer strictly between zero and $q$. It is therefore not congruent to that endpoint modulo $q$. Thus every member of this prescribed family violates the fixed RC profile, as well as GCW; this is not a generic counterexample in the full coefficient space.

Applying this to two thirteen-variable zero-cubic members above, with $q=5,s=3$, gives $N=29$ and $h^{11}=h^{18}\ge2500$, outside the window $[12,17]$ in a nonzero-index residue. The physical degree-six incoming exterior space is not omitted: its effect is already included in the actual old cohomology and exact transfer.

For arbitrary bottom degrees $b_i$ and widths $c_i=n_i-2b_i$, the same degree is below the window exactly when $s<c_1+c_2-q$, under the indispensable premise $s<q$. One weak endpoint-bearing input and one strong input have widths $q,q-2$; with $s=q-2$, their protected class is only at the allowed endpoint. Therefore a strong-anchor construction remains outside this exclusion, without being proved viable.

The proven positive statements stay within the already accepted thirteen-variable RC case. The seventy-dimensional endpoint repair is partial, and the fixed-family twenty-nine-variable failure is a genuine nonzero-index obstruction to that family alone. Neither source proves a complete strong fusion, a cubic output isomorphism, either direction of two-property exchange, or full generic RC.
