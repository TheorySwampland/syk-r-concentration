# Square-zero structure review

Date: 2026-10-06. Reviewer: `/root/critical_pfaffian/square_zero_structure/fresh_audit`. Verdict: **PASS; no mathematical correction required.**

Lacia read the complete [source](square-zero-structure.md), independently of its derivation, and checked its SHA-256 before and after the audit:

```text
568fe5a97894d9cf81406f1014530350f6743899ff10a6657aea1691e2e9c088
```

The source was left unchanged. No endpoint search, numerical rank computation, or commit was performed. The style-markdown skill was used only to format this review.

## Imported input

The adjacent isomorphism is an explicitly accepted, previously reviewed theorem, not a new proof obligation of this audit. Section 8 of [the adjacent source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), at SHA-256 `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`, gives exactly the required map after setting $p=q-1$. Its unscaled monomial basis, increasing Slater coefficients, Vandermonde orientation, and odd-$q$ range agree with the present note. The complete [Jack source review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent-jack-source-review.md) binds that same hash and passes this exterior consequence.

The direct cycle proof in Section 2 of [the resultant source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-resultant-cycle-model.md), at SHA-256 `0d7de48c319cc7514805259028ca2238923c3c0bda896c54538303dad7428f76`, also checks. Polynomial division identifies the quotient by $f^2\mathbf C[z]_{\le q-1}$, its dual consists of value and first-derivative functionals, and every collision leaves a positive power of the cubed Vandermonde factor. Wedging with the top exterior vector of that subspace is injective on a complement. Polynomial continuation covers lower-degree $f$, including $f=0$. This proves actual exterior cycle membership without the external square-power theorem.

## Construction audit

For $q=2m+1$, the factors defining every $\alpha_g$ with $\deg g\le m$ lie in the $(2q-1)$-dimensional space $E=\mathbf C[z]_{\le2q-2}$. Hence $S_mS_m=0$; cycle membership gives $DS_m=0$, and oddness gives $D^2=0$.

The support argument is valid: the ratio of the two binomial dimensions in equation (8) is $(2q-1)/(q-1)>1$, contradicting injection if $D$ lies in a hyperplane of $U$. Thus $D\notin S_m$, and the sum defining $K$ is direct. The same argument establishes the stated minimal support dimension within the note's ambient setting.

Lower-degree injectivity follows by extending a nonzero exterior coefficient to degree $q-1$. After adjoining $T$, multiplication preserves its exterior degree, so the three summands in equation (9) cannot cancel. This proves the claimed lower regularity on $V$.

The determinant convention gives equation (10) with the displayed positive Vandermonde and no normalization factor. Dividing out that fixed nonzero polynomial preserves the span dimension. Interpolation makes the $g(t_j)$ independent coordinates; the repeated-node evaluations of the symmetric quotient give distinct monomials $\prod_j g(t_j)^{2c_j}$. Their independence proves the elementary lower bound. Every factor of $\binom{3m+1}{m}$ exceeds $3$, and $3^m\ge2m+1$, so the strict inequality over $q+1$ holds also at $m=1$. This bound rules out a uniform polynomial upper bound in $q$.

The optional exact dimension is correctly imported from the reviewed common-factor calculation, whose source hash is `f87e175c364edcbad44d47a84508b391e8821557c6741a744499980ff384924b`. Homogenizing a polynomial of degree at most $m$ to degree $2m$ introduces precisely the fixed degree-$m$ factor at infinity. The square-map parameters $(2,m,q)$ and the resulting $1+\binom{5m+2}{m}$ agree with that input. This audit does not newly prove its external surjectivity theorem; the elementary obstruction does not depend on it.

## Annihilator and cubic audit

The two cycles in equation (13) use disjoint monomial sets for every $q\ge3$, so their product is nonzero. Since $\alpha_1\in K$ and $K^2=0$, the other cycle is outside $K$. The spectator components of a degree-$q$ annihilator would be lower-degree annihilators on $U$, proving the asserted equality of complete annihilators. The accepted maximal-rank tangent identity therefore excludes this $D$ from the globally maximal-rank locus; no conclusion about a generic complete endpoint kernel follows.

The independent cubic proof also passes. The tensor differential has exterior degree $+3$, with Koszul signs $1,(-1)^{\deg u},(-1)^{\deg u+\deg v}$, exactly as left multiplication by $a+f+g$ requires. Each block has cohomology only in degrees one and two, so tensor cohomology begins in degree three. There is no incoming differential at degree two, yielding injection there. The subspace $x(A\wedge F)$ has dimension nine and multidegree $(1,1,1)$, which also proves its directness from $\mathbf CB$. For odd $q\ge5$, a nonzero product of one vector from each disjoint $q$-block is a degree-three annihilator, confirming the stated limitation of that construction.

The delegated reviewer `/root/critical_pfaffian/square_zero_structure/fresh_audit/cubic_audit` independently checked this cubic sign and cohomology argument, the higher-$q$ limitation, and the spectator extension, returning PASS without a required correction.

## Scope audit

The application of [Bulavka–Gandini–Woodroofe, Theorem 1.5](https://arxiv.org/html/2406.17857v3) was checked directly: a lower-regular member rules out a common annihilating one-form, and $n=3q,\ k=q$ gives exactly equation (16). The discussion of the earlier cubic leaf example accurately distinguishes regularity of every kernel member from the present dimension obstruction. The source makes no new RC range, endpoint corank, generic complete-kernel, or literature-novelty claim. Its stated conclusions pass at the frozen hash above.
