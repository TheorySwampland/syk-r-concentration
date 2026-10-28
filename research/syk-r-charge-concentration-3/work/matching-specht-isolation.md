# Exact first-row restriction and Specht isolation

Date: 2026-10-28. Status: the first-row equality, four-term multiplicity criterion, and decomposable-highest obstruction below are proved from the stated inputs. No surviving matching-homology constituent is constructed, and no generic counterexample to RC is claimed. Independent review remains pending.

The unit [entry](../ENTRY.md) was read in full. This final-level branch uses the established matching correspondence and universal degree-$q$ vanishing without re-reviewing those proofs. No finite $(q,N)$ enumeration or numerical rank certificate is used.

## Actual representation convention

Fix odd $q\ge5$ and write

$$
N=3q+3,\qquad p=q+1,\qquad r=N-p=2q+2,
\qquad M=qm+r.
$$

Let $\mathcal M_q(M)$ be the matching complex of all $q$-subsets of an $M$-element set. A face with $j$ edges is oriented by its edge order and belongs to augmented chain degree $j-1$. Define

$$
h_{m,\lambda}
=\dim\operatorname{Hom}_{\mathfrak S_M}
\left([\lambda],\widetilde H_{m-1}(\mathcal M_q(M);\mathbb C)\right).
$$

The [exact clone/sign correspondence](../../syk-r-charge-concentration-2/work/universal-cycle-matching-complex.md) gives

$$
\boxed{
(\mathcal H_m^{q+1}(\mathbb C^N))^*\otimes\det\mathbb C^N
\cong
\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}\mathbb C^N{}^{\oplus h_{m,\lambda}}.}
\tag{1}
$$

The matching face orientation is essential. Before the total sign twist, the chain Frobenius characteristic is

$$
\operatorname{ch}\widetilde C_{j-1}(\mathcal M_q(M))
=e_j[h_q]h_{M-qj}.
\tag{2}
$$

Here $h_a,e_a$ are complete and elementary symmetric functions, and brackets denote plethysm. Internal permutations of an edge and permutations of unmatched labels act trivially; permutations of the edges act by sign. This is exactly the induction giving (2). The total sign twist transposes the Schur label. Since $q$ is odd, it changes the coefficient functor $\Lambda^j(\operatorname{Sym}^q)$ into $\operatorname{Sym}^j(\Lambda^q)$, retaining the actual polynomial differential of (1).

## The first row is forced to have full width

**Theorem.** At the first wall, every nonzero width-admissible constituent satisfies

$$
\boxed{h_{m,\lambda}\ne0,\ \lambda_1\le3q+3
\quad\Longrightarrow\quad\lambda_1=3q+3.}
\tag{3}
$$

**Proof.** Keep the same matching complex, coefficient degree $m$, and total size $M=qm+2q+2$, but apply its Schur functor in dimension

$$
N'=3q+2.
$$

Its physical exterior degree is now

$$
p'=N'+qm-M=q.
$$

