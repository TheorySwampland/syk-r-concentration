# Positive scalar transfer obstruction

Date: 2026-10-22. Status: complete symbolic derivation, awaiting review. Scope: a restriction on one possible cohomology transfer for the complete interval family of range $2q-2$; no failure or success of that family is proved. No finite parameter instance, rank computation, or numerical certificate was used. The Markdown style skill is applied.

The [earlier endpoint calculation](../../syk-r-charge-concentration/msg/local-band-construction.md) retains a genuine quadratic transferred operator. The [boundary continuation](../../syk-r-charge-concentration/msg/local-band-boundary-closure.md) preserves spatial locality but does not close on finitely many boundary types. The result below rules out the simplest possible closure, in which the entire cohomology polynomial satisfies one fixed positive recurrence. A transfer with several types remains possible and has a natural index-level candidate.

## Scalar obstruction

Fix odd $q\ge5$. For every sufficiently large $N$, let $C_N$ be an actual degree-$q$ exterior coefficient on $N$ variables, and write

$$
P_N(t)=\sum_p\dim H_{C_N}^p\,t^p.
$$

Suppose these cohomologies have a bounded charge width: for one constant $B$ independent of $N$,

$$
[t^p]P_N(t)\ne0\quad\Longrightarrow\quad |2p-N|\le B.
\tag{1}
$$

**Proposition.** There is no nonzero finite collection of constant coefficients $a_{j,d}\in\mathbb Q_{\ge0}$, with $j\ge1$ and $d\in\mathbb Z$, such that the eventual recurrence

$$
P_N(t)=\sum_{j,d}a_{j,d}t^dP_{N-j}(t)
\tag{2}
$$

holds for all sufficiently large $N$.

**Proof.** Every $P_N$ is nonzero. Indeed, put $\zeta=e^{\pi i/q}$. Since an exact pair in degrees $p,p+q$ contributes zero at $\zeta$, Euler cancellation gives the exact identity

$$
P_N(\zeta)=(1+\zeta)^N\ne0.
\tag{3}
$$

Fix a term of (2) with $a_{j,d}>0$. Choose a sufficiently large $n$ and any exponent $p$ in the support of $P_n$. Repeatedly selecting this same positive term in (2) shows that $p+kd$ lies in the support of $P_{n+kj}$ for every $k\ge0$. There is no cancellation because every summand has nonnegative coefficients. Applying (1) yields

$$
|2p-n+k(2d-j)|\le B,
$$

and hence $2d=j$. Thus every active delay is even, and (2) reduces to

$$
P_N(t)=\sum_{k=1}^{K}a_k t^kP_{N-2k}(t),
\qquad a_k\ge0.
\tag{4}
$$

Substitute (3) into (4). With

$$
\beta=\frac{(1+\zeta)^2}{\zeta}
=2+2\cos(\pi/q),
$$

one obtains $1=\sum_{k=1}^{K}a_k\beta^{-k}$. The function $x\mapsto\sum_k a_kx^{-k}$ is strictly decreasing on $x>0$, so its value is one at exactly one positive real argument.

On the other hand, the cyclotomic conjugates of $\beta$ are

$$
2+2\cos(a\pi/q),\qquad \gcd(a,2q)=1,
\tag{5}
$$

with $a$ identified with $-a$ modulo $2q$. They are all strictly positive. There are $\varphi(2q)/2\ge2$ distinct such conjugates when odd $q\ge5$. The rational polynomial

$$
x^K-\sum_{k=1}^{K}a_kx^{K-k}
$$

vanishes at every conjugate in (5), contradicting uniqueness of its positive root. This proves the proposition. $\square$

The proof uses actual cohomology through (3), and applies to arbitrary coefficient families, including the threshold band family. An eventual direct-sum decomposition into finitely many fixed shifts of earlier full cohomologies would give (2) with nonnegative integer multiplicities, and is therefore impossible under bounded charge width. In particular, for odd $q\ge5$, such a scalar decomposition cannot prove all-dimensional closed-window concentration. The proof does not exclude signed recurrences, coefficients depending on $N$, or recurrences involving several different boundary types. For $q=3$, $\beta=3$ has only one conjugate, so this obstruction does not apply.

## Explicit multitype escape

The missing boundary type cannot be discarded on the ground that positive transfer itself is incompatible with the index. Put $s=(q-1)/2$ and define the $s\times s$ integer matrix $T$ by offdiagonal entries $T_{i,i+1}=T_{i+1,i}=1$, diagonal entries $2$ except $T_{s,s}=3$, and all remaining entries zero. Its spectrum is

$$
\lambda_j=2+2\cos\left(\frac{(2j-1)\pi}{q}\right)
=4\cos^2\left(\frac{(2j-1)\pi}{2q}\right),
\qquad 1\le j\le s.
\tag{6}
$$

To verify this symbolically, take $v_i=\sin(i\theta)$. The first boundary condition is $v_0=0$, and the last row requires $v_{s+1}=v_s$. Choosing $\theta=(2j-1)\pi/q$ satisfies that condition because $2s+1=q$. These $s$ distinct eigenvalues exhaust the spectrum. In particular, $T$ is nonnegative and has Perron eigenvalue $\lambda_1=\beta$.

This is the folded two-step path matrix for the ordinary confined-walk index, restricted to the reflection-symmetric odd-height states. It is an index model, not a construction of the actual band cohomology or its boundary actions. It shows concretely why the scalar obstruction cannot be extended to positive multitype transfer: several positive algebraic conjugates can coexist as different eigenvalues of one nonnegative matrix.

## Remaining physical step

For the literal band family, no compatible collection of actual boundary complexes realizing $T$, another finite set of types, or a suitable larger controlled model was obtained. The unresolved step is to retain the coefficient-dependent quadratic and higher transferred maps and prove that their kernels and images implement a charge-bounded evolution. Knowing the index transition, or replacing the actual transfer by $T$, does not prove this.

A cubic endpoint shortcut also remains insufficient. Its link is a two-form on three variables and can be made decomposable by a triangular change among those variables. Repeating this normalization modifies previously normalized triples. Therefore endpoint decomposability alone does not identify the complete range-four family with the known nearest-triple model, and supplies no obstruction to its actual cohomology.
