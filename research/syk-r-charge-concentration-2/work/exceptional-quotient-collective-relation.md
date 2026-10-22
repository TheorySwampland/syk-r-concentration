# Collective coefficient action and contraction relation

Date: 2026-10-22. Author: Lacia research team. Status: exact exterior-algebra identities, a dimension bound for the contraction-generated part of the obstruction, and a counterexample to an abstract matrix-space route. No generation theorem for all actual relations and no new RC vanishing are claimed. No finite-parameter calculation or rank certificate was performed.

This note supplements [the scalar action bound](exceptional-quotient-scalar-rank.md). The main positive observation is that the degree-$(q-1)$ relations obtained by contracting the zero-product identities of a three-dimensional cycle space form a very small, intrinsic family. Independent leading pairs supported by these relations can be excluded on a full coefficient open through a cohomology range of order $\binom{3q+1}{q-1}$. The remaining question is whether actual degree-$(q-1)$ relations can be controlled beyond this contraction-generated family.

The subsequent [restriction-core theorem](restriction-core-quotient-cap.md) bounds every moving quotient by $d\le\tfrac12\binom{3q-1}{q}-1$ for odd $q\ge5$, below the sufficient range here. It therefore excludes the entire contraction-generated independent-pair branch, and gives a quantitative necessary lower bound on the residual syzygy defect. The unrestricted independent-pair incidence remains open.

## Actual coefficient quotient

Work over $\mathbb C$, with $q$ odd and
\[
n=3q+1,\qquad T=\mathbb C^n,\qquad
E=\Lambda^{q-1}T,\qquad e=\dim E=\binom{n}{q-1}.
\]
Let $\beta\in\Lambda^qT$ be injective in degree $q-1$, and set
\[
H=\operatorname{Ann}(\beta)^q/\mathbb C\beta,
\qquad K=H_\beta^{2q-1},\qquad d=\dim H.
\]
The action is
\[
\mu:E\otimes H\longrightarrow K,
\qquad A\otimes[h]\longmapsto[Ah].
\tag{1}
\]

There is a universal coefficient subspace that acts trivially:
\[
J_\beta=\{\iota_\ell\beta:\ell\in T^*\}\subset E,
\qquad j=\dim J_\beta\le n.
\tag{2}
\]
Indeed, contracting $\beta h=0$ gives
\[
(\iota_\ell\beta)h=\beta(\iota_\ell h),
\tag{3}
\]
because $q$ is odd. Thus $J_\beta H=0$ in cohomology. Put
\[
\overline E=E/J_\beta,\qquad \bar e=e-j,
\qquad
\overline\mu:\overline E\otimes H\longrightarrow K,
\qquad N_\beta=\ker\overline\mu.
\tag{4}
\]
No claim that $J_\beta$ is the full common annihilator of $H$ is needed or made.

For two coefficients whose classes $\overline A,\overline B$ are independent, let $P=\langle\overline A,\overline B\rangle\subset\overline E$. Then the kernel of
\[
\kappa_{A,B}:H^2\longrightarrow K,
\qquad ([h],[u])\longmapsto[Au-Bh]
\]
identifies with
\[
N_\beta\cap(P\otimes H).
\tag{5}
\]
In particular, an independent leading pair $[h],[u]$ gives a tensor of rank two, with coefficient support $P$ and cohomology support $L=\langle[h],[u]\rangle$. Generic injectivity is equivalent to the failure of the rank-at-most-two relation-support incidence to dominate $\operatorname{Gr}(2,\overline E)$. Relations of tensor rank one must be retained when asking for full injectivity; the theorem below concerns rank-two relations with zero-product cohomology support.

The required coefficient independence holds uniformly for the moving quotients of a generic full coefficient when $q\ge5$. For fixed $\beta$, the locus of dependent pairs in $\overline E^2$ has codimension $\bar e-1\ge e-n-1$. Moving the quotient two-plane costs $2n$, so its full coefficient incidence has codimension at least
\[
e-3n-1>0.
\]
For the last inequality, $n\ge16$ and $e=\binom n{q-1}\ge\binom n2>3n+1$. Stratifying the rank of $J_\beta$ gives the same bound without assuming that rank constant globally. Combining this open with the established uniform degree-$(q-1)$ quotient injection ensures that every moving quotient has independent effective coefficient classes. Hence independent leading pairs do give rank-two tensors uniformly in the application below.

## Three-dimensional cycle space

