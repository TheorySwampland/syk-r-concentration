# Degree-ten projector, seed, and physical-source review

Date: 2026-10-07. Reviewer: Lacia, `/root/degree_ten_source_audit/projector_seed`. Verdict: **PASS within the source-only scope below; no defect found in the fixed seed path, SHAKE256, extremal projector, physical mask ordering, raising/lowering cache, Weyl pairing, or mathematical rank target.** This is an implementation review, not a degree-ten rank certificate or physical execution authorization.

The author source is unchanged. No author or independent generator was compiled, run, imported, or replayed. No synthetic test was rerun, no exterior tuple bank was constructed, no dense candidate digest was generated, and no accepted physical certificate was replayed. Read-only helper arithmetic parsed existing JSON and source literals, compared dimensions, and calculated file hashes. The independent physical verifier was neither consulted nor contacted. The Markdown style skill is applied.

## Scope and binding

The review read the complete [entry](../ENTRY.md), [input explanation](../input/README.md), and [pause checkpoint](../work/pause-checkpoint-20261006.md). It inspected the complete author generator, projector header, and SHAKE header, the frozen mathematical plan, the contract, and the accepted degree-five theorem and review. The mathematical and candidate-generation conclusions below concern these exact source bytes. The parent review separately owns the optimized arithmetic backend, overall allocation accounting, build identity, wrapper behavior, and execution contract.

| Artifact | SHA-256 |
| --- | --- |
| [Author generator](strong-quintic25-sl2-degree-ten.cpp) | `21199d5a909ff05e7bc41d453d903b1043f84814737d9431a02899b2afa5e8ac` |
| [Projector header](strong-quintic25-sl2-degree-ten-projector.hpp) | `59e4d3eeb71953bb1d16fd9c736b4cd04705307fd113b3aad06452571f5d1936` |
| [SHAKE header](strong-quintic25-sl2-degree-ten-shake.hpp) | `ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210` |
| [Mathematical plan](strong-quintic25-sl2-degree-ten-plan.md) | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| [Declarative plan](strong-quintic25-sl2-degree-ten-plan.json) | `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549` |
| [Contract explanation](strong-quintic25-sl2-degree-ten-execution-contract.md) | `8417c37854f67be433880d4f0dc4ec5a4b9ebbec0c41e5d29dc58baa1b7f5e22` |
| [Contract data](strong-quintic25-sl2-degree-ten-execution-contract.json) | `c1fc806d51e62f22a89f0fdea3f8f15f412e106d9eb8a56d0532daf97ee2d309` |
| [Accepted character count](strong-quintic25-sl2-character-count.json) | `9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99` |
| [Accepted coefficient recipe](strong-quintic25-sl2-product-plan.json) | `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72` |
| [Accepted degree-five theorem](strong-quintic25-sl2-degree-five.md) | `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522` |
| [Accepted degree-five review](strong-quintic25-sl2-degree-five-review.md) | `37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d` |
| [Accepted degree-five certificate](strong-quintic25-sl2-degree-five-certificate.json) | `1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c` |
| [Accepted fixed input](strong-quintic25-sl2-degree-five-input.txt) | `df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59` |

Every listed artifact with a declared author-contract binding matches it. The contract JSON's own digest is recorded separately because it cannot bind its own hash. The canonical little-endian uint32 coefficient vector already stored in the accepted certificate has digest `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`, matching the plan. This hash check reads accepted coefficients; it does not reconstruct their rational chart or regenerate their old image.

## Fixed seed

The source literal equals the plan's exact 65-byte ASCII string:

```text
syk-r-charge-concentration/strong-quintic25/p10-dense-v1/all-ones
```

Its byte encoding is:

```text
73796b2d722d6368617267652d636f6e63656e74726174696f6e2f7374726f6e672d7175696e74696332352f7031302d64656e73652d76312f616c6c2d6f6e6573
```

`candidate_bytes` constructs a byte vector from the `std::string` characters, excluding the C string terminator, then appends exactly one zero byte. It appends four low-to-high bytes of `j`, followed by four low-to-high bytes of `a`. Thus every preimage has exactly 74 bytes and has the prescribed form

$$
\operatorname{ASCII}(\mathrm{seed})\mathbin\Vert00
\mathbin\Vert\operatorname{LE32}(j)
\mathbin\Vert\operatorname{LE32}(a).
$$

