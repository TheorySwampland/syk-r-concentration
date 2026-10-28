# The Bessel operator and the full square image

Date: 2026-10-28. Status: frozen. The chain rules, the full cubic-symbol decomposition, and the uniform image defects below are proved. The corrected full operator preserves an odd coefficient module obtained from the square image. It does not preserve the permitted even coefficient space by the degree compensations tested here. No assertion about the remaining restricted conductor is inferred. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The actual image and primitive-placement target are from [rectangle-image-conductor.md](rectangle-image-conductor.md) and [rectangle-derived-conductor.md](rectangle-derived-conductor.md). The old ordinary chain operator is from [koszul-bessel-termination.md](koszul-bessel-termination.md); the full corrected operator and an explicit cubic decomposition were supplied by the parent branch. No finite-parameter enumeration or numerical rank computation is used.

## Square coordinate and convention

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
A(z)=\sum_{i=0}^n a_i z^i,
$$

$$
b_r=[z^r]A(z)^2,\qquad
\alpha(B_r)=b_r,\qquad
A_j=\alpha(S_j)\subset R_{2j},\qquad
W=A_1,\qquad J=(b_0,\ldots,b_{2n}).
\tag{1}
$$

The notation $A_j$ denotes a coefficient space, whereas $A(z)$ is the generating polynomial. All coefficient and differential-operator sums are ordered. Put $a_i=0$ outside $0\le i\le n$, and use the analogous zero convention for the square coefficients. Write $F_r=\partial F/\partial B_r$ and $F_{rs}=\partial^2F/\partial B_r\partial B_s$.

Exterior coefficients are written using left contractions $\iota_s$. The constant exterior vector $\omega$ may lie in $\Lambda\langle e_0,\ldots,e_{n-1}\rangle$ for the old complex, or in the full exterior algebra when an operator is extended with $e_n$ as a spectator. Such an extension of the old operator is not asserted to commute with the full differential.

## The old operator's exact chain rule

Extend the old operator by treating $a_n$ as constant:

$$
N^-=N_0^-+4M^-,\qquad
N_0^-=\sum_{\substack{0\le i,j<n\\i+j\ge n}}
a_{i+j-n}\partial_i\partial_j,
\qquad
M^-=\sum_{\substack{0\le j,s<n\\j+s\ge n}}
e_{j+s-n}\partial_j\iota_s.
\tag{2}
$$

Its scalar first symbol, scalar second symbol, and exterior first symbol are

$$
\kappa_r^-=N_0^-b_r
=\begin{cases}
2(2n-1-r)a_{r-n},&n\le r\le2n-2,\\
0,&\text{otherwise},
\end{cases}
\tag{3}
$$

$$
\Gamma_{rs}^-
=4\sum_{\substack{0\le i,j<n\\i+j\ge n}}
a_{i+j-n}a_{r-i}a_{s-j},
\tag{4}
$$

$$
\Xi_r^-
=8\sum_{\substack{0\le j,s<n\\j+s\ge n}}
a_{r-j}e_{j+s-n}\iota_s.
\tag{5}
$$

Thus the exact chain rule, with no choice of square-coordinate representative omitted, is

$$
\boxed{
N^-(\alpha(F)\omega)
=\sum_{r=0}^{2n}\alpha(F_r)
\bigl(\kappa_r^-\omega+\Xi_r^-\omega\bigr)
+\sum_{r,s=0}^{2n}\alpha(F_{rs})\Gamma_{rs}^-\omega.}
\tag{6}
$$

Indeed $\partial_i b_r=2a_{r-i}$, and the scalar product rule gives (3)--(4); applying $4M^-$ gives (5). The scalar symbol is symmetric in r and s. Formula (3) counts the $2n-1-r$ ordered pairs of old indices with sum r.

For $F\in S_j$, every term has coefficient degree $2j-1$. The operator preserves exterior degree and lowers ordinary internal degree by one. Its parity change is therefore present even before considering any normalization-image defect.

## The actual full chain extension

On the full ordinary complex $K_n=R\otimes\Lambda(e_0,\ldots,e_n)$, define

$$
N_0^+=\sum_{\substack{0\le i,j\le n\\i+j\ge n}}
a_{i+j-n}\partial_i\partial_j,
\qquad
M^+=\sum_{\substack{0\le j,s\le n\\j+s\ge n}}
e_{j+s-n}\partial_j\iota_s,
$$

$$
\widehat N=N_0^++4M^+-(n+1)\partial_n.
\tag{7}
$$

