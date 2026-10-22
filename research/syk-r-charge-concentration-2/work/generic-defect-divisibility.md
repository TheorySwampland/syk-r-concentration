# Generic defect divisibility

Date: 2026-10-22. Author: Lacia research team. Status: direct theoretical deduction, not independently reviewed. The unit's ENTRY.md was reread in full, and commit 44a9c47 and the earlier universal-coefficient results were inspected. No finite-parameter rank calculation or instance enumeration was performed.

This note proves a prime-power divisibility condition on the actual generic cohomology dimensions. It applies without RC, without incoming saturation, and without a hypothesis that the universal module is reflexive. It provides a lower bound on the size of any nonzero generic defect, not an upper bound or a vanishing theorem.

## Divisibility theorem

Fix odd $q$, dimension $N\ge q$, and physical degree $0\le p\le N$. Write $v_\ell(n)$ for the valuation at a prime $\ell$, with $v_\ell(0)=+\infty$. Define

\[
D_{N,q,p}=
\prod_{\substack{\ell\mid\gcd(N,q)\\
v_\ell(p)<v_\ell(\gcd(N,q))}}
\ell^{\,v_\ell(N)-v_\ell(p)}.
\tag{1}
\]

An empty product is one. Then

\[
\boxed{\qquad D_{N,q,p}\mid h_{\mathrm{gen}}^p(N,q).\qquad}
\tag{2}
\]

The same divisor divides the dimension of every homogeneous coefficient-degree piece of universal cohomology.

Let

\[
A=\Lambda^qV,\qquad
S=\operatorname{Sym}(A^*),\qquad
\mathcal C\in S_1\otimes A,
\]

and write $\mathcal H^p$ for the cohomology module of multiplication by $\mathcal C$ at exterior degree $p$. Its coefficient-degree-$d$ piece is

\[
\mathcal H_d^p=
\frac{\ker\bigl(S_d\otimes\Lambda^pV
\longrightarrow S_{d+1}\otimes\Lambda^{p+q}V\bigr)}
{\mathcal C\bigl(S_{d-1}\otimes\Lambda^{p-q}V\bigr)}.
\]

The natural action of $GL(V)$ on this finite-dimensional rational representation has scalar weight

\[
tI_V\ \text{acts by}\ t^{\,p-qd}.
\tag{3}
\]

Indeed, scalar matrices act with weight $-q$ on coefficient functions in $A^*$ and weight $p$ on $\Lambda^pV$. The differential is equivariant and preserves the combined weight.

For any finite-dimensional rational representation $W$ of $GL_N$ with scalar weight $w$,

\[
N\mid w\dim W.
\tag{4}
\]

To see this, the determinant of the representation is a character of $GL_N$, so it is $(\det V)^k$ for an integer $k$. One can verify this character statement by restricting to the diagonal torus: invariance under permutation matrices forces all diagonal exponents to agree. Elementary unipotent matrices have no nontrivial character and, together with the diagonal torus, generate $GL_N$. Evaluating the determinant character at $tI_V$ gives $t^{w\dim W}=t^{Nk}$, which proves (4).

Apply (4) to (3). For every $d\ge0$,

\[
N\mid(p-qd)\dim\mathcal H_d^p.
\tag{5}
\]

If $a=v_\ell(p)<\min\{v_\ell(N),v_\ell(q)\}$, then $v_\ell(p-qd)=a$ for every integer $d$. Equation (5) consequently gives

\[
\ell^{\,v_\ell(N)-a}\mid\dim\mathcal H_d^p
\qquad\text{for every }d.
\tag{6}
\]

Multiplying these independent prime-power divisibilities proves that every coefficient of the Hilbert series of $\mathcal H^p$ is divisible by (1).

The module $\mathcal H^p$ is finitely generated over the polynomial ring $S$, since it is the cohomology of a complex of finite free $S$-modules. Put $M=\dim A=\binom Nq$. Its Hilbert series has the form

\[
\operatorname{Hilb}(\mathcal H^p,t)
=\frac{P(t)}{(1-t)^M},\qquad P(t)\in\mathbb Z[t],
\]

and

\[
P(1)=\operatorname{rank}_S\mathcal H^p
=h_{\mathrm{gen}}^p(N,q).
\tag{7}
\]

Every coefficient of $P(t)$ is an integer combination of the dimensions in (6), so $D_{N,q,p}$ divides $P(1)$. This proves (2), including in the presence of torsion.

For completeness, (7) can be obtained from any finite graded free resolution of $\mathcal H^p$, available because $S$ is a polynomial ring in finitely many variables. The Hilbert numerator is the alternating sum of the graded ranks of that resolution, while localization at $\operatorname{Frac}(S)$ identifies its value at one with the module rank. No equivariant choice of resolution is needed in this proof. If one instead uses an equivariant minimal resolution, characteristic-zero reductivity supplies equivariant choices of homogeneous generator spaces; their scalar weights again give the same argument term by term.

## Exact arithmetic content

The divisor (1) is precisely

\[
D_{N,q,p}
=\gcd_{d\ge0}\frac{N}{\gcd(N,p-qd)}.
\tag{8}
\]

For a prime $\ell\mid N$, write $n=v_\ell(N)$, $b=v_\ell(q)$, and $a=v_\ell(p)$. If $a<\min(n,b)$, the valuation of $p-qd$ is always $a$, giving the factor $\ell^{n-a}$. Otherwise the congruence

