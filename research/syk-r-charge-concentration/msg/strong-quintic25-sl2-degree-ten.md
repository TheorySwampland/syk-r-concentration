# Degree-ten exactness and a strong quintic seed on 25 variables

Date: 2026-10-07. Author: Lacia. Status: **the sole author calculation passed; independent physical reconstruction and fresh whole-source review are pending**. This source gives the complete mathematical implication of the retained witness and imports earlier accepted results at their reviewed scope. Its new conclusions are not promoted before the complete retained-witness and whole-source reviews pass. No new physical rank calculation, certificate replay, compilation, or candidate selection was performed in assembling this source; the numerical table below transcribes existing author metadata.

## Result and remaining certificate premise

Let $V=\operatorname{Sym}^{24}(\mathbb Q^2)$ and let $C=C_0+C_1+C_2+C_3+C_4$ be the fixed rational invariant quintic defined below. The retained author calculation reports

$$
\operatorname{rank}(C\wedge-:\Lambda^{10}V\longrightarrow\Lambda^{15}V)=3,215,631,
\qquad H_C^{10}=0.
\tag{1}
$$

The new finite evidence consists of 75 complete highest-vector banks and their physical Gram matrices, all reported nonsingular modulo the fixed prime $p=65521$. The independent check must verify every retained highest-weight equation, reconstruct every physical Gram entry, and verify every exact determinant. The proof below explains why these checks imply (1) over $\mathbb Q$; no modular semisimplicity assumption is needed.

Once that evidence and this proof are accepted, the conclusions are:

* There is a nonempty open in the full 25-variable quintic coefficient space consisting of strong quintics, with cohomology supported in $[11,14]$.
* There is an actual strong quintic $D$ on 25 variables and a rank-24 quadratic $L$ such that $L:H_D^{11}\hookrightarrow H_D^{13}$. This is a depth-one pair on the same coefficient.
* The accepted actual thirteen- and fifteen-variable port theorems give new quintic GCW and hence RC at $N=38,40,53,55$.
* Combining those dimensions with the previously accepted finite range gives quintic RC for every $5\le N\le41$ and additionally $N=43,45,47,49,51,53,55$. The first remaining quintic gap in this finite coverage is $42$.

The strong coefficient $D$ is obtained by full-space open intersection and need not be the invariant witness $C$. No vanishing in degrees six through nine is newly asserted for this fixed $C$. The finite port construction does not prove an infinite quintic range or universal RC.

## Complex and rational coefficient

For an odd form $A\in\Lambda^5W$, use the actual exterior differential

$$
d_A^r:\Lambda^rW\longrightarrow\Lambda^{r+5}W,
\qquad x\longmapsto A\wedge x,
\qquad
H_A^r=\ker d_A^r/\operatorname{im}d_A^{r-5}.
\tag{2}
$$

Oddness gives $A^2=0$. All references to exactness retain the incoming image in (2). The top exterior pairing gives $H_A^r\cong(H_A^{\dim W-r})^*$. Closed quintic GCW means support in the integer interval

$$
\left[\left\lceil\frac{\dim W-5}{2}\right\rceil,
\left\lfloor\frac{\dim W+5}{2}\right\rfloor\right].
\tag{3}
$$

For $\dim W=2m+3$, strong support is $[m,m+3]$. The fixed baseline's GCW-to-RC implication is used without changing its zero-index clause.

Put $R=\mathbb Z_{(65521)}$ and use the polynomial basis

$$
e_i=x^{24-i}y^i,\quad 0\le i\le24,\qquad
Ee_i=i e_{i-1},\quad Fe_i=(24-i)e_{i+1}.
\tag{4}
$$

The operators extend as degree-zero derivations of the exterior algebra. A basis $r$-tuple has spin weight $12r-\sum i$; the Cartan eigenvalue is twice that weight.

The accepted [product source](strong-quintic25-sl2-product.md) and its [complete review](strong-quintic25-sl2-product-review.md) specify the entire invariant quintic space by the integer raising matrix from weight-zero quintics to weight one. Weight-zero coordinates are the 1,394 increasing five-tuples of index sum 60, in lexicographic order. The normalized rational kernel chart has free coordinate positions

$$
1333,\ 1369,\ 1376,\ 1391,\ 1393
\tag{5}
$$

with zero-based indexing. Its fixed pivot determinant reduces to $39434\ne0\pmod {65521}$. For $a=0,\ldots,4$, $C_a$ is the unique vector in that rational kernel whose five free coordinates are the $a$th standard basis vector. Thus the chart and each $C_a$ are defined over $R$. Weight-zero highest vectors are $SL_2$-invariants in characteristic zero. This defines

$$
C=\sum_{a=0}^4C_a\in(\Lambda^5V)^{SL_2}
\tag{6}
$$

as an actual rational form, without replacing it by an arbitrary lift of modular coefficients. Its five free coordinates are all one, so $C\ne0$. The complete reduced coefficient vector, encoded as 1,394 little-endian uint32 values, has SHA-256 `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`. It has 1,392 nonzero modular coefficients; that count is not a claim about its exact rational support.

