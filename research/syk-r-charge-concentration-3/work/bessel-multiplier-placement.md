# Bessel product rule and normalized primitive placement

Date: 2026-10-28. Status: the full chain product rule, the precise degree-compensated all-multiplier consequence, and the uniform failure of descent to the actual placement quotient are proved below. The full descended all-multiplier conductor is not proved zero. Ordinary second cycles are retained throughout.

The unit [entry](../ENTRY.md) was reread in full. The ordinary critical torsion lemma in [koszul-bessel-termination.md](koszul-bessel-termination.md) is completed input; this note does not reopen it. The remaining primitive-placement condition is the exact one in [rectangle-image-conductor.md](rectangle-image-conductor.md) and [rectangle-derived-conductor.md](rectangle-derived-conductor.md).

## The actual half complex and the full coefficient image

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
b_r=\sum_{i+j=r}a_i a_j\quad(0\le r\le2n),
$$

$$
K=R\otimes\Lambda(e_0,\ldots,e_n),\qquad de_r=b_r.
$$

Every $e_r$ has internal degree two. The permitted primitive coefficients use every full-square coefficient:

$$
A_j=\alpha_j\bigl(\mathbb C[B_0,\ldots,B_{2n}]_j\bigr)\subseteq R_{2j},
\qquad\alpha(B_r)=b_r.
\tag{1}
$$

Write $Z_{2,c}=\ker(d: R_c\otimes\Lambda^2E_0\to R_{c+2}\otimes E_0)$. For a fixed ordinary primitive

$$
p\in R_{n-2}\otimes\Lambda^2E_0,
\qquad dp=z_Q,
$$

the actual remaining condition is

$$
\boxed{hp\in A_{n-1}\otimes\Lambda^2E_0+Z_{2,2n-2}
\quad\text{for every }h\in R_n.}
\tag{2}
$$

The already proved ordinary lemma supplies such a fixed p under the all-multiplier premise. The choice of p is not otherwise restricted in the identities below.

## The corrected full chain operator

Use left contractions $\iota_s$ and set $\partial_i=\partial/\partial a_i$. All index pairs in the following sums are ordered:

$$
\widehat N_0=
\sum_{\substack{0\le i,j\le n\\i+j\ge n}}
a_{i+j-n}\partial_i\partial_j,
$$

$$
\widehat M=
\sum_{\substack{0\le j,s\le n\\j+s\ge n}}
e_{j+s-n}\partial_j\iota_s,
$$

$$
\boxed{\widehat N=\widehat N_0+4\widehat M-(n+1)\partial_n.}
\tag{3}
$$

This operator has homological degree zero and internal degree minus one. It is an actual chain operator:

$$
\boxed{[d,\widehat N]=0.}
\tag{4}
$$

Indeed, the first-order terms of $[d,\widehat N_0]$ cancel those of $[d,4\widehat M]$ by the same ordered convolution and antisymmetry calculation as in the ordinary Bessel proof. The only additional scalar second derivative is at $b_n$: the $n+1$ pairs with $i+j=n$ contribute
$-2(n+1)a_0\iota_n$. Since $[d,\partial_n]=-2a_0\iota_n$, the drift in (3) cancels it. In particular $\widehat N$ preserves every ordinary $Z_2$.

The old operator with all indices strictly below n, extended by keeping $a_n,e_n$ constant, has no such property on K. It satisfies

$$
[d,N^-]=-[N^-,c]\iota_n,
\qquad c=\sum_{i=1}^{n-1}a_i a_{n-i}.
\tag{5}
$$

Thus applying that old operator directly to the quotient in (2) would already mishandle ordinary second cycles.

## The exact scalar-multiplier rule

For $0\le k\le n$, define the full truncated unit derivation

$$
D_k=\sum_{j=k}^{n}a_{j-k}\partial_j
+2\sum_{s=k}^{n}e_{s-k}\iota_s.
\tag{6}
$$

These are actual chain derivations of K. For $s\le n$, their coefficient action gives $D_kb_s=2b_{s-k}$, matching $d(D_ke_s)$. This does not assert preservation of the full-square coefficient space (1), which also contains $b_{n+1},\ldots,b_{2n}$.

For every scalar polynomial h and every chain p,

$$
\boxed{
\widehat N(hp)=h\widehat Np
+\bigl(\widehat N_0h-(n+1)\partial_nh\bigr)p
+2\sum_{i=0}^{n}(\partial_i h)D_{n-i}p.}
\tag{7}
$$

