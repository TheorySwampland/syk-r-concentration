# A flat odd Veronese degeneration and its complete first page

Date: 2026-10-28. Status: the flat construction, special-fiber cohomology, and leading deformation calculation below have complete general derivations; independent review is pending. They do not prove or refute RC.

For every odd $q\ge3$, the odd exterior $q$-Veronese algebra has an explicit quadratic straightening degeneration. Its special fiber is an exterior face algebra, and the cohomology of a full-coefficient linear element has an exact rational generating function. That cohomology occupies a much wider range than RC permits. A distinguished off-window class survives to arbitrarily high filtration order as $N$ grows, and its first nonzero raw coefficient is itself a boundary. Thus this degeneration supplies an exact reduction with shared coefficients, but a direct special-fiber or bounded-early-page concentration argument cannot complete it.

The [entry](../ENTRY.md) and [input proposition](../input/39-syk-r-charge-concentration.md) were read in full. The inherited [construction boundary](../../syk-r-charge-concentration-2/output/RESULT.md) excludes disjoint-factor and certain finite-grading witnesses; the construction here changes the multiplication algebra by a flat family and retains the entire coefficient space on every nonzero fiber. It is not another disjoint-support coefficient family.

## Odd Veronese formulation

Let $E=\Lambda V$, with an ordered basis $e_1,\ldots,e_N$, and put

$$
A=\bigoplus_{k\ge0}\Lambda^{kq}V,\qquad A_k=\Lambda^{kq}V.
\tag{1}
$$

Since $q$ is odd, the normalized degree-one generators $e_I$, $|I|=q$, anticommute. Hence $A$ is a quotient of the exterior algebra on the $q$-subsets. A $q$-form $C$ is a linear element of $A$, and $(A,C\wedge-)$ is exactly the residue-zero chain of the RC complex.

For a subset $S$ of size $kq$, write its increasing order in consecutive groups of $q$:

$$
S=B_1\sqcup\cdots\sqcup B_k,\qquad \max B_i<\min B_{i+1}.
\tag{2}
$$

This factorization is unique. Define

$$
w(I)=q\sum_{i\in I}i^2-\left(\sum_{i\in I}i\right)^2
=\sum_{\substack{i<j\\i,j\in I}}(i-j)^2,
\qquad
g(S)=\sum_{a=1}^{k}w(B_a),\quad g(\varnothing)=0.
\tag{3}
$$

The consecutive factorization minimizes the total block weight among all partitions of $S$ into $q$-subsets. For two disjoint blocks $I,J$, let $I_-$ be the smallest $q$ elements of their union and $I_+$ the largest $q$. If $a=\sum I_-$, $b=\sum I_+$, and $x=\sum I$, then

$$
w(I)+w(J)-w(I_-)-w(I_+)=2(x-a)(b-x)\ge0.
\tag{4}
$$

Equality holds only for the separated pair $\{I,J\}=\{I_-,I_+\}$. Every nonconsecutive partition has two nonseparated blocks, so repeatedly replacing such a pair strictly decreases the integer weight until (2) is reached. In particular,

$$
g(S\sqcup T)\le g(S)+g(T)\qquad(S\cap T=\varnothing).
\tag{5}
$$

## Actual flat family

Let $\mathcal A$ be the free $\mathbb C[t]$-module with basis $x_S$ over all subsets of cardinality divisible by $q$. Define multiplication by

$$
x_Sx_T=
\begin{cases}
\epsilon(S,T)t^{g(S)+g(T)-g(S\sqcup T)}x_{S\sqcup T},&S\cap T=\varnothing,\\
0,&S\cap T\ne\varnothing,
\end{cases}
\tag{6}
$$

where $\epsilon(S,T)$ is the ordinary exterior sign. The exponent is nonnegative by (5). Its cocycle form proves associativity: both bracketings of three disjoint factors have exponent $g(S)+g(T)+g(U)-g(S\sqcup T\sqcup U)$. The exterior sign supplies the same associativity and supercommutativity as in $E$.

