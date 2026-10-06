# Derivative auxiliary family review

Date: 2026-10-06. Reviewer: `/root/linear_cycle_review`. Verdict: **PASS for the complete corrected frozen source bound below.**

The all-direction coordinate normal form, first transferred components, full-frame obstruction, and extension of the two-operator model to positive even degrees are valid. The corrected comparison of the two partial-frame windows is valid, as is the added proof that complete absorption by the specified auxiliary shear is impossible for either strong input. Neither the nonic dimension-32 family nor the septic dimension-28 family has been shown to satisfy or violate concentration.

## Source binding and independence

The complete corrected [derivative source](derivative-auxiliary-family.md) was read after its final freeze. Its verified SHA-256 is `7e5e6e82b0c7fbd4cbd6b4302ed19d26a8fdb8ecb1d47f57b6d4f0e13ac193ce`.

The initial frozen version, SHA-256 `a2d9a5e981eab7b637909eb7b6f2f00ed0333181bfa3781b2224fc63b9ca3711`, incorrectly said that hypothetical degree-18 absorption classes would lie within both proposed windows. This reviewer identified the error, independently also found by the parent, and the author corrected that comparison and added the absorption impossibility argument. The present verdict accepts the complete corrected source, including that new argument; it does not accept the earlier window comparison.

The reviewer did not participate in discovering or drafting this family, its coordinate formula, the full-frame bound, or the added absorption argument. The verification was direct algebra and degree comparison. No numerical rank calculation, accepted-certificate replay, source edit, aggregate edit, or commit was performed. The Markdown style skill was used for this new report.

The following dependency bindings were checked:

