# Derived depth of the ordinary square-jet Koszul complex

Date: 2026-10-28. Status: the exact local-duality reduction, transgression filtration, canonical-module endpoint, and symmetric-square torsion reduction below are proved. They retain the ordinary Koszul complex. Vanishing in the requested degree is not established, and no counterexample to that vanishing is claimed. The stronger Cohen–Macaulay route is excluded uniformly. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This task is distinct from the direct last-variable argument assigned to the rectangle branch. The accepted last-variable regularity of $H_0$ is used without rechecking its proof. No finite n enumeration or numerical rank calculation is used, and the restricted-boundary module from the rectangle lift is not substituted for ordinary homology.

## Exact complex and grading

Let $n\ge2$, put $m=n+1$, and set

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
\mathfrak m=(a_0,\ldots,a_n),\qquad
b_r=\sum_{i+j=r}a_i a_j\quad(0\le r\le n),
\qquad I=(b_0,\ldots,b_n).
$$

Use the ordinary Koszul DGA

$$
K_i=R(-2i)^{\binom mi},\qquad de_r=b_r,
\qquad H_i=H_i(K).
\tag{1}
$$

Each $a_i$ has degree one and each exterior generator $e_r$ has internal degree two. Thus coefficient degree n in $H_1$ means internal degree

$$
d=n+2=m+1.
\tag{2}
$$

