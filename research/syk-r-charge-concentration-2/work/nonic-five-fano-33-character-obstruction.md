# Character obstruction for the nonic eight-charge family

Date: 2026-10-20. Status: all twenty-four prescribed extensions with positive common annihilator are excluded as witnesses for the raw degree-twelve kernel target \(5561\). The argument combines a new character-supported incoming bound with an explicit charge-zero coefficient whose incoming map is injective. No physical wall basis, multiplication matrix, numerical rank, or random coefficient was constructed.

The smallest resulting raw-kernel lower bound is \(5624>5561\), attained by the bound for `w1160`. Among the twenty-six extensions of the fixed \(H_2\), only `w584` and `w576` remain unexcluded. Neither is asserted to give a successful wall witness.

## Setting

Let \(V\) have four full seven-coordinate Fano blocks and a partial block \(P=\{3,4,5,6,7\}\), so \(\dim V=33\). The old charge group is \(G=(\mathbf F_2^3)^5\). Put

\[
a=(1,1,1,1,0),\qquad b=(0,0,0,0,3),\qquad H_2=\langle a,b\rangle.
\]

For a prescribed nonzero class \(w\in G/H_2\), set

\[
H_3=H_2+\langle w\rangle,\qquad
\mathcal C_{H_3}=\bigoplus_{\gamma\in H_3}(\Lambda^9V)_\gamma.
\]

The [retained extension census](nonic-five-fano-33-eight-charge-gate.md) covers exactly twenty-six such normalizer classes. This note uses its common-annihilator totals and the incoming dimensions in the [retained \(H_2\) character census](nonic-five-fano-33-h2-kernel-census.md). It does not repeat either census.

For \(C\in\mathcal C_{H_3}\), write

\[
d_C^r:\Lambda^rV\longrightarrow\Lambda^{r+9}V,\qquad x\longmapsto C\wedge x,
\]

\[
\kappa(C)=\dim\ker d_C^{12},\qquad
h^{12}(C)=\dim\bigl(\ker d_C^{12}/\operatorname{im}d_C^3\bigr).
\]

Work over a field of characteristic different from two. Since \(C\) has odd degree, \(C\wedge C=0\), so this quotient is defined. The incoming source dimension is

\[
e=\dim\Lambda^3V=\binom{33}{3}=5456.
\]

The raw target is \(\kappa(C)\le5561=e+105\). A lower bound \(h^{12}(C)>105\) alone would not exclude this raw target if the incoming map were deficient throughout the family. The explicit incoming witness below supplies the additional premise needed for that exclusion.

## Character bound

The coefficient is neutral for the quotient grading \(G/H_3\), so both maps preserve quotient character. Let

\[
A_{H_3}=\bigcap_{C\in\mathcal C_{H_3}}\ker d_C^{12},
\qquad
A_{H_3,\eta}=(A_{H_3})_\eta,
\qquad
e_\eta=\dim(\Lambda^3V)_\eta.
\]

The image of \(A_{H_3,\eta}\) in cohomology has dimension at least \(\dim A_{H_3,\eta}-e_\eta\). Thus, for every coefficient in the family,

\[
h^{12}(C)\ge
\sum_{\eta\in G/H_3}\max\{\dim A_{H_3,\eta}-e_\eta,0\}.
\tag{1}
\]

This inequality uses source dimensions as upper bounds on incoming-image dimensions; it assumes no incoming injectivity.

The retained \(H_2\) census shows that \(A_{H_2}\) is supported on a set \(P_+\) of exactly \(360\) quotient characters. As \(\mathcal C_{H_2}\subset\mathcal C_{H_3}\), one has \(A_{H_3}\subset A_{H_2}\). Therefore the support of \(A_{H_3}\) is contained in

\[
T_w=\{\{\chi,\chi+w\}:\chi\in P_+\}\subset G/H_3.
\]

Count each merged pair only once. With \(e_\chi=\dim(\Lambda^3V)_\chi\) for the old quotient grading, define

