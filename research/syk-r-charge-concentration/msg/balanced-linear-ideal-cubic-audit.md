# Cubic balanced linear ideal: independent audit

Date: 2026-10-07. Scope: the cubic positive construction only. This audit uses the accepted upstream compatibility certificates without repeating their numerical calculations. The incidence witness received a separate algebraic check.

**Verdict.** For every $N\ge3$ and fixed $U\subset\mathbb C^N$ of dimension $r=\lceil(N-3)/2\rceil$, a nonempty Zariski-open subset of $(U)\cap\Lambda^3\mathbb C^N$ has bottom cohomology degree $b(C)=r$ and satisfies cubic GCW. The compatibility argument must use the structured parameter family below; the unrestricted seed-coherence lemma alone would not justify preservation of the dimension-fifteen ideal.

## Conventions and accepted input

Let $\ell(C)$ be the least dimension of a linear subspace whose exterior ideal contains $C$. The accepted [quotient bound](positive-coefficient-family.md) gives $b(C)\le\ell(C)$. Cubic cohomology has the duality $H_C^p\cong(H_C^{N-p})^*$ up to volume choice. Thus $b(C)\ge r$ is equivalent to support in $[r,N-r]$.

The [accepted cubic proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) supplies the strong loci $S_n$, the loop loci $L_n$, the edge loci $E_{n,l}$, and finite compatible fusion. A strong cubic in dimension $n=2m+1\equiv3\pmod4$ has $b(C)=m$. Compatibility is an open existence condition in the relevant strong parameter spaces.

## Zero quotient in dimension seven and eleven

Every cubic in dimension seven has a zero quotient of dimension four. Equivalently, its alternating trilinear form on the dual has an isotropic four-plane. An isotropic $k$-plane extends by choosing a vector in the common kernel of its $\binom{k}{2}$ contractions. The available dimension is at least $7-\binom{k}{2}>k$ for $0\le k\le3$.

Every complex cubic in dimension eleven has a zero quotient of dimension six. To prove this, consider the incidence

$$
\mathcal I=\{(C,U): U\in\operatorname{Gr}(5,V),\ C\mapsto0\text{ in }\Lambda^3(V/U)\}.
$$

This is a vector bundle over the Grassmannian, with fiber dimension $\binom{11}{3}-\binom63=145$. Its projection to $\Lambda^3V$ is proper, since the incidence is closed inside the product with the projective Grassmannian.

Write $V=U\oplus W$ with bases $u_1,\ldots,u_5$ and $e_1,\ldots,e_6$. Set $C_0=\sum_{i=1}^5u_i\wedge B_i$, where

$$
B_1=e_{12},\quad B_2=e_{34},\quad B_3=e_{56},\quad
B_4=e_{13}+e_{15}+e_{35},\quad B_5=e_{24}+e_{26}+e_{46}.
$$

Varying the kernel as a graph of $T:U\to W$ produces normal derivative $-\sum_iT(u_i)\wedge B_i$. The first three $B_i$ span all twelve basis triples containing one full pair $12$, $34$, or $56$. Modulo these twelve triples, the remaining basis is $135,136,145,146,235,236,245,246$, and

$$
(e_1,e_2,e_4,e_6)\wedge B_4=(135,235,-145,136),
$$

$$
(e_2,e_1,e_3,e_5)\wedge B_5=(246,146,-236,245).
$$

Consequently the normal derivative is surjective. The projection from $\mathcal I$ has surjective differential at $(C_0,U)$, hence is dominant; properness makes its image closed, so it is surjective. This assertion is over $\mathbb C$; this argument does not assert that every real cubic admits a real quotient of this size.

It follows that every strong seven-dimensional cubic has $\ell=3$, and every strong eleven-dimensional cubic has $\ell=5$: the zero quotient gives the upper bound, while $b\le\ell$ gives equality.

## Structured coherence in dimension fifteen

The unrestricted full-space coherence argument does not imply that its chosen fifteen-dimensional seed retains a seven-dimensional containing ideal. Use instead

$$
X=\{(D,A,\omega)\in S_7\times S_{11}\times\mathbb A^{49}:
F_{D,D}(\omega)\text{ is invertible}\}.
$$

