# The complete antisymmetric lift at the shifted boundary

Date: 2026-11-01. Status: the all-label boundary lift theorem below has a complete derivation. It concerns the auxiliary scalar-shift family, not an allowed deformation of the alternating ternary net. Its transfer to the original matched point is proved separately in the [actual lift-parity theorem](depth-zero-lift-parity.md). No finite physical-parameter enumeration is used.

The [entry](../ENTRY.md) was reread in full. The exact [shifted first-factor rank theorem](depth-zero-shifted-first-factor.md), [shifted Casimir compression](depth-zero-casimir-compression.md), and [complete kernel embedding](depth-zero-next-embedding.md) are used below. The manuscript follows the repository Markdown style.

## The actual boundary operator

Write $n=2h$, with $c\ge2$ and $h\ge2c-1$. Let $A=(a_0,a_1)$ be an auxiliary spinor of degree $n$, let $E=(e_0,e_1)$ be the old body spinor, and let $U=(u_0,u_1)$ be the new body spinor. Put

$$
D=E_{UE}=u_0\partial_{e_0}+u_1\partial_{e_1},
\qquad p_A=[UA]=u_0a_1-u_1a_0,
$$

$$
\Delta_{AE}=\partial_{a_0}\partial_{e_1}
-\partial_{a_1}\partial_{e_0}.
$$

The literal matched first factor and its scalar shift are

$$
\Omega_A=hD+p_A\Delta_{AE},
\qquad
\Omega_{A,\zeta}=\Omega_A-\zeta D.
\tag{1}
$$

For example, at $U=(1,0)$, equation (1) reads

$$
\Omega_{A,\zeta}
=(J_{Az}-\zeta)\partial_{e_0}+F_A\partial_{e_1}.
$$

At the boundary $\zeta=h-c$ it becomes

$$
\boxed{\Omega_{A,h-c}=cD+p_A\Delta_{AE}.}
\tag{2}
$$

The two factors in the product use the same shift. Their complete critical source and target are

$$
V\otimes V\otimes
\operatorname{Sym}^{c+1}E\otimes\operatorname{Sym}^{c-1}U,
\quad
V\otimes V\otimes
\operatorname{Sym}^{c-1}E\otimes\operatorname{Sym}^{c+1}U,
\tag{3}
$$

where $V=\operatorname{Sym}^n\mathbb C^2$. The source has not been replaced by free body coefficients.

The boundary next-kernel embedding simplifies to

$$
\boxed{Y_A=p_A^c E_{EA}^{\,c}.}
\tag{4}
$$

Indeed, in the normal-order formula at $U=(1,0)$, one has
$(J_{Az}-\zeta-c)_i=(J_{Az}-h)_i=(-1)^i a_1^i\partial_{a_1}^{,i}$.
Substitution gives $a_1^c(e_0\partial_{a_0}+e_1\partial_{a_1})^c$, proving (4) by equivariance.

## A constant-rank bundle matrix

Use the surface

$$
X=\mathbb P^1_\xi\times\mathbb P^1_U,
$$

where $\xi=(\xi_0,\xi_1)$ is dual to the old spinor. The partial apolar transpose in the old spinor replaces $\partial_{e_i}$ by multiplication by $\xi_i$. Thus (2) is represented by the bundle map

$$
\mathcal A:V\otimes\mathcal O_X
\longrightarrow V\otimes\mathcal O_X(1,1),
$$

$$
\boxed{\mathcal A=c\delta+p_A\mathcal V_A,
\quad
\delta=u_0\xi_0+u_1\xi_1,
\quad
\mathcal V_A=\xi_1\partial_{a_0}-\xi_0\partial_{a_1}.}
\tag{5}
$$

Set $q_A=\xi_0a_0+\xi_1a_1$. Then

$$
\mathcal V_Ap_A=-\delta,
\qquad
\mathcal V_Aq_A=0.
$$

When $\delta\ne0$, the linear forms $p_A,q_A$ are independent, and

$$
\mathcal A(p_A^kq_A^{n-k})
=(c-k)\delta\,p_A^kq_A^{n-k}.
\tag{6}
$$

Exactly one eigenvalue vanishes. On the divisor $\delta=0$, $p_A,q_A$ become proportional and $\mathcal A=p_A\mathcal V_A$. The nonzero constant vector field $\mathcal V_A$ annihilates $p_A$; in an auxiliary coordinate independent of $p_A$, this is a single nilpotent Jordan string on $\operatorname{Sym}^n\mathbb C^2$. Its rank is again $n$, and its kernel is the line spanned by $p_A^n$.

Consequently (5) has rank $n$ everywhere on $X$. Its kernel is the line subbundle

$$
\boxed{\mathcal K=\mathcal O_X(c-n,-c),
\qquad
\mathcal K\hookrightarrow V\otimes\mathcal O_X,
\quad1\longmapsto p_A^cq_A^{n-c}.}
\tag{7}
$$

The section in (7) never vanishes as an auxiliary polynomial, including on $\delta=0$. Thus this is a bundle kernel, with no discarded torsion on the diagonal divisor.

## The tensor kernel and its exchange sign

Apply the same bundle map to the two auxiliary factors. Let

$$
\mathcal P=\mathcal A\otimes\mathcal A:
V\otimes V\otimes\mathcal O_X
\longrightarrow V\otimes V\otimes\mathcal O_X(2,2),
\qquad
\mathcal Q=\ker\mathcal P.
$$

Constant rank permits local splittings. Fibrewise,