\[
E_w=\sum_{\{\chi,\chi+w\}\in T_w}(e_\chi+e_{\chi+w}),
\qquad
K_w=\dim A_{H_3}.
\]

Equation (1) implies the inexpensive bound

\[
h^{12}(C)\ge \max\{K_w-E_w,0\}.
\tag{2}
\]

The new computation forms these projected supports and reads the old incoming dimensions. It does not rerun the common-annihilator dynamic program. Equation (2) exceeds \(105\) in twenty-three of the twenty-four positive cases.

## Refined case

Only `w1097`, with \(K_w=336\) and \(E_w=592\), needs more information. Its representative is \(w=(1,1,1,2,0)\), and adding \(a\) gives the equivalent extra charge

\[
w+a=(0,0,0,3,0).
\]

For each of the \(1440\) literal characters lying over the \(360\) old positive quotient characters, the new computation restricts local complements to that character. A full block has total charge zero, while the partial block has total charge \(3\); hence complement charges are \(c_i\) on a full block and \(c_5+3\) on the partial block.

There are only two correlated full-block branches. On the first three blocks the allowed coefficient charges are respectively all zero or all one. On the fourth block they are respectively \(\{0,3\}\) or \(\{1,2\}\). The partial block independently allows \(\{0,3\}\) in either branch. Local signatures record complement size and attainable degree sets for the two branches. Boolean degree convolution decides exactly whether a complement of size \(21\) contains an allowed coefficient monomial of degree \(9\).

The count uses \(32\) signature equivalence classes, at most \(160\) dynamic states, and \(16440\) updates. No complete wall basis or common-support basis is enumerated. Its refined common-annihilator total is again \(336\), now located in exactly two \(H_3\) quotient characters:

| Encoded character | Representative | Common dimension | Incoming dimension | Contribution to (1) |
| --- | --- | ---: | ---: | ---: |
| \(6144\) | \((0,0,0,4,1)\) | \(168\) | \(8\) | \(160\) |
| \(6217\) | \((1,1,1,4,1)\) | \(168\) | \(8\) | \(160\) |

Consequently \(h^{12}(C)\ge320>105\) throughout this family. The incoming budget on the actual positive common support is \(16\), whereas \(592\) was the budget on its larger possible support.

## Incoming witness

The following coefficient lies in charge zero and hence in \(\mathcal C_{H_2}\) and every \(\mathcal C_{H_3}\). It gives an injective map \(d_{C_*}^3\) by a support argument.

Index the full blocks by \(i\in\{0,1,2,3\}\). In each block, label its seven Fano lines by \(t\in\mathbf Z/7\mathbf Z\), using any fixed bijection. For example, labels \(t=0,\ldots,6\) may correspond in order to

\[
\{1,2,3\},\ \{1,4,5\},\ \{1,6,7\},\
\{2,4,6\},\ \{2,5,7\},\ \{3,4,7\},\ \{3,5,6\}.
\]

Write the resulting line in block \(i\) as \(L_{i,t}\). All arithmetic on these line indices in the construction below is modulo seven. It is unrelated to addition of Fano point labels in \(\mathbf F_2^3\).

For an omitted block \(j\in\{0,1,2,3\}\) and \(t\in\mathbf Z/7\mathbf Z\), put

\[
T_{j,t}=\bigcup_{\substack{0\le i\le3\\i\ne j}}L_{i,t+ij}.
\tag{3}
\]

Each \(T_{j,t}\) has size nine and charge zero. With every coordinate wedge in global increasing order, define the explicit \(28\)-term coefficient

\[
C_*=\sum_{j=0}^3\sum_{t=0}^6 e_{T_{j,t}}.
\tag{4}
\]

Distinct supports in (3) intersect in at most four coordinates. For the same omitted block and different \(t\), the lines differ in each of the three occupied blocks, giving intersection size three. For different omitted blocks \(j\ne k\), there are two common occupied blocks. If their line indices agreed in both blocks \(i\ne\ell\), then

