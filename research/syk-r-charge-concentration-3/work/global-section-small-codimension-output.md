# A common actual output from a source image of small codimension

Date: 2026-10-28. Status: the small-codimension tensor lemma and its actual first-line application below are proved. The application retains the constant first obstruction by adjoining it to the response matrix. It does not by itself exclude that first line or prove global-section vanishing.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, numerical exterior rank calculation, RESULT edit, or commit is used.

## A tangent lemma for rank-one tensors

Work first over an algebraically closed field of characteristic zero. Let $M\subseteq A\otimes B$ be a finite-dimensional linear space, and let $X\subseteq\mathbb P(M)$ be an irreducible projective variety spanning $\mathbb P(M)$. Suppose every point of $X$ is a rank-one tensor and

$$
\operatorname{codim}_{\mathbb P(M)}X\le2.
\tag{1}
$$

**Lemma.** Either every tensor in $M$ has rank at most one, or $M$ is contained in $A_0\otimes B_0$ with

$$
(\dim A_0,\dim B_0)\le(2,3)
\quad\text{or}\quad(3,2).
\tag{2}
$$

In particular, in the second case $\dim M\le6$.

**Proof.** Replace $A,B$ by the spans of the two factors occurring on $X$. If either factor is constant on $X$, its span is a line and all of $M$ has rank at most one. Assume both factor maps are nonconstant.

Choose a general smooth point $[a\otimes b]\in X$. The affine tangent space to the rank-one cone there is

$$
a\otimes B+A\otimes b.
$$

Consequently the quotient projection

$$
\pi:M\longrightarrow(A/\mathbf ka)\otimes(B/\mathbf kb)
$$

has kernel containing the affine tangent space to $X$, of dimension $\dim X+1$. Thus its image $N=\pi(M)$ satisfies

$$
\dim N\le\dim M-(\dim X+1)\le2.
\tag{3}
$$

The nonzero projected tensors from $X$ are still rank one, and their projective image has irreducible closure spanning $\mathbb P(N)$. If $\dim N=2$, an irreducible closed subset spanning the projective line is that whole line. Hence every element of $N$ has rank at most one. This also holds when $\dim N\le1$.

If $N=0$, every point of $X$ has first factor $a$ or second factor $b$. Irreducibility puts all of $X$ in one of these two closed rulings, contrary to the nonconstant-factor assumption. Thus $N\ne0$.

A linear space of rank-one tensors has a common factor: if two tensors had both factors independent, their sum would have rank two. Suppose first that $N$ has a common factor in $A/\mathbf ka$. For a dense set of points $[a'\otimes b']\in X$, the second factor is not $b$, so the image of $a'$ in $A/\mathbf ka$ belongs to that one fixed line. Closedness and the definition of the essential span give $\dim A\le2$.

Now $A/\mathbf ka$ is one-dimensional. For the dense set where $a'$ is not $a$, the image of $b'$ in $B/\mathbf kb$ belongs to the subspace identified with $N$, of dimension at most two. Hence $\dim B\le3$. If the common factor of $N$ instead lies in $B/\mathbf kb$, the symmetric argument gives $\dim B\le2$ and $\dim A\le3$. This proves (2). $\square$

No classification of varieties of minimal degree or of determinantal ideals is needed. The tangent dimension and irreducibility on a projective line give the entire bound.

## Passing through a linear map with a kernel

Let $L:K\to A\otimes B$ be linear, and let $Y\subseteq\mathbb P(K)$ be irreducible, spanning, and of codimension at most two. Suppose $L$ has rank one at a generic point of $Y$. The closure $X$ of its projective image spans $\mathbb P(L(K))$.

Writing $z=\dim\ker L$ and $m=\dim L(K)$, a projective fiber of the linear projection has dimension at most $z$. Therefore

$$
\dim X\ge\dim Y-z\ge(m+z-3)-z=m-3,
$$

so $X$ has codimension at most two in $\mathbb P(L(K))$. The lemma applies to $L(K)$. Thus either that entire matrix space has rank at most one, or

$$
\boxed{\dim L(K)\le6.}
\tag{4}
$$

The statement descends to any characteristic-zero coefficient field in the following application: extend the field to its algebraic closure, prove the rank and common-factor assertion there, and recover the unique common image line from the original linear matrix space. That line is defined over the original field whenever the matrix space has dimension at least two. A one-dimensional matrix space already has a common image line over that field.

## The augmented actual response

