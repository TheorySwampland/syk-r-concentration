# Nonic finite wall obstruction

Status: the full \(G=(\mathbb F_2)^{11}\)-invariant nine-form family in the [finite character census](nonic-finite-character-census.md) is excluded, as is its larger \(G'=(\mathbb F_2)^{10}\)-invariant family obtained by removing spectator symmetry. Every coefficient in the larger family has

$$
h_C^{11}\ge515256.
$$

Its raw degree-eleven kernel is at least \(515721\): first on the established incoming-injection open, and then throughout the coefficient space by the closed rank condition proved below. This exceeds the sufficient raw-kernel target \(919\). The obstruction is universal within these coefficient families; it is not an inference from a random specialization. The spectator-one subspace first gives the smaller bound \(168336\), which explains the observed defects directly.

## Spectator reduction

Write

$$
V=W\oplus\langle x,y\rangle,\qquad \dim W=29,
$$

where \(x,y\) are the two spectator coordinates with the same nonzero spectator charge. The remaining spectator coordinate \(z\) lies in \(W\) and has charge zero. Spectator invariance forces every physical coefficient to have the form

$$
C=\beta+xy\gamma,\qquad
\beta\in\Lambda^9W,\quad \gamma\in\Lambda^7W.
$$

For spectator character one, every source vector has exactly one of \(x,y\). With \(L=E^{10}_{\chi}(W)\), its wall space is \(xL\oplus yL\). The term \(xy\gamma\) acts trivially there, and its alternating wall form has matrix

$$
A_\chi=
\begin{pmatrix}
0&B_\chi\\
-B_\chi^{\mathsf T}&0
\end{pmatrix},
\qquad
B_\chi(u,v)=\pm\operatorname{top}_{W}(u\beta v).
$$

Consequently

$$
\dim\ker A_\chi=2\dim\ker B_\chi.
$$

The harmless overall sign depends on the basis order. All subsequent zeros follow from local degree and charge, so this sign has no effect.

## Local degree cut

Take a character nonzero on exactly one of the two full Fano regions. On the other full Fano region, its character is zero. The zero-character exterior algebra of that seven-dimensional region has homogeneous dimensions

$$
A(t)=1+7t^3+7t^4+t^7.
$$

Its degree-one zero-character space is zero. Let \(R\) denote the character component in the other \(22\) coordinates, and split

$$
E^{10}_{\chi}(W)=T_0\oplus T_3\oplus T_4\oplus T_7,
\qquad
T_d=A^d\otimes R^{10-d}.
$$

In the local top-degree pairing, two source degrees \(d,e\) require coefficient degree \(7-d-e\). Every local component of \(\beta\) has character zero. Therefore:

* \(T_3\) pairs only with \(T_0\) and \(T_4\): pairing with \(T_3\) would require the absent invariant degree-one space, and pairing with \(T_7\) has excessive degree.
* \(T_7\) pairs only with \(T_0\).

Thus \(U=T_3\oplus T_7\) is mapped into \((T_0\oplus T_4)^*\), uniformly for every allowed \(\beta\). Rank-nullity gives

$$
\dim\ker B_\chi
\ge
\dim T_3+\dim T_7-\dim T_0-\dim T_4.
\tag{1}
$$

This is a constraint on the actual physical coefficient map, with its shared coefficients and exterior signs.

## Exact dimension

The nonzero-character full-region polynomial and the two projected-region polynomials are

$$
\begin{aligned}
M(t)&=t+3t^2+4t^3+4t^4+3t^5+t^6,\\
P_0(t)&=1+t+3t^2+11t^3+11t^4+3t^5+t^6+t^7,\\
P_1(t)&=2t+6t^2+8t^3+8t^4+6t^5+2t^6.
\end{aligned}
$$

If \(b\) projected regions have nonzero character, the remaining-coordinate polynomial is

$$
R_b(t)=M(t)P_1(t)^bP_0(t)^{2-b}(1+t).
$$

These are the local polynomials already retained in the [exact character record](nonic-finite-character-census.json). Extracting \(\dim T_d=[t^d]A(t)\,[t^{10-d}]R_b(t)\) gives:

| Case | \(\dim T_0\) | \(\dim T_3\) | \(\dim T_4\) | \(\dim T_7\) | Forced \(B\)-nullity | Character count |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 111 | 5068 | 9184 | 3976 | 16 | 156 | 84 |
| 121 | 4984 | 9744 | 4200 | 4 | 564 | 126 |

The character counts are

$$
2\cdot7\cdot2\cdot3=84,
\qquad
2\cdot7\cdot3^2=126.
$$

Both types have \(E^2_\chi(V)=0\). Hence none of these kernel dimensions is an incoming boundary. Summing (1), and using the two spectator halves, proves

$$
h_C^{11}
\ge
2\bigl(84\cdot156+126\cdot564\bigr)
=168336
$$

for every \(C\) in the invariant family. No generic-open intersection is needed for this lower bound: the same degree cut applies directly to every character of the two types.

The full incoming map is generically injective with dimension \(465\), by the [existing incoming proof](nonic-finite-character-census.md). On that open,

$$
\dim\ker(C:E^{11}\to E^{20})
\ge168336+465
=168801.
$$

This raw-kernel lower bound also holds for every coefficient in the smaller family: it is a Zariski-closed rank condition containing the dense incoming-injection open.

## Removal of spectator symmetry

Now remove the final spectator character and allow all three spectator coordinates freely. The coefficient space becomes

$$
\mathcal C'=(\Lambda^9V)^{G'},
\qquad G'=(\mathbb F_2)^{10}.
$$

