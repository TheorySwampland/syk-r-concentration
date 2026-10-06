# Pfaffian review

Date: 2026-10-06. Reviewer: Lacia (`pfaffian_review`), with an independent primary-source invariant audit delegated to `invariant_audit`. The reviewer read `ENTRY.md`, the input guide, and the fixed conjecture in full. This review concerns the canonical tensor at $N=3q$, the scalar/vector construction, and the two retained finite certificates. It is not an audit of the upstream all-dimensional results.

## Verdict

The quintic and septic certificates pass an independent exact replay, including every color-exhaustion condition, the restriction to the retained principal minor, all entry and Pfaffian signs, and the distinct-color tail claims. They prove generic rank $3002$ for $(N,q)=(15,5)$ and generic rank $116278$ for $(N,q)=(21,7)$. Consequently they prove generic endpoint multiplicities $h^5=0$ and $h^7=1$, respectively.

The scalar normalization, even-dimensional vector covariant, its annihilator and divergence identities, its generic nonvanishing equivalence, and both relative characters are correct. The vector equivalence is a polynomial/generic assertion; the note correctly excludes a pointwise equivalence between $F(c)\ne0$ and corank $2$.

The invariant-degree statement has a separate primary-source review in [Pfaffian invariant review](pfaffian-invariant-review.md). Its conclusion concerns the degrees available in the invariant ring and gives no nonvanishing theorem for the particular canonical scalar.

No mathematical correction to the reviewed finite certificate or covariant argument is required. Neither result proves uniform nonvanishing, a uniform endpoint bound, or full `conj:RC`.

## Artifact binding

Every digest below is SHA-256. The audit applies to these exact bytes.

| Artifact | Digest |
| --- | --- |
| [Critical Pfaffian route](critical-pfaffian.md) | `75f9dfea2622d003bfaa5dacb8892737e9d5aaa22420779fcef0677cadd282d0` |
| [Critical Pfaffian invariant](critical-pfaffian-invariant.md) | `b20f6e09ba04234ae87bf71fe4a5291fc3b14d18046646972f97a491f5d1432a` |
| [Quintic certificate](critical-pfaffian-color-certificate.json) | `d64b3e77702f4efdce87c0deeefd7867b9ee3afec5bf45a7bb59b86dcb6da80a` |
| [Septic certificate](critical-pfaffian-septic-certificate.json) | `035830626e23580a00312a1b47ca6fec956a7f630afb8ae7d9c40dcce8aeab85` |
| [Author replay](critical-pfaffian-color-certificate.py) | `c81c8c94144ca154b546ebaecfcedd3550b445586d40acb45fd5dc1932162b57` |
| [Independent replay](pfaffian-review-replay.py) | `1e4a5d9d1d01a86ea482ac59c4b358bdd703e3e57005abc7d788bf7cc7f921d0` |
| [Independent replay output](pfaffian-review-replay.json) | `554b4ebd64840998f318dc1ec5d4717e6f58a64c51f80a6de6701f50900787de` |
| [Independent invariant review](pfaffian-invariant-review.md) | `0897373565b5e3637d5bed1b74d6c88ad94671e7ecaa797318c7273cc55e1599` |

## Exterior normalization

Write $V=\mathbb C^{3q}$ and $W=\Lambda^qV$ with odd $q$, and let $e_I$ be the increasing-support exterior basis in lexicographic support order. The alternating trilinear form is

$$
\tau(x,y,z)=[x\wedge y\wedge z]_{\mathrm{top}},
\qquad A_c(x,y)=\tau(c,x,y).
$$

Thus, if $I,J$ are disjoint $q$-subsets, the entry $A_c(e_I,e_J)$ is $\operatorname{sgn}(K,I,J)c_K$, where $K$ is their complement; if they overlap, the entry vanishes. The ordered words $(K,I,J)$ and $(I,J,K)$ have equal signs because moving a block of size $q$ past two such blocks introduces $(-1)^{2q^2}=1$. There are no additional factorial factors in these entries. The normalization $A^r/r!$ produces the usual Pfaffian on a $2r$-element principal index set, with each perfect matching counted once.

The condition $A_c(x,y)=0$ for all $y$ is equivalent to $c\wedge x=0$, by the perfect pairing between $\Lambda^{2q}V$ and $\Lambda^qV$. Therefore $\operatorname{rad}A_c=\operatorname{Ann}^q(c)$. For $c\ne0$, the incoming image in degree $q$ is the line $\mathbb Cc$, and

$$
h_c^q=\operatorname{corank}A_c-1.
$$

## Unique monomial

