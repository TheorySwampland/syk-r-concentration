# Eight-character nonic wall support gate

Date: 2026-10-20. Status: complete exact bounded enumeration of the twenty-six prescribed extensions of the best four-character family. No Hall graph, physical exterior basis, multiplication matrix, numerical rank, or random coefficient was constructed.

Exactly two extensions have zero common annihilator in degree twelve:

| Case | \(w\) | Coefficient dimension |
| --- | --- | ---: |
| `w584` | \((0,1,1,1,0)\) | \(13557\) |
| `w576` | \((0,0,1,1,0)\) | \(13460\) |

This removes their fixed common-kernel obstruction. It does not establish a rank bound for any single coefficient.

## Family and completeness

Use four full Fano seven-coordinate blocks and the partial block \(P=\{3,4,5,6,7\}\). The old character group is \(G=(\mathbf F_2^3)^5\). Set

\[
a=(1,1,1,1,0),\qquad b=\tau=(0,0,0,0,3),\qquad H_2=\langle a,b\rangle.
\]

The degree-nine coefficient space with character in \(H_2\) is exactly the `w585` family in the [four-character gate](nonic-five-fano-33-four-charge-gate.md), with coefficient dimension \(6664\) and common-annihilator dimension \(78624\).

For each nonzero class \([w]\in G/H_2\), enlarge the allowed coefficient characters to the eight-element space

\[
H_3=H_2+\langle w\rangle
=\{\epsilon a+\zeta b+\delta w:\epsilon,\zeta,\delta\in\mathbf F_2\}.
\]

Replacing \(w\) by \(w+\epsilon a+\zeta b\) leaves \(H_3\) unchanged. Under the stated block normalizer, the full-block types \(0,1,O\), with \(O\) represented by \(2\), are described by counts \((n_0,n_1,n_O)\) with sum four. Addition by \(a\) interchanges \(n_0,n_1\), so choose \(n_0\le n_1\). This leaves nine full-block types. Modulo \(b\), the partial component has three types represented by \(0,1,4\). There are therefore twenty-seven quotient orbits, including zero.

The canonical zero representative is the full-block type \((0,4,0)\) with partial component zero, namely \(a\). Excluding it gives exactly twenty-six nonzero extension types. The orbit multiplicities are

\[
\frac{4!\,6^{n_O}}{n_0!\,n_1!\,n_O!}
\frac{1}{2\text{ if }n_0=n_1\text{, otherwise }1}
\times
\begin{cases}
1,&w_5=0\text{ or }1,\\
2,&w_5=4.
\end{cases}
\]

They sum to \(8192=|G/H_2|\) before removing zero, and to \(8191\) afterward. The script retains these multiplicities and checks both totals. Case IDs use the same old-character encoding as the previous census.

This enumeration covers the prescribed extensions of the fixed \(H_2\). It does not enumerate arbitrary three-dimensional character subspaces.

## Exact method

