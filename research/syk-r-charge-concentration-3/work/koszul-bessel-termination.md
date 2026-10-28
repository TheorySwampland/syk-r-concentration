# Termination of the ordinary last-coefficient pencil

Date: 2026-10-28. Status: frozen. The actual chain operator, its commutator, and the resulting high-degree torsion vanishing are proved below. The required ordinary critical torsion statement follows. Independent review is pending. No finite-length enumeration or numerical rank calculation is used.

The unit [entry](../ENTRY.md) was reread in full. The notation and exact ordinary mapping-cone reduction are from [koszul-old-homology-pencil.md](koszul-old-homology-pencil.md). The chain operator was supplied by the parent branch and the full commutator and termination argument were completed collaboratively. This proof does not replace ordinary homology by the rectangle's restricted quotient. It does not require a descent assertion for a proposed operator on the current presentation.

## The ordinary complex and the target

Fix $n\ge2$. Put

$$
R^-=\mathbb C[a_0,\ldots,a_{n-1}],\qquad
x=a_0,\qquad
b_r=\sum_{i+j=r}a_i a_j\quad(0\le r<n),
$$

$$
K^-=R^-\otimes\Lambda(e_0,\ldots,e_{n-1}),
\qquad d_K e_r=b_r,\qquad
U=H_1(K^-).
\tag{1}
$$

Give $a_i$ internal degree one and $e_i$ internal degree two. The differential preserves internal degree. Set

$$
c=\sum_{i=1}^{n-1}a_i a_{n-i},\qquad
t=a_n,\qquad
Q_n=\frac{U[t]}{(c+2xt)U[t]}.
\tag{2}
$$

The ordinary mapping-cone sequence embeds $Q_n$ into the new first homology $H_1(K_n)$, with a quotient that is a submodule of the polynomial extension $H_0(K^-)[t]$. Thus

$$
(0:_{H_1(K_n)}t^\infty)
=(0:_{Q_n}t^\infty).
\tag{3}
$$

The source module U has no internal degree below three. In degree two, a possible first cycle is a constant combination of the $e_i$, and the quadrics $b_i$ are linearly independent because their jet weights differ. This observation supplies the only lower-degree input needed below.

## An actual chain operator

Write $\partial_i=\partial/\partial a_i$ and let $\iota_s$ be left contraction by $e_s$. All sums below are ordered sums; both $(i,j)$ and $(j,i)$ occur when $i\ne j$. Define

$$
N_0=\sum_{\substack{0\le i,j<n\\i+j\ge n}}
a_{i+j-n}\,\partial_i\partial_j,
$$

$$
M=\sum_{\substack{0\le j,s<n\\j+s\ge n}}
e_{j+s-n}\,\partial_j\iota_s,
\qquad
N=N_0+4M.
\tag{4}
$$

These are operators on the actual ordinary Koszul algebra. The operator N has homological degree zero, internal degree minus one, and jet weight minus n. It is not asserted to be $R^-$-linear.

**Lemma.** The operator N commutes with $d_K$ and with multiplication by x.

**Proof.** The mixed derivatives of $b_s$ in $N_0$ vanish, because their index sum is at least n whereas $s<n$. The remaining product-rule terms give

$$
[d_K,N_0]
=-4\sum_{\substack{0\le j,s<n\\j+s\ge n}}
b_{j+s-n}\,\partial_j\iota_s.
\tag{5}
$$

Indeed the coefficient of $\partial_j\iota_s$ before the factor $-4$ is

$$
\sum_{i=n-j}^{s}a_{i+j-n}a_{s-i}
=b_{j+s-n}.
$$

For M, contraction of its exterior coefficient gives

$$
[d_K,M]
=\sum_{j+s\ge n}b_{j+s-n}\,\partial_j\iota_s
+2\sum_{\substack{j+s\ge n\\k\ge j}}
e_{j+s-n}a_{k-j}\,\iota_k\iota_s.
\tag{6}
$$

All displayed indices remain between zero and $n-1$. For fixed k and s, the coefficient of the last double contraction is

$$
\sum_{r=0}^{k+s-n}e_r a_{k+s-n-r},
$$

with an empty sum interpreted as zero. It is symmetric in k and s, whereas $\iota_k\iota_s$ is antisymmetric. That entire term is zero. Equations (5)--(6) prove $[d_K,N]=0$.

Every coefficient derivative appearing in (4) has positive index: an index zero cannot have sum at least n with another index below n. Hence $[N,x]=0$. $\square$

Consequently N induces an actual graded operator on U. Its definition retains every ordinary boundary.

## The exact commutator with c

Define the ordinary Euler homotopy and internal Euler operator by

$$
H=\sum_{r=0}^{n-1}e_r\partial_r,
\qquad
E=\sum_{r=0}^{n-1}a_r\partial_r
+2\sum_{r=0}^{n-1}e_r\iota_r.
\tag{7}
$$

The operator E acts by the internal degree on every homogeneous element. Direct super-Leibniz expansion gives

$$
\{d_K,H\}
=\sum_{r=0}^{n-1}b_r\partial_r
+2\sum_{s=0}^{n-1}\sum_{h=0}^{s}
a_{s-h}e_h\iota_s.
\tag{8}
$$

