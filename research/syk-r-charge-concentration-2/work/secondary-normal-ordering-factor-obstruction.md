# Normal ordering does not remove the factor-family kernel

Date: 2026-10-27. Author: Lacia.

## Result and limitation

A real primitive coefficient of Hodge weights $\pm1$ can have an invertible Hermitian normal-ordered operator on every central occupation sector while its exterior secondary complex has nonzero isotropic derivatives of exact kernel curves. Both properties hold for the same coefficient on a nonempty open of one explicitly specified real coefficient family.

The family has a common real linear factor and fails the ordinary lower gap. Thus this does not obstruct a construction that uses the generic lower gap. It shows that normal-ordered adjointness and central operator invertibility cannot replace the missing link to the exterior cycle equations, even when those equations are retained exactly.

The unit entry was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Paired primitive coefficient

Put

$$
q=2p+5,\qquad p\ge2,\qquad
W=D\oplus V,\qquad
\operatorname{rank}D=1,\qquad
\operatorname{rank}V=m=3p+5,
\qquad r=p+2.
\tag{1}
$$

Here rank denotes half the dimension. Write $L=L_D+L_V$. On $V$, take real Darboux pair forms $z_i=e_if_i$ and set

$$
\mathcal P_r=
\left\{P\in\mathbb R[z_1,\ldots,z_m]/(z_i^2):
\deg P=r,\quad \sum_{i=1}^m\partial_{z_i}P=0\right\}.
\tag{2}
$$

The derivative in (2) is Boolean lowering on the squarefree basis. Thus $A=P(z)$ is a real primitive form of bidegree $(r,r)$ and exterior degree $2r$.

Choose a nonzero real vector $u=x+y$ in $D$, where $x,y$ are conjugate rotation eigenvectors. For every $P\in\mathcal P_r$,

$$
\eta=uA
\tag{3}
$$

is a real primitive coefficient of degree $q$ and Hodge weights $\pm1$. Primitivity follows from (2) and the absence of the distinguished pair from $A$.

## Exact normal-ordered operator

On the fermionic space $\mathcal F_V=\Lambda X_V$, let $a_i$ be exterior creation and $a_i^*$ its Hermitian adjoint. Set $N_i=a_i a_i^*$, the commuting orthogonal occupation projections. Up to a fixed nonzero phase determined by the Darboux convention, the normal-ordered operator of $A$ is

$$
\widehat A=P(N_1,\ldots,N_m).
\tag{4}
$$

This operator is Hermitian because $P$ is real. It also agrees with the centered Clifford prescription for this primitive paired coefficient: that prescription replaces $z_i$ by $N_i-\tfrac12$, up to the same phase. The ordinary multilinear polynomial representing $P$ satisfies

$$
\left(\sum_i\partial_{z_i}\right)P=0,
\qquad P(z+t\mathbf1)=P(z).
$$

The first identity is the literal polynomial version of (2), and the second follows by differentiating in $t$. Therefore

$$
P(N_1-\tfrac12,\ldots,N_m-\tfrac12)=P(N_1,\ldots,N_m).
\tag{5}
$$

In the occupation basis $x_I$, equation (4) is diagonal:

$$
\widehat A x_I=P(\mathbf1_I)x_I.
\tag{6}
$$

For every subset $I$ with $r\le |I|\le m-r$, this eigenvalue is a nonzero linear functional on $\mathcal P_r$. Indeed, choose $r$ distinct indices $i_a\in I$ and $r$ distinct indices $j_a\notin I$. The paired polynomial

$$
P_I(z)=\prod_{a=1}^r(z_{i_a}-z_{j_a})
\tag{7}
$$

is harmonic for Boolean lowering, because the two derivatives on each factor cancel. It satisfies $P_I(\mathbf1_I)=1$.

Removing the finitely many proper evaluation hyperplanes therefore gives one nonempty real Zariski open on which

$$
\boxed{
\widehat A:\Lambda^kX_V\xrightarrow{\sim}\Lambda^kX_V
\quad\text{for every }p+2\le k\le2p+3.
}
\tag{8}
$$

This is a uniform incidence argument, with no listing of occupation states or evaluation of finite exterior instances.

On the distinguished factor, the real vector $u$ has a Hermitian Clifford operator $\gamma(u)$ with $\gamma(u)^2$ a positive scalar. It commutes with the even operator (4). Consequently, after one fixed overall phase, the normal-ordered operator of the same coefficient (3) is

$$
\widehat\eta=\gamma(u)\widehat A.
\tag{9}
$$

It is Hermitian and invertible on

$$
\Lambda X_D\otimes
\bigoplus_{k=p+2}^{2p+3}\Lambda^kX_V.
\tag{10}
$$

Its square is therefore positive definite on (10). This is an operator statement; no identification with the exterior differential's Laplacian is made.

In particular, this includes the remaining-pair occupation degrees $2p+1$ and $2p+2$ that occur in the extreme normal-ordered coefficient action discussed for the secondary source.

## The same coefficient retains actual kernel motion

Split $V=F\oplus U$ with symplectic ranks $2p+1$ and $p+4$, and let $c$ be the product of all $X_F$ generators. For every paired coefficient $A$ in (2),

$$
Ac=c\,A|_U.
\tag{11}
$$

Every monomial using a pair of $F$ vanishes against $c$. If $L_U(t)=L_U+tB$ is symplectic near zero, central Lefschetz gives

$$
z_A(t)=\bigl(L_U(t)^p:E_U^4\to E_U^{2p+4}\bigr)^{-1}(A|_U),
\qquad d_A(t)=uc\,z_A(t).
\tag{12}
$$

The same fixed coefficient and source satisfy

$$
\boxed{
L(t)^p d_A(t)=\eta c,\qquad \eta d_A(t)=0.
}
\tag{13}
$$

The second equation uses the literal factor $u^2=0$. In particular all derivatives remain actual cycles.

Fix a nonzero $M\in\Lambda^2X_U$ and the real direction $B=M+\kappa M$. The $Y$-degree-one component of $d_A'(0)$ is linear in $A$. It is not identically zero on the paired primitive space (2): the [positive primitive completion](secondary-actual-derivative-edge.md#positive-edge-channel) is paired and gives

$$
(d_A'(0))_1=-pL(xcM)\ne0.
\tag{14}
$$

Thus nonvanishing of this component is another nonempty Zariski open in the same coefficient space. It intersects the open in (8); the real coefficient space is Zariski dense in its complexification. No intersection between different coefficient families is being assumed.

For a coefficient in this intersection, the [actual kernel-curve argument](secondary-actual-derivative-edge.md#nonzero-isotropic-quotient-derivative) proves

$$
\boxed{
[d_A'(0)]\ne0\text{ in }H_\eta^{q+1}/K_L,
\qquad B_L(d_A'(0),\kappa d_A'(0))=0.
}
\tag{15}
$$

The nonzero edge in (14) cannot occur in $K_L$ or in a boundary. The Hermitian value vanishes because both full derivatives in (15) contain the same real factor $u$.

Equations (8)--(10) and (13)--(15) therefore coexist for one actual coefficient. Normal-ordered central invertibility does not eliminate the exterior kernel motion. The limitation remains explicit: $\eta u=0$ in degree one, so this family never enters the ordinary lower-gap open required for the generic secondary problem. A useful normal-ordering argument must additionally exploit that gap and establish an identity linking its operator to the actual exterior cohomological pairing.
