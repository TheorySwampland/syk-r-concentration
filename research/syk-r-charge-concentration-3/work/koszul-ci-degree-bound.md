# The remaining degree bound after the bilinear complete intersection

Date: 2026-10-28. Status: the relative duality formula, annihilator identity, and critical-degree reductions below are proved. They use the actual bilinear complete intersection and retain every additional Koszul relation. The requested critical saturation equality is still open. No finite n enumeration or numerical rank calculation is used.

The unit [entry](../ENTRY.md) was reread in full. The complete-intersection theorem in [koszul-bilinear-ci.md](koszul-bilinear-ci.md) is accepted input. The ordinary symmetric-algebra identification and inverse-chart support restriction are reused from [koszul-quadratic-saturation.md](koszul-quadratic-saturation.md). No sliding-depth assumption or full linear-type conclusion is inserted.

## Actual quotient and degree

Let $n\ge2$, put $m=n+1$, and write

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
B=\mathbb C[T_0,\ldots,T_n],\qquad
S=R\otimes B,
\qquad\deg a_i=(1,0),\quad\deg T_i=(0,1).
$$

Let $b_i=\sum_{r+s=i}a_ra_s$, and retain the actual ideals

$$
\mathcal L=(L_1,\ldots,L_n),\qquad
L_k=\sum_{i=0}^k(3i-2k)a_{k-i}T_i,
$$

$$
\mathcal J=\mathcal L+(V_{ij}),\qquad
V_{ij}=b_iT_j-b_jT_i.
$$

Put

$$
C=S/\mathcal L,\qquad Q=\mathcal J/\mathcal L\subset C,
\qquad M=C/Q=S/\mathcal J.
\tag{1}
$$

The source ideal is $\mathfrak m=(a_0,\ldots,a_n)$. The desired ordinary-homology assertion is precisely

$$
\boxed{H^0_{\mathfrak m}(M)_{(n-2,2)}=0.}
\tag{2}
$$

Here the internal degree is $(n-2)+2\cdot2=n+2$. The T-degree-two strand has unrestricted ordinary Koszul boundaries.

## Relative duality for the one-short complete intersection

For a bigraded module X, write $X_c=X_{(c,*)}$ as a graded B-module. The accepted theorem says that the n bilinear forms constitute a regular sequence. Their Koszul resolution has terms

$$
F_i=S(-i,-i)^{\binom ni}\qquad(0\le i\le n).
$$

**Proposition.** For $j\ge1$ there is a graded B-module isomorphism

$$
\boxed{
H^j_{\mathfrak m}(C)_c
\cong
\operatorname{Ext}_B^{j-1}(C_{-c-1},B(-n)).}
\tag{3}
$$

Also $H^0_{\mathfrak m}(C)=0$ and

$$
\boxed{H^j_{\mathfrak m}(C)_c=0\qquad(c>-j).}
\tag{4}
$$

**Proof.** The Čech complex of each free term has only its source-local-cohomology row in degree m. In source degree c,

$$
H^m_{\mathfrak m}(F_i)_c
\cong R_{i-m-c}^*\otimes B(-i)^{\binom ni}.
$$

This is the B-dual, with target $B(-n)$, of the source-degree $-c-1$ strand of $F_{n-i}$. The Koszul self-duality signs identify the differentials. Since $m=n+1$, total local-cohomology degree j corresponds to dual cohomological degree $j-1$, proving (3).

There is no Koszul term with index m, so source-local-cohomology degree zero vanishes. The term that can contribute to degree j has index $i=m-j$ and is zero unless $c\le i-m=-j$. This proves (4). $\square$

In particular all local cohomology of C vanishes in nonnegative source degrees. From $0\to Q\to C\to M\to0$ one therefore obtains

$$
\boxed{
H^0_{\mathfrak m}(M)_{(c,2)}
\cong H^1_{\mathfrak m}(Q_{(*,2)})_c
\qquad(c\ge0).}
\tag{5}
$$

Thus the complete intersection reduces (2) to the actual degree bound

$$
H^1_{\mathfrak m}(Q_{(*,2)})_{n-2}=0.
\tag{6}
$$

For example, a bound $\operatorname{reg}_R Q_{(*,2)}\le n-2$ would suffice. It is not supplied by (3), because Q is the image of the added Koszul relations, rather than a free Koszul term of the regular bilinear sequence.

## A uniform annihilator of the added relation ideal

Let $\mu(a)$ be the $(n+1)\times n$ matrix of the linear syzygies, so

$$
\mu_{i,k}=(3i-2k)a_{k-i}
\quad(0\le i\le k,\ 1\le k\le n),
\qquad [L_1\ \cdots\ L_n]=[T_0\ \cdots\ T_n]\mu.
$$

The signed maximal minors form a common nonzero scalar times

$$
a_0^{n-2}(b_0,\ldots,b_n).
\tag{7}
$$

