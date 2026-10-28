# Polynomial factorization of the even conductor

Date: 2026-10-28. Status: the exact polynomial factorization, low-type repair restriction, and complete retained ambiguity below are proved. They do not exclude the remaining zero-remainder classes. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. This is a new continuation of [the truncation conductor](conormal-truncation-conductor.md). It does not revisit the completed spectator closure or the direct Bessel-bridge obstruction. The collision branch retains evaluation of the pairing and its actual sparse-net witness.

## Fixed body and actual scalar net

Keep $h\ge2$, $q=2h+1$, $S=\mathbb C[x_1,x_2,x_3]$, and the same actual Pfaffian net $\Omega,P$. Work on the established open where the scalar and pure-factor resolutions are exact and $I=(P)$ satisfies $I^2=\mathfrak m^{2h}$. The arguments below use that actual polynomial resolution; they do not require an auxiliary spin decomposition after the net is changed.

Fix an even body channel

$$
b=2c,\qquad s=h+1-a-2c\ge0.
$$

Write its actual first Cartan map as

$$
R_B:S(-s-1)\otimes U_1\longrightarrow S\otimes U_0.
$$

The complete body module, not the free presentation alone, is its cokernel. The next and last maps are $\mathscr D_B$ and $\alpha_B$. Their first additional syzygy degree is $b+1=2c+1$.

Put

$$
j=s+c=h+1-a-c,\qquad
\Gamma(Z)=\Omega Z-Z^{\mathsf T}\Omega.
\tag{1}
$$

A next-scalar-Tor class in this channel is represented by a matrix $Y$ of physical body degree $2h+2$ with $Y\Omega=0$ in the actual body. Choose a polynomial lift

$$
\widetilde Y\in S_j\otimes\operatorname{End}U\otimes U_0.
$$

Its unique first Cartan jet is

$$
L_Y\in S_c\otimes\operatorname{Sym}^2U\otimes U_1,
\qquad
R_B L_Y=\Gamma(\widetilde Y^{\mathsf T}).
\tag{2}
$$

The uniqueness follows from $c<2c+1$, so the next body syzygy is absent at this lifting degree. The exact eligibility condition from the conductor theorem is

$$
P^{\mathsf T}L_YP=0.
\tag{3}
$$

## Complete polynomial eligibility factorization

The actual linear resolution of $I^2=\mathfrak m^{2h}$ gives two exact polynomial statements:

$$
P^{\mathsf T}LP=0
\quad\Longleftrightarrow\quad
L=\Gamma(Z),
\tag{4}
$$

and

$$
\Gamma(A)=0
\quad\Longleftrightarrow\quad
A=X\Omega+\lambda I_U,
\qquad X^{\mathsf T}=-X.
\tag{5}
$$

The second decomposition is unique over S. If $X\Omega=\lambda I_U$, multiplication by the nonzero polynomial P gives $\lambda=0$; over the fraction field a skew X annihilating a codimension-one image has rank at most one, hence is zero.

Combining (2)--(5), eligibility is equivalent to the literal factorization

$$
\boxed{
\widetilde Y^{\mathsf T}
=X\Omega+\lambda I_U+R_BZ,
}
\tag{6}
$$

with the exact coefficient degrees

$$
\begin{aligned}
X&\in S_{s+c-1}\otimes\Lambda^2U\otimes U_0,\\
\lambda&\in S_{s+c}\otimes U_0,\\
Z&\in S_{c-1}\otimes\operatorname{End}U\otimes U_1.
\end{aligned}
\tag{7}
$$

Negative-degree spaces are zero. Indeed (4) writes $L_Y=\Gamma(Z)$, and then $\Gamma(\widetilde Y^{\mathsf T}-R_BZ)=0$ gives (6). Conversely applying $\Gamma$ to (6), using the actual commutation of its auxiliary matrix action with $R_B$, recovers (2) with $L_Y=\Gamma(Z)$, hence (3).

Equation (6) is a polynomial factorization before body quotienting. Its scalar term projects to the unique actual conductor remainder. The last term is not discarded.

## A zero remainder has Pfaffian repair only in three body types

Suppose the conductor remainder vanishes in $(A\otimes_S\mathcal B)_{2h+2}$. At the polynomial presentation level, this says precisely

$$
\lambda=P^{\mathsf T}v+R_Bw,
\tag{8}
$$

where

$$
v\in S_{j-h}\otimes U\otimes U_0
=S_{1-a-c}\otimes U\otimes U_0,
\qquad
w\in S_{c-1}\otimes U_1.
\tag{9}
$$

Thus a Pfaffian correction can occur only when $a+c\le1$: the invariant type $(a,c)=(0,0)$, the type $(1,0)$, or the primitive two-form type $(0,1)$. This is a consequence of the actual graded source, not an assumption that higher body channels have no incoming relations.