\[
t+ij=u+ik,\qquad t+\ell j=u+\ell k
\]

would imply \((i-\ell)(j-k)=0\pmod7\), which is impossible. Thus at most one common block has identical lines. Identical lines contribute three points and distinct Fano lines contribute one, giving intersection at most \(3+1=4\). In particular,

\[
|T_{j,t}\cup T_{k,u}|\ge14>12
\quad\text{for distinct supports.}
\tag{5}
\]

Every three-coordinate set \(S\) misses at least one support \(T_{j,t}\). If \(S\) contains a point in a full block, choose an occupied full block \(j\) to omit. At most two points of \(S\) remain in the other full blocks. Each point lies on exactly three Fano lines, so each forbids exactly three choices of \(t\); at most six of the seven values are forbidden. Partial-block points forbid none. If \(S\) lies wholly in the partial block, every \(T_{j,t}\) misses it.

This also gives an explicit unit minor, without constructing a matrix. Order the three-coordinate sets \(S\) lexicographically. Choose \(j(S)\) to be the least full block occupied by \(S\), or zero if none is occupied. Choose \(t(S)\in\{0,\ldots,6\}\) to be the least index for which \(T_{j(S),t(S)}\cap S=\varnothing\), and select the output row

\[
R(S)=S\cup T_{j(S),t(S)}.
\tag{6}
\]

Equation (5) says that a twelve-coordinate row cannot contain two distinct supports of \(C_*\). Once its unique such support \(T\) is fixed, the only source that can contribute to that row is \(R\setminus T\). Hence all \(5456\) rows in (6) are distinct, and the submatrix with row \(R(S)\) paired with column \(S\) is diagonal with entries \(\pm1\). Its determinant is \(\pm1\).

Therefore \(d_{C_*}^3:\Lambda^3V\to\Lambda^{12}V\) is injective. This is an analytic selection rule for a unimodular minor; no list of \(5456\) columns, selected rows, or matrix entries was generated or tested.

## Raw-kernel consequence

Fix one of the prescribed linear coefficient spaces \(W=\mathcal C_{H_3}\), and let \(L_w\) be its universal cohomology lower bound from (1) or (2). The minor above is nonzero at \(C_*\in W\), so the locus

\[
U=\{C\in W:\operatorname{rank}d_C^3=5456\}
\]

is a nonempty Zariski-open dense subset of \(W\). On this locus,

\[
\kappa(C)=5456+h^{12}(C)\ge5456+L_w.
\]

For a fixed integer \(r\), the condition \(\dim\ker d_C^{12}\ge r\) is determinantal and closed in \(W\). Applying this with \(r=5456+L_w\), that closed set contains dense \(U\), and therefore contains all of \(W\). Thus

\[
\boxed{\kappa(C)\ge5456+L_w\quad\text{for every }C\in\mathcal C_{H_3}.}
\tag{7}
\]

Equivalently, a special coefficient with \(\kappa(C)\le5561\) would define a nonempty outgoing-rank open set. Its intersection with \(U\) would give \(h^{12}(C)\le105\), contradicting the universal character bound. For a finite base field, make the density argument over its algebraic closure and then restrict to base-field points; no density of finite-field rational points is assumed.

## Result

The budget column is \(E_w\) on the possible common support. All rows use \(L_w=K_w-E_w\), except `w1097`, which uses the refined value \(320\). The last column is the lower bound in (7).