Retain the actual fixed base, first layers, source space $K\subseteq K_1$, and joint-column quotient $\mathcal R$. The complete first map is

$$
\Phi_\tau(k)=c(k)+E_k(\tau),
\qquad E_k(\tau)(v)=\Gamma_k(v\tau).
\tag{5}
$$

Here $c(k)\in\mathcal R\otimes W^*$ and $\Gamma_k\in\mathcal R\otimes\mathcal A^*$, with all coefficient slots retained. Define one linear matrix map by adjoining these columns:

$$
\boxed{\widetilde\Gamma_k=(\Gamma_k,c(k))
\in\mathcal R\otimes(\mathcal A^*\oplus W^*).}
\tag{6}
$$

Assume the generic first kernel is a line, its projective image has irreducible closure $Y$ spanning $\mathbb P(K)$, and

$$
\dim K\ge7,
\qquad\operatorname{codim}Y\le2,
\qquad\operatorname{rank}\Gamma_k=1
\quad\text{for generic }[k]\in Y.
\tag{7}
$$

Compatibility at such a source makes $-c(k)$ belong to $\operatorname{im}E_k$, which lies in the response output line of $\Gamma_k$ tensored with $W^*$. Therefore $\widetilde\Gamma_k$ has rank one on a dense subset of $Y$.

**Theorem.** Under (5)--(7), there are one fixed nonzero actual output $q\in\mathcal R$ and linear maps $\lambda,b$ on $K$ such that

$$
\boxed{\Gamma_k=q\otimes\lambda(k),
\qquad c(k)=q\otimes b(k)
\quad\text{for every }k\in K.}
\tag{8}
$$

**Proof.** If the full augmented matrix space did not have rank at most one, (4) would give $\dim\operatorname{im}\widetilde\Gamma\le6$. Since $\dim K\ge7$, some nonzero fixed source would be killed by both $c$ and every free response. It would lie in every first kernel. Those kernels are generically lines, so their projective image would be a single fixed point, contrary to the spanning variety $Y$ in (7).

Thus the entire augmented matrix space has rank at most one. It has either a common output factor, giving (8), or a common coefficient-column factor. In the latter case write

$$
\Gamma_k=Q(k)\otimes\lambda_0,
\qquad c(k)=Q(k)\otimes b_0
$$

for one fixed tuple $\lambda_0\ne0$ and one fixed $b_0\in W^*$. Then

$$
\Phi_\tau(k)=Q(k)\otimes\bigl(b_0+f_{\lambda_0}(\tau)\bigr),
\qquad f_{\lambda_0}(\tau)(v)=\lambda_0(v\tau).
$$

The second tensor factor is nonzero generically, because $\lambda_0\ne0$ has a nonzero contraction. Hence the generic first kernel is the fixed space $\ker Q$, again contradicting (7). The common output alternative is necessary. $\square$

Adjoining $c$ is essential to this proof: it produces a fixed vector killed by the complete first matrix when (4) applies. It avoids an assumption that the source image is invariant under translations by $\ker\Gamma$.

## The first remaining source size

For $p=2s\ge4$, let $\dim K=p+3$ and suppose the actual first rank is $p+2$ and its generic line has a global extension. The line is moving, since a fixed invisible global line is excluded by fixed-cycle faithfulness. At a generic point of its source image, the constant-rank tangent identity gives

$$
\operatorname{rank}E_k\le p+2<2p-1.
$$

The [response-shadow gap](global-section-response-shadow-gap.md) makes $\Gamma_k$ rank one. Its compatible omitted fiber is affine of codimension $\operatorname{rank}E_k$; uniqueness of the first line gives

$$
\dim Y=\operatorname{rank}E_k\in\{p,p+1,p+2\}.
\tag{9}
$$

The source image spans $K$. Otherwise take its fixed linear span $L$, of dimension at most $p+2$. The restricted first kernel is still the same global line, so its restricted first rank is $\dim L-1$. The completed fixed-source rank-$p$ and rank-$(p+1)$ exclusions cover the two largest dimensions; in smaller dimensions the constant-first-kernel lemma and fixed Cartan theorem, or the completed boundary exclusion at dimension $p+1$, give the same contradiction. A restricted rank-zero case here has $\dim L=1$ and is just the excluded fixed line.

Thus (7) holds for all three image dimensions in (9), and (8) follows. This conclusion covers a dense image and proper images of codimension one or two. It is only a reduction to one actual output; the subsequent Cartan factorization remains a separate step.
