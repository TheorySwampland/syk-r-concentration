# Uniform symplectic model for a strong maximal-depth seed

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic theorem, frozen for a fresh whole-source review. The parent proposed extending the previously reviewed nonic model reduction to every odd interaction order. The author and `/root/upstream_map/one_operator_formality` independently derived the positive multiplicity recurrence, and checked the exact support reduction and earliest parity obstruction. These participants are contributors, not fresh reviewers. No exterior matrix search, numerical rank computation, input edit, or change to an earlier frozen source was made.

## Uniform statement

Work over $\mathbb C$. Let $q=2h+3\ge3$, let $m\ge1$, and let $D\in\Lambda^qV$ be strong on

$$
\dim V=n=2m+q-2=2m+2h+1.
$$

Suppose an actual quadratic $L\in\Lambda^2V$ has full depth $h$ at bottom $m$ on $H_D$. For $h=0$, this imposes no extra condition. Let $X$ be an auxiliary space of dimension $s\ge1$, and choose arbitrary actual coefficients $\eta_{q-2k}\in\Lambda^{q-2k}X$. Consider the complete polynomial family in the one quadratic,

$$
F=D+\sum_{k=0}^{h+1}L^k\eta_{q-2k}.
\tag{1}
$$

A coefficient is zero when its auxiliary degree exceeds $s$. In particular this includes the pure auxiliary term $\eta_q$ and the linear auxiliary term $L^{h+1}\eta_1$ whenever they can occur.

Let $W$ be a symplectic space of dimension $2h=q-3$, with quadratic $\omega$. For $h=0$, take $W=0$. Define the actual $q$-form on $W\oplus X$,

