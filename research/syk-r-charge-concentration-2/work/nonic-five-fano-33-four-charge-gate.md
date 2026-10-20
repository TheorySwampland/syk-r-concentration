# Four-character nonic wall support gate

Date: 2026-10-20. Status: complete exact enumeration of the thirty-two prescribed extension types. No Hall graph, physical exterior basis, multiplication matrix, numerical rank, or random coefficient was constructed.

Every tested family has raw degree-twelve kernel dimension at least \(78624\), exceeding the target raw bound \(5561\). Thus all thirty-two four-character extensions are excluded as witnesses for that target. None passes to a physical rank or storage census.

## Family and completeness

Use the same four full Fano blocks and partial block \(P=\{3,4,5,6,7\}\) as in the [two-character gate](nonic-five-fano-33-common-annihilator.md), with

\[
\tau=(0,0,0,0,3),\qquad v=(1,1,1,1,3).
\]

For a nonzero class \([w]\in(\mathbf F_2^3)^5/\langle v\rangle\), take all coefficient monomials of degree nine with old character in

\[
\tau+\langle v,w\rangle
=\{\tau,\tau+v,\tau+w,\tau+v+w\}.
\]

Replacing \(w\) by \(w+v\) gives literally the same coefficient space. The coordinate-permutation subgroup

\[
\bigl(\operatorname{GL}(3,2)_1^4\rtimes S_4\bigr)
\times\operatorname{Stab}_{\operatorname{GL}(3,2)}\{1,2\}
\]

fixes both \(\tau\) and \(v\). Its full-block component types are \(0,1,O\), with \(O\) represented by \(2\). Its partial component types are \(0,3,\{1,2\},\{4,5,6,7\}\). Addition by \(v\) interchanges the counts of full-block types \(0,1\), pairs partial types \(0,3\), and preserves the other two partial orbits.

Consequently the [existing census](nonic-five-fano-33-census.json) has fifteen zero/top paired orbits, nine deleted-label orbits, and nine outside-plane orbits. Removing its all-zero representative leaves precisely the thirty-two requested cases. This is exhaustive for extension planes containing the fixed \(v\), under the stated normalizer; it is not an enumeration of arbitrary two-dimensional relation spaces.

The script reads these existing representatives without changing them. A case ID is `w` followed by the existing `representative_encoded` integer; the JSON also preserves the original census index, representative, partner, and orbit multiplicity.

## Exact method

For each complement \(R\) of a degree-twelve source, retain four separate Boolean degree sets, one for each allowed global coefficient character. A local complement subset is described by its size and the four local subset-degree bitsets for the required characters. The first four blocks use targets

\[
(0,1,w_i,1\mathbin{\mathrm{xor}}w_i),
\]

and the partial block uses

\[
(3,0,3\mathbin{\mathrm{xor}}w_5,w_5).
\]

These four branches remain separate throughout the dynamic program. Within each branch, Boolean degree convolution combines the five local subset choices. Exact integer weights count the local complements with each signature. Degrees above nine may be discarded, and complement-size states which cannot reach twenty-one are removed.

