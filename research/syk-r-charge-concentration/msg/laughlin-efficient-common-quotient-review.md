# Efficient Laughlin quotient review

Date: 2026-10-08. Reviewer: Lacia, /root/generic_rc_independent_reset. Verdict: **PASS**, with no correction required.

Lacia read the complete [efficient common-quotient source](laughlin-efficient-common-quotient.md), including every equation (1)–(11), both consequences, and the stated limitation. The two dependencies below were also read in full. These are the exact reviewed hashes:

| Source | SHA-256 |
| --- | --- |
| [Efficient common quotient](laughlin-efficient-common-quotient.md) | 3505a9c992635a8c0f321a1b4624e0211fb7dc23be1c6ed62bc06f45894a616d |
| [Common block quotient](laughlin-common-block-quotient.md) | b836cd23d5f8bd787204f17d3b9dd2cd0ab77842d912ac32b2f0eb0dbb20fb4a |
| [Quantitative collective strength](laughlin-quantitative-collective-strength.md) | 36ab5e1edc52a7e848bce1870a4354a9c885f6aff84042a7863115ca5123a349 |

## Separation

The definitions imply $S\ge T\ge(r+1)J+1>J$ and $S\ge1$. Hence

\[
4r(r-1)S^2>rS+J,\qquad 4r(r-1)S^2>2S
\]

for every $r\ge2$. Thus (3) really implies both strict inequalities used for the ordered bands and total-degree separation. All retained orbitals lie strictly between $0$ and $m(r-1)$, and indices are distinct within every band, including the last band for arbitrary color ordering because $LA>J$.

The proof accounts for every unordered $r$-subset. A different band-index sum would require $m\le rS+J$. Otherwise its offset sum must equal $h$. In (6), every selected label term has absolute value at most $S_0$, and the color remainder lies in $[-J,rJ]$. Therefore $|R|\le rS_0+rJ<T$. Integrality separates the multiple of $T$ from the remainder. Reduction modulo $r+1$ is valid at every step because each digit $\nu_i-\nu_r$ lies in $[-r,r]$; it forces exactly one selection in each band.

Equation (7) then separates the color because $|j_*-h|<L$. The subsequent base-$B$ reduction forces all labels equal, since its digits lie in $[-(B-1),B-1]$. For $J=0$, color equality is automatic. For $B=1$, necessarily $J=0,t=1$; every label is zero, $S_0=0$, and $(B-1)A=B^{r-1}-1$ remains valid without division by $B-1$. These edge cases require no omitted argument.

## Coefficient

The auxiliary-variable identity follows exactly from $\Delta_{r+1}(U,v)^m=\Delta_r(U)^m\prod_i(v-u_i)^m$, so it introduces no sign or factorial. Its target offset has all proper prefixes in $[0,S]$, including the final prefix $j_b$. All target exponents are nonnegative; indeed $m>J$ also places the auxiliary exponent $rm-j_b$ above the retained physical exponents.

In $r+1$ variables there are $r(r-1)/2$ long edges. Thus (3) is exactly the sufficient domination bound $8\cdot r(r-1)S^2/2$ from the quantitative dependency, and it also supplies that argument's requirement $m\ge2S$. The adjacent term is nonzero and the absolute sum of all other terms is at most $(e^{1/2}-1)$ times its absolute value, strictly smaller. This proves every retained coefficient nonzero, including when prefixes vanish and when $r=2$.

Because all retained orbitals are distinct across blocks, rescaling one orbital by the reciprocal of its own coefficient defines one common surjective linear map. It normalizes every block simultaneously. The map extends by zero on arbitrary additional source spectators. For fixed $r,J$, the formulas give $S=O_{r,J}(t^{r-1})$, proving the stated polynomial threshold.

## Cohomology

For $r=q,J=0$, direct substitution gives exactly

\[
S=(qC+1)t^{q-1}-(q-1)C-1,\qquad qC+1=(q+1)^{q-1}.
\]

Applying domination directly in $q$ variables gives the smaller sufficient bound $4(q-1)(q-2)S^2$. It still strictly exceeds $qS$ and $2S$ for every $q\ge3$, since $S\ge1$ and $4(q-1)(q-2)>q$. Consequently (9), with the displayed $D_q$, supplies coefficient nonvanishing, separation, and the actual physical cutoff. This includes $t=1$.

On the quotient, a single odd-volume complex has precisely its partial exterior degrees as cohomology. The tensor product therefore has no cohomology below degree $t$, and spectators cannot lower that degree. Splitting the quotient and scaling its kernel gives a polynomial family of actual odd differentials. The cohomology dimension uses both outgoing and incoming ranks; its upper semicontinuity, together with equivalence of all nonzero fibers, transfers the vanishing to the original Laughlin coefficient. No incoming image is discarded.

For odd $m\ge D_q$, the proposed floor is an integer $t\ge1$ satisfying $D_qt^{2q-2}\le m$. The conclusion is exactly $0\le p<t$, or through $K$ when $t=K+1$. For fixed $q$, this prefix grows as $m^{1/(2q-2)}$ and is sublinear in $m(q-1)+1$. The even-order final paragraph also follows from the accepted block Koszul argument with $t=K+1$. Neither consequence proves the moving concentration window or full RC.

A separate check by the reviewer's three-hole geometry agent passed the complete orbital separation, both digit reductions, edge cases, coefficient normalization, and cutoff against the same frozen hashes.

No source modification, parameter scan, rank computation, certificate replay, aggregate edit, or commit was used.
