# Generator degree in the full BGG and Tate object

Date: 2026-10-28. Status: the derived-morphism identity, cone independence, actual central Tate differential, and degree limitation below are proved; independent review is pending. A uniform bottom-two-degree generator theorem is not obtained. The new generator upper bound used in the first-wall specialization belongs to the [companion socle note](generic-generator-socle.md).

The [entry](../ENTRY.md) and [generator-width implication](generation-width-bound.md) were read in full. This note keeps the full derived BGG object and its actual morphisms. It does not repeat the pushforward-table argument or use a coefficient-saturation shortcut.

## Setup and exact generator detector

Let $q\ge3$ be odd, let $E=\Lambda V$ with $\dim V=N\ge q$, and let $0\ne C\in\Lambda^qV$. Put

$$
I=(C),\qquad Z=\operatorname{Ann}_E(C),\qquad
H=Z/I,\qquad Q=E/I.
\tag{1}
$$

Let $\mathfrak m=E^{\ge1}$ and denote the minimal-generator space of any graded module $M$ by

$$
G(M)=M/\mathfrak mM.
\tag{2}
$$

Use the positive-grading BGG functor $\mathcal L$ of the [endpoint note](exterior-bgg-endpoint.md), and set

$$
\mathcal A_d=\mathcal O_{\mathbb P(V)}(d)[-d]
=\mathcal L(\mathbb C(-d)).
\tag{3}
$$

**Lemma.** If the top exterior degree annihilates a finite graded module $M$, then

$$
\boxed{
G(M)^d{}^*
\simeq
\operatorname{Hom}_{D^b(\mathbb P(V))}
\bigl(\mathcal L(M),\mathcal A_d\bigr).
}
\tag{4}
$$

There is no quotient by maps through free modules on the left side.

