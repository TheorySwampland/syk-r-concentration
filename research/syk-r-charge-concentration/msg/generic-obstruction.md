# Generic obstruction route

Date: 2026-10-06. Lacia read the unit's ENTRY.md, input/README.md, and the fixed conjecture in full before starting this route. The initial derivations were independent of upstream detailed attempts. A later targeted search of the upstream result index showed substantial overlap with its broader annihilator-incidence program; no claim of priority over those notes is made for the elementary incidence exclusion below.

## Outcome

No rigorous counterexample to the exact generic, nonzero-index conjecture was found. Three obstruction mechanisms were separated.

* Pure parity and perfect-pairing symmetry permit the complete conjectural cohomology profile at every admissible pair. A self-dual skew differential forces extra classes only at the allowed odd-dimensional endpoints.
* A generic form has no decomposable cocycle in any degree strictly below the closed window. Thus a product of linear factors cannot provide a generic off-window obstruction.
* Low polynomial degree in the coefficients of the universal form cannot provide an obstruction in exterior degree \(q\). The new elementary theorem proves that every homogeneous coefficient-degree-\(d\) cycle in that degree is a boundary if \(N\geq2q+d\).

The third item is the substantive new route developed here. At the first off-window pair \((N,p)=(3q+1,q)\), any hypothetical generic defect must have a nonboundary polynomial representative of coefficient degree at least \(q+2\). This is a necessary condition, not generic vanishing.

## Exact target

Put \(F=\Lambda^qV\), let \(c_I\) be independent coordinates on \(F\), and let

\[
\mathcal C=\sum_{|I|=q}c_Ie_I
\]

be the universal form. Over the rational coefficient field \(K=\mathbb C(c_I)\), generic cohomology is the cohomology of \(\mathcal C\wedge(-)\). A genuine obstruction must produce a nonzero class over \(K\) at a lower degree

\[
p<\frac{N-q}{2}
\]

in a nonzero-index residue, or equivalently force the failure of the required rank identity there. A nonzero polynomial universal cycle alone is insufficient: it may be a polynomial boundary, or become a boundary over \(K\).

Conversely, a generic rank defect yields a nonzero rational cohomology class. Clearing denominators gives a polynomial cycle still nonzero over \(K\); decomposing by homogeneous coefficient degree leaves at least one homogeneous component nonzero over \(K\). This justifies studying universal polynomial cycles, but gives no useful upper bound on their coefficient degree.

## Parity exclusion

The independent [parity audit](parity-audit.md) gives the complete derivation. The adjoint identity for top-wedge pairing is

\[
\langle d_Cx,y\rangle=(-1)^{\deg x}\langle x,d_Cy\rangle.
\]

A differential is paired with itself only if

\[
2p+q=N.
\]

Since \(q\) is odd, this occurs only for odd \(N\), at \(p=(N-q)/2\). The resulting bilinear form has symmetry \((-1)^p\), and any skew-matrix parity defect therefore lies in the zero-index endpoint residue. At even \(N=2m\), the central cohomology pairing can be alternating, but the required central index is already even:

\[
|\chi|=\binom{2m}{m}
+2\sum_{j\geq1}(-1)^j\binom{2m}{m-jq}.
\]

The audit goes further: for every \((N,q)\), one can build an abstract graded complex with dimensions \(\binom Np\), square-zero degree-\(q\) differential, the same perfect-pairing symmetry and adjoint signs, and all GCW exactness properties. Thus dimension, nilpotence, duality, and parity do not by themselves contradict RC. Realization by multiplication with one exterior form is the additional condition any successful obstruction must exploit.

