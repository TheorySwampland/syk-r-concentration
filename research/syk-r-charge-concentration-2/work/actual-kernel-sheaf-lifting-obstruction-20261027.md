# Actual kernel sheaf and the primitive lifting obstruction

Date: 2026-10-27. Author: Lacia. Status: an exact obstruction and conditional higher-rank theorem, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The actual obstruction map has a canonical global lifting class. Its vanishing is equivalent to alignment of all actual primitives. A polynomial contraction kernel of projective dimension at most $2q-3$ makes that class vanish, independently of its rank, generator degree, and rank-drop locus. There is also a stronger conclusion when the saturated dual image of the actual obstruction splits: its generic rank must then be at least $\binom{2q-3}{q-2}$.

The distinction between the full contraction kernel and the saturated image of the actual map is retained throughout. Neither is assumed to split or to have small projective dimension.

## Actual setup

Let $q\ge5$ be odd, $\dim R=m=3q-2$, $\ell=q-3$, and let $\gamma\in\Lambda^qR$ be balanced. Write

$$
\Gamma=\gamma\wedge:
\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R.
$$

Choose a nonzero class $b\in H_\gamma^{q+1}$ and an actual cycle representative $\widetilde b$. Put

$$
J=\ker\left[\Lambda^\ell R\xrightarrow{b}H_\gamma^{2q-2}\right],
\qquad B=J^\perp\subset\Lambda^\ell R^*,
\qquad r=\dim B=\rho(b).
$$

The unique actual primitive map satisfies

$$
F\widetilde b=\gamma P(F),\qquad
P:J\longrightarrow\Lambda^{\ell+1}R.
\tag{1}
$$

On $X=\mathbb P(R)$, with quotient bundle $\mathcal Q$, retain the bundles from the [actual extension theorem](actual-primitive-extension-across-rank-drop-20261025.md):

$$
\mathcal E=\Lambda^\ell\mathcal Q,
\quad \mathcal T=\Lambda^{\ell+1}\mathcal Q,
\quad \mathcal F=\Lambda^{\ell+2}\mathcal Q(1),
\quad A_0=\Lambda^{\ell+2}R.
$$

Their exact sequence is

$$
0\longrightarrow\mathcal T\xrightarrow{j}
A_0\otimes\mathcal O_X(1)\xrightarrow{\pi}\mathcal F
\longrightarrow0.
\tag{2}
$$

The actual maps, defined everywhere on $X$, are

$$
\Xi([F])=-\Gamma^{-1}(vF\widetilde b),
\qquad \Psi=\pi\Xi.
\tag{3}
$$

For $F\in J$, one has the literal identity $\Xi([F])=vP(F)$. In particular, $\Psi$ vanishes on the projected image of $J$.

## Two saturated sheaves

Let $S=\operatorname{Sym}(R^*)$ and let $v$ be its universal vector. The full polynomial contraction kernel is

$$
M=\ker\left[S\otimes B\xrightarrow{\iota_v}
S(1)\otimes\Lambda^{\ell-1}R^*\right].
\tag{4}
$$

Write $\mathcal K=\widetilde M$. Since the quotient of $M$ in the free source is torsion-free, $M$ is saturated and reflexive. The latter assertion follows from the depth lemma: at a prime of height at least two, the free middle term and torsion-free quotient give depth at least two for $M$. The sheaf has the equivalent description

$$
\mathcal K=(B\otimes\mathcal O_X)\cap\mathcal E^*
\quad\text{inside }\Lambda^\ell R^*\otimes\mathcal O_X.
\tag{5}
$$

The image of $\Psi^*$ belongs to (5), because it annihilates the projected image of $J$. Define

$$
\mathcal N=\operatorname{sat}_{\mathcal E^*}
\operatorname{im}(\Psi^*),
\qquad h=\operatorname{rank}\mathcal N=\operatorname{rank}\Psi.
\tag{6}
$$