The fiber at every $t\ne0$ is $A$, through

$$
x_S\longmapsto t^{g(S)}e_S.
\tag{7}
$$

The module is free, so this is a flat family with its prescribed special fiber. If $\ell=\sum_{|I|=q}c_Ix_I$, then $\ell^2=0$ in $\mathcal A$, and (7) identifies its differential on the nonzero fiber with the actual form

$$
C_t=\sum_{|I|=q}c_I t^{w(I)}e_I.
\tag{8}
$$

For every fixed $t\ne0$, the coefficients in (8) range over the entire $\Lambda^qV$. Thus the deformation retains actual genericity, rather than replacing the coefficient space by a prescribed sparse ensemble.

The same argument gives a quadratic straightening presentation. Over the exterior generators $x_I$, impose zero products for overlapping $I,J$, and straighten every nonseparated disjoint pair to the separated pair of its union, with the exterior sign. Weight (3) makes the nonseparated monomial the leading term. Standard monomials are exactly the separated sequences (2), one for every $kq$-subset. Their count equals $\dim A_k$, so the displayed quadratic relations are a Gröbner basis: their leading ideal already gives the correct quotient dimension in every degree.

## Special fiber as a face algebra

Let $\Delta_{N,q}$ be the simplicial complex whose vertices are $q$-subsets and whose faces are collections of pairwise separated subsets, where two vertices $I,J$ are separated when either $\max I<\min J$ or $\max J<\min I$. Then

$$
A_0=\mathcal A/t\mathcal A\cong\Lambda[\Delta_{N,q}].
\tag{9}
$$

The product in (6) survives precisely when the canonical blocks in its two factors together form one separated collection. Every face with $k$ vertices therefore corresponds to a unique $kq$-subset.

Assume $c_I\ne0$ for all $I$. Scaling the individual exterior-face generators reduces $(A_0,\ell)$ to the differential given by their sum. This complex is the augmented simplicial cochain complex of $\Delta_{N,q}$:

$$
H^k(A_0,\ell)\cong\widetilde H^{k-1}(\Delta_{N,q};\mathbb C).
\tag{10}
$$

No property of the original algebra is inferred from a change of its multiplication at $t=0$.

## Exact chain splitting

Take the anchor vertex $v=\{1,\ldots,q\}$. In the incompatibility graph, its closed neighborhood is the set of $q$-subsets with minimum at most $q$. Any two such vertices have intersecting interval hulls: each has maximum at least $q$. Thus the closed neighborhood is a clique in that graph, and a face of $\Delta_{N,q}$ contains at most one of its vertices.

Write $R$ for vertices outside the closed neighborhood and $R_u$ for vertices compatible with a neighbor $u\ne v$. The corresponding face-algebra complex decomposes as a vector space into

$$
B_R\oplus x_vB_R\oplus
\bigoplus_{u\ne v,\ \min u\le q}x_uB_{R_u}.
\tag{11}
$$

Here $R_u\subseteq R$, and the map $\pi_u:B_R\to B_{R_u}$ killing the other vertices is a chain map. Replace the second summand in (11) by

$$
\left\{x_va+\sum_u x_u\pi_u(a):a\in B_R\right\}.
\tag{12}
$$

The first summand maps to (12) by the identity, together with its internal differential. These two summands form the cone of the identity of $B_R$ and are contractible. Each remaining summand has its own internal differential, with a harmless minus sign. This is an explicit chain splitting; no generic-matrix assertion is used.

For the neighbor $u$, a compatible vertex must lie entirely below $\min u$ or above $\max u$. Since $\min u\le q$, there is no $q$-subset below it. Hence $B_{R_u}$ is exactly the analogous face-algebra complex on $N-\max u$ sites.

Define