The accepted [degree-five theorem](strong-quintic25-sl2-degree-five.md) and [whole review](strong-quintic25-sl2-degree-five-review.md) apply to precisely (6). They prove

$$
\ker d_C^5=\mathbb QC,
\qquad \operatorname{rank}d_C^5=\binom{25}{5}-1=53,129.
\tag{7}
$$

Their physical maps and certificates are imported, not replayed. Consequently the actual degree-ten incoming space is

$$
I_C=C\Lambda^5V,\qquad \dim I_C=53,129,
\qquad I_C\subseteq\ker d_C^{10}.
\tag{8}
$$

## Highest-weight target

Let $D_j=\operatorname{Sym}^{2j}(\mathbb Q^2)$, and let $m_{r,j}$ denote its multiplicity in $\Lambda^rV$. The accepted character data and degree-five theorem give

$$
b_j=m_{5,j}-\delta_{j0},\qquad n_j=m_{10,j}-b_j,
\qquad w_j=\sum_{\ell\ge j}m_{10,\ell}.
\tag{9}
$$

Here $b_j$ is the actual incoming multiplicity in (8), not a guessed boundary dimension. The raw weight-$j$ space $T_j\subset\Lambda^{10}V$ has dimension $w_j$ and basis the increasing ten-tuples $I$ with $\sum I=120-j$. The rational highest-weight space

$$
S_j=\ker(E:T_j\longrightarrow T_{j+1})
\tag{10}
$$

has dimension $m_{10,j}$. The complete accepted dimensions and their per-spin incoming terms are retained in the frozen plan and every block record. Their totals are

$$
\sum_j n_j=69,529,
\qquad
\sum_j(2j+1)n_j=3,215,631
=\binom{25}{10}-53,129,
\qquad \binom{25}{10}=3,268,760.
\tag{11}
$$

There are 75 active spins, $j=0,1,\ldots,73,75$. Spin 74 has zero highest multiplicity, although its one-dimensional raw weight space is retained when applying the operators. The largest $n_j$ is 2,305 at spin 19; $w_j\le70,922$. No target highest-weight basis or full complement to $I_C$ is required.

## Fixed candidate and projector

Before the author run, exactly $n_j$ integer raw vectors $v_{j,a}$ were fixed for each active $j$, $0\le a<n_j$. Their bytes are SHAKE256 of the ASCII string

```text
syk-r-charge-concentration/strong-quintic25/p10-dense-v1/all-ones
```

followed by one NUL byte, uint32 little-endian $j$, and uint32 little-endian $a$. Request $2w_j$ bytes. Consecutive pairs are interpreted as unsigned little-endian uint16 values and reduced to their canonical representatives in $0,\ldots,65520$, in the raw lexicographic row order. This specifies actual integer vectors; there is no independence assumption or later candidate search.

On $T_j$, define the rational extremal projector

$$
P_j=\sum_{k=0}^{75-j}
\frac{(-1)^kF^kE^k}{k!(2j+2)_k},
\qquad (2j+2)_k=\prod_{t=0}^{k-1}(2j+2+t).
\tag{12}
$$

Every denominator factor is at most 150, hence a unit in $R$. On weight $j$,

$$
EF^kE^k=F^kE^{k+1}+k(2j+k+1)F^{k-1}E^k.
\tag{13}
$$

Successive terms in $EP_j$ cancel using the coefficients in (12), and $E^{76-j}=0$ because the largest spin in $\Lambda^{10}V$ is 75. Thus $EP_j=0$, and $P_j$ fixes every vector annihilated by $E$. These are identities over $R$ and remain valid after reduction modulo $p$.

The author generator computes the reductions of $P_jv_{j,a}$ and saves the complete matrix $\overline H_j$ in column order. Every equation $E\overline H_j=0$ is checked. A physical witness can be verified independently without replaying those original projector chains: take the canonical integer lift $\widetilde H_j$ of the retained bank and set

$$
H_{j,\mathbb Q}=P_j\widetilde H_j.
\tag{14}
$$

Once the complete retained equation $E\overline H_j=0$ has been independently checked, (12) implies that (14) is a rational highest-weight bank over $R$ reducing exactly to $\overline H_j$. It need not equal the original projected integer seeds over $\mathbb Q$; the identical modular bank suffices for the rational determinant witness. Compliance with the fixed seed is separately established by the complete author-source audit and the bound execution provenance. Highest-weight equations alone do not certify seed compliance.

## Literal physical pairing

Normalize the top coordinate by $[e_0\wedge\cdots\wedge e_{24}]_{\mathrm{top}}=1$, and define

$$
A_C(x,y)=[Cxy]_{\mathrm{top}},
\qquad We_i=(-1)^i e_{24-i}.
\tag{15}
$$