This is the explicit Koszul model in [Gorsky–Oblomkov–Rasmussen, Section 3.1](https://arxiv.org/html/1206.2226v2#S3.SS1), with their number of variables equal to m. Their conjectural identification with stable knot homology is not used.

We use the shift convention $M(s)_d=M_{d+s}$ and graded dual $M^\vee_d=\operatorname{Hom}_{\mathbb C}(M_{-d},\mathbb C)$.

## Exact support and the Cohen–Macaulay boundary

The radical of I is

$$
\sqrt I=(a_0,\ldots,a_{\lfloor n/2\rfloor}).
\tag{3}
$$

Indeed $b_0=a_0^2$ puts $a_0$ in every prime above I. Inductively, $b_{2j}$ modulo the preceding variables is $a_j^2$, giving every displayed variable. Conversely, every term of every $b_r$ contains one of them. Hence

$$
g=\operatorname{grade}I=\left\lceil\frac m2\right\rceil,
\qquad s=\dim(R/I)=m-g=\left\lfloor\frac m2\right\rfloor.
\tag{4}
$$

The Koszul grade theorem gives $H_i=0$ for $i>s$, and every $H_i$ is supported on $V(I)$.

[Bai–Gorsky–Kivinen, Corollary 5.4](https://arxiv.org/html/1805.01593v1#S5) proves $\operatorname{pd}_R(R/I)=\lceil2m/3\rceil$. Auslander–Buchsbaum therefore gives

$$
\boxed{\operatorname{depth}(R/I)=\left\lfloor\frac m3\right\rfloor.}
\tag{5}
$$

For every $m\ge4$, this is strictly less than the dimension in (4). Thus the actual square-jet ideal is not strongly Cohen–Macaulay in that range: already its zeroth Koszul homology is not Cohen–Macaulay. This is a uniform obstruction to that proposed proof route, not an obstruction to positive depth of $H_1$.

The accepted [last-coefficient lemma](rectangle-jet-contraction.md#the-last-jet-coefficient-is-regular) nevertheless says that $a_n$ is regular on $R/I$ for all m in this task. Positive depth of $H_0$ is fully compatible with (5); it does not imply the needed depth of $H_1$.

## Local duality and the correct critical degree

Graded local duality gives

$$
\boxed{
\bigl[H_{\mathfrak m}^0(H_1)_d\bigr]^*
\cong
\operatorname{Ext}_R^m(H_1,R(-m))_{-d}
=\operatorname{Ext}_R^m(H_1,R)_{-d-m}.}
\tag{6}
$$

Consequently the requested vanishing is equivalent to

$$
\boxed{\operatorname{Ext}_R^m(H_1,R)_{-2m-1}=0.}
\tag{7}
$$

The degree $-2m-1$ in (7) is the degree in the unshifted Ext module. It is different from the degree $-1$ in the self-dual Koszul abutment below; confusing these two shifts loses the critical grading.

## The precise transgression filtration

Apply the Čech complex for $\mathfrak m$ to the full free complex K. The spectral sequence taking Koszul homology first has

$$
E_2^{j,i}=H_{\mathfrak m}^j(H_i),\qquad
d_r:E_r^{j,i}\longrightarrow E_r^{j+r,i+r-1},
\tag{8}
$$

with total cohomological degree $j-i$.

The other spectral sequence has only the free-module local-cohomology row $j=m$. Its internal grading can be checked term by term:

$$
\bigl[H_{\mathfrak m}^m(K_i)_d\bigr]^*
\cong R_{2i-m-d}^{\binom mi}
\cong [K_{m-i}(m)]_{-d}.
$$

Koszul self-duality therefore identifies the abutment as

$$
\boxed{
\mathbb H^k(R\Gamma_{\mathfrak m}K)_d
\cong H_k(K)_{m-d}^*.}
\tag{9}
$$

At $d=m+1$, the right side is $H_k(K)_{-1}^*=0$ for every k. The entire abutment vanishes in that internal degree.

There are no incoming differentials to $E_r^{0,1}$. Its only possible outgoing differentials are

$$
d_r:E_r^{0,1}\longrightarrow E_r^{r,r},\qquad 2\le r\le s.
\tag{10}
$$

For $r>s$ the target vanishes by (4). Since the total degree of the source is $-1$, its terminal term is zero. Thus $H_{\mathfrak m}^0(H_1)$ has a finite filtration whose successive quotients embed in subquotients of

$$
H_{\mathfrak m}^r(H_r),\qquad 2\le r\le s.
\tag{11}
$$

In particular,

$$
\boxed{
\dim H_{\mathfrak m}^0(H_1)_{m+1}
\le\sum_{r=2}^{s}\dim H_{\mathfrak m}^r(H_r)_{m+1}.}
\tag{12}
$$

Equivalently, the summands on the right are dual to

$$
\operatorname{Ext}_R^{m-r}(H_r,R)_{-2m-1}.
$$

Thus vanishing of these specific higher-homology Ext pieces would prove the target. Vanishing of the abutment alone does not: the transgressions in (10) are exactly how a nonzero first-homology torsion class could disappear.

## The highest possible target is a canonical-module defect

Write $A_0=R/I$ and

$$
\omega_{A_0}=\operatorname{Ext}_R^g(A_0,R(-m)),
\qquad g=\operatorname{grade}I.
$$

Koszul self-duality gives the standard top-homology identification, with its full internal shift,

$$
\boxed{H_s\cong\omega_{A_0}(-m),\qquad s=m-g.}
\tag{13}
$$

One way to see the shift is to use $\operatorname{Hom}_R(K,R)\cong K_{m-\bullet}(2m)$. At the first nonzero Ext degree g, only $\operatorname{Ext}_R^g(A_0,R)$ can contribute: all homology modules are annihilated by I, so their Ext below grade g vanishes. This gives $H_s(2m)=\operatorname{Ext}_R^g(A_0,R)$, which is (13).

Consequently the last possible target in (10), in the requested degree, is

$$
H_{\mathfrak m}^{s}(H_s)_{m+1}
\cong H_{\mathfrak m}^{s}(\omega_{A_0})_1.
$$

Its dual is the negative degree piece

$$
\boxed{
\bigl[H_{\mathfrak m}^{s}(H_s)_{m+1}\bigr]^*
\cong
\operatorname{Ext}_R^g(\omega_{A_0},R(-m))_{-1}.}
\tag{14}
$$

Thus the top transgression can be excluded by proving that the canonical bidual has no degree $-1$ piece. This does not follow merely from the nonnegative grading of $A_0$, and no such vanishing is assumed here. Even after removing this top target, the intermediate terms in (11) remain.

## The highest target vanishes uniformly for an even number of variables

There is an actual geometric calculation of (14) when $m=2s$. In this case $g=s$ and the unique reduced support is

$$
P=(a_0,\ldots,a_{s-1}),\qquad
S_0=R/P=\mathbb C[a_s,\ldots,a_{2s-1}].
$$

**Proposition.** For every even m,

$$
\boxed{\omega_{A_0}\cong S_0(-s),\qquad
H_s\cong S_0(-m-s),\qquad
H_{\mathfrak m}^s(H_s)_{m+1}=0.}
\tag{14a}
$$

**Proof.** Localize at P. For $0\le j,i<s$, the linear coefficient of $a_i$ in $b_{s+j}$ modulo $P^2$ is $2a_{s+j-i}$. Modulo P it is zero when $i>j$, while the diagonal coefficient is $2a_s$. Thus the s equations $b_s,\ldots,b_{2s-1}$ span $P_P/P_P^2$: their triangular coefficient matrix has invertible diagonal in $R_P$. Nakayama's lemma gives

$$
I_P=P_P.
$$

Therefore the kernel $L=P/I$ of $A_0\to S_0$ is supported on a proper closed subset of the unique s-dimensional support and has dimension at most $s-1$. Hence its grade over R is at least $s+1$, so its Ext groups in degrees $s-1$ and s vanish. Applying $\operatorname{Ext}_R^s(-,R(-m))$ to

$$
0\to L\to A_0\to S_0\to0
$$

gives $\omega_{A_0}=\omega_{S_0}=S_0(-s)$. Equation (13) gives the second identification. Finally the top local cohomology of the s-variable polynomial ring $S_0$ has no degree greater than $-s$. At internal degree $m+1$, the second identification asks for degree $1-s$ in that local cohomology, which is zero. $\square$

Thus, for an even number of variables, the final target in (10) is absent in the critical degree by the actual jet geometry. This removes one transgression uniformly; it does not remove the intermediate targets $H_{\mathfrak m}^r(H_r)_{m+1}$ for $2\le r<s$.

## The ordinary syzygetic kernel contains all maximal-ideal torsion

Let $Z_1=\ker d_1$ and $B_1=\operatorname{im}d_2$ for (1), and define

$$
\Delta(I)=\frac{Z_1\cap I K_1}{B_1}.
\tag{15}
$$

Reduction of cycle coefficients modulo I gives an exact sequence

$$
0\longrightarrow\Delta(I)\longrightarrow H_1
\longrightarrow Q\longrightarrow0,
\qquad Q\subseteq(R/I)(-2)^m.
\tag{16}
$$

Because $a_n$ is regular on $R/I$, it is regular on Q. Hence

$$
\boxed{H_{\mathfrak m}^0(H_1)=H_{\mathfrak m}^0(\Delta(I)).}
\tag{17}
$$

There is a grading-preserving identification

$$
\boxed{\Delta(I)\cong\ker(\operatorname{Sym}_R^2I\to I^2).}
\tag{18}
$$

For a direct description, write a cycle in $I K_1$ as $z=\sum_i z_i e_i$, with $z_i=\sum_j c_{ij}b_j$. Send its class to $\sum_{i,j}c_{ij}b_i\odot b_j$ in $\operatorname{Sym}^2I$. Different choices of the coefficients $c_{ij}$ differ by relations defining the symmetric square, and a Koszul boundary maps to zero. Conversely, a symmetric relation whose product is zero supplies such a cycle. A symmetric-square presentation relation lifts to an I-multiple of a Koszul cycle, which is a Koszul boundary because each $b_i$ acts null-homotopically on K. These constructions are inverse.

Since $I^2$ is a submodule of the domain R, it has no maximal-ideal torsion. Combining (17)--(18) therefore yields the further exact reduction

$$
\boxed{H_{\mathfrak m}^0(H_1)
\cong H_{\mathfrak m}^0(\operatorname{Sym}_R^2I).}
\tag{19}
$$

Thus a proof that the actual jet ideal is syzygetic, or merely that the symmetric square has no degree-$(m+1)$ maximal-ideal torsion, would settle the requested ordinary-homology vanishing. Neither syzygeticity nor linear type has been established here. Algebraic independence of the quadrics does not by itself give either property.

## The derived last-variable boundary

The exact sequence of free complexes

$$
0\to K(-1)\xrightarrow{\ a_n\ }K\to K/a_nK\to0
$$

gives, using regularity on $H_0$,

$$
H_1(K/a_nK)\cong H_1/a_nH_1.
\tag{20}
$$

This is not a proof that $a_n$ is regular on $H_1$. The possible kernel is detected one homological degree higher:

$$
\boxed{
0\to H_2/a_nH_2
\to H_2(K/a_nK)
\to (0:_{H_1}a_n)(-1)
\to0.}
\tag{21}
$$

The special-fiber complex in (21) is the actual reduction of all $b_0,\ldots,b_n$ modulo $a_n$; it is not silently replaced by a shorter jet sequence. Surjectivity of the first map in (21) would prove full last-variable regularity of $H_1$. The direct proof of that statement belongs to the separate rectangle branch.

## Remaining obligation

The requested degree is now located exactly in three equivalent or sufficient targets: the Ext piece (7), the symmetric-square torsion piece (19), or exclusion of every possible transgression target in (11) at degree $m+1$. The top target has the canonical-bidual description (14).

The ordinary critical-degree torsion has not been proved zero. The accepted zeroth-homology filtration cannot be promoted to a strong Cohen–Macaulay theorem, and the known depth of $H_0$ does not remove the higher transgressions. No assertion about the restricted rectangle-boundary module follows without the separate comparison required there.
