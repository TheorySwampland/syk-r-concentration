# Determinant-ray multiplicity and a one-ray homology target

Date: 2026-10-28. Status: the chain-multiplicity asymptotic, eventual negative Euler sign, and exact one-ray detection theorem below are proved. They apply to complete, potentially highly superposed Schur channels. No middle-homology vanishing or nonvanishing is decided, and RC remains unresolved. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full on resumption from `28623f0`. The accepted [first-row and four-term theorem](matching-specht-isolation.md) is used as setup, without rechecking its proof. No finite $(q,N)$ enumeration or numerical rank calculation is used.

## A full determinant ray

Fix odd $q\ge5$ and put

$$
N=3q+3,\qquad r=2q+2,\qquad
g=\gcd(N,q),\qquad d=\frac Ng,\qquad c=\frac qg.
$$

Choose $m_0\ge0$ and a partition $\nu_0$ of $qm_0+r$ with at most $N$ parts. Define

$$
\nu_k=\nu_0+ck(1^N),\qquad
m_k=m_0+dk,\qquad\lambda_k=\nu_k'.
\tag{1}
$$

The restriction $\tau=\mathbb S_{\nu_0}\mathbb C^N|_{\mathrm{SL}_N}$ is a fixed irreducible representation along this ray. Let $r_t=r-qt$ for $t=-1,0,1,2$, and define the actual chain multiplicities

$$
\begin{aligned}
a_t(k)
&=[s_{\lambda_k}]\,e_{m_k+t}[h_q]h_{r_t}\\
&=\dim\operatorname{Hom}_{\mathrm{GL}_N}
\left(\mathbb S_{\nu_k}\mathbb C^N,
\operatorname{Sym}^{m_k+t}(\Lambda^q\mathbb C^N)
\otimes\Lambda^{r_t}\mathbb C^N\right).
\end{aligned}
\tag{2}
$$

Negative coefficient degrees give zero. The equality is the established total sign twist for odd $q$. Thus (2) retains all coefficient representations and multiplicities; it is not a coefficient-Cartan approximation.

Write

$$
\Delta=\binom Nq-(N^2-1).
$$

**Theorem.** There is a constant $\kappa_q>0$, independent of the seed $\nu_0,m_0$ and of $t$, such that

$$
\boxed{
a_t(k)=\kappa_q\,\dim\tau\,\binom N{r_t}\,k^{\Delta-1}
+O(k^{\Delta-2})
\qquad(k\longrightarrow\infty).}
\tag{3}
$$

In particular every one of the four actual chain channels occurs for all sufficiently large $k$. Nevertheless their four-term Euler coefficient

$$
\chi_k=a_0(k)-a_{-1}(k)-a_1(k)+a_2(k)
\tag{4}
$$

is strictly negative for every sufficiently large $k$. The stronger middle-versus-neighbor isolation test also fails eventually; in fact $a_1(k)>a_0(k)$ eventually.

The proof requires both the actual generic stabilizer and the precise grading period. These points are established next, rather than inferred from ungraded genericity alone.

## Projective generic stabilizer

Put $V=\mathbb C^N$ and $A=\Lambda^qV$. The following elementary estimate avoids a case-by-case stabilizer classification.

**Lemma.** For every nonscalar $u\in\mathrm{GL}(V)$, every eigenspace of its action on $A$ has codimension at least

$$
B=\binom{N-2}{q-1}.
\tag{5}
$$

If the semisimple part of $u$ is nonscalar, choose two eigenvectors $e_i,e_j$ with distinct eigenvalues. Pair the wedge basis vectors indexed by $I\cup\{i\}$ and $I\cup\{j\}$, where $I$ ranges over the $(q-1)$-subsets avoiding $i,j$. The two eigenvalues in each pair differ. Hence any one eigenspace misses at least one vector from each of the $B$ disjoint pairs. Passing from the semisimple part to $u$ cannot enlarge an eigenspace.