The Weyl element satisfies $W^2=1$, $\det W=1$, and $WC=C$. The form $A_C$ is symmetric on degree-ten inputs, and its radical is exactly $\ker d_C^{10}$ by the perfect pairing between $\Lambda^{15}V$ and $\Lambda^{10}V$. Weyl invariance gives

$$
A_C(y,Wx)=A_C(Wy,x)=A_C(x,Wy),
\tag{16}
$$

so the raw weight-$j$ matrix

$$
M_j(I,J)=[C\,e_I\,We_J]_{\mathrm{top}}
\tag{17}
$$

is symmetric. These are symmetric pairings, not alternating pairings; a zero diagonal on raw exterior monomials does not impose an even-rank restriction.

For an increasing ten-tuple $J$ of weight $j$, let $\rho(J)$ be its reflected indices $24-i$, restored to increasing order. Then

$$
We_J=(-1)^{\sum J+45}e_{\rho(J)}=(-1)^{j+1}e_{\rho(J)}.
\tag{18}
$$

If $I\cap\rho(J)\ne\varnothing$, (17) vanishes. Otherwise the unique complementary quintic support is

$$
S=\{0,\ldots,24\}\setminus(I\cup\rho(J)).
\tag{19}
$$

It has index sum 60. Write $\operatorname{inv}(S,I)=|\{(s,i):s>i\}|$. Sorting the ordered concatenation $(S,I,\rho(J))$ contributes exponent $\operatorname{inv}(S,I)+75-j$; the Weyl exponent adds $j+1$. Hence the literal entry is simply

$$
M_j(I,J)=(-1)^{\operatorname{inv}(S,I)}C_S.
\tag{20}
$$

There is one complementary coefficient per entry. Formula (20), the fixed basis, and the retained banks specify the physical Gram matrices without an unspecified equivariant normalization:

$$
\overline B_j=\overline H_j^{\mathsf T}\,\overline M_j\,\overline H_j
\quad\text{over }\mathbb F_{65521}.
\tag{21}
$$

The raw kernels and complete Grams were checked symmetric before exact modular determinant elimination. The Gram triangle was saved before elimination, together with every pivot value and ordered row transposition. The retained matrices are restrictions to the prescribed candidate spans; their independence modulo the incoming radical is a consequence of nonsingularity, not an input.

## Complete author determinant record

The table transcribes each completed author block JSON. All required determinants are reported nonzero; independent reconstruction of the complete corresponding matrices and determinants is pending. The bound artifact index identifies every block record, mask bank, highest-vector bank, and Gram triangle by byte length and SHA-256.

| Spin $j$ | Required order $n_j$ | Author $\det\overline B_j\pmod {65521}$ |
| ---: | ---: | ---: |
| 75 | 1 | 26676 |
| 73 | 1 | 22296 |
| 72 | 1 | 32334 |
| 71 | 2 | 49057 |
| 70 | 2 | 48541 |
| 69 | 4 | 32434 |
| 68 | 4 | 28224 |
| 67 | 7 | 37311 |
| 66 | 8 | 14922 |
| 65 | 12 | 4306 |
| 64 | 13 | 14195 |
| 63 | 20 | 57815 |
| 62 | 22 | 27539 |
| 61 | 31 | 63492 |
| 60 | 36 | 42202 |
| 59 | 47 | 22394 |
| 58 | 54 | 47568 |
| 57 | 71 | 35084 |
| 56 | 80 | 47450 |
| 55 | 102 | 62475 |
| 54 | 116 | 10439 |
| 53 | 143 | 50054 |
| 52 | 162 | 63417 |
| 51 | 198 | 12051 |
| 50 | 220 | 14207 |
| 49 | 265 | 15955 |
| 48 | 296 | 25581 |
| 47 | 348 | 31049 |
| 46 | 385 | 9656 |
| 45 | 450 | 47909 |
| 44 | 492 | 23366 |
| 43 | 567 | 44920 |
| 42 | 619 | 52777 |
| 41 | 702 | 1227 |
| 40 | 761 | 50789 |
| 39 | 857 | 30693 |
| 38 | 918 | 60530 |
| 37 | 1023 | 37649 |
| 36 | 1092 | 18098 |
| 35 | 1201 | 55358 |
| 34 | 1271 | 5796 |
| 33 | 1389 | 27459 |
| 32 | 1455 | 23126 |
| 31 | 1574 | 37888 |
| 30 | 1640 | 22698 |
| 29 | 1754 | 17681 |
| 28 | 1812 | 14515 |
| 27 | 1925 | 45157 |
| 26 | 1967 | 46690 |
| 25 | 2071 | 63006 |
| 24 | 2101 | 64133 |
| 23 | 2187 | 59085 |
| 22 | 2197 | 19427 |
| 21 | 2271 | 34521 |
| 20 | 2253 | 5894 |
| 19 | 2305 | 63994 |
| 18 | 2265 | 30372 |
| 17 | 2289 | 23986 |
| 16 | 2220 | 37301 |
| 15 | 2223 | 27644 |
| 14 | 2118 | 14744 |
| 13 | 2095 | 53509 |
| 12 | 1966 | 13552 |
| 11 | 1910 | 52756 |
| 10 | 1752 | 38105 |
| 9 | 1677 | 29143 |
| 8 | 1487 | 17586 |
| 7 | 1389 | 41195 |
| 6 | 1182 | 18071 |
| 5 | 1060 | 14522 |
| 4 | 834 | 63820 |
| 3 | 703 | 44864 |
| 2 | 459 | 12348 |
| 1 | 319 | 43005 |
| 0 | 76 | 43235 |