Use the literal one-factor identity

$$
Pv^{\mathsf T}=\alpha_v\Omega+(P^{\mathsf T}v)I_U.
$$

The canonical change $Y\mapsto Y-vP^{\mathsf T}$, accompanied by $X\mapsto X-\alpha_v$ and absorption of $wI_U$ into Z, turns (6) into

$$
\boxed{
\widetilde Y^{\mathsf T}=X\Omega+R_BZ.
}
\tag{10}
$$

For every higher body type $a+c\ge2$, the v space in (9) is zero, so only the literal body-relation correction is available. In particular, for $c=0$ and $a\ge2$, a zero scalar remainder already has $\lambda=0$ as a polynomial, since even the w space is absent.

After (10), the actual cycle equation still says

$$
\Omega X\Omega=0\quad\text{in the body module}.
\tag{11}
$$

It does not say that $\Omega X\Omega$ is zero as a polynomial. Replacing (11) by polynomial vanishing would erase precisely the body relation that can carry the residual class.

## The remaining ambiguity is exactly the incoming body quotient

Fix the polynomial lift $\widetilde Y$ and the gauge with scalar term zero. Suppose two pairs $(X,Z)$ give (10). Their difference satisfies

$$
\Delta X\,\Omega+R_B\Delta Z=0.
$$

Applying $\Gamma$ and using injectivity of $R_B$ on coefficient degree c gives $\Gamma(\Delta Z)=0$. By (5),

$$
\Delta Z=W\Omega+uI_U,
\quad
W\in S_{c-2}\otimes\Lambda^2U\otimes U_1,
\quad u\in S_{c-1}\otimes U_1.
$$

Substitution gives
$(\Delta X+R_BW)\Omega+(R_Bu)I_U=0$.
Polynomial uniqueness in (5) gives $\Delta X=-R_BW$ and $R_Bu=0$. The latter first Cartan map is injective in degree $c-1$, so $u=0$. Therefore the complete ambiguity is

$$
\boxed{(X,Z)\longmapsto(X-R_BW,\ Z+W\Omega),
\qquad W\in S_{c-2}\otimes\Lambda^2U\otimes U_1.}
\tag{12}
$$

The quotient of X by this ambiguity is exactly its actual incoming body quotient: its coefficient degree is $s+c-1$, and subtracting the first relation degree $s+1$ leaves $c-2$. A change of the initial body lift $\widetilde Y$ is absorbed into Z. The canonical gradient changes in the three low types remain those of (8)--(9).

Thus the linear $I^2$ syzygies factor the eligible class completely, but their factorization stops at the actual $X\Omega$ term and the quotient (12). They do not produce an induction lowering c. Setting W or $R_BZ$ to zero without a separate argument would replace the body module by its free presentation.

## Why ordinary saturation cannot finish this factorization

The companion [saturation theorem](even-conductor-saturation.md) proves that

$$
\operatorname{Sym}^2_S I\cong I^2,\qquad
I^k=\mathfrak m^{kh}\quad(k\ge2),\qquad
\overline I=\mathfrak m^h.
$$

It also computes the ordinary Rees conductor and shows that the first ordinary body syzygetic defect already vanishes in the critical total degree. Nevertheless the next derived term
$\operatorname{Tor}_1(I^2,\mathcal B)_f=\operatorname{Tor}_2(T,\mathcal B)_f$
is nonzero in every even Cartan channel, with the last Cartan quotient retained. These statements explain exactly why ordinary syzygeticity, integral closure, or saturation cannot delete the remaining term in (10)--(12).

The actual scalar net remains essential. The completed [matched compound calculation](spin-compound-cokernel.md#an-infinite-exact-zero-family) already contains an infinite structured family of noncanonical even kernels. Therefore a universal exclusion based only on the common ideal-power identities would be false. This is a scope observation using the saved result, not a new finite-instance calculation or a generic counterexample.

An alternative actual sparse net can be inserted into (2)--(12) by using its literal $\Omega,P$. The fixed body Cartan maps and every degree in (7), (9), and (12) stay unchanged. No auxiliary spin-channel decomposition is transferred to that different net. A successful divisibility argument for such a net must control (11) modulo (12), or prove that the surviving X gives a canonical class; the linear-product relation alone does neither.

## Research boundary

This note supplies a complete polynomial normal form for every eligible zero-remainder even class, identifies exactly where scalar Pfaffian repair is possible, and retains the full incoming body ambiguity. The remaining even class is not excluded. The unresolved operation is actual-net control of (11) in the quotient (12), together with the already specified low-type gradient corrections.

No full compound theorem, RC conclusion, numerical rank calculation, finite parameter enumeration, RESULT edit, or commit is asserted.
