# Principal injection for every binary form in a fixed pencil

Date: 2026-10-23. Author: Lacia research team.

Status: proved from the odd quotient boundary lemma, the actual Kronecker action, and the accepted adjacent injection seed; not independently reviewed. The theorem controls every binary multiplier in one fixed pencil. It does not prove the full four-term row injection or RC.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

## Statement

Let
\[
q=2s+3\ge5,\qquad \dim V=3q-1=6s+8,
\]
and fix a two-dimensional pencil \(P\subset\Lambda^2V\) whose every nonzero member has corank at most two. Choose generators \(\omega_0,\omega_1\), and write
\[
D_f=f(\omega_0,\omega_1),\qquad
0\ne f\in\mathbb C[X,Y]_s.
\]

**Theorem.** There is a nonempty Zariski-open subset \(\mathcal U_P\subset\Lambda^qV\), chosen before \(f\), on which
\[
\boxed{
\beta h=0,\qquad D_fh\in\beta\Lambda^{q-3}V
\quad\Longrightarrow\quad h\in\mathbb C\beta
\qquad\text{for every }0\ne f\in\mathbb C[X,Y]_s.
}
\tag{1}
\]
Equivalently, all the actual principal-cohomology maps
\[
\boxed{
D_f:H_\beta^q\longrightarrow H_\beta^{2q-3}
\quad\text{are injective simultaneously.}
}
\tag{2}
\]
Here \(H_\beta^r=\ker(\beta:\Lambda^rV\to\Lambda^{r+q}V)/(\beta\Lambda^{r-q}V)\). The open can be intersected with the full lower-gap open. The pencil is fixed; the theorem does not choose one coefficient open valid for every moving pencil.

For an everywhere-singular pencil, the proof gives the stronger implication (1) without the cycle assumption \(\beta h=0\). For a regular pencil, only the stated cycle implication is claimed.

## Odd coefficient bound