Let $L\subset H$ be a two-plane satisfying $hu=0$ for lifts $h,u$. This condition is independent of lifts, because $\beta h=\beta u=0$. Its inverse image
\[
W=\langle\beta,h,u\rangle\subset\operatorname{Ann}(\beta)^q
\]
is a three-dimensional, pairwise zero-product space. Define
\[
S_W=\ker\left(W\otimes E\longrightarrow\Lambda^{2q-1}T\right).
\tag{6}
\]
The projection $W\to W/\mathbb C\beta=L$ identifies $S_W$ with the kernel of the unquotiented action $E\otimes L\to K$. Surjectivity of this identification follows by taking the unique $\beta$-primitive of a zero cohomology product; injectivity follows from degree-$(q-1)$ injectivity of $\beta$.

Consequently, the collective action rank has the exact form
\[
s_\beta(L)
=\dim(WE)-e
=2e-\dim S_W.
\tag{7}
\]
This expression depends on the three-space $W$, rather than on the chosen regular base vector. If $\beta'\in W$ is also injective in degree $q-1$, then the collective rank for $W/\mathbb C\beta'$ is the same number. This is the precise $\mathrm{GL}_3$ rebasing invariance; it does not assert that every nonzero vector of $W$ is regular.

## Contraction-generated relation

For every pair $a,b\in W$ and $\ell\in T^*$, the zero-product identity $ab=0$ supplies the actual syzygy
\[
a\otimes\iota_\ell b-b\otimes\iota_\ell a\in S_W.
\tag{8}
\]
Let $D_W\subset S_W$ be their linear span. The relations from the pairs $(\beta,h)$ and $(\beta,u)$ project onto exactly $J_\beta\otimes L$. After quotienting those coefficient directions, the whole image of $D_W$ is therefore the image of one map
\[
\partial_L:T^*\otimes\det L\longrightarrow\overline E\otimes L,
\qquad
\ell\otimes([h]\wedge[u])\longmapsto
\overline{\iota_\ell u}\otimes[h]
-\overline{\iota_\ell h}\otimes[u].
\tag{9}
\]
Changing lifts adds only $J_\beta$ terms. Changing a basis of $L$ produces exactly the determinant factor in (9). Hence (9) is intrinsic, and
\[
\operatorname{im}\partial_L
\subset N_\beta\cap(\overline E\otimes L),
\qquad
\dim\operatorname{im}\partial_L\le n.
\tag{10}
\]
All tensors in this image have tensor rank at most two. A nonzero tensor of rank two determines its coefficient-support plane uniquely.

Let $\mathcal Z_\beta\subset\operatorname{Gr}(2,H)$ be the zero-product two-plane locus, with dimension $z_\beta$. The locus in $\operatorname{Gr}(2,\overline E)$ consisting of coefficient-support planes of rank-two tensors in the images (9) has dimension at most
\[
z_\beta+n-1.
\tag{11}
\]
This follows by using the projectivized rank-$n$ vector bundle $T^*\otimes\det L$ over $\mathcal Z_\beta$ and restricting to the open set where its image has tensor rank two. A rank drop of (9) only lowers the parameter count.

Thus, for fixed $\beta$, these contraction-generated rank-two relations cannot obstruct generic coefficients whenever
\[
z_\beta+n-1<2(\bar e-2).
\tag{12}
\]
Using $z_\beta\le2d-4$, a sufficient condition is $d\le\bar e-n/2$; $n$ is even in the present odd-$q$ setting. This excludes a specified family of actual exterior relations, not all of $N_\beta$.

## Moving coefficient consequence

Now let the full coefficient live on dimension $n+2=3q+3$, and let its two-plane quotient vary. Work on a locally closed quotient-coefficient stratum of codimension $c$, with constant $d$, $j$, and zero-product-locus dimension $z$. Degree-$(q-1)$ injectivity is assumed throughout this stratum. The moving two-plane costs $2n$ dimensions.

Over a fixed coefficient-support plane, ordered independent coefficient classes form a four-dimensional frame space. Lifting them from $\overline E$ to $E$ contributes $2j$ dimensions. Equations (11) and (4) therefore show that the image of the incidence of contraction-generated rank-two relations has codimension at least
\[
\boxed{\quad c+2\bar e-z-3n-3.\quad}
\tag{13}
\]
Equivalently, one may count the coefficient-support planes directly in $\operatorname{Gr}(2,\overline E)$, whose dimension is $2\bar e-4$, and then subtract the moving cost $2n$.

