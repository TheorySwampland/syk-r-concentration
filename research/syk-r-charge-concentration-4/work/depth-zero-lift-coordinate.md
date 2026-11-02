# An injective coordinate map for the depth-zero critical lift

Date: 2026-11-01. Status: the injection and auxiliary exchange identities below have complete uniform derivations. The map was proposed in the concurrent Howe calculation. The bare map does **not** identify the Casimir-compression kernel: a subsequent exact label-two calculation disproves that stronger claim. No antisymmetric-lift theorem is inferred from these coordinates.

The [entry](../ENTRY.md) was reread in full after the exploration resumed. The complete body levels and actual first-factor maps are those of [depth-zero-next-embedding.md](depth-zero-next-embedding.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## The actual source coordinate

Let $c\ge2$, $h\ge2c-1$, and $n=2h$. Use auxiliary spinors $A=(a,b)$ and $B=(r,s)$, the old body spinor $E=(e,f)$, and the new body spinor $U=(u,v)$. Define

$$
\rho=[AB]=as-br,\qquad
p_A=[UA]=ub-va,\qquad
p_B=[UB]=us-vr,
$$

$$
D_A=e\partial_a+f\partial_b,
\qquad
D_B=e\partial_r+f\partial_s.
\tag{1}
$$

For $0\le T\le n$, a highest vector of the total-spin-$T$ constituent in $R_h\otimes R_h$ is

$$
w_T=\rho^{n-T}a^Tr^T.
\tag{2}
$$

For $1\le j\le c$, let

$$
\boxed{
X_j(w)=\rho\,p_A^{j-1}p_B^{c-j}
D_A^jD_B^{c+1-j}w.
}
\tag{3}
$$

The derivatives in (3) act on $w$ first; the displayed bracket factors multiply afterward. Each output has auxiliary degrees $(n,n)$ and body degrees $(c+1,c-1)$, so it lies in the complete critical source $R_h\otimes R_h\otimes B_-$. Every operation is diagonally $\operatorname{SL}_2$-equivariant.

## Injection

**Proposition.** For every $0\le T\le n$ and $n\ge2c$, the vectors $X_1(w_T),\ldots,X_c(w_T)$ are linearly independent. Consequently (3) gives an injective equivariant map $R_T\otimes\mathbb C^c\to R_h\otimes R_h\otimes B_-$ throughout the physical range.

**Proof.** Work temporarily over the fraction field $K=\mathbb C(a,b,r,s,e,f)$. The determinant of the two linear forms $p_A,p_B$ in $u,v$ is $\rho\ne0$, so

$$
p_A^{j-1}p_B^{c-j},\qquad1\le j\le c,
\tag{4}
$$

are a basis of the homogeneous degree-$c-1$ polynomials in $u,v$ over $K$. It remains to prove that every coefficient

$$
D_A^jD_B^{c+1-j}w_T
\tag{5}
$$

is a nonzero polynomial.

Put $k=n-T$ and $q=c+1-j$. The expression (5) is the coefficient of $\alpha^j\beta^q$, multiplied by $j!q!$, in the literal translation polynomial

$$
w_T(A+\alpha E,B+\beta E)
=
\bigl(\rho+\alpha[EB]+\beta[AE]\bigr)^k
(a+\alpha e)^T(r+\beta e)^T.
\tag{6}
$$

If $k\ge c+1$, specialize $a=r=1$ and $e=0$, keeping $\rho$ and $f$ nonzero. Then $[EB]=-f$ and $[AE]=f$. The requested coefficient is

$$
(-1)^j\binom{k}{j,q,k-c-1}
\rho^{k-c-1}f^{c+1},
\tag{7}
$$

which is nonzero.

If $k\le c$, then $T=n-k\ge n-c\ge c$. Specialize $E=A$ only after taking the derivatives in (5), equivalently specialize it in the translation polynomial (6). That polynomial becomes

$$
\rho^k(1+\alpha)^n a^T(r+\beta a)^T.
\tag{8}
$$

The value of (5) is consequently

$$
n_{\underline j}\,T_{\underline q}\,
\rho^k a^{T+q}r^{T-q},
\tag{9}
$$

which is nonzero because $j,q\le c\le T\le n$. Both cases establish (5). The independence over $K$ in (4) now implies independence over $\mathbb C$ in the original polynomial source. The fraction field is used only to certify polynomial independence; no source quotient or body relation is discarded. $\square$

## Auxiliary exchange

Let $\tau$ exchange the auxiliary spinors $A,B$ and fix the body spinors. Since $n=2h$ is even, (2) gives

$$
\tau w_T=(-1)^{n-T}w_T=(-1)^Tw_T.
$$

Under the same exchange, $\rho\mapsto-\rho$, $p_A\leftrightarrow p_B$, and $D_A\leftrightarrow D_B$. Therefore

$$
\boxed{
\tau X_j(w_T)=-(-1)^T X_{c+1-j}(w_T).
}
\tag{10}
$$

Thus a coefficient vector $z=(z_1,\ldots,z_c)$ of reflection parity $\varepsilon$, meaning $z_{c+1-j}=\varepsilon z_j$, produces an actual source vector of auxiliary exchange sign

$$
\boxed{\sigma=-(-1)^T\varepsilon.}
\tag{11}
$$

Injection ensures that this source vector is nonzero whenever $z\ne0$.

The [Casimir-compression theorem](depth-zero-casimir-compression.md) separately gives a $c$-dimensional Jacobi matrix whose crossed-root eigenvector has reflection parity $(-1)^{c-j}$ at its $j$th increasing root. Neither matching dimensions nor matching scalar determinants identifies its eigenvector with the coefficient vector in (3).

The concurrent exact product calculation rules out the bare identification. In the structural $c=1$ row, evaluating $\Omega_A\Omega_BX_1(w_T)$ at $A=(1,0)$, $B=(1,1)$, $E=(1,0)$, and $U=(1,0)$ gives

$$
\frac{Tn}{2}\bigl(T(T+1)-3n\bigr).
$$

The actual crossed root is $T(T+1)=n(n+2)/2+2$, where this value becomes $Tn(n-2)^2/4$. It is nonzero for $n>2$. Thus the simple bracket-coordinate map requires a correction before it can parametrize an actual product kernel. Its proved injection and exchange behavior remain valid independently of that failed stronger claim.
