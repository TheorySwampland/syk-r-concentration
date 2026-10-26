# Polynomial primitive-symbol kernel

Date: 2026-10-27. Author: Lacia research team.

Status: the full polynomial kernel is generated in polynomial degree one; its homogeneous representation decomposition and degree-two relation space are determined below, awaiting independent review. The proof of generation is elementary Koszul and Lefschetz algebra. Symplectic Pieri supplies the refined classification. This note does not resolve the remaining actual coefficient or cycle-lifting conditions. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Operator and statement

Let \(W\) be a complex symplectic vector space of dimension \(2n\), let \(2\le k\le n\), and put

\[
P^j=P_L^jW,\qquad S=\operatorname{Sym}(W^*).
\]

Use \(P^j=0\) for \(j>n\). Let \(v\) denote the universal vector, \(\varepsilon_v\) exterior multiplication by \(v\), and

\[
\iota_v=[\Lambda,\varepsilon_v],\qquad
\rho_v=\varepsilon_v\iota_v.
\tag{1}
\]

Thus \(\rho_v\) is a symplectic rank-one Lie-algebra action and preserves primitives. Define

\[
\mathcal K_d=\{P(v)\in S_d\otimes P^k:
\rho_vP(v)=0\},\qquad
\mathcal K=\bigoplus_{d\ge0}\mathcal K_d.
\tag{2}
\]

The operator in (2) raises polynomial degree by two. Write \(\pi_j\) for primitive projection in exterior degree \(j\).

**Theorem.** One has \(\mathcal K_0=0\), and every homogeneous \(P(v)\in\mathcal K_d\), \(d\ge1\), has a polynomial expression

\[
\boxed{\qquad
P(v)=\iota_vH(v)+\pi_k\bigl(vG(v)\bigr),
\quad
\begin{cases}
H(v)\in S_{d-1}\otimes P^{k+1},\\
G(v)\in S_{d-1}\otimes P^{k-1}.
\end{cases}
\qquad}
\tag{3}
\]

Conversely, every expression (3) belongs to \(\mathcal K_d\). In particular,

\[
\boxed{\qquad
\mathcal K=S\cdot\mathcal K_1,
\qquad
\mathcal K_1\cong P^{k+1}\oplus P^{k-1},
\qquad
\mathcal K_2/(S_1\mathcal K_1)=0.
\qquad}
\tag{4}
\]

At \(k=n\), the first term in (3) is absent. For the research parameter \(n=3s+3\), \(k=2s+4\), this includes the boundary \(s=1\).

## Direct Koszul proof

Put

\[
r=n-k,\qquad D=L^{r+1},\qquad
F=\Lambda W/(D),\qquad a=2n-k.
\tag{5}
\]

The top degree of \(F\) is \(a\), with \(F_a=L^rP^k\). For a primitive polynomial \(P(v)\), set

\[
A(v)=L^rP(v),\qquad
M=(D:\Lambda^{k-1}W\longrightarrow\Lambda^{2n-k+1}W)^{-1},
\qquad Z(v)=M(vA(v)).
\]

The primitive decomposition of \(vP\) gives

\[
vA=\frac{D}{r+1}\iota_vP,
\qquad Z=\frac1{r+1}\iota_vP.
\tag{6}
\]

The omitted primitive \((k+1)\)-part is killed by \(L^r\); when \(k=n\), that primitive space is absent. Therefore

\[
\rho_vP=0\quad\Longleftrightarrow\quad vZ=0.
\]

Use the ordinary polynomial Koszul differential \(\delta=v\wedge-\) on \(S\otimes\Lambda W\). It is exact in every exterior degree below \(2n\). If \(P\) has polynomial degree \(d\), then \(Z\) has degree \(d+1\). Exactness gives

\[
Z=vB(v),\qquad
B(v)\in S_d\otimes\Lambda^{k-2}W.
\]

Since \(D\) is even, (6) now implies

\[
v(A-DB)=0.
\]

A second application of Koszul exactness gives

\[
\boxed{\qquad
A-DB=vT(v),\qquad
T(v)\in S_{d-1}\otimes\Lambda^{a-1}W.
\qquad}
\tag{7}
\]

At \(d=0\), there is no negative polynomial degree, so \(A=DB\). Its class in \(F_a=L^rP^k\) is zero, forcing \(P=0\).

For \(d\ge1\), take the class of \(T\) in

\[
F_{a-1}=L^{r-1}P^{k+1}\oplus L^rP^{k-1},
\tag{8}
\]

omitting the first term when \(r=0\). Multiplication by \(v\), followed by the identification \(F_a=L^rP^k\), acts by

\[
L^{r-1}h\longmapsto\frac1r\iota_vh\quad(r\ge1),
\qquad
L^rg\longmapsto\pi_k(vg).
\tag{9}
\]

Absorb the nonzero factor \(1/r\) into \(H\). Equations (7)--(9) prove (3).

For the converse, contraction commutes with primitive lowering, \(\iota_v^2=0\), and

\[
\pi_k(vg)=vg-\frac{L}{n-k+2}\iota_vg
\qquad(g\in P^{k-1}).
\]

Using \(\iota_vv=-v\iota_v\) and \(\iota_vL=L\iota_v-v\) shows that \(v\iota_v\) kills both terms in (3).

## Actual polynomial ambiguity

The Koszul complex of \(F\) is exact at \(F_{a-1}\) in every polynomial degree. Indeed, suppose a polynomial lift \(T\) satisfies

\[
vT=DR.
\]

