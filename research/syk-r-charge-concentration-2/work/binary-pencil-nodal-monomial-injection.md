# Binary-pencil injection for every nodal monomial

Date: 2026-10-23. Author: Lacia research team.

Status: a proved generic ambient injection theorem for all nodal binary monomials, with arbitrary support and positive multiplicities; not independently reviewed. It contains the earlier [three-node theorem](binary-pencil-three-node-injection.md) and does not establish the assertion for arbitrary binary forms or a new RC range.

The unit [entry](../ENTRY.md) was reread in full. The proof is uniform in every parameter. It uses a balanced degeneration, Lefschetz strings, and a general binomial determinant argument; no finite parameter instance, numerical multiplication rank, or enumeration was used.

The subsequent [all-form theorem](binary-pencil-all-form-injection.md) proves the full binary assertion for every distinct-node configuration, closing the moving-root and derivative gaps recorded below. Its [principal extension](binary-pencil-principal-injection.md) also retains the actual boundary on one coefficient open for each fixed eligible pencil. The nodal proof here remains an independent restricted argument.

## Statement

Let

\[
R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad
L=\sum_i z_i,
\qquad
M=\sum_i\lambda_i z_i,
\]

with each variable of degree one.

**Theorem.** For each \(\ell\ge1\), there is a nonempty Zariski-open set of pairwise distinct configurations \((\lambda_1,\ldots,\lambda_\ell)\) with the following simultaneous property. Whenever \(j,s\ge0\) satisfy

\[
2j+s\le\ell-1,
\tag{1}
\]

and \((m_1,\ldots,m_\ell)\) is a vector of nonnegative integers with \(\sum_i m_i=s\), multiplication by

\[
F_m=\prod_{i=1}^\ell(M-\lambda_iL)^{m_i}
\tag{2}
\]

is injective from \((R_\ell)_j\) to \((R_\ell)_{j+s}\).

There is no restriction on the number of indices with \(m_i>0\). The positive exponents are essential to the proof. The theorem concerns the individual monomials (2), rather than their arbitrary linear combinations. It does not quantify over arbitrary root locations or assert that every distinct configuration works.

## Binomial pairing

For integers \(d,a\ge0\), consider the symmetric bilinear form on \(\mathbb C[x]/(x^{d+1})\)

\[
\mathcal B_{a,d}(p,q)
=[x^d](1+x)^a p(x)q(x).
\tag{3}
\]

Its moment sequence is

\[
\mu_n=\binom{a}{d-n},
\tag{4}
\]

where a binomial coefficient outside its usual range is zero. Let \(\Delta_r\) be the determinant of its restriction to the monomials \(1,x,\ldots,x^{r-1}\), for \(1\le r\le d+1\).

**Binomial lemma.** If \(a\ge d\), then every \(\Delta_r\ne0\). If \(a=d-1\ge0\), then \(\Delta_1=0\) and every \(\Delta_r\ne0\) for \(2\le r\le d+1\).

To prove it, reverse the columns of the moment matrix. Up to the nonzero sign \((-1)^{r(r-1)/2}\), its determinant becomes

\[
\det\left[\binom{a}{b-i+j}\right]_{0\le i,j<r},
\qquad b=d-r+1.
\tag{5}
\]

Whenever \(0\le b\le a\), this determinant is strictly positive. Indeed, its \((i,j)\) entry counts lattice paths from \((i,0)\) to \((b+j,a)\), using steps \((0,1)\) and \((1,1)\). In the determinant expansion, families with an intersection cancel by swapping the two tails at the first intersection. A family without intersections preserves the order of its endpoints and therefore has positive sign. At least one such family exists: let every path take its diagonal steps at the same chosen \(b\) time levels. The paths then remain parallel and disjoint.

For \(a\ge d\), one has \(0\le b\le a\) for every stated \(r\). For \(a=d-1\), this holds for every \(r\ge2\), whereas \(\Delta_1=\binom{d-1}{d}=0\). This proves the lemma without a parameter-specific rank calculation.

Consequently, when \(a\ge d\), there is a monic orthogonal basis \(p_0,\ldots,p_d\), with \(\deg p_i=i\), and all its diagonal pairings are nonzero. This follows by orthogonalizing each monomial against the preceding degrees; the relevant leading determinants are nonzero.

When \(a=d-1\), start instead with