Here saturation means that the quotient in $\mathcal E^*$ is torsion-free. Thus $\mathcal N$ is reflexive and is contained in $\mathcal K$: a section generically in $B\otimes\mathcal O_X$ stays there because its projection to the complementary constant bundle vanishes generically. The polynomial version is the intersection of the corresponding fraction-field subspace with $S\otimes B$; denote it by $N$.

In particular, $h$ can be smaller than the generic rank of $M$. The arguments below do not identify these ranks.

## Exact global obstruction

The dual actual map is a section

$$
t_b=\Psi^*\in
H^0(X,\mathcal F\otimes\mathcal K).
$$

Tensoring (2) by $\mathcal K$ is exact even when $\mathcal K$ is not locally free: sequence (2) splits locally. Define its connecting class

$$
\boxed{
\delta_b=\partial(t_b)\in
H^1(X,\mathcal T\otimes\mathcal K).
}
\tag{7}
$$

**Theorem 1.** The following are equivalent:

* $\delta_b=0$.
* There is a vector $u\in R$ such that $P(F)=Fu$ for every $F\in J$.

Consequently, either condition gives

$$
\boxed{
\rho(b)\ge R_q:=\binom{2q-3}{q-3}.
}
\tag{8}
$$

To prove the forward implication, lift $t_b$ to

$$
\widetilde t_b\in A_0\otimes H^0(X,\mathcal K(1)).
$$

The inclusion $\mathcal K\subset\mathcal E^*$ turns this lift into a map

$$
Z:\mathcal E\longrightarrow A_0\otimes\mathcal O_X(1)
$$

which vanishes on the projected image of $J$ and satisfies $\pi Z=\Psi$. Therefore $\Xi-Z$ factors through a global map $\mathcal E\to\mathcal T$. The established [quotient-bundle Hom calculation](seed-small-codimension-division-20261025.md) is

$$
H^0(X,\mathcal Hom(\mathcal E,\mathcal T))=R.
\tag{9}
$$

Thus $\Xi-Z=j(F\mapsto Fu)$ for one $u\in R$. On $J$ this says $v(P(F)-Fu)=0$ for every vector $v$. The degree $\ell+1<m$ then gives $P(F)=Fu$.

Conversely, suppose $P(F)=Fu$. The map $Z=\Xi-j(F\mapsto Fu)$ vanishes on the projected image of $J$. Its dual rows are therefore global sections of $\mathcal E^*(1)$ lying in $B\otimes\mathcal O_X(1)$, hence belong to $H^0(X,\mathcal K(1))$ by (5). These rows give the required lift $\widetilde t_b$, so $\delta_b=0$.

For (8), set $b_0=\widetilde b-\gamma u$. Its literal degree-$\ell$ annihilator is exactly $J$. Since $b\ne0$, also $b_0\ne0$. A nonzero coefficient of the $(q+1)$-form $b_0$ gives a diagonal multiplication minor of size $\binom{m-q-1}{\ell}=R_q$.

The class (7) is invariant under a change $\widetilde b\mapsto\widetilde b+\gamma c$. Such a change adds the map $j(F\mapsto Fc)$ to $\Xi$ and leaves $\Psi$, $J$, and $\mathcal K$ unchanged.

The same construction with $\mathcal N$ gives a class

$$
\delta_b^{\min}\in H^1(X,\mathcal T\otimes\mathcal N).
\tag{10}
$$

Its vanishing is sufficient for alignment and maps to (7). The converse is not asserted for (10): an aligned primitive can have a lift whose rows use directions in $\mathcal K$ outside $\mathcal N$.

## Homological dimension criterion

Put $n=\dim X=3q-3$ and $p=\ell+1=q-2$. For every integer $a$,

$$
H^i(X,\Lambda^p\mathcal Q(a))=0
\qquad(1\le i<n-p=2q-1).
\tag{11}
$$

Indeed, the exterior quotient resolution has length $p$ and terms

$$
\mathcal O(a-p),\ R\otimes\mathcal O(a-p+1),\ldots,
\Lambda^pR\otimes\mathcal O(a).
$$

