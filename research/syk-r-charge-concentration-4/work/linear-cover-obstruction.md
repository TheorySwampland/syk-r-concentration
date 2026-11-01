# A low cohomology band forced by a linear cover

Date: 2026-11-01. Status: complete uniform derivation, pending independent review. The result excludes a broad structured family of proposed witnesses. It does not prove or refute generic RC in the full coefficient space.

## Statement

Let $q\ge3$ be odd, let $V$ have dimension $N$, and let $L\subset V$ have dimension $n\ge1$. Write

$$
I_L=L\wedge\Lambda^{q-1}V
=\ker\!\left[\Lambda^qV\longrightarrow\Lambda^q(V/L)\right].
$$

Thus $C\in I_L$ means that every term of $C$ has at least one factor from $L$ after a splitting of $V$. This condition is coordinate-free and permits every higher $L$-degree; it does not restrict $C$ to one bidegree.

**Theorem.** Suppose $N\ge nq$. Then every $C\in I_L$ satisfies

$$
\boxed{h_C^{n+k}\ge\binom{N-n}{k}\qquad(0\le k\le q-2),}
\tag{1}
$$

and

$$
\boxed{h_C^{n+q-1}\ge\binom{N-n}{q-1}-n.}
\tag{2}
$$

In particular $h_C^n\ge1$ and $h_C^{n+1}\ge N-n>0$.

**RC consequence.** If also $N>2n+q$, every coefficient in $I_L$ fails the displayed nonzero-index RC profile. This includes both parities of $N$.

The hypothesis concerns a proper structured coefficient space. It does not say that a generic element of the full space $\Lambda^qV$ belongs to such an $I_L$.

