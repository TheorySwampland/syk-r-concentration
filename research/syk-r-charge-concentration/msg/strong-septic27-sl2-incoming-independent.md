# Independent reconstruction of the septic27 incoming certificate

Date: 2026-10-08. Author: Lacia. Status: complete independent reconstruction **PASS**, with the full source frozen for fresh review. The [fixed candidate plan](strong-septic27-sl2-candidate.md), [C++ implementation](strong-septic27-sl2-candidate.cpp), and [preflight review](strong-septic27-sl2-candidate-preflight-review.md) were read in full. The independent verifier imports and executes none of the author's code. It reconstructs the same prescribed rational coefficient and all physical incoming images; it does not construct the critical map out of degree ten.

## Result and binding

For the single rational invariant $C=P_{7,0}v\in\Lambda^7\operatorname{Sym}^{26}\mathbb Q^2$ fixed in the candidate plan, the independently reconstructed certificate proves

\[
\operatorname{rank}\bigl(C\wedge-:\Lambda^3V\longrightarrow\Lambda^{10}V\bigr)=2925.
\tag{1}
\]

All $19,138$ coefficient entries, all $85$ prescribed projected highest vectors, all $35$ complete physical image Gram matrices, and every determinant agree with the author's retained artifacts. The coefficient has $19,136$ nonzero residues modulo $65521$. The full coefficient satisfies the raising, lowering, and Weyl equations. The active spins are $0\le j\le36$, except $j=1,35$.

The independent execution used [this Python verifier](strong-septic27-sl2-incoming-independent.py), after a fresh reviewer had read and passed the complete implementation. That reviewer had no role in writing either implementation. The independent run exited zero on its first execution; there was no alternative coefficient, replacement bank, or retry. The [full report](strong-septic27-sl2-incoming-independent-artifact/report.json) retains every reconstructed Gram entry, determinant, highest-bank digest, and digest of each full image in numerical mask order. The [execution record](strong-septic27-sl2-incoming-independent-artifact/execution.json) binds the source, command, report, and logs.

| Artifact | SHA-256 |
| --- | --- |
| Frozen candidate plan | `fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b` |
| Frozen candidate C++ implementation | `ee9c4c6fe808de92bf19ba9a26d1b6f83fb9b4ad266ce178a4a02a2901d95631` |
| Candidate preflight review | `9b064ba8f46a7ab522b2c54debae1970ac8c92d93ede29bf8240980426457afd` |
| Original execution manifest | `7f09782d98a710d92715e250cf480e4f4fa30cc0b02312ceb736d4b954ed2710` |
| Independent Python verifier | `3f20b7e5383cb846a99f86d59b100d59f77277327b6fa4fafe7cc45a59a36183` |
| Independent full report | `6941036c1636ab36c559b30577876e976a47e313163a301de5306d5d670278c7` |
| Independent execution record | `7caa14708ba5ff49ef7731c0af029ab1b351ac726f8423d727b9fd4eeffbdde1` |
| Reconstructed coefficient array | `774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327` |

The original execution manifest also binds the read-only SHAKE header and the original executable. The independent verifier checks every bound source and all $111$ original artifact files before and after reconstruction, including exact directory membership, lengths, and SHA-256 values. It also compares the complete summary and every incoming record. The author's binary is never executed by this verifier.

The independent run used Python 3.14.6 and NumPy 2.5.3. Its reconstruction took approximately $2.22$ seconds; the recorded invocation, including `uv` setup, took approximately $3.62$ seconds and reported peak child resident memory $121,159,680$ bytes. The only standard-error line records installation of NumPy. All mathematical arithmetic is integral.

## Independent projector

Let $R=\mathbb Z_{(65521)}$, $V=\operatorname{Sym}^{26}\mathbb Q^2$, and $e_i=x^{26-i}y^i$. On an increasing exterior basis, the verifier constructs the operators directly from

\[
Ee_i=i e_{i-1},\qquad Fe_i=(26-i)e_{i+1}.
\tag{2}
\]

It enumerates tuples using Python's increasing combinations. It processes the source tuple of each derivation edge, discards a repeated index, and moves one index by one. An allowed move crosses no index, so the coefficients in (2) require no extra exterior sign. This construction is separate from the author's target-oriented cached gathers.

Fix weight $j\ge0$ in degree $k$, and put $J=k(27-k)/2$. The independent projector is the polynomial

\[
Q_{k,j}
=\prod_{\ell=j+1}^{J}
\left(1-\frac{FE}{(\ell-j)(\ell+j+1)}\right).
\tag{3}
\]

The product is evaluated by repeatedly applying $E$ first and then $F$, using only weights $j$ and $j+1$. To identify it with the candidate plan's rational projector without a modular semisimplicity assumption, write

\[
T=FE,\qquad \lambda_a=a(2j+a+1),\qquad A_a=F^aE^a.
\]

The commutator identity in the candidate plan, multiplied on the left by $F$, gives

\[
TA_a=A_{a+1}+\lambda_aA_a.
\tag{4}
\]

Since $A_0=1$ and $\lambda_0=0$, induction yields

\[
A_a=\prod_{r=0}^{a-1}(T-\lambda_r).
\tag{5}
\]

For any $K\ge0$, the elementary telescoping polynomial identity is

\[
\sum_{a=0}^{K}
\frac{(-1)^a\prod_{r=0}^{a-1}(T-\lambda_r)}{\prod_{r=1}^{a}\lambda_r}
=\prod_{r=1}^{K}\left(1-\frac{T}{\lambda_r}\right).
\tag{6}
\]

Indeed, subtract the right side at $K-1$ from the right side at $K$; the difference is precisely the $a=K$ term on the left. Since