**Lemma.** On the actual chain complex,

$$
\boxed{[N,c]
=4\{d_K,H\}-4xE+2(n-1)x.}
\tag{9}
$$

**Proof.** Since $\partial_i c=2a_{n-i}$ for $1\le i<n$, the ordered scalar second-derivative terms in $[N_0,c]$ contribute $2(n-1)x$. The first-derivative terms are

$$
4\sum_{r=1}^{n-1}(b_r-xa_r)\partial_r.
$$

The exterior part contributes

$$
[4M,c]
=8\sum_{s=1}^{n-1}\sum_{h=0}^{s-1}
a_{s-h}e_h\iota_s.
$$

Combining these expressions with (8) gives (9). The omitted $r=0$ coefficient term cancels against the corresponding term in $-4xE$, and the missing diagonal exterior terms are exactly the remaining part of $-4xE$. $\square$

Passing to homology kills the homotopy term. Thus, on $U_d$,

$$
\boxed{[N,c]=2(n-1-2d)x,\qquad [N,x]=0.}
\tag{10}
$$

For comparison with the current presentation, if $J\mu_j=\mu_{j-1}$ and nonpositive indices are zero, the induced representative formula is $N_0+6\sum_iJ^{n-i}\partial_i$. The coefficient is six with the ordered convention in (4). A coefficient-three operator suggested by differentiating unit actions is not used and has not been shown to descend.

## A finite correction for every required numerator

Let $u\in U_d$ satisfy $cu=0$. Repeated use of (10), accounting for the fact that N lowers internal degree by one, gives

$$
\boxed{cN^r u
=2r(2d-n+2-r)\,xN^{r-1}u\qquad(r\ge1).}
\tag{11}
$$

For completeness, the commutator expansion is

$$
[N^r,c]u
=\sum_{j=0}^{r-1}N^{r-1-j}[N,c]N^j u
=2r(n-2-2d+r)xN^{r-1}u,
$$

and $N^r(cu)=0$ yields (11).

Assume $d\ge n-3$, with $d\ge3$ whenever u is nonzero. Because $U_2=0$,

$$
N^{d-2}u=0.
$$

The coefficient in (11) at $r=d-2$ is $2(d-2)(d-n+4)$, which is nonzero. Hence

$$
\boxed{xN^{d-3}u=0.}
\tag{12}
$$

When $d=3$, this already says $xu=0$. For $d\ge4$, define

$$
\beta_0=\frac1{2d-n+1},
\qquad
\beta_i=-\frac{\beta_{i-1}}
{(i+1)(2d-n+1-i)}
\quad(1\le i\le d-4),
$$

$$
h_i=\beta_i N^{i+1}u\qquad(0\le i\le d-4).
\tag{13}
$$

Every denominator is nonzero under $d\ge n-3$. Equations (11)--(13) give the actual finite chain

$$
ch_0=2xu,\qquad
ch_i=-2xh_{i-1}\quad(1\le i\le d-4),\qquad
xh_{d-4}=0.
\tag{14}
$$

The degrees agree: $h_i$ has internal degree $d-1-i$. Therefore

$$
(c+2xt)\sum_{i=0}^{d-4}t^i h_i=2xu.
\tag{15}
$$

For $d=3$ the right side is zero, and the empty correction suffices. Thus every numerator in the one-step torsion formula has an actual terminating correction whenever $d\ge n-3$. No assertion $\ker c\subseteq\ker x$ is needed.

## High-degree torsion vanishing

The exact pencil extraction gives

$$
(0:_{Q_n}t)_D
=\{[2xu]:u\in U_{D-1},\ cu=0\}.
\tag{16}
$$

If $D\ge n-2$, then $d=D-1\ge n-3$. Degrees below three in U give zero, and every remaining numerator vanishes by (15). Consequently

$$
(0:_{Q_n}t)_D=0\qquad(D\ge n-2).
\tag{17}
$$

This also removes every higher power of t in those degrees. If a nonzero homogeneous class of degree $D\ge n-2$ were killed by $t^k$ with k minimal, then $t^{k-1}$ times that class would be a nonzero one-step annihilator in degree $D+k-1\ge n-2$, contradicting (17).

Combining this with (3) proves the following uniform statement.

**Theorem.** For the ordinary Koszul complex on $b_0,\ldots,b_n$ in $\mathbb C[a_0,\ldots,a_n]$,

$$
\boxed{
(0:_{H_1(K_n)}a_n^\infty)_D=0
\qquad\text{for every }D\ge n-2.}
\tag{18}
$$

Origin torsion is contained in last-variable torsion, so the theorem implies, in particular,

$$
\boxed{
H^0_{(a_0,\ldots,a_n)}(H_1(K_n))_{n+2}=0.}
\tag{19}
$$

The proof of (19) does not require identifying all last-variable torsion with origin torsion, nor identifying the preceding syzygetic defect with its origin-supported submodule. It uses the actual ordinary chain operator and the finite correction (14). Lower-degree last-variable torsion is not ruled out by the stated bound, and the stronger inclusion $\ker c\subseteq\ker x$ remains unnecessary and unproved.