If the semisimple part is scalar, divide out that scalar and consider a nontrivial unipotent element. In Jordan coordinates it degenerates by diagonal conjugation to a transvection: retain one nonzero Jordan arrow with weight zero and give every other arrow positive weight. The induced rank on $\Lambda^qV$ cannot increase in that limit. A transvection $e_j\mapsto e_j+e_i$ has rank $B$ for $\Lambda^q(u)-1$, since it sends the wedge monomials containing $j$ and not $i$ to distinct wedge monomials containing $i$ and not $j$. Thus its fixed-space codimension is $B$, proving the lemma in this case as well.

At $N=3q+3$, $q\ge5$, one has

$$
B\ge\binom{N-2}{4}>N^2-1.
\tag{6}
$$

The first inequality is binomial monotonicity, because $4\le q-1\le(N-2)/2$. For completeness, multiplying the second difference by $24$ and setting $x=N-18\ge0$ gives

$$
24\left(\binom{N-2}{4}-(N^2-1)\right)
=x^4+58x^3+1235x^2+11258x+35928>0.
$$

Consider the incidence of nonidentity elements of $\mathrm{PGL}(V)$ and their fixed projective lines in $\mathbb P(A)$. For a fixed element, those lines are the union of its projectivized eigenspaces and have dimension at most $\dim\mathbb P(A)-B$. The whole incidence therefore has dimension at most

$$
(N^2-1)+\dim\mathbb P(A)-B
<\dim\mathbb P(A).
$$

Its constructible image has proper closure. Consequently the generic projective stabilizer is trivial in $\mathrm{PGL}(V)$. The same conclusion holds on $\mathbb P(A^*)$ by duality. The generic stabilizer on $A^*$ for $G=\mathrm{SL}(V)$ is therefore exactly the central kernel

$$
H=\mu_g,\qquad g=\gcd(N,q).
\tag{7}
$$