The run visited these blocks in the displayed descending order. It used precisely the prescribed 69,529 candidates, with no replacement, extra candidate, coefficient change, prime change, or second author execution.

## Rational rank conclusion

Assume the independent reconstruction validates every retained highest-weight equation and (21), with the nonzero determinants just recorded. Apply the rational lift (14), and form

$$
B_{j,\mathbb Q}(a,b)
=[C\,h_{j,a}\,Wh_{j,b}]_{\mathrm{top}},
\tag{22}
$$

where $h_{j,a}$ are the columns of (14). All its entries lie in $R$, and its reduction is exactly (21). Therefore $\det B_{j,\mathbb Q}\ne0$.

If a linear combination of the $h_{j,a}$ were killed by $d_C^{10}$, its pairing with every $Wh_{j,b}$ would be zero. Nonsingularity of (22) forces all coefficients to vanish. Thus $d_C^{10}$ has at least $n_j$ independent highest-weight images of spin $j$. Over $\mathbb Q$, equivariance and complete reducibility give

$$
\operatorname{rank}_{\mathbb Q}d_C^{10}
\ge\sum_j(2j+1)n_j=3,215,631.
\tag{23}
$$

Conversely (8) gives

$$
\operatorname{rank}_{\mathbb Q}d_C^{10}
\le\dim\Lambda^{10}V-\dim I_C=3,215,631.
\tag{24}
$$

The bounds coincide. Hence the kernel has dimension exactly $53,129$ and equals the actual included subspace $I_C$. This proves (1), including its incoming boundary. Equivalently each spin reaches the quotient dimension $m_{10,j}-b_j$. This is a characteristic-zero representation argument applied to rational lifts; no decomposition or semisimplicity assertion for a modular representation is used. Duality also gives $H_C^{15}=0$.

## Full coefficient-space strong open

Work now over $\mathbb C$ in the irreducible affine space $\mathcal A=\Lambda^5\mathbb C^{25}$. For every actual coefficient $D$,

$$
h_D^{10}=\binom{25}{10}-\operatorname{rank}d_D^5-\operatorname{rank}d_D^{10}.
\tag{25}
$$

The adjacent rank sum is lower semicontinuous and never exceeds the chain-space dimension. Its maximal value $\binom{25}{10}$ therefore defines an open condition. The rational witness (1) makes this full-space open nonempty once its certificate is accepted.

The accepted [GCW25 theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md) and [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) independently supply a nonempty open in the same $\mathcal A$ with support in $[10,15]$, including every lower vanishing through degree nine. The two opens intersect. At an intersection point, (25) and duality remove degrees ten and fifteen, leaving support in $[11,14]$. This proves existential strong25.

The intersection takes place in the full affine coefficient space, not inside the five-dimensional invariant family. The point may change from $C$ to $D$. No degree-six, seven, eight, or nine rank calculation for the fixed invariant $C$ is needed or inferred.

## Same-coefficient depth one

The accepted [common seed bridge](common-degree-ten-seed-bridge.md) and its [whole review](common-degree-ten-seed-bridge-review.md) are applied at $q=5$ only. Their old premise is the already accepted strong quintic on 21 variables with a rank-20 quadratic $L_0:H^9\hookrightarrow H^{11}$. Adjoin a four-dimensional symplectic spectator factor and fix $L=L_0+\omega$, of rank 24.

The bridge's reviewed depth-inheritance calculation gives a nonempty full coefficient-space weighted-cone vanishing open for this fixed $L$. Its cutoff is $d+2h=2+2=4=q-1$. The exact cone for an odd formal variable $\eta$ of degree three has

$$
0\longrightarrow\operatorname{coker}(L:H_D^6\longrightarrow H_D^8)
\longrightarrow H_{D+\eta L}^{11}
\longrightarrow\ker(L:H_D^{11}\longrightarrow H_D^{13})
\longrightarrow0.
\tag{26}
$$

At the accepted spectator point the bridge supplies the kernel vanishing, while the cokernel lies below the actual old bottom nine. This proves that the weighted vanishing open is nonempty before invoking any strong25 assumption. Intersect that full-space open with the strong25 open just obtained. On their intersection the cokernel in (26) is still zero, and the same actual pair $(D,L)$ satisfies

$$
\operatorname{supp}H_D\subseteq[11,14],
\qquad L:H_D^{11}\hookrightarrow H_D^{13},
\qquad \operatorname{rank}L=24.
\tag{27}
$$

