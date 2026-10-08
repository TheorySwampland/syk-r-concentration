# Uniform quadratic-model review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in the discovery or derivation. **Pass** for the complete [uniform model source](odd-q-quadratic-model-reduction.md), bound to SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`. No source correction is required. This includes the strict paired-string positivity, exact support equivalence, parity-dependent smaller window, five-auxiliary obstruction, finite parity criterion, dimension-36 nonic bound, and conditional extension of those bounds to all old coefficients.

The source was first read after its explicit freeze. Its complete [one-operator foundation](nonic-seed-bridge.md) and [review](nonic-seed-bridge-review.md), [depth source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) and [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md), and [nonic specialization](nonic-quadratic-model-reduction.md) and [review](nonic-quadratic-model-reduction-review.md) were read in full. All six hashes match the bindings in the new source. Accepted strong-existence inputs remain imported through those reviews. Verification here used analytic derivations and a small integer binomial calculation; no exterior matrix, numerical rank, or historical certificate was replayed.

## Complete paired string list

Set $q=2h+3$, $n=2m+2h+1$, and $t=L$ of degree two. A string starting in degree $a$ and of length $\ell$ has center $c=a+\ell-1$. Full depth gives $c\ge m+h$. Exterior cohomology duality is compatible with multiplication by the even quadratic and sends this string to one of the same length with center $n-c$. Applying the depth bound there gives $c\le m+h+1$.

For center $m+h$, write $a=m+j$. The conditions $a\ge m$ and $\ell\ge1$ give $0\le j\le h$ and $\ell=h+1-j$. Its dual begins at
\[
n-(a+2\ell-2)=m+j+1.
\]
Conversely, a string centered at $m+h+1$ must start at least at $m+1$, because its endpoint cannot exceed the strong upper bound $m+2h+1$. These are exactly the upper partners just found. Thus the list in (5) is exhaustive, and duality pairs the two multiplicities in each row.

In degree $m+j$ with $0\le j\le h$, exactly one string from each row $i\le j$ contributes: the two starting degrees differ by one and their strings proceed in steps of two. Both strings extend far enough for this assertion in the lower half of the support. No row $i>j$ has started. This proves the cumulative formula $h_D^{m+j}=\sum_{i\le j}a_i(m)$.

## Euler sum and uniform positivity

The strong interval has $q-1$ degrees, so a residue modulo $q$ has at most one cohomology group in it. Taking the Euler characteristic with the degree $m+j$ term assigned positive sign gives exactly
\[
h_D^{m+j}=b_m(j+1),\qquad
b_m(r)=\sum_{\ell\in\mathbb Z}(-1)^\ell
\binom{2m+q-2}{m-1+r+\ell q}.
\]
These are finite sums with the source's out-of-range convention.

Reflection of the binomial coefficient sends the summand for $b_m(q-r)$ to the summand for $b_m(r)$ indexed by $-\ell$, so the sign is unchanged. Shifting $r$ by $q$ shifts the summation index by one and changes the sign. Thus
\[
b_m(q-r)=b_m(r),\qquad b_m(r+q)=-b_m(r),
\qquad b_m(0)=b_m(q)=0.
\]
The last equality follows by applying both preceding identities at zero. Consequently the difference $b_m(j+1)-b_m(j)$ is exactly $a_j(m)$, including $j=0$.

Pascal's identity for a two-step increase in the upper argument proves
\[
b_{m+1}(r)=b_m(r-1)+2b_m(r)+b_m(r+1).
\]
For $m=0$ and $1\le r\le q-1$, only the $\ell=0$ summand survives, so $b_0(r)=\binom{q-2}{r-1}$. This is a legitimate formal initial value for the numerical recurrence and makes no seed-existence assumption at bottom zero. Its differences are
\[
a_j(0)=\binom{2h+1}{j}-\binom{2h+1}{j-1}>0,
\qquad 0\le j\le h.
\]
Strict positivity follows from the strict increase of these binomial coefficients up to index $h$, with the negative-index term interpreted as zero.

The endpoint recurrences deserve separate checks. At $j=0$, $b_m(0)=0$ gives $a_0(m+1)=3a_0(m)+a_1(m)$ when $h\ge1$. At the other endpoint, reflection gives $b_m(h+2)=b_m(h+1)$, so the otherwise appearing difference $a_{h+1}$ is zero. Hence $a_h(m+1)=a_{h-1}(m)+2a_h(m)$. Interior differences give the displayed three-term recurrence. For $h=0$, reflection instead gives $b_m(2)=b_m(1)$ and the single recurrence is $a_0(m+1)=3a_0(m)$.

Every recurrence coefficient is nonnegative and each diagonal coefficient is positive. Starting from the strictly positive formal vector therefore proves $a_j(m)>0$ for every integer $m\ge0$. For any actual strong full-depth seed, these numerical values are its paired-string multiplicities. The proof does not infer that such seeds exist for all $m$.

