# Quantitative collective strength of the Laughlin coefficient net

Date: 2026-10-08. Author: Lacia, `/root/exterior_strength_bridge`. The adjacent-flow domination estimate was developed with `/root/exterior_strength_bridge/vandermonde_partition_literature/analytic_geometric_search` and checked separately by the parent. Status: complete contributor derivation, with a complete independent contributor check and whole-file readback passed by `/root/exterior_strength_bridge/block_bridge_check`; a fresh whole-source review remains pending. No computation, parameter scan, characteristic reduction, aggregate edit, or commit is used. The Markdown style skill is applied.

The three actual coefficient forms have collective exterior strength growing at least as a fixed positive power of $m$. This supplies a quantitative lower bound for the hypothesis of the [strength-to-Koszul bridge](exterior-strength-koszul-bridge.md); that bridge still has a non-effective threshold. The independent common-block quotient gives a more direct exactness argument and is not used in this proof.

## Statement

Fix $r\ge2$ and an odd positive integer $m$. On $V=\mathbb C[u]_{\le m(r-1)+2}$, let

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{i=1}^r(1-zu_i)^m,
\qquad j=0,1,2.
\tag{1}
\]

For an exterior form $F$, its strength is the least number of products of two homogeneous positive-degree exterior forms summing to $F$. Put $\operatorname{str}(0)=0$ and

\[
\operatorname{cstr}(A_0,A_1,A_2)
=\min_{0\ne c\in\mathbb C^3}\operatorname{str}\left(\sum_{j=0}^2c_jA_j\right),
\qquad M_r=\binom r{\lfloor r/2\rfloor}.
\]

**Theorem.** For every integer $n\ge2$, if

\[
m\ge36r(r-1)(n^{r-1}-1)^2,
\tag{2}
\]

then

\[
\operatorname{cstr}(A_0,A_1,A_2)\ge
\left\lceil\frac n{M_r}\right\rceil.
\tag{3}
\]

In particular, for fixed $r$ this collective strength is $\Omega_r(m^{1/(2r-2)})$ as $m$ tends to infinity through odd integers. The theorem applies to odd and even $r$; bounded Koszul exactness uses even $r$.

## Coefficient domination

Consider $\Delta_R(x)^m$ for $R\ge3$. Write its root exponent as $b_i=m(i-1)$ and a fixed offset as $\delta_i$, with $\sum_i\delta_i=0$. Suppose its prefix sums

\[
D_\ell=\sum_{i\le\ell}\delta_i
\quad(1\le\ell<R)
\]

are nonnegative integers bounded by $S\ge1$. In

\[
\Delta_R(x)^m=\prod_{i=1}^R x_i^{m(i-1)}
\prod_{a<b}(1-x_a/x_b)^m,
\tag{4}
\]

a term contributing to exponent $b+\delta$ is described by nonnegative transfer multiplicities $k_{ab}$ satisfying

\[
\delta_i=\sum_{b>i}k_{ib}-\sum_{a<i}k_{ai},
\qquad
\sum_{a\le\ell<b}k_{ab}=D_\ell.
\tag{5}
\]

There are finitely many such flows. The adjacent flow $k_{\ell,\ell+1}=D_\ell$, with all other multiplicities zero, contributes

\[
T_0=(-1)^{\sum_\ell D_\ell}\prod_{\ell=1}^{R-1}\binom m{D_\ell},
\tag{6}
\]

which is nonzero for $m\ge2S$.

For any other flow, let $q_{ab}=k_{ab}$ on the long edges $b-a\ge2$, and put

\[
z_\ell=\sum_{a\le\ell<b\,;\,b-a\ge2}q_{ab}.
\]

The remaining adjacent multiplicity is uniquely $D_\ell-z_\ell\ge0$. If $m\ge2S$, then

\[
\frac{\binom m{D_\ell-z_\ell}}{\binom m{D_\ell}}
\le\left(\frac{2S}{m}\right)^{z_\ell},
\qquad
\binom m{q_{ab}}\le\frac{m^{q_{ab}}}{q_{ab}!}.
\tag{7}
\]

Thus its absolute contribution divided by $|T_0|$ is at most

\[
\prod_{b-a\ge2}
\frac{\left[m(2S/m)^{b-a}\right]^{q_{ab}}}{q_{ab}!}.
\tag{8}
\]

There are $L=(R-1)(R-2)/2$ long edges. Summing (8) over all nonzero nonnegative long-edge tuples enlarges the feasible set, and gives the upper bound