Duality gives the companion surjection $L:H_D^{12}\twoheadrightarrow H_D^{14}$. Width-three support gives $\ell^2=0$ on all $H_D$, where $\ell=\mu_L$. The degree-11 Euler index is nonzero, so the actual bottom is 11; explicitly its dimension is $2,250,000$. No port on the original invariant witness $C$ is asserted. The accepted depth and old-seed certificates are not rereviewed or replayed here.

## Actual port and inherited quadratic

Two accepted actual auxiliary triples are used. For $s=5,6$, let $X_s$ have dimension $2s+3$ and choose

$$
E_s\in\Lambda^5X_s,\qquad P_s\in\Lambda^3X_s,\qquad K_s\in\Lambda^2X_s.
\tag{28}
$$

The same $E_s$ is strong with support $[s,s+3]$; writing $V_i=H_{E_s}^{s+i}$, the actual exterior actions satisfy

$$
p=\mu_{P_s}:V_0\xrightarrow{\sim}V_3,
\qquad k=\mu_{K_s}:V_0\hookrightarrow V_2,
\qquad k^2=0\text{ on all }H_{E_s}.
\tag{29}
$$

The profiles are $(1000,1625,1625,1000)$ for $s=5$ and $(3625,5875,5875,3625)$ for $s=6$. These are actual cubic and quadratic multipliers on the same auxiliary coefficient, not arbitrary maps of graded vector spaces. The thirteen-variable premise, including its mandatory tensor-table correction, is imported through the accepted common seed bridge. The fifteen-variable premise is accepted in upstream RESULTS215–216 and is used through the complete [fifteen-port transfer theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-oct4.md) and its [full fresh review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-full-fresh-review-20261004.md). Those frozen documents retain historical conditional wording; the actual premise was subsequently accepted. No new or repeated verification of a nested port certificate is made here.

For completeness, the exact inherited statement needed for a second block is as follows. Suppose an actual old $(D,L)$ has nonzero bottom $U^r$ in $U=H_D$, with $\ell:U^r\hookrightarrow U^{r+2}$ and $\ell^2=0$ on all $U$. For generic finite nonzero $\lambda$, form the ordinary exterior quintic and quadratic

$$
F_\lambda=D+E_s+\lambda LP_s,
\qquad Q=L+K_s.
\tag{30}
$$

The accepted normalized first transfer gives exactly $E_s+\lambda\ell P_s$ on $U\otimes\Lambda X_s$ and takes the ordinary $Q$ action to $\ell+K_s$. The second transfer has no higher differential term because $\ell^2=0$, and gives the exact model

$$
(U\otimes H_{E_s},\ d_\lambda=\lambda\ell\otimes p).
\tag{31}
$$

The transferred ordinary quadratic retains both corrections:

$$
q_\lambda=1\otimes k+\ell\otimes(1+\lambda X),
\qquad X=-\pi K_shP_si-\pi P_shK_si,
\tag{32}
$$

for a normalized contraction $(i,\pi,h)$ of the $E_s$ complex. Thus one must not replace the actual action by $\ell+k$ at a general nonzero parameter. Put $A_\lambda=1+\lambda X$ and $Y_\lambda=kA_\lambda+A_\lambda k$. Then $q_\lambda^2=\ell\otimes Y_\lambda$. Any degree-two $Y$ on the four-degree auxiliary cohomology has only components $Y_{02},Y_{13}$. The degree-minus-one map

$$
h_Y|_{V_3}=Y_{02}p^{-1},\qquad
h_Y|_{V_1}=p^{-1}Y_{13},\qquad
h_Y|_{V_0\oplus V_2}=0
\tag{33}
$$

satisfies $ph_Y+h_Yp=Y$. With the graded tensor convention,

$$
d_\lambda(\lambda^{-1}1\otimes h_{Y_\lambda})
+(\lambda^{-1}1\otimes h_{Y_\lambda})d_\lambda
=\ell\otimes Y_\lambda=q_\lambda^2.
\tag{34}
$$

Consequently the actual ordinary $Q^2$ is zero on all output cohomology. Its exterior four-form need not be zero.

The tensor bottom $r+s$ is killed by the injection $\ell\otimes p$. The complete next cohomology is

$$
H_{F_\lambda}^{r+s+1}
=(U^r\otimes V_1)\oplus
\bigl(\ker(\ell:U^{r+1}\to U^{r+3})\otimes V_0\bigr).
\tag{35}
$$

There is no incoming boundary, since its source lies below the tensor bottom. The first summand is nonzero, so $r+s+1$ is the actual new bottom. On the fixed cohomology of $d=\ell\otimes p$, the constant term $q_0=\ell+k$ detects the first summand by its $U^{r+2}\otimes V_1$ component and, after that summand vanishes, the second by its $U^{r+1}\otimes V_2$ component. The target degree also has no incoming boundary. Thus $q_0$ is injective there. Polynomial dependence in (32) makes this injection persist at generic finite nonzero $\lambda$ on the same actual $(F_\lambda,Q)$. This evaluates a polynomial operator on the fixed nonzero-parameter model, not the larger physical cohomology at $\lambda=0$.

