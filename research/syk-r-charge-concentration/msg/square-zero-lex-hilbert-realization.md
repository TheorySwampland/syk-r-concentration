# Square-zero exterior ideal realization of the formal RC profile

Date: 2026-10-06. Status: complete proof, submitted for source-bound independent review. This strengthens the reviewed [quotient Hilbert-function realization](quantum-exterior-hilbert-realization.md). It proves consistency of additional exterior-algebra constraints with the formal even-dimensional RC profile. It is not a principal-form realization or a proof of generic RC.

## Statement

For every odd $q\ge3$ and even $N\ge q$, there is a homogeneous monomial ideal $L\subset E=\Lambda\mathbb C^N$ such that

$$
L^2=0,\qquad
\operatorname{Hilb}(E/L,t)=A^{\mathrm{RC}}_{N,q}(t),\qquad
\operatorname{Hilb}(\operatorname{Ann}_E(L)/L,t)=P^{\mathrm{RC}}_{N,q}(t).
$$

The quotient $\operatorname{Ann}(L)/L$ carries its actual exterior-module action and the perfect complementary pairing induced by top wedge. There is also a degree-$q$ linear differential $d$ on the same exterior vector space with

$$
d^2=0,\quad
\operatorname{im}d=L,\quad
\ker d=\operatorname{Ann}(L),\quad
[du\wedge v]_{\mathrm{top}}=(-1)^p[u\wedge dv]_{\mathrm{top}}
\quad(u\in E^p).
$$

For $N\ge q+3$, the ideal $L$ is nonprincipal. The displayed differential consequently cannot be odd multiplication by an exterior form, and cannot anticommute with all linear wedge operators. This last identity remains an essential missing constraint.

## Formal rank profile

The preceding [complete proof](quantum-exterior-hilbert-realization.md), bound by its [passing review](quantum-exterior-hilbert-realization-review.md), constructs an ordinary exterior quotient with Hilbert polynomial $A^{\mathrm{RC}}_{N,q}$. It also constructs a comparison square-zero differential of degree $q$ with source dimensions $b_p=\binom Np$, cohomology dimensions $h_p=[t^p]P^{\mathrm{RC}}_{N,q}$, and nonnegative integer ranks $r_p$. Thus

$$
h_p=b_p-r_{p-q}-r_p,\qquad
\dim L_p\ \text{must equal}\ m_p=r_{p-q}.
$$

Ranks and binomial coefficients outside their natural degree range are zero. The formal RC polynomial is symmetric under $p\leftrightarrow N-p$, by the exact residue-index symmetry. Therefore, writing $R(t)=\sum_pr_pt^p$,

$$
(1+t^q)R(t)=(1+t)^N-P^{\mathrm{RC}}_{N,q}(t)
$$

implies

$$
r_p=r_{N-q-p}.
$$

It follows that

$$
m_p+m_{N-p}=r_{p-q}+r_p=b_p-h_p\le b_p.
\tag{1}
$$

## Lex ideal and square-zero multiplication