Let $S_0$ be the full set of $q$-subsets. At stage $i$, the certificate selects a new color $K_i$, takes every edge of that color with both endpoints in $S_{i-1}$, and removes those endpoints to obtain $S_i$. Such edges automatically form a matching: an endpoint $I$ and color $K_i$ determine the opposite endpoint uniquely as the complement of $I\cup K_i$. Let $a_i$ be the resulting edge count, $O$ the final omitted vertex set, and $T=S_0\setminus O$.

The possible concern is that full-graph exhaustion might give an incorrect multiplicity for the smaller principal minor on $T$. It does not here. Every selected endpoint belongs to $T$, and the independent replay checks that at every stage no available edge of the selected color touches $O$. Thus the full residual graph and the residual graph restricted to $T$ have exactly the same $a_i$ edges of color $K_i$.

Consider any perfect matching of $T$ contributing the monomial $\prod_i c_{K_i}^{a_i}$. Distinct colors are distinct coordinate variables, so it must use exactly $a_i$ edges of each color and no other colors. There are exactly $a_1$ possible edges of the first color in $T$; therefore all are forced. Delete their endpoints. Inductively, after the forced edges of preceding colors have been deleted, exactly $a_i$ edges of color $K_i$ remain, so every one is forced. This proves uniqueness of the matching for that monomial. Its coefficient is the product of its entry signs and its Pfaffian permutation sign, hence exactly $+1$ or $-1$.

The independent replay reads only the JSON certificate data. It scans active vertices and identifies the unique possible opposite endpoint by bitwise complementation, rather than importing or invoking the author's enumeration. It computes entry signs from inversions in the concatenated support words $(K,I,J)$ and computes the Pfaffian matching sign by merge-sort inversion parity on the flattened oriented pairs. It does not use the author's Fenwick implementation or a matrix-rank calculation.

The command

```sh
uv run research/syk-r-charge-concentration/msg/pfaffian-review-replay.py
```

completed successfully. The retained output gives:

| Quantity | $q=5$ | $q=7$ |
| --- | ---: | ---: |
| Matrix dimension | $3003$ | $116280$ |
| Principal minor size | $3002$ | $116278$ |
| Selected matching edge count | $1501$ | $58139$ |
| Distinct selected color count | $95$ | $1065$ |
| Omitted vertex count | $1$ | $2$ |
| Available selected-color edge incident to an omitted vertex, over all stages | $0$ | $0$ |
| Pfaffian permutation sign | $+1$ | $+1$ |
| Exterior entry sign product | $-1$ | $+1$ |
| Unique monomial coefficient | $-1$ | $+1$ |

The omitted support masks are $\{2408\}$ for $q=5$ and $\{151694,738369\}$ for $q=7$. Their exponents in the certified monomials are, respectively, $126$ and $(0,1716)$. This is consistent with the necessary root-ideal restrictions: an odd-dimensional cofactor is divisible by the omitted coordinate; an even-dimensional submaximal cofactor lies in the ideal generated by its two omitted coordinates. These restrictions have not been bypassed by the certificate.

## Tail

The independent replay also enumerates every edge of each full residual graph at the stated prefix boundary, including colors absent from the retained sequence. It verifies that each residual color occurs exactly once, no already-exhausted color reappears, and the connected component sizes are as follows.

| Quantity | $q=5$ | $q=7$ |
| --- | ---: | ---: |
| Prefix color count | $60$ | $826$ |
| Residual vertex count | $71$ | $480$ |
| Residual edge count | $196$ | $3074$ |
| Residual connected component size | $1,70$ | $1,479$ |
| Tail matching size | $35$ | $239$ |

A matching in a graph whose edge colors are distinct can be appended to the exhaustion sequence: its selected edge remains present because its endpoints are disjoint from those of the earlier selected edges, and no other edge shares its color. The certified tails attain $\sum_D\lfloor |D|/2\rfloor$ over connected components $D$, proving maximality for each fixed prefix without relying on the search implementation or any blossom optimality assertion.

The old greedy omission counts and the claimed random-search trial history are provenance statements. They were not regenerated; none is needed for the proof.

## Generic rank

A nonzero principal Pfaffian gives a nonzero determinant equal to its square, so each displayed minor has the stated full size on a nonempty Zariski-open subset of the full coefficient space. At $q=5$, skew parity bounds the rank by $3002$, so the certified rank is generically exact. At $q=7$, the nonzero universal kernel vector $c$ and even matrix dimension force corank at least $2$ whenever $c\ne0$. The zero parameter cannot violate the same rank upper bound. Hence the certified rank $116278$ is also generically exact. The cohomology formula above yields $h^5=0$ and $h^7=1$.

These are statements about generic complex forms, proved by integer coefficients of explicit symbolic minors. They require no inference from finite-field or floating-point experiments.

## Scalar

Let $E$ be the Euler vector field on the affine space $W$. Since $A=\iota_E\tau$ and $\tau$ is a constant $3$-form, Cartan's formula gives $dA=\mathcal L_E\tau=3\tau$. In particular the factor $3$ in the note is correct.

