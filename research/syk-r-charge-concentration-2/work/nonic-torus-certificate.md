# Nonic torus certificate

Date: 2026-10-20. Author: Lacia research team. Status: a complete finite certificate for injectivity on the second cubic ideal power, with the filtration argument recorded separately; not a certificate for the full nonic boundary map. No independent review is claimed.

## Result

Let \(V=W_1\oplus W_2\oplus W_3\oplus W_4\oplus Z\), with \(\dim W_i=7\) and \(\dim Z=3\). In each \(W_i\), use a copy \(a_i\) of the actual cubic

$$
\phi=z(x_1y_1+x_2y_2+x_3y_3)+x_1x_2x_3+y_1y_2y_3,
$$

and set \(J=(a_1,a_2,a_3,a_4)\). Give each \(W_i\) the two torus weights specified in the [filtration derivation](nonic-coupled-filtration.md), and give two spectator variables opposite weights while keeping the third neutral. This is the rank-nine torus \(T\).

There is a nonempty Zariski-open subset of the actual coefficient space

$$
B^T=\bigl((\Lambda^6 V)^T\bigr)^4
$$

such that \(C=\sum_i a_i b_i\) satisfies

$$
\boxed{
C:(J^2)^{11}\longrightarrow\Lambda^{20}V
\text{ is injective},\qquad
\dim(J^2)^{11}=912966.
}
$$

The same conclusion therefore holds on a nonempty open in the unrestricted multiplier space. The theorem concerns the actual cubic ideal and its annihilator quotients. It does not replace these quotients by free exterior modules.

## Local construction

For one block, define the quotient algebra \(F=\Lambda W/\operatorname{Ann}(\phi)\). Its torus-zero part has the following basis of literal exterior-monomial classes:

$$
1,\quad z,\quad
p_1=x_1y_1,\quad p_2=x_2y_2,\quad p_3=x_3y_3,\quad
u=y_1y_2y_3,\quad \tau=p_1p_2.
$$

Their degrees are \(0,1,2,2,2,3,4\). The nonzero products of positive-degree basis elements are

$$
p_i p_j=\tau\quad(i\ne j),\qquad zu=\tau,\qquad uz=-\tau.
$$

The [constructor](nonic-torus-quotient-constructor.py) verifies all \(49\) products by multiplying both sides by the literal \(\phi\) in the seven-variable exterior algebra.

For nonzero weights, the [weight executable](nonic-torus-weight-probe.py) constructs \(F_\lambda\) directly: it takes monomial classes whose images under \(\phi\) form a basis, chooses independent rows, and reduces every actual local multiplication operator through these images. It checks both independence and spanning. The local quotient characters, in source degrees zero through four, are

| Weight type | Orbit size | Quotient dimensions |
| --- | ---: | --- |
| Zero | 1 | \(1,1,3,1,1\) |
| Short | 6 | \(0,1,2,1,0\) |
| Long | 6 | \(0,0,1,0,0\) |
| Double short | 6 | \(0,0,0,0,0\) |

Their weighted sum is \(1+7t+21t^2+7t^3+t^4\). The local homology module \(H=\operatorname{Ann}(\phi)/(\phi)\) is supported only in degrees three and four, with dimension \(27\) in each. Its separately saved [exact module construction](nonic-torus-homology-module.py) retains the nontrivial degree-one action.

## Shared coefficient

The initial [zero-weight probe](nonic-torus-quotient-probe.py) fixes prime \(32003\) and seed \(202610213109\). It uses four six-forms whose monomial lifts come from the \(623\)-dimensional torus-zero part of

$$
\left(\bigotimes_{i=1}^4 F_i\otimes\Lambda Z\right)^6.
$$

The [coefficient record](nonic-torus-quotient-probe.json) preserves all four actual physical six-forms as exterior-support masks and integer coefficients. These same coefficients are used in every subsequent representative block; each multiplier is also reused in all its Koszul occurrences.

The full allowed physical space \((\Lambda^6V)^T\) has dimension \(1635\). The stored \(623\)-dimensional lift section supplies certificate points inside this larger space. Symmetry transport and open intersection are performed in the full physical space \(B^T\), which the symmetries preserve.

