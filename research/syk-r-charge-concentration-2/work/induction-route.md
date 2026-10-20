# Induction route

Date: 2026-10-20.

This route read [ENTRY.md](../ENTRY.md), the [specified proposition](../input/39-syk-r-charge-concentration.md), the current result ledger, and the [previous structural route](structural-route.md). It studies the full extension

\[
F=C+xA+yB+xyD,
\qquad
\deg C=q,\quad \deg A=\deg B=q-1,\quad\deg D=q-2,
\]

where \(q\) is odd. The resulting exact criterion retains the secondary term arising from the same actual coefficients. A small coefficient certificate shows that this term can supply three ranks while its first coefficient action vanishes identically. A separate character certificate excludes every single-bidegree tensor family from the current nonic and eleven-form odd-wall corank targets.

These results do not establish a new RC parameter or a universal induction. The formulas below have a complete direct derivation; they have not received a separate independent review.

## Exact transfer

Let \(E=\Lambda V\), with \(N=\dim V\) even, and suppose

\[
\operatorname{supp}H_C\subseteq[L,U],
\qquad
U-L=q-1,\qquad L+U=N.
\tag{1}
\]

Write auxiliary variables on the left. Direct exterior multiplication gives

\[
\begin{aligned}
F(a+xb+yc+xye)
={}&Ca+x(Aa-Cb)+y(Ba-Cc)\\
&+xy(Da+Ac-Bb+Ce).
\end{aligned}
\tag{2}
\]

Multiplication by the even forms \(A,B\) defines maps \(H_C^L\to H_C^U\). Put

\[
K=\ker(A:H_C^L\to H_C^U)
  \cap\ker(B:H_C^L\to H_C^U).
\tag{3}
\]

For \([a]\in K\), choose a closed representative \(a\in E^L\) and actual primitives

\[
Cb=Aa,\qquad Cc=Ba,
\qquad b,c\in E^{L-1}.
\tag{4}
\]

Then the secondary map is

\[
\kappa:K\longrightarrow H_C^{U-1},
\qquad
\kappa([a])=[Da+Ac-Bb].
\tag{5}
\]

This is a canonical linear map. Its displayed representative is closed, since

\[
C(Da+Ac-Bb)=ABa-BAa=0.
\]

Every change of primitive has the form \(b\mapsto b+C\xi\), \(c\mapsto c+C\eta\), because \(H_C^{L-1}=0\), and changes the expression by \(C(A\eta-B\xi)\). Replacing \(a\) by \(a+C\tau\) allows \(b\mapsto b+A\tau\), \(c\mapsto c+B\tau\), and changes the expression by \(-C(D\tau)\). Thus no quotient by an unspecified primitive ambiguity is needed. Without the lower vanishing, the natural target would instead be

\[
H_C^{U-1}/(AH_C^{L-1}+BH_C^{L-1}).
\]

Projection onto the coefficient without \(x,y\) induces an isomorphism

\[
H_F^L\cong\ker(\kappa:K\to H_C^{U-1}).
\tag{6}
\]

For surjectivity, a zero secondary class permits solving \(Ce=-(Da+Ac-Bb)\) in (2). For injectivity, if \(a\) is exact, first remove it by an \(F\)-boundary. The remaining \(b,c\) are exact because \(H_C^{L-1}=0\), and the final \(xy\)-coefficient is exact because \(H_C^{L-2}=0\).

The auxiliary-variable filtration gives

\[
\operatorname{supp}H_F\subseteq[L,U+2].
\tag{7}
\]

Top-wedge duality pairs its endpoints, since \(\dim(V\oplus\langle x,y\rangle)=L+U+2\). Therefore

\[
\boxed{\quad
\operatorname{supp}H_F\subseteq[L+1,U+1]
\quad\Longleftrightarrow\quad
\kappa\text{ is injective}.
\quad}
\tag{8}
\]

For fixed \(C,A,B\), the map in (5) is the sum of an actual multiplication action by \(D\) and a fixed secondary term. It is an affine family of constrained maps, not an arbitrary matrix family. In particular, the dimension of the target does not prove the existence of an injective choice.

## Complete cohomology polynomial