\[
\exp\left(\sum_{b-a\ge2}m(2S/m)^{b-a}\right)-1
\le\exp(4LS^2/m)-1.
\tag{9}
\]

Consequently $m\ge8LS^2$ makes this bound at most $e^{1/2}-1<1$. The adjacent contribution strictly dominates the sum of the absolute values of all other contributions, so the coefficient at $b+\delta$ is nonzero. All signs are retained in (6); (9) prevents their cancellation. Zero prefixes cause no problem, since they force every crossing transfer to be zero. The cases $S=0$ or $R=2$ have only the adjacent flow and can be handled directly; the application below always has $S\ge3$ and $R\ge3$.

## Diagonal restriction

Fix $n\ge2$, and put

\[
a_i=n^{i-1}\ (1\le i<r),\qquad
A=\sum_{i<r}a_i,\qquad
S=3(n^{r-1}-1)=3(n-1)A.
\tag{10}
\]

Take a nonzero combination $F=\sum_{h=0}^2c_hA_h$ and choose $j$ with $c_j\ne0$. In tensor leg $i<r$, retain exactly the monomial exponents

\[
e_i(k)=m(i-1)+3a_i k,
\qquad 0\le k<n;
\]

in the last leg retain

\[
e_r(k)=m(r-1)-3Ak+j,
\qquad0\le k<n.
\tag{11}
\]

These are distinct within each leg. They lie in the actual cutoff $0\le e\le m(r-1)+2$ whenever $m\ge S$, which follows from (2).

Let $D=mr(r-1)/2$. The total degree selected by labels $k_1,\ldots,k_r$ is

\[
D+j+3\left(\sum_{i<r}a_i k_i-Ak_r\right).
\]

The component $A_h$ is homogeneous of total degree $D+h$. Since $h,j\in\{0,1,2\}$, equality first forces $h=j$, and then

\[
\sum_{i<r}n^{i-1}(k_i-k_r)=0.
\tag{12}
\]

Successive reduction modulo $n$ forces $k_i=k_r$ for every $i$: each difference is in $[-(n-1),n-1]$. Therefore the retained tensor is diagonal.

To prove that all its diagonal entries are nonzero, introduce one additional variable $v$. Equation (1) gives the exact identity

\[
A_j(U)=[v^{rm-j}]\Delta_{r+1}(u_1,\ldots,u_r,v)^m.
\tag{13}
\]

For the diagonal label $k$, the offset from the root exponent of this $(r+1)$-variable Vandermonde power is

\[
\delta=(3a_1k,\ldots,3a_{r-1}k,\ j-3Ak,\ -j).
\tag{14}
\]

Its first $r-1$ prefixes are $3k\sum_{i\le\ell}a_i$, and its final prefix is $j$. All lie in $[0,S]$, since $S\ge3$. Here $R=r+1$, so $L=r(r-1)/2$, and (2) is exactly $m\ge8LS^2$. Coefficient domination applies, including for $r=2$ because the auxiliary Vandermonde then has three variables and $L=1$. The diagonal entries are nonzero multiples of $c_j$.

## Partition rank and exterior strength

Naslund's [Lemma 11, pp. 6–7](https://arxiv.org/pdf/1701.04475), in *The Partition Rank of a Tensor and $k$-Right Corners in $\mathbb F_q^n$*, states that a diagonal tensor with $n$ nonzero diagonal entries has partition rank $n$. The lemma holds over an arbitrary field, so it applies here over $\mathbb C$. Partition rank cannot increase under separate linear maps on the tensor legs. Thus (11)–(14) prove

\[
\operatorname{pr}(\iota_rF)\ge n,
\tag{15}
\]

where $\iota_r:\Lambda^rV\to V^{\otimes r}$ is unnormalized antisymmetrization, equivalently the alternating polynomial coefficient tensor under the Slater convention.

For a product $G\wedge H$ with $\deg G=a$ and $\deg H=r-a$, the shuffle formula for $\iota_r(G\wedge H)$ has $\binom ra$ terms. Each term separates across a nontrivial partition of the tensor legs, so it has partition rank at most one. Hence every exterior form satisfies

\[
\operatorname{pr}(\iota_rF)\le M_r\operatorname{str}(F).
\tag{16}
\]

Combining (15) and (16) gives (3), uniformly for every nonzero $c$. No lower bound on slice rank is substituted for partition rank, and the separate maps used in (11) are used only for the tensor-rank estimate, not as a common exterior quotient.

This result proves the previously missing qualitative growth of collective strength and gives an explicit lower bound. It does not make the universality threshold effective, settle a moving central cohomology window, or prove full RC.
