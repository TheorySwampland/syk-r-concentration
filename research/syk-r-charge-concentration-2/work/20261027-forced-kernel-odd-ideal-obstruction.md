# Forced kernel from an odd coefficient ideal

Date: 2026-10-27. Author: Lacia research team. Status: uniform explicit-family obstruction for the full special pencil kernel, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite physical instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

An odd-factor obstruction in the actual coefficient quotient produces a nonzero special linear kernel of the full pencil, not only a kernel of its reduced normal test. This excludes every vector-weighted construction in the two-form pencil $\langle L,A\rangle$, and excludes a bounded number of cubic-power blocks once $q$ is large enough. These special coefficient pairs lie outside the balanced, surjective-row open; they are not generic counterexamples. No single-coefficient injection witness is constructed here.

## Actual coefficient change

Let $q=2s+3\ge5$, let $\dim W=N=6s+6$, and fix a symplectic two-form $L$. Put

\[
D=L^s,\qquad m=q-4=2s-1,
\qquad M=(D:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W)^{-1}.
\]

For arbitrary actual coefficients $\alpha\in\Lambda^{q-1}W$ and $\beta\in\Lambda^qW$, write

\[
a_h=\tau\beta-v\alpha,
\qquad T_h=a_hMa_h,
\qquad v\in W.
\]

Parameter polynomials lie in $S=\operatorname{Sym}(W^*\oplus\mathbb C\tau)$.

The fixed source of special linear families is

\[
\mathcal V=(\Lambda^{q-3}W/\mathbb CD)\oplus\Lambda^{q-4}W,
\qquad (u,w)\longmapsto u_h=\tau u-vw.
\tag{1}
\]

There are two exact coefficient identities. For every odd cubic $\eta$,

\[
\boxed{\qquad T_{\alpha,\beta+D\eta}=T_{\alpha,\beta}.\qquad}
\tag{2}
\]

Indeed, for any odd $q$-form $a$ and source $r\in\Lambda^{q-3}W$,

\[
(a+D\eta)M((a+D\eta)r)
=aM(ar)+a\eta r+\eta ar+D\eta^2r
=aM(ar).
\]

The middle terms cancel and $\eta^2=0$. Apply the same calculation with $a=a_h$ and $\eta$ replaced by $\tau\eta$.

For a vector $x\in W$, the other identity is the exact base shear

\[
\boxed{\qquad
T_{\alpha,\beta+\alpha x}(\tau,v)
=T_{\alpha,\beta}(\tau,v-\tau x).
\qquad}
\tag{3}
\]

Thus both changes in the actual coefficient quotient

\[
\Lambda^qW/(D\Lambda^3W+\alpha W)
\tag{4}
\]

preserve the special-kernel question, with the source in (1) transformed by the corresponding shear. In particular, these are identities of the full actual pencil, independent of any balancedness assumption.

## Odd ideal theorem

**Theorem.** Suppose a representative of the coefficient class (4) satisfies

\[
\beta=\beta'+D\eta+\alpha x,
\qquad \beta'\in(\eta_1,\ldots,\eta_r),
\tag{5}
\]

where each $\eta_i$ is a homogeneous odd form of degree $d_i$, and

\[
\Delta=\sum_i d_i\le m=q-4.
\]

Then the fixed-source special-kernel space has dimension at least

\[
\boxed{\qquad
\dim\ker\bigl[(u,w)\mapsto T_h(\tau u-vw)\bigr]
\ge\binom{N-\Delta}{m-\Delta}>0.
\qquad}
\tag{6}
\]

No assumption that the product of all the generators is nonzero is required.

Choose a nonzero product $p=\prod_{i\in I}\eta_i$ with $I$ of maximal cardinality; the empty product is allowed. Every $\eta_j$ annihilates $p$. If $j\in I$, this follows from $\eta_j^2=0$ and graded commutativity. If $j\notin I$, a nonzero product would contradict maximality. Therefore $\beta'p=0$. Put $d=\deg p\le\Delta$. The subspace

\[
K=p\Lambda^{m-d}W\subset\Lambda^mW
\]

is annihilated by $\beta'$. Multiplication by a nonzero degree-$d$ exterior form has the elementary diagonal-minor rank bound

\[
\dim K\ge\binom{N-d}{m-d}\ge\binom{N-\Delta}{m-\Delta}.
\tag{7}
\]

For example, a nonzero coordinate coefficient of $p$ is detected independently by multiplying by all degree-$(m-d)$ monomials on its complement. The second inequality uses $d\le\Delta$ with the complementary lower index $N-m$ fixed.

For every $w\in K$, take the special family

\[
\boxed{\qquad
u_h=\tau(xw)-vw=-(v-\tau x)w.
\qquad}
\tag{8}
\]

Before the changes (2)--(3), its inner product with the odd coefficient is zero:

