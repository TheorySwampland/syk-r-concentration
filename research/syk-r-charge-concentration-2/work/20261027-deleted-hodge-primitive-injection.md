# Deleted Hodge primitive injection

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual coefficient witness for the deleted joint map for every \(s\ge3\), equivalently every odd \(q\ge9\), awaiting independent review. The proof uses the established coefficient Gram criterion as a black box, supplies the actual nonzero couplings for this different map, and proves its shifted dimension inequalities. It does not rederive the [authoritative full Hodge forced theorem](20261027-hodge-coefficient-forced-injection.md), and it does not assert the deleted result at \(s=1,2\).

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Deleted map

Let

\[
q=2s+3,\qquad V=X\oplus Y,\qquad
\dim X=\dim Y=m=3s+2,
\]

with its standard symplectic form \(L\) of Hodge type \((1,1)\). Put \(D=L^s\), and write \(P^{a,b}\) for the primitive Hodge component in \(\Lambda^{a+b}V\). Its dimension in the range used below is

\[
h(a,b)=\binom ma\binom mb-
\binom m{a-1}\binom m{b-1}.
\tag{1}
\]

The top degree of \(\Lambda V/(D)\) is \(4s+1\), identified with \(L^{s-1}P^{2s+3}\). Choose independent actual coefficients

\[
A\in P^{s+1,s+1},\qquad B\in P^{s+1,s}.
\tag{2}
\]

Consider the joint multiplication map followed by this top primitive projection:

\[
\boxed{\quad
\mathcal M_{A,B}:\Lambda^{2s-1}V\oplus
\bigl(\Lambda^{2s}V/\mathbb CD\bigr)
\longrightarrow P^{2s+3},
\qquad (u_1,u_0)\longmapsto
\pi\bigl(Au_1+Bu_0\bigr).
\quad}
\tag{3}
\]

Here \(\pi\) removes the factor \(L^{s-1}\) after passing to the quotient by \(D\). In particular the second summand in (3) retains its scalar quotient.

**Theorem.** For every \(s\ge3\), map (3) is injective on a nonempty Zariski-open set of the actual coefficient space (2). This open contains coefficients for which \(A\) is compact-real, while \(B\) is arbitrary complex.

## Actual coupling

Fix \(a,b\ge0\) with \(a+b=2s\). The corresponding target and source slots are

\[
T=P^{a+2,b+1},\qquad
U_0=(\Lambda^{2s}V/\mathbb CD)^{a,b},\qquad
U_1=(\Lambda^{2s-1}V)^{a,b-1}.
\tag{4}
\]

The second slot is absent when \(b=0\). The actual coefficient slots are respectively \(B\) and \(A\), as in (3).

The source Lefschetz components are

\[
L^rP^{a-r,b-r}\subset U_0,
\qquad
L^rP^{a-r,b-1-r}\subset U_1.
\tag{5}
\]

Every active component has \(0\le r\le s-1\); the otherwise possible scalar component \(L^s\) has been removed. Each multiplication coupling in (5) to \(T\) is nonzero for the same actual primitive coefficient space in (2).

Here is a direct monomial construction. Set \(c=s-1-r\). Choose a primitive singleton monomial in the coefficient slot and one in the primitive source slot. Arrange exactly \(c\) opposite-orientation overlaps, each of which produces one full symplectic pair. Allocate these overlaps between the two orientations according to the source Hodge counts. This is possible because the source has at least \(c\) singleton generators, and each coefficient orientation has at least \(s\) available generators. All remaining generators use distinct pair indices. Their union gives a primitive singleton monomial of target Hodge type \((a+2,b+1)\).

The number of pair indices used is

\[
(2s+3)+c=3s+2-r=m-r.
\tag{6}
\]

There are exactly \(r\) unused indices. In the source factor \(L^r\), use their full pairs. Every other term of \(L^r\) is killed by a generator already present in one of the two singleton monomials. The product is a nonzero multiple of \(L^{s-1}\) times the selected primitive target monomial. Thus the coupling is nonzero. This construction works separately for \(Au_1\) and \(Bu_0\), without replacing their coefficient slots by independent matrices on individual source irreducibles.

