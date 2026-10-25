# Boundary alignment at the corank-two symplectic fiber

Date: 2026-10-25. Author: Lacia research team. Status: new uniform theorem, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

This note determines the actual radical of the fixed-column form at a generic point of its distinguished hyperplane. The quotient two-form has corank two there. A weighted tensor argument proves generic boundary alignment despite the ambient Lefschetz kernel. The first normal form is also explicit; its maximal rank is a separate assertion not proved here.

## Statement

Let $q=2s+3\ge5$, let $V=U\oplus\langle y,z\rangle$ have dimension $3q-3$, and let $L\in\Lambda^2U$ be symplectic, with $\dim U=3q-5=6s+4$. Put $D=L^s$, and let $P^j_U$ denote the primitive representation on $U$. Define

$$
m=\dim P^q_U=\binom{3q-5}{q}-\binom{3q-5}{q-2},
\qquad c=\binom{3q-3}{q-3},\qquad b=c-1.
\tag{1}
$$

**Theorem.** For generic $\beta\in\Lambda^qV$,

$$
\boxed{\quad
\beta u\in D\Lambda^qV,\quad u\in\Lambda^{q-3}V
\quad\Longrightarrow\quad u\in\mathbb CD.
\quad}
\tag{2}
$$

On the intersection with the lower-gap open, the alternating form

