# Thirteen-variable torus obstruction and exact diagnostic review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`). Verdict: **PASS for both complete frozen sources.** The retained weight-zero block has exact rational rank ninety and nullity two. Every triple in the specified consecutive-weight torus family has the fixed monomial kernel and corank at least two. The first-order restriction statement and Schur-order conclusion pass with their full-kernel premise retained as conditional.

No correction is required. This review supplies no positive unrestricted perturbation, no new concentration dimension, and no replay of the other fifty-five weight blocks.

## Complete source binding

| Artifact | SHA-256 |
| --- | --- |
| [Complete torus obstruction source](septic-thirteen-torus-obstruction-progress.md) | `282e3f3500b2ac468e243c18124afb29c7336c7ff0f180fda69bd8574aadcd0e` |
| [Complete exact diagnostic source](septic-thirteen-zero-block-diagnostic.md) | `9222180a1be6e66cc7d8eaf0b9e539d15cef6fc87dc4ebdebe45eaef6b1f54a9` |
| [Author exact diagnostic script](septic-thirteen-zero-block-diagnostic.py) | `f74c72c21c85615fb95c51bda75c2ff3e44308967d730a9912ade419727a291a` |
| [Author complete exact diagnostic output](septic-thirteen-zero-block-diagnostic.json) | `af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e` |
| [Original declared extension and coefficient recipe](septic-thirteen-fifteen-auxiliary-extension.md) | `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358` |
| [Original retained candidate](septic-auxiliary13-torus.json) | `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6` |
| [Independent bounded verifier](septic-thirteen-zero-block-independent.py) | `e04f9b3fc843d1ec50978bec13255a9ea69232cd7b542ee04e3fa7e3ee22385a` |
| [Complete independent bounded output](septic-thirteen-zero-block-independent.json) | `b4404327c30511c9ed5b001114efbe7fb6c5f77d7969f6e9c4b1bbf05fda30f1` |

The diagnostic and torus-obstruction sources were read in full after their respective freezes. The original extension source was read in full to recover its actual coefficient, basis, sign, and pairing declarations. This reviewer did not select the candidate, discover its monomial, run the author diagnostic, or contribute to the new obstruction or local variation proof. Prior involvement in the eleven-variable septic review and in a separate higher-order parity obstruction does not supply any part of this diagnostic's claimed arithmetic.

The independent matrix and its ninety-dimensional minor were reconstructed before the author diagnostic implementation was read. That implementation was subsequently read completely for a static audit and was never executed or imported. The original candidate generator was not read, imported, or run. The independent verifier uses no FLINT or other linear-algebra dependency.

Only the single already retained length-three, weight-zero block was reconstructed and used for arithmetic. JSON metadata for the complete candidate was inspected to locate that block; no matrix or determinant from any other block was reconstructed or replayed. No coefficient, original source, accepted aggregate, or commit was changed. The Markdown style skill was applied to this report.

## Independent integer reconstruction

The independent verifier generates all $185$ permitted actual coefficients from the declarative SHA-256 recipe, rather than taking their values from the author matrix. It independently lists the degree-five weight-zero source in order of $t$ power and lexicographic support:

$$
E_0=(\Lambda^5X)_0\oplus t(\Lambda^3X)_0\oplus t^2X_0,
\qquad \dim E_0=73+18+1=92.
$$

The matrix is built coefficient by coefficient. For a degree-$7-2k$ coefficient with support $K$, the verifier partitions its complement into the row and column supports, solves $i+j+k=2$, and assigns the literal inversion sign of $(I,K,J)$. Every occupied matrix position is assigned once, with a duplicate-assignment check. This differs from the author's row/column-pair reconstruction and uses the same actual coefficient for every occurrence.

Exact comparison then verifies all $185$ coefficients, both ordered bases, and every one of the $92^2=8464$ integer matrix entries. Reduction modulo $65521$ reproduces the original packed-array digest

```
d0995053dedff2062f38ff4f82f087b45a05c8213a03f48250edcac15b09792d
```

Integer skew symmetry is also verified. The monomial $\alpha=e_4e_5e_6e_7e_8$ is basis index $72$, counting from zero; its entire row and column are exactly zero.

## Exact rank and nullity

The independent rank certificate does not rely on the author's nullspace-dimension return. It combines a lower rank bound with two explicitly checked integer kernel columns.

Delete indices $72$ and $0$ from the independently constructed alternating matrix, leaving a fixed principal minor of size ninety. Independent modular row elimination gives

$$
\det M_{\widehat{72},\widehat0}\equiv61646\pmod{65521}\ne0.
\tag{1}
$$

Trial division confirms that $65521$ is prime. The elimination uses exact Python integer field arithmetic; all ninety pivots are nonzero and the complete pivot and row-swap records are retained. Small empty, pivot-swap, nonsingular, and singular examples check the determinant routine. The nonzero residue in (1) proves rational rank at least ninety.

