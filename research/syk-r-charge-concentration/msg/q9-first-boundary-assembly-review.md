# q9 first-boundary assembly review

Date: 2026-10-06. Independent review by Lacia's invariant-audit agent. The unit entry, input guide, and fixed conjecture were read in full earlier in this assignment. This review reads the accepted rank-refinement source and its accepted review in full, then checks only the new assembly and its dependency conditions. The complete candidate [q9-first-boundary.md](q9-first-boundary.md), SHA-256 `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052`, was subsequently read and its assembly agrees with this review. The review does not repeat the accepted coefficient-rank proof or independently replay the new certificate.

## Verdict

**The assembly passes.** The following implication has no remaining assembly gap:

$$
h^9_{\mathrm{gen}}(27,9)\leq2
\quad\Longrightarrow\quad
\mathrm{GCW}_{28,9},\ \mathrm{RC}_{28,9},
\ \mathrm{GCW}_{29,9},\ \mathrm{RC}_{29,9}.
$$

The certificate-to-bound implication is a separate review obligation. Conditional on accepting that implication, the conclusions above are unconditional fixed-parameter results. Neither the full conjecture nor any dimension $N\geq30$ follows from this assembly alone.

## Short dependency chain

The essential accepted inputs are:

* [Uniform injection](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), Sections 3–4: a generic $q$-form multiplies $\Lambda^p$ injectively when $p\geq1$, $q\geq p+1$, and $N\geq q+2p+1$; $p=0$ follows from nonzero form. Its full source and both accepted reviews were read.
* [Principal-image rank refinement](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-refinement.md), Sections 4–5, with its [accepted review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-algebraic-review.md): for odd $q\geq3$ and $N\geq3q$, $k_{N+1}\leq\max(1,k_N-q)$, where $k_N$ is the generic dimension of $\operatorname{Ann}^q$. The hypotheses require injection in degree $q-1$ for the one chosen base form and its generic line quotients.
* [Actual cone](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-cone-product-criterion.md), Section 2, and the fixed conjecture's duality and spectator arguments: cone exactness transfers lower vanishing, top pairing gives upper vanishing, and one unused coordinate gives the next odd dimension.

Thus, numerically, $h^9_{\mathrm{gen}}(27,9)\leq2$ means $k_{27}\leq3$, and

$$
k_{28}\leq\max(1,3-9)=1.
$$

The boundary line always gives $k_{28}\geq1$, so $h^9_{\mathrm{gen}}(28,9)=0$. The following details show that this numerical invocation produces witnesses for every GCW requirement together.

## Base-form open intersection

Put $W=\mathbb C^{27}$ and $M=\binom{27}{9}=4686825$. A certified nonzero $(M-3)$-order minor of the degree-nine multiplication matrix would give a nonempty rank-open set

$$
U_{\mathrm{rank}}=
\{B\in\Lambda^9W:\operatorname{rank}(B:\Lambda^9W\to\Lambda^{18}W)\geq M-3\}.
$$

On this set $B\ne0$, $\dim\operatorname{Ann}^9(B)\leq3$, and division by the incoming boundary line $\mathbb CB$ gives $h_B^9\leq2$. This is the sole new certificate-dependent input.

The candidate's direct shadow argument supplies the lower gap on this same rank-open set. If a nonzero $p$-form $\alpha$ with $p<9$ satisfied $B\alpha=0$, then $\alpha\Lambda^{9-p}W\subset\operatorname{Ann}^9(B)$. Choose a nonzero coefficient of $\alpha$ supported on a $p$-set $S$. Restrict the source monomials to $S^c$ and project output to monomials containing $S$. The resulting block is that coefficient times an invertible diagonal sign matrix: the source contributes no element of $S$, so the coefficient must supply all of $S$, leaving no other contributing coefficient. Therefore

$$
\dim(\alpha\Lambda^{9-p}W)\geq\binom{27-p}{9-p}
=\binom{18+t}{t}\geq19,\qquad t=9-p\geq1.
$$

This contradicts $\dim\operatorname{Ann}^9(B)\leq3$. Thus every $B$ in the certificate's rank-open set has $H_B^p=0$ for $0\leq p\leq8$, including injection in degree eight. The density theorem would also give all these injections since $27\geq9+2p+1$ for $p\leq8$, but it is unnecessary for this part of the shortest chain.

Fix one line $L\subset W$. On the 26-dimensional quotient, the same theorem applies at $(N,q,p)=(26,9,8)$, with equality $26=9+2\cdot8+1$. The quotient map

$$
\Lambda^9W\longrightarrow\Lambda^9(W/L)
$$

is surjective, so the inverse image $U_L$ of this quotient-injection open is nonempty and open. The finite intersection

$$
U_{\mathrm{rank}}\cap U_L
$$

is nonempty because the full coefficient space $\Lambda^9W$ is irreducible. Choose $B$ there. For this fixed $B$, quotient injection in degree eight holds on a nonempty open set of lines: the rank condition is open on the universal quotient bundle, and it holds at $L$. These are precisely the rank-refinement hypotheses at $N=27=3q$.

This step does not claim that the sparse form associated with the certificate itself has all these properties. Its rank-open set is what can be intersected with the independently established opens.