## Layer certificate

The [filtration proof](nonic-coupled-filtration.md) reduces the second ideal layer to two kinds of diagonal blocks:

$$
\Lambda^2\mathbb C^4\otimes
\left(\bigotimes_iF_i\otimes\Lambda Z\right)^5
\longrightarrow
\Lambda^3\mathbb C^4\otimes
\left(\bigotimes_iF_i\otimes\Lambda Z\right)^{11},
$$

and the analogous three-active-factor maps with one local \(H\) factor. Filtering that \(H\) factor by its physical degree gives scalar diagonal pieces in degrees three and four: positive local degrees are strictly off-diagonal. Thus these pieces use the restrictions of the same actual multipliers to scalar degree in the inactive block.

The remaining third ideal layer is tested directly by

$$
\Lambda^3\mathbb C^4\otimes
\left(\bigotimes_iF_i\otimes\Lambda Z\right)^2
\longrightarrow
\Lambda^4\mathbb C^4\otimes
\left(\bigotimes_iF_i\otimes\Lambda Z\right)^8.
$$

The [complete record](nonic-torus-weight-probe.json) contains \(100\) canonical cases. Exactly \(35\) have nonzero source, and every one has full column rank:

| Component | Canonical case count | Nonzero-source case count | Full source dimension after orbit multiplicity |
| --- | ---: | ---: | ---: |
| Second layer, four active factors | 30 | 20 | \(813906\) |
| Second layer, three active factors | 40 | 9 | \(97200\) |
| Third layer, four active factors | 30 | 6 | \(1860\) |

The first two dimensions sum to \(911106=\dim(J^2/J^3)^{11}\). Adding the third gives \(912966=\dim(J^2)^{11}\). The executable checks this accounting, including the \(27\) copies in each local homology degree and every possible inactive-block position.

Each nonzero-source case records its matrix digest, a set of rows defining a maximal square minor, and that minor's nonzero determinant modulo \(32003\). The largest matrix has \(4916\) rows, \(2094\) columns and \(218232\) nonzero entries. Its selected maximal minor has determinant \(26139\). Construction and rank for all representative cases took about seven seconds in the recorded run; no full wall matrix was allocated.

The local quotient basis changes have denominators invertible modulo \(32003\). Consequently the recorded nonzero quotient minors lift to nonzero rational minors after clearing those denominators, proving the corresponding characteristic-zero rank conditions.

## Symmetry and scope

The local weight orbits can be transported by explicit coordinate operations. Permuting the three charged pair labels by \(\sigma\), while replacing \(z\) by \(\operatorname{sgn}(\sigma)z\), sends \(\phi\) to \(\operatorname{sgn}(\sigma)\phi\). Exchanging all \(x_i,y_i\) and sending \(z\) to \(-z\) fixes \(\phi\). These operations are transitive on the six weights of each nonzero type. Permuting the four identical cubic blocks and exchanging the spectator pair supply the remaining orbit transports.

For each tested representative, the nonzero minor defines a nonempty open in \(B^T\). Transporting these opens and intersecting them inside the same irreducible coefficient space proves simultaneous injectivity on all actual weight spaces. This is a generic existence theorem. It does not assert that every untested signed-weight block has been ranked at the single stored coefficient tuple.

Injectivity on the second and third associated layers implies injectivity on \((J^2)^{11}\). The complete degree-eleven source has dimension \(84672315\), so this theorem leaves most of the nonic boundary problem open. In particular, it does not establish the requested raw nullity bound \(920\).

## Reproduction

From the repository root:

```sh
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/nonic-torus-quotient-probe.py --output <coefficient-record.json>
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/nonic-torus-weight-probe.py --output <weight-record.json>
```

The weight executable reads the stored coefficient record beside it. The first command is therefore optional unless recreating that coefficient record at its documented path. The final weight-record metadata distinguishes the full rank run from a later small local-basis spanning check and dimension-accounting update; no unchanged global rank test was repeated for that metadata update.
