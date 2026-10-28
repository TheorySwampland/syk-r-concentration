# The next current and the conormal kernel

Date: 2026-10-28. Status: the uniform noninjectivity of the proposed current-to-conormal map and the explicit ordinary boundary of its next-current class are proved below. This rules out both the proposed faithful map from $\mathcal D$ and the identification $\mathcal D\simeq a_0H_1$. It does not exhibit source-origin torsion or disprove injectivity of the actual conormal map on $a_0H_1$.

The unit [entry](../ENTRY.md) was reread in full. This note uses the ordinary current identities and the actual first-coefficient image from [koszul-critical-relation.md](koszul-critical-relation.md), and the full ordinary presentation from [koszul-current-presentation.md](koszul-current-presentation.md). No finite n enumeration or numerical rank calculation is used.

## The shifted current module

Put $m=n-2$ and write

$$
x_i=a_{i+2},\qquad v_i=\gamma_{i+2},\qquad
X(z)=\sum_{i=0}^m x_i z^i,
$$

$$
\mathcal Q=
\mathbb C[x_0,\ldots,x_m]/(f_0,\ldots,f_{m-1}),
\qquad f_r=[z^r]X(z)^2.
\tag{1}
$$

The polynomial $x_m=a_n$ does not occur in the defining ideal. The previously constructed current module $\mathcal D$ has generators $v_0,\ldots,v_m$ over $\mathcal Q$ and relations

$$
p_r=\sum_{i+j=r}x_i v_j,
\qquad
q_r=\sum_{i+j=r}(i+2)(j-i)x_i v_j,
\qquad0\le r\le m-1.
\tag{2}
$$

Zero vectors among these formulas are harmless. In particular no relation in (2) contains $v_m$, so $\mathcal Qv_m$ is a free direct summand of $\mathcal D$.

There is an actual surjection

$$
\mathcal D\twoheadrightarrow M=a_0H_1(K),
\qquad v_i\longmapsto a_0\mu_{i+2},
\tag{3}
$$

with the previously specified internal-degree shift when $M$ is instead denoted by its secondary-complex realization.

## The conormal matrix

Reduction of the coefficients of a Koszul cycle modulo the ideal I gives the actual conormal map $H_1(K)\to(R/I)^{n+1}$. On (3), identify $a_0(R/I)\simeq a_0\mathcal Q$. The resulting composite from $\mathcal D$ is the concrete matrix

$$
G_{r,k}=
\begin{cases}
(3r-2k-4)x_{k-r},&0\le r\le k\le m,\\
0,&r>k.
\end{cases}
\tag{4}
$$

The unused final rows of the original free module are zero. Formula (4) is the shifted actual coefficient matrix, not an arbitrary matrix with the same dimensions.

## A nonzero next-current kernel element

Assume $m\ge1$, equivalently $n\ge3$, and form the next current

$$
\boxed{q_m=\sum_{i+j=m}(i+2)(j-i)x_i v_j.}
\tag{5}
$$

This is not one of the imposed relations in (2). Its coefficient on the free summand $v_m$ is $2m x_0$, which is nonzero in $\mathcal Q$: the defining ideal of (1) contains only quadrics. Thus

$$
\boxed{q_m\ne0\text{ in }\mathcal D.}
\tag{6}
$$

Nevertheless it belongs to the kernel of G. For row r, set $s=m-r$. Substituting (5) into (4), and symmetrizing the indices $p+q=s$, gives

$$
\boxed{
(Gq_m)_r
=\frac12(s+4)r(2r-m-4)f_s.}
\tag{7}
$$

For clarity, before symmetrization the coefficient of $x_px_q$ is

$$
(r-2p-4)(q+2)(m-2q).
$$

Adding its version with p and q interchanged yields
$r(s+4)(2r-m-4)$; the terms involving $pq$ cancel. This proves (7), including coincident indices by the same symmetric polynomial identity.

At $r=0$ the scalar in (7) is zero. At every $r\ge1$, one has $s=m-r\le m-1$, so $f_s=0$ in $\mathcal Q$. Therefore

$$
\boxed{Gq_m=0.}
\tag{8}
$$