The accepted [universal degree-$q$ vanishing](universal-capelli-threshold.md#the-all-deficit-obstruction) says

$$
\mathcal H_m^q(\mathbb C^{3q+2})=0
\qquad\text{for every }m\ge0.
$$

That statement uses generic degree-$q$ vanishing and torsionfreeness of the quotient by the primitive universal scalar column. Applying the same exact correspondence therefore gives

$$
0=\bigoplus_{\lambda_1\le3q+2}
\mathbb S_{\lambda'}\mathbb C^{3q+2}{}^{\oplus h_{m,\lambda}}.
$$

Every displayed Schur module is nonzero, and the sum is semisimple. Hence all these multiplicities vanish. Combining this with the upper width condition in (1) proves (3). $\square$

This is a statement about the complete matching homology and every coefficient channel. It does not assert that a single coefficient-Cartan summand is invariant under the differential. It is a new direct consequence of the accepted dimension-drop input, rather than a new proof of that input.

For the determinant-dual label $\nu=\lambda'$, condition (3) is $\nu_N\ge1$. Thus $\nu=(1^N)+\rho$ for a polynomial partition $\rho$, and the corresponding summand of the original universal cohomology is

$$
(\mathbb S_\nu V)^*\otimes\det V
\cong(\mathbb S_\rho V)^*.
\tag{4}
$$

The possible first-wall cohomology therefore has only dual-polynomial representation types. This restriction does not imply vanishing: the remaining multiplicities and the actual differentials are still unknown.

## All four chain terms are necessary

Put

$$
a_t(\lambda)
=[s_\lambda]\,e_{m+t}[h_q]h_{2q+2-qt},
\qquad t=-1,0,1,2.
\tag{5}
$$

For $m\ge1$, the entire $[\lambda]$-multiplicity complex with $\lambda_1\le N$ is

$$
\boxed{
\mathbb C^{a_2}\xrightarrow{d_2}
\mathbb C^{a_1}\xrightarrow{d_1}
\mathbb C^{a_0}\xrightarrow{d_0}
\mathbb C^{a_{-1}}\longrightarrow0.}
\tag{6}
$$

The four unmatched degrees are $2$, $q+2$, $2q+2$, and $3q+2$. There are no larger faces, since $M<q(m+3)$. At a smaller face size $j\le m-2$, the unmatched symmetric factor has degree at least $4q+2>N$. By the horizontal-strip Pieri rule, every resulting partition has first row at least that degree, so none passes the width bound. Thus no chain term has been dropped in (6).

The last map $d_0$ is surjective. In the dual universal description its cokernel is $\mathcal H_{m-1}^1(V)$, which is zero. One direct reason is that $C:V\to\Lambda^{q+1}V$ has an injective specialization: use the sum of volumes on two disjoint $q$-planes. Therefore the universal matrix is injective over the coefficient ring, and every homogeneous coefficient piece is injective. Duality gives the asserted surjection in (6).

Let $b_t$ be the homology dimension at the $a_t$ term. In particular $b_0=h_{m,\lambda}$ and $b_{-1}=0$. Exact rank counting gives

$$
\boxed{
h_{m,\lambda}
=a_0-a_{-1}-a_1+a_2+b_1-b_2.}
\tag{7}
$$

Consequently a sufficient numerical isolation criterion is

$$
\boxed{a_0>a_{-1}+a_1
\quad\Longrightarrow\quad h_{m,\lambda}>0.}
\tag{8}
$$

If $a_1=0$, the exact value is $h_{m,\lambda}=a_0-a_{-1}$. If the top differential $d_2$ is separately known injective on this isotypic component, then $b_2=0$, and the stronger sufficient criterion $a_0-a_{-1}-a_1+a_2>0$ applies.

The latter top-injectivity premise is not available merely from generic vanishing in physical degree $N-2$. That upper universal module can have torsion, so a fixed coefficient-degree isotypic homology group must not be discarded on the basis of its generic rank. Accordingly a positive four-term Euler coefficient alone does not prove the desired middle homology. Likewise $a_0>0$ is only chain occurrence.

No family meeting (8), and no full isotypic computation of the actual differentials in (6), has been obtained here.

## A uniform obstruction to decomposable highest wedges

There is a separate simple limitation on a common way to construct coefficient highest vectors in (2). Let $Z$ be a sufficiently large auxiliary vector space with ordered coordinates $x_1,x_2,\ldots$, and suppose

$$
w=f_1\wedge\cdots\wedge f_j
\in\Lambda^j(\operatorname{Sym}^qZ)
\tag{9}
$$

is a nonzero highest vector, with distinct degree-$q$ monomials $f_i$. Let its weight be $\mu$, and let $k$ be the largest variable index occurring in the monomial set.

**Lemma.** If $\mu_1\le N$, then

$$
\boxed{
k\le\left\lfloor\frac{N-1}{q-1}\right\rfloor,
\qquad
j\le\frac Nq\left\lfloor\frac{N-1}{q-1}\right\rfloor.}
\tag{10}
$$

**Proof.** The monomial span of the factors in (9) is Borel-stable. Indeed, an upper-root replacement of one factor by a monomial outside that span produces a wedge basis vector that cannot cancel with a replacement of a different factor. Hence every such replacement is already in the span.

Starting with any factor that uses $x_k$, raise its other $q-1$ factors to $x_1$, and then raise $x_k$ successively. The monomial set must contain

$$
x_1^q,\quad x_1^{q-1}x_2,\quad\ldots,\quad x_1^{q-1}x_k.
$$

Their contribution to the first weight is $(q-1)k+1$, so $\mu_1\ge(q-1)k+1$. This proves the first inequality. Since a highest weight is dominant and has support in its first $k$ entries,

$$
jq=|\mu|\le k\mu_1\le kN,
$$

which proves the second. $\square$

At $N=3q+3$, equation (10) gives $j\le14$ for every odd $q\ge5$, and $j\le10$ for $q\ge7$. If a coefficient summand $\mathbb S_\mu Z$ contributes through the unmatched symmetric factor to $\mathbb S_\lambda Z$, Pieri gives $\mu\subseteq\lambda$. Hence a target satisfying $\lambda_1\le N$ also has $\mu_1\le N$ and obeys this bound whenever its coefficient highest vector has form (9).

The accepted coefficient cutoff is $m\le6q-1$ at the first wall. Any surviving class therefore has $m\ge6q$, and all four adjacent coefficient degrees in (6) have $j\ge m-1\ge6q-1>14$. Thus

$$
\boxed{\text{No surviving first-wall constituent can be supplied by the decomposable monomial-highest ansatz (9).}}
\tag{11}
$$

This is not a general plethysm vanishing theorem. Highest vectors that are sums of monomial wedges are not covered, and (11) does not exclude the irreducible summands they generate. The separate [monomial nonvanishing-method analysis](matching-nonvanishing.md) treats actual divisor-saturated Koszul cycles; its hypothesis and obstruction are different.

## A still-admissible shape family

The necessary restrictions do leave explicit symbolic shapes. For odd $q\ge5$ and $s\ge3q-3$, set

$$
\lambda=((3q+3)^q,\ 2q+2,\ q^s),
\qquad m=s+3q+3.
\tag{12}
$$

Then $|\lambda|=qm+2q+2$, $m\ge6q$, and

$$
\lambda_1=3q+3,\qquad
\tau_q(\lambda)=2(q+1)^2\ge7q+2,
\qquad
\ell(\lambda)=m-2q-2\le m-q-1.
\tag{13}
$$

The last inequality uses the stronger accepted [deficit theorem](universal-deficit-threshold.md), rather than the earlier determinant-depth-three bound. Thus this family passes the current degree, first-row, tail, and row-count conditions.

Its transpose is

$$
\lambda'=
((s+q+1)^q,(q+1)^{q+2},q^{q+1})
=q(1^N)+((s+1)^q,1^{q+2}).
\tag{14}
$$

The second summand resembles a previously excluded total Cartan label, but adding a determinant rectangle is not the same as proving divisibility of every highest cycle by a scalar invariant. No such divisibility is established. Neither occurrence in a chain module nor nonzero homology is asserted for (12).

The remaining disproof problem is therefore precise: find actual nonzero homology in the full-width, many-row, superposed plethysm sector, for example by (8) or a cycle/cocycle pairing. The statements above narrow that problem and eliminate particular simple constructions; they do not settle the exact RC proposition.
