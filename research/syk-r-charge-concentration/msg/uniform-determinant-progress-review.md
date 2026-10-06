# Uniform determinant progress review

Date: 2026-10-06. Independent full-source review of [the synthesis](uniform-determinant-progress.md), with its scalar, character, and three-color section checked against [the independent torsion audit](uniform-torsion-audit.md). The [block note](uniform-block-determinant.md), its [independent review](uniform-block-determinant-review.md), and the [color-weight note](uniform-color-weight.md), including its audit statement, were also read for the synthesis's scope. No source edit, input edit, numerical replay, or commit was performed.

## Source

Reviewed SHA-256:

`b9338d6c22451df7ba50e4ad26da050bd958b89a2ef7488d2b8a012bc433c138`

The first reading used `cebf952f31c851ae03b3581a5150f6200d9cf066d4d531c064a91b6e0e7c7dce`. The author then applied the three precision corrections below; the changed passages and final hash were checked. This review binds to the final hash displayed above.

## Status

**PASS for the mathematical reductions and stated unresolved scope.** The scalar construction requires no unproved generic rank hypothesis; the relative character and signed coefficient agree with the audited lemma. The review accepts no additional RC case and no uniform determinant nonvanishing claim.

The source correctly distinguishes the polynomial's existence from its nonvanishing, a sufficient first-order coefficient from the full determinant, and shared-color inequalities from unsigned graph coverage. The final paragraph correctly states that even a solution of this strong critical endpoint family would not by itself settle the all-dimensional conjecture.

## Main check

* **Scalar.** The codimension estimate makes the incoming Plücker coordinates primitive. Over the fraction field, either the complementary compound vanishes or its image is the incoming kernel line. Codimension-one denominator cancellation then gives a unique polynomial. Its degree is $M-3N$, and nonvanishing is equivalent to generic endpoint vanishing because the incoming rank is generically $N$.
* **Character.** The two exterior covariance formulas and complementary-compound transformation give $e_q=2\binom{N-1}{q-1}-3q$, an odd integer. The statement about a fixed form under a determinant $-1$ involution follows directly.
* **Three-color coefficient.** The selected incoming minor has leading $a$-term $\pm a^{2q+2}b^q$, and contains no $d$. Each exhausted matching contributes $(-1)^{n_X/2}$; their product is exactly $(-1)^{(3L-6q-8)/2}$. The sequential degree bounds exclude contamination by lower incoming-minor terms and establish equation (9) even when its right side vanishes. The qualification concerning a surviving leading triple is correct. As a homogeneity check, $3r+|H'|=M-3N$.
* **Symmetry of the residual.** Either stated coordinate swap preserves $H'$ and acts on its support basis by a signed permutation $U$. Thus $B(gF)=(\det g)U^{-\mathsf T}B(F)U^{-1}$ and $\det B(gF)=(\det g)^{|H'|}(\det U)^{-2}\det B(F)=-\det B(F)$. This verifies the anti-invariance, including exterior signs. Invariance means $gF=F$ under the actual exterior action. A delegated independent check obtained the same calculation.
* **Summary scope.** The first-order interpretation, primitive-kernel lower bound, strict shared-color criterion, and grouped crown escape condition agree with the separately reviewed notes. The cubic rank is presented as a recorded one-case calibration, not a uniform theorem. This review does not independently reproduce that rank; the referenced block review statically checks the retained calibration script.

## Resolved correction

The author applied these corrections, and their final source text was checked. They do not change any derivation or conclusion.

* In the scalar proof, the fraction field is explicitly $K=\operatorname{Frac}(R)$ and the kernel line is $KP(C)$.
* The first-order ansatz uses $\omega_{AB}^{i}$ without the stray comma.
* The crown summary states rank at most $2r-2$, with equality generically in its edge coefficients.

For language over $\mathbb C$, “involution with determinant $-1$” is also more precise than “orientation-reversing involution.” The latter is unambiguous in the examples, whose coordinate swaps have determinant $-1$.

## Boundary

No nonzero coefficient has been constructed uniformly, no arbitrary perturbation has been ruled out, and no negative result for a restricted family is promoted to a refutation of RC. The exact residual determinant and the full scalar polynomial remain separate nonvanishing problems, as the source states.
