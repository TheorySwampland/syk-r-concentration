# Local band independent review

Date: 2026-10-07. Reviewer: Lacia, independent review agent, with no development involvement. Verdict: **accept both complete sources within their stated scopes; no blocking mathematical defect found**.

The review read `ENTRY.md` and `input/README.md` in full, used the fixed baseline's exact index facts as accepted input, and independently derived the two sources' mathematical claims. No numerical rank calculation, finite parameter enumeration, certificate replay, child agent, or dependency re-review was used. The Markdown style skill is applied. No aggregate file or input was changed.

## Source binding

| Complete source | SHA-256 |
| --- | --- |
| [Harmonic support](local-band-harmonic-support.md) | `2a4a69d086dda1af53a15e3266bbf2c5ccaf7ab38fff7db85cdaa2411392a7e3` |
| [Endpoint construction](local-band-construction.md) | `66f57d6277f53d73772d9b0e096dd578baf0d82eab0836c0314c0c67c70dc320` |

## Harmonic support check

For the actual nonzero support family, distinct edges disjoint from $S$ produce distinct outputs in $d_Ce_S$, and distinct edges contained in $S$ produce distinct outputs in $d_C^*e_S$. Thus the stated two-sided hitting condition is exactly harmonicity. Orthogonality to the actual incoming image proves nonboundary status and independence of all such basis vectors, including their linear combinations. This argument does not mistake a nonzero cycle for a nonzero class.

For the complete interval family, every allowed edge extends to an $R$-window inside $[N]$, so the window inequality is equivalent to this criterion on the full-support locus. Sufficiency persists for every specialization of the coefficients; necessity and the exact count of harmonic basis vectors require full support, as the source states.

For $q\le R\le2q-3$, put $s=R-q+1$. Every length-$R$ window of the periodic construction has exactly $s$ occupied sites, while $N-2p=t(2q-2-R)$. Even $t$ satisfying the displayed strict inequality therefore gives an actual nonzero class below the closed window in even dimension. The accepted index fact makes its residue nonzero-index. All $\binom Rs$ initial words give independent classes in the same degree, for every coefficient choice in that band space. This is an unbounded failure subsequence, not a proof of failure at every sufficiently large dimension; other infinite successful subsequences are expressly left open. The empty support family for $R<q$ is correctly separated.

At $R=2q-2$, subtracting adjacent window equations forces period $R$, and the first full window has $q-1$ occupied sites. Conversely, these conditions suffice. For $N=aR+r$, choosing $k$ occupied sites in the prefix and $q-1-k$ elsewhere gives exactly

$$
\binom rk\binom{R-r}{q-1-k}
$$

harmonic basis vectors in degree $a(q-1)+k$. The stated range of $k$ is exact. The prefix and its complementary part of the period give respectively $|2k-r|\le r$ and $|2k-r|\le R-r$, proving the claimed bound. Since $R$ is even, odd $N$ makes the deviation odd and sharpens the uniform bound to $q-2$. These forced classes are strictly inside the window. Their count is a lower bound on cohomology for arbitrary coefficients and is never presented as complete cohomology. For $R\ge2q-1$, the incompatible window inequalities correctly exclude harmonic basis vectors only.

## Transfer check

The decomposition $C_n=B+e_nA$ gives the cycle equations $Bu=0$ and $Au=Bv$. Sending $[u+e_nv]$ to $[u]$ therefore has image $\ker A$ in degree $p$. After subtracting a boundary when $u=Bx$, its kernel is represented by $e_n(v-Ax)$, modulo $A H_B^{p-q}$. This proves exactly the stated cokernel degree $p-1$, kernel degree $p$, short exact sequence, and rank subtraction $a_{p-q}+a_p$. Also, $A^2=0$ follows from $2(q-1)>2q-3$; it does not supply the missing induced ranks.

For the volume contraction, take $h(\omega t)=t$ with $U$ placed before $T$. Then $d_0h+hd_0=1-i\pi$. After $h$ empties $U$, no term of $\delta$ can refill all of $U$, proving $h\delta h=0$. Thus $(1+h\delta)^{-1}=1-h\delta$ exactly, and the transferred differential is $D=\pi\delta i-\pi\delta h\delta i$. There is no omitted higher perturbation term.

For the displayed example, both edges have size $q$, their interval lengths are $q$ and $q+1\le2q-2$, and $N\ge2q$ suffices for every odd $q\ge3$. Ascending exterior order gives

$$
[e_qe_{q+1}\cdots e_{2q}]\,\pi\delta h\delta i(e_1)=-ab,
$$

so the quadratic contribution to $D(e_1)$ is $+ab$ times that basis vector. The reverse order does not fill $U$ and is killed by $h$; the repeated-edge path also vanishes. The nonzero quadratic operator is therefore a formal identity test on this family, with no rank or concentration implication. The source correctly leaves module extension and transferred boundary-action closure unresolved.

The cited nearest-triple result and terminal-triple proof have the limited scope attributed to them; they do not state a recursion for the wider complete band. This attribution was checked directly in [La, Schoutens, and Shadrin, Theorem 2.2.1 and Section 2.5](https://arxiv.org/html/1808.02754v1). The archival provenance sentence was not used as a mathematical dependency or as a novelty certification.

## Acceptance boundary

The accepted result is the exact threshold for this monomial obstruction, together with the exact endpoint cone and a nonzero quadratic transferred operator. The proposition's phrase “fails the fixed RC statement” is read in its explicit surrounding sense: each structured coefficient violates the required cohomological equalities. It does not negate the full-space generic existential statement.

Neither source establishes a new RC case, a positive or negative resolution of the full range-$2q-2$ family, or failure of that threshold family in all large dimensions. This local family remains a proposed test for an unbounded constructive proof, requiring control of actual cohomology beyond its harmonic basis vectors.