The second-order scalar product rule contributes
$2\sum_i(\partial_i h)\sum_{j\ge n-i}a_{i+j-n}\partial_jp$. The exterior part contributes
$4\sum_i(\partial_i h)\sum_{s\ge n-i}e_{i+s-n}\iota_sp$. These combine to the final term of (7). The remaining scalar derivative is exactly the middle term, including the drift.

For comparison, the old operator has

$$
[N^-,h]p=(N_0^-h)p
+2\sum_{i=0}^{n-1}(\partial_i h)D^-_{n-i}p,
\tag{8}
$$

where $D^-_k$ stops its two sums at $n-1$ and keeps $a_n,e_n$ constant. Neither (8) nor a coefficient degree count upgrades it to preservation of the full image (1).

The degree-zero derivation in (6) is the full internal Euler operator:

$$
D_0=\sum_{i=0}^n a_i\partial_i+2\sum_{s=0}^n e_s\iota_s.
\tag{9}
$$

For the fixed primitive p in (2), $D_0p=(n+2)p$, whereas the scalar multiplier h has its separate degree n. These two degrees must not be interchanged in (7).

In particular, writing $t=a_n$, one has

$$
[\widehat N,t]=2D_0-(n+1).
$$

For a chain of internal degree d,

$$
\boxed{[\widehat N,t^k]p
=k(2d+k-n-2)t^{k-1}p.}
\tag{10}
$$

At the degree of p in (2), this gives
$[\widehat N,t^n]p=2n(n+1)t^{n-1}p$. Formula (10) controls the ordinary chain calculation; it does not remove a normalization-image term.

## What the all-multiplier condition actually implies

Let $D=2n-2$ and use the exact placement quotient

$$
\mathcal P=
\frac{R_D\otimes\Lambda^2E_0}
{A_{n-1}\otimes\Lambda^2E_0+Z_{2,D}}.
\tag{11}
$$

If (2) holds, choose permitted primitives $k_h\in A_{n-1}\otimes\Lambda^2E_0$ with $hp-k_h\in Z_{2,D}$, linearly in h. The complete square-symbol calculation in [koszul-bessel-square-image.md](koszul-bessel-square-image.md) proves

$$
\widehat N(A_j\otimes\Lambda^2E_0)
\subseteq R_1A_{j-1}\otimes\Lambda^2E_0.
\tag{12}
$$

Equations (4), (7), and (12) therefore give the exact consequence

$$
h\widehat Np+
\bigl(\widehat N_0h-(n+1)\partial_nh\bigr)p
+2\sum_i(\partial_i h)D_{n-i}p
\in R_1A_{n-2}\otimes\Lambda^2E_0+Z_{2,D-1}.
\tag{13}
$$

The coefficient degree is $D-1=2n-3$. Multiplying by a linear form $\ell$ restores degree D but changes the allowed coefficient space only to $\ell R_1A_{n-2}$; that space is not silently identified with $A_{n-1}$.

More precisely, define the actual image-error map

$$
\mathcal R_\ell:
\frac{A_{n-1}\otimes\Lambda^2E_0}
{(A_{n-1}\otimes\Lambda^2E_0)\cap Z_{2,D}}
\longrightarrow\mathcal P,
\qquad[k]\longmapsto[\ell\widehat Nk].
\tag{14}
$$

It is well-defined because (4) preserves $Z_2$, and multiplication by $\ell$ also preserves $Z_2$. The exact degree-compensated all-multiplier identity is

$$
\boxed{
\left[\ell\left(
h\widehat Np+
(\widehat N_0h-(n+1)\partial_nh)p
+2\sum_i(\partial_i h)D_{n-i}p
\right)\right]
=\mathcal R_\ell([k_h]).}
\tag{15}
$$

The class $[k_h]$ in the source of (14) is canonical: two permitted primitives of $hz_Q$ differ by a permitted ordinary second cycle. Thus (15) retains the correlations in h and every ordinary primitive ambiguity. It does not replace the right-hand side by zero.

## A uniform obstruction even after second-cycle correction

The map (14) need not vanish. The failure persists after allowing every ordinary second cycle, not merely at the level of raw coefficients.

First, for every $f\in R_D$,