The same three-column filtration determines more than the endpoints. Let

\[
r_0=\operatorname{rank}\bigl((A,B):H_C^L\to(H_C^U)^{\oplus2}\bigr),
\qquad
s=\operatorname{rank}\kappa,
\qquad r=r_0+s.
\]

The first differential has ranks \(r_0\) on the arrows with total source degrees \(L\) and \(L+1\). Their ranks agree because the bilinear forms

\[
(a,a')\longmapsto\operatorname{top}(aAa'),
\qquad
(a,a')\longmapsto\operatorname{top}(aBa')
\]

have symmetry sign \((-1)^L\). The second differential has ranks \(s\) on the same two source degrees. No further differential exists, because there are only three auxiliary columns. Consequently

\[
P_F(t)
=(1+t)^2P_C(t)
-r(1+t)(t^L+t^{U+1}),
\qquad
r=h_C^L-h_F^L.
\tag{9}
\]

For completeness, the upper secondary arrow has target

\[
Q=H_C^U/(AH_C^L+BH_C^L).
\]

For \(v\in Z_C^{L+1}\), choose \(Cb_v=Av\), \(Cc_v=Bv\), and set

\[
\kappa_+([v])=[Dv+Ac_v-Bb_v]\in Q.
\]

The choices are harmless modulo the displayed quotient. One has \(Q\cong K^*\), and direct integration by parts in the exterior algebra gives

\[
\operatorname{top}(\kappa(a)v)
=(-1)^L\operatorname{top}(a\kappa_+(v)).
\tag{10}
\]

Thus the secondary ranks agree, justifying (9) without treating the two endpoint repairs as independent.

## Shear direction

Let \(\iota_v\) denote contraction by \(v\in V^*\). For a closed \(a\),

\[
(\iota_v C)a=C(\iota_v a).
\tag{11}
\]

Hence every coefficient \(A=\iota_v C\) acts trivially on \(H_C\). It can nevertheless contribute to the displayed secondary representative.

The precise constraint comes from a linear change of variables. Substitute

\[
z\longmapsto z+xv(z)+yw(z),\qquad z\in V.
\]

It sends \(C\) to

\[
C+x\iota_vC+y\iota_wC+xy\iota_w\iota_vC.
\]

Applying the opposite shear to a general \(F\) changes its coefficients to

\[
\begin{aligned}
A'&=A-\iota_vC,\\
B'&=B-\iota_wC,\\
D'&=D+\iota_w\iota_vC-\iota_wA+\iota_vB.
\end{aligned}
\tag{12}
\]

In particular,

\[
C+x\iota_vC+yB+xyD
\ \cong\
C+yB+xy(D+\iota_vB).
\tag{13}
\]

If both \(A=\iota_vC\) and \(B=\iota_wC\), the extension is equivalent to the restricted cone

\[
C+xy(D-\iota_w\iota_vC).
\tag{14}
\]

Thus contraction coefficients do not give new independent primary directions. If both first coefficients are of this type, they do not evade the restricted-cone obstructions in the earlier structural route. The meaningful first coefficient space is the quotient of \(\Lambda^{q-1}V\) by \(\iota_{V^*}C\), with the induced affine change of the secondary coefficient retained.

## Actual secondary rank

The [coefficient script](induction-route/secondary-certificate.py) and [exact record](induction-route/secondary-certificate.json) provide one small example in which the secondary map is essential for the chosen first coefficients.

Take \(q=3\), \(\dim V=8\), and integer forms \(C\in\Lambda^3V\), \(B\in\Lambda^2V\) specified by the saved seed and coefficient list. Put

\[
A=\iota_{e_1^*}C,\qquad D=0,\qquad F=C+xA+yB.
\]

The exact calculations are

\[
\begin{array}{c|c|c}
\text{map}&\text{field}&\text{rank}\\
\hline
C:E^0\to E^3&\mathbb F_{32003}&1\\
C:E^1\to E^4&\mathbb F_{32003}&8\\
C:E^2\to E^5&\mathbb F_{32003}&28\\
C+yB:\Lambda^3\mathbb Q^9\to\Lambda^6\mathbb Q^9
&\mathbb Q&80\\
F:\Lambda^3\mathbb F_{32003}^{10}\to
  \Lambda^6\mathbb F_{32003}^{10}
&\mathbb F_{32003}&119
\end{array}
\tag{15}
\]

