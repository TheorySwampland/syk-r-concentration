# Fixed septic candidate preflight review

Date: 2026-10-08. Reviewer: Lacia, delegated independently of the candidate author. Disposition: **PASS for the complete fixed-coefficient and incoming-map source and its conditional mathematical proof**. This is a static pre-run review, not a physical certificate or proof that the candidate passes. No program was launched, no candidate was generated, and no physical rank or old certificate was replayed. The Markdown style skill is applied.

## Bound source

The complete [plan and proof](strong-septic27-sl2-candidate.md), [candidate implementation](strong-septic27-sl2-candidate.cpp), and read-only [SHAKE dependency](strong-quintic25-sl2-degree-ten-shake.hpp) were read. Their SHA-256 values, and the existing executable's value, were checked directly.

| Artifact | SHA-256 |
| --- | --- |
| Candidate plan | `fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b` |
| Candidate C++ source | `ee9c4c6fe808de92bf19ba9a26d1b6f83fb9b4ad266ce178a4a02a2901d95631` |
| SHAKE header | `ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210` |
| Existing compiled [generator](../work/strong-septic27-sl2-candidate-build/generator) | `2a96084666da638d5eb1426de3dca20fb416ac5a161ffd4c7bde6e71f8ec18aa` |

Root reports compilation with `-std=c++20 -O3 -Wall -Wextra -Wconversion`, exit zero and no warnings. This review did not duplicate that compilation. The executable hash check is not an execution or an independent reproduction of its build.

## Projector and rational model

The basis enumeration gives each increasing support exactly once and in lexicographic order within its weight bank. With degree $k$, weight is $13k-\sum i$ and its maximum is $J_k=k(27-k)/2$. The pruning bound is the minimum possible sum of the remaining increasing indices, so it omits no relevant support. Storing each mask's local row index is safe because its weight is uniquely determined by the mask.

The cached operator orientations are correct. For a raising target containing $i$, its possible source replaces $i$ by $i+1$, and $E$ has coefficient $i+1$. For a lowering target containing $i$, its possible source replaces $i$ by $i-1$, and $F$ has coefficient $26-(i-1)=27-i$. A permitted replacement crosses no occupied index, so there is no missing exterior sign. Collision tests correctly discard repeated exterior generators.

On weight $j$, write $a_k=(-1)^k/[k!(2j+2)_k]$. The code uses

$$
a_k=-a_{k-1}/\bigl(k(2j+k+1)\bigr)
$$

and forms $u_k=E^kv$. Its downward recurrence starts at $a_Ku_K$ and applies $s_{k-1}=Fs_k+a_{k-1}u_{k-1}$. It therefore computes exactly $\sum_ka_kF^kE^kv$, with the displayed indexing of `up` and `down`.

The identity $EF^kE^k=F^kE^{k+1}+k(2j+k+1)F^{k-1}E^k$ gives cancellation in $EP_{k,j}$. The last term vanishes at the maximum weight. The projector fixes $\ker E$. The coefficient construction uses $J_7=70,j=0$, with denominator factors at most 71; degree-three source projectors have denominator factors at most 72. All are units in $\mathbb Z_{(65521)}$. The code's checked denominator products are also positive and less than the prime.

The plan defines the SHAKE-derived, reduced uint16 entries as actual canonical **integers** before applying the rational projector. The code reproduces their reductions using the exact ASCII strings, one NUL byte, and the prescribed little-endian indices for incoming vectors. Thus the modular coefficient is the reduction of the specifically defined rational $C=P_{7,0}v$; it is not an arbitrary modular vector subsequently declared rational. The same reasoning applies to every incoming highest vector.

A rational weight-zero highest vector is an invariant in characteristic zero. The code checks its modular $E$ equation through `project`, computes its full $F$ equation separately, and checks nonzero and Weyl invariance. The latter uses the correct sign $(-1)^{91+21}=1$. A nonzero modular coefficient implies this fixed rational coefficient is nonzero. No claim of modular representation semisimplicity is required.

## Character and incoming image

The independent small character DP in the [feasibility review](strong-septic27-sl2-degree-ten-feasibility.md) gives $19138$ septic weight-zero coordinates and $35$ invariants. It also gives degree-three maximum spin 36, weight-zero dimension 85, and

