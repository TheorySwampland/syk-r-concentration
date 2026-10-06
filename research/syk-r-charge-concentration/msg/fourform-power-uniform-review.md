# Generic four-form power review

Date: 2026-10-06. Reviewer: Lacia (`symmetric_certificate_review`). Verdict: **PASS** for the complete frozen main source below, as an exact reduction and scope report. The uniform nonsingularity assertion remains unresolved. No numerical test, matrix construction, or accepted-certificate replay was performed.

## Frozen source

| Artifact | SHA-256 |
| --- | --- |
| [Main source](fourform-power-uniform-progress.md) | `f131adf27d2111f8201da85fc923a6b801060d7271bf05a57ab08deda3b2fb94` |
| [Extension companion](fourform-power-two-variable-extension.md) | `60957cb3d9f3952bfc99093a0ff31b021df670d94dc897688fffc3b75de73fcd` |

Both files were read in full. This is a whole-source audit of the main note. The companion's earlier delegated component checks are separate provenance; the present audit independently checks the extension formulas and implications that the main source imports from it. A scope clarification was requested during review: the companion now explicitly assumes $N\ge6k+1$, excluding vacuous exterior-power domains from its later contraction-injectivity assertion. No formula was changed, and no correction to the main source was required.

## Determinant and ordinary multiplication

The volume-dual translation is correct: $p=2k$, $q=N-4k>p$, and $\iota_{C_\Theta}\nu=\Theta^k$ identify the symmetric middle pairing with multiplication by the odd form $C_\Theta$. They do not identify it with ordinary multiplication by $\Theta^k$.

Each matrix entry is homogeneous of degree $k$ in $\Theta$, so the determinant has degree $k\binom N{2k}$. Pullback transforms the matrix by congruence with $\Lambda^{2k}g$, giving exactly the exponent $2\binom{N-1}{2k-1}$ of $\det g$. The determinant may still vanish identically. For $k\ge2$ and $N\ge6k+1$, both $4k$ and $N-4k$ exceed $4$, which proves the stated strict binomial dimension inequality and nondominance of the power map. Thus generic success for arbitrary inverse forms cannot simply be restricted to powers.

The ordinary-power counterexample is exact. On $V=W\oplus\mathbb CZ$ with $\dim W=2m$, multiplication by $\omega^{2s}$ splits into old degrees $r$ and $r-1$. Symplectic Lefschetz makes both blocks injective for $r\le m-2s$ and both surjective for $r\ge m-2s+1$. Those ranges cover every integer $r$, including the stated zero-target cases. Yet the middle contraction of $\omega^{2k}$ has radical exactly $Z\wedge\Lambda^{2k-1}W$, because its horizontal block has the displayed nonzero primitive eigenvalues. This proves pointwise nonimplication, not generic degeneracy. The quaternionic example likewise correctly separates a nonsingular degree-two pairing from its singular higher powers.

## One-variable reduction

The expansion $(\Phi+z\tau)^k=\Phi^k+kz\tau\Phi^{k-1}$ is exact, and moving the old degree-$2k$ input across $Z$ introduces no sign. Consequently the matrix and its Schur criterion are precisely the displayed equations (7)–(8). The open condition that the old block be invertible is nonempty, as witnessed by $\Phi=\omega^2$ on the even-dimensional old space. Irreducibility therefore justifies intersecting it with a hypothetical nonempty full-nonsingularity open.

The constrained columns depend on a cubic $\tau$, not an arbitrary degree-$(4k-1)$ coefficient. In particular, setting $\Phi=\omega^2$ yields the previously excluded cubic-power slice for every $k\ge2$, with the stated lower corank bound. The source correctly requires variation of $\Phi$ and does not infer nonvanishing from an invertible leading block alone.

## Signed extension

Direct exterior multiplication gives $(e\alpha)(f\beta)=-ef\alpha\beta$, hence the coefficient $-k(k-1)$ in the two-auxiliary term. Also $(Ey)(Fy')=-EFyy'$ because $y$ has odd degree. These signs give exactly the symmetric four-block matrix in main equation (11), with the alternating block $J$ in positions $-J,J$.

The balanced Schur criterion requires both $J$ and $L^{\mathsf T}A^{-1}L$ nonsingular. The odd-binomial obstruction, its infinite arithmetic progression, and its application to $(k,N)=(3,21)$ are valid. The contraction shear has the stated sign; eliminating one contraction direction leaves $E\ker J$ in the radical. Thus independent cubic classes modulo contractions are necessary at parity-obstructed steps.

With $L(t)=L_0+t^2L_2$, the inverse of the old-plus-double-auxiliary block has upper-left part $\Pi_0+O(t^2)$. Its two mixed couplings are $tT$, so the change involving $L_2$ begins only at order $t^4$. The remaining order-two coefficient is exactly

$$
\left.(\mathcal J_2-T^{\mathsf T}\Pi_0T)\right|_{D\oplus D}.
$$

Eliminating a nondegenerate complement to the radical adds only order-four terms. Nonsingularity of this coefficient therefore suffices for generic success along the parameter line. The additional $\mathcal J_2$ cannot generally be dropped. When $\dim D=1$, it restricts to zero by alternation, and the two cubic columns range independently over the actual evaluation space. The rank-at-least-two condition on the restricted symmetric form is consequently necessary and sufficient for a nonsingular leading repair, under the separately stated hypotheses. It is not a mere dimension or evaluation-rank condition.

## Primary-source scope

The cited passages were opened directly during this review. [Moreno-Socías–Snellman, Theorems 5.2–5.3](https://arxiv.org/html/math/0007089v3#S5), establish ordinary even-degree multiplication ranks and the corresponding quotient series. [Kim–Rhoades, Theorem 3.2](https://arxiv.org/html/2003.10031v2#S3), gives complementary bigraded isomorphisms for multiplication by a canonical two-form on the doubled space. [Arrondo–Bernardi–Macias Marques–Mourrain, Definition 4](https://arxiv.org/html/1811.12725v2#S1), supplies precisely the fixed-tensor contraction used by the main note. [Marchesi–Miró-Roig, Definition 2.4, Example 2.5, and Question 6.3](https://arxiv.org/html/2501.15635v2#S6), concern degree-lowering contraction by a fixed form and its generic-rank problem. The main source accurately distinguishes all these statements from its power-locus question.

The literature-search conclusion is explicitly bounded and is not promoted into a theorem of nonexistence. The accepted $k=1$ theorem and corrected $(k,N)=(3,21)$ certificate are imported premises, not new verifications here. The main note preserves their fixed scope and correctly leaves both uniform starting power forms and the required extension nonvanishing unproved. No new RC range follows from this report.