| Encoded \(w\) | Common total \(K_w\) | Possible-support budget \(E_w\) | Cohomology bound \(L_w\) | Raw-kernel bound |
| --- | ---: | ---: | ---: | ---: |
| \(1170\) | \(1344\) | \(480\) | \(864\) | \(6320\) |
| \(1169\) | \(1008\) | \(492\) | \(516\) | \(5972\) |
| \(1161\) | \(2160\) | \(532\) | \(1628\) | \(7084\) |
| \(1097\) | \(336\) | \(592\) | \(320\) | \(5776\) |
| \(1160\) | \(672\) | \(504\) | \(168\) | \(5624\) |
| \(1096\) | \(1080\) | \(564\) | \(516\) | \(5972\) |
| \(5266\) | \(5376\) | \(716\) | \(4660\) | \(10116\) |
| \(5265\) | \(5328\) | \(1047\) | \(4281\) | \(9737\) |
| \(5257\) | \(5152\) | \(1468\) | \(3684\) | \(9140\) |
| \(5193\) | \(15384\) | \(2058\) | \(13326\) | \(18782\) |
| \(4681\) | \(4032\) | \(2784\) | \(1248\) | \(6704\) |
| \(5256\) | \(5088\) | \(1340\) | \(3748\) | \(9204\) |
| \(5192\) | \(4688\) | \(1778\) | \(2910\) | \(8366\) |
| \(4680\) | \(12024\) | \(2316\) | \(9708\) | \(15164\) |
| \(4672\) | \(4032\) | \(2160\) | \(1872\) | \(7328\) |
| \(17554\) | \(3360\) | \(512\) | \(2848\) | \(8304\) |
| \(17553\) | \(3168\) | \(609\) | \(2559\) | \(8015\) |
| \(17545\) | \(4680\) | \(756\) | \(3924\) | \(9380\) |
| \(17481\) | \(4944\) | \(1012\) | \(3932\) | \(9388\) |
| \(16969\) | \(2016\) | \(1272\) | \(744\) | \(6200\) |
| \(17544\) | \(2880\) | \(700\) | \(2180\) | \(7636\) |
| \(17480\) | \(3396\) | \(856\) | \(2540\) | \(7996\) |
| \(16968\) | \(4608\) | \(1038\) | \(3570\) | \(9026\) |
| \(16960\) | \(2016\) | \(960\) | \(1056\) | \(6512\) |

All twenty-four lower bounds exceed the raw target \(5561\). This strengthens the earlier common-annihilator gate, which by itself excluded only `w5193` and `w4680`.

The two remaining directions, `w584` and `w576`, have zero common annihilator in the retained census. The present argument does not bound their actual wall cohomology sharply enough to certify a witness. A successful continuation still needs actual coefficient kernels, their incoming quotients, and physical coupling or higher-order rank information. This note establishes no new RC parameter.

## Record

The [new script](nonic-five-fano-33-character-obstruction.py) and [JSON record](nonic-five-fano-33-character-obstruction.json) contain the twenty-four support budgets, the refined character data, source hashes, and resource measurements. The JSON records the character calculation and its cohomology conclusion; the explicit incoming witness and the resulting raw-kernel exclusion are proved in this note.

The support-budget stage took \(0.022756084\) seconds. The sole refined worker took \(0.028301541\) seconds; total elapsed time was \(0.089333834\) seconds, and the reported resident-memory peak was \(28065792\) bytes. Each stage stayed below the authorized \(30\)-second and \(256\)-MiB limits. All three new artifacts are below \(10\) MiB. The retained census files were read without modification, and no physical rank job was launched.

The source bindings are:

| Artifact | SHA-256 |
| --- | --- |
| New character script | `26b45c3ce2fa2422337a55857314e62323988497c67cf63117ce9f9018c3616e` |
| New character JSON | `ceb87bbf228bab8b90ce466997ea85a35b6113846dc9ddcd15cdfa469a20451b` |
| Retained \(H_2\) census JSON | `50fee4de221fd29d50e24087d5c943488eeaa1bf0893ed20a42388ac411e5283` |
| Retained extension census JSON | `aa50f976263d1070aa3f7fd17013a412e7d93a2b2ea4d9b9064645f67d6f1902` |

The character computation uses only the Python standard library:

```sh
uv run --no-project --no-config --offline python research/syk-r-charge-concentration-2/work/nonic-five-fano-33-character-obstruction.py --output <new-result-path>
```

The output path must not already exist. Reproduction of these counts is separate from the analytic proof of (4)–(7).