It contains the previous \(G\)-invariant family. The two full and two projected Fano-region charges remain unchanged. The same local degree cut applies directly to the full degree-eleven alternating wall form: in the zero-character full region, \(T_3\oplus T_7\) pairs only with \(T_0\oplus T_4\).

Replace the remaining-coordinate polynomial by

$$
\widetilde R_b(t)=M(t)P_1(t)^bP_0(t)^{2-b}(1+t)^3,
$$

and use

$$
\dim T_d=[t^d]A(t)\,[t^{11-d}]\widetilde R_b(t).
$$

The resulting exact dimensions are:

| Nonzero full count | Nonzero projected count | \(\dim T_0\) | \(\dim T_3\) | \(\dim T_4\) | \(\dim T_7\) | Forced raw nullity | Incoming dimension | Character count |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 19560 | 39760 | 18592 | 100 | 1708 | 2 | 84 |
| 1 | 2 | 19272 | 41664 | 19488 | 48 | 2952 | 0 | 126 |

Subtracting at most the full degree-two source dimension in each character proves, for every \(C\in\mathcal C'\),

$$
h_C^{11}
\ge84(1708-2)+126\cdot2952
=515256.
$$

This does not require incoming injection. On the nonempty incoming-injection open, which persists from the smaller coefficient family,

$$
\dim\ker(C:E^{11}\to E^{20})
\ge515256+465
=515721.
$$

The condition that this raw kernel have dimension at least \(515721\) is Zariski closed: it is the vanishing of all minors of size \(\dim E^{11}-515721+1\) in the physical multiplication matrix. It holds on a nonempty open of the irreducible affine coefficient space \(\mathcal C'\), so it holds on all of \(\mathcal C'\). Thus the raw lower bound is universal as well, including coefficients with smaller incoming rank.

In particular, adding arbitrary terms that break only spectator parity cannot repair the failed construction. The full-Fano degree gap remains.

## Relation to the computation

The [stopped batch record](nonic-finite-batch.json) gives actual \(B\)-nullities \(156\) and \(564\) for the canonical cases \(111\) and \(121\), respectively. Thus the universal bounds in (1) are attained at the stored coefficient on these representatives. The degree cut was derived after these defects appeared; its proof is independent of their numerical values.

Other observed defects, including case \(101\), need no explanation to exclude this family. Within \(G\)-invariance, the uncomputed spectator-zero Schur blocks cannot repair the spectator-one kernels because spectator character is preserved. Even after allowing all spectator terms, the stronger degree cut above remains. The batch was stopped, and no further rank, seed scan, or retry is required.

The already successful physical block certificates and the exact star/Schur implementation remain valid reusable results. This obstruction concerns the chosen coefficient symmetry, not the full space of nonic coefficients or the RC statement.

The [single-Fano extension](nonic-single-fano-obstruction.md) shows that even one retained full Fano sign factor is fatal when every other coordinate is unrestricted: it forces \(h_C^{11}\ge239782\) and raw kernel at least \(240247\). Thus a future symmetry construction must remove both full Fano factors; changing only the other regions cannot suffice.
