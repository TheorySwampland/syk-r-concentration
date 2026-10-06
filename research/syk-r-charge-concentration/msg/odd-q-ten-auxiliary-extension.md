# One fixed ten-variable tuple for every odd interaction order

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic theorem, frozen for fresh whole-source review. Contributors `/root/upstream_map/linear_auxiliary_scope` and `/root/upstream_map/two_cubic_tail` independently checked the product witness, longest-block argument, and shorter-block offsets; neither is a fresh reviewer. No rank computation, numerical probe, certificate replay, immutable input edit, or change to a previously frozen source was made.

## Statement

There exist four actual forms on one fixed ten-dimensional complex auxiliary space $X$,

$$
\Psi\in\Lambda^3X,\quad \rho\in\Lambda^5X,
\quad \sigma\in\Lambda^7X,\quad \tau\in\Lambda^9X,
\tag{1}
$$

with the following uniform property. For every $q=2h+3\ge3$ and every actual strong full-depth pair $(D,L)$ at that interaction order, with

$$
\dim V=2m+q-2,
\qquad \operatorname{supp}H_D\subseteq[m,m+q-2],
$$

the actual $q$-form on $V\oplus X$

$$
\boxed{F=D+L^h\Psi+L^{h-1}\rho+L^{h-2}\sigma+L^{h-3}\tau}
\tag{2}
$$

satisfies

$$
\boxed{\operatorname{supp}H_F\subseteq[m+4,m+q+4].}
\tag{3}
$$

Terms with negative powers of $L$ are omitted. The interval is exactly GCW in dimension $2m+q+8$, so it also gives RC there by the accepted residue-index implication. The four auxiliary forms can be chosen once, independently of $q,m,D,L$. The full-depth hypothesis and the exact cohomology support reduction are the ones in the reviewed uniform quadratic-model theorem cited below.

This proves a uniform ten-auxiliary extension. It does not assert that the resulting form is strong or inherits full depth, so iterating (2) is not an established all-dimensional construction.

## An actual cubic-quintic product

On a ten-dimensional space there exist an actual cubic $A$ and quintic $B$ such that

$$
AB:X\longrightarrow\Lambda^9X
\quad\text{is an isomorphism}.
\tag{4}
$$

Here is a direct witness. Split $X=\langle e,f\rangle\oplus Y$, choose a basis $x_i,y_i$ of $Y$ for $1\le i\le4$, and put

$$
p_i=x_iy_i,\quad \omega=p_1+p_2+p_3+p_4,
\quad u=x_1x_2x_3,\quad u'=y_1y_2y_3,
$$

$$
A=e\omega+u,\qquad B=f\omega^2+\omega u'.
$$

The equalities $\omega^2u=\omega^2u'=0$ remove the cross terms. With the displayed basis order,

$$
AB=ef\,\omega^3+\omega uu'
=ef\,\omega^3-p_1p_2p_3p_4.
\tag{5}
$$

On the $Y$-summand, multiplication by (5) is $ef$ times the Lefschetz isomorphism $\omega^3:Y\to\Lambda^7Y$. On $\langle e,f\rangle$, it is multiplication by the nonzero volume $-p_1p_2p_3p_4$. These output summands are independent, proving (4).

Thus (4) defines a nonempty determinant open in the full pair space $\Lambda^3X\times\Lambda^5X$. The accepted cubic theorem at dimension ten supplies a nonempty open on which

$$
\ker(A:\Lambda^3X\to\Lambda^6X)=\mathbb CA.
\tag{6}
$$

Indeed cubic $H_A^3$ vanishes, and its incoming image is exactly $\mathbb CA$. The pair determinant open intersects the inverse image of that cubic open. Consequently (4) and (6) hold for the same actual pair. The special product witness itself need not satisfy (6).

## A finite set of coefficient opens

All conditions below are in the one irreducible coefficient space

$$
\mathcal P=\Lambda^3X\oplus\Lambda^5X
\oplus\Lambda^7X\oplus\Lambda^9X.
$$

First, the following map has a nonempty injection open:

$$
T_0:\Lambda^3X\oplus X\longrightarrow\Lambda^6X\oplus\Lambda^8X,
\qquad
T_0(\alpha,y)=(\Psi\alpha+\rho y,\rho\alpha).
\tag{7}
$$

Choose $(\Psi,\rho)$ satisfying (4) and (6). If (7) vanishes, left multiplication of its first component by $\Psi$ gives $\Psi\rho y=0$, hence $y=0$. Equation (6) gives $\alpha=c\Psi$. The second component is then $c\rho\Psi=-c\Psi\rho$, so $c=0$. This proves injectivity with the actual exterior sign retained.

The map

$$
T_\sigma(\alpha,y)
=(\Psi\alpha+\rho y,\rho\alpha+\sigma y)
\tag{8}
$$

also has a nonempty injection open, since at $\sigma=0$ it is (7). The open for (8) is taken in the full space $\mathcal P$; the eventual tuple need not keep $\sigma=0$.

Next require injection of