Equations (31)–(35) state and specialize the already reviewed inheritance theorem. They preserve the same ordinary quadratic, its bottom injection, and its cohomological square zero at each step; intermediate outputs need not be strong.

## Finite dimension consequence

Start with (27), so $m=r=11$ and the seed dimension is $2m+3=25$. For one port, the initial support is $[m+s,m+s+6]$. The only nonzero model blocks are

$$
H_D^m\otimes V_0\longrightarrow H_D^{m+2}\otimes V_3,
\qquad
H_D^{m+1}\otimes V_0\longrightarrow H_D^{m+3}\otimes V_3.
\tag{36}
$$

The first is injective and the second is surjective by (27), its dual, and (29). Thus both outer degrees disappear, giving $[m+s+1,m+s+5]$. For $s=5$ this is $[17,21]$ on 38 variables, the reviewed common-bridge consequence. For $s=6$ it is $[18,22]$ on 40 variables. Both are exactly the integer closed windows (3).

One free spectator on either even output multiplies cohomology by $1+t$, preserving GCW. The inherited actual quadratic also permits the three-variable form $F_\lambda+xyzQ$: two insertions vanish by auxiliary degree, so its exact transferred differential is $xyz\mu_Q$. Bottom injectivity and duality remove the two outer degrees. This gives the corresponding three-variable extensions without assuming the even output is strong.

For two port blocks, choose each new finite nonzero parameter after fixing the preceding actual pair. If $a$ thirteen-variable blocks and $b$ fifteen-variable blocks have been appended, the accepted inheritance theorem gives dimension and nonzero endpoints

$$
N=2m+3+13a+15b,
\qquad \text{bottom}=m+6a+7b,
\qquad \text{top}=m+3+7a+8b.
\tag{37}
$$

At $m=11$, the complete one- and two-block specialization is:

| Actual construction from the strong25 pair | Dimension | Closed support | Status relative to the accepted range |
| --- | ---: | --- | --- |
| One 13-variable port | 38 | $[17,21]$ | New |
| That even output plus one spectator | 39 | $[17,22]$ | Already accepted |
| That even output plus $xyzQ$ | 41 | $[18,23]$ | Already accepted |
| One 15-variable port | 40 | $[18,22]$ | New |
| That even output plus one spectator | 41 | $[18,23]$ | Already accepted |
| That even output plus $xyzQ$ | 43 | $[19,24]$ | Already accepted |
| Two 13-variable ports | 51 | $[23,28]$ | Already accepted |
| One 13-variable and one 15-variable port | 53 | $[24,29]$ | New |
| Two 15-variable ports | 55 | $[25,30]$ | New |

Each actual witness yields a nonempty full coefficient-space GCW open by cohomology upper semicontinuity. The fixed GCW-to-RC implication then gives RC at that dimension, with its actual incoming boundaries and zero-index convention. Upstream accepted RESULTS216 already supplies every $5\le N\le37$ and $N=39,41,43,45,47,49,51$. The new dimensions are therefore exactly

$$
\boxed{N=38,40,53,55},
\qquad
\boxed{5\le N\le41\quad\text{or}\quad N\in\{43,45,47,49,51,53,55\}}.
\tag{38}
$$

The second box is the combined finite quintic coverage, contingent on acceptance of the new degree-ten witness and this argument. It leaves 42 as the first gap. For the same updated-quadratic construction, the actual bottom in (37) minus the required closed-window bottom is $1-\lceil(a+b)/2\rceil$. It is negative for three or more blocks, with genuinely nonzero bottom cohomology. Hence these formulas authorize the one- and two-block conclusions, not unrestricted iteration. They do not imply a general obstruction to other constructions.

## Exact arithmetic and measured run

The source audit and its bounded revision review cover the fixed mathematical and arithmetic paths. The executed binary uses explicit full-binary64 AArch64 FMA with canonical nonnegative residues, four workers, no fast-math, and round-to-nearest. In both physical contractions, every product and partial sum is an exactly represented integer, since

$$
70,922\cdot65,520^2=304,458,954,508,800<2^{49}<2^{53}.
\tag{39}
$$

The intermediate $M_jH_j$ is reduced to canonical residues before $H_j^{\mathsf T}(M_jH_j)$. Integer conversion and modular remainder are exact. Determinants use exact modular elimination, not a floating determinant or tolerance test. The audited source fixes the signs, coefficients, projector denominators, complete checks, and residue ranges; symmetry or sampled numerical checks alone are not the arithmetic justification.

Root authorized and launched the sole author run with the existing reviewed binary and exact contract digest. It began at 2026-10-07 08:10:39 UTC and finished at 08:22:51 UTC, with subprocess exit zero and runner status `generator_success`. The prescribed rule was to stop on the first failed binding, consistency check, or determinant, preserving all evidence and making no automatic retry or change. No failure branch or alternate recipe was entered. The runner's structural gate passed for all 75 blocks and all 301 generator files before assigning success. That gate checks metadata, sizes, and internal consistency; it does not replace the independent reconstruction.