Projective line-bundle cohomology vanishes in every degree strictly between $0$ and $n$, for every twist; see [Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS). Resolving a positive cohomology degree $i$ in (11) uses only line-bundle cohomology in degrees $i,\ldots,i+p<n$, proving the assertion. No bound on $a$ is needed.

**Theorem 2.** Suppose $\mathcal K$ has a resolution by finite sums of line bundles of length at most $2q-3$. Then $\delta_b=0$, so the primitives align and (8) holds. The same sufficient condition applies to $\mathcal N$.

For a resolution

$$
0\longrightarrow L_a\longrightarrow\cdots\longrightarrow L_0
\longrightarrow\mathcal K\longrightarrow0,
\qquad a\le2q-3,
$$

tensor by the locally free bundle $\mathcal T$. Successive connecting maps inject $H^1(\mathcal T\otimes\mathcal K)$ into cohomology in degree $a+1$ of $\mathcal T\otimes L_a$. Each required group of $\mathcal T\otimes L_j$ vanishes by (11), since $a+1\le2q-2$. Thus $H^1(\mathcal T\otimes\mathcal K)=0$.

In terms of the polynomial module (4), a usable sufficient condition is

$$
\boxed{
\operatorname{pd}_S M\le2q-3
\quad\Longleftrightarrow\quad
\operatorname{depth}_{S_+}M\ge q+1.
}
\tag{12}
$$

