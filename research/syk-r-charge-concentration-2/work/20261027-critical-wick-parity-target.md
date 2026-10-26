# Critical Wick block and its parity floor

Date: 2026-10-27. Author: Lacia research team.

Status: exact kernel and parity refinement, with a conditional construction target, awaiting independent review. The Pfaffian replacement family is not ruled out by its previously established permanent kernel at the direct critical dimension. Its parity-adjusted permanent corank is at least the explicit integer in (7), which is at most $q$. No upper bound for its actual corank is proved.

The [unit entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual critical family

Let $q=2m+1\ge3$ be odd and write

$$
V=A\oplus B,\qquad \dim A=q,\qquad \dim B=2q.
$$

For arbitrary actual two-forms $\beta_{ij}\in\Lambda^2B$, with $\beta_{ji}=-\beta_{ij}$, put

$$
D=\sum_{i<j}\beta_{ij}\iota_{a_j^*}\iota_{a_i^*},
\qquad C_r=\frac{D^r}{r!}\operatorname{vol}_A,
\qquad C=\sum_{r=0}^{m}C_r.
\tag{1}
$$

The [exact Wick decomposition](pfaffian-replacement-wick.md#exact-wick-block), specialized to its parameter $p=q$, gives an invertible congruence $W=\exp(-D)$ under which the critical alternating form $\operatorname{top}_V(Cxy)$ splits into blocks

$$
M_s(\beta)\quad\text{on}\quad
E_s=\Lambda^sA\otimes\Lambda^{q-s}B,
\qquad 0\le s\le q.
\tag{2}
$$

Its entries, up to the fixed block sign, are the top pairings with

$$
\det(\beta_{ij})_{i\in I,j\in J}.
$$

In particular,

$$
\operatorname{corank}(C:\Lambda^qV\to\Lambda^{2q}V)
=\sum_{s=0}^q\operatorname{corank}M_s(\beta).
\tag{3}
$$

Every block is alternating because the original source degree $q$ is odd. Its dimension is

$$
n_s=\binom qs\binom{2q}{q-s}.
\tag{4}
$$

All entries and all blocks depend on the same two-form matrix $\beta$. Choosing unrelated block matrices would change the construction.

## Canonical kernel in every odd block

The mutual-annihilation identities in the Wick note give $C_rC_t=0$ for all $r,t$. Hence every $C_r$ lies in the actual critical kernel. More precisely, each odd block $s=q-2r$ has the actual kernel vector $C_r$ after the congruence in (2).

To see the last assertion, the finite-dimensional space $K_0=\langle C_0,\ldots,C_m\rangle$ is preserved by $W$ and $W^{-1}$: one has $DC_r=(r+1)C_{r+1}$. Thus $W(K_0)\subset K_0$ and every $C_r$ belongs to the radical of the congruent form. Each $C_r$ has only the $A$-degree $q-2r$, so block orthogonality puts it in the corresponding block radical.

All $C_r$ are simultaneously nonzero on a nonempty parameter open. For example, take $\beta_{ij}=h_{ij}\omega$, where $h$ is a scalar skew matrix of rank $q-1$ and $\omega$ is symplectic on $B$. The nonzero contraction powers of $h$ and the nonzero powers $\omega^r$ give $C_r\ne0$ for $0\le r\le m$. Thus every odd block has generic corank at least one, and upper semicontinuity extends the resulting rank bound to every specialization, including those where $C_r$ itself vanishes.

An alternating block has corank of the same parity as its dimension. Consequently,

$$
\operatorname{corank}M_s\ge
\begin{cases}
1,&s\text{ odd and }n_s\text{ odd},\\
2,&s\text{ odd and }n_s\text{ even},\\
0,&s\text{ even}.
\end{cases}
\tag{5}
$$

For even $s$, $q-s$ is odd, and $\binom{2q}{q-s}$ is even. Thus (5) already contains every parity requirement on the even blocks.

## Exact binary count

Define $c(q)$ to be the number of adjacent pairs of ones in the binary expansion of $q$, counting overlapping pairs. Equivalently, $c(q)$ is the number of one bits in the bitwise intersection of $q$ and $\lfloor q/2\rfloor$.

Write $s=2a+1$ and $r=m-a$. Reduction of the binomial coefficients modulo two gives

$$
n_{2a+1}\equiv
\binom ma\binom qr\pmod2.
\tag{6}
$$

The first factor is odd exactly when the one bits of $a$ are a subset of the one bits of $m$. In that case subtraction $r=m-a$ has no borrow, so $r$ is the complementary subset of those bits. The second factor is odd exactly when the bits of $r$ are also a subset of the bits of $q$. The possible $r$ are therefore precisely the bit subsets of $m\mathbin{\&}q$. Their number is $2^{c(q)}$.

This parity criterion follows directly from $(1+t)^n=\prod_{j:n_j=1}(1+t^{2^j})$ over $\mathbb F_2$; it is an identity for the complete parameter range, not an instance calculation.

There are $m+1=(q+1)/2$ odd blocks. Exactly $2^{c(q)}$ have odd dimension. Summing (5) yields the strengthened universal lower bound

$$
\boxed{\qquad
\operatorname{corank}(C:\Lambda^qV\to\Lambda^{2q}V)
\ge q+1-2^{c(q)}.
\qquad}
\tag{7}
$$

The bound lies between $(q+1)/2$ and $q$. Its parity agrees with $\binom{3q}q$, since the decomposition (2) expresses that dimension as the sum of the $n_s$.

## Conditional construction target

Let $h_q=\lfloor\sqrt{q-4}\rfloor$ in the range of the [growing seed rigidity theorem](seed-square-root-contraction-rigidity-20261025.md#common-radical-and-critical-quotient). A sufficient critical witness is one actual matrix $\beta$ for which

$$
\sum_{s=0}^q\operatorname{corank}M_s(\beta)\le q+h_q.
\tag{8}
$$

Indeed $C\ne0$, because $C_0=\operatorname{vol}_A$, and its critical cohomology has dimension equal to the left side minus one. Equation (8) gives the quotient allowance required by that seed theorem, under its explicit eventual threshold.

In particular, attainment of the parity minima in (5) would give

$$
\dim H_C^q=q-2^{c(q)}\le q-1,
\tag{9}
$$

which is stronger than the required allowance. More generally, the construction can tolerate total excess corank over (7) of at most $h_q-1+2^{c(q)}$.

Separate nonempty parameter opens proving each proposed block bound would have a nonempty intersection, since the two-form parameter space is irreducible and there are only $q+1$ blocks for a fixed $q$. This observation allows a blockwise construction strategy while retaining one common $\beta$ in the final coefficient. No such nonempty block opens are established here.

The earlier Wick obstruction at source degree $p=q+2$ uses the larger lower bound $((q+1)/2)\binom{2p}{p-q}$ and remains valid. It cannot be imported at $p=q$, where the binomial factor is one. Conversely, (7) is only a lower bound and is not evidence that all remaining block radicals vanish.

There are concrete reasons not to replace the remaining rank question by a genericity assertion. The unrestricted critical cubic in nine variables has corank at least four, by the structural part of [Lundqvist–Nicklasson, Proposition 4.4](https://arxiv.org/pdf/1803.03563). Thus parity-minimal attainment in (5) cannot be asserted for all odd orders. This known exception is retained; no finite computation is performed here. For arbitrary $q$, the common-power specialization used to establish $C_r\ne0$ has much larger kernels and is not a rank witness. More broadly, the [paired-body parity obstruction](20261027-critical-paired-body-parity.md) excludes every specialization in which all $\beta_{ij}$ lie in the span of one fixed collection of $q$ physical pair forms.

The remaining task is an actual rank estimate for these determinant-form blocks using two-forms outside that paired subalgebra. Neither ordinary Koszulness nor a formal Pfaffian resolution over an independent polynomial ring provides such an estimate after specialization into $\Lambda B$; the principal-quotient distinction remains as recorded in the [PD3 boundary note](alternating-endpoint-pd3-koszul-boundary.md).