The following are retained author observations, not extrapolated runtime estimates:

| Recorded quantity | Value |
| --- | ---: |
| Completed blocks | 75 |
| Fixed candidate vectors | 69,529 |
| Weighted outgoing-rank target reported reached | 3,215,631 |
| Projector plus complete $EH$ sparse updates | 398,004,668,732 |
| Projector scalar-combination entries | 34,834,054,407 |
| Sparse physical image updates | 197,444,580,982 |
| Logical full Gram multiply-accumulates | 4,579,760,435,623 |
| Gather-operator nonzero entries | 19,612,560 |
| Basis/index/operator allocated bytes | 310,878,640 |
| Generator elapsed seconds | 724.471324458 |
| Wrapper elapsed seconds | 731.567 |
| Peak resident bytes | 2,774,614,016 |
| Complete binary certificate bytes | 10,306,269,172 |

Each active spin retains its raw masks, complete uint32 highest-vector bank, upper Gram triangle, and JSON record. All binary files are little-endian; $H$ is column-major, and the Gram triangle uses increasing row then column at or above the diagonal. The aggregate retained banks contain 2,516,169,063 highest-vector residues and 58,728,390 Gram-triangle residues. The index binds every one of the 301 generator files; the external run record binds that index and the complete log. No large binary bank was read or rehashed in writing this proof.

## Artifact and source binding

The direct run and implementation identities are below. Hashing these source/JSON/log files is metadata inspection, not a physical arithmetic replay. The contract and index additionally contain all 18 bound source/report identities, eight accepted input identities, both frozen plan hashes, the complete fixed recipe, and the per-artifact byte lengths and hashes. Thus the one index digest binds the entire retained binary and block-record package rather than only its summary.

| Artifact | SHA-256 |
| --- | --- |
| [Author run record](strong-quintic25-sl2-degree-ten-run.json) | `f84ec409f632b3ac7bda263839d4609e413f8ad86d42d5d85765c6b2315d00e8` |
| [Complete author log](strong-quintic25-sl2-degree-ten-run.log) | `aaf9b0d55a5a21ad5aba6f40e4fa5aacc6fc83c279612ae145925acd6573c411` |
| [Author final summary](strong-quintic25-sl2-degree-ten-artifact/generator-certificate.json) | `a54f52e66360afeba1ca44fc4ba04c5ed8499b2504327d9af521526971cbbb4e` |
| [Complete artifact index](strong-quintic25-sl2-degree-ten-artifact/certificate-index.json) | `9ca492657a41426de3fdff84b1e18d5f1a96ee0ef03356853821c38124ebc7df` |
| [Executed generator source](strong-quintic25-sl2-degree-ten.cpp) | `1384e4bdee01297de903dbe3d2b7e6e98b4e7beca93414f2e152dadc44189558` |
| [Executed runner source](strong-quintic25-sl2-degree-ten.py) | `144b85aa5bd7d97a7ab4d0f47813289acfa28695b0698a3298d11ec907f054f2` |
| [Binary64 backend](strong-quintic25-sl2-degree-ten-backend.hpp) | `c12a5f64f41e1330bbd3e4973edfec25e4f46e3c13b12eae2665a756f9311cea` |
| [Projector implementation](strong-quintic25-sl2-degree-ten-projector.hpp) | `59e4d3eeb71953bb1d16fd9c736b4cd04705307fd113b3aad06452571f5d1936` |
| [SHAKE implementation](strong-quintic25-sl2-degree-ten-shake.hpp) | `ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210` |
| [Frozen mathematical plan](strong-quintic25-sl2-degree-ten-plan.md) | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| [Frozen dimensions and recipe](strong-quintic25-sl2-degree-ten-plan.json) | `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549` |
| [Execution contract](strong-quintic25-sl2-degree-ten-execution-contract.md) | `71bb5fc378f9ac6b01472ccbb33723bbf91a46c2ee8e396348c9de0a43e089cf` |
| [Complete contract binding](strong-quintic25-sl2-degree-ten-execution-contract.json) | `f601c90a74ee250cec3c3e5c0291d69cdfcce30487610f65c502f2c72acb4279` |
| [Executed build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) | `dfc7d5fe7612e47dd7a7e081782c2c0d4ed244486d96cafa8bf454f35f853bcd` |
| [Original whole-source audit](strong-quintic25-sl2-degree-ten-source-review.md) | `ffa1837f882bf6d2bac79e5ab89b982aafe9888bc780196290cffa4fade39f99` |
| [Final bounded revision review](strong-quintic25-sl2-degree-ten-source-revision-review.md) | `5809817cb33bceab8de23f6cb78ee053e772594e4caf430a87c8c56c41a7e273` |
| [Original implementation provenance](strong-quintic25-sl2-degree-ten-revision-history.json) | `f4e7fb28c28f5064fe00c93318608a55a3d816c61a202b31bf7a87e2b357f721` |
| [Root execution and audit decision](strong-quintic25-sl2-degree-ten-root-authorization.md) | `0cfb5ee281857a5ac0bdbd479eab52c334a050754ee1f2bd4abdd73340ca2d91` |
| [Same-C accepted coefficient input](strong-quintic25-sl2-degree-five-input.txt) | `df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59` |