## Cone witness in dimension 28

Let $U=H_B^9$, of dimension $h\leq2$, and let $A\in\Lambda^8W$. The accepted refinement gives coefficient-action rank at least nine for every nonzero $[\alpha]\in U$:

$$
\operatorname{rank}\bigl(
\Lambda^8W\longrightarrow H_B^{17},\quad
A\longmapsto[A\alpha]
\bigr)\geq9.
$$

This bound is uniform over the projective space $\mathbb P(U)$ for the one fixed admissible $B$. If $h>0$, the incidence of pairs $(A,[\alpha])$ with $[A\alpha]=0$ has dimension at most

$$
\dim\Lambda^8W+(h-1)-9<\dim\Lambda^8W.
$$

Projection from its projective $[\alpha]$ factor has proper closed image. Choose $A$ outside that image, so $A:H_B^9\to H_B^{17}$ is injective. If $h=0$, any $A$ works. This is an existential coefficient witness supplied by the accepted incidence theorem; no explicit numerical $A$ is asserted.

Now set $C=B+z\wedge A$ on $W\oplus\mathbb Cz$. The actual cone exact sequence is

$$
H_B^{p-9}\xrightarrow{A}H_B^{p-1}
\longrightarrow H_C^p
\longrightarrow H_B^p\xrightarrow{A}H_B^{p+8}.
$$

For $0\leq p\leq8$, both adjacent old groups vanish, so $H_C^p=0$. For $p=9$, $H_B^8=0$ gives

$$
H_C^9\simeq\ker(A:H_B^9\to H_B^{17})=0.
$$

Exterior duality on 28 variables gives $H_C^p=0$ for $19\leq p\leq28$. Thus this one form has support only in degrees $10,\ldots,18$, precisely the integer points of the closed interval $[(28-9)/2,(28+9)/2]$. It is a GCW witness.

For a fixed degree, $h_C^p=\binom{28}{p}-r_{p-9}(C)-r_p(C)$ is upper semicontinuous, so the vanishing locus is open. Finitely many such loci contain this witness; their intersection is a nonempty dense open in the full space $\Lambda^9\mathbb C^{28}$. This establishes generic GCW at dimension 28, rather than merely a structured-family statement.

## Spectator witness in dimension 29

Regard that same $C$ as a form $\widetilde C$ on $(W\oplus\mathbb Cz)\oplus\mathbb Cy$ with no $y$ term. The literal tensor decomposition gives

$$
H_{\widetilde C}^p\simeq H_C^p\oplus y\wedge H_C^{p-1}.
$$

Its support is contained in $\{10,\ldots,19\}$, the integer points of $[(29-9)/2,(29+9)/2]=[10,19]$. This is a GCW witness on 29 variables. The same finite rank-open argument extends it to a nonempty dense open of the full coefficient space there. No second endpoint estimate is needed.

GCW implies the fixed RC statement by the exact index lemma and Euler characteristic, as proved in the baseline. At $N=28$ every residue has nonzero index. At $N=29$ the omitted zero-index residue is $a\equiv10\equiv1\pmod9$, with allowed endpoints $10$ and $19$; their multiplicities are not constrained by RC and are not determined by this assembly.

## Snapshot

The source and review hashes were checked directly during this review. The certificate is identified for the separate certificate audit; its content was not replayed here.

| File, relative to the unit | SHA-256 |
| --- | --- |
| `msg/q9-first-boundary.md` | `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` |
| `msg/critical-pfaffian-q9-certificate.json` | `c8c8c4a3e2440d7ddc8be58efb601329955246e0f3bdd1114090e56d468d8868` |
| `input/upstream/work/principal-image-rank-q-refinement.md` | `280edfc859a159485b94388af5ecacfd4ff4bcca9bef12d09e60b97198fa3ddc` |
| `input/upstream/work/principal-image-rank-q-algebraic-review.md` | `914dc5cc4df2c570c99d18806715087d6bbce844444b7b2629cee0044a8fcdd7` |
| `input/upstream/work/partial-factor-rigidity-and-quantitative-kernel-descent.md` | `50fec6e16078c902543b96122e124e1c2f25d2a213188b6439fe7678d85ef7bb` |
| `input/upstream/work/partial-factor-rigidity-quantitative-descent-generator-gap-review.md` | `eca839f450ed64eee190069edac31ac2965640d48c783a48f9e95fbf21aed2b2` |
| `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md` | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| `input/upstream/work/exterior-product-density-generator-gap-review.md` | `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be` |
| `input/upstream/work/exterior-product-density-compressed-independent-review.md` | `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b` |
| `input/upstream/work/first-boundary-cone-product-criterion.md` | `f0d56d22f667a864c91ff23ddce96ded13ce6dd822d10ded44151b394d48d435` |
| `input/upstream/work/first-boundary-cone-generator-gap-independent-review.md` | `3b90efdcea3e216deafa5b593811c3c9c399c580773c3975db764a46d9d237e3` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The fixed conjecture hash was checked at the start of the preceding invariant audit and that input has not been edited. The full partial-factor source and accepted review, and the full cone source and accepted review, were also read to confirm the origin of the open-intersection and exact-sequence steps.
