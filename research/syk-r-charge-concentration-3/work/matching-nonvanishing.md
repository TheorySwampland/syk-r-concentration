# Width obstruction for matching nonvanishing

Date: 2026-10-28. Status: the uniform monomial-class obstruction below is proved. It excludes a standard construction of genuine Veronese and matching homology from the width range needed for an RC counterexample. It does not exclude arbitrary matching homology, prove RC, or construct a generic counterexample. Independent review is pending.

The unit [entry](../ENTRY.md) was read in full. The [matching dictionary](../../syk-r-charge-concentration-2/work/universal-cycle-matching-complex.md), [tail restriction](matching-ray-threshold.md), and [normalized-slice restriction](universal-normal-slice.md) are used as established inputs, without re-review. No finite physical parameter enumeration or numerical rank calculation is used. The Markdown style skill is applied to this note.

## Actual first-wall target

Let $q\ge5$ be odd, and put

$$
N=3q+3,\qquad p=q+1,\qquad r=N-p=2q+2,\qquad M=qm+r.
$$

Write $\mathcal M_q(M)$ for the complete q-uniform matching complex on M labeled vertices, with oriented matching faces. If $h_{m,\lambda}$ is the multiplicity of the Specht representation $[\lambda]$ in $\widetilde H_{m-1}(\mathcal M_q(M);\mathbb C)$, then the exact inherited correspondence is