Equations (6)--(8) prove uniformly that $\mathcal D\to\mathcal Q^{n+1}$ is not injective. This is a statement about a specified symbolic family for every $n\ge3$, not a finite-rank computation.

## The next current is an actual ordinary boundary

The next current is also zero in the actual image M. This requires a boundary calculation; conormal vanishing alone would not suffice.

Return to the original finite series

$$
A(z)=\sum_{i=0}^n a_i z^i,\qquad
E(z)=\sum_{i=0}^n e_i z^i,\qquad
\Theta=z\partial_z,
$$

and use $\nu=2(\Theta A)E-A\Theta E=-\mu$ through the retained range. Set

$$
N=n+1,\qquad w=N+1=n+2,\qquad
B_r=[z^r]A(z)^2,
$$

$$
\Psi_w=
\left[z^w\right]
\left(E\Theta^3E+\frac32(\Theta E)(\Theta^2E)-w^2E\Theta E\right).
\tag{9}
$$

The coefficient $\nu_N=[z^N]\nu$ is a finite polynomial Koszul one-chain, although it is not a cycle. Direct truncation of $dE=(A^2)_{\le n}$ gives

$$
d\nu_N=N a_0B_N.
\tag{10}
$$

Let

$$
Q_w^{\mathrm{ret}}(\nu)
=\sum_{\substack{i+j=w\\0\le i\le n,\ 1\le j\le n}}
i(w-2i)a_i\nu_j.
$$

In weight w, the full second-current identity contains one additional term, $(N-1)a_1\nu_N$. The omitted differential coefficients contribute

$$
\boxed{
Q_w^{\mathrm{ret}}(\nu)+(N-1)a_1\nu_N
=-d\Psi_w+\frac{N(N-1)}2 B_Ne_1.}
\tag{11}
$$

Here the omitted $B_w e_0$ contributions cancel between the two current identities, just as in the previous weight. For $B_Ne_1$, the coefficient in the second identity is
$N^3+\tfrac32N^2-\tfrac32N-1$, while that in $w^2$ times the first identity is $(N+1)^2(N-1)$. Their difference is $N(N-1)/2$, giving exactly (11).

Multiply (11) by $a_0$. Since $b_1=2a_0a_1$, equation (10) gives

$$
\frac{N-1}{2}d(e_1\nu_N)
=(N-1)a_0a_1\nu_N
-\frac{N(N-1)}2 a_0B_Ne_1.
$$

The two error terms in (11) therefore cancel as actual boundaries. The result is

$$
\boxed{
a_0Q_w^{\mathrm{ret}}(\nu)
=-d\left(a_0\Psi_w+\frac{N-1}{2}e_1\nu_N\right).}
\tag{12}
$$

With $\mu=-\nu$, the sign on the right is reversed. Because $w=n+2$ and all retained indices are at most n, every term in $Q_w^{\mathrm{ret}}$ has $i,j\ge2$. Its image under the change of indices in (1)--(3) is exactly $q_m$. Hence

$$
\boxed{q_m\longmapsto0\text{ in }a_0H_1(K).}
\tag{13}
$$

The primitive in (12) has ordinary internal degree five, matching the class $a_0Q_w^{\mathrm{ret}}$. No restricted boundary space or extra coefficient variable is used.

## Consequence for the remaining presentation

The established factorization is now

$$
\boxed{
\mathcal D\twoheadrightarrow
\mathcal D/(q_m)\twoheadrightarrow
a_0H_1(K)\longrightarrow a_0(R/I)^{n+1}.}
\tag{14}
$$

The first quotient in (14) is proper by (6). Thus the earlier candidate $\mathcal D\simeq a_0H_1$ is false uniformly for $n\ge3$. Moreover $q_m$ contains the term $-m(m+2)x_m v_0$, so the additional actual relation involves the last variable. Regularity of $x_m$ on $\mathcal D$ does not automatically pass to this proper quotient.

Equations (12)--(14) are an explicit completed portion of the first-coefficient intersection left open by the full presentation theorem. They do not identify its entire kernel. In particular, (13) supplies no nonzero class in the critical source-origin torsion quotient: the displayed candidate is an ordinary boundary. Whether the conormal map is injective on the actual image $a_0H_1$, or whether further kernel elements contain the required critical torsion, remains unresolved.