The first three full-column-rank certificates lift to characteristic zero and, with duality, prove that \(H_C\) is supported in degrees \(3,4,5\). By (11), \(A\) acts identically as zero. The rational rank 80 gives

\[
\dim K=h_{C+yB}^3=\binom93-1-80=3.
\]

The last finite-field rank lifts to characteristic zero. Since the incoming line already forces rank at most \(120-1=119\), it proves \(H_F^3=0\). Equations (6)–(8) then give

\[
\operatorname{rank}\kappa=3,
\qquad
\operatorname{supp}H_F\subseteq[4,6].
\tag{16}
\]

This is an actual shared-coefficient secondary repair, even though \(D=0\) in the displayed coordinates. By (13), its effective secondary coefficient is \(\iota_{e_1^*}B\); it must not be counted as a freely chosen additional map.

The pair \((N,q)=(10,3)\) was already covered. The new point is the explicit separation between zero first action, a three-dimensional common first kernel, and nonzero actual secondary rank. Reproduce with:

```sh
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/induction-route/secondary-certificate.py --output /tmp/syk-secondary-certificate.json
```

## Single-bidegree obstruction

Consider an odd wall \(n=2p+q\) and a splitting

\[
V=U\oplus W,\qquad \dim U=m,
\qquad C\in\Lambda^aU\otimes\Lambda^{q-a}W.
\tag{17}
\]

This includes every coefficient transforming by a single character under a diagonal torus with exactly two distinct weights, after a change of basis. Put

\[
d_k=\binom mk\binom{n-m}{p-k},
\]

with out-of-range binomial coefficients zero. The square top-wedge pairing on \(\Lambda^pV\) pairs its \(U\)-degree \(k\) block only with

\[
\sigma(k)=m-a-k.
\]

Therefore every coefficient in (17), without any genericity or lower-exactness hypothesis, satisfies

\[
\operatorname{corank}(C:\Lambda^pV\to\Lambda^{p+q}V)
\ \ge\
\sum_k(d_k-d_{\sigma(k)})_+.
\tag{18}
\]

For \(p\) odd, a fixed block \(k=\sigma(k)\) is alternating and adds \(d_k\bmod2\) to this bound. Distinct blocks are counted once by the positive-part sum. The total source count is checked against \(\binom np\).

The [exhaustive integer script](induction-route/bigrading-certificate.py) and [complete census](induction-route/bigrading-certificate.json) cover every nonempty bidegree coefficient family for every nontrivial split at the two current odd-wall targets:

| \((n,q,p)\) | Number of split/bidegree families | Smallest forced raw corank | Minimizing \((m,a)\) |
| --- | ---: | ---: | --- |
| \((31,9,11)\) | 228 | 1,621,263 | \((10,3)\), \((21,6)\) |
| \((35,11,12)\) | 298 | 9,398,688 | \((16,5)\), \((19,6)\) |

In particular no such nonic coefficient can meet raw target 920, and no such eleven-form coefficient can meet raw target 595. The lower bounds are much larger than the full incoming dimensions, respectively \(\binom{31}{2}=465\) and \(35\). No physical multiplication matrix is constructed for this census.

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/induction-route/bigrading-certificate.py --output /tmp/syk-bigrading-certificate.json
```

The obstruction applies to one bidegree, not to a sum of several bidegrees. In particular it does not exclude a general extension (2), or root-torus families whose action has more than two distinct weights. A viable tensor induction at these odd walls must break the stated two-weight symmetry enough to remove the displayed imbalances.

## Remaining problem

The general two-variable induction now has one exact missing condition: prove that the actual affine secondary family in (5) is injective on the actual common first kernel (3). The example shows that omitting the secondary term can lose real rank. The shear formula prevents counting derivative coefficients as independent first actions. The census rules out a broad class of particularly simple tensor witnesses.

None of these statements bounds the common first kernel for the uncovered nonic or eleven-form case. No coefficient meeting the required odd-wall corank threshold has been obtained, and full RC remains unresolved.
