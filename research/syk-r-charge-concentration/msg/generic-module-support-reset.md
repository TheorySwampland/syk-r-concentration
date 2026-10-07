# Universal module support reset

Date: 2026-10-07.

Status: bounded analytic pass. No new RC range or torsion-forcing theorem was obtained. The actual universal module below rules out an overstrong regularity shortcut; its physical degree lies inside the allowed central window.

## Candidate and obstruction

Let \(q\ge3\) be odd, \(V=\mathbb C^N\), \(S=\mathbb C[c_I:|I|=q]\), and \(\mathcal C=\sum_Ic_Ie_I\). Write \(\mathcal H^p\) for the polynomial cohomology of multiplication by \(\mathcal C\), including its actual incoming image. A homogeneous class has degree equal to the coefficient degree of its representative.

The candidate was to combine the accepted vanishing

\[
\mathcal H^p_d=0\quad(0\le d\le N-p-q)
\]

with a short-complex regularity bound, perhaps aided by self-duality or depth, to force generic rank zero. The following actual family excludes a regularity bound depending only on strand length, even when the homology is reflexive. It also excludes the all-position assertion \(\operatorname{reg}_S\mathcal H^p\le N-p-q\).

**Proposition.** For \(N>q\), the module \(\mathcal H^q\) is reflexive. For every odd \(q\ge3\), at \(N=3q-1\) it satisfies

\[
\operatorname{rank}_S\mathcal H^q
\ge \binom{3q-1}{q-1}-1>0,
\qquad
\operatorname{indeg}\mathcal H^q\ge q,
\qquad
\operatorname{reg}_S\mathcal H^q\ge q.
\tag{1}
\]

The relevant residue strand has just three terms.

## Proof

Put \(m=\binom Nq\) and \(\mathfrak m=(c_I)\). With the convention \(S(a)_d=S_{d+a}\), the maps defining \(\mathcal H^q\) are degree-zero maps

\[
S(-1)\xrightarrow{\mathcal C}S\otimes\Lambda^qV
\xrightarrow{\mathcal C\wedge-}S(1)\otimes\Lambda^{2q}V.
\tag{2}
\]

Thus the middle term has exactly the coefficient grading used in (1). Since \(q\) is odd, the composite is zero.

The first map is injective. Its coordinate vector is the list of all variables, whose greatest common divisor is one. Consequently

\[
Q=(S\otimes\Lambda^qV)/(S\mathcal C)
\]

is torsion-free: if a rational scalar \(a/b\), with coprime numerator and denominator, makes every \(ac_I/b\) polynomial, then \(b\) divides every \(c_I\), hence is a unit. This proves saturation of the actual boundary line.

At every prime \(P\ne\mathfrak m\), some \(c_I\) is a unit, so \(Q_P\) is free. At \(\mathfrak m\), the displayed length-one minimal free resolution gives \(\operatorname{depth}Q_{\mathfrak m}=m-1\ge2\); here \(N>q\ge3\) implies \(m\ge4\). Hence \(Q\) is reflexive: it is torsion-free and satisfies Serre's \(S_2\) condition over the regular ring \(S\).

The second map in (2) descends to \(Q\). If \(J\) denotes its image, the exact sequence

\[
0\longrightarrow\mathcal H^q\longrightarrow Q\longrightarrow J\longrightarrow0
\]

retains both the kernel and the actual incoming quotient. The module \(J\) is torsion-free because it is a submodule of a free module. The depth lemma therefore gives

\[
\operatorname{depth}(\mathcal H^q)_P\ge
\min\{2,\operatorname{ht}P\}
\]

at its nonzero localizations. Since \(\mathcal H^q\subset Q\) is also torsion-free, it is reflexive.

Now set \(N=3q-1\), and put \(B=\binom N{q-1}=\binom N{2q}\). Then \(\binom Nq=2B\). Over \(\operatorname{Frac}(S)\), the actual incoming line has rank one and the outgoing map has rank at most \(B\). Thus

\[
\operatorname{rank}_S\mathcal H^q\ge2B-1-B=B-1>0.
\]

No generic maximal-rank theorem is used. The accepted coefficient vanishing applies through \(N-q-q=q-1\), proving \(\operatorname{indeg}\mathcal H^q\ge q\). A nonzero graded module has regularity at least its least generator degree, hence at least its initial degree. This proves (1).

## Scope and archive comparison

Here \(p=q>(N-q)/2=q-\tfrac12\): this is the lowest integer degree **inside** the central window. It is not a strict-low-window counterexample. What fails is the proposed inference from three-term linearity, reflexivity, and delayed coefficient-degree onset alone. Any useful regularity theorem must exploit the strict inequality \(p<(N-q)/2\) in an additional way.

At \(p=q\), proving that \(\mathcal H^q\) is torsion would already prove \(\mathcal H^q=0\), since it is torsion-free. The [Veronese bridge](../work/veronese-bridge.md) already proves that saturation and the generic-rank interpretation, while [first-layer saturation](../work/veronese-saturation.md) extends torsion-freeness to the specified first incoming layer. The accepted low-degree theorem is [result 3](../output/RESULT.md); the [elementary polynomial-cycle source](../work/polynomial-universal-cycle.md) gives its degree-\(q\) predecessor. These sources were compared after the initial candidate was formulated. No novelty is claimed for those inputs.

The added bounded observation is reflexivity at \(p=q\), together with an actual full-coefficient positive-rank family with unbounded initial degree in a fixed three-term strand. An analytic child independently checked the local-depth proof and the rank count. No rank scan, certificate replay, or external literature claim was used.
