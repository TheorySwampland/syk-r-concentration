# Balanced bidegree obstruction and cotangent Cartan form

Date: 2026-11-01. Status: the uniform dimension obstruction below has a complete direct derivation; independent review is pending. It excludes a structured family and does not refute generic RC.

The unit [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The original Cartan proposal is already substantially covered by the accepted [semisimple Casimir theorem](../../syk-r-charge-concentration-2/work/cartan-cubic-casimir.md), [primitive parabolic obstruction](../../syk-r-charge-concentration-2/work/top-primitive-parabolic-obstruction.md), and [invariant adjoint obstruction](../../syk-r-charge-concentration-2/work/top-invariant-adjoint-obstruction.md). Those results are used as prior findings, without another review. The distinct calculation here treats every pure bidegree coefficient on two balanced spaces and, as a consequence, the Cartan cubic of every cotangent Lie algebra.

## The pure bidegree theorem

Let

$$
V=X\oplus Y,\qquad \dim X=\dim Y=n,
\qquad q=a+b\text{ odd},\qquad a>b\ge1,
$$

and let

$$
C\in\Lambda^aX\otimes\Lambda^bY\subset\Lambda^qV.
$$

Assume $n\ge q+1$ and put $p=n-a$. Then

$$
\boxed{
h_C^{n-a}\ge\binom na-\binom nb>0.
}
\tag{1}
$$

Moreover

$$
N-2p=2a>q,\qquad N=2n.
\tag{2}
$$

Since $N$ is even, every residue has nonzero Euler index. Thus **every coefficient in this pure bidegree family fails the exact fixed-$N$ RC profile** throughout the stated range. Interchanging $X$ and $Y$ treats $b>a$. Oddness of $q$ excludes equality, so this covers every positive pure bidegree on two equal halves.

### Proof

Keep the actual bigrading

$$
\Lambda V=\bigoplus_{i,j}\Lambda^iX\otimes\Lambda^jY.
$$

Multiplication by $C$ has bidegree $(a,b)$. On the subspace of $Y$-degree zero in total degree $p=n-a$, its actual arrow is

$$
\Lambda^{n-a}X
\xrightarrow{\ C\wedge\ }
\Lambda^nX\otimes\Lambda^bY.
\tag{3}
$$

The source and target dimensions are $\binom na$ and $\binom nb$. Hence its kernel has dimension at least their difference. No nonzero element of that kernel can be a boundary: a boundary of $Y$-degree zero would require an incoming element of $Y$-degree $-b$, and $b\ge1$. This also rules out cancellation from an inhomogeneous incoming element, because each bigraded component maps to its own distinct bigraded component. Thus the actual kernel in (3) injects into $H_C^p$.

For strict positivity, $a>b$ and $a+b<n$ imply both $a>b$ and $n-a>b$. Therefore $\min(a,n-a)>b$, and strict increase of $\binom nj$ for $0\le j\le\lfloor n/2\rfloor$, together with symmetry about $n/2$, gives $\binom na>\binom nb$. Equation (2) follows from $p=n-a$. This proves the theorem.

No generic rank of (3) is assumed or needed. Its shared coefficient structure can only make its rank smaller than the target dimension, strengthening the lower bound.

## The unequal-space criterion

The same argument gives a useful version before imposing equal dimensions. Let $\dim X=x\ge a$ and $\dim Y=y\ge b$, still with $a>b\ge1$. For every coefficient of bidegree $(a,b)$,

$$
\boxed{
h_C^{x-a}\ge
\max\left\{0,\binom xa-\binom yb\right\}.
}
\tag{4}
$$

The indicated degree is strictly below the closed RC window exactly when

$$
x-y<a-b.
\tag{5}
$$

When (4) is positive and (5) holds, the family fails the closed-window property at that parameter pair. For odd $x+y$, the residue qualification must still be checked before claiming failure of the displayed fixed-$N$ RC assertion; equation (4) alone does not perform that check. The balanced theorem avoids this issue because its ambient dimension is even.

The $(q-1,1)$ specialization of (1) is

$$
h_C^{n-q+1}\ge\binom n{q-1}-n>0
\qquad(n\ge q+1).
\tag{6}
$$

This is an obstruction for arbitrary independent entries in the entire indicated coefficient space, rather than an obstruction caused only by Lie identities among those entries.

## The cotangent Cartan consequence

Let $\mathfrak a$ be any complex Lie algebra of dimension $n$, and give

$$
\mathfrak g=\mathfrak a\ltimes\mathfrak a^*
$$

the coadjoint semidirect-product bracket and the canonical nondegenerate invariant symmetric form

$$
B((x,\xi),(y,\eta))=\xi(y)+\eta(x).
$$

Its Cartan three-form is, with the usual coadjoint-action convention,

$$
\begin{aligned}
C((x,\xi),(y,\eta),(z,\zeta))
&=B((x,\xi),[(y,\eta),(z,\zeta)])\\
&=\xi([y,z])+\eta([z,x])+\zeta([x,y]).
\end{aligned}
\tag{7}
$$

The displayed expression follows directly by evaluating the coadjoint bracket and also exhibits its complete alternation. As an element of

$$
\Lambda^3\mathfrak g^*
=\Lambda^3(\mathfrak a^*\oplus\mathfrak a),
$$

it has pure bidegree $(2,1)$ on $X=\mathfrak a^*$ and $Y=\mathfrak a$. The metric identification $\mathfrak g^*\simeq\mathfrak g$ is invertible and preserves exterior cohomology, so either convention gives an RC coefficient in dimension $2n$.

Applying (1) yields

$$
\boxed{
h_C^{n-2}\ge\binom n2-n=\frac{n(n-3)}2>0
\qquad(n\ge4).
}
\tag{8}
$$

The charge displacement is $N-2(n-2)=4>3$. Consequently the Cartan cubic of **every** cotangent Lie algebra of dimension $2n\ge8$ fails the fixed-$N$ cubic RC profile. No semisimplicity, nonzero bracket, or nondegeneracy condition on the bracket tensor is required. In particular the result also includes the abelian case, where $C=0$ and the actual cohomology is larger.

This covers a natural family outside the earlier semisimple-Cartan obstruction. It does not classify Cartan forms of all nonreductive quadratic Lie algebras. For example, adding a nonzero $(3,0)$ term to (7) destroys the argument that no incoming boundary reaches the $Y$-degree-zero row; such a twisted extension requires its actual incoming map to be retained.

## Consequence for construction

The semisimple invariant route is already obstructed in unbounded dimension at fixed $q$ by its permanent highest-weight interval. Passing instead to cotangent Lie algebras does not remove the cubic obstruction: equation (8) supplies a different, boundary-free row of permanent classes.

More generally, a proposed uniform construction on equal halves must use genuinely mixed bidegrees once $n\ge q+1$. For a single positive bidegree, (1) precludes an RC witness even when all coefficients within that bidegree are freely and generically chosen. Mixed bidegrees can alter both the cycle equation and the incoming boundary space, and are not excluded by this theorem. No new full-space generic vanishing range or generic counterexample follows.
