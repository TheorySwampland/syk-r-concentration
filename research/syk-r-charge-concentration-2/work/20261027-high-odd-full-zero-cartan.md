# Cartan reduction of the full high odd zero sector

Date: 2026-10-27. Author: Lacia research team. Status: an exact full-zero reduction and a constant corank bound using the separate centralizer witness, awaiting independent review.

The [unit entry](../ENTRY.md) was reread in full. This note combines the established [same-sector contraction](20261027-high-odd-cartan-triangle.md), the [zero-sector model](20261027-high-odd-root-zero-sector.md), and the [mixed derivative](20261027-high-odd-mixed-derivative.md). It does not repeat the coefficient calculation or the [centralizer witness](20261027-high-odd-zero-centralizer-witness.md). No finite instance, enumeration, or numerical rank calculation is used.

Put $q=2m+1\ge5$, $H=\mathbf1^\perp\subset\mathbb C^q$, and
\[
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1}.
\]
Matrices on $H$ are extended by zero on $\mathbb C\mathbf1$. The entire zero-weight source sector except the canonical line is
\[
\mathcal A=\{X\in\operatorname{Mat}_q:
X\mathbf1=X^{\mathsf T}\mathbf1=0,\quad\operatorname{diag}X=0\}
\subset\mathfrak{sl}(H).
\tag{1}
\]

**Theorem.** After fixed invertible rescalings of the source and direction, the exact first variation on this entire sector is
\[
\boxed{\qquad
\Omega_\xi(X,Y)=-\frac{\kappa_m}{2}
\operatorname{tr}_H\bigl(\xi[X,Y]\bigr),
\qquad X,Y,\xi\in\mathcal A.
\qquad}
\tag{2}
\]
If $\xi$ is regular in $\mathfrak{sl}(H)$ and
\[
\mathcal A\cap\mathfrak z_{\mathfrak{sl}(H)}(\xi)=\mathbb C\xi,
\tag{3}
\]
then the corank of (2) is at most three. Including the canonical line, the full zero-weight corank is at most four. The separate centralizer witness proves that these conditions hold on a nonempty open of $\mathcal A$.

## Source and direction rescaling

The two zero-weight summands are
\[
(W_s)_0=\mathfrak{so}(H),\qquad
(W_e)_0=V:=\{d\in\operatorname{Sym}(H):\operatorname{diag}d=0\}.
\]
Their direct sum is exactly (1), by taking the skew and symmetric parts of a matrix. Write an original source as $(z,d)$ and an actual zero-weight direction as $\eta=c+e$, where
\[
z,c\in\mathfrak{so}(H),\qquad d,e\in V.
\]
All four matrices have zero diagonal and zero row and column sums.

For any homogeneous zero-weight tensor represented by a matrix $a$, the operator $T_a$ acts on diagonal matrices by $a$, and on an off-diagonal matrix unit by
\[
T_a(E_{ij})=-a_{ij}E_{ij}\quad(i\ne j).
\]
The full trace of a triple therefore consists of the ordinary trace on $H$ and the off-diagonal contribution
\[
-\sum_{i\ne j}a_{ij}b_{ij}d_{ij}.
\]
In every nonzero homogeneous pairing needed here, the triple contains an odd number of skew matrices: three for the $W_s$ source pair, one for the $W_e$ source pair, and one for the mixed source pair. Its summands at $(i,j)$ and $(j,i)$ cancel. This proves the required off-diagonal cancellation directly for all contributing terms. Reflection forces the other homogeneous terms to vanish.