\[
\prod_{r=1}^{a}\lambda_r=a!(2j+2)_a,
\]

equations (5)–(6), with $K=J-j$, identify (3) exactly with

\[
P_{k,j}=\sum_{a=0}^{J-j}\frac{(-1)^aF^aE^a}{a!(2j+2)_a}.
\tag{7}
\]

For the septic coefficient, $J=70,j=0$; for the incoming banks, $J=36$ and $0\le j\le36$. Every denominator in (3) is positive and less than $65521$, hence a unit in $R$. Thus the operator identity and its reduction hold over the stated localization. The candidate plan's rational highest-vector proof applies to this exact same operator.

The verifier derives the original seed bytes independently with `hashlib.shake_256`, using exactly the plan's ASCII strings, NUL separators, and little-endian indices. Each two-byte word is reduced modulo $65521$ to recover the prescribed canonical integer seed entry. It applies (3) to the septic seed and to every prescribed incoming seed. It compares the complete resulting arrays with the retained coefficient and highest banks, and checks every modular highest equation. The septic lowering equation and positive Weyl reflection equation are checked separately. The coefficient text file is also compared against every independently enumerated mask and residue.

## Complete physical image

For a septic support $S$ and a disjoint triple $I$, the independent implementation computes

\[
[e_{S\cup I}](C\wedge e_I)
=(-1)^{\sum_{i\in I}\#\{s\in S:s>i\}}C_S.
\tag{8}
\]

The count in (8) is the inversion number of the concatenation $(S,I)$, so it gives $C\wedge e_I$ with the required order. All coefficient coordinates are retained, including zero entries; no independent parameter replaces a repeated occurrence of $C_S$.

For each spin, the verifier gathers the union of all possible supports $S\cup I$ and orders them by their integer masks. Every coordinate outside this union is identically zero for every tested image, so omitting these zero rows leaves its coordinate Gram unchanged. For a fixed triple $I$, the map $S\mapsto S\cup I$ is injective on disjoint septic supports. The code checks this injectivity before each indexed accumulation. Consequently each update adds the literal exterior product correctly, including all contributions from different triples to the same ten-tuple.

An independent subset-sum dynamic program verifies the target weight dimensions and the complete degree-three character. It gives

\[
\sum_j b_j=85,\qquad
\sum_j(2j+1)b_j=\binom{27}{3}=2925,\qquad
\max_j b_j=5.
\tag{9}
\]

The reconstructed image matrix $Z_j$ has the actual columns $C\wedge h_{j,a}$. The verifier computes the complete matrix

\[
G_j=Z_j^{\mathsf T}Z_j\pmod{65521},
\tag{10}
\]

and compares every entry with the retained matrix. Reordering the target coordinates does not change (10). Each determinant is recomputed by the signed permutation formula using arbitrary-precision Python integers, independently of the author's modular elimination. All $35$ determinants are nonzero and agree with their original records. The full matrices and determinants are retained in the report.

The use of NumPy does not introduce floating-point arithmetic. Operator arrays, projections, image arrays, and Gram arrays are signed int64. A sparse derivation coordinate has at most seven summands, each bounded by $26\cdot65520$. A spectral update has magnitude below $65521^2$ before reduction. Each physical image coordinate has at most $85$ signed contributions, each bounded in magnitude by $65520^2$, so its absolute pre-reduction value is at most $85\cdot65520^2<2^{39}$. After reduction, a full Gram entry is at most

\[
165821\cdot65520^2=711848062598400<2^{50}.
\tag{11}
\]

Every bound is below $2^{63}$. The character dynamic program and determinant expansion use Python integers. SHAKE conversion uses explicit little-endian integer types.

## Rational rank implication

Each reconstructed modular array is the reduction of the specified vector over $R$, by (3)–(7) and the exact integer seed definition. Each image column is the reduction of its literal rational exterior product by (8). Therefore a nonzero modular determinant in (10) gives a nonzero determinant over $R$ and then over $\mathbb Q$.

In particular, for each $j$, the $b_j$ rational image columns are independent. Their rational source highest vectors are consequently independent. Equation (9) and characteristic-zero $\mathfrak{sl}_2$ decomposition identify these as a basis of the entire highest multiplicity space at spin $j$.

The fixed coefficient is rationally invariant: it is a weight-zero highest vector in a finite-dimensional characteristic-zero representation. Hence $C\wedge-$ is equivariant. Any nonzero kernel would contain a rational highest vector of some spin $j$. That vector would be a nontrivial linear combination of the just-tested highest bank, contradicting independence of its images. The kernel is zero, proving (1).

The coordinate dot product need not be invariant under $SL_2$. It is used solely for the valid implication $\det(Z_j^{\mathsf T}Z_j)\ne0\Rightarrow\operatorname{rank}Z_j=b_j$. Neither modular irreducible decomposition nor modular positive definiteness is assumed.

## Scope

The rational definition in the frozen candidate plan is essential. This is not an arbitrary invariant residue array promoted to a rational invariant after the fact. The different projector evaluation verifies the reduction of the originally prescribed rational $C$ itself.

The result provides the actual incoming multiplicity $b_j=m_{3,j}$ and a $2925$-dimensional incoming subspace for this same coefficient. Since $C$ has odd degree, $C\wedge C=0$ over $\mathbb Q$, so that subspace lies in the kernel of the next differential. No test of

\[
C\wedge-:\Lambda^{10}V\longrightarrow\Lambda^{17}V
\]

was performed. Its desired rank $\binom{27}{10}-2925=8433360$, the equality $H_C^{10}=0$, and the strong septic seed remain unproved. The incoming certificate alone adds no RC parameter. No existing aggregate, frozen author source, or author artifact was modified, and no commit was made by this reconstruction.