\[
(\tau\beta'-v\alpha)(-vw)=\tau v\beta'w=0.
\]

Hence it is a full kernel. Equations (2)--(3) give (8) for the original coefficient $\beta$. The map $w\mapsto([xw],w)$ into (1) is injective, proving (6).

These kernels are nonzero modulo the forced scalar line $D$. If $vw$ were a scalar polynomial multiple of $D$ for every $v$, multiplying by $v$ would make that scalar zero because $vD\ne0$ for every nonzero $v$. Then $vw=0$ for every $v$, forcing $w=0$ in this degree.

The corresponding quadratic family $\xi=\tau u_h$ also satisfies both [infinity compatibility conditions](20261025-quadratic-infinity-kernel.md#two-compatibility-conditions). Its value at $\tau=0$ is zero, and the associated primitive $-M(a_hu_h)$ is divisible by $\tau$.

The actual primitive component of this kernel is zero:

\[
\alpha(xw)-\beta w=-D\eta w.
\tag{9}
\]

Consequently the [zero-primitive elimination](20261025-fixed-column-linear-primitive-symbol.md#full-pencil-on-the-vector-koszul-family) shows that a pair satisfying (5) cannot simultaneously be balanced and have the required surjective column, equivalently the injective transposed row. The stronger quotient injection $(u,w)\mapsto[\alpha u-\beta w]\bmod D$ also fails directly by (9). The theorem is an obstruction to these coefficient constructions, not a failure of the generic target.

## Cubic-power coefficient

For a coefficient represented by

\[
\beta'=\sum_{i=1}^r B_i^s\eta_i,
\qquad B_i\in\Lambda^2W,\quad \eta_i\in\Lambda^3W,
\]

the theorem applies whenever $3r\le q-4$. It gives the full special-kernel bound

\[
\boxed{\qquad
\dim\ker\mathcal F_{\alpha,\beta}
\ge\binom{3q-3-3r}{q-4-3r},
\qquad 3r\le q-4.
\qquad}
\tag{10}
\]

Here $\mathcal F_{\alpha,\beta}$ denotes the fixed-source map in (6), and changes by (4) are permitted. Thus the number of cubic-power blocks in any successful construction of this type must exceed $(q-4)/3$. The statement includes dependent cubics and vanishing products among them.

## Two-form pencil coefficient

Now take the positive distinct-weight setting

\[
L=\sum_i e_if_i,\qquad A=\sum_i\lambda_i e_if_i,
\qquad \alpha=A^{s+1}
\]

of the [full primitive radical theorem](20261027-full-power-primitive-radical.md). Consider the entire vector-weighted pencil family

\[
\beta\in\operatorname{Sym}^{s+1}\langle L,A\rangle\cdot W.
\tag{11}
\]

Modulo (4), the monomials $L^{s+1}$ and $L^sA$ disappear into $D\Lambda^3W$, while $A^{s+1}W$ disappears into $\alpha W$. The remaining terms have the form

\[
\sum_{k=2}^s L^{s+1-k}A^k x_k
=LA^2\eta',
\qquad \deg\eta'=2s-3=q-6.
\tag{12}
\]

For $s\ge2$, the odd factor $\eta'$ has degree two below the source degree $m$. The theorem therefore gives

\[
\boxed{\qquad
\dim\ker\mathcal F_{\alpha,\beta}
\ge\binom{2q+3}{2}
\quad\text{for every coefficient in (11), }q\ge7.
\qquad}
\tag{13}
\]

If the representative (12) is zero, the whole space $\Lambda^mW$ supplies the kernels (8), so the bound still holds. At $s=1$, the entire family (11) is zero in (4), and this latter conclusion applies directly. In particular, adding arbitrarily many vector-weighted powers from the same pencil cannot produce the desired witness.

## Retained capacity and remaining explicit family

The highest singleton detector from the preceding note also cannot furnish a one-coefficient injection by itself. Its target dimension is

\[
h_s=2^{2s+2}\binom{3s+3}{2s+2},
\qquad
\dim V=\binom{6s+6}{2s-1}.
\]

Stirling's formula gives $h_s/\dim V=\Theta((16/27)^s)$. Thus, for sufficiently large $s$, projecting to only those outputs necessarily leaves a kernel for every fixed coefficient. Lower singleton outputs of the actual $Q_\beta$ must also be retained.

One larger explicit family is

\[
\beta=\sum_i f_i B_i(z),
\qquad B_i\in\bigl(\mathbb C[z_j:j\ne i]/(z_j^2)\bigr)_{s+1},
\tag{14}
\]

with independent paired forms $B_i$. It has a precise but unresolved structure. Let $E=\langle e_i\rangle$ and $F=\langle f_i\rangle$. A source of bidegree $(r,2s-1-r)$ maps under $Q_\beta$ to bidegree

\[
(s+r+2,\,3s+2-r).
\tag{15}
\]

Moreover, each nonzero coefficient term changes the source singleton set by adding its index $i$, or by removing $i$ when its $f_i$ meets a source $e_i$. The paired primitive maps preserve the other singleton indices. Hence the operator changes singleton count by exactly one. Different neighboring source sectors can still contribute to the same output, so these facts do not establish block injection.

Finally, a valid promotion must use the full fixed-source map

\[
\mathcal F_{\alpha,\beta}:\mathcal V\longrightarrow
S_3\otimes\Lambda^{2q}W,
\qquad (u,w)\longmapsto T_h(\tau u-vw).
\tag{16}
\]

Its entries are polynomial in the actual coefficient pair. Injection at one pair would therefore give a full nonempty rank-open condition, which could be intersected with the balanced and strong-alignment opens. At the power specialization, injection of $Q_\beta$ would only remove $w$; the constant kernel on that same pair would still have to vanish. Neither (14) nor the universal zero-common-kernel theorem supplies that single-pair assertion. The one-coefficient construction and the full forced-socle exclusion remain open.