Let \(R\) have dimension \(3q-2=6s+7\), and let \(\eta\in\Lambda^2R\) have maximal rank \(3q-3\). Put
\[
c_s=\frac{13}{24}\operatorname{Cat}_{s+4}+1,
\qquad
\operatorname{Cat}_r=\frac1{r+1}\binom{2r}{r}.
\tag{3}
\]
The [odd quotient lemma](compatibility-source-lift-obstruction.md#exclusion-of-a-source-with-a-linear-factor) proves that the noninjectivity locus of
\[
\Lambda^{q-3}R/\mathbb C\eta^s
\xrightarrow{\ \gamma\ }
\Lambda^{2q-3}R/(\eta^s\Lambda^qR)
\tag{4}
\]
has coefficient codimension strictly greater than \(c_s\). Its proof uses exactly the first coupled block of [corank-two row injectivity](corank-two-row-injectivity.md#gram-estimate), with scalar-Gram slope less than \(11/24\) and minimum nonzero slice rank at least \(\operatorname{Cat}_{s+4}\). No cycle assumption is used in (4).

Since \(\eta^s\) acts injectively on \(\Lambda^qR\), injectivity of (4) is equivalent to the literal boundary alignment
\[
\eta^su=\gamma b
\quad\Longrightarrow\quad
(u,b)=t(\gamma,\eta^s).
\tag{5}
\]
The codimension concerns the full coefficient space \(\Lambda^qR\), as established in the linked lemma.

Now fix the odd Kronecker pencil \(\langle\eta_x,\eta_y\rangle\) on \(R\). Write
\[
n=3s+4,\qquad
R=\operatorname{Sym}^{n-1}U\oplus(\operatorname{Sym}^{n-2}U)^*,
\qquad \dim U=2.
\]
The actual action
\[
\rho(g)=\operatorname{Sym}^{n-1}(g)
\oplus\bigl(\operatorname{Sym}^{n-2}(g)\bigr)^{-\mathsf T}
\]
satisfies \(\rho(g)\eta_u=\eta_{gu}\), as proved in the [ambient binary theorem](binary-pencil-all-form-injection.md#equivariant-odd-pencil). In particular it transports the coefficient \(\gamma\), the multiplier, and the literal principal boundary in the same exterior algebra.

For every nonzero binary \(f\), put \(\bar D_f=f(\eta_x,\eta_y)\). The ambient theorem makes \(\bar D_f:\Lambda^qR\to\Lambda^{2q-3}R\) injective, because \(q+s=n-1\). It also makes \(f\mapsto\bar D_f\) injective in degree zero. Consequently, as \([f]\) varies in
\[
S=\mathbb P(\mathbb C[X,Y]_s)\cong\mathbb P^s,
\]
the two spaces
\[
\mathcal B_f=\Lambda^{q-3}R/\mathbb C\bar D_f,
\qquad
\mathcal T_f=\Lambda^{2q-3}R/(\bar D_f\Lambda^qR)
\tag{6}
\]
are fibers of vector bundles of constant rank. Multiplication by \(\gamma\) induces a bundle morphism between them: it kills \(\bar D_f\) modulo the target image because \(\gamma\bar D_f=\bar D_f\gamma\).

Let \(A=\Lambda^qR\). On \(\mathbb P(A)\times S\), the universal coefficient gives the morphism \(\mathcal O_{\mathbb P(A)}(-1)\boxtimes\mathcal B\to\operatorname{pr}_S^*\mathcal T\). Its noninjectivity locus
\[
\mathfrak B=\{([\gamma],[f])\in\mathbb P(A)\times S:
\gamma:\mathcal B_f\to\mathcal T_f\text{ is not injective}\}
\tag{7}
\]
is therefore determinantal closed. Its projection to \(S\) is proper, and its fiber dimension is upper semicontinuous.

For a fixed \(f\ne0\), choose a parameter basis in which its \(X^s\) coefficient is nonzero. The forms \(f(X,tY)\), for \(t\ne0\), lie in its \(\operatorname{GL}_2\)-orbit and tend projectively to \(X^s\). The actual action \(\rho\) identifies their bad-coefficient fibers, while upper semicontinuity at the limit gives
\[
\dim\mathfrak B_{[f]}
\le\dim\mathfrak B_{[X^s]}.
\]
The pure member \(\eta_x\) has maximal rank. Thus (4) implies, for every \([f]\in S\),
\[
\operatorname{codim}_{\mathbb P(A)}\mathfrak B_{[f]}>c_s.
\tag{8}
\]
Projectivization of the coefficient is essential here: it makes the fiber-dimension specialization proper.

The projection of (7) to \(\mathbb P(A)\) is also closed, since \(S\) is projective. Its codimension is strictly greater than \(c_s-s\). This is positive throughout \(s\ge1\): the Catalan recurrence gives \(\operatorname{Cat}_{s+4}\ge2^{s+3}\ge8(s+1)\), which already implies \(c_s>s\). We obtain a nonempty coefficient open \(\mathcal O\subset A\) on which
\[
\boxed{
\bar D_fu=\gamma b
\quad\Longrightarrow\quad
(u,b)=t(\gamma,\bar D_f)
\quad\text{simultaneously for every }0\ne f.
}
\tag{9}
\]
The complement has codimension greater than \(c_s-s\). This assertion keeps the same \(\gamma\) for all binary forms.

## Regular even pencil

Suppose the fixed even pencil \(P\) is regular. Its corank hypothesis supplies a line \(\mathbb Cz\subset V\) such that its projected pencil on
\[
R=V/\mathbb Cz
\]
is the odd Kronecker pencil. The [cyclic quotient construction](binary-pencil-all-form-injection.md#quotient-line-for-a-regular-even-pencil) proves this also for repeated Pfaffian roots; distinct roots are not required.

Intersect the odd open \(\mathcal O\) from (9) with the nonempty open on which
\[
\gamma:\Lambda^{q-1}R\longrightarrow\Lambda^{2q-1}R
\quad\text{is injective}.
\tag{10}
\]
The existence of (10) is the accepted adjacent injection seed, used in the [restriction-core theorem](restriction-core-quotient-cap.md#uniform-quotient-cap). Its source and target have the same dimension. Thus it is an isomorphism, and it implies injection in every lower degree. The intersection remains nonempty, since the full coefficient space \(A\) is irreducible.

Coefficient projection \(\pi:\Lambda^qV\to\Lambda^qR\) is surjective. Let \(\mathcal U_P\) be the inverse image of this intersection. It is already a nonempty Zariski-open subset of the full even coefficient space. No restriction to coefficients supported on a chosen splitting is needed.

Take any \(\beta\in\mathcal U_P\), and put \(\gamma=\pi(\beta)\). Suppose
\[
\beta h=0,\qquad D_fh=\beta b.
\]
Projecting the boundary equation gives
\[
\bar D_f\pi(h)=\gamma\pi(b).
\]
Equation (9) yields \(\pi(h)=t\gamma\). Therefore
\[
h-t\beta=zv
\qquad\text{for some }v\in\Lambda^{q-1}V.
\tag{11}
\]
Because \(q\) is odd, \(\beta^2=0\), so the cycle assumption gives \(\beta(zv)=0\). Identifying the line ideal with \(z\otimes\Lambda R\) gives
\[
\gamma\pi(v)=0.
\]
By (10), \(\pi(v)=0\), hence \(zv=0\). Equation (11) becomes \(h=t\beta\), proving (1) simultaneously for all \(f\).

The same quotient argument shows that every coefficient in \(\mathcal U_P\) has the full lower gap through degree \(q-1\). If \(\beta a=0\) in one of those degrees, projection and the lower-degree injection of \(\gamma\) force \(a=za'\); the line-ideal equation then forces \(a'=0\) modulo \(z\). In particular, the constructed open lies in the usual lower-gap open, rather than merely meeting it.

The transfer has a stronger literal scope. Choose any splitting and write \(\beta=\gamma+z\delta\). Every \(\gamma\)-cycle \(a\in\Lambda^qR\) lifts to the \(\beta\)-cycle
\[
a+z\bigl(\gamma_{q-1}^{-1}(\delta a)\bigr),
\]
where \(\gamma_{q-1}\) denotes the isomorphism (10). Combined with (11), this proves \(H_\beta^q\cong H_\gamma^q\) for every \(\delta\). Moreover, the proof of (1) uses only the projection of the multiplier. It therefore gives injection for every
\[
D=\bar D_f+zC,\qquad C\in\Lambda^{q-4}R,\qquad f\ne0,
\tag{11a}
\]
with arbitrary \(\delta\) and \(C\), on the same odd coefficient open. Any linear choice of the corrections \(C\) gives an \((s+1)\)-dimensional multiplier space with every nonzero member injective on \(H_\beta^q\).

## Everywhere-singular pencil

Suppose \(P\) is everywhere singular. Its members all have corank two. The [canonical decomposition](binary-pencil-all-form-injection.md#everywhere-singular-pencil) is a direct sum of two odd Kronecker blocks, with no regular block. Their actual \(\operatorname{GL}_2\) actions combine to implement the parameter action on the same even space \(V\).

The ambient binary theorem gives injection of every \(D_f\) in degree \(q\). For a pure member, the [corank-two row theorem](corank-two-row-injectivity.md#statement) gives noninjectivity codimension greater than \(c_s\) for
\[
\Lambda^{q-3}V/\mathbb CD_f
\xrightarrow{\ \beta\ }
\Lambda^{2q-3}V/(D_f\Lambda^qV).
\]
Repeat the projective incidence (6)–(8), now on \(V\) itself. It gives one coefficient open, with complement of codimension greater than \(c_s-s\), on which
\[
D_fh=\beta b
\quad\Longrightarrow\quad
(h,b)=t(\beta,D_f)
\qquad\text{for every }0\ne f.
\tag{12}
\]
This is stronger than (1). Intersecting with the full lower-gap open completes the theorem for this case as well.

## Four-power consequence and scope

Assume \(s\ge3\), equivalently odd \(q\ge9\). Fix a regular pencil under the theorem and choose four distinct parameters \(t_i\) with nonsingular \(\omega_0+t_i\omega_1\). The actual powers
\[
D_i=(\omega_0+t_i\omega_1)^s,\qquad 1\le i\le4,
\]
are linearly independent, as in the [ambient construction](binary-pencil-all-form-injection.md#pencil-inside-a-fixed-four-space). On the single full coefficient open \(\mathcal U_P\),
\[
\boxed{
\left(\sum_{i=1}^4a_iD_i\right):H_\beta^q
\longrightarrow H_\beta^{2q-3}
\quad\text{is injective for every }0\ne(a_1,a_2,a_3,a_4).
}
\tag{13}
\]
Thus the actual four-power row has no nonzero kernel tuple of the form \((a_1[h],\ldots,a_4[h])\). Equation (13) strengthens ambient injection by retaining the actual principal boundary.

Exterior cohomology duality also gives, for all the multipliers in (2), the simultaneous surjection
\[
D_f:H_\beta^{q+2}\longrightarrow H_\beta^{2q-1}.
\tag{14}
\]

It does not control a general relation \(\sum_iD_i[h_i]=0\) with independent cohomology classes \([h_i]\). Nor does it establish the four-column condition. Those collective conditions remain necessary for the RC construction.
