# Actual endpoint lifts after breaking double-star symmetry

Date: 2026-10-20. Author: Lacia research team.

Status: new actual cohomology pairings and a relative whole-map rank gain, with exact integer certificates. No absolute upper bound on the full endpoint corank or new RC parameter is established. These results have not received a separate independent mathematical review.

## Result

Retain the graph, coordinate order, full residual group \(H\), and 33-dimensional space \(W=U\oplus\mathbb Cz\) from the [double-star obstruction](graph-pairing-route.md). Write

\[
\omega=\sum_{i=0}^{15}e_{2i}e_{2i+1},
\quad
v=e_{10}+e_{11}+e_{12}+e_{13}+e_{16}+e_{17}
+e_{18}+e_{19}+e_{22}+e_{23}+e_{24}+e_{25},
\quad
\delta=\frac{\omega^4v}{24}.
\tag{1}
\]

Thus \(v\) uses both orientations of the six edges \(50,60,61,52,53,63\).

For every \(\beta\in(\Lambda^{11}W)^H\), the actual pairing

\[
N_\delta([a],[b])=\operatorname{top}_W(\delta ab)
\quad\text{on }H_\beta^{12}
\]

has a nondegenerate 360-dimensional restriction. It pairs all 180 previously certified endpoint isolates \(z\alpha\) with 180 explicit universal \(\beta\)-cycle partners. A normalized diagonal minor has determinant \(\pm1\) over the integers.

The same 360-dimensional restriction remains nondegenerate for every

\[
\theta=\theta_H+t\delta,\qquad
\theta_H\in(\Lambda^9W)^H,\quad t\ne0.
\tag{2}
\]

This is a genuine quotient pairing, valid for all \(\beta\) in the stated family without a critical injection hypothesis. It removes the entire known 180-dimensional isolate span from the endpoint kernel. It does not determine the kernel on the rest of \(H_\beta^{12}\).

There are two further qualifications and one smaller symmetry-preserving construction:

* Pure \(\delta\) has another 180 independent endpoint kernel classes, obtained by multiplying the critical isolates by \(v\). The same lower bound is not asserted for (2) with nonzero \(\theta_H\).
* When the starting coefficient has no \(z\) term, \(\theta_0\in(\Lambda^9U)^H\), generic addition of \(t\delta\) increases the whole endpoint-map rank by at least 360. That starting family already has endpoint corank at least 980, so this guaranteed gain alone cannot meet the target.
* A different explicit coefficient preserving \(H^0\), the connected component of \(H\), gives a 160-dimensional nondegenerate restriction and lifts 80 of the 180 endpoint isolates. Rank 80 is optimal when partners must be cycles for every \(H\)-invariant \(\beta\). It is not an upper bound when partners may depend on the chosen \(\beta\).

## Universal partners and the diagonal minor

Let \(A\) be the 180 monomials \(\alpha\in\Lambda^{11}U\) whose \(z\alpha\) are the endpoint isolates. Every \(\alpha\) uses one coordinate from each of eleven different edge pairs.

The [self-contained certificate](symmetry-breaking/quotient-certificate.py) specifies 20 graph-symmetry orbits containing 800 monomials \(b\in\Lambda^{12}U\). Their representative masks are

```text
21583257, 21583258, 1145465365, 1145465381, 1145465413,
1145465477, 1145481749, 1145481750, 1145481765, 1145481766,
1146513925, 1146529286, 1146530309, 1146530310, 1162226324,
1162242565, 1162258949, 1163274884, 1163305604, 1164618256.
```

For every representative, it counts all invariant monomials in the unused arc coordinates and verifies that the counts in degrees \(9,10,11\) are zero. Consequently

\[
\beta b=0
\quad\text{for every }\beta\in(\Lambda^{11}W)^H,
\qquad
\theta_0b=0
\quad\text{for every }\theta_0\in(\Lambda^9U)^H.
\tag{3}
\]

The degree-ten count handles the \(z\)-containing part of \(\beta\); the degree-eleven count handles its remaining part. The degree-nine count will supply the relative rank-gain statement below. No contact specialization of \(\beta\) is used.

A pair \((z\alpha,b)\) has a nonzero coefficient in \(N_\delta\) exactly when its unused arc coordinates consist of four complete edge pairs and one additional arc in the support of \(v\). Equivalently, \(b\) is the arc reversal of \(\alpha\), together with one coordinate on an unused edge, and \(v\) supplies the opposite coordinate on that edge.

Among the complete list of 800 partners, each partner pairs with exactly one member of \(A\), even before restricting the support of \(v\). Every \(\alpha\) has 2, 4, or 7 available \(v\)-coordinates. The support in (1) meets every such set. Selecting one eligible partner for each \(\alpha\) therefore gives a diagonal \(180\times180\) matrix \(D\), with diagonal entries \(\pm1\).

Both selected sides are isotropic for \(N_\delta\): the \(z\alpha\) side contains \(z\) twice, and the \(b\) side has no \(z\), whereas the top degree on \(W\) requires it. The restriction is