Indeed the minor deleting row zero is $n!a_0^n$. Over the fraction field, the signed-minor vector and b span the same one-dimensional kernel of $\mu^{\mathsf t}$; the displayed minor and $b_0=a_0^2$ fix their ratio as $n!a_0^{n-2}$. The equality then holds polynomially for all rows.

The Laplace identities for an $(n+1)\times n$ matrix express $c_iT_j-c_jT_i$, for its signed maximal minors $c_i$, as a combination of the L's with coefficients given by $(n-1)$-minors. Equation (7) therefore gives

$$
\boxed{a_0^{n-2}V_{ij}\in\mathcal L
\quad\text{for all }i,j.}
\tag{8}
$$

Consequently, with $f=a_0^{n-2}$,

$$
\boxed{fQ=0\quad\text{in }C.}
\tag{9}
$$

This identity retains every actual coefficient in the syzygy matrix. It follows from its maximal minors and does not assert that the V's form another regular sequence.

## The exact annihilator quotient containing the target

Equation (9) makes multiplication by f a well-defined graded map $M\to C$, of source degree $n-2$. Its kernel is

$$
E=\frac{(0:_C f)}{Q}.
$$

The image is the ideal $fC\subset C$, which has no source-origin torsion because C has none. Hence

$$
\boxed{
H^0_{\mathfrak m}(M)=H^0_{\mathfrak m}(E),
\qquad
E=\frac{(0:_C a_0^{n-2})}{\mathcal J/\mathcal L}.}
\tag{10}
$$

In particular the critical source degree equals the degree of this explicit annihilator, but that equality alone does not make the quotient in (10) vanish. The stronger colon equality $(0:_C f)=Q$ would remove the entire kernel of multiplication by f; it has not been proved and is not assumed.

## The relative Ext obstruction after adjoining V

There is a precise version of the missing higher-syzygy obligation. Put

$$
E^i=\operatorname{Ext}_C^i(M,C),
$$

with its two gradings. Relative graded local duality and change of rings give a spectral sequence

$$
\boxed{
\operatorname{Ext}_B^p(E^i_{-c-1},B(-n))
\ \Longrightarrow\ H^{1+p-i}_{\mathfrak m}(M)_c.}
\tag{11}
$$

The indexing can be obtained directly from a finite S-free resolution. Its source Čech row is the B-dual of $\operatorname{RHom}_S(M,S(-m,0))$ with source degrees reversed. Since $\mathcal L$ is a regular sequence of n forms of bidegree $(1,1)$,

$$
\operatorname{RHom}_S(M,S(-m,0))
\simeq
\operatorname{RHom}_C(M,C(-1,n))[-n].
$$

The source Čech shift by m leaves the net shift $m-n=1$, giving (11). For $M=C$, (11) reduces exactly to (3), which also fixes the grading conventions.

At source degree $c=n-2$, the C-Ext strands in (11) are the specific negative source degree

$$
E^i_{1-n}.
$$

The only diagonal that can contribute to (2) is therefore

$$
\operatorname{Ext}_B^{i-1}(E^i_{1-n},B(-n))_2.
\tag{12}
$$

The inverse-chart theorem gives $Q_{g_j}=0$ for the actual maximal minors $g_j(T)$ of the target matrix, whose common radical is $(T_0,T_1)$. Hence, for every $i>0$, the B-module $E^i_c$ is supported on $V(T_0,T_1)$. Since B is regular, its Ext groups in degrees below two vanish. Thus the diagonals with $i=1$ and $i=2$ in (12) vanish automatically:

$$
\boxed{
\operatorname{Ext}_B^{i-1}(E^i_{1-n},B(-n))_2=0
\qquad(i=1,2).}
\tag{13}
$$

The $i=0$ term has negative required Ext degree and cannot contribute. Consequently any surviving critical source-origin torsion must come from the higher relative terms

$$
\boxed{
\operatorname{Ext}_B^{i-1}
\!\left(\operatorname{Ext}_C^i(M,C)_{1-n},B(-n)\right)_2,
\qquad i\ge3.}
\tag{14}
$$

This is a bounded obstruction: C is Gorenstein of dimension $m+1$, so its Ext groups above that dimension vanish. Equations (11)--(14) do not replace the added relations by an arbitrary ideal; their C-Ext modules are those of the actual quotient $M=C/(V_{ij})$.

## The remaining degree mechanism

The bilinear complete intersection eliminates its own source-origin torsion and gives the sharp relative grading (3). The actual maximal-minor identity adds the annihilator (9), locating the target inside (10). Relative duality further removes the first two possible C-Ext diagonals by the actual inverse-base support.

What is still needed is a degree bound on the Koszul-relation image in (6), or an exclusion of the higher relative Ext pieces in (14). The complete-intersection property of $\mathcal L$ does not itself give either statement after adjoining V. No general sliding-depth, source-flatness, syzygeticity, or linear-type property is inferred from it, and the critical equality (2) remains unresolved.
