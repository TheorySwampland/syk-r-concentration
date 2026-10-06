# Monomial and three-volume cubic review

Date: 2026-10-06. Status: independent analytic review of the two linked drafts, supplemented by exact monomial enumeration. Both local conclusions pass this review. All vector spaces are over $\mathbb C$. This review makes no generic-cubic claim and does not establish the full concentration conjecture.

## Monomial cubic

Reviewed draft: [Monomial cubic conormal diagnostic](monomial-cubic-conormal-diagnostic.md).

For $V=X_3\oplus Y_6$ and $C=x_1x_2x_3$, the surviving cohomology monomials have $X$-degree one or two. Consequently
\[
U=H_C^3=(X\otimes\Lambda^2Y)\oplus(\Lambda^2X\otimes Y),\qquad \dim U=63.
\]
Symplectic multiplication on $Y$ is an isomorphism $\Lambda^2Y\to\Lambda^4Y$ and injective $Y\to\Lambda^3Y$. Thus it gives an injective quadratic action $U\to H_C^5$. Nevertheless every coefficient map $\mu_\alpha:\Lambda^2V\to H_C^5$ kills $\Lambda^2X$, so its rank is at most $33$. The maximal-rank projective stratum is dense of dimension $62$, disproving necessity of the strict rank-stratum criterion in this special principal example.

For $\alpha=x_1y_1y_2$, set $A=\{x_1,y_1,y_2\}$. Exactly fourteen coefficient monomials survive: the pairs in the six-element complement of $A$, except $x_2x_3$. Hence $\rho=14$ and $\dim\ker\mu_\alpha=22$.

The dual kernel consists of the degree-four cohomology monomials meeting $A$, and has dimension $91$. Here **$\alpha\gamma=0$ means literal vanishing in $\Lambda^7V$**, not merely vanishing in $H_C^7$. A product with $X$-degree three can be a nonzero boundary and still yield a nonzero dual coefficient functional. The literal product is well defined on representatives because $\alpha C=0$.

The conormal annihilator is exactly
\[
Z^\perp=\operatorname{span}\{v\in U:\lvert\operatorname{supp}(v)\cap A\rvert\ge2\}.
\]
For the forward inclusion, an ordinary kernel pair and a dual-kernel monomial must each meet $A$; their disjoint product therefore consumes two members of $A$. The exceptional pair $x_2x_3$ contributes no functional on $U$.

Conversely, if a basis monomial $v$ meets $A$ at most once, its complement contains at least two members of $A$ and one or two $X$ variables. Choose a complementary pair consisting of one $Y$ variable in $A$ and one $Y$ variable outside $A$. The remaining four variables still meet $A$ and retain all complementary $X$ variables, so they form a dual-kernel monomial. This product detects $v$.

There are fifteen annihilator monomials, exactly the list in the draft. Thus
\[
\dim Z=48<49=\dim U-\rho.
\]
An independent exact support enumeration returned $(\dim U,\dim\ker\mu_\alpha,\dim\ker\mu_\alpha^*,\dim Z,\dim Z^\perp)=(63,22,91,48,15)$. Signs cannot change this result: a nonzero monomial product detects precisely one complementary basis vector. The example lacks the lower cohomological gap and is nongeneric; it is a diagnostic of the proposed sufficient mechanism, not a counterexample to concentration.

## Three-volume cubic

Reviewed draft: [Three-volume cubic relative product proof](three-volume-cubic-relative-product-proof.md).

For $C=\operatorname{vol}_X+\operatorname{vol}_Y+\operatorname{vol}_W$ on three three-dimensional blocks, tensoring the elementary block cohomology gives $U=X\otimes Y\otimes W$, of dimension $27$. The three mixed coefficient blocks map into independent degree-five blocks. Pure-block quadratic coefficients act trivially and contribute no relative conormal functional. Write $r_{ij}$ for mixed-block rank and $d_{ij}=9-r_{ij}$.

For $L_a:b\mapsto ab$ between the nine-dimensional mixed spaces, matrix ranks $1,2,3$ of $a$ give ranks $4,6,9$ of $L_a$. Normal forms give the first two kernels explicitly; the third map is invertible by symplectic Lefschetz. For every nonzero $a\in D_{XY}$, quotienting $L_a\otimes\operatorname{id}_W$ by $\operatorname{im}M_{XY}$ proves
\[
\dim\mathcal Z_\alpha\ge3\operatorname{rank}L_a-r_{XY}.
\]
The dual quotient is exactly the appropriate summand of $\ker\mu_\alpha^*$, so this bound uses the stated conormal space without enlarging it. A rank-three kernel element would force $\alpha=0$.

The case division is exhaustive:

* Every pair rank is at least four, and rank four forces a pure tensor. In fact each pair rank of a nonpure tensor is at least six: either a slice has matrix rank at least two, or two independent rank-one slices share a factor and their multiplication kernels intersect in dimension three.
* For pure $\alpha=x_1y_1w_1$, each pair rank is four. Direct support enumeration gives $\dim\mathcal Z_\alpha=20$ and annihilator dimension seven, consisting of the base tensor and the six variations of one factor. Thus $20\ge\sum d_{ij}=15$.
* For nonpure $\alpha$, a rank-two element in any pair kernel gives $\dim\mathcal Z_\alpha\ge9+d_{ij}$, which exceeds the sum of the deficits. The weaker bound $d_{kl}\le4$ used in the draft already suffices.
* Suppose every element of every pair kernel has matrix rank at most one. If all deficits are at most one, a nonzero kernel gives $\dim\mathcal Z_\alpha\ge4\ge\sum d_{ij}$; if all kernels vanish, the conclusion is immediate.
* Otherwise two independent rank-one elements in a pair kernel share a factor. After relabeling, their kernels intersect as $\ker L_{x_1y_1}\cap\ker L_{x_1y_2}=x_1\otimes Y$, forcing $\alpha=x_1\otimes M$. Rank-one $M$ is pure. Rank-two $M$ would make $D_{YW}$ contain the rank-two matrix $y_1w_1-y_2w_2$ in normal form, contrary to the remaining-case assumption. Rank-three $M$ gives deficits $(3,3,0)$, and the fixed-coefficient bound gives $\dim\mathcal Z_\alpha\ge12-6=6$.

Therefore $\dim\mathcal Z_\alpha\ge27-\rho$ holds for every nonzero $\alpha$ of this special three-volume model. The determinantal tangent inclusion then bounds each projective rank stratum by $\rho-1$, so the stated incidence argument does imply an injective quadratic action on $U$.

The cohomology begins in degree three, so this example has the lower gap absent from the monomial example. It remains a special principal cubic; the proof does not establish the inequality on a generic maximal-rank family or any unresolved instance of the original conjecture.
