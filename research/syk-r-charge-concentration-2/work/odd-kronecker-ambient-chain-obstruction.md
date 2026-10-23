# Odd Kronecker ambient chain obstruction

Date: 2026-10-23. Author: Lacia research team.

Status: an exact ambient kernel and minimal-index theorem, together with generic removal of its pure sector and a uniform moving-filtration exclusion for odd \(q\ge15\); not independently reviewed. It does not produce a balanced-coefficient counterexample or exclude chains in every bidegree.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, enumeration, or numerical multiplication rank is used.

## Actual sector

Put

\[
q=2s+3\ge5,\qquad N=3s+3,
\qquad R=U\oplus F,
\qquad \dim U=N+1,
\qquad \dim F=N.
\]

Choose the standard odd Kronecker coordinates

\[
X=\sum_{i=0}^{N-1}e_i f_i,
\qquad
Y=\sum_{i=0}^{N-1}e_{i+1}f_i,
\qquad
D=X^s,\qquad E=Y^s.
\tag{1}
\]

Here \(e_0,\ldots,e_N\) is a basis of \(U\), and \(f_0,\ldots,f_{N-1}\) is a basis of \(F\). Both multipliers have bidegree \((s,s)\). The sector considered below is

\[
A=\Lambda^qF=\Lambda^{N-s}F,
\qquad
B=\Lambda^sU\otimes\Lambda^NF.
\]

Multiplication by \(D,E\) maps \(A\) into \(B\). The actual three-term chain map is

\[
\mathcal J:A^3\longrightarrow B^2,
\qquad
\mathcal J(h_0,h_1,h_2)
=(Dh_0+Eh_1,\ Dh_1+Eh_2).
\tag{2}
\]

Two powers at arbitrary distinct projective parameter points reduce to (1) by the actual \(\operatorname{GL}_2\) action on the odd Kronecker pencil. That action preserves the two summands \(U,F\), so it also transports this particular sector.

## Exact chain basis

Fix \(\Omega_F=f_0\cdots f_{N-1}\). For an increasing \(s\)-subset \(S\subset\{0,\ldots,N-1\}\), let \(f_S\) and \(e_S\) be the corresponding increasing exterior products. Choose the signed complementary monomial \(h_S\in A\) by

\[
f_Sh_S=\Omega_F.
\]

Expansion of (1), with all \(U\)-factors moved before all \(F\)-factors, gives

\[
Dh_S=c_s e_S\Omega_F,
\qquad
Eh_S=c_s e_{S+1}\Omega_F,
\qquad
c_s=s!(-1)^{s(s-1)/2},
\tag{3}
\]

where \(S+1=\{i+1:i\in S\}\). Indeed, only the term indexed by \(S\) can survive multiplication by its complementary monomial. The same reordering sign occurs for both powers.

**Theorem.** A basis of \(\ker\mathcal J\) is

\[
\boxed{\qquad
(h_{S+2},-h_{S+1},h_S),
\qquad S\subset\{0,\ldots,N-3\},\quad |S|=s.
\qquad}
\tag{4}
\]

In particular,

\[
\boxed{\dim\ker\mathcal J=\binom{N-2}{s}.}
\tag{5}
\]

The displayed vectors satisfy both equations by (3). Conversely, in the second equation of (2), the coefficients of target subsets containing \(N\) force the coefficients of \(h_2\) indexed by subsets containing \(N-1\) to vanish. Every remaining coefficient of \(h_1\) is then uniquely its negative translate. Applying the first equation repeats this argument: the coefficients of \(h_2\) indexed by subsets containing \(N-2\) must also vanish, and \(h_0\) is uniquely the second translate. Thus \(h_2\) is an arbitrary combination of the subsets in (4), and determines the entire chain. This proves both spanning and independence.

Every pair of elements of \(A\) has zero exterior product, because

\[
2q=2(N-s)>N=\dim F.
\tag{6}
\]

Consequently every chain in (5), including every linear combination of the displayed basis chains, has all its source products zero as actual exterior forms.

## Translation block

The full restricted pencil has a concrete Kronecker decomposition. Normalize an \(s\)-subset of \(\{0,\ldots,N\}\) by subtracting its minimum. Call the resulting subset its shape, and let \(w\) be its maximum, or width. A fixed shape has target translates at positions

\[
0,1,\ldots,L,
\qquad L=N-w,
\]

and source translates at positions \(0,\ldots,L-1\). Formula (3) makes \(D\) the inclusion at the same position and \(E\) the shift by one. This is the standard \((L+1)\)-by-\(L\) Kronecker block, with left minimal index \(L\). For example, the pencil with columns \(e_r-t e_{r+1}\) has polynomial left-kernel vector \((t^L,t^{L-1},\ldots,1)\).

For \(s\ge2\), the multiplicity of index \(L\) is

\[
\binom{N-L-1}{s-2},
\qquad 0\le L\le N-s+1.
\tag{7}
\]

This counts shapes containing both endpoints \(0,w\), with \(s-2\) interior entries. For \(s=1\), there is one shape and one block, of index \(N\). In all cases the longest index is