\[
p_0=1,
\qquad p_1=x-\frac{d-1}{2}.
\tag{6}
\]

Their Gram matrix is

\[
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\tag{7}
\]

because \(\mu_0=0\), \(\mu_1=1\), and \(\mu_2=d-1\). For every \(i\ge2\), orthogonalize a monic degree-\(i\) polynomial against all preceding degrees. The binomial lemma again makes this possible and gives a nonzero diagonal pairing. Thus the only nonscalar block is the invertible block (7), whose two basis elements have degrees zero and one.

## Product pairing

Let

\[
\mathcal A=\mathbb C[X,Y]/(X^{d+1},Y^{e+1}),
\qquad D=d+e,
\qquad G=(1+X)^a(1+Y)^b.
\tag{8}
\]

Assume

\[
a\ge d,
\qquad b\ge e-1,
\qquad a,b\ge0.
\tag{9}
\]

Write \(\mathcal A_{\le q}\) for the subspace of total degree at most \(q\), and let \(\pi_{\ge r}\) retain total degrees at least \(r\).

**Product lemma.** For every \(q\ge0\), the map

\[
\mathcal A_{\le q}\longrightarrow\mathcal A_{\ge D-q-1},
\qquad h\longmapsto\pi_{\ge D-q-1}(Gh)
\tag{10}
\]

is injective.

The pairing

\[
\mathcal B(h,g)=[X^dY^e]Ghg
\tag{11}
\]

is the tensor product of the two forms (3). If \(b\ge e\), take their orthogonal polynomial bases. The products of basis elements are orthogonal with nonzero diagonal pairings. Since each basis element is monic in its own degree, those products of total degree at most \(q\) form a basis of \(\mathcal A_{\le q}\). In particular, the restriction of (11) to this subspace is nondegenerate.

If \(b=e-1\), the second factor has the block (7) and otherwise orthogonal scalar blocks. The product basis still respects the total-degree filtration. A basis element in the degree-zero member of (7) pairs nontrivially with its degree-one partner, increasing total degree by one; a basis element in the degree-one member pairs with its degree-zero partner; every remaining basis element pairs with itself. Different such blocks are orthogonal. Hence (11) has zero left kernel between \(\mathcal A_{\le q}\) and \(\mathcal A_{\le q+1}\).

If the image in (10) were zero, then \(Gh\) would have degree at most \(D-q-2\). Its product with every \(g\in\mathcal A_{\le q+1}\) would have degree at most \(D-1\), contradicting the preceding nondegeneracy unless \(h=0\). This proves (10).

## Boolean carrier

Consider \(k\ge2\) marked Boolean variables, positive integer weights \(m_1,\ldots,m_k\), and the unit

\[
\widetilde F(y)
=\prod_{r=1}^k\left(1+M_v-v_rE\right)^{m_r},
\qquad E=\sum_i y_i,
\qquad M_v=\sum_i v_i y_i.
\tag{12}
\]

Partition the marked indices into sets \(A,B\), with

\[
|A|=\lfloor k/2\rfloor,
\qquad |B|=\lceil k/2\rceil,
\]

and specialize \(v_i=1\) on \(A\), \(v_i=2\) on \(B\). With

\[
X=\sum_{i\in A}y_i,
\qquad Y=\sum_{i\in B}y_i,
\qquad s_A=\sum_{i\in A}m_i,
\qquad s_B=\sum_{i\in B}m_i,
\]

one gets the exact factorization

\[
\widetilde F=(1+Y)^{s_A}(1-X)^{s_B}.
\tag{13}
\]

Decompose the Boolean algebra of each group into Lefschetz strings for \(X\) and \(Y\). A pair of primitive components of degrees \(r_A,r_B\) carries the truncated polynomial algebra

\[
\mathbb C[X,Y]/(X^{d+1},Y^{e+1}),
\qquad d=|A|-2r_A,
\qquad e=|B|-2r_B,
\tag{14}
\]

shifted in total degree by \(\rho=r_A+r_B\). Replacing \(X\) by \(-X\) preserves every degree filtration. The multiplier in (13) then has the form (8), with

\[
a=s_B\ge|B|\ge d,
\qquad
b=s_A\ge|A|\ge e-1.
\tag{15}
\]

Positivity of the integer weights gives the first inequality in each chain, and the balanced group sizes give the last one.