## Established Gram criterion

We use the coefficient Gram criterion from the full Hodge forced theorem in the following form. Normalize the nonzero reduced couplings on the active, pairwise inequivalent source irreducibles so that the source Gram operator is the identity. This is an invertible change of scale on the fixed source and does not change injectivity. The coefficient and target Gram operators are scalar on their irreducible slots. Their scalars are

\[
\frac{\dim U_1}{\dim P^{s+1,s+1}},\qquad
\frac{\dim U_0}{\dim P^{s+1,s}},\qquad
\frac{\dim U_0+\dim U_1}{\dim T},
\tag{7}
\]

respectively. The established criterion gives a nonempty actual coefficient injection open when the larger of the first two scalars plus the third is less than one.

The scalar formulas in (7) also follow directly from equivariance and trace after source normalization. The source irreducibles in (5) are inequivalent, while the two coefficient slots have different Hodge weights. The actual nonzero coupling construction above is what permits this criterion to be applied to (3).

## Exact shifted ratio

Write \(C=\binom ms\), and temporarily retain the scalar source in order to obtain upper bounds. Put

\[
u=\binom ma\binom mb,\qquad
v=\binom ma\binom m{b-1}.
\]

Since \(m=3s+2\), one has

\[
\dim P^{s+1,s+1}=3C^2,\qquad
\dim P^{s+1,s}=\frac{3(s+2)}{2s+3}C^2.
\tag{8}
\]

Define

\[
f_a=\frac{\binom ma\binom mb}{C^2},\qquad
B_a=\frac{2s+3}{3(s+2)}f_a.
\tag{9}
\]

The odd coefficient ratio is at most \(B_a\). It dominates the even coefficient ratio, because

\[
\frac{v/(3C^2)}{B_a}
=\frac{b(s+2)}{(s+a+3)(2s+3)}<1
\qquad(a+b=2s).
\tag{10}
\]

For example, the right side increases as \(b\) increases, and at \(a=0,b=2s\) its numerator is already smaller than its denominator.

The target dimension has a particularly simple expression:

\[
\frac{h(a+2,b+1)}u
=\frac{3s(s+1)(m-a)}{(a+1)(a+2)(b+1)}.
\]

Consequently the target Gram ratio is bounded by

\[
\boxed{\qquad
R_a=\frac{u+v}{h(a+2,b+1)}
=\frac{(a+1)(a+2)(b+1)}
{s(s+a+3)(s+b+2)}.
\qquad}
\tag{11}
\]

The omitted scalar at \(a=b=s\) only decreases the actual ratios. It is enough to prove

\[
B_a+R_a<1\qquad(s\ge3,\ a+b=2s).
\tag{12}
\]

## Uniform strict inequality

The factor \(f_a\) is symmetric under \(a\leftrightarrow b\). Moreover \(R_a\ge R_b\) when \(a\ge b\): their ratio is \(g(a)/g(b)\), where

\[
g(x)=\frac{(x+2)(s+x+2)}{s+x+3}
=x+1+\frac{s+1}{s+x+3}
\]

is strictly increasing for \(x\ge0\). It therefore suffices to put \(a=s+r\), \(b=s-r\), with \(0\le r\le s\).

For \(r=0\), the sum in (12) is

\[
\frac{2s+3}{3(s+2)}+
\frac{(s+1)(s+2)}{2s(2s+3)}.
\]

Its difference from one has positive denominator and numerator

\[
s^3+3s^2-6s-12
=(s-3)^3+12(s-3)^2+39(s-3)+24>0
\quad(s\ge3).
\tag{13}
\]

For \(r=1\), the sum is

\[
\frac{2s}{3(s+2)}+\frac{s+3}{2(2s+1)}<1.
\tag{14}
\]

After clearing its positive denominator, the difference from one has numerator \(s^2+11s-6>0\) for \(s\ge1\).