\[
N-s+1=2s+4=q+1.
\tag{8}
\]

An \(r\)-vector chain on these blocks has kernel dimension \(\binom{N-r+1}{s}\), interpreted as zero when the upper index is less than \(s\). For the three-vector chain, the exact cokernel dimension is

\[
2\binom{N-1}{s-2}+\binom{N-2}{s-2}.
\tag{9}
\]

Indeed, a block of index \(L\ge2\) contributes kernel dimension \(L-2\) and no cokernel; blocks of indices zero and one contribute cokernel dimensions two and one. These are structural block counts, not computations at finite parameter instances.
Binomial coefficients with a negative lower index are interpreted as zero in (9).

## Source rank

Every nonzero three-vector chain in (5) has source coefficient rank exactly three. More generally, suppose linear maps \(D,E:A\to B\) have every nonzero scalar combination injective. Then every nonzero chain

\[
Dv_{i+1}=Ev_i\qquad(0\le i<r-1)
\]

has its \(r\) source vectors independent.

To prove it, a zero first vector forces every subsequent vector to vanish. If the chain is nonzero and \(v_k\) is its first dependent member, set \(W=\langle v_0,\ldots,v_{k-1}\rangle\). The chain equations give \(E(W)\subseteq D(W)\). Hence \(D^{-1}E\) defines an endomorphism of the nonzero space \(W\). An eigenvector over \(\mathbb C\) contradicts injectivity of \(E-\lambda D\). This proves the claim. Reversing the order and changing alternating signs converts (2) to this convention.

The hypothesis holds on the sector above, either directly from its rectangular translation blocks or from the [ambient all-binary theorem](binary-pencil-all-form-injection.md). The argument uses only scalar combinations of \(D,E\), not an unjustified injection assertion for the higher-degree multipliers \(D^2,DE,E^2\).

## Full coefficient removal

The ambient chains do not supply balanced-coefficient counterexamples. In fact one nonempty full coefficient open removes the entire pure-\(F\) sector simultaneously.

Let \(\gamma_{q,0}\in\Lambda^qU\) be the pure-\(U\) component of an arbitrary \(\gamma\in\Lambda^qR\). The condition

\[
\gamma_{q,0}\ne0
\tag{10}
\]

defines a nonempty Zariski-open subset of the full coefficient space. For \(h\in A\), the bidegree-\((q,q)\) component of \(\gamma h\) is exactly \(\gamma_{q,0}h\). Under the tensor decomposition of the exterior algebra, this is the tensor product of two forms in separate summands. It is nonzero whenever both factors are nonzero. Thus

\[
\boxed{\qquad
\gamma_{q,0}\ne0\quad\Longrightarrow\quad
\operatorname{Ann}(\gamma)^q\cap\Lambda^qF=0.
\qquad}
\tag{11}
\]

This excludes every nonzero chain in (5) from being a tuple of actual \(\gamma\)-cycles, at once. The open (10) intersects the accepted balanced adjacent-injection open and the fixed-pencil principal-injection open, because all are nonempty opens in the same irreducible full coefficient space. The conclusion therefore does not restrict \(\gamma\) to a special pure-\(U\) coefficient slice.

Conversely, choosing \(\gamma\) inside the pure-\(F\) chain span makes the source products vanish but loses balancedness: such a coefficient kills \(\Lambda^{q-1}F\), since \(2q-1>\dim F\). The exact ambient chain and minimal-index theorem is therefore an obstruction to ambient chain exclusion alone. The generic cycle equations remove this sector; chains in other bidegrees remain outside the conclusion.

## Bidegree capacity

Put \(n=N+1=3s+4\). In \(U\)-degree \(a\), the source and one target of the chain have dimensions
\[
\begin{aligned}
u_a&=\binom na\binom{n-1}{q-a}
=\binom na\binom{n-1}{s+a},\\
v_a&=\binom n{s+a}\binom{n-1}{a},
\qquad 0\le a\le q.
\end{aligned}
\tag{12}
\]
The actual chain preserves this bidegree, with the indicated shift by \((s,s)\). Adjacent-binomial identities give
\[
\frac{v_a}{u_a}=\frac{3s+4-a}{2s+4-a},
\qquad
\boxed{\quad
3u_a-2v_a=\frac{4-a}{2s+4-a}u_a.
\quad}
\tag{13}
\]
Thus dimension forces a nonzero chain kernel in each of the four sectors \(a=0,1,2,3\). At \(a=4\) the source and target dimensions agree; for \(a>4\), this dimension count gives no forced kernel. No maximal-rank assertion for those remaining sectors is made.

For \(s\ge4\), or odd \(q\ge11\), the whole filtered source
\[
\mathcal F_{\le3}
=\bigoplus_{a=0}^3\Lambda^aU\otimes\Lambda^{q-a}F
\tag{14}
\]
is pairwise zero-product. Indeed, every term of the product of two such forms has \(F\)-degree at least \(2q-6=4s>3s+3=\dim F\). The dimension-forced ambient kernel in this filtration therefore satisfies all literal source product conditions.