$$
(\mathcal H_m^{q+1})^*\otimes\det V
\cong\bigoplus_{\lambda_1\le3q+3}
\mathbb S_{\lambda'}V^{\oplus h_{m,\lambda}}.
\tag{1}
$$

The transpose comes from the total permutation-sign twist. Before that twist, a matching chain with j edges has character $e_j[h_q]h_{M-qj}$: each q-edge is internally unordered, permutations of edges carry the orientation sign, and unmatched labels carry the trivial character. After the sign twist, odd q makes the edge coefficient factors symmetric and the unmatched factor exterior. This is the established actual differential, including its coefficient multiplicities.

At this first wall the determinant-dual strand has four possible stages, with edge counts and unmatched degrees

$$
\begin{array}{c|cccc}
j&m-1&m&m+1&m+2\\
M-qj&3q+2&2q+2&q+2&2.
\end{array}
\tag{2}
$$

Omitting the last stage would change the complex. The physical universal module at degree $q+1$ is torsion-free, so a nonzero constituent satisfying (1) would give a generic first-wall RC defect. Unrestricted matching nonvanishing without its width condition does not do so.

The companion [Specht-isolation note](matching-specht-isolation.md) sharpens (1) to exact width $\lambda_1=3q+3$, by applying the same functor in dimension $3q+2$ and using the accepted universal degree-$q$ vanishing. Together with the [deficit theorem](universal-deficit-threshold.md), a candidate must satisfy $\tau_q(\lambda)\ge7q+2$ and $\ell(\lambda)\le m-q-1$. The monomial obstruction below is independent of those stronger restrictions.

For a sufficiently large auxiliary space Z, the untwisted Schur construction identifies the same multiplicities with the Veronese syzygy functor

$$
K_{m,2}(Z,2;q):=
H\left[
\Lambda^{m+1}\operatorname{Sym}^qZ\otimes\operatorname{Sym}^{q+2}Z
\longrightarrow
\Lambda^m\operatorname{Sym}^qZ\otimes\operatorname{Sym}^{2q+2}Z
\longrightarrow
\Lambda^{m-1}\operatorname{Sym}^qZ\otimes\operatorname{Sym}^{3q+2}Z
\right].
\tag{3}
$$

The preceding term is $\Lambda^{m+2}\operatorname{Sym}^qZ\otimes\operatorname{Sym}^2Z$. Taking $\dim Z\ge M$ avoids Schur length truncation. A nonzero torus weight in (3) still needs representation-theoretic control of its first row; balanced weights alone do not supply a bounded first row.

## The monomial nonvanishing construction

The primary input here is [Ein–Erman–Lazarsfeld, Section 2, Lemma 2.3 and Corollary 2.4](https://arxiv.org/pdf/1501.01612). Their Artinian reduction replaces the polynomial ring by

$$
\overline R=\mathbb C[x_1,\ldots,x_a]/(x_1^q,\ldots,x_a^q).
$$

For a nonzero monomial $f\in\overline R_{2q+2}$, let $D_f$ be all degree-q monomials dividing f, and let $Z_f$ be all degree-q monomials annihilating f. If $D_f\subseteq Z_f$, every nonzero monomial vector

$$
z=(\det D_f\wedge\zeta)\otimes f,
\qquad\zeta\in\Lambda^\bullet Z_f,
\tag{4}
$$

is a genuine nonboundary cycle. The determinant notation means the wedge of every distinct monomial in $D_f$; factors of $\zeta$ cannot repeat those factors.

For the representation question, the Artinian reduction preserves torus weights. Indeed, the eliminated pure powers form a torus-homogeneous regular sequence. Tensoring a torus-equivariant free resolution with that quotient preserves exactness and its multigraded generators; after tensoring with the residue field, the same multigraded Tor space is obtained. This does not claim that the Artinian quotient itself is a $\mathrm{GL}(Z)$ representation. One transports the torus class back to (3), where the full general linear group acts.

## A uniform divisor-count lemma

**Lemma.** Suppose $q\ge5$, $1\le a_i\le q-1$, and

$$
\sum_{i=1}^k a_i=2q+2.
$$

Then

$$
\boxed{
[t^q]\prod_{i=1}^k(1+t+\cdots+t^{a_i})\ge4k.}
\tag{5}
$$

The assumptions force $3\le k\le2q+2$. This coefficient is exactly $|D_f|$ for a monomial f with positive exponent vector $(a_1,\ldots,a_k)$.

**Proof.** Write $A_a(t)=1+t+\cdots+t^a$. If $a\ge b\ge1$ and the transfer stays within the exponent bounds, then

$$
A_aA_b-A_{a+1}A_{b-1}
=t^b+t^{b+1}+\cdots+t^a.
\tag{6}
$$

Thus concentrating exponent mass, while keeping all k exponents positive and bounded by $q-1$, can only decrease every coefficient of the product. A minimum is attained by filling exponents to $q-1$ successively, with at most one intermediate exponent and all remaining exponents one.

If $3\le k\le6$, the minimizing product is

$$
A_{q-1}^2 A_{7-k}(1+t)^{k-3}.
$$

This includes $q=5,k=3$, where its three displayed nontrivial exponents all equal four. The last two factors have degree four, are symmetric, have constant coefficient one, and have coefficient sum $(8-k)2^{k-3}$. The coefficient of degree q is therefore exactly

$$
(q-1)(8-k)2^{k-3}-2.
\tag{7}
$$

At $q\ge5$ this is at least $4k$ for each of the four possible k: the corresponding expressions are $5q-7$, $8q-10$, $12q-14$, and $16q-18$. This is a symbolic coefficient calculation, not a physical instance calculation.

If $7\le k\le q+4$, the minimizing product is

$$
A_{q-1}A_{q+5-k}(1+t)^{k-2}.
$$

Put $s=k-2$. Every coefficient of $A_{q-1}A_{q+5-k}$ in degrees $0,\ldots,q$ is at least one. Consequently its degree-q product coefficient is at least

$$
\sum_{j=0}^{\min(s,q)}\binom sj.
\tag{8}
$$

For $s\le q$ this is $2^s\ge4(s+2)$ since $s\ge5$. For $s=q+1$ it is $2^s-1\ge4(s+2)$ since $s\ge6$. For $s=q+2$ it is $2^s-s-1\ge4(s+2)$ since $s\ge7$. The inequalities persist as s grows, by doubling the exponential term. Each bound is $4k$.

Finally, if $q+5\le k\le2q+2$, the minimizing product is

$$
A_{2q+3-k}(1+t)^{k-1}.
$$

Put $s=k-1\ge9$. Its degree-q coefficient is the sum of $\binom sj$ over

$$
s-q-2\le j\le q.
$$

This interval contains $\lfloor s/2\rfloor$. Hence the coefficient is at least

$$
\binom{s}{\lfloor s/2\rfloor}
\ge\binom s3
\ge4(s+1)=4k,
$$

where the final polynomial inequality holds for every $s\ge9$. These three ranges cover all possible k and prove (5). $\square$

## Every divisor-saturated monomial class misses the required width

**Theorem.** For every odd $q\ge5$, every class of the form (4), transported to the actual Veronese group (3), generates a $\mathrm{GL}(Z)$ subrepresentation whose every irreducible constituent satisfies

$$
\boxed{\lambda_1\ge4q+1>3q+3.}
\tag{9}
$$

Thus no such class contributes to the first-wall universal cohomology in (1), in any coefficient degree m or auxiliary dimension.

**Proof.** Let I be the support of f, with $|I|=k$. The mandatory divisor wedge in (4) contributes total torus weight $q|D_f|$ on these k coordinates; f contributes $2q+2$ more. Every additional factor of $\zeta$ has nonnegative weight, so the total weight $\beta$ of the transported class satisfies

$$
\sum_{i\in I}\beta_i\ge q|D_f|+2q+2
\ge4qk+2q+2.
$$

Therefore $\max_{i\in I}\beta_i>4q$, and integrality gives a coordinate at least $4q+1$. Every irreducible $\mathbb S_\lambda Z$ containing that weight has $\lambda_1\ge\max_i\beta_i$: equivalently, the highest partition dominates the sorted weight, or every coordinate of a semistandard weight is at most the first-row length. A weight vector has nonzero projection only to irreducibles containing its weight. Its full group span therefore has no constituent with smaller first row. This proves (9). $\square$

This is a statement about genuine nonzero homology constructions, not merely about a monomial chain. It also excludes arbitrary linear combinations of their general-linear translates from the desired width range, since the sum of their generated modules still has only the excluded constituents. It does not assert that these constructions span the full Veronese syzygy module.

For the usual concentrated choice

$$
f=x_1^{q-1}x_2^{q-1}x_3^4,
$$

one has $|D_f|=5q-7$, and the mandatory weight in either of the first two coordinates is already

$$
\frac{5q^2-15q+18}{2}.
\tag{10}
$$

This illustrates the large width of an explicit genuine nonvanishing family, uniformly in q. Formula (9) is stronger in scope because it applies to every permitted monomial f, not just this concentrated one.

## Literature boundary and remaining candidate

Two other source interfaces were checked directly. [Shareshian–Wachs, Section 5](https://arxiv.org/pdf/0808.3114) studies top matching homology and includes an explicit top-chain constituent criterion. The target (1) is two degrees below the maximum face dimension at $M=(m+2)q+2$; that top criterion does not supply its classes. [Bate–Everitt–Ford–Ramos, Section 1.1](https://arxiv.org/html/2312.13750v3#S1.SS1) explicitly distinguishes the q-uniform matching complex from the nonuniform all-subsets complex whose homology they compute. The latter computation cannot be imported here.

The actual remaining task is to construct a nonzero homology constituent with $\lambda_1=3q+3$ after all four chain stages and the coefficient multiplicities are retained. The inherited tail and row restrictions further constrain such a constituent; those restrictions are not sufficient for existence. A linear combination of monomial chains that is not in the span of the divisor-saturated constructions is not excluded by (9), and neither is a nonmonomial geometric nonvanishing construction.

No such constituent has been obtained in this continuation. The new theorem shows why unrestricted Veronese nonvanishing, including the checked explicit monomial method, is not itself evidence of generic RC failure. The full width-restricted homology and RC remain unresolved.