These are invariant graded summands for the multiplier and for projection to a range of total degrees. The Lefschetz decomposition can also be chosen orthogonal for the top-degree pairing. In a Boolean algebra on \(N\) variables, if primitive vectors have degrees \(r<r'\), then

\[
[z_1\cdots z_N]L^{N-r-r'}p_rq_{r'}=0,
\]

because \(N-r-r'\ge N-2r'+1\) and \(L^{N-2r'+1}q_{r'}=0\). For equal primitive degree, the pairing \([z_1\cdots z_N]L^{N-2r}p_rq_r\) is nondegenerate. Choosing orthogonal bases for these primitive pairings identifies the string pairings with nonzero scalar multiples of the truncated-polynomial top pairing used in (11).

For a global carrier source of degree at most \(t\), this summand has source degree at most \(q=t-\rho\). Its total available degree is \(D=d+e=k-2\rho\). The global output cutoff becomes

\[
k-t-1-\rho=D-q-1.
\tag{16}
\]

The product lemma applies to every summand meeting the source. It proves, at this balanced specialization, the uniform carrier injection

\[
\boxed{\quad
(R_k)_{\le t}\longrightarrow(R_k)_{\ge k-t-1},
\qquad H\longmapsto\pi_{\ge k-t-1}(\widetilde F H)
\quad}
\tag{17}
\]

for every \(t\ge0\). No middle carrier degree is omitted.

## Ambient reduction

Fix a nonempty support \(I\) of (2), put \(k=|I|\), and relabel its nodes as \(u_1,\ldots,u_k\). Thus \(s=\sum_{i\in I}m_i\ge k\). Specialize every unmarked parameter to \(T\), with \(T\ne u_i\).

The unmarked Boolean algebra has \(n=\ell-k\) variables. Its Lefschetz decomposition for their sum \(x\) has summands

\[
P_r\otimes\mathbb C[x]/(x^{n-2r+1}),
\tag{18}
\]

where \(P_r\) lies in degree \(r\). On a summand meeting ambient source degree \(j\), put \(t=j-r\ge0\) and \(d=n-2r\). Condition (1) implies

\[
d\ge d_0:=2t+s+1-k\ge t.
\tag{19}
\]

The multiplier on this summand is

\[
F(x,z)=
\prod_{r=1}^k
\left((T-u_r)x+\sum_{i=1}^k(u_i-u_r)z_i\right)^{m_r}.
\tag{20}
\]

It suffices to work modulo \(x^{d_0+1}\): projection from the longer string is injective in source degree \(t\). Set

\[
c=\prod_r(T-u_r)^{m_r}\ne0,
\qquad v_i=\frac1{T-u_i},
\qquad z_i=v_i y_i.
\tag{21}
\]

These are invertible changes of the marked variables. The coefficient identity

\[
\frac{u_i-u_r}{T-u_r}v_i=v_i-v_r
\tag{22}
\]

shows that

\[
F(x,y)=cx^s\widetilde F(y/x),
\tag{23}
\]

with \(\widetilde F\) from (12). Every homogeneous source element of degree \(t\) is uniquely of the form \(x^tH(y/x)\), where \(H\in(R_k)_{\le t}\). Formula (23) is a polynomial identity after expansion; no inversion of the nilpotent variable \(x\) is used.

In the product, a marked term of degree \(a\) has \(x\)-degree \(t+s-a\). It survives modulo \(x^{d_0+1}\) exactly when

\[
a\ge t+s-d_0=k-t-1.
\tag{24}
\]

All exponents here are nonnegative because \(a\le k\le s\). Consequently, a kernel of the ambient multiplication map is exactly a kernel of the carrier map (17).

For \(k\ge2\), choose the balanced specialization \(v_A=1,v_B=2\) used above; for example, \(T=0\) gives marked nodes \(u_A=-1,u_B=-1/2\), distinct from the unmarked node. Equation (17) proves injection on every summand (18), hence on the whole source.

For \(k=1\), the normalized unit in (12) is \(1\). In this case \(d_0=2t+s\ge t+s\), so the leading term \(cx^s\) already gives injection on every string. The case \(s=0\) is the identity map.

## Generic conclusion

For each fixed \(j,s,(m_i)\), the multiplication matrix (2) has polynomial entries in the \(\lambda_i\). The three-valued specialization constructed above has full column rank. Therefore the full-column-rank locus is a nonempty Zariski-open subset of \(\mathbb C^\ell\), and it intersects the open set of pairwise distinct configurations.

For fixed \(\ell\), there are only finitely many pairs \(j,s\) satisfying (1), and finitely many nonnegative multiplicity vectors with total \(s\). Intersect their nonempty open loci with the distinct-configuration locus. The intersection is nonempty because \(\mathbb C^\ell\) is irreducible. This proves the simultaneous theorem.

## Exterior transfer

Let $V$ have dimension $2N$ and choose a diagonal pencil

\[
\omega_0=\sum_{i=1}^N e_if_i,
\qquad
\omega_1=\sum_{i=1}^N\lambda_i e_if_i.
\]

There is one nonempty open of distinct parameter configurations for which every nonnegative multiplicity vector $m=(m_1,\ldots,m_N)$, with $s=\sum_i m_i$, gives injection

\[
\boxed{\qquad
\prod_{i=1}^N(\omega_1-\lambda_i\omega_0)^{m_i}:
\Lambda^pV\longrightarrow\Lambda^{p+2s}V
\quad\text{whenever }p+s\le N-1.
\qquad}
\tag{25}
\]

The sector argument requires care because a nodal root can belong to a removed pair. Fix the set $S$ of singly occupied pairs and which of $e_i,f_i$ occurs at each such index. Write $d=|S|$ and $J=\{1,\ldots,N\}\setminus S$. The remaining paired variables form $R_{N-d}$, with source degree $j=(p-d)/2$ whenever that degree is a nonnegative integer. The multiplier preserves this sector, and the numerical condition becomes

\[
2j+s\le (N-d)-1
\quad\Longleftrightarrow\quad p+s\le N-1.
\]

If a root index $i$ lies in $S$, its parameter $\lambda_i$ is an external root for the active Boolean pencil. To produce a full-rank specialization for this sector, suppose first that at least one root index remains in $J$. Specialize every external root parameter to one retained root parameter. This adds the external multiplicities to that retained root. The balanced specialization already proved above then supplies an injective active Boolean map of the same total degree $s$.

If no root index remains in $J$, specialize all active parameters to a common value $T$ and all root parameters to a different value $U$. The active multiplier becomes the nonzero scalar $(T-U)^s$ times the $s$th power of the active Boolean Lefschetz form. It is injective because $2j+s\le N-d-1$. The empty product is the identity.

For each sector and multiplicity vector, the full-rank condition is therefore a nonempty polynomial open in the global parameters. For fixed $N$, only finitely many $p,s,m$ satisfy the displayed range, and there are finitely many sectors. Their intersection with the distinct-configuration locus is nonempty. This proves (25) with the stated simultaneous quantifiers.

Thus every product of the singular members of one generic diagonal symplectic pencil has the indicated ambient injection. Their arbitrary linear combinations, and the principal cycle and boundary conditions needed for RC, remain outside this conclusion.

## Moving-root condition

The proof resolves the carrier obstruction for every nodal support size. The remaining ambient binary-pencil problem allows roots that move independently of the nodes. The finite intersection in the proof cannot supply that quantifier.

A concrete next lemma is isolated by deleting one Boolean variable at the exact boundary $\ell=2j+s+1$. On $R'=R_{\ell-1}$, put

\[
F=f(L',M'),\qquad
G=(\partial_Xf+\lambda_\ell\partial_Yf)(L',M'),\qquad
K_j=\ker\bigl(F:(R')_j\to(R')_{j+s}\bigr).
\]

The map defining $K_j$ is square. The remaining derivative map is

\[
\boxed{\qquad
K_j\xrightarrow{\ G\ }
(R')_{j+s-1}/F(R')_{j-1}.
\qquad}
\tag{26}
\]

For an induction on source degree, the missing lemma is that (26) is injective on one generic node configuration open, simultaneously for every nonzero binary form $f$ of degree $s$. Indeed, the exact one-node sequence in [the quadratic note](binary-pencil-quadratic-injection.md) has the lower-source kernel as its other term; the induction hypothesis removes that term, and (26) then removes the remaining ambient kernel. Source degree zero is already covered by binary interpolation. The assertion for (26) with freely moving roots is not proved here, and the nodal theorem is not used to assume it.