We also need closed generic affine orbits. This is the one imported stabilizer input: [Garibaldi–Guralnick, Corollary 4.4](https://arxiv.org/pdf/2105.09486v3#page=15) states that an irreducible representation of a simple group either has an open orbit or has a dense open set of closed orbits. Here $\dim A>\dim G$, so an open orbit is impossible. Applying the corollary to the effective quotient by (7) supplies closed generic $G$-orbits. No further stabilizer-classification table is needed.

## Exact invariant grading period

Use $S=\operatorname{Sym}(A)$ as the coordinate ring of $A^*$, and set $R=S^G$. Its Krull dimension is

$$
\dim R=\dim A-\dim G=\Delta.
\tag{8}
$$

The center $\mu_N$ acts on $S_j$ by $\zeta^{qj}$. Thus

$$
R_j\ne0\quad\Longrightarrow\quad d\mid j,
\qquad d=N/g.
\tag{9}
$$

The greatest common divisor of the nonzero positive invariant degrees is exactly $d$, not merely a multiple of $d$.

To prove this, denote that greatest common divisor by $e$. We already have $d\mid e$. If $\alpha^e=1$, then scaling a point of $A^*$ by $\alpha$ preserves every invariant polynomial. Choose a generic point $a$ whose orbit and the finitely many orbits of $\alpha a$ are closed, with trivial projective stabilizer modulo the center. Invariant functions separate distinct closed orbits for a reductive group, so there is $u\in G$ satisfying $ua=\alpha a$. This separation statement follows, for example, by separating two disjoint closed orbits with a regular function and applying the Reynolds operator.

Projective generic freeness makes $u$ scalar, say $u=\zeta I$ with $\zeta^N=1$. Its action on $A^*$ is $\zeta^{-q}$, so $\alpha\in\mu_d$. Hence $\mu_e\subseteq\mu_d$, giving $e\mid d$. Together with (9), this proves

$$
\boxed{\gcd\{j>0:R_j\ne0\}=d.}
\tag{10}
$$

Regrade the invariant ring by $\widetilde R_k=R_{dk}$. It is a finitely generated graded domain with degree gcd one.

## Rank of the actual covariant module

For $t=-1,0,1,2$, form the graded covariant module

$$
\mathcal A_t=
\operatorname{Hom}_G
\left(\tau,S\otimes\Lambda^{r_t}V\right)
=\left(S\otimes\Lambda^{r_t}V\otimes\tau^*\right)^G.
\tag{11}
$$

It is finite over $R$. One way to see the module assertion from invariant finite generation is to apply it to $S\otimes\operatorname{Sym}(\Lambda^{r_t}V\otimes\tau^*)$ and take the component of auxiliary symmetric degree one. The coefficient ring in auxiliary degree zero is $R$, and only finitely many degree-one algebra generators can contribute.

The center calculation shows that the only nonzero coefficient degrees in (11) satisfy

$$
j\equiv m_0+t\pmod d.
\tag{12}
$$

Regrade this congruence class by $j=m_0+t+dk$. Since a polynomial $\mathrm{GL}_N$ representation of fixed total degree and fixed $\mathrm{SL}_N$ type has a unique determinant twist, its degree-$k$ dimension is exactly $a_t(k)$ in (2).

Let $K=\operatorname{Frac}R$. This is the rational invariant field: writing an invariant rational function as a reduced fraction in the factorial ring $S$ makes its numerator and denominator semi-invariants, and $\mathrm{SL}_N$ has no nontrivial characters. The geometric generic fiber of the quotient is the closed homogeneous orbit $G/H$, with $H$ from (7). After extension to an algebraic closure of $K$, regular equivariant maps from this orbit to a representation $E$ are determined by an element of $E^H$. Applying this to

$$
E=\Lambda^{r_t}V\otimes\tau^*
$$

gives

$$
\operatorname{rank}_R\mathcal A_t
=\dim(\Lambda^{r_t}V\otimes\tau^*)^H.
\tag{13}
$$

There is no hidden nontrivial action of $H$ here. Its central character on the displayed tensor product has exponent

$$
r_t-|\nu_0|=-q(m_0+t),
$$

which is divisible by $g$. Therefore $H$ acts trivially on the entire tensor product, and

$$
\boxed{
\operatorname{rank}_R\mathcal A_t
=\binom N{r_t}\dim\tau.}
\tag{14}
$$

The rank computation concerns the full chain covariant module, not the cohomology of its differential. It therefore does not assume RC or any claimed generic block rank.

## Uniform leading Hilbert coefficient

We record why the exact period (10) is enough to obtain pointwise asymptotics along the ray, rather than only an average over several residue classes.

For a finitely generated graded domain $B$ of dimension $\Delta$ with degree gcd one, Hilbert–Serre gives a rational Hilbert series with poles at roots of unity. At every root of unity $\xi\ne1$, choose a nonzero homogeneous $f\in B$ with $\xi^{\deg f}\ne1$; such an $f$ exists by the gcd condition. The exact multiplication sequence gives

$$
(1-z^{\deg f})H_B(z)=H_{B/(f)}(z).
$$

The ring on the right has dimension $\Delta-1$. Since the factor on the left is nonzero at $\xi$, the pole there has order at most $\Delta-1$. Only $z=1$ has a pole of order $\Delta$. Consequently

$$
\dim B_k=\kappa_B k^{\Delta-1}+O(k^{\Delta-2}),
\qquad\kappa_B>0.
\tag{15}
$$

If $M$ is a finite graded $B$-module of rank $a$, choose homogeneous elements forming a basis over $\operatorname{Frac}B$. They give an injection of a direct sum of $a$ shifted copies of $B$ into $M$, with torsion cokernel of dimension at most $\Delta-1$. Shifts do not change the leading coefficient in (15), so

$$
\dim M_k=a\kappa_B k^{\Delta-1}+O(k^{\Delta-2}).
\tag{16}
$$

Apply this to $B=\widetilde R$ and the regraded modules (11). Equations (14)–(16) prove (3), with the common constant $\kappa_q=\kappa_{\widetilde R}$.

## The Euler sign is eventually negative

Set

$$
b=\binom N{q+1},\qquad
c_1=\binom N{q+2},\qquad
d_2=\binom N2.
$$

The leading coefficient of (4), divided by the positive factor $\kappa_q\dim\tau$, is

$$
E_q=b-N-c_1+d_2
=-\frac q{q+2}\binom N{q+1}
+\frac{N(N-3)}2.
\tag{17}
$$

This is strictly negative. Indeed $\binom N{q+1}\ge\binom N3$ and $q/(q+2)\ge3/5$, while

$$
\frac35\binom N3-\frac{N(N-3)}2
=\frac N{10}\bigl((N-4)^2+1\bigr)>0.
$$

Therefore

$$
\boxed{
\chi_k=\kappa_q\dim\tau\,E_q\,k^{\Delta-1}
+O(k^{\Delta-2})<0
\quad\text{for every sufficiently large }k.}
\tag{18}
$$

The individual chain ratio is also explicit:

$$
\boxed{
\frac{a_1(k)}{a_0(k)}
\longrightarrow
\frac{\binom N{q+2}}{\binom N{q+1}}
=\frac{2q+2}{q+2}>1.}
\tag{19}
$$

Thus the sufficient isolation inequality $a_0>a_{-1}+a_1$ fails eventually on every fixed determinant ray. Even the weaker comparison $a_0>a_1$ eventually fails.

The exact multiplicity identity remains

$$
h_{m_k,\lambda_k}
=\chi_k+b_1(k)-b_2(k),
\tag{20}
$$

where $b_1$ is the adjacent central homology and $b_2$ is the top homology. A negative $\chi_k$ does not force the middle homology to vanish: the positive contribution $b_1$ can be larger. Even after a separate argument removes $b_2$ eventually, (18) is compatible both with zero middle homology and with a genuine first-wall defect. It rules out eventual, or infinitely often, positivity of this Euler coefficient on a fixed ray; it does not decide the actual differential.

## An explicit superposed chain family

For example take $m_0=0$ and $\nu_0=(1^r)$. Then

$$
m_k=dk,\qquad
\lambda_k=(N^{ck},r).
\tag{21}
$$

For all sufficiently large $k$, this family has

$$
\lambda_{k,1}=N,\qquad
\tau_q(\lambda_k)=c(N-q)k+q+2\ge7q+2,
$$

$$
\ell(\lambda_k)=ck+1\le dk-q-1=m_k-q-1,
\qquad m_k\ge6q.
\tag{22}
$$

Unlike merely listing an admissible shape, (3) proves that all four chain terms contain this Schur channel for every sufficiently large $k$. The coefficients in that statement are actual plethysm multiplicities. At the same time, (18)–(19) prove that its eventual Euler and dimension-isolation tests cannot yield the desired nonvanishing.

The result therefore moves the remaining problem beyond admissibility and beyond monomial-highest constructions: even complete superposed determinant-ray channels can occur abundantly in every chain term while the counting test has the opposite sign. A positive Euler isolation would need exceptional coefficient degrees or a family whose underlying $\mathrm{SL}_N$ type also varies. Actual differential analysis can still use one fixed ray, as the following theorem shows.

## One determinant-hook ray detects every first-wall defect

Return now to the original coefficient ring

$$
S^-=\operatorname{Sym}((\Lambda^qV)^*),\qquad
R^-=(S^-)^G,
\qquad M=\mathcal H^{q+1}.
$$

The dual coefficient representation has the same invariant Hilbert series: applying the outer automorphism $u\mapsto u^{-T}$ of $\mathrm{SL}_N$ identifies the two invariant constructions after choosing a basis. Thus $R^-$ has the same period $d$, dimension $\Delta$, and leading coefficient $\kappa_q$ after regrading.

Let

$$
h=\operatorname{rank}_{S^-}M
=h_{N,q}^{q+1,\mathrm{gen}}.
$$

The accepted [first-wall torsionfreeness](universal-complex.md#first-wall-and-representation-persistence) gives

$$
M\ne0\quad\Longleftrightarrow\quad h>0.
\tag{23}
$$

Consider only the natural-representation covariants

$$
\mathcal B=\operatorname{Hom}_G(V,M).
$$

The same generic-orbit descent used in (13) applies to any finite equivariant module: restrict to its generic locally free locus and the generic orbit $G/H$. Here the rank-$h$ cohomology fiber carries the character $\zeta^{q+1}=\zeta$ of $H=\mu_g$, because the coefficient action of $H$ is trivial and the physical exterior degree is $q+1$. The natural module $V$ carries the same character. Therefore

$$
\boxed{\operatorname{rank}_{R^-}\mathcal B=Nh.}
\tag{24}
$$

All nonzero coefficient degrees of $\mathcal B$ satisfy

$$
m\equiv1\pmod d.
$$

Indeed the scalar center acts on the original coefficient-degree-$m$, physical-degree-$(q+1)$ space with weight $q+1-qm$, which must agree with the natural representation modulo $N$. At $m=1+dk$, the unique compatible $\mathrm{GL}_N$ representation is

$$
\det^{-ck}V.
$$

Taking its dual and multiplying by the determinant, as in the actual matching dictionary, gives

$$
\nu_k=((ck+1)^{N-1},ck),\qquad
\boxed{\lambda_k=(N^{ck},N-1),\qquad m_k=1+dk.}
\tag{25}
$$

Consequently the degree-$k$ dimension of the regraded module $\mathcal B$ is exactly the actual homology multiplicity $h_{m_k,\lambda_k}$. Equations (16) and (24) prove

$$
\boxed{
h_{1+dk,(N^{ck},N-1)}
=\kappa_qNh\,k^{\Delta-1}+O(k^{\Delta-2}).}
\tag{26}
$$

This is a homology statement, not merely the chain occurrence proved in (3). In particular,

$$
\boxed{
\mathcal H^{q+1}\ne0
\quad\Longleftrightarrow\quad
h_{1+dk,(N^{ck},N-1)}>0
\text{ for every sufficiently large }k.}
\tag{27}
$$

Equivalently, a first-wall defect exists if and only if at least one member of this fixed hook ray has nonzero homology. The forward implication is (26); the reverse implication uses the exact matching dictionary and (23). Thus proving all multiplicities on this one ray zero would settle the first-wall group for the chosen $q$. It would not by itself settle all other dimensions required by RC.

The corresponding generic-rank formula is

$$
\boxed{
h_{N,q}^{q+1,\mathrm{gen}}
=\frac1N\lim_{k\to\infty}
\frac{h_{1+dk,(N^{ck},N-1)}}{\dim R^-_{dk}}.}
\tag{28}
$$

Every sufficiently large member of (25) satisfies the currently proved width, tail, row-count, and coefficient-degree restrictions. Explicitly,

$$
\lambda_{k,1}=N,\qquad
\tau_q(\lambda_k)=ck(N-q)+2q+2,
\qquad
\ell(\lambda_k)=ck+1.
$$

The strict gap $d-c=(N-q)/g>0$ makes $\ell(\lambda_k)\le m_k-q-1$ for all sufficiently large $k$, and the remaining lower bounds grow in the required direction.

The chain Euler coefficient on this same ray is nevertheless eventually negative by (18), with fixed positive-side $\mathrm{SL}_N$ type $V^*$. Thus the one-ray reduction does not make the dimension-isolation test valid. It identifies one explicit family on which the actual middle differential or homology must be understood. No member of that family is proved nonzero here.
