# Generic rank-four closure by the actual axial deformation

Date: 2026-11-01. Status: a complete integration of the cited uniform derivations, pending independent review. For every odd $q\ge9$, every nonzero generic raw second-compound source has coefficient rank at least four. The actual axial normal removes the last positive-depth label-two resonance, with its full cokernel and neighboring kernel representations retained. This does not establish eta-cohomology injection, the first wall, or the universal RC proposition.

The [entry](../ENTRY.md) was reread in full. The earlier [partial rank-four integration](generic-rank-four.md) remains a record of the nonresonant argument; the present note closes its remaining interaction-order class. No finite physical exterior matrix is instantiated or numerically ranked. The neighboring-block calculations are exact identities in the representation parameters, including their structural source boundaries.

## Full raw statement

Fix $q=2h+1\ge9$, put $r=h+1$, and let

$$
\dim U=q,\qquad Z=E_{2r}\otimes H_2,
$$

where $E_{2r}$ is symplectic. Keep the three actual invariant body two-forms $x,y,z$ fixed. Let $\Theta_q$ be the irreducible affine space of triples of alternating matrices on $U$. Every point $\Omega\in\Theta_q$ defines the ordinary second compound

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z.
\tag{1}
$$

For a source tensor $a$, let $t(a)$ be its coefficient-flattening rank between the auxiliary factor $\Lambda^2U$ and the complete body factor $\Lambda^{q-1}Z$.

**Theorem.** There is a nonempty Zariski-open dense subset $\mathcal U_q\subset\Theta_q$ such that

$$
\boxed{\Omega\in\mathcal U_q,\quad 0\ne a\in\ker K_\Omega
\quad\Longrightarrow\quad t(a)\ge4.}
\tag{2}
$$

The open works simultaneously for all source tensors and all physical body components at this fixed $q$. The quantifier is over the original three alternating matrices, not independently chosen entries of their compound.

## The last fixed-spin obstruction