## Exact smaller model

The accepted one-even-operator theorem applies to the entire polynomial family because all auxiliary degrees $q-2k$ are positive and odd, including the pure auxiliary coefficient and the linear auxiliary coefficient. Its graded free-resolution proof and finite auxiliary filtration preserve the physical degree and the same $\mathbb C[t]$ action. Thus it provides an exact model, not a first-order approximation with possible omitted transfer terms.

Strong support has width $2h+1$, so $t^{h+1}$, which raises old degree by $2h+2$, is zero on $H_D$. This removes the linear auxiliary term simultaneously with the other coefficients in the exact model. The remaining differential is $\Gamma_H\sum_{k=0}^h t^k\eta_{q-2k}$, with the old parity sign constant on each homogeneous string.

On a symplectic space $W$ of dimension $2h$, the ordinary Lefschetz strings begin at $j$ and have length $h+1-j$, with multiplicities
\[
\binom{2h}{j}-\binom{2h}{j-2}>0,
\qquad 0\le j\le h.
\]
For $h=0$, this is the single scalar string. Adding a free degree-one spectator produces the upper partner in every row; shifting by $m$ gives the complete old string list. On each corresponding string, bases $u,tu,\ldots$ and $v,\omega v,\ldots$ intertwine the operators and all their powers with the same auxiliary coefficients. A degree shift changes the differential only by a constant nonzero sign.

The polynomial differential preserves the direct decomposition into strings, including its $t^0$ term. Replacing a positive multiplicity by another positive multiplicity only repeats a complex already present; it cannot change its cohomology support. The strict positivity just proved is therefore precisely what is needed to obtain an equality of supports, rather than one inclusion. The extra spectator is free, giving
\[
\operatorname{supp}H_F
=(m+\operatorname{supp}H_{C'})\cup(m+1+\operatorname{supp}H_{C'}).
\]
No equality of cohomology dimensions is claimed or needed.

## Window and small auxiliary dimension

The integer GCW interval on $n+s$ variables is
\[
\left[m-1+\left\lceil\frac s2\right\rceil,
m+q-1+\left\lfloor\frac s2\right\rfloor\right].
\]
Both shifts of a smaller supported degree lie in this interval exactly when that degree belongs to
\[
\left[\left\lceil\frac s2\right\rceil-1,
q-2+\left\lfloor\frac s2\right\rfloor\right].
\]
For $s=2r$, this is $[r-1,r+q-2]$, the ordinary closed GCW on the even-dimensional smaller space of dimension $q-3+s$. For $s=2r+1$, it is $[r,r+q-2]$, the strong interval there. Ordinary GCW in the latter case would allow two additional endpoints, so it cannot replace this stronger requirement.

At $s=1$, the smaller dimension is $q-2$, the $q$-form is zero, and full exterior support $[0,q-2]$ satisfies the stated bottom-zero convention. At $s=3$, the choice $\omega^h\eta_3$ is a nonzero top form on the $q$-dimensional smaller space. It has cohomology exactly in degrees $1,\ldots,q-1$, giving the required support. These checks include $q=3$, where $h=0$.

At $s=5$, the required smaller support is $[2,q]$ on dimension $q+2$. Its degree-one multiplication pairing is alternating on a space of odd dimension $q+2$, and hence has a kernel. There is no incoming degree $1-q$ term. Thus no smaller form at all can have this strong support. Since the old dimension is odd, $s=1,3,5$ are the first three even targets; the first two are attainable and the third is obstructed as claimed.

## Quantitative five-auxiliary bound

For each longest lower-center string, degree $m+1$ consists of $u\otimes X_5$. A term with power $t^k$ has auxiliary output degree $q-2k+1=2h+4-2k$. Among $0\le k\le h$, this is at most five only for $k=h$. Hence the complete differential on that source is exactly $t^h\eta_3:X_5\to t^h\Lambda^4X_5$.

Its volume pairing is alternating of odd size five and has a kernel. The pure auxiliary terms are included in this degree analysis, and the linear term was removed by the exact one-operator theorem. Each of the $a_0(m)$ independent string copies supplies a class. The incoming physical degree is $m+1-q<m$, below the model's bottom. Therefore
\[
h_F^{m+1}\ge a_0(m).
\]
Exterior duality in dimension $2m+q+3$ gives the equal degree-$m+q+2$ dimension. These degrees lie immediately outside the required GCW interval $[m+2,m+q+1]$.

## Finite parity criterion

For $s=2r+1$, use the lower-center string in row $j$. Its virtual algebra is
\[
B_j=\mathbb C[t]/(t^{h+1-j})\otimes\Lambda X,
\qquad T_j=2(h-j)+2r+1.
\]
This is a graded Frobenius algebra with perfect multiplication pairing between complementary degrees. Its virtual source degree at physical degree $m+r-1$ is $d_j=r-1-j$, and direct substitution gives $2d_j+q=T_j$. Consequently the polynomial differential gives a square map paired on $B_j^{d_j}$. Its dimension is exactly
\[
M_{h,j}(r)=\sum_{a=0}^{h-j}\binom{2r+1}{r-1-j-2a}.
\]

