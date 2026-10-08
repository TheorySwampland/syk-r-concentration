# Collective exterior strength forces bounded Koszul exactness

Date: 2026-10-08. Author: Lacia, `/root/exterior_strength_bridge`. Status: complete contributor derivation. The block, grading, spectator, and degeneration arguments were independently checked by `/root/exterior_strength_bridge/block_bridge_check`; the literature input has its separate contributor check recorded in the linked source. This note has not yet received a fresh whole-source review. No matrix computation, parameter scan, certificate replay, aggregate edit, or commit is used. The Markdown style skill is applied.

There is a genuine exterior-algebra bridge from sufficiently large collective exterior strength to low-degree Koszul exactness. The proof uses a finite block witness and a linear degeneration, so it does not replace exterior forms by independent polynomial variables. The resulting strength threshold exists uniformly in the ambient dimension. A sufficient lower bound for the actual Laughlin coefficient net remains unproved.

## Statement

Work over $\mathbb C$. Fix an even integer $r\ge2$, a number $s\ge1$ of forms, and a coefficient cutoff $K\ge0$. For $F\in\Lambda^rV$, define exterior strength by

\[
\operatorname{str}(F)=\min\left\{a:F=\sum_{j=1}^a G_j\wedge H_j,\quad
1\le\deg G_j<r,\quad\deg H_j=r-\deg G_j\right\},
\qquad\operatorname{str}(0)=0.
\]

For an ordered tuple $A=(A_1,\ldots,A_s)$, put

\[
\operatorname{cstr}(A)=
\min_{0\ne c\in\mathbb C^s}\operatorname{str}\left(\sum_i c_iA_i\right).
\tag{1}
\]

The combination in (1) is allowed to be zero, so a dependent tuple has collective strength zero.

**Theorem.** There is a finite integer $S(r,s,K)$, independent of $\dim V$, such that if $\operatorname{cstr}(A)>S(r,s,K)$, then for every $0\le p\le K$ the sequence

\[
\Lambda^2\mathbb C^s\otimes\Lambda^{p-r}V
\xrightarrow{d_2}
\mathbb C^s\otimes\Lambda^pV
\xrightarrow{d_1}
\Lambda^{p+r}V
\tag{2}
\]

is exact at its middle term. Exterior degrees below zero are zero, and

\[
d_1(e_i\otimes\beta)=A_i\wedge\beta,
\qquad
d_2((e_i\wedge e_j)\otimes\gamma)
=e_i\otimes(A_j\wedge\gamma)-e_j\otimes(A_i\wedge\gamma).
\tag{3}
\]

The conclusion remains true after any finite-dimensional spectator enlargement of $V$.

For the desired three-form, own-degree case $s=3,K=r$, the conclusion reads

\[
\ker\left(\mathbb C^3\otimes\Lambda^rV\xrightarrow{\wedge}\Lambda^{2r}V\right)
=\operatorname{span}\{e_i\otimes A_j-e_j\otimes A_i:i<j\}.
\tag{4}
\]

Thus the entire degree-$r$ coefficient syzygy is Koszul, including the shared coefficient required by the derivative argument.

## Block witness

Put $t=K+1$. First take $t$ disjoint vector spaces $U_1,\ldots,U_t$ of dimension $r$, choose a nonzero volume $b_j\in\Lambda^rU_j$, and set

\[
U=\bigoplus_{j=1}^t U_j,
\qquad B=\sum_{j=1}^t b_j.
\tag{5}
\]

We prove that multiplication by $B$ is injective in every source degree $p\le K$.

In each block, decompose its exterior algebra into

\[
\Lambda U_j=\operatorname{span}\{1,b_j\}
\oplus\bigoplus_{a=1}^{r-1}\Lambda^aU_j.
\tag{6}
\]

On the two-dimensional first summand, multiplication by $b_j$ is the raising operator of the standard $\mathfrak{sl}_2$ representation. It is zero on the other summands. Because $r$ is even, raising operators on different blocks commute without a parity sign.

Fix a tensor sector in which $k$ blocks are in partial-occupancy summands of (6). Let their total exterior degree be $a$, so $a\ge k$. The remaining $t-k$ blocks are standard two-dimensional representations. A vector with $h$ full blocks among them has total exterior degree

\[
p=a+rh.
\]

On a tensor product of $t-k$ standard representations, the total raising operator is injective when $2h<t-k$. This is the usual weight decomposition of finite-dimensional $\mathfrak{sl}_2$ modules: a kernel vector for the raising operator can only have a nonnegative highest weight, whereas the weight at this level is $2h-(t-k)$. Here the required inequality follows from

\[
k+2h\le a+rh=p\le K<t.
\tag{7}
\]

Every sector is therefore injective. In fact the smallest annihilator degree is exactly $t$: a product of one nonzero vector from each $U_j$ is killed by every $b_j$, hence by $B$.

Now use $s$ separate copies of this construction. Write

\[
W=\bigoplus_{i=1}^s W_i,
\quad W_i=\bigoplus_{j=1}^t U_{ij},
\quad B_i=\sum_{j=1}^t b_{ij},
\quad\dim W=srt.
\tag{8}
\]