The common annihilator is monomial for the reason proved in the [earlier gate](nonic-five-fano-33-common-annihilator.md#exact-gate). Hence a final complement contributes exactly when none of the four degree sets contains nine. Every case accounts for all \(\binom{33}{12}=354817320\) source supports. Projecting to the first two branches also retains the previously obtained \(3415980\)-dimensional common annihilator, without rerunning its separate artifact.

Coefficient dimensions are obtained independently of this support count: for each of the four old characters, multiply the five small local subset-count polynomials and read the coefficient of degree nine. The four global old characters are distinct, so their dimensions add.

## Result

Here \((n_0,n_1,n_O)\) records the first four components of \(w\). Every row is complete.

| Encoded \(w\) | \((n_0,n_1,n_O)\) | Partial component | Coefficient dimension | Common-annihilator dimension |
| --- | --- | ---: | ---: | ---: |
| \(1170\) | \((0,0,4)\) | \(0\) | \(6600\) | \(1689944\) |
| \(1169\) | \((0,1,3)\) | \(0\) | \(6600\) | \(1268970\) |
| \(1161\) | \((0,2,2)\) | \(0\) | \(6556\) | \(848476\) |
| \(1097\) | \((0,3,1)\) | \(0\) | \(6797\) | \(434750\) |
| \(585\) | \((0,4,0)\) | \(0\) | \(6664\) | \(78624\) |
| \(1168\) | \((1,0,3)\) | \(0\) | \(6662\) | \(2083253\) |
| \(1160\) | \((1,1,2)\) | \(0\) | \(6662\) | \(1662615\) |
| \(1096\) | \((1,2,1)\) | \(0\) | \(6618\) | \(1241713\) |
| \(584\) | \((1,3,0)\) | \(0\) | \(6859\) | \(829323\) |
| \(1152\) | \((2,0,2)\) | \(0\) | \(6844\) | \(2476898\) |
| \(1088\) | \((2,1,1)\) | \(0\) | \(6844\) | \(2056596\) |
| \(576\) | \((2,2,0)\) | \(0\) | \(6800\) | \(1635286\) |
| \(1024\) | \((3,0,1)\) | \(0\) | \(6838\) | \(2870879\) |
| \(512\) | \((3,1,0)\) | \(0\) | \(6838\) | \(2450913\) |
| \(5266\) | \((0,0,4)\) | \(1\) | \(4754\) | \(2028364\) |
| \(5265\) | \((0,1,3)\) | \(1\) | \(4928\) | \(2016224\) |
| \(5257\) | \((0,2,2)\) | \(1\) | \(5114\) | \(2005092\) |
| \(5193\) | \((0,3,1)\) | \(1\) | \(5004\) | \(2034760\) |
| \(4681\) | \((0,4,0)\) | \(1\) | \(5850\) | \(1977788\) |
| \(5256\) | \((1,1,2)\) | \(1\) | \(5102\) | \(2004388\) |
| \(5192\) | \((1,2,1)\) | \(1\) | \(5288\) | \(1993080\) |
| \(4680\) | \((1,3,0)\) | \(1\) | \(5178\) | \(1999736\) |
| \(4672\) | \((2,2,0)\) | \(1\) | \(5474\) | \(1981372\) |
| \(17554\) | \((0,0,4)\) | \(4\) | \(5632\) | \(1866748\) |
| \(17553\) | \((0,1,3)\) | \(4\) | \(5722\) | \(1853915\) |
| \(17545\) | \((0,2,2)\) | \(4\) | \(5862\) | \(1842326\) |
| \(17481\) | \((0,3,1)\) | \(4\) | \(5952\) | \(1829737\) |
| \(16969\) | \((0,4,0)\) | \(4\) | \(5697\) | \(1888424\) |
| \(17544\) | \((1,1,2)\) | \(4\) | \(5812\) | \(1841362\) |
| \(17480\) | \((1,2,1)\) | \(4\) | \(5952\) | \(1829371\) |
| \(16968\) | \((1,3,0)\) | \(4\) | \(6042\) | \(1817816\) |
| \(16960\) | \((2,2,0)\) | \(4\) | \(6092\) | \(1816296\) |

The unique minimum is `w585`, with

\[
w=(1,1,1,1,0),\qquad
\dim\mathcal C=1506+1896+1302+1960=6664,
\qquad
\dim\mathcal A^{12}=78624.
\]

The next-smallest count is \(434750\), at `w1097`, \(w=(1,1,1,2,0)\).

For every actual coefficient in every family, the raw kernel contains its family's common annihilator. Thus the minimum raw kernel bound is \(78624>5561\), directly excluding the requested small-wall target. Even allowing the entire degree-three incoming space,

\[
h_C^{12}\ge78624-\binom{33}{3}=73168.
\]

These family obstructions concern the prospective wall witness. Degree twelve remains an allowed endpoint at dimension thirty-three, so no failure of RC there or of unrestricted RC follows.

## Record

The [script](nonic-five-fano-33-four-charge-gate.py) and [JSON record](nonic-five-fano-33-four-charge-gate.json) retain all thirty-two exact counts, per-character coefficient dimensions, dynamic-program state counts, and resource measurements. The largest state set contains \(10932\) signatures.

The complete batch took \(5.328691250\) seconds. Its slowest worker used \(0.312363625\) seconds, and its largest worker resident-memory peak was \(28983296\) bytes. Every case is below the authorized \(30\)-second and \(256\)-MiB limits.

Each worker has a \(25\)-second CPU limit, a \(29\)-second parent timeout, and a \(240\)-MiB resident-memory gate checked every \(8192\) state updates and after each block. The platform rejected the launcher's initial finite data-segment limit before any dynamic program ran; that unsupported setting was replaced by the recorded resident-memory checks.

Reproduction uses only the Python standard library:

```sh
uv run --no-project --no-config --offline python research/syk-r-charge-concentration-2/work/nonic-five-fano-33-four-charge-gate.py
```

Only this note and its same-named Python and JSON companions were created for this extension task. The prior two-character family, its result, and the census input were left unchanged.