This is an actual chain operator. The same symmetric double-contraction cancellation as for the old operator gives

$$
[d_K,N_0^++4M^+]=-2(n+1)a_0\iota_n.
$$

The extra term comes from the $n+1$ ordered pairs with sum n in the second derivatives of $b_n$. Since $[d_K,\partial_n]=-2a_0\iota_n$, the correction in (7) cancels it exactly.

The corresponding symbols are

$$
\widehat\kappa_r
=\begin{cases}
2(n-r)a_{r-n},&n\le r\le2n,\\
0,&r<n,
\end{cases}
\tag{8}
$$

$$
\widehat\Gamma_{rs}
=4\sum_{\substack{0\le i,j\le n\\i+j\ge n}}
a_{i+j-n}a_{r-i}a_{s-j},
\qquad
\widehat\Xi_r
=8\sum_{\substack{0\le j,s\le n\\j+s\ge n}}
a_{r-j}e_{j+s-n}\iota_s.
\tag{9}
$$

The full chain rule is

$$
\boxed{
\widehat N(\alpha(F)\omega)
=\sum_r\alpha(F_r)
\bigl(\widehat\kappa_r\omega+\widehat\Xi_r\omega\bigr)
+\sum_{r,s}\alpha(F_{rs})\widehat\Gamma_{rs}\omega.}
\tag{10}
$$

In particular the scalar operator kills every half-sequence generator $b_0,\ldots,b_n$. That fact does not remove the exterior correction in (10).

## An actual cubic decomposition

For $w=r+s-n$, let $C_w=[z^w]A(z)^3$. Then

$$
\boxed{
\frac14\widehat\Gamma_{rs}
=C_w
-\sum_{k=0}^{r-n-1}a_k b_{w-k}
-\sum_{k=0}^{s-n-1}a_k b_{w-k}.}
\tag{11}
$$

An upper limit below zero means an empty sum. To prove this, put $u=r-i$, $v=s-j$, and $k=i+j-n$ in (9). The three indices satisfy $u+v+k=w$ and lie between zero and n. The remaining restrictions are $u\ge r-n$ and $v\ge s-n$; the upper restrictions on i and j have become these lower cuts, and their lower restrictions are automatic. The complete sum is $C_w$. Removing the two failed lower cuts gives the two displayed square-coefficient sums. The cuts cannot fail simultaneously: that would force $k\ge n+2$, outside the allowed range. This proves (11).

Every term on the right is an explicit linear coefficient times a square coefficient. Therefore

$$
\boxed{\widehat\Gamma_{rs}\in J_3=R_1W.}
\tag{12}
$$

This is ordinary ideal membership, including its nonreduced structure. It is not a claim about a generic cubic symbol or only about the radical of J.

Consequently, with the entire exterior correction retained,

$$
\boxed{
\widehat N(A_j\otimes\Lambda^qE)
\subseteq R_1A_{j-1}\otimes\Lambda^qE
\qquad(j\ge1).}
\tag{13}
$$

The first-symbol and exterior terms already have this form. In the second-symbol term, multiply (12) by $\alpha(F_{rs})\in A_{j-2}$. For $j=1$ that term is zero. Constants are killed. More generally the product rule gives $\widehat N(J^j\otimes\Lambda E)\subseteq J^{j-1}\otimes\Lambda E$: a first derivative removes at most one square factor, and (12) restores one factor in a term where two were differentiated.

The coefficient space in (13) is odd. After multiplication by an arbitrary linear coefficient it lies in $R_2A_{j-1}$, which is not asserted equal to $A_j$.

## The old cubic symbol has a uniform defect

Removing the row and column indexed by n in (9) gives the exact comparison

$$
\boxed{
\Gamma_{rs}^-
=\widehat\Gamma_{rs}
-4a_{r-n}b_s-4a_{s-n}b_r
+4a_n a_{r-n}a_{s-n}.}
\tag{14}
$$

Hence

$$
\boxed{\Gamma_{rs}^-\equiv
4a_n a_{r-n}a_{s-n}\pmod{J_3}.}
\tag{15}
$$

The residual cubic is sometimes nonzero uniformly. For every $n\ge4$,

$$
\boxed{a_0a_{n-2}a_n\notin J_3,
\qquad \Gamma_{n,2n-2}^-\notin J_3.}
\tag{16}
$$

Here is a symbolic dual certificate. In three variables let

