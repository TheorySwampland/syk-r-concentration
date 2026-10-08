# Polynomial threshold for the Laughlin common quotient

Date: 2026-10-08. Author: Lacia, `/root/exterior_strength_bridge`, recording the band-separation construction supplied by `/root`. Status: complete contributor derivation. Complete independent contributor checks and whole-file readbacks passed by `/root/principal_resolution_mechanism` and `/root/principal_resolution_mechanism/deformation_check`, with a separate focused check by `/root/principal_resolution_mechanism/square_confluence` and complete author readback. A fresh whole-source review remains pending. The frozen common-quotient and quantitative-strength sources are unchanged. No computation, rank scan, aggregate edit, or commit is used. The Markdown style skill is applied.

The [common block quotient](laughlin-common-block-quotient.md) admits a threshold polynomial in the number of blocks, using the [coefficient domination estimate](laughlin-quantitative-collective-strength.md). For the odd Laughlin differential this proves exactness through a physical degree cutoff growing as a positive power of $m$. It still does not reach the central concentration window.

## Effective common quotient

Fix $r\ge2$, $J\ge0$, and $t\ge1$. Write

\[
B=(J+1)t,\qquad L=J+1,\qquad
a_i=B^{i-1},\quad c_i=(r+1)^{i-1}\quad(1\le i<r),
\]

\[
A=\sum_{i<r}a_i,\qquad C=\sum_{i<r}c_i,
\qquad S_0=L(B^{r-1}-1),
\qquad T=rS_0+(r+1)J+1,
\qquad S=TC+S_0.
\tag{1}
\]

Label $B$ blocks by $b=1,\ldots,B$, put $k_b=b-1$, and assign each a color $j_b\in\{0,\ldots,J\}$, with exactly $t$ blocks of each color. Define

\[
\delta_{b,i}=Tc_i+La_i k_b\quad(i<r),
\qquad
\delta_{b,r}=-TC-LA k_b+j_b.
\tag{2}
\]

**Theorem.** For every odd integer

\[
\boxed{m\ge4r(r-1)S^2,}
\tag{3}
\]

the actual coefficient tuple

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{i=1}^r(1-zu_i)^m
\in\Lambda^r\mathbb C[u]_{\le m(r-1)+J},
\qquad 0\le j\le J,
\]

has one common surjective exterior quotient sending each $A_j$ to the sum of $t$ disjoint nonzero $r$-volumes, with every block disjoint across all colors. The quotient retains the orbitals

\[
n_{b,i}=(i-1)m+\delta_{b,i},
\tag{4}
\]

then rescales one orbital per block to normalize its coefficient to one. For fixed $r,J$, the bound (3) is $O_{r,J}(t^{2r-2})$.

## Separation

The offsets of a block sum to $j_b$. Every proper prefix is positive, since all its first $r-1$ offsets are positive, and is at most

\[
TC+LA(B-1)=TC+S_0=S.
\tag{5}
\]

The identity $(B-1)A=B^{r-1}-1$ also holds for $B=1$. The last offset is negative because $TC>J$, and every $|\delta_{b,i}|\le S$. Offsets in each band $i<r$ strictly increase with the block label; in the last band they strictly decrease because $LA>J$. Thus within-band indices are distinct. Since (3) implies $m>rS+J$ and $m>2S$, different bands are ordered and disjoint, and all retained orbitals belong to $[0,m(r-1)]$.

We prove that an $r$-element subset of retained orbitals can have the total degree of $A_h$, $0\le h\le J$, only when it is a whole block of color $h$. First suppose the offsets of such a subset sum to $h$. Let $\nu_i$ count its selected orbitals in band $i$. Substitution of (2) gives

\[
0=T\sum_{i<r}c_i(\nu_i-\nu_r)+R,
\qquad |R|\le rS_0+rJ<T.
\tag{6}
\]

Here each label-dependent term before its color is added has absolute value at most $S_0$; the remaining color sum minus $h$ lies in $[-J,rJ]$. Both terms in (6) are integers. Therefore the sum multiplying $T$ and the remainder are separately zero.

The coefficients $\nu_i-\nu_r$ lie in $[-r,r]$. Successive reduction modulo $r+1$ in

\[
\sum_{i<r}(r+1)^{i-1}(\nu_i-\nu_r)=0
\]

forces them all to be zero. Since $\sum_i\nu_i=r$, every band contributes exactly one orbital.

Write its label in band $i$ as $k_i$, and its last-band color as $j_*$. The remainder equation now reads

