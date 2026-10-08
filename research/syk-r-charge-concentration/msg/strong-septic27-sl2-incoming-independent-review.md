# Septic incoming reconstruction review

Date: 2026-10-08. Reviewer: Lacia, delegated independently of both implementation authors. Disposition: **PASS for the complete mathematical source, independent verifier, and bound execution result**. The certificate proves that the single prescribed rational invariant has incoming rank $2925$. It does not establish critical degree-ten exactness or new RC coverage. The Markdown style skill is applied.

## Bound material

The complete [reconstruction proof](strong-septic27-sl2-incoming-independent.md), [Python verifier](strong-septic27-sl2-incoming-independent.py), [frozen candidate plan](strong-septic27-sl2-candidate.md), [candidate C++ source](strong-septic27-sl2-candidate.cpp), and [candidate preflight review](strong-septic27-sl2-candidate-preflight-review.md) were read. The complete independent report, execution manifest, and both logs were inspected. This reviewer did not execute the author's binary or rerun the reconstruction.

| Artifact | SHA-256 |
| --- | --- |
| Reconstruction proof | `a694bb823da70aa6510bc7880e5adf162c8d52b325d48ce50006942fda5ebf6f` |
| Independent verifier | `3f20b7e5383cb846a99f86d59b100d59f77277327b6fa4fafe7cc45a59a36183` |
| Independent report | `6941036c1636ab36c559b30577876e976a47e313163a301de5306d5d670278c7` |
| Independent execution manifest | `7caa14708ba5ff49ef7731c0af029ab1b351ac726f8423d727b9fd4eeffbdde1` |
| Original execution manifest | `7f09782d98a710d92715e250cf480e4f4fa30cc0b02312ceb736d4b954ed2710` |
| Coefficient array | `774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327` |

These hashes were checked directly. The reviewer also checked every one of the five original source/dependency/executable bindings, all $111$ original artifact hashes and lengths, and the exact artifact membership of the current directories. The independent execution manifest binds the unchanged verifier, its `uv run` command, report, and logs. Its return code is zero. The reported environment is Python 3.14.6 with NumPy 2.5.3; the recorded invocation took approximately $3.62$ seconds and reports $121159680$ bytes of peak child resident memory. Standard error contains only the package-installation message.

The verifier checks all original bindings both before and after reconstruction. It imports no author code, executes no author binary, and uses the standard-library SHAKE implementation. The complete verifier had passed this reviewer's static audit before the retained execution.

## Projector identity

The alternative projector evaluates the same prescribed rational vectors. On weight $j$, put $T=FE$, $A_a=F^aE^a$, and $\lambda_a=a(2j+a+1)$. The commutator relation gives

$$
TA_a=A_{a+1}+\lambda_aA_a,
\qquad
A_a=\prod_{r=0}^{a-1}(T-\lambda_r).
$$

The successive difference of $\prod_{r=1}^{a}(1-T/\lambda_r)$ and $\prod_{r=1}^{a-1}(1-T/\lambda_r)$ is

$$
\frac{(-1)^aA_a}{\prod_{r=1}^{a}\lambda_r}
=\frac{(-1)^aF^aE^a}{a!(2j+2)_a}.
$$

Telescoping proves the exact equality of the verifier's product and the author's sum. This argument is an operator polynomial identity over $\mathbb Z_{(65521)}$; it requires no modular semisimplicity. The prime $65521$ was also confirmed independently by elementary trial division. The product denominators are at most $4970$ for the septic coefficient and $1332$ for every degree-three bank, hence are units. The top-weight empty product is the identity.

The implementation applies $E$ before $F$, as required by $FE$. Its source-oriented tuple edges have coefficients $i$ for raising and $26-i$ for lowering. A permitted one-index move crosses no occupied index, and collisions are correctly omitted. The independently enumerated bases use the prescribed lexicographic order. SHAKE seed strings, NUL bytes, little-endian indices, and canonical reduced uint16 entries agree exactly with the frozen rational definition.

