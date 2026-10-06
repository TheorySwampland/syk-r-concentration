# Uniform Casimir analysis review

Date: 2026-10-06. Reviewer: Lacia (`critical_pfaffian`). Verdict: **PASS** for the complete [uniform analysis](casimir-uniform-analysis.md), including its pair-spin interpretation, coefficient formulas, invariant projection identity, invariant-space dimension and spanning statement, adjacent Laughlin comparison, and stated scope.

No source correction is required. This review does not compute a multiplication matrix or replay the large nonic determinant. The already reviewed nonic seed remains an imported premise for the generic-success claim on its pencil.

## Frozen source

| Artifact | SHA-256 |
| --- | --- |
| [Uniform analysis](casimir-uniform-analysis.md) | `e0df0f13774bf35b8c2d4b856547e11c9366f7444ba12979c8ac53fad7ac9038` |
| [Small coefficient script](casimir-uniform-coefficient-check.py) | `d71ee962e2cc2e6bdfeae992f6dd159c8d725871aea6770a85343f0e60974c76` |
| [Retained coefficient output](casimir-uniform-coefficient-check.json) | `d035fd2d89bee12603a2658086692caef6f65ca3261cd5bd31b7e6622a4a4f23` |

All three artifacts were read completely. An uninvolved component checker independently audited the top-summand formula and performed only small rational exterior calculations. The review below covers the entire source, including the other sections and the accepted-premise boundaries. The frozen files were left unchanged. In particular, the small script's `main` function writes its neighboring JSON and was not invoked against the frozen path; its functions were imported for comparison without running that writer.

## Casimir normalization

Write $g_i=(-1)^i/\binom ni$. The identities

$$
a g_{a-1}=-(n-a+1)g_a,
\qquad
(n-a)g_{a+1}=-(a+1)g_a
$$

give exactly the source's coefficients for $\Omega_e$ and $\Omega_f$. The Cartan coefficient is $(n-2a)g_a$. Their indicated pair sums follow from the invariant metric's antidiagonal support. The three-pairing expansion of $\Omega_h^2+4\Omega_e\Omega_f$ has the stated signs $+,-,+$, factor two in the square, and both orders in the mixed product.

Equivariance of $a\mapsto\Omega_a$ identifies its nonzero image with the adjoint summand $V_2\subset\Lambda^2V_n^*$. In the multiplicity-free decomposition

$$
\Lambda^2V_n^*=V_{2n-2}\oplus V_{2n-6}\oplus\cdots\oplus V_2,
$$

this is the lowest summand. The symmetric tensor $h^2+4ef$ is invariant: applying $e$ gives $-4eh+4eh=0$, and lowering gives the analogous cancellation. Thus its wedge image is precisely the source's $\Psi_n$. The convention $\Phi_n=\Psi_n/2$ agrees with the separate spectrum source. At $n=4$ the wedge image is zero; the stated interpretation does not claim otherwise.

## Reynolds identity

The source's algebra map from $\operatorname{Sym}(\mathfrak{sl}_2)$ to the even exterior algebra is equivariant because degree-two forms commute. Therefore it commutes with the characteristic-zero projection onto trivial summands.

On commuting variables $h,e,f$, put $C=h^2+4ef$ and $\Delta=\partial_h^2+\partial_e\partial_f$. Direct commutator checks with the adjoint derivations show that $\Delta$ is invariant. Direct differentiation gives

$$
\Delta(C^j)=2j(2j+1)C^{j-1},
$$

and hence

$$
\Delta^k(C^k)=(2k+1)!,\qquad
\Delta^k(h^{2k})=(2k)!.
$$

The invariant line in degree $2k$ is unique, either by the stated weight difference or the elementary harmonic decomposition of the three-dimensional adjoint module. An invariant functional vanishes on every nontrivial irreducible constituent, so the ratio of these two values proves

$$
\mathcal R(h^{2k})=\frac{C^k}{2k+1}.
$$

Applying the equivariant algebra map gives the source's identity

$$
\Psi_n^k=(2k+1)\mathcal R(\Omega_h^{2k}).
$$

It also holds at $k=0$ and when the exterior degree forces both sides to vanish. No positivity, nondegeneracy, or rank statement follows from this identity alone, and the source does not claim one.

## Highest pair-spin projection

The dual action is

$$
e\epsilon_i=-(i+1)\epsilon_{i+1},\qquad
f\epsilon_i=-(n-i+1)\epsilon_{i-1}.
$$

Consequently $w_0=\epsilon_{n-1}\epsilon_n$ is a highest-weight vector of weight $L=2n-2$. In the normalized basis $w_j=f^jw_0/[L(L-1)\cdots(L-j+1)]$, the raising and lowering constants are exactly $j$ and $L-j$.

For an independent coefficient derivation, the coefficient of $\epsilon_a$ in $\exp(tf)\epsilon_{n-1}$ is $(n-a)(-t)^{n-1-a}$, while the coefficient of $\epsilon_b$ in $\exp(tf)\epsilon_n$ is $(-t)^{n-b}$. Antisymmetrizing their product gives $(b-a)(-t)^{2n-1-a-b}$. Dividing the coefficient of $t^j$ by $\binom Lj$ proves formula (4), including its sign. Since $L$ is even, it gives $w_L=\epsilon_0\epsilon_1$ with positive sign.