The exterior algebra is a tensor product of the algebras $E_i=\Lambda W_i$, and the Koszul complex on $(B_1,\ldots,B_s)$ is the tensor product over $\mathbb C$ of the two-term complexes

\[
E_i(-r)\xrightarrow{B_i\wedge-}E_i.
\tag{9}
\]

The shift gives a Koszul generator internal degree $r$. The $H_1$ of (9) is $\operatorname{Ann}_{E_i}(B_i)$ with that shift; its coefficient degree starts at $K+1$. Its $H_0$ is $E_i/(B_i)$, which has no negative degrees.

Künneth therefore expresses total $H_1$ as a direct sum of one annihilator factor, with the other factors in $H_0$. Every such summand has internal degree at least $r+K+1$, or coefficient degree at least $K+1$. This proves (2) through coefficient degree $K$ for the tuple (8).

If an arbitrary exterior spectator algebra $\Lambda Z$ is added, the Koszul complex acquires a tensor factor $\Lambda Z$ with zero differential. Its degrees are nonnegative, so the same vanishing through coefficient degree $K$ persists. This proves the precise spectator stability needed below.

## Specialization transfer

Suppose that a tuple $A\in(\Lambda^rV)^s$ admits one common linear map $\phi:V\to W$ such that

\[
(\Lambda^r\phi)(A_i)=B_i\qquad(1\le i\le s),
\tag{10}
\]

where $B$ is the witness (8). Then $\phi$ is surjective. Indeed each $B_i$ belongs to $\Lambda^r(\operatorname{im}\phi)$, and the joint support of the $B_i$ is all of $W$. To check the latter directly, contraction of $B_i$ by a covector is a sum in the separate spaces $\Lambda^{r-1}U_{ij}$; its vanishing forces the covector to vanish on every $U_{ij}$.

Split $V=W\oplus Z$ using $\phi$, and let $g_\tau$ be the identity on $W$ and scalar multiplication by $\tau$ on $Z$. The tuple

\[
A_i(\tau)=(\Lambda^rg_\tau)(A_i)
\]

is polynomial in $\tau$. For $\tau\ne0$ it is equivalent to $A$ by an invertible linear change of variables. At $\tau=0$ it is $B$ supported on $W$, with the arbitrary spectators $Z$.

For each fixed coefficient degree, (2) is a finite complex with polynomial matrices. Its middle homology dimension is

\[
\dim(\mathbb C^s\otimes\Lambda^pV)
-\operatorname{rank}d_1(\tau)-\operatorname{rank}d_2(\tau),
\tag{11}
\]

which is upper semicontinuous. It vanishes at $\tau=0$ by the block construction, so it vanishes on a nonempty open neighborhood and hence at a nonzero parameter. All nonzero parameters are equivalent to $A$, proving (2) for $A$. Killing any further spectator variables in (10) proves the claimed enlargement as well.

This argument does not require an individual non-Koszul relation to remain nonzero under a projection. The whole homology is controlled by the special fiber, including coefficient directions in the quotient kernel.

## Strength input

The source-checked [collective exterior universality proposition](exterior-collective-strength-universality.md) supplies a constant $C(r,s,n)$ such that collective strength above it makes the map

\[
\operatorname{Hom}(V,\mathbb C^n)\longrightarrow(\Lambda^r\mathbb C^n)^s,
\qquad\phi\longmapsto((\Lambda^r\phi)A_i)_i,
\]

surjective. The proposition is deduced from Corollary 2.5.4 and Lemma 3.2.3 of Bik–Danelon–Draisma–Eggermont, [*Universality of high-strength tensors*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9054888/). Its deduction explicitly verifies the exterior strength convention, a common map for the whole tuple, and the treatment of dependent tuples. The ambient field, the exterior-power polynomial functor, and the finite-dimensional target here satisfy its hypotheses.

Take

\[
S(r,s,K)=C(r,s,sr(K+1)).
\tag{12}
\]

Universality gives (10) for the witness (8), and specialization transfer proves the theorem. The literature gives existence of this constant; no effective numerical threshold is extracted here.

## Actual Laughlin requirement

For even $r\ge4$ and odd $m$, the three actual forms

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{a=1}^r(1-zu_a)^m,
\qquad j=0,1,2,
\]

belong to $\Lambda^r\mathbb C[u]_{\le m(r-1)+2}$. They are independent because their nonzero alternating polynomial representatives have distinct total degrees $mr(r-1)/2+j$. Their parity, coefficient field, common ambient space, and tuple size therefore match the theorem exactly. For these forms the new sufficient condition is

\[
\boxed{\operatorname{cstr}(A_0,A_1,A_2)>S(r,3,r).}
\tag{13}
\]

Equation (13), or an explicit common specialization to the $3r(r+1)$-dimensional block witness, would prove their complete degree-$r$ Koszul statement. Any common specialization to that witness must at least satisfy the dimension constraint $m(r-1)+3\ge3r(r+1)$; this constraint alone gives no such specialization.

No accepted Laughlin result currently establishes (13). Individual wedge injection, absence of linear coefficient syzygies, and independence of scalar quadratic products are different conditions; none is substituted for exterior strength here. Consequently this note supplies a proved sufficient bridge and an exact new missing hypothesis, not higher-$r$ Laughlin exactness, a new generic RC range, or a proof of full RC.