$$
b_j=m_{3,j},\qquad \sum_jb_j=85,\qquad
\sum_j(2j+1)b_j=2925,\qquad \max_jb_j=5.
$$

There are 37 source weight levels and **35 active Gram blocks**: $j=1,35$ have $b_j=0$. The code's dimension differences and loop bounds agree with these facts. It generates exactly $b_j$ prescribed source candidates at each active weight, and checks each complete modular highest-weight equation. The one-dimensional top-weight bank needs no raising check because its next weight space is zero.

The target enumeration retains ten-tuples with sums $94,\ldots,130$, which are exactly weights $j=36,\ldots,0$. Since every coefficient support sums to 91 and a source triple of weight $j$ sums to $39-j$, the actual product has sum $130-j$. The implementation checks that sum and both the target row index and its mask. It does not project or compress the image before forming the Gram.

For disjoint supports $S,I$, the parity loop counts $i<s$ for each $s\in S$, exactly the inversions in the ordered concatenation $(S,I)$. The resulting entry is the literal coefficient of $C\wedge e_I$, with one shared $C_S$ wherever that coefficient occurs. Intersecting supports correctly give zero. Repeated contributions to an image coordinate are added modulo the fixed prime.

## Certificate implication

The small Gram is the ordinary coordinate dot product of the actual image columns, $G_j=Z_j^{\mathsf T}Z_j$. It need not be invariant under $SL_2$. Its use is sound: $\det G_j\ne0$ implies the image columns are linearly independent, over any field. Their rational counterparts lie over $\mathbb Z_{(65521)}$ and reduce to the computed columns, so a nonzero modular determinant gives a nonzero rational determinant.

The corresponding $b_j$ source highest vectors are then independent and exhaust the rational highest multiplicity space at spin $j$. Since $C$ is rationally invariant, multiplication by $C$ is equivariant. Any nonzero characteristic-zero kernel would contain a highest vector in one of those tested multiplicity spaces, contradicting independence of its images. Thus passing all blocks proves injectivity of the actual map $C\wedge-:\Lambda^3V\to\Lambda^{10}V$, of rank 2925.

This argument neither assumes a complete modular irreducible decomposition nor assumes source candidate independence in advance. A zero modular Gram is an inconclusive failure of this chosen certificate, not proof of a physical rank defect. The code and plan agree that all remaining blocks of the **same fixed list and coefficient** are completed, without replacement or parameter changes. The final weighted rank sum must equal 2925 for success. Crediting only passing blocks gives a valid rank lower bound even if the run ultimately fails that requirement.

## Arithmetic and retained evidence

The implementation uses integer arithmetic throughout. Sparse gathers have at most seven summands with coefficients at most 26. Projection and wedge updates reduce each product/addition immediately. The largest unreduced Gram sum is bounded by

$$
165821\cdot65520^2=711848062598400<2^{50}<2^{64},
$$

so its uint64 accumulation is safe. All other modular products are smaller than $65521^2$. The determinant implementation uses valid modular row elimination, the first available nonzero row pivot, and the correct sign change for each row swap. The retained Gram is unaffected because elimination receives a copy.

The complete coefficient coordinates, source masks, projected highest banks, and full small Grams are retained in the stated native little-endian uint32 formats. The source checks endianness. The image columns can be reconstructed from these artifacts and the literal wedge rule; retaining them separately is unnecessary. The lexicographic bank order and output do not depend on hash-table iteration order. Hash maps are used for lookup, and the only order-independent iteration over a map checks that every accumulated lowering coordinate is zero.

The program refuses existing output destinations. It enforces coefficient and highest-weight equations before a successful summary, records every active determinant, and writes `critical_degree_ten_tested:false`. Runtime exceptions or a failed final rank requirement produce a nonzero exit status; partial artifacts must not be imported as a completed passing certificate. Later execution provenance and complete independent artifact reconstruction remain separate requirements.

## Scope of pass

No blocking mathematical or implementation defect was found in the bound source. The conditional proof establishes precisely the rational invariant construction and the same-coefficient degree-three incoming injection **if the retained run passes and is independently reconstructed**. It establishes no outcome before execution.

The code never forms or tests the critical $\Lambda^{10}V\to\Lambda^{17}V$ pairing. The required rank $8433360$, degree-ten exactness, a strong septic seed, and any new RC coverage remain unproved by this preflight and by the proposed incoming calculation alone.
