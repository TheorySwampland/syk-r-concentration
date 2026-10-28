# The auxiliary type at the first possible coefficient degree

Date: 2026-10-28. Status: the auxiliary representation and its source and target multiplicity functors below are proved. The induced actual coefficient differential has not been evaluated. No critical-degree kernel vanishing is asserted.

The unit [entry](../ENTRY.md) was reread in full. This note continues the [coefficient jet theorem](pfaffian-compound-coefficient-jet.md) at its first unresolved degree. The actual exterior multiplication on $M=H_\eta(W)$ is retained; the representation calculation does not replace it by a generic linear map.

## The critical kernel has one auxiliary type

Let $q=2h+1\ge7$, let $\dim U=q$, let $\dim W=2q+3$, and put

$$
T=\Lambda^2W,\qquad
P=\operatorname{Sym}(\Lambda^2U\otimes T^*).
$$

Thus P is the coordinate ring of actual alternating matrices $\Omega\in\Lambda^2U^*\otimes T$. The coefficient-degree-h second-compound map is

$$
\mathcal A_h:
P_h\otimes\Lambda^2U\otimes M^{q-1}
\longrightarrow
P_{h+2}\otimes\Lambda^2U^*\otimes M^{q+3}.
\tag{1}
$$

Work over the full generic eta coefficient field, or fix eta on the common open used in the jet theorem. The group $\operatorname{GL}(U)$ acts on (1); it acts trivially on M and T.

Fix an actual maximal-rank two-form beta for which $\beta^2:M^{q-1}\to M^{q+3}$ is injective. Restriction to $\Omega=A\beta$, with A an arbitrary scalar alternating matrix, is faithful on $\ker\mathcal A_h$ by the coefficient jet theorem. Its image lies in the coefficient-degree-h scalar kernel of $\Lambda^2A$ tensored with M. That scalar kernel is exactly

$$
\{p(A)\wedge v:v\in U\},
$$

with the fixed determinant line understood. The natural map uses a volume $\omega\in\det U$ and the Pfaffian vector $p(A,\omega)=\iota_{A^h}\omega$; it identifies this scalar kernel with

$$
\boxed{L_U=\det U\otimes U
=\mathbf S_{(2,1^{q-1})}U.}
\tag{2}
$$

Restriction is $\operatorname{GL}(U)$-equivariant. Complete reducibility and its injectivity therefore prove

$$
\boxed{\ker\mathcal A_h\text{ contains only the auxiliary type }L_U.}
\tag{3}
$$

This conclusion is about the actual kernel, not the whole domain. In particular all other auxiliary isotypic components of (1) are already injective at this coefficient degree.

## Pair-flip realization of a multiplicity functor

For a partition mu of $2d$, the multiplicity of $\mathbf S_\mu U$ in
$\operatorname{Sym}^d(\Lambda^2U\otimes T^*)$
is a degree-d Schur functor of $T^*$. It can be computed as follows.

Inside $U^{\otimes2d}$, alternate in each of the d labeled pairs. Let $H_d=(S_2)^d$ flip the individual pairs and let $S_d$ permute the pairs. The relevant $S_d$ representation is the $H_d$-sign-isotypic subspace of the Specht representation $[\mu]$. Transposing mu tensors that Specht representation by the full permutation sign. A pair flip is odd, whereas a permutation of two whole pairs is even. Hence the same $S_d$ representation is

$$
\boxed{[\mu^{\mathsf T}]^{H_d}.}
\tag{4}
$$

An $S_d$ Specht summand $[\rho]$ in (4) gives the coefficient functor $\mathbf S_\rho(T^*)$. This proves the translation used below directly from tensor symmetrization.

## The complete critical source multiplicity

Removing a vertical two-strip from $(2,1^{q-1})$ gives exactly the two partitions

$$
\mu_1=(1^{2h}),\qquad
\mu_2=(2,1^{2h-2}),
\tag{5}
$$

each with Littlewood--Richardson multiplicity one. These are the only ways $L_U$ occurs in $P_h\otimes\Lambda^2U$.

Their transposes are $(2h)$ and $(2h-1,1)$. The first has trivial pair-flip invariants. In the second, the standard representation of $S_{2h}$ restricts to pair-sum vectors and pair-difference vectors. Only the pair-sum vectors are invariant under every flip, and their zero-sum subspace is the standard representation of $S_h$. Therefore

$$
\boxed{
\operatorname{Hom}_{\operatorname{GL}(U)}
\left(L_U,P_h\otimes\Lambda^2U\right)
\cong
\operatorname{Sym}^hT^*\oplus\mathbf S_{(h-1,1)}T^*
\cong T^*\otimes\operatorname{Sym}^{h-1}T^*.}
\tag{6}
$$

Thus the actual first possible kernel has an auxiliary-free source consisting of an h-linear coefficient tensor symmetric in its last $h-1$ arguments. The totally symmetric summand is visible on $\Omega=A\beta$. The mixed-symmetry summand vanishes when all T arguments equal beta. Faithfulness on the kernel says that this invisible term cannot itself be a kernel; it may still be needed as the uniquely forced correction of a nonzero symmetric term.