$$
P_n(z_1,z_2,z_3)
=\det\bigl(z_i^{\,0},z_i^{\,1},z_i^{\,2}\bigr)_{i=1}^3
\det\bigl(z_i^{\,0},z_i^{\,n-3},z_i^{\,n-2}\bigr)_{i=1}^3.
\tag{17}
$$

This polynomial is symmetric, each individual exponent is at most n, and it vanishes when any two variables coincide. Define a functional on $R_3$ by taking the coefficient of $z_1^i z_2^j z_3^k$ in $P_n$ on the monomial $a_i a_j a_k$. Symmetry makes this well defined. Its value on $b_r a_k$ is the coefficient of $z^r w^k$ in $P_n(z,z,w)$, hence zero. Its value on $a_0a_{n-2}a_n$ is one: the zero exponent forces the zero column in both determinants, and the remaining required sums are $1+(n-3)$ and $2+(n-2)$. Thus it annihilates $J_3$ but not the displayed monomial. Equations (15)--(16) follow.

Applying the scalar old operator to $\alpha(B_nB_{2n-2})$ gives

$$
\kappa_n^- b_{2n-2}+\kappa_{2n-2}^-b_n
+2\Gamma_{n,2n-2}^-.
$$

Its residue modulo $J_3$ is nonzero by (16). Therefore the old operator fails even the odd-module containment $N_0^-(A_2)\subseteq R_1A_1$ for every $n\ge4$. The preservation in (13) depends on the full correction.

## Two degree compensations fail uniformly

First consider multiplication by one fixed linear form $\ell\in R_1$. For $n\ge4$, no nonzero such form makes $\ell N_0^-$ preserve $A_1$. Formula (3) would require $\ell a_0$, $\ell a_1$, and $\ell a_2$ all to lie in W. Each jet-weight part of W is spanned by its single $b_r$. The first requirement forces $\ell\in\langle a_0,a_1\rangle$; the second removes its $a_1$ coefficient; the third removes its $a_0$ coefficient.

For the full scalar operator

$$
\mathcal L=N_0^+-(n+1)\partial_n,
\tag{18}
$$

the same conclusion holds for every $n\ge3$. Formula (8) would require $\ell a_k\in W$ for every $1\le k\le n$. The condition for $a_n$ forces $\ell\in\langle a_{n-1},a_n\rangle$. The next condition removes $a_{n-1}$, and the condition for $a_{n-2}$ removes $a_n$. These are weight-by-weight coefficient comparisons, valid for the whole indicated parameter range. Since scalars are already a subspace of the exterior algebra, an exterior correction cannot repair either assertion on all chains.

Applying the full operator twice restores even coefficient degree, but also fails to preserve the square image. For $n\ge4$, put $u=a_n$, $v=a_{n-1}$, and $w=a_{n-2}$. The actual scalar formulas are

$$
\mathcal L(u^2v^2)=2(4-n)uv^2+2u^2w,
$$

$$
\mathcal L(uv^2)=(3-n)v^2+2uw,
\qquad
\mathcal L(u^2w)=2(2-n)uw.
$$

Since $b_{2n-1}^2=4u^2v^2$, they give

$$
\boxed{\mathcal L^2(b_{2n-1}^2)
=8(n-3)\bigl((n-4)v^2-4uw\bigr).}
\tag{19}
$$

Its jet weight is $2n-2$, where W is spanned by $b_{2n-2}=v^2+2uw$. The coefficient vectors are not proportional for any $n\ge4$: modulo that line, (19) is $-16(n-3)(n-2)uw\ne0$. Thus

$$
\boxed{\widehat N^{\,2}(A_2)\not\subseteq A_1
\qquad(n\ge4),}
\tag{20}
$$

already on scalar chains. These statements exclude the specified fixed linear multiplier and square-of-the-operator compensations. They do not exclude every correlated compensation involving the source, exterior degree, or an ordinary cycle correction.

## Consequence for primitive placement

At the permitted primitive degree $A_{n-1}\subset R_{2n-2}$, equation (13) gives the genuine destination

$$
\widehat N(A_{n-1}\otimes\Lambda^2E)
\subseteq R_1A_{n-2}\otimes\Lambda^2E.
\tag{21}
$$

It does not keep that primitive inside its original normalization image. Equations (16), (19), and (20) show why parity or coefficient degree alone cannot supply the missing preservation. Any use of this operator in the restricted conductor must still control the actual coefficient residue and the ordinary second-cycle ambiguity described in the two linked normalization notes. The completed ordinary torsion theorem remains valid independently of this additional placement obligation.