$$
B_{N,q}(z)=\sum_{k\ge0}\dim H^k(A_0,\ell)\,z^k,\qquad
b_{r,q}=\binom{r-1}{q-1}-\binom{r-q-1}{q-1}.
$$

The number of neighbors $u$ with $\max u=r>q$ is $b_{r,q}$. Equation (11) proves

$$
\boxed{
B_{N,q}(z)=z\sum_{r=q+1}^{N}b_{r,q}B_{N-r,q}(z)\qquad(N\ge q),}
\tag{13}
$$

with $B_{N,q}=1$ for $0\le N<q$. In particular $B_{q,q}=0$. This is a general recurrence, not an enumeration of physical instances.

## Complete first-page generating function

Since

$$
\sum_{r\ge q+1}b_{r,q}x^r
=x^q\left(\frac{1-x^q}{(1-x)^q}-1\right)=:A_q(x),
$$

equation (13) gives

$$
\boxed{
\sum_{N\ge0}B_{N,q}(z)x^N
=\frac{(1-x^q)/(1-x)}{1-zA_q(x)}.}
\tag{14}
$$

Equivalently,

$$
\boxed{
\dim H^k(A_0,\ell)
=[x^N]\frac{1-x^q}{1-x}\,A_q(x)^k.}
\tag{15}
$$

Every coefficient $b_{r,q}$ is positive for $r\ge q+1$. Consequently, for $N\ge q$,

$$
H^k(A_0,\ell)\ne0
\quad\Longleftrightarrow\quad
1\le k\le\left\lfloor\frac{N}{q+1}\right\rfloor.
\tag{16}
$$

For $k\ge1$, existence follows by taking $k-1$ entries equal to $q+1$, the last entry equal to $N-(k-1)(q+1)$, and remainder zero in (15). The reverse implication follows because every factor of $A_q$ has degree at least $q+1$.

At degree one there is a simpler closed formula. A vertex is isolated exactly when it meets both the first and the last $q$ sites. Every other vertex is connected to one of the two anchors $\{1,\ldots,q\}$ and $\{N-q+1,\ldots,N\}$, and those anchors are adjacent when $N\ge2q$. Thus all nonisolated vertices form one component, and

$$
\boxed{
\dim H^1(A_0,\ell)
=\binom Nq-2\binom{N-q}{q}+\binom{N-2q}{q}
\qquad(N\ge2q).}
\tag{17}
$$

For $N>3q$, physical degree $q$ lies outside the closed RC window. Equation (17) is positive there. In particular, at every even $N>3q$ this special fiber violates the required nonzero-index concentration. Therefore this canonical straightening model cannot prove RC merely by showing concentration on its special fiber. The conclusion concerns this degeneration, not the full coefficient space.

As an internal consistency identity, setting $z=-1$ in (14) gives

$$
\sum_{N\ge0}\left(\sum_k(-1)^k\binom N{kq}\right)x^N
=\frac{(1-x)^{q-1}}{(1-x)^q+x^q}.
$$

This follows algebraically from (14); no numerical check is needed.

## A delayed actual deformation class

The differential of (6) on a degree-one generator is

$$
d_t x_I
=\sum_{\substack{|J|=q\\I\cap J=\varnothing}}
c_J\epsilon(J,I)t^{w(I)+w(J)-g(I\sqcup J)}x_{I\sqcup J}.
\tag{18}
$$

All entries retain their actual shared coefficients $c_J$. Take $N>2q$ and the isolated vertex $I_*=\{1,\ldots,q-1,N\}$. Its first nonzero raw differential occurs at exactly

$$
\boxed{R_{N,q}=2q(q-1)(N-q).}
\tag{19}
$$

To prove this, write $J=\{j_1<\cdots<j_q\}$, with $q\le j_1$ and $j_q\le N-1$. Put $s_0=q(q-1)/2$. The two factors in (4) are

$$
N-j_1,\qquad \sum_{a=2}^qj_a-s_0.
$$