The [optimized seed](#optimized-seed) below proves $h_C^n\ge1$ under weaker dimension conditions. In particular, when $n\ge q+1$, $N\ge q(n-q+1)$ suffices. At the first wall $N=3q+3$, every coefficient having a linear cover of dimension at most $q+1$ fails RC.

## Persistent cycle lemma

The deformation argument used below has a simple exact form. Let $d_t=d_0+t\Delta$ be a polynomial family of degree-$q$ differentials on one finite-dimensional graded vector space, with $d_t^2=0$. Suppose $A\subset E^p$ is a fixed vector subspace such that

$$
d_t A=0\text{ for all }t,\qquad
A\hookrightarrow H^p(E,d_0),\qquad
H^{p-q}(E,d_0)=0.
\tag{3}
$$

Then $A\otimes\mathbb C((t))$ injects into $H^p(E\otimes\mathbb C((t)),d_t)$.

**Proof.** Suppose a nonzero Laurent-series combination $a(t)$ of a basis of $A$ is a boundary, $a(t)=d_t\gamma(t)$. Multiply by a common power of $t$ so that $a(t)\in A[[t]]$ and its constant term $a_0$ is nonzero. If $\gamma(t)$ has lowest exponent $j<0$, comparing that coefficient gives $d_0\gamma_j=0$. By the last condition in (3), $\gamma_j=d_0\eta_j$. Replacing $\gamma(t)$ by

$$
\gamma(t)-d_t(t^j\eta_j)
$$

does not change its boundary and raises its lowest exponent, since $d_t^2=0$. After finitely many repetitions it has no negative exponent. The constant coefficient of $a(t)=d_t\gamma(t)$ now says $a_0=d_0\gamma_0$, contrary to the middle condition in (3). $\square$

The same lower bound on the cohomology dimension holds at every complex parameter value. Indeed ranks over $\mathbb C((t))$ equal the generic ranks of the polynomial matrices, and cohomology dimension is upper semicontinuous. This conclusion is about dimensions: at a special coefficient, a particular element of $A$ may become a boundary while another class supplies the required dimension.

## Disjoint seed and common cycle

Choose a basis $l_1,\ldots,l_n$ of $L$. Since $N\ge nq$, choose a splitting

$$
V=\bigoplus_{i=1}^{n}(\mathbb Cl_i\oplus W_i)\oplus S,
\qquad \dim W_i=q-1,\quad\dim S=N-nq.
$$

Choose nonzero volumes $\omega_i\in\Lambda^{q-1}W_i$, and set

$$
C_0=\sum_{i=1}^{n}l_i\wedge\omega_i,
\qquad \alpha=l_1\wedge\cdots\wedge l_n.
\tag{4}
$$

For $T_i=\mathbb Cl_i\oplus W_i$, the volume complex on $\Lambda T_i$ has cohomology in degrees $1,\ldots,q-1$, and no other degrees. Künneth therefore gives the exact exterior module

$$
H_{C_0}
=\bigotimes_{i=1}^{n}\left(\frac{\Lambda^{>0}T_i}{\Lambda^qT_i}\right)\otimes\Lambda S.
\tag{5}
$$

Its bottom physical degree is $n$. In particular every $H_{C_0}^{n+k-q}$ is zero for $0\le k\le q-1$.

Put $W=\bigoplus_iW_i\oplus S$. The whole subspace

$$
\alpha\wedge\Lambda^kW
$$

is annihilated by every $C\in I_L$, because wedging by a term that contains an $L$ factor repeats one of the factors of $\alpha$.

Under (5), the image of this common cycle space is obtained by discarding precisely those exterior monomials that contain the full volume of some $W_i$. For $k\le q-2$ none is discarded, so the image dimension is $\binom{N-n}{k}$. At $k=q-1$ exactly the $n$ independent monomials $\omega_1,\ldots,\omega_n$ are discarded, so the image dimension is $\binom{N-n}{q-1}-n$.

Choose a linear representative subspace $A_k$ for these images. For an arbitrary target $C\in I_L$, use the actual family

$$
C(t)=C_0+t(C-C_0).
$$

All three hypotheses (3) hold for $A_k$ in degree $p=n+k$: every coefficient stays in $I_L$, the chosen old classes are independent, and its old incoming cohomology group is below the bottom degree $n$. The persistent cycle lemma and upper semicontinuity at $t=1$ prove (1) and (2). No entry of the differential has been made independent of its actual exterior coefficient.

## Optimized seed

For a single degree, the number of disjoint volume blocks need not equal the dimension of $L$.

**Theorem.** Suppose there is an integer $b$ such that

$$
\boxed{1\le b\le n,\quad qb\le N,\quad n+b\le N,\quad b>n-q.}
\tag{6}
$$

Then every $C\in I_L$ satisfies $h_C^n\ge1$.

**Proof.** Since $n\ge b$ and $N-n\ge b$, choose $b$ independent marked vectors from $L$ and $b$ independent marked vectors from a complement of $L$. Place one marked vector of each kind in each of $b$ prospective $q$-blocks. Since $N\ge bq$, enough remaining basis vectors exist to fill the blocks disjointly, and put every unused basis vector in a spectator space $S$. This produces

$$
V=T_1\oplus\cdots\oplus T_b\oplus S,
\qquad\dim T_i=q,
\qquad1\le r_i:=\dim(T_i\cap L)\le q-1.
$$

Take $C_0$ to be the sum of the $b$ block volumes. Its cohomology starts in degree $b$. The class of $\alpha=\operatorname{vol}(L)$ is nonzero: on every block its degree is $r_i\in\{1,\ldots,q-1\}$, and its spectator factor is unconstrained. Moreover $H_{C_0}^{n-q}=0$ because $b>n-q$. The common cycle $\alpha$ and the family $C_0+t(C-C_0)$ satisfy the persistent cycle lemma. Upper semicontinuity gives the conclusion at every target $C$. $\square$

For $n\ge q+1$, choose $b=n-q+1$. The inequality $b\le n$ is immediate. The two ambient constraints in (6) reduce to $N\ge qb$ and $N\ge n+b$; the former implies the latter because

$$
qb-(n+b)=(q-2)n-(q-1)^2\ge0
\qquad(n\ge q+1,\ q\ge3).
$$

Thus $N\ge q(n-q+1)$ suffices in this range. For $n=q$, the choice $b=1$ needs only $N\ge q+1$. For $n<q$, $h_C^n\ge1$ already follows directly from the nonzero cycle $\operatorname{vol}(L)$ and the absence of any incoming degree.

At $N=3q+3$ these alternatives cover every $1\le n\le q+1$. Every such degree obeys $2n<N-q$, and this ambient dimension is even, so its Euler index is nonzero. Consequently every such linear-cover family fails the actual first-wall RC requirement. The obstruction applies to arbitrary coefficients in the ideal $I_L$, not just a perturbation with a prescribed list of terms.

The same optimized construction retains a low band if desired. Write $W_i$ for the complement of $T_i\cap L$ in $T_i$, and write $S_0$ for the complement of $S\cap L$ in $S$. The image of the common cycle space $\alpha\wedge\Lambda^\bullet(V/L)$ in the seed cohomology has generating series

$$
A(t)=\prod_{i=1}^{b}\big((1+t)^{q-r_i}-t^{q-r_i}\big)(1+t)^{\dim S_0}.
\tag{7}
$$

For every $k\ge0$ with $n+k-q<b$, the persistent cycle lemma gives $h_C^{n+k}\ge[t^k]A(t)$. The clean binomial bounds (1)--(2) are the special case $b=n$ and every $r_i=1$.

## Nonzero-index failure

Assume $N>2n+q$, so degree $n$ is strictly below the closed-window lower endpoint $(N-q)/2$.

If $N$ is even, every residue has nonzero Euler index, and $h_C^n\ge1$ directly contradicts RC. If $N$ is odd and degree $n$ has nonzero index, the same argument applies. In the remaining case, the [specified proposition](../input/39-syk-r-charge-concentration.md) identifies the unique zero-index residue with the integer endpoint

$$
\ell=\frac{N-q}{2}\pmod q.
$$

Since $n<\ell$ and $n\equiv\ell\pmod q$, the difference $\ell-n$ is a positive multiple of $q$, hence at least $q$. Therefore $n+1<\ell$, and degree $n+1$ has nonzero index. Equation (1) at $k=1$ contradicts RC there. This proves the stated consequence without discarding the zero-index exception.

## Cubic perturbation consequence

For the paired cubic seed on $2m$ blocks, $N=6m$ and $n=2m$. Choose one direction from each block to form $L$. Every perturbation that remains in the ideal generated by these directions, including an arbitrary cubic on $L$ itself and arbitrary components of higher $L$-degree, has

$$
h_C^{2m}\ge1,\qquad h_C^{2m+1}\ge4m.
$$

For $m\ge2$, degree $2m$ is outside the allowed window. This excludes the entire family, including all higher transferred corrections. A successful extension of the [paired-volume route](uniform-construction.md) must leave every such low-dimensional linear-cover ideal; solving only a first-page scalar cubic on one direction per block cannot do that.

More generally, define the linear covering dimension of a coefficient to be the minimum dimension of an $L$ with $C\in I_L$. Equations (1)--(2) give an explicit cohomological obstruction whenever a chosen cover satisfies $N\ge q\dim L$. They constrain structured witnesses, while leaving full-space generic RC unresolved.