The implication from the left side to the theorem follows by sheafifying a graded free resolution. The equivalence in (12) is the [Auslander–Buchsbaum formula](https://stacks.math.columbia.edu/tag/090U) at the homogeneous maximal ideal of the polynomial ring of dimension $m=3q-2$. The same statement applies to $N$ when it is nonzero.

Taking the contrapositive gives a necessary homological obstruction for every class below the exponential rank threshold:

$$
\boxed{
\rho(b)<R_q
\quad\Longrightarrow\quad
\begin{cases}
\operatorname{pd}_S M\ge2q-2,\\
\operatorname{depth}_{S_+}M\le q.
\end{cases}
}
\tag{13}
$$

Moreover $\Psi\ne0$ in this range, and the same two inequalities hold for $N$. These are necessary conditions on the actual saturated kernels, not bounds inferred from their ranks alone.

## Split image and actual rank compression

When a sheaf in the preceding argument splits, the actual inverse yields an additional rank conclusion that does not follow merely from Theorem 2.

**Theorem 3.** Suppose the saturated actual image (6) splits:

$$
\mathcal N\cong\bigoplus_{i=1}^h\mathcal O_X(-d_i),
\qquad h>0.
\tag{14}
$$

Then every $d_i=1$. There is a vector $u\in R$ such that

$$
\boxed{
\operatorname{rank}\left[
(\widetilde b-\gamma u):\Lambda^{q-2}R\longrightarrow
\Lambda^{2q-1}R
\right]=h
\ge R'_q:=\binom{2q-3}{q-2}.
}
\tag{15}
$$

In particular, $P(F)=Fu$ on $J$.

Every summand in (14) has $d_i\ge1$. Its inclusion in $B\otimes\mathcal O_X$ first forces $d_i\ge0$. Degree zero would give a nonzero constant $\ell$-form annihilated by contraction with every $v$, which is impossible.

Dualizing the factorization of $\Psi^*$ through (14), write

$$
\Psi=\sum_{i=1}^h\tau_i\sigma_i,
\quad
\sigma_i:\mathcal E\longrightarrow\mathcal O_X(d_i),
\quad
\tau_i\in H^0(X,\mathcal F(-d_i)).
\tag{16}
$$

If $d_i\ge2$, then $H^0(\mathcal F(-d_i))=0$. For $d_i=2$, the exterior quotient resolution of $\Lambda^{\ell+2}\mathcal Q(-1)$ has only acyclic line-bundle terms of twists $-1,\ldots,-(\ell+3)$, all strictly greater than $-m$. Larger $d_i$ reduce to this case by multiplication by a nonzero polynomial. Thus $\tau_i=0$ for such a summand. This would contradict the definition of $\mathcal N$ as the saturated rank-$h$ image. Hence all $d_i=1$.

The contraction equation for the linear map $\sigma_i$ polarizes to a constant alternating form

$$
\phi_i\in\Lambda^{\ell+1}R^*,
\qquad \sigma_i([F])=\phi_i(vF).
\tag{17}
$$

For completeness, if $v\mapsto\lambda_i(v)$ is its linear $\ell$-form, then $\iota_v\lambda_i(v)=0$ gives $\iota_w\lambda_i(v)+\iota_v\lambda_i(w)=0$. Thus the multilinear tensor $\lambda_i(v)(w_1,\ldots,w_\ell)$ is alternating in the first two entries and already alternating in the last $\ell$ entries, proving (17).

Every $\tau_i\in H^0(X,\Lambda^{\ell+2}\mathcal Q)$ lifts uniquely to a constant

$$
a_i\in\Lambda^{\ell+2}R.
\tag{18}
$$

Here $H^0(\Lambda^{\ell+2}\mathcal Q)=\Lambda^{\ell+2}R$ follows from its exterior quotient resolution. The map $\sum_i a_i\sigma_i$ is therefore a global lift of $\Psi$ that vanishes on $J$. Subtracting it from the actual $\Xi$ and using (9) gives

$$
-\Gamma^{-1}(vF\widetilde b)
=vFu+\sum_i\phi_i(vF)a_i.
\tag{19}
$$

Products $vF$ span $\Lambda^{\ell+1}R$, so for every $A\in\Lambda^{q-2}R$,

$$
\Gamma^{-1}\bigl(A(\widetilde b-\gamma u)\bigr)
=-\sum_i\phi_i(A)a_i.
\tag{20}
$$

The sign uses $A\gamma=-\gamma A$, since $q-2$ and $q$ are odd. The forms $\phi_i$ are linearly independent because the inclusion in (14) has generic rank $h$. The vectors $a_i$ are linearly independent because (16) has generic rank $h$. Consequently the right side of (20) has constant linear rank exactly $h$.

The normalized representative $b_0=\widetilde b-\gamma u$ is nonzero. Choose a nonzero coefficient indexed by a $(q+1)$-subset $S_0$. Restrict multiplication columns to $(q-2)$-subsets $T$ of its complement and output rows to $S_0\cup T$. The resulting diagonal minor has size $\binom{2q-3}{q-2}$, proving (15).

There is a full-kernel version. If

$$
\mathcal K\cong\bigoplus_i\mathcal O_X(-d_i),
$$

then all $d_i\ge1$, and the number $s_1$ of degree-one summands satisfies

$$
\boxed{s_1\ge R'_q.}
\tag{21}
$$

Indeed, terms of degree at least two in (16) contribute zero. The same calculation gives a normalized multiplication map of rank at most $s_1$, while its nonzero coefficient minor gives rank at least $R'_q$. No equality with the generic rank of $\Psi$ is asserted in this full-kernel version.

## Scope

The generic-nullity-two branch is already excluded for an actual nonzero class: the actual quadratic factor family has generic rank at most the contraction nullity, so the [rank-two quadratic theorem](balanced-kernel-rank-two-defect.md) would give $\rho(b)\le5$, contrary to the established $\rho(b)\ge q+1$. Thus treating that branch alone would not extend the effective rank range.

The new higher-rank information is (7), (13), and (15). A surviving low-rank class has a specific nonzero global lifting class and a long free resolution for both relevant saturated kernels. A split actual-image sheaf is possible only at exponential generic rank. These conclusions use the actual maps $\Xi$ and $\Psi$, and the final compression uses the same balanced inverse as the primitive equation.

The argument does not prove that the actual kernels have short resolutions or split. Symmetry of the factor map alone supplies neither property. Controlling the class (7), or proving a suitable homological bound for these actual contraction modules, remains necessary for an unconditional extension. No new RC case or restricted $9\rho$ conormal estimate follows here.