$$
S:\Lambda^2X\oplus\mathbb C\longrightarrow\Lambda^7X,
\qquad S(\alpha,c)=\rho\alpha+\sigma c.
\tag{9}
$$

Generic quintic multiplication on $\Lambda^2X$ is injective by the accepted short theorem, since $10=5+2\cdot2+1$. Its image has dimension $45$, strictly smaller than $\dim\Lambda^7X=120$. Choosing $\sigma$ outside that image gives an actual witness for (9), so its injection open is nonempty.

Finally require

$$
\sigma:X\hookrightarrow\Lambda^8X,
\qquad \tau\ne0,
\tag{10}
$$

and require $\Psi$ to belong to the accepted cubic concentration open on ten variables. The first condition in (10) is again the short theorem, since $10=7+2\cdot1+1$. All the stated conditions are nonempty opens in $\mathcal P$. Their finite intersection is nonempty. Fix one tuple in it. This is a finite intersection independent of $h$, not an infinite simultaneous-choice assertion.

## Every required primitive block

For $h\ge1$, the exact uniform support theorem reduces (3) to the $R_r=\mathbb C[t]/(t^r)$ complexes for $1\le r\le h+1$, with $|t|=2$ and differential

$$
\delta_r=t^h\Psi+t^{h-1}\rho+t^{h-2}\sigma+t^{h-3}\tau
\pmod{t^r}.
\tag{11}
$$

The maximal excluded degree in the length-$r$ block is

$$
a_r=5-h+r-3=r-h+2.
\tag{12}
$$

Thus only four lengths can matter. Coefficients with negative powers in (11) are omitted as in (2).

* For $r=h+1$, one has $a_r=3$ and the source is $\alpha+t y\in\Lambda^3X\oplus tX$. When $h=1$, the two output rows are exactly (7). When $h\ge2$, the top two rows are (8); any additional lower rows are unnecessary for injection.
* For $r=h$, one has $a_r=2$. When $h=1$, $r=1$ and the source is just $\Lambda^2X$, where $\rho$ is injective by (9). When $h\ge2$, the source is $\alpha+t c$, and its top output row is (9). In particular, the scalar $t$-source is retained.
* For $r=h-1\ge1$, one has $a_r=1$ and the source is $X$. Its top output row is multiplication by $\sigma$, injective by (10).
* For $r=h-2\ge1$, one has $a_r=0$ and the source is a scalar. Its top output is the nonzero coefficient $\tau$.

Every remaining length has $a_r<0$ and imposes no lower vanishing. These are all required source components, because no degree at most three can contain $t^2$.

A nonzero kernel in a smaller total degree can be wedged with a suitable auxiliary monomial to give a nonzero kernel in the maximal degree of the same block. Therefore each displayed maximal injection implies all its lower injections. Every tested degree is at most three and strictly below $q\ge5$, so there are no incoming differentials in these blocks. The exact primitive-block criterion and actual exterior duality prove (3).

For $h=0$, formula (2) is the tensor sum $D+\Psi$. The old strong cubic cohomology is supported in $[m,m+1]$, while cubic concentration on $X$ gives support $[4,6]$. Künneth gives $[m+4,m+7]$, which is (3) at $q=3$. Here the cubic degree-three cycle is an incoming boundary; the proof uses cohomology rather than asserting injection in degree three.

## Scope and dependency

The theorem closes all ten-variable primitive blocks uniformly, using actual cubic, quintic, septic, and nonic coefficients. It escapes the single-cubic obstruction by a product isomorphism, without asserting arbitrary independent matrix entries or discarding any boundary. For comparison, a family generated by only two cubics has the cycle given by their product in degree six; at $q\ge7$ this alone obstructs a required lower endpoint above six whenever that product is nonzero. Thus the present finite-coefficient construction is not a claim of unbounded auxiliary closure.

Direct accepted dependencies are:

* `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`, and its full fresh review, SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`: exact uniform cohomology support reduction and all positive primitive string types.
* `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md`, SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its full review `exterior-product-density-compressed-independent-review.md`, SHA-256 `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b`: the two stated strict short-range injections.
* `input/upstream/output/cubic-concentration-all-dimensions.tex`, SHA-256 `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c`, Theorem 1: the accepted cubic concentration open at dimension ten. The complete transcription review is `input/upstream/work/cubic-all-dimensions-tex-transcription-independent-review.md`; its companion final acceptance is `input/upstream/work/tensor-square-counterexample/cubic-final-transcription-quantifier-review.md`, SHA-256 `1315d60312901409c4d37831bf786906f94f661a45f71a627b5a946c1c0ad03c`. Those reviews bind the pre-editorial TeX hash `56e56e6e9c2af8842cb6e81a9cc21c51f1afe45686e305774d2a7afce35ba2eb`; the frozen current TeX incorporates the specified status, seed-order, and kernel-notation corrections. Its finite certificates are accepted premises, not newly replayed certificates here.

All directly named proof and review texts were read. A fresh uninvolved whole-source audit must bind this theorem before promotion. No specific new finite dimension is promoted by this source alone, and no unrestricted all-dimensional higher-odd-order RC conclusion is asserted.