The execution used binary SHA-256 `7111720739fb63c81607939489d9f931c49d6eb47809e16c32e2b9a3f93173af`. The root authorization and prelaunch readiness were preserved in commit `0b95ac5`. The revision-review digest at launch was `e38e36ac3556965a0972cb39e6a8b6f2d04b04cdcb4e7491d8676969439d8d6b`; afterward its reviewer corrected only the sentence describing build/test chronology, producing the current `5809817cb33bceab8de23f6cb78ee053e772594e4caf430a87c8c56c41a7e273`. Root read that exact wording change. Source, contract, binary, mathematical review, and PASS disposition were unchanged. The old source/build identities remain in the bound revision history. Earlier unexecuted headings are historical preparation records and are superseded for execution status by the separate root decision and retained run.

The accepted mathematical imports used here are bound below. The common bridge and fifteen-port transfer theorem and their whole reviews were read in full for this assembly. Their already accepted nested depth, port, and lower-degree certificates are imported at their stated scope without new replay or re-audit. Upstream RESULTS215–216 supply the project-level acceptance of the actual fifteen-variable premise and the formerly conditional transfer application.

| Accepted source or review | SHA-256 |
| --- | --- |
| [Accepted character data](strong-quintic25-sl2-character-count.json) | `9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99` |
| [Invariant coefficient recipe](strong-quintic25-sl2-product-plan.json) | `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72` |
| [Invariant rational chart and product source](strong-quintic25-sl2-product.md) | `53f9337062aa88274441779908a21c59f734fd26733c463a1ab8ea118abd3fcf` |
| [Complete invariant product review](strong-quintic25-sl2-product-review.md) | `5f553fa9bafbb226e94cd546fe5a3f41d537acadfc49d06d8ff4175f1a0c6d8c` |
| [Same-C degree-five theorem](strong-quintic25-sl2-degree-five.md) | `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522` |
| [Complete degree-five review](strong-quintic25-sl2-degree-five-review.md) | `37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d` |
| [Strong25 depth and actual13 bridge](common-degree-ten-seed-bridge.md) | `1d9a9843a5e2a7f7c9bfd4c2a339ff0e0bc62e1824c45c612de3f6133315fb00` |
| [Complete common-bridge review](common-degree-ten-seed-bridge-review.md) | `baf819992847733eb59d4b13d96c2a566d3dadb3bdaa57c4b1f3c20234cc1cba` |
| [Full-space GCW25 and old depth theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md) | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` |
| [Complete GCW25 and depth review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` |
| [Actual15 transfer and two-block theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-oct4.md) | `4815d718ce00e5cf4be78ead54f3b7aae278fc54928a58f844f68f38ecafb7bc` |
| [Complete actual15 transfer review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-full-fresh-review-20261004.md) | `98bf1062299a0b7b3ddc7827341d5f85f51b1789fde50c17efe5e64d8a288707` |
| [Accepted upstream result snapshot, especially215–216](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) | `8d045dd51a68563257283dbcb5dc010a9917bc8dab8d713f8b9cf35a59f78b63` |
| [Fixed GCW and RC baseline](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The thirteen-variable package includes the mandatory tensor-table correction bound in the common bridge. The fifteen-variable package includes the mandatory certificate-binding correction bound in its complete transfer review and accepted RESULTS215. Neither historical conditional source header is used to erase those accepted premises, and neither accepted port theorem is replaced by existence of an arbitrary strong auxiliary form.

## Pending independent acceptance

The author result supplies complete retained evidence for (1). A separately authorized independent pass is in progress; its final result and whole-proof review are not asserted here. It must reconstruct the full physical Grams without author Gram or determinant inputs, compare every retained entry after reconstruction, verify every determinant and complete highest-weight equation, and check the rational lift and all implications in this source. The final review will bind this frozen source and the actual independent artifacts.

Root reports that an initial independent-wrapper metadata adapter error stopped before any physical verifier process was launched. Its evidence was preserved, and a separately named corrected metadata manifest was authorized for the still-unperformed sole physical audit; the physical verifier and candidate banks were unchanged. The authorized v2 manifest has reported SHA-256 `fbfab6ea9368c8e8e4b84229052b0c9236f795dea2ccf6b31b46a731f0f82d98`. This administrative event is not an author retry or a second physical audit. This author source does not inspect the independent implementation or certify its outcome.

Until that complete independent gate and the whole-source review pass, (1), existential strong25, and the new dimensions in (38) remain pending promotion. No existing code, plan, contract, run, artifact, accepted source, or aggregate result was altered by this proof assembly.
