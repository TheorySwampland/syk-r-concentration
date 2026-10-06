# Independent check of the three-component Jacobi obstruction

**Status:** verified over a field of characteristic zero. This is a direct algebraic check; no classification theorem is needed.

## Statement

Let $q\ge5$ be odd, let $\dim V=3q$, and fix a nonzero volume form $\Omega\in\Lambda^{3q}V^*$. There is no ordinary Lie algebra structure with the $\mathbb Z/3\mathbb Z$ grading

$$
\mathfrak g_0=\mathfrak{sl}(V),\qquad
\mathfrak g_1=\Lambda^qV,\qquad
\mathfrak g_2=\Lambda^{2q}V
$$

having the usual degree-zero bracket and action, and having both

$$
[x,x']=a\,x\wedge x',\qquad
[u,u']=b\,\beta_\Omega(u,u'),\qquad a,b\ne0,
$$

where $\beta_\Omega$ is dual wedge. The mixed bracket $\mathfrak g_1\otimes\mathfrak g_2\to\mathfrak{sl}(V)$ may be any $\mathfrak{sl}(V)$-equivariant map.

To specify dual wedge, put $\Phi_k(z)=\iota_z\Omega\in\Lambda^{3q-k}V^*$ and set

$$
\beta_\Omega(u,u')=
\Phi_q^{-1}\bigl(\Phi_{2q}(u)\wedge\Phi_{2q}(u')\bigr).
$$

Contraction sign conventions can be absorbed into $b$. Both specified brackets are alternating because $q$ is odd.

## Jacobi witness

Choose an ordered basis $e_1,\ldots,e_{3q}$, and partition its index set into disjoint $q$-sets $A,B,C$. Write $e_S$ for the increasing basis wedge indexed by $S$. Choose a $q$-set $D\subset A\cup B$ such that

$$
r=|D\cap A|,\qquad 2\le r\le q-2,
$$

and let $y=e_{[3q]\setminus D}\in\mathfrak g_2$. Such a choice exists, for example with $r=2$.

For the diagonal Cartan of $\mathfrak{sl}(V)$, write $\chi_S=\sum_{i\in S}\varepsilon_i$. The total determinant weight $\chi_{[3q]}$ restricts to zero. Consequently the weights of the two mixed inputs are represented by

$$
\operatorname{wt}(e_A\otimes y)=\chi_A-\chi_D,
\qquad
\operatorname{wt}(e_B\otimes y)=\chi_B-\chi_D.
$$

The first representative has $q-r$ entries equal to $+1$, $q-r$ entries equal to $-1$, and all other entries zero. The second has $r$ entries of each sign. Each has at least two entries of each sign. These sum-zero representatives therefore equal neither zero nor a root $\varepsilon_i-\varepsilon_j$, which are exactly the weights of $\mathfrak{sl}(V)$. Equivariance forces

$$
[e_A,y]=[e_B,y]=0.
$$

On the other hand, $[e_A,e_B]=a\,e_A\wedge e_B\ne0$. Its image under $\Phi_{2q}$ is a nonzero scalar multiple of $e_C^*$, whereas $\Phi_{2q}(y)$ is a nonzero scalar multiple of $e_D^*$. Since $C\cap D=\varnothing$, their wedge is nonzero. More explicitly, with $E=(A\cup B)\setminus D$,

$$
[[e_A,e_B],y]
=ab\,\beta_\Omega(e_A\wedge e_B,y)
\in\mathbb K^\times e_E.
$$

Thus the Jacobi sum

$$
[[e_A,e_B],y]+[[e_B,y],e_A]+[[y,e_A],e_B]
$$

has exactly one nonzero term. This proves the obstruction independently of the normalization or formula of the mixed bracket.

## Scope and exceptional degree

The weight calculation correctly removes the determinant character: $\mathfrak{sl}(V)$ and $\mathrm{SL}(V)$ see determinant twists as trivial. Two sum-zero representatives cannot differ by a nonzero constant vector in characteristic zero, so the passage to $\mathfrak{sl}(V)$ does not turn either displayed weight into a root. Rescaling $\Omega$ rescales $\beta_\Omega$ by the same nonzero scalar, which cannot repair the Jacobi failure.

For $q=3$, the condition $2\le r\le q-2$ is empty. Indeed, the possible nontrivial splits $r=1,2$ leave one mixed input with a root weight; the argument does not force both mixed brackets to vanish. No cubic obstruction is claimed.

This excludes precisely the stated three-component ordinary Lie algebra with both prescribed brackets nonzero. It does not exclude a construction with additional degree-zero or other graded components, different brackets, vanishing structure constants, or a larger finite- or infinite-dimensional graded algebra. In particular, it gives no general exclusion of a Kac–Moody construction and no conclusion about the unrestricted R-charge concentration conjecture.