The full scalar projection of every source of coefficient rank at most three is already excluded on a nonempty actual-net open by [the scalar theorem](scalar-three-chain.md). Every even body label at least four is excluded on another such open by [the complete higher-label theorem](spin-top-body.md#full-higher-label-projection-theorem).

For the positive-depth second-label-two module $M_{s,2}$, the critical source is its full free level $S_s\otimes V_2$. Use the actual irreducible spin net

$$
\Omega_*=xF-yH-zE,\qquad
U=\operatorname{Sym}^{n}\mathbb C^2,\qquad n=2h.
\tag{3}
$$

The completed same-witness raising-type, small-shadow, auxiliary-response, bottom-endpoint, and triangle arguments are assembled in [the fixed-witness classification](generic-rank-four.md#fixed-witness-exclusion-in-every-nonresonant-positive-depth). They retain every coefficient-rank drop and show:

* If $s\ge1$ and $n\ne4s+8$, the whole projective rank-at-most-three raw-kernel locus in this block is empty.
* If $n=4s+8$ with $s\ge1$, every Borel-fixed point of that locus is the unique highest line described in [the top resonance theorem](spin-top-label-two-resonance.md).

The latter highest vector generates a diagonal spin

$$
T=n+s-2=5s+6
\tag{4}
$$

representation. Write this copy as $G\cong R_T$, where $R_j$ denotes spin $j$ and has dimension $2j+1$. Its physical symplectic multiplicity is $V_{\operatorname{Sp}_{2h+2}}(2^{s+3},1^2)$; no single vector of that multiplicity is substituted for the full component.

Only even $h\ge6$ have such a positive resonant depth, and there is exactly one, $s=(h-4)/2$. At $h=4$ the same equation gives depth zero, handled by its separately accepted full generic injection.

The highest-point classification does not by itself put the entire rank-three locus inside $G$. The following actual kernel gap is what permits that classification to be used in a deformation.

## Complete neighboring kernel gap

In the resonant block, set

$$
X=\Lambda^2U\otimes(M_{s,2})_s,\qquad
K=\ker(K_{\Omega_*}|_X).
$$

The actual body Frobenius pairing identifies the target with $X^*$ and makes $K_{\Omega_*}$ symmetric and diagonal-$\operatorname{SL}_2$ equivariant.

The total-spin ceiling of $X$ is $n+s=T+2$. At the ceiling every highest tensor has coefficient rank at most one. At the next spin it has rank at most two. Their kernels are therefore zero by the established same-net rank-one and rank-two exclusion.

At spin $T$, every highest tensor in the **entire** source block has coefficient rank at most three. The three possible body weights are $s+1,s,s-1$. Their corresponding auxiliary weight spaces have dimensions $2,1,1$, and the highest body weight has dimension one. Consequently an arbitrary highest tensor is a sum of at most three auxiliary/body simple tensors. The complete highest classification therefore implies that the kernel multiplicity of $R_T$ is exactly one, namely $G$.

The two lower neighbors require full block calculations, because their higher-rank vectors could otherwise cancel the axial normal:

$$
\boxed{K_{T-1}=0,\qquad K_{T-2}=0.}
\tag{5}
$$

These are now established as follows.

* [The drop-three theorem](top-block-three.md) computes the complete actual quotient map at spin $T-1$. Its stable seven-dimensional highest block has nonzero determinant
  $$
  -424673280\,
  \frac{(s+1)^2(s+2)^5(3s+4)^2(3s+5)(5s+6)}
  {(2s+1)^2}.
  $$
  The structural lower-depth sources are retained separately through identities with arbitrary auxiliary parameter $n$.
* [The drop-four theorem](top-block-four.md) computes the full Frobenius Gram matrix at spin $T-2$. Its stable twelve-dimensional determinant is explicitly factored and nonzero for every integer $s\ge4$. The complete source restrictions have dimensions $5,9,11$ at the three lower structural boundaries, and their exact principal-minor limits are nonzero. The full source covariants, target quotient, symbolic matrix, and determinant identities are retained in that note.

Thus the entire kernel has precisely one copy in the five-spin interval:

$$
\boxed{
K_T=G,\qquad K_{T-2}=K_{T-1}=K_{T+1}=K_{T+2}=0.}
\tag{6}
$$

There may be more distant kernel representations. They are retained below rather than assumed absent.

## The actual axial normal on the whole resonance representation

Take the actual affine line

$$
\Omega_\epsilon=xF-(1+\epsilon)yH-zE.
\tag{7}
$$

Its derivative on the ordinary compound is

$$
\dot K=-xyFH+2y^2HH+yzHE.
$$

For a highest resonance source $a_s\in G$, [the actual pairing calculation](top-resonance-pairing.md) evaluates its image against the Weyl-lowered kernel vector. In the displayed channel normalization it gives

$$
\boxed{
\frac{\langle \mathsf w a_s,\dot K a_s\rangle}{(s!)^2}
=
\frac{6(s+1)(2s+3)(9s^2+20s+9)}
{(s+2)(s+3)(4s+7)}
\ne0.}
\tag{8}
$$

This is a pairing with an actual dual kernel vector in the complete body module. It proves nonzero image in the full cokernel, not merely a nonzero raw output or scalar class before a further quotient.

The axial direction consists of spin zero and spin two. Its scalar part is an auxiliary scaling tangent and has zero kernel-to-cokernel normal. By equivariance and multiplicity one, the compression of the actual normal from $G$ to $G^*$ is therefore a nonzero scalar multiple of

$$
3J_z^2-T(T+1)I.
\tag{9}
$$

A zero eigenvalue would require $T(T+1)=3m^2$ for an integer spin weight $m$. Equivalently,

$$
(2T+1)^2-12m^2=1.
$$

The elementary Pell argument in the pairing note shows that the positive $x$ coordinates of this equation are $1$ or $2$ modulo five: multiplication by $7+2\sqrt{12}$ generates the positive solutions, and their $x$ recurrence has residues $1,2,2$ of period three. But $T=5s+6$ gives $2T+1\equiv3\pmod5$. Thus no weight eigenvalue is zero, and

$$
\boxed{\pi_{G^*}\nu_{\rm ax}|_G:G\xrightarrow{\sim}G^*.}
\tag{10}
$$

The full symplectic multiplicity is paired by its own nondegenerate invariant pairing, so (10) remains valid after tensoring that entire factor.

## Decoupling and deformation of the full low-rank locus

Choose an $\operatorname{SL}_2$-stable complement $K=G\oplus W$. The normal is an equivariant tensor operator of spin two as a function of its direction. A kernel spin can contribute to its $G^*$ projection only if it lies in $[T-2,T+2]$. Both odd and even spin differences are included. The full gap (6) therefore gives

$$
\pi_{G^*}\nu_{\rm ax}(W)=0.
\tag{11}
$$

Combining (10)--(11), every vector in $\ker\nu_{\rm ax}$ lies in $W$. On the other hand the closed projective rank-at-most-three locus inside $\mathbb P(W)$ is empty. If nonempty, its $\operatorname{SL}_2$ invariance would supply a Borel-fixed point there; the complete highest classification places every such point in $\mathbb P(G)$, a contradiction.

Hence

$$
\ker\nu_{\rm ax}\cap\{a:t(a)\le3\}=\{0\}.
\tag{12}
$$

The [kernel-gap deformation theorem](highest-kernel-deformation.md) now applies with the **full** cokernel. It proves that a nonempty Zariski-open set of values of $\epsilon$ in (7) has no nonzero raw source of coefficient rank at most three in the resonant $M_{s,2}$ block.

For clarity, the theorem retains arbitrary ramified source motion: if a low-rank kernel persisted generically, proper projective incidence would give a formal branch with $\epsilon=z^e$. Its first equation containing the parameter derivative is $K_{\Omega_*}a_e+\dot K a_0=0$, so its nonzero leading low-rank source would violate (12). Lower-order source corrections cannot remove that equation.

This step excludes mixed leading sources with components outside $G$; it is stronger than the injection on $G$ alone. No scalar-prolongation injectivity before a connecting quotient is used in this argument.

## One open for every body component

For a fixed $q$, the physical body decomposition has finitely many complete modules. Each has a nonempty actual-net open with no raw coefficient-rank-at-most-three tensor:

* The scalar components use [the scalar projection theorem](scalar-three-chain.md).
* The even labels at least four use [the complete higher-label theorem](spin-top-body.md#full-higher-label-projection-theorem).
* Nonresonant positive-depth $M_{s,2}$ components use the same fixed spin witness and the exhaustive highest classification.
* The unique possible positive resonant $M_{s,2}$ component uses the actual axial deformation just proved.
* The depth-zero $M_{0,2}$ component uses its accepted complete generic injection, with an actual axial witness retained in [the predecessor adjacent-channel theorem](../../syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md).

For each component, closed projective incidence makes the bad-net image closed. A single actual witness outside it gives a nonempty open in the common affine space $\Theta_q$. Their finite intersection is nonempty because $\Theta_q$ is irreducible.

Let a full raw source $a$ on that intersection have coefficient rank at most three. Project to any complete body component and apply an arbitrary linear functional to its symplectic multiplicity factor. The actual raw equation is preserved, and coefficient rank cannot increase. Each projected tensor is zero by the corresponding theorem. All such functionals separate the full component, and the even body labels exhaust $\Lambda^{q-1}Z$. Thus $a=0$, proving (2).

The proof covers every odd $q\ge9$, including both congruence classes and the depth-zero boundary. The genericity statement concerns the same actual net throughout the final intersection; it does not transfer a generic condition to an unrelated fixed witness.

## Exact boundary toward RC

The rank-four floor is a result about the raw second compound (1). It does not establish that its entire kernel vanishes or bound the dimension of the actual coefficient-span image required by eta incidence. Full eta does not preserve this body decomposition.

Every incoming image, eta boundary, spectator contribution, primitive repair, higher compound, and later corrected differential remains part of the original problem. The first uniform missing group is still $H_C^{q+1}$ at $N=3q+3$, and the all-dimensional propagation remains unresolved.

In particular, the actual-net open in (2) is not asserted to be the desired RC open in the full complex coefficient space $\Lambda^q\mathbb C^N$. The new result supplies a uniform structural restriction within a proposed witness architecture; it does not replace the original all-$q$, all-$N$ proposition.