$$
\omega_D([h],[h'])=\operatorname{top}_V(Dhh')
\qquad\text{on }H_\beta^q
\tag{3}
$$

therefore has the exact radical

$$
\boxed{\quad
\operatorname{rad}\omega_D
\cong P^q_U\cap\operatorname{Ann}(\beta),
\qquad
\dim\operatorname{rad}\omega_D=m-c+1.
\quad}
\tag{4}
$$

The inclusion in (4) uses the original cycle representatives. Its dimension is an exact generic statement, rather than a lower bound obtained by dropping the boundary condition.

## Ambient block

The three $\langle y,z\rangle$-degree blocks of multiplication by $D$ are

$$
\begin{array}{c|c|c}
\text{degree}&\text{map on }U&\text{behavior}\\\hline
0&L^s:\Lambda^qU\to\Lambda^{2q-3}U&\text{surjective, kernel }P^q_U\\
1&L^s:\Lambda^{q-1}U\to\Lambda^{2q-4}U&\text{isomorphism}\\
2&L^s:\Lambda^{q-2}U\to\Lambda^{2q-5}U&\text{injective, cokernel }L^{s-1}P^q_U.
\end{array}
\tag{5}
$$

These assertions follow directly from the Lefschetz strings. Thus the ambient kernel is $M=P^q_U$, and its cokernel is $yzL^{s-1}P^q_U$. The latter is dual to $M$ under top wedge.

Consider the actual multiplication tensor

$$
C:\Lambda^qV\otimes B\longrightarrow T,
\qquad
B=\Lambda^{q-3}V/\mathbb CD,\qquad
T=\operatorname{coker}(D:\Lambda^qV\to\Lambda^{2q-3}V).
\tag{6}
$$

Here $\dim B=b$ and $\dim T=m$. The claim (2) is precisely that $C_\beta:B\to T$ is generically injective.

## Primitive coupling

Write

$$
\beta=\beta_0+y\beta_y+z\beta_z+yz\beta_{yz},
\qquad
u=u_0+yu_y+zu_z+yzu_{yz}.
$$

Only the $yz$ block survives in (6). Up to the displayed ordering signs, it is the projection of

$$
\beta_{yz}u_0+\beta_yu_z-\beta_zu_y+\beta_0u_{yz}
\quad\text{to }L^{s-1}P^q_U.
\tag{7}
$$

The four source sectors have three types. Their effective coefficient spaces and source spaces, respectively, are

$$
\begin{array}{c|c|c|c}
i&A_i&B_i&\text{multiplicity}\\\hline
0&\Lambda^{q-2}U/L^sU&\Lambda^{q-3}U/\mathbb CL^s&1\\
1&\Lambda^{q-1}U/L^s\Lambda^2U&\Lambda^{q-4}U&2\\
2&\Lambda^qU/L^s\Lambda^3U&\Lambda^{q-5}U&1.
\end{array}
\tag{8}
$$

All quotients in the coefficient column can equivalently be taken as invariant complements. The omitted coefficient summands act trivially. To verify both that assertion and the remaining nonzero couplings, list the primitive factors as follows:

$$
\begin{array}{c|c|c|c}
i&\text{coefficient primitive degree}&\text{source primitive degree}&\text{nonzero condition}\\\hline
0&2s+1-2a&2j&0\le a\le j-1,\quad1\le j\le s\\
1&2s+2-2a&2j+1&0\le a\le j,\quad0\le j\le s-1\\
2&2s+3-2a&2j&0\le a\le j,\quad0\le j\le s-1.
\end{array}
\tag{9}
$$

Each effective coefficient index ranges from $a=0$ to $s-1$. In each row, renumbering the source and coefficient factors by $1,\ldots,s$ makes the support exactly the triangular pattern $k\le j$.

Here is a direct nonvanishing verification. If the two primitive degrees are $d,l$, put $h=(d+l-q)/2$. The conditions in (9) say $0\le h\le s-1$. Take the source primitive $e_1\cdots e_l$, choose $J\subset\{1,\ldots,l\}$ of size $h$, and choose $T$ outside that set of $l$ pair indices with $|T|=d-h$. The coefficient $f_Je_T$ is primitive. Their product has $h$ paired indices and an unpaired primitive factor $\gamma$ of degree $q$. After including the coefficient and source Lefschetz powers, the remaining power of $L$ is $s-1-h$. The symplectic complement of $\gamma$ has exactly $s-1$ pair indices, so the resulting product is a nonzero multiple of $L^{s-1}\gamma$. Such $T$ exists because $q+h\le3s+2$. If $h<0$, a degree-$q$ primitive factor is impossible. This proves (9) and (8).

## Gram balancing

The following elementary scaling observation applies separately to each row of (8). Suppose a tensor with irreducible target has multiplicity-free coefficient and source factors $A_k,B_j$, with precisely the nonzero support $k\le j$. Suppose the dimensions of $A_k$ strictly decrease and those of $B_j$ strictly increase. Then invariant Hermitian metrics can be chosen so that the source Gram operator is the identity, while the coefficient Gram operator is

$$
\lambda I_A,\qquad \lambda=\frac{\dim B}{\dim A}.
\tag{10}
$$

For completeness, let $w_{kj}>0$ be the initial squared tensor norms of the supported blocks. The desired block masses have row marginals $\lambda\dim A_k$ and column marginals $\dim B_j$. The prefix inequalities are strict:

$$
\frac{\sum_{j\le r}\dim B_j}{\dim B}
<\frac rs
<\frac{\sum_{k\le r}\dim A_k}{\dim A}
\qquad(1\le r<s).
\tag{11}
$$

For $s=1$ there is only one block. These inequalities give a strictly positive transport matrix on every supported edge: first assign a sufficiently small positive mass to all edges, then fill the remaining marginals successively along the triangular pattern. Minimize $\sum x_{kj}\log(x_{kj}/w_{kj})$ on this transport polytope. A strictly positive feasible point forces the minimizer to be positive, because the derivative toward such a point is negative infinite at a zero coordinate. The multiplier equation gives $x_{kj}=w_{kj}a_kb_j$ with $a_k,b_j>0$. Rescaling the invariant metrics realizes these masses. Schur's lemma now gives (10), since the trace of each slot Gram block is its prescribed marginal.

The required dimension monotonicity holds in (9). Indeed, for $2\le d\le q$,

$$
\frac{\dim P^d_U}{\dim P^{d-2}_U}
=\frac{n-2d+2}{n-2d+6}
\frac{(n-d+4)(n-d+3)}{d(d-1)},\qquad n=6s+4.
\tag{12}
$$

Both factors decrease with $d$. At $d=q$, their product is

$$
\frac{2s(4s+5)}{(s+2)(2s+3)}>1,
$$

since the numerator minus the denominator is $6s^2+3s-6>0$ for $s\ge1$. Thus the primitive dimensions increase strictly with degree in steps of two throughout the needed range.

Apply (10) in each sector of (8). The source Gram on the full $B$ is $I_B$. Distinct sectors have disjoint coefficient and source slots, so their Gram operators have no cross terms. The coefficient Gram is block scalar with eigenvalues

$$
\lambda_i=\frac{b_i}{a_i},\qquad
\begin{array}{lll}
b_0=\binom n{q-3}-1,&\quad&a_0=\binom n{q-2}-n,\\
b_1=\binom n{q-4},&&a_1=\binom n{q-1}-\binom n2,\\
b_2=\binom n{q-5},&&a_2=\binom nq-\binom n3.
\end{array}
\tag{13}
$$

The target is irreducible. Its Gram operator is therefore $(b/m)I_T$.

All four sector eigenvalues are strictly less than $1/2$. For $i=0$, write $A=\binom n{q-3}$. Then

$$
a_0-2b_0=\frac{2A}{q-2}-n+2>0,
\tag{14}
$$

because $A\ge\binom n2$ and $n-1>q-2$. For $i=1$, the inequality $\binom n2\le\binom n{q-3}$ gives

$$
a_1\ge\binom n{q-1}-\binom n{q-3}
=\left(3+\frac2{q-2}\right)\binom n{q-3}>2b_1.
\tag{15}
$$

For $i=2$, one has $a_2\ge m$ because $\binom n3\le\binom n{q-2}$. The exact target ratio is

$$
\frac{c}{m}
=\frac{3(q-2)(q-1)}{4(2q-1)(q-3)}\le\frac12,
\tag{16}
$$

where the last inequality is equivalent to $q(q-5)\ge0$. Since $b=c-1$, it follows that $m>2b\ge2b_2$, proving the remaining sector bound. In particular,

$$
\boxed{\qquad
\theta:=\max_i\lambda_i+\frac bm<1.
\qquad}
\tag{17}
$$

## Incidence bound

Let $Y\subset B$ be a smooth stratum on which $u:A\to T$ has rank $r$, where $A$ is the direct sum of the effective coefficient spaces in (8). Differentiating a local kernel section shows that the multiplication tensor vanishes on

$$
T_uY\otimes\ker(u:A\to T)\otimes\ker(u^*:T^*\to A^*).
$$

For the three orthogonal slot projections, the sum is at most $2I$ on the tensor. Using the source Gram identity and bounding the coefficient Gram by $(\max_i\lambda_i)I$ gives

$$
\dim Y\le r\left(\max_i\lambda_i+\frac bm\right)=\theta r.
\tag{18}
$$

One can see the estimate by subtracting the two kernel projections from the total Gram trace: their complementary ranks are both $r$, so their contributions are at most $r\max_i\lambda_i$ and $rb/m$.

Pass to projective nonzero source strata. Their dimensions are at most $\theta r-1$. For fixed $[u]$, the equation $C_\beta(u)=0$ imposes $r$ independent linear conditions on the coefficient slot. Thus the bad incidence has dimension at most

$$
\dim A-r+\theta r-1<\dim A.
\tag{19}
$$

There are finitely many smooth rank strata. Projection over the projective source shows that generic $C_\beta$ is injective. Adding the coefficient summands omitted in (8) does not change this conclusion, since they act trivially. This proves (2) in the full coefficient space.

## Actual radical

Let $Z=\operatorname{Ann}(\beta)^q$. Under top-wedge duality its annihilator is the actual boundary space $\beta\Lambda^{q-3}V$. Hence a cycle $h$ is radical for (3) exactly when $Dh=\beta u$ for some $u\in\Lambda^{q-3}V$. By (2), $u=tD$, and therefore

$$
h=t\beta+a,\qquad a\in M=P^q_U.
$$

The cycle condition is $\beta a=0$. The lower gap gives $\beta D\ne0$, so $\mathbb C\beta\cap M=0$. This proves the representative-level isomorphism in (4). The transpose of $C_\beta$ is precisely multiplication by $\beta$ restricted to $M$, under the cokernel-kernel duality in (5). It has rank $b$. Thus the radical has dimension $m-b=m-c+1$, as claimed.

## First normal form

Consider a transverse degeneration with quotient two-form $L+\varepsilon yz$. Up to a nonzero normal-coordinate factor,

$$
D_\varepsilon=L^s+\varepsilon s\,yzL^{s-1}.
\tag{20}
$$

The coefficient $\beta_\varepsilon$ may vary as well. Let $N=M\cap\operatorname{Ann}(\beta_0)$ be the radical in (4). Choose local cycle representatives extending $a,a'\in N$. Their derivative terms do not contribute to the derivative of (3), because $D_0a=D_0a'=0$ already in the ambient exterior algebra. The first normal form on the actual radical is consequently

$$
\boxed{\quad
J_N(a,a')=s\operatorname{top}_U(L^{s-1}aa'),\qquad a,a'\in N.
\quad}
\tag{21}
$$

The same formula is valid when the moving quotient produces a nonzero scalar multiple or a sign in (20). The ambient form $J$ on $M$ is nondegenerate by primitive Lefschetz duality. Identify $T=M^*$ and write $C=C_{\beta_0}:B\hookrightarrow M^*$. Define the actual alternating secondary form

$$
K_\beta=C^*J^{-1}C:B\longrightarrow B^*.
\tag{22}
$$

Then $N$ is the $J$-orthogonal complement of $J^{-1}C(B)$, and

$$
\dim\operatorname{rad}J_N=b-\operatorname{rank}K_\beta,
\qquad
\operatorname{rank}J_N=m-2b+\operatorname{rank}K_\beta.
\tag{23}
$$

The theorem proves injectivity of $C$ and the exact special-fiber corank. It does not prove maximal rank of (22). In the odd-dimensional case, the desired first-order radical of dimension one is equivalent to $\operatorname{rank}K_\beta=b-1$. Establishing that genuine quadratic assertion is still necessary to conclude the smallest possible Pfaffian vanishing order from (21).