The invariant form normalized by $\langle w_0,w_L\rangle=1$ has antidiagonal coefficients $(-1)^j/\binom Lj$. Its inverse tensor is therefore

$$
\mathcal C_L=\sum_{j=0}^L(-1)^j\binom Lj\,w_j\otimes w_{L-j}.
$$

Contraction with the form takes $w_L\otimes w_0$ to one and $\mathcal C_L$ to $L+1$. Since the invariant line in $W_L\otimes W_L$ is unique, the invariant projection is $\mathcal C_L/(L+1)$. Equivariant wedge multiplication now proves formula (5). Its input is exactly $\eta_n=w_Lw_0$, with no reordering sign because the factors have degree two. This proves the claimed highest-summand interpretation with its full normalization.

Inserting formula (4) into (5), the contribution associated with a pair $(a,b)$ has

$$
j=2n-1-a-b,
\qquad
(-1)^j=(-1)^{a+b+1},
\qquad
\binom Lj=\binom{2n-2}{a+b-1}.
$$

The complementary pair supplies the other difference factor. Collecting the three pairings yields formula (6). The overall factor two is correct even when $j=n-1$: the two distinct disjoint monomials in $w_{n-1}^2$ occur in both orders, with equal sign. The binomial denominators are defined for every distinct pair in the prescribed range.

The component check independently constructed the entire lowering basis and its wedge tensor at $n=4,6,12$. Every basis coefficient and every four-form coefficient agreed with the closed formula and with the finite projector. The respective nonzero correction counts were $0,5,43$. The isolated coefficients at $n=12,14,20$ are exactly

$$
\frac1{24871},\qquad
\frac{20}{869193},\qquad
\frac{184369}{53089541505}.
$$

The associated Casimir coefficients vanish because none of their three pairings has sums $(n,n)$ or $(n-1,n+1)$. Since $\Psi_n$ is nonzero at these values of $n$, these entries establish the claimed independence of the top and bottom wedge images.

## Full invariant space

Every irreducible summand of $\Lambda^2V_n^*$ has even highest weight, hence a symmetric invariant form. Multiplicity-freeness rules out mixed invariant tensors between distinct summands. Therefore the quadratic tensor from each summand accounts for every invariant in $\operatorname{Sym}^2(\Lambda^2V_n^*)$.

The wedge map from that symmetric square onto $\Lambda^4V_n^*$ is surjective: an exterior basis four-form is the product of two basis two-forms. Complete reducibility makes taking invariants exact. Its invariant restriction is therefore surjective as well. This proves spanning by the pair-spin tensors; it does not claim that their wedge images are independent.

The staircase subtraction on increasing four-indices gives the character identity

$$
\Lambda^4V_n\simeq\operatorname{Sym}^4V_{n-3}.
$$