The exact derivative identities consequently give
\[
\begin{split}
\kappa_m^{-1}F_{c+e}((z,d),(z',d'))={}&
\operatorname{tr}(zcz')
+\frac q{q-4}\operatorname{tr}(dcd')\\
&-\frac{q-2}{q-4}\operatorname{tr}(zed')
+\frac{q-2}{q-4}\operatorname{tr}(z'ed).
\end{split}
\tag{4}
\]
These are the full derivatives, including the moving-Jacobian terms incorporated in the cited identities.

Set
\[
t=\sqrt{\frac q{q-4}},\qquad
u=\frac{q-2}{\sqrt{q(q-4)}},\qquad
X=z+td,\quad Y=z'+td',\quad \xi=c-ue.
\tag{5}
\]
Both source and direction changes are invertible on $\mathfrak{so}(H)\oplus V$, and $ut=(q-2)/(q-4)$. In particular, $\xi$ ranges over all of $\mathcal A$.

Expanding the right side of (2), the $c$ terms are
\[
-\tfrac12\operatorname{tr}(c[z,z'])=\operatorname{tr}(zcz'),
\qquad
-\tfrac{t^2}{2}\operatorname{tr}(c[d,d'])=t^2\operatorname{tr}(dcd').
\]
The mixed terms are
\[
\frac{ut}{2}\operatorname{tr}\bigl(e([z,d']+[d,z'])\bigr)
=-ut\operatorname{tr}(zed')+ut\operatorname{tr}(z'ed).
\]
All other terms pair a symmetric matrix with a skew matrix under the trace and vanish. This proves (2), with the exact signs and constants in (4).

The vector $X=\xi$ is always radical for (2). In the original source coordinates it is
\[
z=c,\qquad d=-\frac{q-2}{q}e.
\tag{6}
\]
Thus the forced centralizer line has a concrete source interpretation; it need not coincide with the unrescaled direction $c+e$.

## Codimension and restricted radical

Let $P=I_q-\mathbf1\mathbf1^{\mathsf T}/q$. The diagonal map
\[
\mathfrak{sl}(H)\longrightarrow H,\qquad X\longmapsto\operatorname{diag}X
\]
is surjective. Indeed, its adjoint under the trace pairing is
\[
\lambda\longmapsto P\operatorname{diag}(\lambda)P,
\qquad \lambda\in H.
\]
This compressed matrix is traceless. If it vanishes, evaluation of its quadratic form at $e_i-e_j\in H$ gives $\lambda_i+\lambda_j=0$ for every distinct pair. For $q\ge3$, these equations force $\lambda=0$. The adjoint is therefore injective, proving surjectivity and
\[
\operatorname{codim}_{\mathfrak{sl}(H)}\mathcal A=q-1.
\tag{7}
\]
In particular,
\[
\mathcal A^\perp
=\{P\operatorname{diag}(\lambda)P:\lambda\in H\},
\qquad
\dim\mathcal A=q^2-3q+1.
\]

On the ambient space $E=\mathfrak{sl}(H)$, the radical of the commutator form is exactly
\[
R_\xi=\mathfrak z_{\mathfrak{sl}(H)}(\xi).
\]
For regular $\xi$, its dimension is $q-2$. The radical of the restricted form is more generally
\[
\operatorname{rad}(\Omega_\xi|_{\mathcal A})
=\{X\in\mathcal A:[\xi,X]\in\mathcal A^\perp\}.
\tag{8}
\]
Thus the restricted radical is not identified with the centralizer intersection itself.

The needed estimate follows from an elementary general lemma. If an alternating form on $E$ has radical dimension $r$, a subspace $A$ has codimension $a$, and $k=\dim(A\cap R)$, then
\[
\operatorname{corank}(\Omega|_A)\le a-r+2k.
\tag{9}
\]
To prove this, the image $\overline A\subset E/R$ has codimension $a-r+k$. In a symplectic space, a codimension-$b$ subspace has restricted radical of dimension at most $b$. Adding back the $k$-dimensional intersection with $R$ proves (9).

For the present regular $\xi$, (7) gives $a=q-1$ and $r=q-2$, so
\[
\operatorname{corank}(\Omega_\xi|_{\mathcal A})
\le1+2\dim(\mathcal A\cap R_\xi).
\tag{10}
\]
Condition (3) therefore gives the asserted bound three. Equivalently, $\mathcal A/\mathbb C\xi$ has codimension two in the ambient symplectic quotient. Since $\dim\mathcal A$ is odd, its actual corank under (3) is either one or three.

The canonical source line $\mathbb C\beta^0$ remains radical for every first derivative on the original radical. Differentiating $\mathcal B_\beta(\beta,-)=0$ proves this because the additional term is $\mathcal B_{\beta^0}$ with an argument in its radical. Adding that line gives full-zero corank at most four, with possible values two or four.

## Generic consequence and simultaneous direction

Regularity is open. On that open, the dimension of $\mathcal A\cap R_\xi$ is upper semicontinuous and at least one, since $\xi\in\mathcal A\cap R_\xi$. The separate [centralizer witness](20261027-high-odd-zero-centralizer-witness.md) produces one regular $\xi$ for which the intersection is exactly $\mathbb C\xi$. Hence condition (3), and therefore the four-dimensional full-zero bound, holds on a nonempty open of the actual direction space.

The root and four-distinct sector determinants also define nonempty opens in this enlarged zero-weight direction space: their known pure-circulation witnesses are still available when $e=0$. The source and direction maps (5) are invertible, so all these opens can be intersected with the centralizer open in the same irreducible affine space. Thus one actual mixed zero-weight direction simultaneously makes every nonzero opposite-weight sector nondegenerate and leaves at most four zero-weight dimensions.

The extreme weights have no opposites in the source, so they remain radical for a zero-weight direction. Their total dimension is $3\binom q3$. The resulting complete first-variation bound is therefore
\[
\operatorname{corank}(F_\eta|_K)
\le3\binom q3+4
\]
on a nonempty open of mixed zero-weight directions. The later extreme deformation is needed to remove this cubic contribution. This note supplies the exact full-zero reduction and the constant residual bound that can be used in that assembly.