The two retained kernel columns are parsed from their decimal integer strings and multiplied directly against the independently reconstructed integer matrix. All $184$ resulting coordinates are exactly zero. Their primitive gcd and leading-sign normalization also check. The first column is precisely $\alpha$, with one nonzero coordinate at index $72$. The second has zero coordinate there and ninety-one nonzero coordinates elsewhere. They are consequently independent, proving rational rank at most ninety.

Thus

$$
\boxed{\operatorname{rank}_{\mathbf Q}M=90,\qquad
\operatorname{nullity}_{\mathbf Q}M=2,\qquad\det_{\mathbf Z}M=0.}
\tag{2}
$$

The determinant-zero conclusion follows independently from the exact kernel and does not require reproducing the author's Bareiss pivot history. Static inspection confirms that the author's Bareiss implementation performs checked exact divisions with row pivoting, and that its FLINT output is used only after exact determinant zero and is checked by integer multiplication. The author's measured runtime and memory remain observations of that execution, not independently reproduced measurements.

The retained independent run takes approximately $0.024$ seconds. An initial verifier invocation stopped during JSON scalar validation because the author stores its exact determinant as the decimal string `"0"`; parsing was corrected, with no coefficient, basis, or minor change, before the final successful output was retained. No other block was involved in either invocation.

## Uniform monomial proof

The complement of the support of $\alpha$ has weights

$$
\{-6,-5,-4,-3,3,4,5,6\}.
$$

There is no zero-sum singleton. A zero-sum triple would require two distinct magnitudes of one sign to sum to a magnitude of the other sign, but the least possible sum is $3+4=7>6$. The complementary set has total weight zero, so a zero-sum subset of size five or seven would have a zero-sum complementary subset of size three or one. None exists.

Every allowed weight-zero coefficient monomial of degree three, five, or seven therefore intersects $\alpha$. This proves the literal identities

$$
\sigma\alpha=\rho\alpha=\Psi\alpha=0
$$

for every actual triple in the stated torus family, over the integers and hence in characteristic zero. Since the weighted source degree is five and the differential degree is seven, the kernel vector has no incoming boundary. This is a uniform coefficient identity, independent of the retained numerical choice.

The Frobenius top pairing is alternating on degree five. Its restriction to $E_0$ has even dimension ninety-two, so the fixed nonzero radical vector forces radical dimension at least two. Weight-zero coefficients couple only opposite weights, and a radical vector of this zero-weight block is also radical against all other weights. The source correctly distinguishes the fixed vector from the second radical direction, which may vary with the coefficients.

Thus every coefficient choice within this particular consecutive-weight torus family fails the required length-three map. The proof neither excludes unrestricted auxiliary triples nor proves universal corank exactly two; exact nullity two is established only for the retained candidate by (2).

## First-order and Schur conclusion

The same complement proof applies to the odd exterior degrees five, three, and one occurring in $E_0$, so

$$
\alpha v=0\qquad(v\in E_0).
$$

For every permitted coefficient variation, with arbitrary torus weight, graded associativity therefore gives

$$
\dot B(\alpha,v)=\lambda(\alpha\dot\delta v)=0
\qquad(v\in E_0).
$$

Suppose the full retained pairing has radical exactly $K=\langle\alpha,\beta\rangle\subset E_0$. This requires, in addition to (2), nonsingularity of the other weight blocks. Their recorded nonzero determinant values were not independently replayed in this bounded audit. The source explicitly retains this full-kernel premise, and the present review does the same.

Under that premise, alternation and the vanishing $\alpha$ row imply $\dot B|_K=0$ for every coefficient direction. A complement has a nonsingular old pairing $A_0$. For a linear perturbation the Schur complement on $K$ is exactly

$$
S(\varepsilon)=\varepsilon^2C^{\mathsf T}
(A_0+\varepsilon A_1)^{-1}C.
$$

The plus sign agrees with eliminating the blocks $\varepsilon C,-\varepsilon C^{\mathsf T}$. Since the kernel dimension is two, the Pfaffian has order at least two and the determinant order at least four along a linear perturbation. If the Schur scalar vanishes identically, the orders may be higher; no nonzero leading coefficient is asserted.

At the old weight-zero point, inverse pairing blocks couple opposite weights. With both kernel endpoints of weight zero, a second-order path through a nonzero weight block must therefore use perturbing coefficient weights summing to zero. The analogous total-weight conservation holds in every term of the higher inverse expansion. Pure weight-zero perturbations preserve the exact monomial at every order. These are necessary structural conditions, not a sufficient repair certificate.

## Final scope

Both complete sources pass at their stated scope. The fixed candidate's exact ninety-two-dimensional block has nullity two, and the entire specified torus family has a permanent monomial obstruction with corank at least two. The conditional first-order restriction and Schur-order argument are correct. The other fifty-five blocks, any positive nonzero-weight repair, and any new concentration claim remain outside this review.