\[
qd\equiv p\pmod{\ell^n}
\]

has a solution: when $b<n$ this is exactly the condition $a\ge b$, and when $b\ge n$ it is the condition $a\ge n$. Such a solution can be chosen nonnegative. The $\ell$-part of the gcd in (8) is then one. This proves (8).

Thus (1) is the strongest divisor obtained solely from the scalar weights of all homogeneous coefficient pieces by this argument. It can be strictly stronger than the simpler determinant-hull condition

\[
\gcd(N,q)\mid p\,h_{\mathrm{gen}}^p.
\tag{9}
\]

The distinction arises when $v_\ell(N)>v_\ell(q)>v_\ell(p)$: equation (9) retains only the $\ell$-power in $q$, whereas (1) retains the full corresponding $\ell$-power in $N$.

## Critical lower wall

At a strict lower wall,

\[
N=2p+q+1,
\tag{10}
\]

every prime $\ell$ dividing both $N$ and $q$ is odd and satisfies $2p+1\equiv0\pmod\ell$. In particular $\ell\nmid p$. Formula (1) simplifies to

\[
\boxed{\qquad
\prod_{\ell\mid\gcd(N,q)}\ell^{v_\ell(N)}
\ \mid\ h_{\mathrm{gen}}^p(N,q).
\qquad}
\tag{11}
\]

This is the full prime-power part of $N$ supported on primes dividing $q$.

At the first wall $p=q+1$, $N=3q+3$, equation (11) gives exactly

\[
3\mid h_{\mathrm{gen}}^{q+1}(3q+3,q)
\qquad\text{when }3\mid q.
\tag{12}
\]

Indeed, then $q+1$ is coprime to three and $v_3(N)=1$. When $3\nmid q$, this particular first-wall divisor is one. No stronger first-wall factor is claimed.

The later critical walls can have much larger divisors. For example, fix a prime $\ell\mid q$ and take the analytic family

\[
N=2\ell^k,\qquad
p=\ell^k-\frac{q+1}{2},
\]

with $k$ sufficiently large that $p\ge0$. Equation (10) holds, and (11) implies that the generic cohomology in degree $p$ is either zero or at least $\ell^k=N/2$. This is a uniform parameter family, not a numerical computation. It still supplies no upper bound below $N/2$.

## Rank-one coefficient restriction

There is a further coefficient-degree consequence when the universal module is reflexive and has rank one. Reflexive rank-one modules over the factorial ring $S$ are free, so

\[
\mathcal H^p=S(-a)
\]

for an integer $a$, with a homogeneous generator in coefficient degree $a$. Its $GL_N$ action is a determinant character, and scalar weights give

\[
qa\equiv p\pmod N.
\tag{13}
\]

At a first potentially failing strict lower degree, the [earlier universal lower-gap theorem](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md) supplies reflexivity. At $p=q+1,N=3p$, this premise also follows directly from the already known lower-degree gap. The [earlier matching-Laplacian bound](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md) gives $a\ge6p-6$ when $q\ge5$.

Since $\gcd(p,q)=1$, equation (13) at this first wall is equivalent to

\[
a=pt,\qquad qt\equiv1\pmod3.
\tag{14}
\]

For odd $q\ge7$, $p\ge8$, so $a\ge6p-6$ forces the integer $t\ge6$. Combining this with (14) gives

\[
a\ge
\begin{cases}
7p,&q\equiv1\pmod3,\\
8p,&q\equiv2\pmod3.
\end{cases}
\tag{15}
\]

When $3\mid q$, rank one is impossible by (12). For $q=5$, the same reasoning permits $t=5$ and does not improve the old coefficient cutoff. These rank-one conclusions do not apply to arbitrary higher-rank defect modules.

The arithmetic progression in (14) is unbounded. Thus even in rank one, (15) strengthens the necessary coefficient delay but does not contradict the existence of a universal cycle.

## Higher-derivative gap

If $\alpha(C)$ is a universal polynomial cycle, all its coefficient jets satisfy

\[
C\,\partial_{D_1}\cdots\partial_{D_r}\alpha
=-\sum_{i=1}^r
D_i\,\partial_{D_1}\cdots
\widehat{\partial_{D_i}}\cdots\partial_{D_r}\alpha.
\tag{16}
\]

These identities are obtained by repeated differentiation of $C\alpha=0$. On a constant-rank open every kernel vector extends to a local kernel section and therefore has compatible jets of every order. The jets are generally not cycles: their differentials are the nonzero right-hand side of (16). Consequently ordinary coefficient differentiation does not descend to a degree-lowering connection on polynomial cohomology.

Reflexivity does not repair that failure by itself. A hypothetical family of operators $\nabla_i$ descending to $\mathcal H^p$, lowering coefficient degree by one and satisfying the Euler normalization $\sum_i c_i\nabla_i=d$ on $\mathcal H_d^p$, would force vanishing whenever $\mathcal H_0^p=0$: a nonzero homogeneous class of least degree would be killed by every $\nabla_i$, contradicting the Euler identity. Constructing such operators is therefore a substantial missing theorem, not a consequence of (16). Flatness is not even needed for this implication.

The scalar-weight argument avoids this nonexistent descent and proves the unconditional divisor (2). A generic physical upper bound smaller than that divisor would now imply vanishing in the corresponding degree. No such new upper bound has been established here, and RC remains unresolved.