The common annihilator is monomial by the [fixed-monomial kernel argument](nonic-five-fano-33-common-annihilator.md#exact-gate). A degree-twelve source is counted exactly when its twenty-one-coordinate complement contains no allowed degree-nine coefficient monomial.

For a local complement \(R_i\), let

\[
D_{R_i}(c)=\{|T|:T\subseteq R_i,\ \operatorname{char}(T)=c\}.
\]

In the first four blocks, the coefficient character is \(\epsilon+\delta w_i\); the independent \(\zeta\) appears only in the partial block. Hence four Boolean degree branches suffice:

\[
B_{\epsilon,\delta}
=D_{R_1}(\epsilon+\delta w_1)+\cdots+
D_{R_4}(\epsilon+\delta w_4).
\]

Here addition of degree sets is Minkowski addition. At the final block use

\[
E_\delta
=D_{R_5}(\delta w_5)\cup D_{R_5}(\delta w_5+3).
\]

The complement contains an allowed degree-nine coefficient precisely when

\[
9\in\bigcup_{\epsilon,\delta\in\mathbf F_2}
\bigl(B_{\epsilon,\delta}+E_\delta\bigr).
\]

The final union is exact because \(\zeta\) is independent of \(\epsilon,\delta\). Before that step, the four full-block branches retain their correlations.

The program enumerates at most \(128\) subsets of a single full block and \(32\) subsets of the partial block. Local signatures consist of complement size and four degree bitsets, with exact integer multiplicities. Boolean degree convolution is truncated above nine, and complement sizes which cannot reach twenty-one are removed. Every case accounts for exactly \(\binom{33}{12}=354817320\) source monomials.

The first two branches also retain the old \(H_2\) common-annihilator dimension \(78624\), within the same computation. Coefficient dimensions are obtained by multiplying five small local subset-count polynomials for each of the eight distinct old characters and summing their degree-nine coefficients.

## Result

Every row is complete.

| Encoded \(w\) | \((n_0,n_1,n_O)\) | Partial component | Coefficient dimension | Common-annihilator dimension |
| --- | --- | ---: | ---: | ---: |
| \(1170\) | \((0,0,4)\) | \(0\) | \(13060\) | \(1344\) |
| \(1169\) | \((0,1,3)\) | \(0\) | \(13122\) | \(1008\) |
| \(1161\) | \((0,2,2)\) | \(0\) | \(13260\) | \(2160\) |
| \(1097\) | \((0,3,1)\) | \(0\) | \(13495\) | \(336\) |
| \(1160\) | \((1,1,2)\) | \(0\) | \(13184\) | \(672\) |
| \(1096\) | \((1,2,1)\) | \(0\) | \(13322\) | \(1080\) |
| \(584\) | \((1,3,0)\) | \(0\) | \(13557\) | \(0\) |
| \(576\) | \((2,2,0)\) | \(0\) | \(13460\) | \(0\) |
| \(5266\) | \((0,0,4)\) | \(1\) | \(9368\) | \(5376\) |
| \(5265\) | \((0,1,3)\) | \(1\) | \(9716\) | \(5328\) |
| \(5257\) | \((0,2,2)\) | \(1\) | \(10088\) | \(5152\) |
| \(5193\) | \((0,3,1)\) | \(1\) | \(9868\) | \(15384\) |
| \(4681\) | \((0,4,0)\) | \(1\) | \(11560\) | \(4032\) |
| \(5256\) | \((1,1,2)\) | \(1\) | \(10064\) | \(5088\) |
| \(5192\) | \((1,2,1)\) | \(1\) | \(10436\) | \(4688\) |
| \(4680\) | \((1,3,0)\) | \(1\) | \(10216\) | \(12024\) |
| \(4672\) | \((2,2,0)\) | \(1\) | \(10808\) | \(4032\) |
| \(17554\) | \((0,0,4)\) | \(4\) | \(11124\) | \(3360\) |
| \(17553\) | \((0,1,3)\) | \(4\) | \(11304\) | \(3168\) |
| \(17545\) | \((0,2,2)\) | \(4\) | \(11584\) | \(4680\) |
| \(17481\) | \((0,3,1)\) | \(4\) | \(11764\) | \(4944\) |
| \(16969\) | \((0,4,0)\) | \(4\) | \(11254\) | \(2016\) |
| \(17544\) | \((1,1,2)\) | \(4\) | \(11484\) | \(2880\) |
| \(17480\) | \((1,2,1)\) | \(4\) | \(11764\) | \(3396\) |
| \(16968\) | \((1,3,0)\) | \(4\) | \(11944\) | \(4608\) |
| \(16960\) | \((2,2,0)\) | \(4\) | \(12044\) | \(2016\) |

For `w584`, the eight old-character dimensions are

\[
1960,\ 1506,\ 1896,\ 1302,\ 1896,\ 1364,\ 2093,\ 1540,
\]

which sum to \(13557\). For `w576`, they are

\[
1960,\ 1506,\ 1896,\ 1302,\ 1852,\ 1546,\ 1852,\ 1546,
\]

which sum to \(13460\). The JSON records the associated old character for every summand.

## Scope

The two zero counts are intersection statements over each full coefficient space. They do not say that one coefficient has zero kernel, or even a kernel meeting the target bound.

Conversely, a positive common annihilator alone does not exclude a small-wall witness. Of the twenty-four positive cases, only `w5193` and `w4680` have the displayed lower bound above the raw target \(5561\), and are therefore excluded by this count alone. The other twenty-two positive counts are all below the incoming-space dimension \(\binom{33}{3}=5456\); this total count alone gives no positive lower bound for their wall cohomology after quotienting by boundaries.

Thus `w584` and `w576` are the only families clearing the zero-common-annihilator gate, while the remaining bounded-kernel cases require additional characterwise or physical information before a stronger exclusion can be claimed. No new RC parameter follows from this support census.

## Record

The [script](nonic-five-fano-33-eight-charge-gate.py) and [JSON record](nonic-five-fano-33-eight-charge-gate.json) retain all twenty-six counts, the canonical orbit multiplicities, all eight coefficient dimensions, state counts, and resource measurements. The largest dynamic-program state set contains \(10932\) signatures.

The complete batch took \(4.639809917\) seconds. The slowest worker took \(0.321866334\) seconds, and the largest resident-memory peak was \(29097984\) bytes. Every worker was below the authorized \(30\)-second and \(256\)-MiB limits. The worker guard retains the previous \(25\)-second CPU limit, \(29\)-second parent timeout, and \(240\)-MiB resident-memory threshold.

Reproduction uses only the Python standard library:

```sh
uv run --no-project --no-config --offline python research/syk-r-charge-concentration-2/work/nonic-five-fano-33-eight-charge-gate.py
```

Only this note and its same-named Python and JSON companions were created. Workers returned their records through standard output; no per-case file or dependency artifact was written. The closed two-character and four-character files remain unchanged.