$$
\boxed{
f e_0\wedge e_1\in
A_{n-1}\otimes\Lambda^2E_0+Z_{2,D}
\quad\Longleftrightarrow\quad f\in A_{n-1}.}
\tag{16}
$$

Only the forward direction requires proof. Its hypothesis gives a permitted primitive for the two-component cycle
$d(fe_0\wedge e_1)=f(b_0e_1-b_1e_0)$. Lift its two nonzero coefficients by the actual isomorphism $\alpha_n:S_n\to R_{2n}$. A permitted primitive implies that their contraction with the independent variables $B_0,B_1$ is zero. Coprimality of $B_0,B_1$ then forces the lifts to be $-B_1L,B_0L$ for some $L\in S_{n-1}$. Applying $\alpha$ and canceling a nonzero $b_0$ or $b_1$ gives $f=\alpha_{n-1}(L)$. No restriction on the support of the correcting second cycle was made.

Now take the permitted chain

$$
k=t^{2n-2}e_0\wedge e_1
=b_{2n}^{n-1}e_0\wedge e_1.
$$

Its exterior degree is two. Applying (3), including all exterior terms and the drift, gives

$$
\boxed{\widehat Nk
=2(n-1)(n+4)t^{2n-3}e_0\wedge e_1.}
\tag{17}
$$

Indeed $\widehat N_0$ contributes $(2n-2)(2n-3)$, $4\widehat M$ contributes $8(2n-2)$, and the drift contributes $-(n+1)(2n-2)$, all multiplying the displayed power of t.

The saved residue witness in [rectangle-image-conductor.md](rectangle-image-conductor.md) is
$a_0^{2n-3}a_n\notin A_{n-1}$. Reversing the coefficients $a_i\mapsto a_{n-i}$ preserves the full-square image, so

$$
a_0t^{2n-3}\notin A_{n-1}.
$$

Equations (16)--(17) now prove

$$
\boxed{\mathcal R_{a_0}([k])\ne0\qquad(n\ge2).}
\tag{18}
$$

Consequently the degree-preserving operator $a_0\widehat N$ does not descend to (11). This is a uniform actual-quotient obstruction. The chain k is not asserted to occur as the entire all-h family of a nonzero descended source, so (18) is not a conductor counterexample.

## A correlated identity from all degree-n multipliers

The all-h premise also supplies compatibility between different permitted primitives. Let $g\in R_{n-1}$ and choose $k_{a_i g}$ as above. Then

$$
w_g=\sum_{i=0}^n a_{n-i}k_{a_i g}-e_n\,g z_Q
\in Z_{2,2n-1},
\tag{19}
$$

because applying d gives $b_ngz_Q-b_ngz_Q=0$. This identity retains the actual second cycle $w_g$.

Set $H=\sum_{r=0}^n e_r\partial_r$. Directly from (3) and (6),

$$
[\widehat N,e_n]=4H,
\qquad
\sum_{i=0}^n a_{n-i}[\widehat N,a_i]
=2\{d,H\}-(n+1)a_0.
\tag{20}
$$

Applying $\widehat N$ to (19) therefore gives, modulo $Z_{2,D}$, the exact family relation

$$
\sum_{i=0}^n a_{n-i}\widehat Nk_{a_i g}
+\sum_{i=0}^n\bigl(2D_i-(n+1)\delta_{i0}\bigr)k_{a_i g}
\equiv e_n\widehat N(gz_Q)+4H(gz_Q).
\tag{21}
$$

This is a potential place for an additional source-specific or normalization-image identity. It does not itself say that the left-hand image errors belong to $A_{n-1}$: the $D_i$ preserve the half Koszul complex but need not preserve the full-square image. Dropping either that image error or the ordinary cycle in (19) would strengthen the statement without proof.

## Remaining all-multiplier issue

The full chain correction removes the ordinary second-cycle difficulty in applying a Bessel operator. Equations (13)--(15) identify the surviving normalization-image term precisely, and (18) proves that a linear degree compensation does not automatically remove it even in the actual second-cycle quotient. The all-h family has the correlated identity (21), but no proof here forces its canonical error classes to vanish, nor proves that their cancellation implies $p\in Z_2$ or $Q=0$.

The remaining task is therefore an actual compatibility or faithful-detection statement for the permitted primitive family, beyond the ordinary Bessel termination lemma. No finite parameter calculation, conjectural lower-power regularity formula, or omission of ordinary second cycles is used to claim that step.