| Source, relative to the research unit | Verified SHA-256 | Use |
| --- | --- | --- |
| `msg/two-operator-model-progress.md` | `6f0b45c937f5792eb91ee9f09476db438c5f2cfbf61396b7f13dd31490498d4e` | Complete source read; exact two-operator proof whose degree substitution is checked below |
| `msg/two-operator-model-review.md` | `4dd9f5ddf90950fe24eb3bc816717362a7375dc4ca9762e0038bfc7ab19ca1ae` | Complete sealed PASS report read; binds the theorem and its exterior companion |
| `input/upstream/work/secondary-genericity.md` | `c63da6d2d72a8ce040680da7349d1e398550c9c5fcd61e737406c4df2b61dbb7` | Section 9 read; archived derivative commutator |
| `input/upstream/work/adjacent-two-auxiliary-critical-skew-reduction.md` | `7a5d3ddd6cd693fbc18b3f3ac25e4f20fac71c7bd44fb785c3ff866643043112` | Complete source read; section-4 coordinate formula |
| `input/upstream/work/adjacent-two-auxiliary-critical-skew-independent-review.md` | `1f20f9bc4f65bf2a77a0b8a6c835d4b7fe0215c3bc0bfb6c3eaa08a7b4736d39` | Complete review read; section-5 verification of that coordinate formula |
| `msg/bgg-global-structure.md` | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` | Higher-derivative example and its scope read |
| `msg/bgg-global-structure-review.md` | `fd38937d76a0c4fe91fbb9e9952c9b165a42c00f3166612ea5531d9610e3dfcb` | Complete existing review read; accepted generic cubic example |

The archived adjacent review accepts its source together with a separate clarification about the two individual cross summands. The present note imports only the unchanged coordinate identity, not that unrelated wording or an unproved adjacent-isomorphism premise. The two-operator premise is now independently accepted rather than awaiting its audit.

## Contraction identity and prior boundary

Work over the unit's characteristic-zero field. For odd multiplication by $D$, the contraction rule gives $\{\mu_D,\iota_i\}=\mu_{Q_i}$, where $Q_i=\iota_iD$ is even. Thus the primary $Q_i$ action on $H_D$ is zero.

Expanding the ordinary commutator with the even operator $\iota_1\iota_2$ gives

$$
[\mu_D,\iota_1\iota_2]
=\mu_{Q_1}\iota_2-\iota_1\mu_{Q_2}
=\mu_{Q_1}\iota_2-\mu_{Q_2}\iota_1-\mu_{\iota_1\iota_2D}.
$$

On old cycles the commutator contributes a boundary. Choosing the first primitives by contraction therefore makes the secondary action precisely multiplication by $\iota_1\iota_2D$, with the sign in source equation (1). The archived coordinate formula yields the same action as $-\iota_2\iota_1D$ and includes the transformation of the independent $(q-2)$-form coefficient. The note correctly credits this two-direction mechanism to that archive.

The reviewed cubic example establishes that a double contraction can act nontrivially, even generically in that example's full cubic space. It supplies no rank bound for the stated strong nonic or septic input. The separate uniform volume example involving quadratic operators has the first-derivative degree only when $q=3$; for odd $q>3$, first derivatives have degree $q-1>2$. These comparisons do not merge distinct families.

## Coordinate normal form and transfer

Each $x_i\iota_i$ is an even derivation of physical degree zero because $\iota_i$ kills every auxiliary generator. Its square is zero. For distinct indices, moving a contraction past an auxiliary generator and reversing the two contractions supply two cancelling signs, so these derivations commute. Consequently their exponential is the stated finite product and implements the invertible shear on generators.

For an ordered index set, moving all auxiliary generators left and reversing the contraction order gives

$$
\frac{A^rD}{r!}
=\sum_{i_1<\cdots<i_r}x_{i_1}\cdots x_{i_r}
\iota_{i_r}\cdots\iota_{i_1}D.
$$

The coefficient of $A^r$ in $e^{-A}(1+A)$ is

$$
\frac{(-1)^r}{r!}+\frac{(-1)^{r-1}}{(r-1)!}
=\frac{(-1)^{r-1}(r-1)}{r!}.
$$

The degree-one coefficient vanishes, and powers above either $k$ or $q$ vanish. This proves the complete finite formula (2), including its contraction order and coefficient. In particular its two-direction term is $-x_1x_2\iota_2\iota_1D$, consistent with the preceding identity. All coefficients arise from the same $D$ and chosen contractions; no coefficient independence follows.

Extend an old contraction to the auxiliary tensor complex with the usual graded signs. For the convention $dh+hd=1-ip$, its transferred perturbation is

$$
\delta=pE(1+hE)^{-1}i
=pEi-pEhEi+pEhEhEi-\cdots.
$$

The positive auxiliary filtration makes this series finite. Since $E$ starts in auxiliary degree two, its components through degree four are exactly $pE_2i$, $pE_3i$, and $pE_4i-pE_2hE_2i$. Treating the $E_r$ as actual multiplication operators retains the auxiliary Koszul signs. No other term has auxiliary degree at most four. Thus (3) is correct, and the warning against replacing the full transfer by only the primary actions of the displayed derivatives is necessary.

## Full-frame obstruction

For a complete dual contraction frame, Euler's identity is $\sum_i e_i\iota_iD=qD$. The independent generators $y_i=x_i+e_i/q$ therefore rewrite $F$ exactly as $\sum_i y_i\iota_iD$. This change fixes the old subspace and preserves all physical degrees.

For $p=n-q+2$, the product of any element of $\Lambda^pV$ with a derivative has old degree $n+1$ and is zero. Every such element is a cycle. Every boundary has positive $y$-degree, so no nonzero purely old element is a boundary. Hence the whole space $\Lambda^{n-q+2}V$ injects into cohomology, giving

$$
h_F^{n-q+2}\ge\binom n{n-q+2}=\binom n{q-2}.
$$

For ambient dimension $2n$, the closed lower endpoint is $n-(q-1)/2$. The exhibited degree is strictly smaller exactly when $q>3$. With odd $q\ge5$ and $n\ge q$, the binomial bound is positive and gives the claimed failure of GCW for this entire full-frame family. At $q=3$ the exhibited degree is the endpoint, so the argument does not give an off-window class. This is a special-family obstruction, not a generic RC counterexample.

## Partial-frame scope and absorption

The table's old supports and new lower endpoints are correct. The complete new windows are $[12,20]$ for $(q,N)=(9,32)$ and $[11,17]$ for $(q,N)=(7,28)$. Both values of $n-q+2$ equal $18$. Thus an actual analogous absorption would yield a harmless degree for the nonic window but an off-window degree for the septic window; exterior cohomology duality would then also give a septic degree-10 class. The corrected source states precisely this conditional comparison.

The new impossibility proof is valid for the specified absorption mechanism. A shear $x_i=y_i-v_i$ can remove the old term only if

$$
D=\sum_i v_i\wedge\iota_iD.
$$

Then $D$ belongs to the ideal generated by $W=\operatorname{span}(v_i)$. A nonzero generator of $\Lambda^rW$, with $r=\dim W$, annihilates every element of that ideal and hence annihilates $D$. In these cases $r\le k<q$ and $r<9$, so this cycle has no incoming boundary and lies below the old strong support. This contradicts strongness. If $r=0$, the absorption equation forces $D=0$ and yields the same contradiction through $H_D^0$. Hence such complete absorption is impossible for both strong partial frames. The argument does not exclude other coordinate descriptions or prove that the original partial families concentrate.

The degree-two auxiliary coefficient has old degree $q-2$ and therefore can act only from old degree $9$ to $16$ or $14$, respectively. It is zero on old degree $10$. The third derivative has degree $q-3$ and can map old degree $10$ to those respective top degrees. These are degree permissions, not nonvanishing or rank assertions.

Finally, the transferred complex has minimum total degree $9$. Its potential groups in total degree $11$ for the nonic case and $10$ for the septic case have no incoming differential, since subtracting $q$ gives degree $2$ or $3$. Injectivity of the full outgoing transferred differential at those degrees, together with vanishing in the lower degrees, is therefore the stated remaining lower-window task. Duality would supply the upper vanishing. Neither that injectivity nor the required lower vanishing is established by this note.

## Positive even operator degree

The accepted two-operator proof uses even parity, commutation, and positivity of the polynomial degrees, not their equality to two. With degrees $d_1,d_2>0$ even, the first free generators have shifts $d_1-q,d_2-q$, and the second has shift $d_1+d_2-2q$. Every displayed differential term still has degree $q$ when the secondary map has degree $d_1+d_2-q$.

The maps $t-T$ and $u-U$ remain successively injective by their leading polynomial variables, independently of those weights. The same exact resolution, explicit quasi-isomorphism, secondary-class quotient, and finite auxiliary-filtration argument consequently apply with the corresponding degree substitutions. Positivity keeps every fixed physical degree finite-dimensional. For derivatives, $d_1=d_2=q-1$ gives secondary degree $q-2$, exactly as identified by (1). No length-two model for an arbitrary larger collection of operators is asserted.

**Final disposition: PASS for the corrected complete source.** Its accepted contribution is an exact coordinate and transfer description, the full-frame failure bound, the strong-input obstruction to the specified partial absorption, and the justified even-degree extension of the accepted two-operator model. Both proposed smaller auxiliary applications and any new concentration dimension remain unresolved.