Hermite reciprocity gives $\operatorname{Sym}^4V_{n-3}\simeq\operatorname{Sym}^{n-3}V_4$ in characteristic zero. This use is also consistent with the explicit exterior-power version in Raicu–Sam, [*Hermite reciprocity and Schwarzenberger bundles*, Theorem 2.1](https://arxiv.org/html/2106.04495#S2). The source correctly uses these as character identities without choosing a preferred isomorphism.

The constant-term calculation for $V_4$ is correct. After replacing the two negative powers of $z$, its contour integrand is exactly the rational expression displayed in the source. The residue at $z=t$ is

$$
-\frac{t}{(1-t)(1-t^2)(1-t^3)}.
$$

Writing $t=s^2$, the residues at $s$ and $-s$ are respectively

$$
\frac1{2(1-t)(1-t^2)(1-s^3)},\qquad
\frac1{2(1-t)(1-t^2)(1+s^3)}.
$$

Their sum is $1/[(1-t)(1-t^2)(1-t^3)]$. Adding the first residue gives $1/[(1-t^2)(1-t^3)]$, as claimed. Thus the invariant multiplicity in degree $n-3$ counts $2a+3b=n-3$. For even $n\ge6$, $b=2c+1$ reduces this to $a+3c=(n-6)/2$, with $\lfloor n/6\rfloor$ nonnegative solutions. At $n=4$ there are none.

An independent small weight count supplied the following check; it is supplementary to the uniform proof.

| $n$ | Weight-zero multiplicity in $\Lambda^4V_n$ | Weight-two multiplicity | Invariant dimension |
| ---: | ---: | ---: | ---: |
| $4$ | $1$ | $1$ | $0$ |
| $6$ | $5$ | $4$ | $1$ |
| $8$ | $12$ | $11$ | $1$ |
| $10$ | $24$ | $23$ | $1$ |
| $12$ | $43$ | $41$ | $2$ |
| $14$ | $69$ | $67$ | $2$ |
| $20$ | $207$ | $204$ | $3$ |
| $26$ | $462$ | $458$ | $4$ |

It follows that the stated dimensions at $N=6k+1$ and $N=6k+3$ are both $k$. The two independent directions fill the space at $N=15$ and span only a plane at $N=21$, precisely as stated.

## Adjacent comparison and artifact

Volume duality uses the sign of the ordered concatenation of the selected support and its complement. This agrees with the script's `sign(indices, complement)`. There is no additional factorial in the chosen exterior basis. The ordinary alternant identification sends an increasing exterior monomial to the corresponding determinant, so its coefficient is the coefficient of the increasing exponent tuple in the alternating polynomial. This is the normalization used for $\Delta_{p+1}^3$.

For even $n$, the invariant trilinear tensor on $V_n$ is unique because $V_n$ occurs once in $V_n\otimes V_n$. Transposition acts on that constituent by $(-1)^{n/2}$. Hence it is alternating exactly for $n\equiv2\pmod4$. At $n=6$, the source's nonzero coefficient comparison consequently proves $C_{\mathrm{Cas}}=(4/15)D$.

At $n=12$, the two displayed Casimir coefficients are reproduced exactly:

$$
\frac{92}{1617165},\qquad
-\frac4{179685}=-\frac{36}{1617165}.
$$

Their Laughlin coefficients are one and minus three. These two Laughlin values can also be read without expanding the full polynomial: the exponent tuple $(0,3,6,9,12)$ forces the leading choice in every Vandermonde factor; the tuple $(0,3,7,8,12)$ changes only the central pair after the outside exponents force their choices, contributing the coefficient $-3$ of $(z_4-z_3)^3$. The two ratios are $92/1617165$ and $12/1617165$, so proportionality fails.

All six rows of the retained JSON were reproduced with an independent exterior multiplication routine. The author script's ordered replacement rule in its Lie action is valid: a one-step change cannot pass another index without creating a repeated index, which is discarded. Its projector loop reaches $j=2n-6$, the maximum possible raise from weight zero in $\Lambda^4V_n^*$, so the truncation is complete. Its Laughlin routine expands each factor with the correct sign and binomial coefficient; pruning a partial exponent above the target is safe because subsequent exponents only increase.

These checks establish the actual nonproportionality assertion. They establish neither nonsingularity nor degeneracy of the two compared forms, and the source keeps that distinction explicit.

## Imported result and scope

The following sources and reviews were read without rerunning their computations.

| Artifact | SHA-256 |
| --- | --- |
| [Spectrum calculation](casimir-spectrum-obstruction.md) | `f9f33938bd9f4785e4ce23763993188cc86eaeb6ceaf10c47b0cbb2f2e1f920d` |
| [Projector review](uniform-seed-projector-review.md) | `50cf4c6fce912aa60d399acd91ca081841827c20a51044b12b87e94536adf640` |
| [Dimension-fifteen obstruction](septic-sl2-invariant-obstruction.md) | `95269a81b849e119e15a675d144faa99e5a72dbb2edc1c85c016347ccad0b6a3` |
| [Obstruction review](septic-sl2-invariant-review.md) | `b0397ac400f034e35f35a26eca81afd3b35fdbe104367dbca683d0231e911b78` |
| [Nonic seed proof](casimir-strong-nonic-seed.md) | `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba` |
| [Independent nonic seed review](nonic-casimir-review.md) | `1b56dc19658ff36a7c4316994c6330d235caeb0bb01f839f2a799389d7563c50` |

The dimension-fifteen argument excludes every invariant septic in the specified principal representation: the common invariant cubic has product zero in an invariant-free degree, and wedging it with $V_{14}$ gives an injective equivariant copy of $V_{14}$ in the degree-four kernel. Volume duality extends the obstruction to every invariant eight-form, including every square in the full two-dimensional invariant four-form space. This is correctly stronger than failure of one pencil member.

The invariant cubic is absent at $n=20$, but this only removes that particular obstruction. The nonic seed review independently accepted the actual rational form $(\Psi_{20}+T_{20})^3$ and its nonzero modular determinant. Thus the same fixed pencil's weight-zero determinant polynomial is nonzero at $\lambda=1$. Its entries have degree at most three and its size is $1636$, so its degree is at most $4908$. Every parameter outside its finite zero set gives a nondegenerate full middle pairing by the accepted characteristic-zero weight-zero argument.

The uncorrected member's modular rank defect does not certify a characteristic-zero upper rank: rational rank can be larger after lifting. The source correctly declines to infer a rational radical or a uniform lower-channel formula from those data. The exact degree-two spectrum does show nonsingularity at $(N,p)=(9,2)$ and an infinite Pell family of failures elsewhere; these statements concern the uncorrected term, with the stated scaling, and do not exclude other invariant corrections.

The reviewed source proves new uniform coefficient and representation statements, plus a fixed-pencil consequence of an accepted seed. It claims no uniform success theorem for the corrected family, no new RC dimension, and no universal concentration result. Those boundaries are correct. No large matrix, determinant replay, accepted-file edit, or commit was performed for this review.