$$
\mathcal Q=(\mathcal K\otimes V)+(V\otimes\mathcal K),
\qquad
(\mathcal K\otimes V)\cap(V\otimes\mathcal K)=\mathcal K^{\otimes2}.
$$

This gives the exact bundle sequence

$$
\boxed{
0\longrightarrow\mathcal K^{\otimes2}
\xrightarrow{\,u\mapsto(u,-u)\,}
(\mathcal K\otimes V)\oplus(V\otimes\mathcal K)
\xrightarrow{\,(s,t)\mapsto s+t\,}
\mathcal Q\longrightarrow0.}
\tag{8}
$$

Auxiliary exchange interchanges the two middle summands. On the displayed copy of $\mathcal K^{\otimes2}$ it therefore acts by **minus** the ordinary interchange of the two line factors: $(u,-u)$ is sent to $(-u,u)$. The ordinary interchange of two equal one-dimensional factors is the identity. Hence the exchange action on the first term of (8) is exactly $-1$.

This sign is supplied by the actual kernel sequence. It has not been inferred from a reflection eigenvector of a different matrix.

## The critical cohomology and exhaustion

Twist (8) by

$$
\mathcal L=\mathcal O_X(-c-3,c-1).
\tag{9}
$$

Serre duality in the first projective factor, with the factorial apolar normalization, identifies

$$
H^1(X,\mathcal L)
\cong\operatorname{Sym}^{c+1}E\otimes\operatorname{Sym}^{c-1}U.
$$

Multiplication by $\xi_i$ on this cohomology is exactly the transpose of multiplication on the dual binary polynomial space, hence the old-spinor derivative $\partial_{e_i}$. Multiplication by $u_i$ remains the ordinary new-spinor multiplication. Thus

$$
H^1(\mathcal P\otimes\mathcal L)
$$

is the literal two-factor product on the full source and target (3), up to the same fixed apolar identifications on both sides. These identifications do not alter auxiliary exchange.

The two middle terms of (8), after twisting, contain the line bundle

$$
\mathcal K\mathcal L=\mathcal O_X(-n-3,-1).
$$

It has no cohomology in any degree. Therefore the connecting map gives an equivariant isomorphism

$$
\boxed{
H^1(X,\mathcal Q\mathcal L)
\cong H^2(X,\mathcal K^{\otimes2}\mathcal L).}
\tag{10}
$$

Here

$$
\mathcal K^{\otimes2}\mathcal L
=\mathcal O_X(c-2n-3,-c-1).
$$

By the two projective-line cohomology calculations,

$$
H^2(X,\mathcal K^{\otimes2}\mathcal L)
\cong
\operatorname{Sym}^{2n-c+1}\mathbb C^2
\otimes\operatorname{Sym}^{c-1}\mathbb C^2
\cong\bigoplus_{T=n-c+1}^{n}R_T.
\tag{11}
$$

Every constituent in (11) has auxiliary exchange $-1$ by (8). Its total dimension is

$$
\sum_{T=n-c+1}^{n}(2T+1)=c(2n-c+2).
\tag{12}
$$

The sequence
$0\to\mathcal Q\mathcal L\to V\otimes V\otimes\mathcal L\to\operatorname{im}(\mathcal P)\mathcal L\to0$
injects $H^1(\mathcal Q\mathcal L)$ into the critical source cohomology. Indeed the image bundle is a subbundle of
$V\otimes V\otimes\mathcal O_X(-c-1,c+1)$,
whose $H^0$ vanishes. Its image lies in the kernel of the full product cohomology map.

Finally, at equal shifts $a=b=h-c$, the already established tridiagonal $J_c(a,a)$ is the **entire** total-weight-$n-c+1$ Casimir block in $R_h\otimes R_h$. Its magnetic indices are $h-c+1,\ldots,h$. Its roots are precisely

$$
T(T+1),\qquad n-c+1\le T\le n.
$$

The [shifted first-factor theorem](depth-zero-shifted-first-factor.md) retains critical injection and next surjection at this boundary. The actual crossed-kernel correspondence consequently gives the full unrestricted product kernel dimension (12), with one copy of each displayed $R_T$. The injected subspace (10) already has exactly this dimension. It therefore exhausts that kernel; possible additional cohomological contributions are excluded here by this exact dimension equality.

**Boundary lift theorem.** At $\zeta=h-c$, the complete two-factor product kernel is

$$
\boxed{
\ker(\Omega_{A,h-c}\Omega_{B,h-c})
=\bigoplus_{T=2h-c+1}^{2h}R_T,
\qquad
\tau\big|_{\ker}=-I.}
\tag{13}
$$

Thus every one of the $c$ crossed roots at the shifted boundary has its actual unique critical lift in the antisymmetric auxiliary square.

## The subsequent formal transport

Equation (13) is a full boundary result, with actual source, target, kernel and auxiliary exchange. The shift $-\zeta D$ is scalar in the auxiliary space, so it is not an allowed alternating-net direction.

At fixed finite $h$, varying $\zeta$ moves the real roots away from the discrete spin values $T(T+1)$. A continuous finite-dimensional kernel along such a root branch cannot be assumed. The separate [formal highest family](depth-zero-formal-highest.md), [universal crossing identity](depth-zero-formal-crossing.md), and normalized exchange action supply the required transport. The completed [lift-parity theorem](depth-zero-lift-parity.md) proves the original antisymmetric-lift formula. A nonzero actual spin-two normal and generic all-label injection remain unproved.