\[
\begin{pmatrix}0&D\\D^{\mathsf T}&0\end{pmatrix}.
\tag{4}
\]

All selected vectors are literal \(\beta\)-cycles. Pairing with a \(\beta\)-boundary gives zero, so nondegeneracy of (4) also proves their independence in the actual quotient by \(\beta W\). This directly establishes the 360-dimensional cohomology statement.

For (2), every \(z\alpha\) is annihilated by \(\theta_H\). The selected restriction becomes

\[
\begin{pmatrix}0&tD\\tD^{\mathsf T}&C\end{pmatrix},
\tag{5}
\]

where \(C\) is the actual \(\theta_H\)-pairing on the selected partners. Matrix (5) is invertible whenever \(t\ne0\), regardless of \(C\).

The [exact output](symmetry-breaking/quotient-certificate.json) records all orbit checks, every selected partner, and all signs. This is an integer diagonal minor, not a finite-field rank inference.

## How much symmetry the coefficient breaks

Within this particular family of 800 universal partners, twelve \(v\)-coordinates are necessary and sufficient to reach all 180 isolates. Twenty of the support constraints are pairs forming four disjoint five-cycles on the spoke coordinates. A vertex cover of each five-cycle needs three vertices, so at least twelve coordinates are necessary. The support in (1) satisfies these pair constraints and every remaining constraint.

This is a minimum only for the certified partner construction, not a minimum number of physical degree-nine monomials or a classification of all possible coefficients. Formula (1) has twelve vector parameters but its exterior expansion contains many degree-nine monomials.

The two neutral arc coordinates \(e_{30},e_{31}\), belonging to edge \(56\), reach none of the 180 isolates through these universal partners. Thus taking only a neutral vector in \(\omega^4v\) does not supply the positive result above. A separate coefficient below breaks only the finite component.

## A genuine relative whole-map gain and its baseline barrier

Fix any \(\beta\in(\Lambda^{11}W)^H\) and any \(\theta_0\in(\Lambda^9U)^H\). The selected 360-dimensional space \(S\) from (4) lies in the actual radical of \(N_{\theta_0}\), by (3) and the old isolate identity.

Let \(T\) be a complement on which \(N_{\theta_0}\) has nondegenerate restriction of size \(r=\operatorname{rank}N_{\theta_0}\). On \(S\oplus T\), the determinant of \(N_{\theta_0+t\delta}\) has lowest nonzero term

\[
t^{360}\det(N_\delta|_S)\det(N_{\theta_0}|_T).
\tag{6}
\]

Therefore, for generic \(t\),

\[
\operatorname{rank}N_{\theta_0+t\delta}
\ge \operatorname{rank}N_{\theta_0}+360.
\tag{7}
\]

This controls the whole endpoint map: an old maximal nonzero pivot is retained together with a new 360-dimensional pivot. The same argument applies directly to the full raw wall pairing of \(\beta+xy\theta_0\), since every vector in \(S\) is annihilated literally by both \(\beta\) and \(\theta_0\). No global incoming-rank assumption is needed for this raw comparison.

The restriction \(\theta_0\in\Lambda^9U\) is essential. An invariant term \(z\eta\) can act nontrivially on the partners \(b\), and then the premise \(S\subset\ker N_{\theta_0}\) is unavailable. Statement (5) still gives a nondegenerate restriction, but does not by itself imply a whole-map rank gain over a full invariant starting coefficient.

There is also a substantial baseline barrier. All 800 partners, together with the 180 endpoint isolates, are distinct monomials outside the vector characters. They remain independent modulo \(\beta W\), and all are annihilated by every no-\(z\) invariant \(\theta_0\). Hence

\[
\operatorname{corank}N_{\theta_0}\ge980.
\tag{8}
\]

The same 980 literal vectors belong to the raw central kernel. For nonzero \(\beta\), the established critical kernel bound supplies another \(2\cdot182=364\) vertical vectors. Thus the raw starting corank is at least \(1344\).

Consequently the sufficient starting bound \(595+360=955\) is impossible in this no-\(z\) baseline family. The gain (7) is genuine, but its guaranteed size alone cannot produce the desired witness. It does not assert that the actual gain is exactly 360.

## A different radical for pure \(\delta\)

Let \(K\) be the 180-dimensional span of the critical isolates \(z\gamma\), with \(\gamma\in\Lambda^{10}U\). Multiplication by the vector \(v\) in (1) gives

\[
vK\subset H_\beta^{12}.
\]

The certificate expands this map and obtains 1488 nonzero monomial entries in 1488 different rows. Every one of the 180 columns has a private pivot. Every output character is outside the vector characters of \(W\), so none can be removed by an incoming \(\beta W\) term. Thus

\[
\dim(vK)=180
\quad\text{in the actual cohomology quotient.}
\tag{9}
\]

Since \(\delta\) contains the factor \(v\),

\[
N_\delta(vK,-)=0.
\tag{10}
\]

