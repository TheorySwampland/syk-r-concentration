# Three-volume cubic relative product review

Date: 2026-10-06. Verdict: the complete analytic argument in [the proof](three-volume-cubic-relative-product-proof.md) is correct over characteristic zero, including its all-class quantifier and its restriction to the stated special principal cubic. The present reviewer is independent of that file's author. No claim about a generic principal form or a higher odd degree follows from this review.

## Review scope

The source was read in full after completion. The review checked the actual principal cohomology model, the literal-product meaning of the transpose kernel, the fixed-coefficient conormal estimate, the exhaustive case division, the pure-tensor tangent calculation, and both stated consequences. A separate analytical subagent independently checked the central matrix-kernel and factorization arguments.

Before seeing the completed source, the reviewer ran an exact finite-field probe of 1,909 sparse, low-factor-dimension, and bounded-tensor-rank examples over $\mathbb F_{1009}$. There were no violations. That exploration preceded the proof review and is not used as evidence for any characteristic-zero rank assertion. After learning that another agent had already sampled related families, no further sampling was performed; the remaining work was analytical.

## Principal model and conormal

The volume complex of a three-dimensional factor has cohomology $\Lambda^1\oplus\Lambda^2$. Tensoring the three factor complexes gives exactly the displayed exterior-module model of $H_C$, so $H_C^{<3}=0$, $\dim H_C^3=27$, and $\dim H_C^5=81$. Pure-block quadratic coefficients act trivially; the three cross-pair blocks are the complete effective coefficient action.

Top exterior product gives a perfect pairing $H_C^4\times H_C^5\to\Lambda^9V$. Under the identification $(\Lambda^2V)^*\cong\Lambda^7V$, the transpose of the coefficient map is the literal map $\gamma\mapsto\alpha\gamma$. Thus the use of the left kernel introduces no extra quotient and misses no literal-product condition. The nine identically acting-zero coefficient directions contribute no conormal functional.

For a fixed $a\in D_{XY}$, the image of $v\mapsto av$ in $G_{XY}/\operatorname{im}M_{XY}$ has dimension at least $3\operatorname{rank}L_a-r_{XY}$. Its dual lies in the stated conormal. This proves the source's key estimate (1) with the required principal coefficient structure intact.

## Matrix lemma and exhaustive argument

Direct reduction to matrix rank $1,2,3$ gives wedge-map ranks $4,6,9$. The displayed rank-two kernel basis is correct, and full matrix rank gives an invertible mixed wedge map. Hence a nonzero endpoint class has no rank-three matrix in a pair kernel.

The implication $r_{XY}=4\Rightarrow\alpha$ pure is correct. Every slice matrix must have rank at most one; two independent slices share a factor, and their wedge-map kernels intersect in a three-dimensional space. This would force $r_{XY}\ge6$, contradicting rank four. The weaker bound $d_{ij}\le4$ used in the source therefore follows without a missing hypothesis.

The remaining case split is exhaustive:

* A rank-two element in any pair kernel supplies $\dim\mathcal Z_\alpha\ge9+d_{ij}$, exceeding the total deficit for a nonpure tensor.
* When every kernel consists of matrices of rank at most one and each kernel has dimension at most one, the total deficit is at most three; a nonzero kernel gives a conormal dimension at least four.
* A rank-at-most-one matrix kernel of dimension at least two contains two independent matrices with a common factor. Their simultaneous annihilation forces $\alpha=x\otimes M$. Matrix rank two for $M$ returns to the first case, matrix rank one is pure, and matrix rank three has deficits $(3,3,0)$, settled by the rank-one conormal estimate.

As an optional strengthening, the same slice argument shows every nonpure block rank is at least six, so the source's deficit bound four can be replaced by three. This refinement is unnecessary for the proof.

## Pure tensor and consequence

For $\alpha=x_1y_1w_1$, the source correctly computes block ranks $(4,4,4)$. Its explicit coefficient tests in the $XY$ block eliminate all tangent coordinates having at least two indices different from one. Each fixed monomial coefficient has distinct nonzero output supports, so cancellation cannot invalidate the elimination. The seven remaining coordinates are the affine pure-tensor tangent and satisfy all three block conditions. Thus $\dim\mathcal Z_\alpha=20$, as claimed.

The determinantal tangent bound then gives affine rank-$\rho$ locus dimension at most $\rho$, and its nonzero projectivization has dimension at most $\rho-1$. The fixed-coefficient incidence argument therefore applies. The direct injective coefficient $\eta=x_1y_1+x_2y_2+x_3y_3$ is also correct: its action on $U$ is already an isomorphism onto $G_{XY}$.

The final scope warning is valid. The two displayed endpoint cycles have nonzero exterior product. At a maximal-rank cubic, first-order stationarity of the middle alternating wedge matrix forces the product of every two kernel elements to vanish. The example therefore lies outside that maximal-rank open, despite its genuine earlier lower gap. Its all-class conormal inequality is a result about this special principal family and does not resolve universal concentration.

## Computation record

The exploratory source is [the exact finite-field probe](../work/three_volume_conormal_probe.py); [the JSON record](../work/three-volume-conormal-probe.json) contains parameters, all observed rank patterns, and one representative tensor per pattern. Reproduction command:

```sh
uv run --with numpy research/syk-r-charge-concentration/work/three_volume_conormal_probe.py --samples 40 --output research/syk-r-charge-concentration/work/three-volume-conormal-probe.json
```

The observed pairs of sorted block ranks and conormal-annihilator dimension were $(4,4,4);7$, $(6,6,6);10$, $(6,6,9);11$, $(7,7,7);14$, $(8,8,8);15$, $(8,8,9);17$, $(8,9,9);16$, $(8,9,9);19$, and $(9,9,9);27$. This finite sample does not classify all rank patterns.