**Proof.** The ordinary graded module Hom from $M$ to $\mathbb C(-d)$ is $G(M)^d{}^*$. If a map factors as $M\to P\to\mathbb C(-d)$ through graded free $P$, its first image is annihilated by $E^N$ and therefore lies in $\mathfrak mP$. The second map kills $\mathfrak mP$, so the composite is zero. The stable BGG equivalence now gives (4). Its precise kernel statement is proved in [Coandă, Theorem 4.4](https://arxiv.org/pdf/0811.3854v5#page=18). $\square$

The lemma applies to all four modules in (1). The top degree kills $I$ and $Z$ because they have positive degree. Nondegeneracy of top-wedge pairing supplies a form $D$ with $CD$ equal to a nonzero volume form, so $E^N\subset I$ and the top degree also kills $Q$ and $H$.

The analogous factorization argument for maps $\mathbb C(-d)\to M$ is also exact: their image in any intermediate free module lies in its socle, and the map out kills that socle when $E^NM=0$. Consequently, for the selfdual actual $H$,

$$
G(H)^d{}^*\simeq\operatorname{Soc}(H)^{N-d}
\simeq
\operatorname{Hom}_{D^b(\mathbb P(V))}
\bigl(\mathcal A_{N-d},\mathcal L(H)\bigr).
\tag{5}
$$

The first identification uses the perfect top-wedge pairing: the annihilator of $\mathfrak mH$ under that pairing is exactly the socle. Thus generator degrees are retained faithfully in the full derived object, without assuming RC or a support band.

If $p$ is the bottom nonzero degree of $H$, the desired two-degree generation condition is exactly

$$
\operatorname{Hom}_{D^b(\mathbb P(V))}
\bigl(\mathcal L(H),\mathcal A_d\bigr)=0
\qquad(d\ge p+2).
\tag{6}
$$

For generic full coefficients, the inherited annihilation $E^{\ge q}H=0$ and duality turn (6) into the sufficient all-dimensional RC criterion recorded in the width note. Equation (6) is a condition on the full derived object; it is not an assertion that cohomology tables already prove the required vanishing.

## The principal cone cannot change late-generator morphisms

Write

$$
\mathcal K=\mathcal L(I),\qquad \mathcal F=\mathcal L(H).
$$

The actual short exact sequences

$$
0\to Z\to E\to I(q)\to0,
\qquad
0\to I\to Z\to H\to0
\tag{7}
$$

give the full derived triangle

$$
\mathcal K\xrightarrow{\phi_C}
\mathcal K[q-1](-q)
\longrightarrow\mathcal F
\longrightarrow\mathcal K[1].
\tag{8}
$$

Here $\phi_C$ is induced by the actual inclusion $I\subset Z$. This is the principal cone already derived in [the support note](exterior-bgg-support.md#bgg-form-of-the-identity).

The cyclicity of $I$, with generator $C$ of degree $q$, and (4) give

$$
\operatorname{Hom}(\mathcal K,\mathcal A_d)
=
\begin{cases}\mathbb C,&d=q,\\0,&d\ne q.\end{cases}
\tag{9}
$$

Likewise $0\to I\to E\to Q\to0$ identifies $\mathcal K[1]\simeq\mathcal L(Q)$. Since $Q$ is cyclic in degree zero,

$$
\operatorname{Hom}(\mathcal K[1],\mathcal A_d)
=
\begin{cases}\mathbb C,&d=0,\\0,&d\ne0.\end{cases}
\tag{10}
$$

All Hom groups in this section are in $D^b(\mathbb P(V))$. Apply $\operatorname{Hom}(-,\mathcal A_d)$ to (8). Equations (9)--(10) prove the following uniform statement for every nonzero actual $C$:

$$
\boxed{
G(H)^d{}^*
\simeq
\operatorname{Hom}\bigl(\mathcal K[q-1](-q),\mathcal A_d\bigr)
\simeq
\operatorname{Hom}\bigl(\mathcal K,\mathcal A_{d+q}[1]\bigr)
\quad(d\notin\{0,q\}).
}
\tag{11}
$$

This identification is induced by the cone triangle. Its conclusion does not depend on the choice of the morphism $\phi_C$: any cone of a morphism between the same two displayed objects has the same Hom group against these test objects. The source and target in the long exact sequence are already zero.

Thus late-generator morphisms cannot be removed by a cancellation attributed solely to the principal cone extension class. They are already invariants of the full principal-ideal object $\mathcal K$. A proof must control the actual $C$-dependence of that object, not merely the existence or general form of (8).

For completeness, the only relevant exceptional degree has the exact description

$$
G(H)^q{}^*
=\ker\left[
\operatorname{Hom}\bigl(\mathcal K,\mathcal A_{2q}[1]\bigr)
\xrightarrow{\phi_C^*}\mathbb C
\right].
\tag{12}
$$

The degree-zero exception is absent from late-generator questions because $C\ne0$ implies $H^0=0$. For a generic module in the established lower-gap range $p\ge q+1$, every degree in (6) lies in the nonexceptional range of (11).

This is a precise limitation of the extension-class route, not a claim that the full BGG object is insufficient. The object faithfully contains the generator information, but the displayed principal extension does not eliminate it by itself.

## The actual central Tate differential

Choose homogeneous minimal generators $h_i$ of $H$ and actual cycle representatives

$$
\alpha_i\in Z^{d_i},\qquad [\alpha_i]=h_i.
\tag{13}
$$

The minimal projective cover is

$$
P_0=\bigoplus_i E(-d_i)
\xrightarrow{\rho}H,
\qquad \rho(e_i)=h_i.
\tag{14}
$$

There is a concrete minimal injective hull

$$
J_0=\bigoplus_jE(d_j),
\qquad
\iota:H\longrightarrow J_0,
\qquad
\iota([x])=(x\wedge\alpha_j)_j.
\tag{15}
$$

The products in (15) are literal exterior forms, not merely cohomology products. They are independent of representatives: a boundary $C\beta$ multiplied by a cycle $\alpha_j$ is zero, and changing $\alpha_j$ by a boundary gives the same conclusion.

To see that $\iota$ is injective, suppose $x\alpha_j=0$ for every $j$. Every cohomology class is a sum of exterior multiples of the $h_j$, so $[x]$ pairs to zero with all of $H$ under top-wedge pairing. Therefore $[x]=0$.

Moreover (5) identifies the degree-$(N-d)$ socle of $H$ with the dual of the degree-$d$ generator space. On this socle, (15) is the corresponding perfect top-degree pairing onto the socle of the summands $E(d_j)$. Thus it identifies the entire socles. Every nonzero submodule of a finite free exterior module meets its socle, so the embedding is essential and $J_0$ is the minimal injective hull.

Splice a minimal projective resolution to a minimal injective resolution at

$$
P_0\xrightarrow{\mathsf D}\ J_0,
\qquad \mathsf D=\iota\rho.
\tag{16}
$$

This gives the normalized minimal Tate resolution with $H=\operatorname{im}\mathsf D=\ker(T^0\to T^1)$ and $T^{-1}=P_0$, $T^0=J_0$. This is the usual splicing construction; see [Coandă, Definition 4.7](https://arxiv.org/pdf/0811.3854v5#page=20). Minimality at the splice follows because the top exterior degree kills $H$, so the image of (15) lies in $\mathfrak mJ_0$.

Its central matrix is completely explicit:

$$
\boxed{
\mathsf D_{ji}=\alpha_i\wedge\alpha_j
\in E^{d_i+d_j},
\qquad
\mathsf D_{ij}=(-1)^{d_id_j}\mathsf D_{ji}.
}
\tag{17}
$$

Every column is nonzero: a zero column would mean $\iota(h_i)=0$. In particular, the full generator-width target says exactly that the free summands of $T^{-1}$ have only the two shifts $E(-p)$ and $E(-p-1)$.

## Generic degree constraint and its limit

Now impose the established full-generic identity $E^{\ge q}H=0$. The $E$-linearity of (15) gives

$$
\mathsf D_{ji}\in
\operatorname{Ann}_E(E^{\ge q})=E^{\ge N-q+1}.
\tag{18}
$$

The annihilator equality was proved in [the faithful-action bound](exterior-bgg-endpoint.md#faithfulness-before-pushforward-at-a-generic-coefficient). Thus

$$
\boxed{
\mathsf D_{ji}=0
\quad\text{unless}\quad
N-q+1\le d_i+d_j\le N.
}
\tag{19}
$$

For every minimal generator degree $d_i$, some minimal generator degree $d_j$ must meet the interval in (19). Applying this to a bottom generator of degree $p$, with largest generator degree $p+g$, recovers

$$
2p+g\ge N-q+1,
\qquad N-2p\le q-1+g.
\tag{20}
$$

This verifies the width inequality directly in the full central Tate matrix. It is a lower bound on the width required by a defect, not an upper width theorem.

The principal realization also gives a factorization through one free copy of $E$:

$$
P_0\xrightarrow{a}E\xrightarrow{b}J_0,
\qquad
a(e_i)=\alpha_i,\qquad b(x)=(x\alpha_j)_j,
\qquad \mathsf D=ba.
\tag{21}
$$

The separate maps retain the actual cycle lifts. However, their usual determinantal consequence is vacuous in the range of interest. If

$$
N>2q-2,
\tag{22}
$$

then the ideal $E^{\ge N-q+1}$ has square zero, because $2(N-q+1)>N$. Therefore

$$
\boxed{
\mathsf D_{ij}\mathsf D_{k\ell}=0
\quad\text{for all indices},
}
\tag{23}
$$

solely by degree. All quadratic minor equations, and all higher determinant expressions, vanish for every matrix with entries in that ideal, whether or not it has the factorization (21).

Thus treating (21) only through matrix minors loses its principal content. Any useful consequence of that factorization must retain the actual lifts $\alpha_i$, their common equation $C\alpha_i=0$, or further extension data. This excludes a determinantal shortcut uniformly; it is not based on a sparse example or a parameter calculation.

## First-wall specialization with the new generator bound

The [companion socle theorem](generic-generator-socle.md) proves, for full generic coefficients and $N\ge3q+2$,

$$
G(H)^d=0\qquad(d>N-2q).
\tag{24}
$$

At the first even wall $N=3q+3$, the established lower gap and (24) restrict the generator degrees to

$$
p_0=q+1,\qquad p_0+1=q+2,\qquad p_0+2=q+3.
\tag{25}
$$

The symbol $p_0$ labels these three possible degrees; it need not be the actual bottom degree if $H^{q+1}=0$. Let $U_i=G(H)^{p_0+i}$, allowing some $U_i$ to be zero. Since $p_0,p_0+2$ are even and $p_0+1$ is odd, equations (17)--(19) force the central Tate matrix to have block form

$$
\boxed{
\mathsf D=
\begin{pmatrix}
0&0&A\\
0&J&K\\
A^{\mathsf t}&K^{\mathsf t}&S
\end{pmatrix},
\qquad J^{\mathsf t}=-J,\quad S^{\mathsf t}=S.
}
\tag{26}
$$

The degrees of the nonzero candidate entries are

$$
\deg A=\deg J=2q+4,\qquad
\deg K=2q+5,\qquad
\deg S=2q+6.
\tag{27}
$$

The block $A$ is the actual product of a generator in degree $q+1$ with one in degree $q+3$. The injective embedding (15) implies that, on the degree-$(q+1)$ generator space, these products collectively give an injection

$$
U_0\longrightarrow E^{2q+4}\otimes U_2^*.
\tag{28}
$$

Consequently $U_0\ne0$ forces $U_2\ne0$: a first-wall defect requires the third generator degree, and there is no later generator degree available. The converse is not asserted; a degree-$(q+3)$ generator may coexist with bottom degree $q+2$ and then lies within the bottom two generator degrees.

All products of entries of (26) vanish by (23). Thus neither its displayed graded symmetry nor its quadratic minors remove the remaining $A$ block. The full common-cycle factorization (21) remains stronger, but no argument excluding that actual block has been obtained here.

## Remaining whole-module target

The full BGG object and its normalized minimal Tate resolution retain generator width exactly, without a projective-summand ambiguity. The principal cone gives the extension-independent identity (11), and the actual central differential has the cycle-product factorization (17)--(21). These are stronger data than a numerical table.

They do not supply the required uniform upper width bound. The remaining task is a generic vanishing theorem for the full morphism groups in (6), equivalently a theorem restricting the shifts in the minimal cover (14). In the established lower-gap range, the cone alone moves that task to the actual principal-ideal object through (11); it cannot cancel the missing groups. At the first wall the new independent socle bound reduces the unresolved generator possibility to the single third degree in (25), and the actual block (28) records its necessary connection to a defect.

No full RC proof, generic counterexample, or additional parameter range follows from this note.