This is consistent with the parity mechanism in [Lundqvist–Nicklasson, Proposition 2.2 and Corollary 3.2](https://arxiv.org/html/1803.03563v1). Their odd-degree endpoint correction is not an off-window obstruction.

## Decomposable cycle exclusion

For \(1\leq p<(N-q)/2\), consider a decomposable nonzero \(p\)-form \(\alpha\) spanning the volume line of a \(p\)-plane \(U\subseteq V\). The condition

\[
C\wedge\alpha=0
\]

means precisely that \(C\) maps to zero in \(\Lambda^q(V/U)\). Its coefficient-space codimension is therefore \(\binom{N-p}{q}\). The parameter space of \(U\) is the Grassmannian of dimension \(p(N-p)\). Consequently the closed incidence image in the coefficient space has codimension at least

\[
\binom{N-p}{q}-p(N-p).
\tag{1}
\]

The image is closed because the Grassmannian factor is projective. In particular a positive right side in (1) excludes decomposable cycles generically.

This right side is always positive in the stated lower-window range. Put \(n=N-p\), so \(n\geq p+q+1\).

* If \(p=1\), then \(3\leq q\leq n-2\), hence \(\binom nq\geq\binom n2>n=pn\).
* If \(p\geq2\), both \(q\) and \(n-q\) are at least three, while \(p\leq n-4\). Hence

\[
\binom nq-pn
\geq \binom n3-n(n-4)
=\frac{n((n-4)(n-5)+6)}6>0.
\]

This exclusion does not extend automatically from decomposable cycles to arbitrary annihilators. Every off-window generic defect, if it exists, would have to contain nondecomposable representatives.

## Universal coefficient cycle

The independent [linear theorem](../work/linear-universal-cycle.md) proves the following precise statement:

\[
N>p+q,\quad
T:\Lambda^qV\to\Lambda^pV\text{ linear},\quad
C\wedge T(C)=0
\quad\Longrightarrow\quad
T(C)=C\wedge\beta
\]

for a fixed \(\beta\in\Lambda^{p-q}V\). In particular \(T=0\) when \(p<q\). The proof isolates individual monomial coefficients by choosing a disjoint spectator \(q\)-set, and then uses an elementary connectedness argument for the graph of disjoint \(q\)-sets. Its range and all signs were independently checked in [the linear audit](linear-syzygy-audit.md), which also gives counterexamples at the excluded boundary \(N=p+q\).

The combined [polynomial theorem](../work/polynomial-universal-cycle.md) extends the argument:

\[
q\geq3\text{ odd},\quad N\geq2q+d,\quad
T:\Lambda^qV\to\Lambda^qV\text{ homogeneous of degree }d,
\quad C\wedge T(C)=0
\]

imply

\[
T(C)=f(C)C
\]

for a scalar polynomial \(f\) of degree \(d-1\). The proof has three parts.

* A support lemma at general exterior degree \(p\): under \(N\geq p+q+d\), every output monomial of a coefficient monomial \(c_{I_1}\cdots c_{I_d}\) contains at least one whole \(I_a\).
* At \(p=q\), this gives \(T=\sum_I c_If_I(c)e_I\). In a fixed coefficient comparison, equality of coefficients of \(f_I,f_J\) fails to be forced only along edges whose union is the union of a disjoint pair among the residual coefficient factors.
* There are at most \(\binom{d-1}{2}\) such forbidden unions, each deleting at most one incident edge at a given vertex. Any two \(q\)-sets differing by one element have \(\binom{N-q-1}{q}>(d-1)(d-2)\) common disjoint neighbors. Thus deleting the forbidden edges preserves connectedness, so all \(f_I\) agree.

This establishes a degree barrier on possible universal syzygies beyond the obvious \(C^2=0\) relation. It does not give the missing upper bound on a rational representative's denominator degree, and therefore does not prove RC.

## Invariant-theory limit

Away from the self-dual degree the required rank condition is expressed by a family of rectangular minors, not a single invariant determinant. The minors form polynomial covariants with nontrivial target representation. Absence of a scalar invariant in a guessed degree would therefore not by itself prove that all required minors vanish. Any invariant-theoretic obstruction must specify the actual representation carried by the relevant minors, or construct a rational nonboundary universal cycle.

The coefficient-cycle formulation is one concrete way to keep that distinction visible: polynomial identities can be checked globally, their coefficient degree is explicit, and ordinary boundaries can be removed before making any generic claim.

## Remaining direction

The immediate mathematical gap is a bound on the coefficient degree needed to represent a generic nonzero class, or a stronger structural theorem that controls all coefficient degrees. The current proof rules out an expanding finite degree range but leaves arbitrarily high polynomial dependence untreated. The support argument also becomes harder beyond exterior degree \(q\), where an output monomial may contain several coefficient supports and no longer determines a unique diagonal component.

No nonzero-index counterexample, no all-\(N\) proof, and no extension of the accepted RC parameter range is claimed in this message.