## The complete critical target multiplicity

For the following stable formula assume $q\ge9$, so $d=h+2\ge6$. Tensoring $L_U$ by $\Lambda^2U$ gives exactly the two target parents

$$
\nu_A=(3,2,1^{2h-1}),\qquad
\nu_B=(2,2,2,1^{2h-2}),
\tag{7}
$$

again with multiplicity one. Their transposes are $(2d-3,2,1)$ and $(2d-3,3)$. Define the following degree-d coefficient functors:

$$
\begin{aligned}
G_A(T^*)={}&
\mathbf S_{(d-1,1)}T^*
\oplus\mathbf S_{(d-2,2)}T^*
\oplus\mathbf S_{(d-2,1,1)}T^*
\oplus\mathbf S_{(d-3,2,1)}T^*,\\
G_B(T^*)={}&
\mathbf S_{(d-1,1)}T^*
\oplus\mathbf S_{(d-2,2)}T^*
\oplus\mathbf S_{(d-2,1,1)}T^*
\oplus\mathbf S_{(d-3,3)}T^*.
\end{aligned}
\tag{8}
$$

Then

$$
\boxed{
\operatorname{Hom}_{\operatorname{GL}(U)}
\left(L_U,P_{h+2}\otimes\Lambda^2U^*\right)
\cong G_A(T^*)\oplus G_B(T^*).}
\tag{9}
$$

Here is an explicit derivation of the pair-flip invariants in (9). Write $\mathsf1$, V, R, Q, S, and J for the $S_d$ Specht representations of shapes

$$
(d),\ (d-1,1),\ (d-2,2),\ (d-2,1,1),\ (d-3,3),\ (d-3,2,1),
$$

respectively. The invariant part of the standard $S_{2d}$ representation is V. The invariant part of $[2d-2,2]$ is $\mathsf1\oplus V\oplus R$: on two-subsets, a flip orbit either occupies two different pairs or occupies one complete pair. The invariant part of $[2d-2,1,1]$, the exterior square of the standard representation, is Q; distinct pair-difference characters have no invariant exterior pair.

On three-subsets, a flip orbit either occupies three distinct pairs or consists of one complete pair and one single point in another pair. The resulting permutation module is the sum of the module on three-subsets of d pairs and the module on ordered distinct pairs. Its decomposition is

$$
2\mathsf1\oplus3V\oplus2R\oplus Q\oplus S.
$$

Subtracting the invariant parts of $[2d]$, $[2d-1,1]$, and $[2d-2,2]$ leaves

$$
[2d-3,3]^{H_d}=V\oplus R\oplus Q\oplus S.
\tag{10}
$$

Finally consider a labeled two-subset and a disjoint labeled singleton. There are three flip-orbit types: the two-subset is one complete pair; its two points lie in distinct pairs with the singleton occupying the unused partner of one of them; or all three labels occupy distinct pairs. The first two each give the ordered-pair module. The last gives the permutation module of shape $(d-3,2,1)$. Their total decomposition is

$$
3\mathsf1\oplus6V\oplus4R\oplus3Q\oplus S\oplus J.
$$

The ordinary Young permutation module of shape $(2d-3,2,1)$ decomposes as

$$
[2d]\oplus2[2d-1,1]\oplus2[2d-2,2]
\oplus[2d-2,1,1]\oplus[2d-3,3]\oplus[2d-3,2,1].
$$

Subtracting the five already computed invariant parts therefore gives

$$
[2d-3,2,1]^{H_d}=V\oplus R\oplus Q\oplus J.
\tag{11}
$$

Equations (4), (10), and (11) prove (8)--(9). These are uniform permutation-module calculations, not finite exterior matrix ranks.

## The actual remaining coefficient map

Combining (3), (6), and (9), the entire coefficient-degree-h second-compound kernel is the $L_U$ factor times the kernel of the induced map

$$
\boxed{
\mathscr D_h:
\left(T^*\otimes\operatorname{Sym}^{h-1}T^*\right)
\otimes M^{q-1}
\longrightarrow
\left(G_A(T^*)\oplus G_B(T^*)\right)
\otimes M^{q+3}.}
\tag{12}
$$

The map is induced by the literal compound of the universal alternating matrix. Its coefficient multiplication is the actual action
$\operatorname{Sym}^2(\Lambda^2W)\otimes M^{q-1}\to M^{q+3}$.
It is not an arbitrary map between the representations in (12), and neither a rank count nor the list of its functors evaluates its kernel.

The [critical jet condition](pfaffian-compound-coefficient-jet.md) still applies to the symmetric restriction of every element of $\ker\mathscr D_h$. Its components lie in

$$
D_\beta=\{x\in M^{q-1}:\beta\Lambda^2W\,x\subset\beta^2M^{q-1}\},
$$

and the unresolved quotient embeds into the first permitted socle of $M/\beta^2M$. The next task is to compute the actual two parent maps in (12), including the forced mixed-symmetry correction, and determine whether that correction leaves any such primitive socle class. No claim that it vanishes is made here.