Every Hilbert function of an ordinary exterior quotient is attained by a lexsegment ideal. The convention used here takes the lexicographically greatest squarefree monomials, with $e_1>\cdots>e_N$. This precise statement and convention are given in Amata–Crupi, [Definitions 2.3–2.4 and the paragraph following Theorem 2.6](https://msp.org/jsag/2018/8-1/jsag-v8-n1-p07-p.pdf), pages 73–74; the latter records the exterior Kruskal–Katona theorem of Aramova–Herzog–Hibi. Only the existence of this ideal is used.

Choose the lex ideal $L$ with the Hilbert function supplied by the preceding realization theorem. Its degree-$p$ component consists of the $m_p$ lexicographically greatest $p$-set monomials. Complementation reverses the lex order: if distinct $p$-sets first differ at index $i$, the one containing $i$ is greater, whereas their complements have the opposite membership there.

The complements of the $m_{N-p}$ leading $(N-p)$-sets are consequently the $m_{N-p}$ lexicographically smallest $p$-sets. By (1), those supports do not meet the $m_p$ greatest $p$-sets. Hence there are no complementary supports in $L_p$ and $L_{N-p}$, and the top pairing vanishes on $L\times L$.

This top isotropy implies $L^2=0$ because $L$ is an ideal. Indeed, if homogeneous $x,y\in L$ had nonzero product, perfect top pairing would give $z\in E$ with $xyz\ne0$ in top degree. But $yz\in L$, contradicting top isotropy. Thus the proof establishes square-zero multiplication in the ordinary exterior algebra, not only a scalar rank inequality.

## Actual annihilator quotient

For any homogeneous exterior ideal, top orthogonality and multiplicative annihilation agree:

$$
\operatorname{Ann}_E(L)=L^\perp.
$$

One inclusion is immediate. Conversely, if a homogeneous $x$ annihilates $L$ only under the top functional but some $xy\ne0$, choose a complementary $z$ with $xyz\ne0$; then $yz\in L$, contradicting top orthogonality. This proves equality in every degree.

Set $K=\operatorname{Ann}(L)$. Since $L^2=0$, one has $L\subset K$. The top pairing descends to a perfect pairing on $K/L$, because $K=L^\perp$ and $K^\perp=L$. Its dimensions are

$$
\dim(K/L)^p=b_p-m_{N-p}-m_p=h_p.
$$

Thus $K/L$ has exactly the formal RC profile as an actual graded exterior module. Its multiplication by $E$ is well-defined because both $K$ and $L$ are ideals. In particular its support width already implies $\mathfrak m^q(K/L)=0$, where $\mathfrak m=E^{>0}$.

This is stronger than merely realizing the scalar quotient Hilbert polynomial: the boundary ideal is square-zero, the cycle ideal is its actual annihilator, and their quotient has the prescribed duality and exterior action.

## Compatible linear differential with these exact ideals

Write $B(x,y)=[x\wedge y]_{\mathrm{top}}$ and let $D=E/K$. The pairing between $L$ and $D$ is perfect. Its graded dimensions satisfy

$$
\dim D^p=m_{N-p}=r_p=m_{p+q}=\dim L^{p+q}.
$$

The complementary source degree for a degree-$q$ adjoint pair is $p^*=N-q-p$. The integer $N-q$ is odd, so there is no fixed degree $p=p^*$. Since $\dim D^p=\dim D^{p^*}$, choose a perfect ordinary symmetric bilinear pairing

$$
\beta:D\times D\longrightarrow\mathbb C
$$

of total degree $N-q$: choose an arbitrary perfect pairing for each pair $p<p^*$ and define its reverse by symmetry. No middle symmetric-versus-alternating obstruction arises because there is no fixed pair.

For $u\in E^p$, define $du\in L^{p+q}$ uniquely by

$$
B(du,v)=\beta(\bar u,\bar v)
\quad\text{for every }v\in E^{N-p-q}.
\tag{2}
$$

The right side descends through $K$ in both arguments, and the pairing of $L^{p+q}$ with $D^{N-p-q}$ is perfect, so the definition is valid. Nondegeneracy of $\beta$ gives $\ker d=K$ and $\operatorname{im}d=L$. Since $L\subset K$, one has $d^2=0$.

Finally $N$ is even, so for homogeneous $u\in E^p$,

$$
(-1)^p B(u,dv)
=(-1)^{p+p(N-p)}B(dv,u)
=B(dv,u)
=\beta(\bar v,\bar u)
=B(du,v).
$$

This verifies the exact adjoint law of odd principal multiplication on the fixed top pairing. The homology vector space of this $d$ is the already constructed $K/L$. Its exterior-module structure follows from the two ideals; the linear differential itself is not asserted to be an exterior-module morphism.

## Missing principal identity

The previous theorem proves that for $N\ge q+3$ the Hilbert function forces one degree-$q$ generator and exactly $q$ extra degree-$(q+1)$ generators in every monomial ideal realizing it. Thus this lex ideal is nonprincipal.

Suppose a degree-$q$ map $d$ on $E$ satisfied

$$
dM_v+M_vd=0\qquad(v\in V).
\tag{3}
$$

For a product $x=v_1\cdots v_p$, induction gives

$$
dx=(-1)^p x\,d(1)=d(1)x,
$$

since $q$ is odd. Such a map must therefore be $M_{d(1)}$, and its image must be the principal ideal $(d(1))$. The differential in (2), having nonprincipal image $L$, cannot satisfy (3) when $N\ge q+3$.

The theorem consequently rules out an obstruction to the formal RC profile based solely on the simultaneous data realized here: an actual exterior square-zero boundary ideal, its annihilator cycle ideal, their self-dual module quotient, the indicated Hilbert functions, and a compatible degree-$q$ linear differential. It does not show that these conditions force RC for arbitrary such objects, and does not rule out restrictions that additionally retain (3), principality, or actual shared form coefficients.

The unresolved step remains an ordinary principal lifting or another uniform argument that uses those missing identities. No generic counterexample, new concentration range, or completion of the main conjecture is claimed.