For fixed $j_1$, the second is minimized uniquely by $j_a=j_1+a-1$, giving $(q-1)j_1$. The remaining product $j_1(N-j_1)$ is concave on $q\le j_1\le N-q$ and has its minimum at the two endpoints. This proves (19). The only minimizing subsets are

$$
J_L=\{q,\ldots,2q-1\},\qquad
J_R=\{N-q,\ldots,N-1\}.
\tag{20}
$$

Let

$$
A=\{1,\ldots,q\},\quad B=\{N-q+1,\ldots,N\},
$$

$$
B_L=\{q+1,\ldots,2q-1,N\},\qquad
A_R=\{1,\ldots,q-1,N-q\}.
$$

Both exterior signs in (18) for (20) are positive, since each $J$ lies after the first $q-1$ elements and before $N$. The first raw coefficient is

$$
[t^{R_{N,q}}]d_t x_{I_*}
=c_{J_L}x_{A\sqcup B_L}+c_{J_R}x_{A_R\sqcup B}.
\tag{21}
$$

These are special-fiber boundaries. The only neighbor of $B_L$ is $A$, and the only neighbor of $A_R$ is $B$, so

$$
d_0x_{B_L}=c_Ax_{A\sqcup B_L},\qquad
d_0x_{A_R}=-c_Bx_{A_R\sqcup B}.
$$

For $c_Ac_B\ne0$, the explicit corrected representative

$$
\boxed{
x_{I_*}+t^{R_{N,q}}
\left(-\frac{c_{J_L}}{c_A}x_{B_L}
+\frac{c_{J_R}}{c_B}x_{A_R}\right)}
\tag{22}
$$

has differential divisible by $t^{R_{N,q}+1}$. Thus the leading nonzero raw coefficient does not remove this first-page class.

Since special-fiber degree-zero cohomology is zero for $N\ge q$, there is no incoming higher differential that could kill this degree-one class before its outgoing obstruction appears. Its literal representative already has no outgoing coefficient below (19), and (22) removes that coefficient too. Consequently an argument using a fixed bounded filtration order in this canonical model cannot remove all isolated classes as $N$ grows. This is a property of the specified weight filtration, not a filtration-independent lower bound on the difficulty of RC.

## Exact continuation problem

The chain splitting (11)--(12), applied recursively, supplies a contraction of $(A_0,d_0)$ onto the vector space $H$ with dimensions (15). Work over the rational coefficient field $K=\mathbb C(c_I)$ and write $d_t=d_0+\delta$. Since $\delta$ has strictly positive $t$-valuation, the effective differential on $H\otimes K[[t]]$ is well-defined by successive elimination of the contractible blocks. With contraction $h$, inclusion $i$, and projection $\pi$, it has the explicit form

$$
\boxed{
D_{\mathrm{eff}}(t)=\pi\delta(1+h\delta)^{-1}i
=\pi\delta i-\pi\delta h\delta i+\pi\delta h\delta h\delta i-\cdots.}
\tag{23}
$$

The series converges $t$-adically. Each coefficient is a finite sum of actual coefficient products and the anchor inverses introduced by the fixed contraction. It must not be replaced by a matrix with independent path weights. Formula (22) exhibits exactly why the correction terms in (23) matter.

After adjoining $t^{-1}$, this effective complex computes the actual residue-zero generic cohomology of (8). A concentration theorem for (23), together with compatible residue-module versions, would provide a genuine uniform route to RC. Neither those ranks nor a surviving off-window generic class have been proved here. The positive special-fiber dimensions in (17) are not a counterexample to RC: upper semicontinuity permits all of them to disappear on the nonzero fibers.

The completed contribution is the coefficient-preserving flat model, its exact full first-page cohomology, and the delayed corrected deformation calculation. The remaining task is control of the correlated higher effective differential, not another special-fiber Hilbert-series calculation.