Here $\omega$ is a mixed two-form between two coordinate copies of the seven-dimensional space, and

$$
B(D,\omega)=D(x)+D(y)+z\omega.
$$

The accepted seven loop shows that $X$ is a nonempty open subset of an irreducible product, hence is irreducible. Its projection to $S_7\times S_{11}$ has image $L_7\times S_{11}$. Every $B(D,\omega)$ is strong. If $D\in(U_D)$ with $\dim U_D=3$, then

$$
B(D,\omega)\in(U_D(x)\oplus U_D(y)\oplus\langle z\rangle),
$$

so $\ell(B)\le7$; strongness gives equality.

The following conditions are nonempty open subsets of $X$.

* $A\in L_{11}$: the eleven loop is accepted, and the $A$ factor is unrestricted.
* $(D,A)\in E_{7,11}$: the nonempty open $E_{7,11}$ meets the nonempty open $L_7\times S_{11}$ in the irreducible product; every such pair has a preimage in $X$.
* $B(D,\omega)\in L_{15}$: apply the accepted self-fusion closure to a self-compatible $D$. Its nonzero fusion parameter can be absorbed into $\omega$.
* $(A,B(D,\omega))\in E_{11,15}$: this restriction has an actual certificate. Section 1 of [actual eleven/fifteen compatibility](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-compatibility.md) identifies the fifteen-dimensional input as the accepted $G_2$ double at fusion parameter one. Section 5 states explicitly that the physical exterior forms are fixed and the perturbation varies the outer coupling. The [final independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-certificate-final-independent-review.md) accepts compatibility for that fixed eleven-dimensional form and fixed canonical double.

The finite intersection is nonempty. This gives coherent seeds of dimension $7,11,15$, with all three loops and the two edges $7/11$ and $11/15$, while retaining ideal dimensions $3,5,7$. No $7/15$ edge is required.

## Fusion and the dimension conclusion

If strong inputs have containing ideals of dimensions $m_1,m_2$, their fusion lies in the ideal generated by these two subspaces and the new cone variable. Its ideal dimension is at most $m_1+m_2+1=(n_1+n_2)/2$, exactly the bottom degree of the strong output. The accepted finite closure therefore preserves equality $\ell=b$.

The accepted perfect binary tree construction can now run separately with the compatible seed pairs $\{7,11\}$ and $\{11,15\}$. For $L=2^k$ leaves, the two families realize every integer $(n+1)/4$ in $[2L,3L]$ and $[3L,4L]$. Successive dyadic intervals meet. Hence every $n\ge7$ with $n\equiv3\pmod4$ admits a strong cubic with $\ell=b=(n-1)/2$. The volume cubic supplies $n=3$ and $\ell=b=1$.

For arbitrary $N$, construct a witness as follows.

* If $N\equiv0\pmod4$, add one zero spectator to the strong witness in dimension $N-1$. Its bottom degree and containing ideal dimension are both $(N-2)/2$.
* If $N\equiv2\pmod4$, take the direct sum of the volume cubic in dimension three and the strong witness in dimension $N-3$. Künneth gives bottom degree $1+(N-4)/2=(N-2)/2$, and the sum of the two containing ideals has that dimension. This includes $N=6$.
* If $N\ge5$ is odd, add one zero spectator to the even-dimensional witness in dimension $N-1$. Its bottom degree and containing ideal dimension are both $(N-3)/2$.
* If $N=3$, take $C=0$ in the zero-generated ideal. Its cohomology occupies degrees $0,1,2,3$, all within the closed cubic window.

Each witness therefore has $b(C)=\ell(C)=r=\lceil(N-3)/2\rceil$. A linear change of coordinates places its containing ideal at any fixed $r$-plane $U$. In the affine parameter space $(U)\cap\Lambda^3V$, the finitely many vanishings $H_C^p=0$ for $p<r$ define a nonempty Zariski-open set by upper semicontinuity. The ideal bound supplies $b(C)\le r$ everywhere in this parameter space. Thus its generic member has $b(C)=r$, and duality gives precisely the required closed window.

This is a cubic result only. In odd dimensions congruent to three modulo four, this balanced family has nonzero closed-window endpoints and does not belong to the full-space strong locus.