$$
\boxed{C'=\sum_{k=0}^{h}\omega^k\eta_{q-2k}.}
\tag{2}
$$

**Theorem.** The cohomology supports satisfy the exact identity

$$
\boxed{\operatorname{supp}H_F
=(m+\operatorname{supp}H_{C'})\ \cup\ (m+1+\operatorname{supp}H_{C'}).}
\tag{3}
$$

Thus GCW for $F$ on $n+s$ variables is equivalent to

$$
\boxed{\operatorname{supp}H_{C'}\subseteq
\left[\left\lceil\frac s2\right\rceil-1,\ q-2+\left\lfloor\frac s2\right\rfloor\right].}
\tag{4}
$$

For even $s$, (4) is ordinary closed GCW for $C'$ on $q-3+s$ variables. For odd $s=2r+1$, it is strong support $[r,r+q-2]$ in that smaller dimension. For $s=1$, this uses the natural bottom-zero support statement for a zero $q$-form on $q-2$ variables.

The equality concerns support, not cohomology dimensions. Its proof requires every possible homogeneous string type to occur. The next section proves that strict positivity uniformly, rather than assuming it.

## Every paired string multiplicity is positive

Write $t=L$, with degree two. Full depth and Poincaré duality force every string center to be either $m+h$ or $m+h+1$: depth supplies the lower bound, while the dual center $n-c$ supplies the upper bound. Strong support $[m,m+2h+1]$ then gives exactly the possible paired types

$$
\begin{array}{c|c|c}
j&\text{starting degrees}&\text{length}\\ \hline
0\le j\le h&m+j,\ m+j+1&h+1-j.
\end{array}
\tag{5}
$$

The two types in each row have equal multiplicities, because graded duality pairs equal-length strings and exchanges their centers. Denote this common multiplicity by $a_j(m)$. In degrees $m$ through $m+h$, each row with index at most the degree offset contributes exactly one of its two strings. Hence

$$
h_D^{m+j}=\sum_{i=0}^j a_i(m),
\qquad 0\le j\le h.
\tag{6}
$$

We determine these numbers using only residue-chain Euler characteristics. For integer $r$, define the finite alternating binomial sum

$$
b_m(r)=\sum_{\ell\in\mathbb Z}(-1)^\ell
\binom{2m+q-2}{m-1+r+\ell q},
\tag{7}
$$

where out-of-range binomial coefficients are zero. The strong window has fewer than $q$ degrees, so each represented residue contains exactly one cohomology group. Euler characteristic along its degree-$q$ complex therefore gives

$$
h_D^{m+j}=b_m(j+1),
\qquad
a_j(m)=b_m(j+1)-b_m(j).
\tag{8}
$$

For $j=0$, the second identity uses $b_m(0)=0$, which also follows from the next identities. Binomial reflection and the change of summation index give

$$
b_m(q-r)=b_m(r),\qquad
b_m(r+q)=-b_m(r),\qquad
b_m(0)=b_m(q)=0.
\tag{9}
$$

Applying Pascal's identity twice yields

$$
b_{m+1}(r)=b_m(r-1)+2b_m(r)+b_m(r+1).
\tag{10}
$$

Use the formal initial value $m=0$, for which $1\le r\le q-1$ gives $b_0(r)=\binom{q-2}{r-1}$. Consequently

$$
a_j(0)=\binom{2h+1}{j}-\binom{2h+1}{j-1}>0,
\qquad 0\le j\le h.
\tag{11}
$$

The initial value is used only to evaluate the binomial recurrence; it does not import an unproved strong seed at $m=0$. Taking consecutive differences in (10), using (9), gives for $h\ge1$

$$
\begin{aligned}
a_0(m+1)&=3a_0(m)+a_1(m),\\
a_j(m+1)&=a_{j-1}(m)+2a_j(m)+a_{j+1}(m),
&&1\le j<h,\\
a_h(m+1)&=a_{h-1}(m)+2a_h(m).
\end{aligned}
\tag{12}
$$

For $h=0$, the recurrence is simply $a_0(m+1)=3a_0(m)$. All coefficients are nonnegative and every diagonal coefficient is positive. Equations (11)–(12) therefore prove

$$
\boxed{a_j(m)>0\quad\text{for every }m\ge0\text{ and }0\le j\le h.}
\tag{13}
$$

In particular no paired type in (5) is absent for any actual strong full-depth seed. Formula (13) is an elementary consequence of alternating binomial indices and is independent of the existence problem for those seeds.

## Proof of the support identity

The reviewed one-even-operator formality theorem identifies the cohomology of (1) with the exact model on $H_D\otimes\Lambda X$ whose differential, up to the old parity sign, is

$$
\sum_{k=0}^{h}t^k\eta_{q-2k}.
\tag{14}
$$

The $k=h+1$ term vanishes because it raises old degree by $2h+2$, beyond the strong support width $2h+1$. This removes its effect simultaneously with all other coefficients, without assuming any contraction commutes with $L$.

Ordinary symplectic Lefschetz decomposition on $\Lambda W$ has strings of length $h+1-j$ beginning at degree $j$, for $0\le j\le h$. Their primitive multiplicities are

$$
p_j=\binom{2h}{j}-\binom{2h}{j-2}>0.
$$

For $h=0$, this says $p_0=1$. Tensoring with a free degree-one spectator $z$ adds the paired strings beginning at $j+1$. Shifting all degrees by $m$ produces exactly (5). By (13), every type appears with positive multiplicity both in $H_D$ and in this shifted exterior model.

The differential (14) preserves each string and depends only on its length and starting degree. Changing a positive multiplicity changes dimensions of the resulting cohomology, but cannot change which total degrees occur. The global shift changes the old parity factor only by a nonzero constant sign, which also does not change cohomology. Thus the support of the exact model equals the degree-$m$ shift of the cohomology support on $\Lambda W\otimes\Lambda\langle z\rangle\otimes\Lambda X$ with the same polynomial differential.

That last differential is precisely exterior multiplication by $C'$, independent of $z$. Tensoring with the free spectator gives (3). The closed GCW on dimension $n+s$ has lower and upper integer endpoints

$$
m-1+\left\lceil\frac s2\right\rceil,
\qquad
m+q-1+\left\lfloor\frac s2\right\rfloor.
$$

Combining the two shifts in (3) gives exactly (4). Substituting even or odd $s$ verifies the two parity interpretations in the statement.

Consequently a single actual smaller-model witness satisfying (4) works, by the same auxiliary coefficients, for every actual strong full-depth seed of that interaction order, regardless of its dimension or string multiplicities. Rank openness gives the corresponding full generic ambient GCW whenever such a seed and such a smaller witness exist. This is conditional on actual existence; the support reduction does not supply either missing premise.

## The earliest even extension is obstructed at five auxiliaries

Since the old dimension is odd, an even target corresponds to odd $s$. The first two possibilities are attainable within the full family.

For $s=1$, the smaller space has dimension $q-2$, so $C'=0$ and its full exterior cohomology is supported in $[0,q-2]$, exactly (4). For $s=3$, choose a nonzero auxiliary volume $\eta_3$ and take $C'=\omega^h\eta_3$, a nonzero top form on the $q$-dimensional smaller space. Its cohomology has strong support $[1,q-1]$, again exactly (4). This includes $q=3$, where $\omega^0=1$.

For $s=5$, (4) would require strong support $[2,q]$ for a $q$-form on dimension $q+2$. Its degree-one critical pairing is alternating and has odd dimension $q+2$. It is singular, with no incoming boundary in degree one. Therefore no such strong smaller form exists, and the complete family (1) cannot give GCW after adding five variables.

There is also a uniform quantitative bound. In each longest old string, beginning at degree $m$ and of length $h+1$, physical degree $m+1$ is represented by $u\otimes X_5$. The only surviving coefficient there is

$$
t^h\eta_3:X_5\longrightarrow t^h\Lambda^4X_5.
$$

Higher auxiliary degrees exceed five after multiplication by $X_5$, and the linear auxiliary term has already vanished. Under the volume pairing this is an alternating $5\times5$ map. Each of the $a_0(m)>0$ longest strings supplies a kernel vector; no incoming total degree exists below the old bottom. Thus

$$
\boxed{h_F^{m+1}=h_F^{m+q+2}\ge a_0(m)>0.}
\tag{15}
$$

The required lower endpoint at $s=5$ is $m+2$, so these degrees violate GCW. The statement concerns the full one-quadratic polynomial family, including every available pure auxiliary coefficient and the linear auxiliary term.

## A finite parity criterion for further odd auxiliary dimensions

The same mechanism gives a useful explicit family obstruction without any matrix search. Let $s=2r+1$, with $2\le r\le q$, and define

$$
\begin{aligned}
d_j&=r-1-j,\\
M_{h,j}(r)&=\sum_{a=0}^{h-j}\binom{2r+1}{r-1-j-2a},\\
J_{h,r}&=\{j:0\le j\le\min(h,r-1),\ d_j\text{ odd},\ M_{h,j}(r)\text{ odd}\}.
\end{aligned}
\tag{16}
$$

Then every form (1) satisfies

$$
\boxed{h_F^{m+r-1}=h_F^{m+q+r}\ge\sum_{j\in J_{h,r}}a_j(m).}
\tag{17}
$$

To prove this, use the lower-center string in row $j$ of (5). Removing its starting degree leaves the Frobenius algebra

$$
B_j=\mathbb C[t]/(t^{h+1-j})\otimes\Lambda X,
$$

whose top degree is $T_j=2(h-j)+2r+1$. The physical degree $m+r-1$ corresponds to virtual degree $d_j=r-1-j$. Since $2d_j+q=T_j$, multiplication by the odd polynomial (14) is a square map from $B_j^{d_j}$ to its perfectly dual degree. The source dimension is exactly $M_{h,j}(r)$. If $d_j$ is odd, the associated top pairing is alternating: a homogeneous odd vector squares to zero, and polarization gives skew symmetry. An odd source dimension then forces a kernel vector.

Every row $j$ supplies this block with multiplicity $a_j(m)$, and the rows are independent. The condition $r\le q$ ensures the possible incoming physical degree $m+r-1-q$ is below $m$. Hence these kernel vectors survive in cohomology. Duality gives the equality of the two displayed dimensions. The required GCW lower endpoint is $m+r$, so any nonempty $J_{h,r}$ obstructs this family.

For $s=5$, the criterion recovers $J_{h,2}=\{0\}$. For $s=7$ and $q\ge5$, it gives $J_{h,3}=\{1\}$ and bound $a_1(m)$. For the nonic seed with $m=9$, $s=9$ gives $J_{3,4}=\{0,2\}$ and the previously reviewed bound $2{,}874{,}609$ at dimension 34. The next case $s=11$ gives $J_{3,5}=\{3\}$ and bound $781{,}380$ in degrees 13 and 23 at dimension 36, including a pure auxiliary nonic coefficient. An empty set $J_{h,r}$ is inconclusive; it is not an existence theorem.

The range $r\le q$ is part of the criterion. Beyond it, incoming boundaries can enter the tested total degree, so odd matrix size alone does not establish the same cohomological bound.

## Closure and scope

For fixed $q,m$, assume at least one strong full-depth pair exists, as in the theorem. Such pairs form a nonempty open of the irreducible full $(D,L)$ parameter space: strongness is open, its cohomology dimensions are fixed by the residue indices, and the finitely many depth injections are open rank conditions on the resulting cohomology bundles. The auxiliary coefficients are unrestricted affine parameters.

Every bound in (15) or (17) is consequently valid on a dense open of the full parameter space and for every auxiliary tuple. The condition $h_F^p\ge b$ is closed: since $F$ is an actual odd form,

$$
h_F^p=\dim\Lambda^p(V\oplus X)-\operatorname{rank}d_{p-q}(F)-\operatorname{rank}d_p(F),
$$

and the sum of ranks is the rank of a polynomial block-diagonal matrix. Thus each stated bound extends to every old $D$ and $L$ in the same dimensions, even outside the strong or depth locus. This conclusion uses nonemptiness of the original full-depth locus; it does not manufacture a seed where none has been proved to exist.

The obstruction is to the stated coefficient family, not to arbitrary $q$-forms in the ambient dimension. Several independent old operators or other mixed old coefficients remain outside it. No universal RC theorem or counterexample follows. Conversely the uniform support identity converts each valid smaller actual witness into a sufficient ambient construction; it does not assert closure under fusion or unrestricted iteration of the output.

## Frozen dependency and review boundary

* `msg/nonic-seed-bridge.md`, SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`, and its complete fresh review `msg/nonic-seed-bridge-review.md`, SHA-256 `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800`: the uniform one-even-operator exact model, with physical grading and finite auxiliary filtration.
* `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md`, SHA-256 `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8`, and its complete fresh review, SHA-256 `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4`: depth definition, homogeneous string centers, ordinary Darboux decomposition, and duality.
* `msg/nonic-quadratic-model-reduction.md`, SHA-256 `62ae9ee8012487bccd129b5189dafe72d1db393ebcf39c3eb2160d785dfc6b07`, and its complete fresh review, SHA-256 `24fd9f4fa10afe9387b1d22e8e87ba13c7b37e71ea5f3c2aecc48648023717b2`: the already reviewed nonic special case and its numerical string multiplicities. The uniform proof above is independent of any numerical rank certificate.

Fresh uninvolved whole-source review is required before promoting the new positivity theorem, uniform support equivalence, finite parity criterion, or new dimension-36 family bound. The previously reviewed nonic sources remain unchanged.