When $d_j$ is odd, the top pairing of this multiplication map is alternating: every homogeneous input has odd parity in the graded-commutative algebra, so its square vanishes, and polarization gives skew symmetry. The constant old-string parity sign does not alter this conclusion. If $M_{h,j}(r)$ is odd, the kernel is therefore nonzero. This argument applies to the full polynomial, including any available pure auxiliary coefficient.

The allowed indices ensure $d_j\ge0$ and an existing string. Their direct summands cannot cancel, so their contributions add with multiplicity $a_j(m)$. The incoming physical degree is
\[
m+r-1-q<m
\]
exactly in the stated sufficient range $r\le q$. Thus the kernels survive in cohomology, proving the lower bound in (17). Actual exterior duality sends the tested degree to $m+q+r$, as displayed. Both degrees are one step outside GCW. Beyond the stated range, this proof cannot discard incoming boundaries; an empty index set likewise proves no positive existence assertion.

The special sets also check directly: at $r=2$ only $j=0$ contributes, and at $r=3$, for $h\ge1$, only $j=1$ contributes. For $h=3,r=4$, the relevant odd sizes are $93$ and $9$, giving $J_{3,4}=\{0,2\}$. For $h=3,r=5$, the potentially alternating sizes are $176$ at $j=1$ and $11$ at $j=3$, so $J_{3,5}=\{3\}$.

## Nonic integer check

Independent integer evaluation of both the Pascal recurrence and the alternating Euler sums at $q=9,m=9$ gives the same vector
\[
(a_0,a_1,a_2,a_3)
=(1{,}562{,}274,1{,}529{,}361,1{,}312{,}335,781{,}380).
\]
No exterior matrix is involved in this calculation. At nine auxiliaries, $a_0+a_2=2{,}874{,}609$, recovering the separately reviewed bound. At eleven auxiliaries, the old dimension is $25$ and the new dimension is $36$; the criterion gives
\[
h_F^{13}=h_F^{23}\ge781{,}380.
\]
The required GCW interval is $[14,22]$. On the contributing singleton string beginning at degree twelve, the pure auxiliary nonic coefficient acts from $X_{11}$ to $\Lambda^{10}X_{11}$. Its alternating pairing has odd size eleven, so including this coefficient does not remove the obstruction. The bound does not assume that it vanishes.

## Closed extension to all old coefficients

For fixed $q,m$, strongness is an open condition in the full $D$ coefficient space. The strong interval represents at most one cohomology group per residue, so Euler characteristics fix the entire Hilbert profile there. All differential ranks are then fixed as well, by recursively using
\[
\dim\Lambda^pV=\operatorname{rank}d_{p-q}(D)+h_D^p+\operatorname{rank}d_p(D).
\]
Thus kernels, images, and cohomology form algebraic vector bundles locally on the strong locus. The universal quadratic and its powers induce regular maps of those bundles. The finite list of depth injections is therefore open in the full $(D,L)$ parameter space.

The theorem assumes an actual pair satisfying these conditions. Hence this good-pair locus is nonempty and is dense in the irreducible affine pair space. With unrestricted auxiliary coefficients, its product with their affine parameter space remains dense. The bounds already proved hold throughout that product.

For every parameter value, including bad old pairs, the resulting $F$ is an actual odd form and $F^2=0$. Its cohomology dimension is exactly the chain-space dimension minus the sum of incoming and outgoing ranks. That sum is the rank of a polynomial block-diagonal matrix. Consequently each inequality $h_F^p\ge b$ is closed in the full parameter space. Since it holds on the dense good-pair product, it holds everywhere.

This extends the numerical cohomology bounds, not the string decomposition or the no-incoming statement at bad pairs. The rank formula retains both differentials there. It requires neither dominance of the structured coefficient family in the full ambient form space nor a depth statement for every old coefficient. Nonemptiness of the original strong full-depth locus is essential and remains explicit. In the nonic example it is supplied by the accepted foundation; no new seed certificate is inferred from this closure argument.

## Scope decision

The source proves an exact support reduction conditional on an actual strong full-depth seed, and uniform positive multiplicities without assuming such seeds exist in every dimension. A smaller actual witness in the specified model gives a full ambient generic GCW witness by ordinary rank openness, but the reduction supplies neither missing seed existence nor a missing smaller witness. Conversely the quantitative failures extend to the entire stated one-quadratic family once the good-pair locus is known nonempty. They do not obstruct arbitrary ambient forms, several independent old operators, or other mixed coefficients. No fusion closure, unrestricted iteration, or universal RC conclusion follows. The complete frozen source passes at this scope.