For pure \(\delta\), these 180 kernel classes are independent of the nondegenerate space (4). The later [linear-factor cone theorem](symmetry-breaking-endpoint-reduction.md) gives the much stronger universal bound \(e\ge64{,}512{,}239\), excluding pure \(\delta\) at the target \(2d+e\le560\). Thus the earlier eighteen-dimensional numerical margin based only on these isolates is superseded.

The linear-factor obstruction does not apply to a general mixed \(\theta_H+t\delta\). The same later note gives an exact quotient and an absolute sufficient rank criterion for that mixed family, with the incoming boundaries retained.

## Breaking only the finite component

The connected subgroup \(H^0\) retains the four free coordinates of the \(H\)-character and discards its order-seven coordinate. The [compact complement calculation](symmetry-breaking/connected-complement.py), with [record](symmetry-breaking/connected-complement.json), gives:

| Old monomial family | Number of vectors | Newly permitted degree-eleven coefficients per orbit representative | Newly permitted degree-nine coefficients |
| --- | ---: | --- | --- |
| Critical isolates | 180 | \(542,370,458,2,2,2,258,2,1036,101,54\) | Not needed for this claim |
| Endpoint isolates | 180 | \(62,58,9,20,16,20\) | \(228,149,46,89,64,62\) |

All counts are positive. Thus none of the old 360 literal monomials is a common annihilator of the corresponding full \(H^0\)-invariant coefficient space. This does not prove that their spans become injective or that a global kernel decreases: new linear combinations can survive.

There is an actual positive quotient pairing preserving \(H^0\). Put

\[
\omega_C=\sum_{i=0}^4u_{i,i+1}u_{i+1,i},
\]

with cycle indices modulo five, and set

\[
\Theta=
\frac{\omega_C^2}{2}
\left[
\prod_{i=0}^4(u_{5\to i}+u_{6\to i})
+
\prod_{i=0}^4(u_{i\to5}+u_{i\to6})
\right].
\tag{11}
\]

This has 640 canonical monomials, each with coefficient \(+1\). Every term has zero free character and nonzero order-seven character, so (11) breaks exactly the finite component while preserving the connected torus and the graph symmetries.

The [exhaustive representative calculation](symmetry-breaking/connected-partner.py) tests every \(H^0\)-invariant degree-nine monomial disjoint from each of the six endpoint representatives. Its complement is a degree-twelve candidate partner. Requiring that partner to annihilate every invariant degree-ten and degree-eleven coefficient gives:

| Endpoint representative mask | Candidate coefficient count | Universal partner count |
| ---: | ---: | ---: |
| 4316026265 | 228 | 0 |
| 5440432645 | 149 | 1 |
| 5440449029 | 46 | 2 |
| 5442282006 | 89 | 0 |
| 5442284052 | 64 | 0 |
| 5442808336 | 62 | 0 |

After applying graph symmetries, there are 120 partner monomials. The [actual shared-coefficient pairing](symmetry-breaking/connected-rank.py), with [exact record](symmetry-breaking/connected-rank.json), has 80 nonzero isolate rows, and every partner column contains exactly one nonzero entry. It contains a signed diagonal \(80\times80\) minor. Because both sides are isotropic for the no-\(z\) coefficient \(\Theta\), the actual quotient has a nondegenerate 160-dimensional restriction.

The table also proves an exact limitation of this method. The space of cycles common to every invariant \(\beta\) is a coordinate monomial space: multiplication by one coefficient monomial sends the disjoint source monomials injectively to distinct output monomials, so cancellation cannot create another common cycle. Partners containing \(z\) cannot pair with \(z\alpha\). The exhaustive table therefore shows that, for arbitrary \(H^0\)-invariant \(\theta\), the pairing of the known 180 isolates with all universal \(\beta\)-cycle partners has rank at most 80. Formula (11) attains this maximum.

The other 100 isolates can still pair with cycles depending on the chosen \(\beta\). Their failure against universal partners is not a proof that they remain in the full endpoint kernel.

## Reproduction and continuation

The positive diagonal minor, relative-gain premises, and pure-\(\delta\) kernel certificate use only the Python standard library:

```sh
uv run research/syk-r-charge-concentration-2/work/symmetry-breaking/quotient-certificate.py
uv run research/syk-r-charge-concentration-2/work/symmetry-breaking/connected-complement.py
```

The connected-subgroup search and its actual pairing can be reproduced with:

```sh
uv run research/syk-r-charge-concentration-2/work/symmetry-breaking/connected-partner.py
uv run research/syk-r-charge-concentration-2/work/symmetry-breaking/connected-rank.py
```

The latter program includes a modular rank calculation, but its certified rank 80 follows already from an integral signed diagonal minor and 100 identically zero rows. No claim here depends on a probabilistic rank sample.

The useful new input is an explicit exterior coefficient acting injectively on all 180 known endpoint isolates in the actual quotient. The unresolved issue is an absolute bound on the remaining kernel, together with an upper bound on the critical dimension of an actual \(\beta\). A full invariant starting \(\theta_H\) plus the perturbation (1), or \(\beta\)-dependent partners while retaining \(H^0\), can use these certificates without inheriting the impossible no-\(z\) baseline target.