For \(r\ge2\), unimodality of the binomial product gives

\[
B_a\le B_{s+2}
=\frac{s(s-1)(2s+1)}{3(s+2)^3}.
\tag{15}
\]

We use the uniform elementary bound

\[
R_a<\frac{s+3}{3s}.
\tag{16}
\]

To verify it on the half-range \(a=s+r\), put \(t=r/s\in[0,1]\). After clearing positive denominators, (16) is the positivity of

\[
\begin{aligned}
&s^3\bigl(1-3t+2t^2+3t^3\bigr)
+s^2(10-7t+3t^2)\\
&\hspace{3cm}+s(21-6t)+12.
\end{aligned}
\tag{17}
\]

All terms are nonnegative and the last terms are positive. For the cubic in the first term, write

\[
1-3t+2t^2+3t^3=(1-t)(1-2t)+3t^3.
\]

It is nonnegative for \(0\le t\le1/2\). For \(1/2\le t\le1\), the negative contribution has magnitude at most \(1/8\), while \(3t^3\ge3/8\). This proves (16).

Finally, (15)--(16) give a sum less than one because

\[
10s^3+7s^2-20s-24
=10(s-2)^3+67(s-2)^2+128(s-2)+44>0
\quad(s\ge2),
\tag{18}
\]

which is the numerator of

\[
1-\frac{s(s-1)(2s+1)}{3(s+2)^3}
-\frac{s+3}{3s}
\]

after multiplication by \(3s(s+2)^3\). Equations (13)--(18) prove (12) in every sector for \(s\ge3\).

## One coefficient pair and deletion consequence

The criterion (7) now supplies an injection open for each Hodge sector (4). There are finitely many sectors, and each open concerns the same irreducible actual coefficient space (2). Their intersection is nonempty. The target Hodge sectors are disjoint, so the resulting one pair \((A,B)\) makes the full map (3) injective.

The compact-real form of \(P^{s+1,s+1}\) is Zariski dense, and \(B\) may vary freely over its complex space. Hence the injection open contains a pair with compact-real \(A\).

For its geometric application, restore a symplectic pair \(e,f\), with \(e\in X\), \(f\in Y\), and write \(W=V\oplus\langle e,f\rangle\). The full complex primitive Hodge coefficient space contains the slice

\[
\alpha=A+fB,
\tag{19}
\]

with the two primitive coefficients \(A,B\) varying independently as in (2). Every coefficient (19) is primitive of Hodge type \((s+1,s+1)\), and its restriction after quotienting by \(e\) is exactly \(A+fB\). Thus the independent slots used in the proof are restrictions of one admissible full coefficient. The nonempty injection open obtained on this slice extends to a nonempty rank open in the full complex primitive Hodge coefficient space. Its compact-real form is Zariski dense, so this full rank open contains compact-real coefficients. No phase convention for an explicit real completion is required.

For \(u\in\Lambda^{2s}W/\mathbb CL_W^s\), write its image after quotienting by \(e\) as \(u_0+fu_1\). The condition \(\alpha u\in(e,L_W^s)\) has as its only possibly nonzero top component

\[
Au_1+Bu_0=0
\quad\text{in }\Lambda^{4s+1}V/(L_V^s).
\]

Injection of (3) therefore implies the fixed-point divisibility statement

\[
\boxed{\qquad
\alpha u\in(e,L_W^s)
\quad\Longrightarrow\quad
u\in e\Lambda^{2s-1}W+\mathbb CL_W^s.
\qquad}
\tag{20}
\]

This is a nonempty rank-open condition on the full admissible \(\alpha\)-space for each fixed nonzero pure Hodge vector \(e\). Compact unitary changes of basis give the same conclusion for any prescribed such vector, and finite collections can be imposed by intersecting their actual coefficient opens.

The theorem supplies the deleted-map and fixed-point input. Passing from these pure-Hodge point conditions to the full strong symbol or socle conclusion requires the separate reconstruction argument; it is not asserted here. The bounds above do not settle \(s=1,2\).