When $M=2m+1$, define $G\Omega=\tau\wedge A^{m-1}/(m-1)!$. Since $\iota_cA_c=0$,

$$
G(c)\iota_c\Omega=\frac{A_c^m}{(m-1)!}.
$$

Comparing with $\iota_P\Omega=A_c^m/m!$ proves $P=(G/m)c$ with the contraction convention stated in the note. Thus $\Psi=G/m$, of degree $m-1=(M-3)/2$, with no missing sign or factor. At nonzero $c$, $\Psi(c)\ne0$ is equivalent to corank $1$. The quintic certificate therefore proves $\Psi\not\equiv0$ in that case.

## Covariant

For $M=2m$, the definitions

$$
\iota_F\Omega=\frac{\tau\wedge A^{m-2}}{(m-2)!},
\qquad
\iota_B\Omega=\frac{A^{m-1}}{(m-1)!}
$$

give $\deg F=m-2$ and signed submaximal Pfaffian coordinates for $B$. Applying $\iota_c$, using $\iota_{u\wedge v}=\iota_v\iota_u$, proves the precise identity

$$
F\wedge c=(m-1)B.
$$

For completeness, the annihilator identity can be established without invoking a skew-adjugate formula. At each parameter, put $A_c$ in a Darboux basis. If its rank is at most $M-4$, then $B(c)=0$. If its rank is $M-2$, then $B(c)$ spans the exterior square of the two-dimensional radical. In both cases contraction of $B(c)$ by every row of $A_c$ vanishes. Substituting $B=(F\wedge c)/(m-1)$ and $A_cc=0$ gives $(A_c(x,F))c=0$ for every $x$. For nonzero $c$ this proves $A_cF=0$, and the polynomial identity extends to $c=0$.

For $m\ge3$, differentiating the definition of $F$ gives

$$
d\iota_F\Omega=-\frac{3\tau\wedge\tau\wedge A^{m-3}}{(m-3)!}=0,
$$

because an odd form wedges with itself to zero in characteristic zero. Hence $\operatorname{div}F=0$. For $m=2$, $F$ is constant and the same conclusion holds directly.

If $B\equiv0$, then $F\wedge c=0$ as a polynomial identity. For two distinct coordinate functions $c_i,c_j$, the identity $F_ic_j=F_jc_i$ and their coprimality imply $c_i\mid F_i$. Cancellation in the polynomial domain then gives one polynomial $f$ with $F=fc$. Homogeneity gives $\deg f=m-3$ whenever $f\ne0$. Euler's identity yields

$$
0=\operatorname{div}(fc)=(M+m-3)f=3(m-1)f,
$$

so $f=0$. The constant case $m=2$ also forces $F=0$. Together with the displayed wedge identity, this proves

$$
F\not\equiv0\iff B\not\equiv0\iff
\text{generic corank of }A_c\text{ is }2.
$$

This is not a pointwise equivalence involving $F(c)\ne0$ alone. With $M=6$, $\Omega=e^{123456}$, $\tau=e^{123}+e^{456}$, and $c=e_1$, one computes $A_c=e^{23}$, $F(c)=e_1$, and $B(c)=0$, exactly as claimed in the note. The septic certificate supplies $B\not\equiv0$, and therefore $F\not\equiv0$, for its canonical exterior tensor.

## Character

For $R=\Lambda^qg$ and $\delta=\det g$, the exterior-volume construction gives

$$
R^*\tau=\delta\tau,
\qquad R^*A_{Rc}=\delta A_c,
\qquad \det R=\delta^{\binom{3q-1}{q-1}}=\delta^{M/3}.
$$

Pullback of the odd-dimensional scalar expression therefore gives $\Psi(Rc)=\delta^{m-M/3}\Psi(c)=\delta^{(M-3)/6}\Psi(c)$. For the even-dimensional form, pullback of the contraction satisfies

$$
R^*(\iota_{F(Rc)}\Omega)=\det R\,\iota_{R^{-1}F(Rc)}\Omega,
$$

whereas pullback of its defining numerator multiplies it by $\delta^{m-1}$. Hence $F(Rc)=\delta^{(M-6)/6}RF(c)$, as stated. Since $M$ is divisible by $3$, the relevant exponents are integers in the respective odd/even branches. The witness restriction for $\Psi$ follows immediately from this character and its homogeneous degree.

## Scope

At $N=3q$, degree $q$ lies at the lower closed-window endpoint and in the zero-index residue. The finite results strengthen endpoint information, but they are not new proofs of the full nonzero-index profile at arbitrary dimensions. A proof that the special canonical $\Psi$ or $F$ is nonzero uniformly is still absent. A proof that a suitable exhaustion prefix admits a sufficiently large tail uniformly is also absent. The reviewed note states these limitations correctly.