Multiplication by \(v\) gives \(D(vR)=0\). Here \(vR\) has exterior degree \(k-1\), on which \(D\) is the central Lefschetz isomorphism. Hence \(vR=0\), so \(R=vC\) by Koszul exactness. It follows that \(v(T-DC)=0\), and therefore \(T-DC=vA'\). Passing to \(F\) proves the assertion.

Consequently the kernel has the presentation

\[
\boxed{\qquad
S(-2)\otimes F_{a-2}
\xrightarrow{\ v\wedge-\ }
S(-1)\otimes F_{a-1}
\longrightarrow\mathcal K\longrightarrow0,
\qquad}
\tag{10}
\]

exact at the last two terms. The second map is (9). Thus the parameters \(H,G\) in (3) need not be unique: their actual ambiguity is the image of exterior multiplication by the same universal vector in (10).

## Symplectic decomposition

Identify \(W^*\cong W\) equivariantly using the symplectic form. Let \(V_\lambda\) denote the irreducible symplectic representation indexed by a partition \(\lambda\) of length at most \(n\).

The actual symplectic Pieri rule in [Okada, Theorem 3.2(1)](https://arxiv.org/html/1606.02375#S3) counts a common subpartition obtained by removing a horizontal strip and then adding one, with the total number of boxes equal to the symmetric degree. For the column \((1^k)\), at most one box can be removed. The two choices give, for \(d\ge2\), the multiplicity-free decomposition

\[
\begin{aligned}
S_d\otimes P^k\cong{}&
V_{(d+1,1^{k-1})}
\oplus V_{(d,1^k)}\\
&\oplus V_{(d,1^{k-2})}
\oplus V_{(d-1,1^{k-1})}.
\end{aligned}
\tag{11}
\]

The summand with length \(n+1\) is omitted. The cited rule explicitly has this finite-rank convention; no stable-range continuation is being assumed. At \(d=1\), it gives

\[
S_1\otimes P^k
\cong V_{(2,1^{k-1})}\oplus P^{k+1}\oplus P^{k-1}.
\tag{12}
\]

Compare (11) in degrees \(d\) and \(d+2\). The only common irreducible is \(V_{(d+1,1^{k-1})}\), the Cartan component of the source. The equivariant operator \(\rho_v\) is nonzero on this component for every \(d\ge0\). To see this, choose a Darboux basis and put

\[
p=e_1\cdots e_k,\qquad
\ell(v)=\omega(e_1,v).
\]

The tensor \(\ell^d p\) is a highest vector of that Cartan component. At \(v=f_1\), its image under \(\rho_v\) is nonzero. Thus the Cartan component maps injectively, and every other summand maps to zero. In particular, for \(d\ge2\),

\[
\boxed{\quad
\mathcal K_d\cong
V_{(d,1^k)}\oplus V_{(d,1^{k-2})}
\oplus V_{(d-1,1^{k-1})},
\quad}
\tag{13}
\]

with the first summand absent when \(k=n\). The same comparison proves \(\mathcal K_0=0\) and the degree-one statement in (4).

## Degree two and generation

Equation (13) specializes to

\[
\boxed{\qquad
\mathcal K_2\cong
V_{(2,1^k)}\oplus V_{(2,1^{k-2})}\oplus P^k,
\qquad}
\tag{14}
\]

again omitting the first term when \(k=n\). The last summand has the explicit equivariant embedding

\[
P^k\longrightarrow\mathcal K_2,
\qquad p\longmapsto\rho_vp.
\tag{15}
\]

It is nonzero, \(\rho_v^2=0\), and its value is primitive. Most importantly,

\[
\boxed{\qquad \rho_vp=\pi_k\bigl(v\iota_vp\bigr).\qquad}
\tag{16}
\]

The coefficient \(\iota_vp\) is a linear polynomial with values in \(P^{k-1}\). Hence this apparent quadratic summand is already a polynomial multiple of the degree-one generators.

This also gives a representation-theoretic proof of full generation. Multiplying highest vectors of the two summands of \(\mathcal K_1\) by a highest linear polynomial to power \(d-1\) yields the first two components of (13). Multiplying a highest vector of (15) by that polynomial to power \(d-2\) yields the third component. None of these products is zero in the free polynomial module. Multiplicity one then exhausts (13).

## Degree-two relation

For completeness, the degree-two relation space of the linear parametrization is

\[
\ker\left[W^*\otimes(P^{k+1}\oplus P^{k-1})
\longrightarrow\mathcal K_2\right]
\cong P^{k+2}\oplus P^k\oplus P^{k-2}
\quad(k<n),
\tag{17}
\]

omitting \(P^{k+2}\) when it exceeds the primitive range. At \(k=n\), the relation space is only \(P^{n-2}\). These conclusions follow by applying (12) to the two parameter spaces and subtracting (14); they also agree with \(F_{a-2}\) in (10).

The relations have actual representatives. A primitive \(h_2\in P^{k+2}\) gives \((H,G)=(\iota_vh_2,0)\). A primitive \(g_2\in P^{k-2}\) gives \((H,G)=(0,\pi_{k-1}(vg_2))\). Both map to zero. For \(k<n\), the middle summand is

\[
H(v)=\pi_{k+1}(vp),\qquad
G(v)=\frac{n-k}{n-k+1}\iota_vp,
\qquad p\in P^k.
\tag{18}
\]

Indeed,

\[
\iota_v\pi_{k+1}(vp)
=-\frac{n-k}{n-k+1}\rho_vp,
\]

which cancels the second contribution by (16). At \(k=n\), both terms of this proposed middle relation are zero, so it does not contribute an extra relation summand.

The polynomial symbol kernel is therefore completely generated at degree one, while its degree-two freedom lies in relations among those generators. Returning from this universal symbol statement to the research problem still requires the same actual \(\alpha,\beta\), their quotient images, and the retained cycle equations; none is replaced by a freely chosen primitive polynomial here.