\[
L\left(\sum_{i<r}a_i k_i-Ak_r\right)+j_*-h=0.
\tag{7}
\]

Because $|j_*-h|\le J<L$, reduction modulo $L$ gives $j_*=h$; for $J=0$, this equality already holds. The remaining equation is

\[
\sum_{i<r}B^{i-1}(k_i-k_r)=0.
\tag{8}
\]

For $B\ge2$, each difference lies in $[-(B-1),B-1]$, so successive reduction modulo $B$ makes all labels equal. If $B=1$, every label is already zero. The chosen subset is thus exactly one whole block, of color $h$.

Finally, total polynomial degree is $m$ times the sum of the band indices $i-1$, plus the offset sum. If an $r$-subset has band-index sum different from $\binom r2$, equality with the degree $m\binom r2+h$ of $A_h$ would imply $m\le rS+J$, which is excluded. If the band-index sums agree, (6)–(8) apply. This proves separation for all unordered $r$-subsets, including those initially selecting several orbitals from the same band.

## Coefficient and normalization

For a retained block of color $j_b$, its coefficient in $A_{j_b}$ is the coefficient of the $(r+1)$-variable Vandermonde power at the root exponent with offset

\[
(\delta_{b,1},\ldots,\delta_{b,r},-j_b),
\]

because

\[
A_{j_b}(U)=[v^{rm-j_b}]\Delta_{r+1}(U,v)^m.
\]

The first $r-1$ prefixes are those in (5), and the final prefix is $j_b$. All lie in $[0,S]$. The coefficient domination lemma has $r(r-1)/2$ long edges here, so its sufficient bound $m\ge8\bigl(r(r-1)/2\bigr)S^2$ is precisely (3). Every retained coefficient is nonzero. This covers $r=2$ as well: the auxiliary Vandermonde has three variables.

Separation leaves only these nonzero block coefficients in the common coordinate projection. Dividing one retained basis orbital in each block by its coefficient gives one common surjective map with all prescribed volumes normalized to one. This proves the theorem. It also proves its version with arbitrary source spectators, which are simply sent to zero.

## Physical prefix

For odd $q\ge3$, set

\[
V_m=\mathbb C[u]_{\le m(q-1)},\qquad C_m=\Delta_q^m,
\qquad D_q=4(q-1)(q-2)(q+1)^{2q-2}.
\]

**Corollary.** For every $t\ge1$ and every odd integer $m$ satisfying

\[
\boxed{m\ge D_q\,t^{2q-2},}
\tag{9}
\]

the actual cohomology obeys

\[
H^p(\Lambda V_m,C_m\wedge-)=0
\qquad(0\le p<t).
\tag{10}
\]

The same holds after arbitrary finite-dimensional spectator enlargement, and no nontriangular condition is imposed.

To verify the smaller constant in (9), use the construction with $r=q,J=0$, so $B=t,L=1$ and

\[
C=\frac{(q+1)^{q-1}-1}{q},\qquad
S=(q+1)^{q-1}t^{q-1}-\bigl((q-1)C+1\bigr)
\le(q+1)^{q-1}t^{q-1}.
\tag{11}
\]

There is only the coefficient $A_0=\Delta_q^m$, so apply coefficient domination directly in $q$ variables. There are $(q-1)(q-2)/2$ long edges, and the sufficient coefficient bound is $m\ge4(q-1)(q-2)S^2$. It also implies $m>qS$ and $m>2S$, so separation and the cutoff hold. Equation (9) implies this bound by (11).

The resulting quotient sends $C_m$ to a sum of $t$ disjoint odd $q$-volumes. On one block, multiplication by its volume pairs degree zero with degree $q$, leaving cohomology only in degrees $1,\ldots,q-1$. The graded tensor product therefore has minimum cohomology degree $t$. Spectators add only nonnegative degree. Splitting the quotient and scaling its kernel to zero gives this block complex as a special fiber; upper semicontinuity of cohomology dimensions transfers its vanishing to $C_m$. This is the same actual-complex argument as in the frozen common-quotient source.

For $m\ge D_q$, one may take $t=\lfloor(m/D_q)^{1/(2q-2)}\rfloor$. This is a growing physical prefix for the explicit Laughlin family. It has sublinear size in $\dim V_m=m(q-1)+1$ and does not establish the moving central concentration window or full RC.

For even $r$, the common quotient theorem likewise makes the frozen source's bounded Koszul consequence effective: use $t=K+1$ in (1)–(3) to obtain exact first Koszul homology through coefficient degree $K$. No universality or exterior-strength threshold is required for that consequence.