For a genuinely exceptional quotient stratum, accepted generic degree-$q$ exactness gives $c\ge1$. Using $\bar e\ge e-n$ and $z\le2d-4$, (13) is at least
\[
2e-2d-5n+2.
\tag{14}
\]
Hence, on a nonempty full coefficient open, no independent leading pair whose relation is contraction-generated can occur on a quotient with
\[
\boxed{\qquad
d\le \binom{3q+1}{q-1}-\frac{5(3q+1)}2.
\qquad}
\tag{15}
\]
Finite algebraic stratification of all the displayed ranks and fiber dimensions allows the positive codimension bounds to be combined. The existing uniform quotient injection makes this conclusion applicable for odd $q\ge5$. The estimate concerns only the contraction-generated part of the independent-pair obstruction; it does not exclude dependent pairs or rank-two relations outside (9).

There is a concise conditional extension. If every relevant zero-product three-space satisfies
\[
S_W=D_W,
\tag{16}
\]
then every independent-pair obstruction is contraction-generated and (15) excludes all such obstructions in that cohomology range. Equivalently, (16) gives
\[
N_\beta\cap(\overline E\otimes L)=\operatorname{im}\partial_L,
\qquad s_\beta(L)\ge2\bar e-n.
\tag{17}
\]
No implication from lower quotient gaps or the scalar action bound to (16) has been proved. The known identities prove inclusion in (10), in the direction that supplies relations. They do not prove that there are no further relations. A useful next target is an upper bound on the defect
\[
\dim\frac{S_W}{D_W},
\]
uniformly on the moving exceptional strata, rather than a blanket generation assertion.

More quantitatively, if this defect is at most $t$ on a locus of zero-product planes of dimension $z$, then $\dim(N_\beta\cap(\overline E\otimes L))\le n+t$. Applying the ordinary coefficient incidence to this locus gives the lower bound
\[
c+2\bar e-z-3n-3-t
\]
for the codimension of its full independent-pair obstruction. Thus a controlled defect would suffice; exact generation is stronger than necessary.
Using $c\ge1$, $j\le n$, and $z\le2d-4$, positivity follows from
\[
2e-2d-5n+2-t>0.
\]

## Failure of abstract Hall expansion

For an arbitrary bilinear map $\mu:E\otimes H\to K$, the seemingly strong condition
\[
\dim\mu(E,L)\ge2\dim L
\quad\text{for every }L\subset H
\tag{18}
\]
does not imply generic injectivity of $[\mu_A,-\mu_B]$.

Take $E=H=V$, $\dim V=m\ge3$, $K=\operatorname{Sym}^2V$, and $\mu(A,h)=Ah$. For $\dim L=\ell$,
\[
\dim(VL)=\ell\left(m-\frac{\ell-1}{2}\right)
\ge\frac{m+1}{2}\ell.
\tag{19}
\]
Every nonzero $A$ gives an injective map $H\to K$. Nevertheless, for independent $A,B$, the kernel of $[\mu_A,-\mu_B]$ is exactly $\mathbb C(A,B)$: the equation $Au=Bh$ forces $h=cA$ and $u=cB$ because independent linear polynomials are coprime. Thus expansion by any prescribed constant is compatible with a moving one-dimensional kernel.

The precise matrix-space issue is that (18) excludes a fixed shrunk source subspace, whereas the kernel above moves with $A,B$. Indeed, for
\[
\mathcal M=\{[\mu_A,-\mu_B]:A,B\in E\}
\]
and $F\subset H\oplus H$,
\[
\mathcal M(F)=\mu(E,\pi_1F+\pi_2F).
\]
Condition (18) is equivalent to $\dim\mathcal M(F)\ge\dim F$ for every $F$. The example shows why this does not give full ordinary matrix rank. In tensor language, $\ker\mu=\Lambda^2V$, and every coefficient plane $\langle A,B\rangle$ supports $A\otimes B-B\otimes A$.

Even making the effective coefficient dimension arbitrarily large compared with $d^2$ does not fix the issue. For $V=\mathbb C^m$ and an arbitrarily large space $Z$, set
\[
H=V\oplus\mathbb C,\quad E=V\oplus Z,\quad
K=\operatorname{Sym}^2V\oplus Z,
\qquad
\mu((a,z),(h,t))=(ah,tz).
\tag{20}
\]
The coefficient map is injective, there is no common source kernel or unused target quotient, generic individual maps are injective, and strict inequality in (18) holds for every nonzero $L$ if $m\ge4$ and $\dim Z\ge3$. Yet the first summand retains the same generic one-dimensional kernel. The dimension of $E$ is unbounded with $\dim H=m+1$ fixed.

These are abstract matrix-space counterexamples, not counterexamples to the exterior conjecture. In the actual problem the coefficient and cycle degrees differ, the contraction identities (3) and (9) hold, and low-degree quotient injectivity forbids several elementary factor constructions. Any successful collective argument must use such additional exterior structure. Collective image expansion alone, including strict Hall expansion, is insufficient.