The run compares all $19138$ coefficient entries, both coefficient file formats, all source masks, and every entry of all $85$ projected highest vectors. It verifies the highest equations, the coefficient's lowering equation, and its positive Weyl reflection equation. The coefficient has $19136$ nonzero residues. These checks identify the reduction of the originally defined rational invariant itself.

## Physical image and arithmetic

The literal image construction is complete. For each source triple $I$, it includes every disjoint septic support $S$, including supports with zero coefficient. Its parity counts precisely $\#\{(s,i)\in S\times I:s>i\}$, so the sign is that of $C\wedge e_I$. Every occurrence uses the same reconstructed $C_S$.

The union of these supports contains every potentially nonzero image coordinate. Coordinates omitted from the union are common zero rows, so their omission preserves the full coordinate Gram. Sorting retained rows by numeric mask also preserves that Gram. For a fixed triple, $S\mapsto S\cup I$ is injective on disjoint supports; the code additionally checks distinct destination indices before each advanced-index update. Contributions from different triples are accumulated in successive updates. Thus the indexed accumulation does not lose repeated contributions.

The subset-sum character program is correct: descending subset cardinality prevents reuse of the current index even though the total-sum loop ascends. An additional independent triple enumeration confirmed $85$ highest vectors, $35$ active spins, absent spins $1,35$, and weighted source dimension $2925$. The maximum bank multiplicity is five.

All matrix arithmetic uses exact integers. The relevant signed int64 bounds are

$$
7\cdot26\cdot65520=11924640
$$

for a sparse operator coordinate, less than $65521^2$ in absolute value for a spectral update, and

$$
85\cdot65520^2=364893984000<2^{39}
$$

for any signed image partial sum. After reduction, every Gram dot product is bounded by

$$
165821\cdot65520^2=711848062598400<2^{50}<2^{63}.
$$

The integer matrix product therefore cannot overflow. The verifier's determinant expansion converts factors to arbitrary-precision Python integers. No floating-point linear algebra is used.

The verifier compares every entry of all $35$ full Grams with the original retained matrices and recomputes their determinants by signed permutations, independently of the author's elimination. This reviewer additionally checked all reported Gram bytes and highest-bank hashes against the original files, recomputed every retained determinant by recursive cofactor expansion, and compared every incoming record and the complete summary. All determinants are nonzero; the totals are $85$ highest vectors and weighted rank $2925$.

## Rational implication

The polynomial projector identity and canonical integer seeds put every rational vector over $\mathbb Z_{(65521)}$. The reconstructed modular images are their actual exterior products after reduction. Thus every nonzero modular Gram determinant lifts to a nonzero rational Gram determinant, proving independence of the corresponding rational image columns.

For each spin $j$, these $b_j$ images give $b_j$ independent rational source highest vectors, exhausting that highest multiplicity space by the degree-three character. The fixed rational $C$ is invariant because it is a weight-zero highest vector. Multiplication by $C$ is therefore equivariant. A nonzero characteristic-zero kernel would contain a highest vector in one of the tested multiplicity spaces, contradicting the image independence. Consequently

$$
\operatorname{rank}\bigl(C\wedge-:\Lambda^3\operatorname{Sym}^{26}\mathbb Q^2
\longrightarrow\Lambda^{10}\operatorname{Sym}^{26}\mathbb Q^2\bigr)=2925.
$$

The coordinate dot product need not be invariant. Only the valid implication from a nonsingular Gram to independent columns is used. No modular irreducible decomposition or positivity assumption is needed.

## Accepted scope

No blocking mathematical, implementation, provenance, or result inconsistency was found. The whole-source PASS applies to the single frozen coefficient and its independently reconstructed incoming injection.

Since $C$ has odd degree, the $2925$-dimensional incoming image lies in the kernel of the next differential. The critical map $\Lambda^{10}V\to\Lambda^{17}V$ was not constructed or tested here. Its desired rank $8433360$, degree-ten exactness, a strong septic seed, and new RC coverage remain unproved. This review changes no coefficient, aggregate, original source, or original artifact and makes no commit.