The actual argument ranges, $0\le j\le75$ and $0\le a<n_j\le2305$, fit the explicit uint32 conversion. There is no newline, implicit second terminator, host-endian load, or extra domain string. Exactly $2w_j$ bytes are requested. `make_highest` combines each adjacent byte pair as `lo | (hi << 8)`, reduces modulo $65521$, and writes raw coordinate $r$ into the row-major batch position `r*batch+b`.

The batch loop visits `first=0,16,32,...`, with `batch=min(16,n-first)`, and candidate `a=first+b`. It therefore visits every index in $0,\ldots,n_j-1$ once, in order, and no additional index. The returned projected residues are copied into `H[r*n+a]` and simultaneously written one full column at a time to the retained file. The in-memory and archive layouts are different by design, and the conversion is correct. The source contains no retry, oversampling, coordinate fallback, or reseeding in this path.

## SHAKE source

The header matches SHAKE256's rate, suffix, byte convention, sponge sequence, and 24-round permutation in [FIPS 202, Sections 3–6 and Appendix B](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.202.pdf). Its 24 constants and 25 offsets also match the designer's [Keccak specification tables](https://keccak.team/keccak_specs_summary.html).

The source uses lane index $x+5y$, little-endian byte insertion/extraction, 136-byte absorption, suffix `0x1f`, and terminal `0x80`. Theta precedes the combined rho/pi permutation; chi reads an untouched temporary array; iota updates lane zero. The full-block absorption loop correctly leaves an additional padding block for an exact rate multiple. If the suffix occupies the last rate byte, the two XORs combine to `0x9f`. Squeezing reads a rate prefix and permutes only when further output remains.

All rotation counts lie in $0,\ldots,63$; the explicit zero case avoids a shift by 64. Byte shifts are at most 56. Unsigned lane arithmetic and the fresh temporary arrays preserve the specified bit operations. This is source inspection; no digest output was generated or compared during this review.

## Weight and physical order

With $e_i=x^{24-i}y^i$, the spin weight of $e_i$ is $12-i$. A degree-ten tuple $I$ therefore has spin weight $120-\sum I$. The maximum possible weight is $120-(0+\cdots+9)=75$.

`Basis::enumerate` visits increasing ten-tuples recursively by increasing next index. This is lexicographic tuple order. Its lower-bound prune uses the sum of the smallest possible remaining indices and therefore removes only branches whose every completion has sum greater than 120. At a leaf it appends the mask to bank $j=120-\sum I$; filtering a lexicographic traversal into separate banks preserves their ordering.

`lex_less(a,b)` examines the least index at which the two fixed-cardinality supports differ. The tuple containing that index is lexicographically earlier. Its unsigned low-bit calculation is therefore the correct comparator. The dense `index` table maps each nonnegative-weight physical mask to its row within its unique weight bank. No ambiguity is introduced by reusing local row numbers across different banks, because every lookup below has its weight fixed by the algebraic replacement.

All 304 source literals in `WEIGHT`, `MULTIPLICITY`, `INCOMING`, and `TARGET` were compared by read-only arithmetic against the accepted character data. For every $0\le j\le75$ they equal

$$
w_j=\sum_{\ell\ge j}m_{10,\ell},\qquad
b_j=m_{5,j}-\delta_{j0},\qquad
n_j=m_{10,j}-b_j.
$$

All 75 active plan-block records agree with those values and their depth $75-j$. Each of the 50 accepted degree-five witness ranks agrees with the relevant $b_j$. This uses stored character counts and stored rank values, without another character enumeration or rank calculation.

| Quantity | Checked value |
| --- | ---: |
| Incoming weight-zero dimension $\sum b_j$ | 1,393 |
| Incoming physical rank $\sum(2j+1)b_j$ | 53,129 |
| Candidate count $\sum n_j$ | 69,529 |
| Outgoing target $\sum(2j+1)n_j$ | 3,215,631 |
| Source dimension $\binom{25}{10}$ | 3,268,760 |
| Retained candidate entries $\sum w_jn_j$ | 2,516,169,063 |

Spin 74 has $m_{10,74}=n_{74}=0$ but $w_{74}=1$. The source correctly retains its raw bank and its raising/lowering transitions while skipping its determinant block. The descending loop consequently visits exactly $75,73,72,\ldots,0$.

## Raising and lowering

The polynomial action is

$$
Ee_i=i e_{i-1},\qquad Fe_i=(24-i)e_{i+1},\qquad [E,F]e_i=2(12-i)e_i.
$$

Both operators extend as degree-zero exterior derivations. A noncolliding change by one adjacent index remains in its original position in the increasing tuple; hence its exterior sign is positive. A collision vanishes.

For `up[t]`, an output tuple containing $k$ can receive a contribution from the tuple with $k$ replaced by $k+1$, provided $k<24$ and $k+1$ is absent. Its source spin weight is $t$, its target spin weight is $t+1$, and its coefficient is $k+1$, exactly as stored. For `down[t]`, an output tuple containing $k$ comes from $k-1$, provided $k>0$ and $k-1$ is absent. Its source spin weight is $t+1$, its target spin weight is $t$, and its coefficient is $24-(k-1)=25-k$, again as stored.

Each target has at most ten predecessors and every coefficient is at most 24. The fixed `SmallRow` arrays therefore suffice before the later validation step, and the gather loops use the correct direction. Their unreduced canonical-residue sum is bounded by

$$
10\cdot24\cdot65520=15724800<2^{24}.
$$

Thus their uint32 accumulation is exact. The global source-mask table lookups are in the intended bank: each replacement changes the index sum by exactly one, and the enumeration contains every such nonnegative-weight tuple.

## Projector

On the weight-$j$ space, put $K=75-j$ and

$$
a_0=1,\qquad
a_k=-\frac{a_{k-1}}{k(2j+k+1)}
=\frac{(-1)^k}{k!(2j+2)_k}.
$$

The header's `coefficient` recurrence is exactly this formula modulo $65521$. For every instantiated denominator, $1\le k\le75$, $2j+k+1\le150$, and the product $k(2j+k+1)$ is at most 5,700. It is nonzero modulo the fixed accepted prime. The modular inverse routine therefore computes the required units; the explicit zero check is a valid failure guard.

The identity

$$
EF^kE^k=F^kE^{k+1}+k(2j+k+1)F^{k-1}E^k
$$

on weight $j$ implies $E\sum_{k=0}^{K}a_kF^kE^k=0$ by cancellation and $E^{K+1}=0$. The sum fixes $\ker E$ because all its positive-$k$ terms then vanish. This proves the rational highest-weight projector and its reduction over $\mathbb Z_{(65521)}$ without any finite-field semisimplicity assertion.

The upward chain stores $u_k=E^kv$ in the correct weight bank. The descending loop starts at $a_Ku_K$ and iterates $s_{k-1}=a_{k-1}u_{k-1}+Fs_k$, so its final result is precisely $\sum a_kF^kE^kv$. The two accumulator buffers may contain irrelevant tail entries, but every gather index and subsequent scalar loop is restricted to the current active weight dimension; no stale tail is read. Each scalar multiply and addition uses uint64 before reduction. The returned prefix has exactly $w_j\cdot\text{batch}$ entries.

For $j<75$, the final raising application checks every entry of $EH$. For $j=75$, the entire source weight space is already highest and the next weight space is zero, so omitting a numerical zero-row application is correct. Batching only groups independent columns. The optional internal workspace accounting is not used to justify projector mathematics.

## Physical pairing

Let $\rho(i)=24-i$ and $We_i=(-1)^ie_{24-i}$. The reversal permutation on 25 basis vectors has sign $(-1)^{300}$, and the product of the basis signs is also $(-1)^{300}$; hence $\det W=1$. Also $W^2=1$. The accepted rational invariant coefficient satisfies $WC=C$.

For an increasing degree-ten tuple $J$ of weight $j$, restoring increasing order after reversal contributes $(-1)^{45}$, so

$$
We_J=(-1)^{\sum J+45}e_{\rho(J)}
=(-1)^{165-j}e_{\rho(J)}
=(-1)^{j+1}e_{\rho(J)}.
$$

For a quintic support $S$ with $\sum S=60$ and a disjoint degree-ten row $I$ with $\sum I=120-j$, the source code sets

$$
K=\{0,\ldots,24\}\setminus(S\cup I),\qquad J=\rho(K).
$$

Then $\sum K=120+j$ and $\sum J=120-j$, so the lookup is in the same raw bank. For fixed $I,J$, the complementary $S$ is unique. Conversely, two different valid supports cannot produce the same column; coalescing is harmless defensive storage logic.

The sign used by `make_kernel` follows directly from the complete top wedge. First sort $S,I$ internally into their union $U=S\cup I$. This contributes $\operatorname{inv}(S,I)$. Sorting the increasing union $U$ past its complementary $K$ contributes

$$
\operatorname{inv}(U,K)=\sum U-\frac{15\cdot14}{2}
=(180-j)-105=75-j.
$$

Adding the Weyl parity $j+1$ leaves $\operatorname{inv}(S,I)+76$, hence just $\operatorname{inv}(S,I)$ modulo two. The loop counts precisely the pairs $s\in S$, $i\in I$ with $i<s$. Thus each stored entry is the reduction of

$$
M_j(I,J)=\operatorname{top}(C\wedge e_I\wedge We_J)
$$

with the declared top orientation. There is no missing degree-five/degree-ten crossing sign. Dropping zero modular coefficients does not assert that the corresponding rational coefficients vanish; it merely computes the correct reduction.

The loader's coefficient-reversal check also has the right sign. On degree-five weight zero, $\sum S+\binom52=60+10$ is even, so Weyl invariance means equality of the two stored coefficients. The loader checks the fixed free coordinates and support size. The identity of the complete accepted rational coefficient remains tied to the wrapper's frozen input and canonical-vector hashes; the standalone loader is not a replacement for that provenance check.

Writing $A(u,v)=\operatorname{top}(Cuv)$, the degree-ten factors commute, so $A$ is symmetric. Since $WC=C$, $\det W=1$, and $W^2=1$,

$$
A(v,Wu)=A(Wv,u)=A(u,Wv).
$$

Therefore $M_j$ is symmetric. The source checks every stored transpose entry, and a nonzero entry on only one side is detected. Its sorted CSR construction provides the order needed by those binary searches.

The declared row bound is valid without enumerating physical entries. Each nonzero support $S$ is a five-subset of the 15-element complement of $I$ with fixed sum 60. Each of its five four-subsets extends to at most one such $S$ because the missing index is determined by the sum. Hence every row has at most $\binom{15}{4}/5=273$ entries. This also explains why the selected uint32 CSR indexing fits the fixed dimensions. The separate arithmetic-backend review must certify the actual full Gram contraction.

## Rank implication

The exterior top pairing identifies the radical of $A$ with $\ker(C\wedge-)$ in degree ten. Over $\mathbb Q$, invariant pairings do not mix nonisomorphic irreducible $SL_2$ summands. Within spin $j$, a highest vector pairs nontrivially with the Weyl image of a highest vector in the irreducible factor. The resulting pairing on the highest-weight multiplicity space therefore has radical exactly the highest-weight part of that kernel.

The accepted degree-five theorem supplies the actual incoming multiplicity $b_j$. Oddness gives $C^2=0$, so this entire incoming image lies in the radical. Its presence bounds the multiplicity rank by $m_{10,j}-b_j=n_j$. A nonzero determinant of $H_j^TM_jH_j$ on exactly $n_j$ columns supplies the opposite lower bound. It certifies independence modulo the incoming radical; candidate independence is not an assumption.

All coefficient-chart and projector denominators are units at the fixed prime. Consequently successful modular Gram determinants lift to nonsingular rational restrictions. For the prescribed seed path the rational columns are $P_jv_{j,a}$. For an independently checked retained witness they may instead be defined as $P_j\widetilde H_j$, where $\widetilde H_j$ is the canonical integer lift of the retained residue bank. Complete $EH=0$ verification ensures the latter projector reduces back to $H$. This alternate witness lift certifies rank but does not independently establish the original seed-generation history.

If every prescribed determinant passed and the complete physical reconstruction and provenance review were accepted, the weighted rank would be $3215631=\binom{25}{10}-53129$, giving $H_C^{10}=0$. The frozen plan's further existential strong25 argument uses the nonempty open in the full coefficient space and the separately accepted full-space GCW25 open. It may change the rational coefficient. No same-coefficient vanishing in degrees six through nine follows from this source audit, and no determinant or new concentration statement has been established here.

## Remaining acceptance requirement

There is no correction required in the assigned source scope. This conclusion is conditional on compiling and running the bound source with the reviewed wrapper and build provenance if a physical run is later authorized. It does not approve the backend, resource estimate, executable identity, or runtime solely by association. The parent must finish those separate review scopes before deciding whether to execute. Any future success still needs complete retained-witness reconstruction and whole-source/provenance acceptance, with seed compliance kept distinct from the $EH$ shortcut.
