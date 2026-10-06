# One cubic supplies every odd-order eight-auxiliary extension

Date: 2026-10-06. Author: `/root/upstream_map`, with independent algebra check by contributor `/root/upstream_map/linear_auxiliary_scope`. Companion to `bounded-primitive-block-injection.md`; both sources require the same fresh whole-source review. This is a compact explicit witness for the already established eight-auxiliary result, not a new dimension claim.

Fix a symplectic quadratic $\lambda$ on $X=\mathbb C^8$. Choose one cubic $\Psi$ such that

$$
\Psi:\Lambda^2X\hookrightarrow\Lambda^5X,
\qquad
\lambda\Psi:X\hookrightarrow\Lambda^6X,
\qquad
\lambda^2\Psi\ne0.
\tag{1}
$$

These three nonempty opens meet in the same cubic coefficient space. The first is accepted short-range injection. For the second, $\lambda:\Lambda^3X\to\Lambda^5X$ is a Lefschetz isomorphism and generic quintic multiplication on $X$ is injective. The third follows from the Lefschetz surjection $\lambda^2:\Lambda^3X\to\Lambda^7X$. This one choice of $\Psi$ works for every integer $h\ge0$; no infinite intersection is used.

Let $W$ have dimension $2h$ with symplectic quadratic $\omega$, and put $q=2h+3$. The actual form

$$
C'=(\omega+\lambda)^h\Psi
\quad\text{on }W\oplus X
\tag{2}
$$

has injective multiplication in degree two. To check this, use the primitive decomposition of $\Lambda^{\le2}W$.

On $P^2W$, when $h\ge2$, the component in $\omega^{h-2}P^2W\otimes\Lambda^7X$ is multiplication by $\binom h2\lambda^2\Psi$, which is nonzero. On $W\otimes X$, when $h\ge1$, the component in $\omega^{h-1}W\otimes\Lambda^6X$ is $h\lambda\Psi$, which is injective. These primitive summands do not mix with each other or the scalar primitive summand.

On the latter summand write the degree-two source as $\alpha+\omega c$, with $\alpha\in\Lambda^2X$ and $c\in\mathbb C$. For $h\ge1$ the two surviving output components are

$$
\Psi\alpha+h\lambda\Psi c,
\qquad
h\lambda\Psi\alpha+\binom h2\lambda^2\Psi c.
$$

The first and (1) force $\alpha=-h\lambda c$. The second then equals

$$
-\frac{h(h+1)}2\lambda^2\Psi c,
$$

so $c=\alpha=0$. For $h=0$, only $\alpha$ exists and the first condition in (1) already gives injection. Thus degree-two injection holds for every $h\ge0$. Wedging a hypothetical lower-degree annihilator to degree two gives lower-degree injection as well. There are no incoming differentials below degree three. Perfect exterior duality therefore gives

$$
\operatorname{supp}H_{C'}\subseteq[3,2h+5]=[3,q+2].
\tag{3}
$$

Under the reviewed uniform one-quadratic support reduction, any actual strong full-depth pair $(D,L)$ at order $q$, with old cohomology beginning in degree $m$, therefore admits the explicit extension

$$
\boxed{F=D+(L+\lambda)^h\Psi,\qquad
\operatorname{supp}H_F\subseteq[m+3,m+q+3].}
$$

The bounded companion lists and binds the complete dependency main/review sources for the short injection theorem and uniform support reduction. The present proof imports precisely those two accepted results and ordinary symplectic Lefschetz. It makes no claim about extending this same cubic-factor family past eight auxiliaries: for $q\ge5$ its longest primitive block has a nonboundary cubic cycle once the required bottom exceeds three.