## Uniform filtration removal

For every odd \(q\ge15\), one full coefficient open removes the entire filtration (14), simultaneously for every possible \((n-1)\)-plane \(F\subset R\). Equivalently,
\[
\boxed{\qquad
\operatorname{Ann}(\gamma)^q\cap(F)^{q-3}=0
\quad\text{for every }F\in\operatorname{Gr}(n-1,R)
\qquad(q\ge15).
\qquad}
\tag{15}
\]
Here \((F)\) is the exterior ideal generated by \(F\); its degree-\(q\) component in \((F)^{q-3}\) consists exactly of forms with at most three factors outside \(F\), as in (14).

We first prove a fixed-quotient coefficient bound. Let \(U\) have dimension \(n=3s+4\), with \(s\ge6\). For any nonzero \(c\in\Lambda^3U\), multiplication by \(c\) on \(\Lambda^qU\) has rank at least
\[
L=\binom{n-3}{q}=\binom{n-3}{s-2}.
\tag{16}
\]
Choose a splitting \(U=A\oplus B\), \(\dim A=3\), such that the \(\Lambda^3A\) component of \(c\) is nonzero. On \(\Lambda^qB\), the component of the product of \(A\)-degree three is the tensor product with that fixed nonzero component of \(c\). It is injective, proving (16).

Incidence over \(\mathbb P(\Lambda^3U)\) now shows that the coefficient locus where \(\eta:\Lambda^3U\to\Lambda^{q+3}U\) fails to be injective has codimension at least
\[
L-\binom n3+1.
\tag{17}
\]
The bound is uniform and positive. Indeed, \(4\le s-2\le(n-3)/2\), so binomial monotonicity and \(n\ge22\) give
\[
\begin{aligned}
\frac{L}{\binom n3}
&\ge\frac{\binom{n-3}{4}}{\binom n3}\\
&=\frac{n-6}{4}
\frac{n-3}{n}
\frac{n-4}{n-1}
\frac{n-5}{n-2}
\ge4\left(\frac34\right)^3
=\frac{27}{16}.
\end{aligned}
\]
Injectivity in degree three implies injectivity in degrees zero, one, and two, since a nonzero lower-degree kernel element could be wedged to a nonzero degree-three element.

For a fixed \(F\subset R\), coefficient projection to \(U=R/F\) is surjective. Thus (17) is also the codimension bound for coefficients whose projected form fails this degree-three injection. It exceeds the entire quotient parameter dimension:
\[
L-\binom n3+1
\ge\frac{11}{16}\binom n3+1
>n(n-1)
=\dim\operatorname{Gr}(n-1,R),
\]
because \(11(n-2)>96\) for \(n\ge22\). The rank-drop incidence over this Grassmannian is closed, and its projection to the coefficient space is proper. Its image has positive codimension. Therefore one nonempty full coefficient open has degree-three injection on every such quotient simultaneously.

To prove (15), choose any splitting \(R=U\oplus F\), and let \(\eta=\gamma\bmod F\). Suppose a nonzero \(h\) in (14) has highest nonzero \(U\)-degree \(a\le3\). The \(U\)-degree-\((q+a)\) part of \(\gamma h\) is exactly \(\eta h_a\): every other component of \(\gamma\) has lower \(U\)-degree. The degree-\(a\) injection just proved, tensored with the remaining \(F\)-factor, makes this component nonzero. Thus \(\gamma h\ne0\), proving the claimed filtration exclusion.

The open in (15) may be intersected with the balanced open and any previously fixed-pencil coefficient open. It removes the four dimension-forced low sectors for every moving odd Kronecker pencil. It does not exclude a chain with higher \(U\)-degree, or rule out cancellation between different bidegrees in such a mixed chain.

## Torus character

There is a compatible character refinement of (13), which does not assume full \(\operatorname{SL}_2\)-equivariance of the chain. Under the parameter diagonal torus, write \([r]_t=(t^r-t^{-r})/(t-t^{-1})\), and let \(\chi_a\), \(\chi'_a\) be the source-sector and single-target characters. The standard Kronecker representations \(U=\operatorname{Sym}^{3s+3}\mathbb C^2\) and \(F\cong\operatorname{Sym}^{3s+2}\mathbb C^2\) give, by the exterior-character binomial identity,
\[
\frac{\chi'_a}{\chi_a}
=\frac{[3s+4-a]_t}{[2s+4-a]_t}.
\]
Twisting the three source positions by \(t^{2s},1,t^{-2s}\), and the two targets by \(t^s,t^{-s}\), makes the actual chain torus-equivariant. Its target-minus-source character is
\[
\boxed{\qquad
\chi_a\frac{[a-4]_t}{[2s+4-a]_t}.
\qquad}
\tag{18}
\]
This follows from
\[
(t^s+t^{-s})[m+s]_t
-(t^{2s}+1+t^{-2s})[m]_t
=[2s-m]_t,
\qquad m=2s+4-a.
\]
In particular, the source and target characters agree exactly in the balanced sector \(a=4\). This identity alone proves no rank assertion there or in the higher sectors.
